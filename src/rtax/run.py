"""Attempt runner. Resumable, spend-capped, every outcome logged."""
from __future__ import annotations

import datetime as dt
import json
import os
import traceback
from pathlib import Path

from .data import ROOT, load_gdpval
from .db import connect, attempt_exists, insert_attempt, phase_spend, record_spend
from .prompting import build
from .providers import complete
from .render import render_all, FormatError

OUT = ROOT / "runs" / "outputs"


def cap_for(phase: str) -> float:
    return float(os.environ.get(f"RTAX_CAP_{phase.upper()}", "0") or 0)


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def run_attempt(con, task_row, model: str, k: int, phase: str, arm: str = "base",
                effort: str | None = None, max_tokens: int = 32000) -> dict:
    attempt_id = f"{task_row.task_id}:{model}:{arm}:{k}"
    if attempt_exists(con, attempt_id):
        return {"attempt_id": attempt_id, "skipped": True}

    cap = cap_for(phase)
    spent = phase_spend(con, phase)
    if cap and spent >= cap:
        raise RuntimeError(f"spend cap hit for phase {phase}: ${spent:.2f} >= ${cap:.2f}")

    system, user, meta = build(task_row)
    row = dict(attempt_id=attempt_id, task_id=task_row.task_id, model=model, arm=arm, k=k,
               phase=phase, started_at=now(), prompt_meta=meta, failure_mode="api_error")
    OUT.mkdir(parents=True, exist_ok=True)
    try:
        c = complete(model, system, user, max_tokens=max_tokens, effort=effort)
    except Exception as e:  # noqa: BLE001
        row["error"] = f"{type(e).__name__}: {e}"[:2000]
        insert_attempt(con, row)
        return row

    row.update(input_tokens=c.input_tokens, cached_input_tokens=c.cached_input_tokens,
               cache_write_tokens=c.cache_write_tokens, output_tokens=c.output_tokens,
               reasoning_tokens=c.reasoning_tokens, latency_s=c.latency_s,
               cost_usd=c.cost_usd, stop_reason=c.stop_reason)
    record_spend(con, phase, "generate", c.cost_usd, row["started_at"])

    raw = OUT / f"{attempt_id.replace(':', '__')}.md"
    raw.write_text(c.text)
    row["raw_text_path"] = str(raw.relative_to(ROOT))

    if c.stop_reason == "refusal":
        row["failure_mode"] = "refusal"
    elif c.stop_reason in ("max_tokens", "incomplete", "length"):
        row["failure_mode"] = "truncated"   # includes thinking that consumed the whole budget
    elif not c.text.strip():
        row["failure_mode"] = "empty"
    else:
        try:
            paths = render_all(c.text, OUT, attempt_id.replace(":", "__"))
            row["deliverable_path"] = json.dumps([str(p.relative_to(ROOT)) for p in paths])
            row["failure_mode"] = "ok"
        except FormatError as e:
            row["failure_mode"] = "format_error"; row["error"] = str(e)[:2000]
        except Exception as e:  # noqa: BLE001
            row["failure_mode"] = "render_error"; row["error"] = f"{type(e).__name__}: {e}"[:2000]
    insert_attempt(con, row)
    return row


def run_batch(task_ids: list[str], models: list[str], attempts: int, phase: str,
              arm: str = "base", effort: str | None = None, max_tokens: int = 32000):
    df = load_gdpval().set_index("task_id", drop=False)
    con = connect()
    total = len(task_ids) * len(models) * attempts
    done = 0
    for tid in task_ids:
        task = df.loc[tid]
        for model in models:
            for k in range(attempts):
                r = run_attempt(con, task, model, k, phase, arm, effort, max_tokens)
                done += 1
                tag = "skip" if r.get("skipped") else r["failure_mode"]
                cost = r.get("cost_usd") or 0
                print(f"[{done}/{total}] {task.occupation[:30]:30} {model:22} k={k} {tag:12} "
                      f"${cost:.3f}  phase spend ${phase_spend(con, phase):.2f}", flush=True)
