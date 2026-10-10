"""Rubric grader. One call per (attempt, rep) covering every rubric item, with evidence quotes."""
from __future__ import annotations

import json
import re
from pathlib import Path

from .data import ROOT, load_gdpval
from .db import connect, insert_grade, phase_spend, record_spend
from .providers import complete
from .render import describe_file
from .run import cap_for, now

GRADER_SYSTEM = """You are a strict professional grader. You will receive (1) the original assignment, (2) a list of rubric criteria with ids and point values, and (3) the submitted deliverable(s), each as extracted text plus mechanical facts (file type, page count, sheet names, word count).

For EVERY criterion decide whether the deliverable satisfies it. Base the decision only on the deliverable as given. Criteria about file format, file name, length, or sheet names are decided from the mechanical facts, not from the text.

Criteria with a NEGATIVE point value describe a defect. For those, "pass": true means the defect IS present in the deliverable.

Return ONLY a JSON array, one object per criterion, in the same order as given:
[{"id": "<rubric_item_id>", "pass": true|false, "evidence": "<a short verbatim quote from the deliverable that supports your decision, or 'none'>"}]
No prose before or after the JSON."""


def _deliverable_section(paths: list[str]) -> str:
    parts = []
    for rel in paths:
        d = describe_file(ROOT / rel)
        text = d.pop("text")
        parts.append(f"<deliverable_file facts={json.dumps(d)}>\n{text}\n</deliverable_file>")
    return "\n\n".join(parts) if parts else "<no deliverable produced>"


def _parse(text: str, expected_ids: list[str]) -> list[dict]:
    m = re.search(r"\[\s*\{.*\}\s*\]", text, re.S)
    if not m:
        raise ValueError("no JSON array in grader output")
    items = json.loads(m.group(0))
    by_id = {str(it.get("id")): it for it in items}
    out = []
    for rid in expected_ids:
        it = by_id.get(rid)
        if it is None:
            out.append({"id": rid, "pass": False, "evidence": "MISSING_FROM_GRADER"})
        else:
            out.append({"id": rid, "pass": bool(it.get("pass")), "evidence": str(it.get("evidence", ""))[:300]})
    return out


def score(items: list[dict], rubric: list[dict]) -> dict:
    by_id = {it["rubric_item_id"]: it["score"] for it in rubric}
    pos = sum(s for s in by_id.values() if s > 0)
    pts = 0.0
    pen = 0
    for it in items:
        s = by_id[it["id"]]
        if it["pass"]:
            pts += s
            if s < 0:
                pen += 1
    return {"points": pts, "max_points": pos, "share": pts / pos if pos else 0.0, "penalties_hit": pen}


def grade_attempt(con, attempt, task_row, grader: str, rep: int, phase: str) -> dict:
    cap = cap_for(phase)
    spent = phase_spend(con, phase)
    if cap and spent >= cap:
        raise RuntimeError(f"spend cap hit for phase {phase}: ${spent:.2f} >= ${cap:.2f}")
    rubric = task_row.rubric
    ids = [it["rubric_item_id"] for it in rubric]
    crit = "\n".join(f"- id={it['rubric_item_id']} points={it['score']:+d}: {it['criterion']}" for it in rubric)
    paths = json.loads(attempt["deliverable_path"]) if attempt["deliverable_path"] else []
    user = (
        f"# Assignment\n\n{task_row.prompt}\n\n# Rubric\n\n{crit}\n\n# Submitted deliverable(s)\n\n"
        + _deliverable_section(paths)
    )
    row = dict(attempt_id=attempt["attempt_id"], grader_model=grader, rep=rep, graded_at=now())
    c = complete(grader, GRADER_SYSTEM, user, max_tokens=16000)
    record_spend(con, phase, "grade", c.cost_usd, row["graded_at"])
    row["cost_usd"] = c.cost_usd
    try:
        items = _parse(c.text, ids)
    except (ValueError, json.JSONDecodeError) as e:
        items = [{"id": rid, "pass": False, "evidence": f"GRADER_PARSE_ERROR: {e}"} for rid in ids]
    row["items"] = items
    row.update(score(items, rubric))
    insert_grade(con, row)
    return row


def grade_batch(task_ids: list[str], grader: str, reps: int, phase: str, models: list[str] | None):
    df = load_gdpval().set_index("task_id", drop=False)
    con = connect()
    q = "SELECT * FROM attempts WHERE task_id IN (%s)" % ",".join("?" * len(task_ids))
    params = list(task_ids)
    if models:
        q += " AND model IN (%s)" % ",".join("?" * len(models)); params += models
    attempts = con.execute(q, params).fetchall()
    done = con.execute("SELECT attempt_id, rep FROM grades WHERE grader_model=?", (grader,)).fetchall()
    done = {(r[0], r[1]) for r in done}
    todo = [(a, rep) for a in attempts for rep in range(reps) if (a["attempt_id"], rep) not in done]
    for i, (a, rep) in enumerate(todo, 1):
        task = df.loc[a["task_id"]]
        if a["failure_mode"] != "ok":
            # Nothing to grade; record a zero so the attempt counts as a fail in the economics.
            row = dict(attempt_id=a["attempt_id"], grader_model=grader, rep=rep, graded_at=now(),
                       cost_usd=0.0, items=[], points=0.0,
                       max_points=sum(s["score"] for s in task.rubric if s["score"] > 0),
                       share=0.0, penalties_hit=0)
            insert_grade(con, row); tag = f"auto-zero ({a['failure_mode']})"
        else:
            r = grade_attempt(con, a, task, grader, rep, phase)
            tag = f"share={r['share']:.2f} pen={r['penalties_hit']} ${r['cost_usd']:.3f}"
        print(f"[{i}/{len(todo)}] {a['attempt_id'][:60]:60} rep={rep} {tag}  phase spend ${phase_spend(con, phase):.2f}", flush=True)


def agreement(con, grader: str) -> dict:
    """Per-item agreement across reps: fraction of (attempt,item) where all reps agree."""
    rows = con.execute("SELECT attempt_id, rep, items FROM grades WHERE grader_model=? AND items != '[]'", (grader,)).fetchall()
    by_attempt: dict[str, list[list[dict]]] = {}
    for r in rows:
        by_attempt.setdefault(r["attempt_id"], []).append(json.loads(r["items"]))
    agree = total = 0
    for reps in by_attempt.values():
        if len(reps) < 2:
            continue
        for idx in range(len(reps[0])):
            votes = {rep[idx]["pass"] for rep in reps}
            total += 1; agree += (len(votes) == 1)
    return {"attempts": len(by_attempt), "items_compared": total, "unanimous_share": agree / total if total else None}
