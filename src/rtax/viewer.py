"""Static HTML viewer generated from the run database. Output: runs/site/.

Home page: the two tasks used in the study first, then the October pilot tasks.
Task pages: what the task asks, the expert's answer, results per model, every attempt with
its usability verdict, AI-grader verdict and downloadable files.
Attempt pages: verdict card and downloads on top; grades, deliverable text and raw output below.
"""
from __future__ import annotations

import html
import json
import shutil

import pandas as pd

from .data import ROOT, DERIVED, load_gdpval
from .db import connect
from .render import describe_file

SITE = ROOT / "runs" / "site"
FILES = SITE / "files"

STUDY = {
    "b39a5aa7-cd1b-47ad-b249-90afd22f8f21": dict(
        label="Task A", title="Orchestra labor-cost model",
        asks=("Build an Excel model of what a new union contract costs for an orchestra of 103 musicians: "
              "compensation by pay type and by quarter for the current year, input cells for renegotiated terms, "
              "and projections for the next two years with year-over-year growth."),
        expert="The expert's workbook puts current-year total compensation at <b>$16,220,885</b>.",
        usable_rule=("Usable means the workbook recalculates without formulas that point to missing sheets, "
                     "and its current-year total is within 3% of the expert's $16,220,885.")),
    "b78fd844-db76-448e-a783-5e9877cb74c2": dict(
        label="Task B", title="Capital-budgeting board memo",
        asks=("Write a board report (15 pages max) evaluating two projects, a $50M emerging-market expansion and a "
              "$40M R&D bet with a 30% chance of failure, at a 9% WACC. Give directional NPV/IRR, recommend one, "
              "set out its risks, and propose how to split $100M across both."),
        expert="The expert recommends <b>Project B</b> and splits <b>$40M B / $50M A / $10M reserve</b>.",
        usable_rule=("Usable means at most 15 pages, uses the 9% WACC and the $100M, and recommends a named project. "
                     "<i>Usable as delivered</i> additionally means no invented NPV/IRR point estimates, which the "
                     "prompt explicitly asks for.")),
}
MODEL_ORDER = ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5", "claude-fable-5-1"]
MODEL_NAME = {"claude-haiku-5-5": "Haiku 5.5", "claude-sonnet-5-5": "Sonnet 5.5",
              "claude-opus-5-5": "Opus 5.5", "claude-fable-5-1": "Fable 5.1"}
PHASE_NAME = {"main": "64K run", "robust": "128K re-run", "pilot": "pilot"}
OUTCOME = {"ok": "Delivered", "truncated": "Ran out of room", "refusal": "Refused", "empty": "Empty output",
           "format_error": "Unreadable output", "render_error": "Could not build file",
           "api_error": "API error", "timeout": "Timed out"}

CSS = """
:root{--bg:#fafaf9;--fg:#1c1917;--mut:#6b6763;--line:#e7e5e4;--card:#fff;--soft:#f3f2f0;--ok:#15803d;--okbg:#e8f5ec;
--bad:#b91c1c;--badbg:#fdecec;--warn:#a16207;--warnbg:#fdf6e3;--acc:#1d4ed8;--accbg:#e8effd}
@media(prefers-color-scheme:dark){:root{--bg:#161514;--fg:#f0efec;--mut:#a29e98;--line:#2e2c2a;--card:#1f1e1c;--soft:#262422;
--ok:#5fc47f;--okbg:#17301f;--bad:#ff7b73;--badbg:#3a1a18;--warn:#e0b44c;--warnbg:#33290f;--acc:#7aa2f7;--accbg:#1b2540}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.55 -apple-system,system-ui,sans-serif}
main{max-width:1120px;margin:0 auto;padding:24px 16px 80px}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
h1{font-size:24px;margin:4px 0 6px;line-height:1.25}h2{font-size:18px;margin:32px 0 10px}h3{font-size:15px;margin:0 0 6px}
.mut{color:var(--mut)}.small{font-size:13px}.crumb{font-size:13px;color:var(--mut);margin-bottom:8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:820px){.cards{grid-template-columns:1fr}}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-size:12px;font-weight:600;vertical-align:middle}
.b-study{background:var(--accbg);color:var(--acc)}.b-ok{background:var(--okbg);color:var(--ok)}
.b-bad{background:var(--badbg);color:var(--bad)}.b-warn{background:var(--warnbg);color:var(--warn)}.b-mut{background:var(--soft);color:var(--mut)}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:none}th{font-weight:600;font-size:13px;color:var(--mut);background:var(--soft)}
.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.why{font-size:13px;color:var(--mut);max-width:360px}
pre{white-space:pre-wrap;word-break:break-word;background:var(--soft);padding:12px;border-radius:8px;font-size:13px;max-height:560px;overflow:auto;margin:8px 0}
details{border:1px solid var(--line);border-radius:10px;background:var(--card);margin:10px 0}
details>summary{cursor:pointer;padding:10px 14px;font-weight:600}details>div{padding:0 14px 12px}
.btn{display:inline-block;padding:7px 12px;border:1px solid var(--line);border-radius:8px;background:var(--soft);color:var(--fg);font-size:13px;margin:4px 6px 4px 0}
.btn:hover{text-decoration:none;border-color:var(--acc)}
.kv{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin-top:10px}
.kv div{background:var(--soft);border-radius:8px;padding:8px 10px}.kv b{display:block;font-size:16px}.kv span{font-size:12px;color:var(--mut)}
.verdicts{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
.verdicts .card{margin:0}
"""


def esc(x) -> str:
    return html.escape(str(x))


def page(title: str, body: str, depth: int = 0) -> str:
    root = "../" * depth
    return (f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>{esc(title)}</title><style>{CSS}</style></head><body><main>"
            f"<div class=crumb><a href='{root}index.html'>All tasks</a></div>{body}</main></body></html>")


def money(x, nd=2):
    return "" if x is None or pd.isna(x) else f"${x:,.{nd}f}"


def files_for(row) -> list[str]:
    """Copy an attempt's deliverables into site/files/ and return their served names."""
    out = []
    if isinstance(row.deliverable_path, str) and row.deliverable_path:
        for rel in json.loads(row.deliverable_path):
            src = ROOT / rel
            if src.exists():
                shutil.copy(src, FILES / src.name); out.append(src.name)
    return out


def ftype(name: str) -> str:
    return {".pdf": "PDF", ".xlsx": "Excel", ".docx": "Word", ".csv": "CSV", ".md": "Text"}.get(
        "." + name.rsplit(".", 1)[-1].lower(), "File")


def short_name(name: str) -> str:
    # files are named <task>__<model>__<arm>__<k>__<i>__<original name>
    return name.split("__")[-1] if name.count("__") >= 5 else name


def build_site(tau: float = 0.8):
    for d in (SITE, SITE / "task", SITE / "attempt", FILES):
        d.mkdir(parents=True, exist_ok=True)
    con = connect()
    df = load_gdpval().set_index("task_id", drop=False)
    a = pd.read_sql("SELECT * FROM attempts", con)
    g = pd.read_sql("SELECT * FROM grades", con)
    g["pass"] = (g.share >= tau) & (g.penalties_hit == 0)
    gagg = g.groupby("attempt_id").agg(reps=("rep", "count"), share=("share", "mean"),
                                       votes=("pass", "sum")).reset_index()
    gagg["grader_pass"] = gagg.votes * 2 > gagg.reps
    a = a.merge(gagg, on="attempt_id", how="left")
    refp = DERIVED / "reference_checks.json"
    ref = {c["attempt_id"]: c for c in json.loads(refp.read_text())["checks"]} if refp.exists() else {}
    a["usable"] = a.attempt_id.map(lambda x: ref.get(x, {}).get("usable"))
    a["usable_strict"] = a.attempt_id.map(lambda x: ref.get(x, {}).get("usable_strict"))
    a["reason"] = a.attempt_id.map(lambda x: ref.get(x, {}).get("reason", ""))
    a["files"] = [files_for(r) for r in a.itertuples()]
    spend = pd.read_sql("SELECT SUM(cost_usd) c FROM spend", con).c.iloc[0] or 0

    def mrank(m):
        return MODEL_ORDER.index(m) if m in MODEL_ORDER else 99

    # ------------------------------------------------------------------ index
    b = ["<h1>When Is AI Cheaper Than a Professional?</h1>",
         "<p class=mut>Run viewer for an independent study in economics. Four Claude models attempted two real finance "
         "tasks from OpenAI's GDPval benchmark, eight times each. Every attempt was checked against the expert's own "
         f"answer, and separately scored by an AI grader. {len(a)} attempts in the database, ${spend:,.2f} in API spend.</p>",
         "<h2>Tasks used in the study</h2><div class=cards>"]
    for tid, s in STUDY.items():
        sub = a[(a.task_id == tid) & (a.phase.isin(["main", "robust"]))]
        rows = []
        for m in sorted(sub.model.unique(), key=mrank):
            for ph in ("main", "robust"):
                x = sub[(sub.model == m) & (sub.phase == ph)]
                if not len(x):
                    continue
                u = int(x.usable.fillna(0).sum())
                rows.append(f"<tr><td>{MODEL_NAME.get(m, m)}{' <span class=small mut>(128K)</span>' if ph == 'robust' else ''}</td>"
                            f"<td class=num><span class='badge {'b-ok' if u else 'b-bad'}'>{u} / {len(x)}</span></td>"
                            + (f"<td class=num>{int(x.grader_pass.fillna(False).astype(bool).sum())} / {len(x)}</td>"
                               if x.reps.notna().any() else "<td class='num small mut'>not graded</td>") +
                            f"<td class=num>{money(x.cost_usd.mean())}</td></tr>")
        b.append(f"<div class=card><span class='badge b-study'>Used in study</span> <span class='mut small'>{s['label']}</span>"
                 f"<h3 style='margin-top:8px;font-size:18px'><a href='task/{tid}.html'>{s['title']}</a></h3>"
                 f"<p class='small mut'>{s['asks']}</p>"
                 f"<div class=tw><table><tr><th>Model</th><th class=num>Usable</th><th class=num>AI grader passed</th><th class=num>API $ / try</th></tr>"
                 f"{''.join(rows)}</table></div>"
                 f"<p class=small style='margin:10px 0 0'><a href='task/{tid}.html'>Open task, attempts and files →</a></p></div>")
    b.append("</div>")
    b.append("<h2>Other tasks</h2><p class='mut small'>October pilot: one Haiku attempt on each of these GDPval tasks, "
             "run before the study design was final. Not used in the paper.</p><div class=tw><table>"
             "<tr><th>Occupation</th><th>Sector</th><th class=num>Attempts</th><th>Outcome</th></tr>")
    for tid, grp in a[~a.task_id.isin(STUDY)].groupby("task_id"):
        t = df.loc[tid]
        oc = ", ".join(f"{OUTCOME.get(k, k).lower()} ×{v}" for k, v in grp.failure_mode.value_counts().items())
        b.append(f"<tr><td><a href='task/{tid}.html'>{esc(t.occupation)}</a></td><td class='mut small'>{esc(t.sector)}</td>"
                 f"<td class=num>{len(grp)}</td><td class='small mut'>{oc}</td></tr>")
    b.append("</table></div>")
    (SITE / "index.html").write_text(page("When Is AI Cheaper Than a Professional?", "\n".join(b)))

    # ------------------------------------------------------------------ task pages
    for tid, grp in a.groupby("task_id"):
        t = df.loc[tid]; s = STUDY.get(tid)
        title = f"{s['label']}: {s['title']}" if s else t.occupation
        b = [(f"<span class='badge b-study'>Used in study</span>" if s else "<span class='badge b-mut'>Pilot task</span>"),
             f"<h1>{esc(title)}</h1><p class='mut small'>GDPval · {esc(t.occupation)} · {esc(t.sector)} · "
             f"{len(t.rubric)} rubric items · expert deliverable: {esc(', '.join(x.split('/')[-1] for x in t.deliverable_list) or 'n/a')}</p>"]
        if s:
            b.append(f"<div class=card><h3>What the task asks</h3><p>{s['asks']}</p>"
                     f"<h3>Expert's answer</h3><p>{s['expert']}</p><h3>How usability is judged</h3><p class=mut>{s['usable_rule']} "
                     "This check is plain code, not an AI. Separately, an AI grader scored each attempt against the "
                     f"full rubric three times; it <i>passes</i> an attempt when most of its scores reach {tau:.0%} of the points.</p></div>")
            b.append("<h2>Results by model</h2><div class=tw><table><tr><th>Model</th><th>Run</th><th class=num>Attempts</th>"
                     "<th class=num>Delivered a file</th><th class=num>Usable</th><th class=num>Usable as delivered</th>"
                     "<th class=num>AI grader passed</th><th class=num>API $ / try</th><th class=num>Minutes / try</th></tr>")
            for (m, ph), x in sorted(grp.groupby(["model", "phase"]), key=lambda kv: (kv[0][1] != "main", mrank(kv[0][0]))):
                b.append(f"<tr><td><b>{MODEL_NAME.get(m, m)}</b></td><td class='small mut'>{PHASE_NAME.get(ph, ph)}</td>"
                         f"<td class=num>{len(x)}</td><td class=num>{int((x.failure_mode == 'ok').sum())}</td>"
                         f"<td class=num>{int(x.usable.fillna(0).sum())}</td><td class=num>{int(x.usable_strict.fillna(0).sum())}</td>"
                         + (f"<td class=num>{int(x.grader_pass.fillna(False).astype(bool).sum())}</td>" if x.reps.notna().any()
                            else "<td class='num small mut'>not graded</td>") +
                         f"<td class=num>{money(x.cost_usd.mean())}</td><td class=num>{x.latency_s.mean() / 60:.1f}</td></tr>")
            b.append("</table></div>")
        b.append(f"<details><summary>Full prompt given to the models</summary><div><pre>{esc(t.prompt)}</pre></div></details>")
        b.append("<h2>Every attempt</h2><div class=tw><table><tr><th>Model</th><th>Run</th><th class=num>#</th><th>Outcome</th>"
                 + ("<th>Usable?</th>" if s else "") + "<th>AI grader</th><th class=num>API $</th><th class=num>Min</th><th>Files</th><th></th></tr>")
        for r in grp.sort_values(["phase", "model", "k"], key=lambda c: c.map(mrank) if c.name == "model" else c).itertuples():
            aid = r.attempt_id.replace(":", "__")
            oc = OUTCOME.get(r.failure_mode, r.failure_mode)
            ocb = f"<span class='badge {'b-mut' if r.failure_mode == 'ok' else 'b-warn'}'>{oc}</span>"
            if s:
                if r.usable is None or pd.isna(r.usable):
                    uv = "<span class='badge b-mut'>n/a</span>"
                elif r.usable and r.usable_strict:
                    uv = "<span class='badge b-ok'>Usable as delivered</span>"
                elif r.usable:
                    uv = "<span class='badge b-ok'>Usable</span> <span class='badge b-warn'>needs edit</span>"
                else:
                    uv = "<span class='badge b-bad'>Not usable</span>"
                uv += f"<div class=why>{esc(r.reason)}</div>" if r.reason and not (r.usable and r.usable_strict) else ""
            gv = ("<span class=mut>not graded</span>" if pd.isna(r.reps) else
                  f"<span class='badge {'b-ok' if r.grader_pass else 'b-bad'}'>{'pass' if r.grader_pass else 'fail'}</span> "
                  f"<span class='small mut'>{r.share:.0%}</span>")
            fl = " ".join(f"<a class=btn href='../files/{esc(f)}' download>{ftype(f)}</a>" for f in r.files) or "<span class=mut>none</span>"
            b.append(f"<tr><td>{MODEL_NAME.get(r.model, r.model)}</td><td class='small mut'>{PHASE_NAME.get(r.phase, r.phase)}</td>"
                     f"<td class=num>{r.k + 1}</td><td>{ocb}</td>" + (f"<td>{uv}</td>" if s else "") +
                     f"<td>{gv}</td><td class=num>{money(r.cost_usd)}</td><td class=num>{(r.latency_s or 0) / 60:.1f}</td>"
                     f"<td>{fl}</td><td><a href='../attempt/{aid}.html'>Details →</a></td></tr>")
        b.append("</table></div>")
        rub = "".join(f"<tr><td class=num>{it['score']:+d}</td><td>{esc(it['criterion'])}</td></tr>" for it in t.rubric)
        b.append(f"<details><summary>Expert rubric ({len(t.rubric)} items)</summary><div><p class='small mut'>Written by the "
                 "expert who authored the task. Negative points are penalty items: the defect is present.</p>"
                 f"<div class=tw><table><tr><th class=num>Points</th><th>Criterion</th></tr>{rub}</table></div></div></details>")
        (SITE / "task" / f"{tid}.html").write_text(page(title, "\n".join(b), 1))

    # ------------------------------------------------------------------ attempt pages
    for r in a.itertuples():
        t = df.loc[r.task_id]; s = STUDY.get(r.task_id)
        tname = f"{s['label']}: {s['title']}" if s else t.occupation
        rub = {it["rubric_item_id"]: it for it in t.rubric}
        gg = g[g.attempt_id == r.attempt_id].sort_values("rep")
        b = [f"<div class=crumb><a href='../task/{r.task_id}.html'>← {esc(tname)}</a></div>",
             f"<h1>{MODEL_NAME.get(r.model, r.model)} · attempt {r.k + 1}</h1>"
             f"<p class='mut small'>{esc(tname)} · {PHASE_NAME.get(r.phase, r.phase)}</p>"]
        cards = []
        oc = OUTCOME.get(r.failure_mode, r.failure_mode)
        cards.append(f"<div class=card><span class=mut>Outcome</span><h3 style='margin-top:4px'>{oc}</h3>"
                     + ("<p class='small mut'>The model hit its output limit before finishing, so no file was produced.</p>"
                        if r.failure_mode == "truncated" else "") + "</div>")
        if s and r.usable is not None and not pd.isna(r.usable):
            lab = "Usable as delivered" if (r.usable and r.usable_strict) else ("Usable after a light edit" if r.usable else "Not usable")
            cls = "b-ok" if r.usable else "b-bad"
            cards.append(f"<div class=card><span class=mut>Reference check (vs. expert)</span><h3 style='margin-top:4px'>"
                         f"<span class='badge {cls}'>{lab}</span></h3><p class='small mut'>{esc(r.reason)}</p></div>")
        if not pd.isna(r.reps):
            cards.append(f"<div class=card><span class=mut>AI grader ({int(r.reps)} scorings)</span><h3 style='margin-top:4px'>"
                         f"<span class='badge {'b-ok' if r.grader_pass else 'b-bad'}'>{'Pass' if r.grader_pass else 'Fail'}</span> "
                         f"{r.share:.0%} of rubric points</h3><p class='small mut'>Scores per run: "
                         f"{', '.join(f'{x:.0%}' for x in gg.share)}</p></div>")
        b.append(f"<div class=verdicts>{''.join(cards)}</div>")
        if r.files:
            b.append("<h2>Files</h2><p>" + " ".join(
                f"<a class=btn href='../files/{esc(f)}' download>⬇ {ftype(f)}: {esc(short_name(f))}</a>"
                + (f" <a class=btn href='../files/{esc(f)}' target=_blank>Open in browser</a>" if f.lower().endswith(".pdf") else "")
                for f in r.files) + "</p>")
        b.append(f"<div class=kv><div><b>{money(r.cost_usd, 3)}</b><span>API cost</span></div>"
                 f"<div><b>{(r.latency_s or 0) / 60:.1f} min</b><span>time to generate</span></div>"
                 f"<div><b>{int((r.input_tokens or 0) + (r.cached_input_tokens or 0) + (r.cache_write_tokens or 0)):,}</b><span>input tokens (prompt + reference files)</span></div>"
                 f"<div><b>{r.output_tokens or 0:,}</b><span>output tokens (incl. reasoning)</span></div></div>")
        if isinstance(r.error, str) and r.error:
            b.append(f"<p class=small style='color:var(--bad)'>{esc(r.error)}</p>")
        if len(gg):
            reps = [json.loads(x) for x in gg["items"] if x != "[]"]
            if reps:
                rows = []
                for idx, rid in enumerate(rub):
                    votes = [rep[idx]["pass"] if idx < len(rep) else None for rep in reps]
                    cells = "".join(f"<td><span class='badge {'b-ok' if v else 'b-bad'}'>{'pass' if v else 'fail'}</span></td>"
                                    if v is not None else "<td></td>" for v in votes)
                    ev = reps[0][idx]["evidence"] if idx < len(reps[0]) else ""
                    rows.append(f"<tr><td class=num>{rub[rid]['score']:+d}</td><td>{esc(rub[rid]['criterion'])}</td>{cells}"
                                f"<td class='small mut'>{esc(ev)}</td></tr>")
                b.append(f"<details><summary>AI grader: item-by-item scores ({len(rub)} rubric items)</summary><div>"
                         "<p class='small mut'>Each column is one independent scoring. Evidence is the grader's quote from the "
                         "deliverable, from the first scoring.</p><div class=tw><table><tr><th class=num>Pts</th><th>Criterion</th>"
                         + "".join(f"<th>Run {i + 1}</th>" for i in range(len(reps))) + f"<th>Evidence</th></tr>{''.join(rows)}</table></div></div></details>")
        if isinstance(r.deliverable_path, str) and r.deliverable_path:
            for rel in json.loads(r.deliverable_path):
                p = ROOT / rel
                if not p.exists():
                    continue
                d = describe_file(p); text = d.pop("text")
                facts = " · ".join(f"{k}: {v}" for k, v in d.items() if k not in ("name", "bytes"))
                b.append(f"<details><summary>Deliverable text: {esc(short_name(d['name']))}</summary><div>"
                         f"<p class='small mut'>{esc(facts)}. This is the text the AI grader saw.</p><pre>{esc(text)}</pre></div></details>")
        if isinstance(r.raw_text_path, str) and r.raw_text_path and (ROOT / r.raw_text_path).exists():
            b.append(f"<details><summary>Raw model output</summary><div><pre>{esc((ROOT / r.raw_text_path).read_text())}</pre></div></details>")
        (SITE / "attempt" / f"{r.attempt_id.replace(':', '__')}.html").write_text(page(f"{tname}: attempt", "\n".join(b), 1))
    print(f"site written to {SITE}: {len(a)} attempts, {a.task_id.nunique()} tasks, {len(list(FILES.iterdir()))} files")
