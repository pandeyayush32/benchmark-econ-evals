"""Static HTML viewer generated from the run database. Output: runs/site/."""
from __future__ import annotations

import html
import json
from pathlib import Path

import pandas as pd

from .data import ROOT, load_gdpval
from .db import connect
from .econ import build as econ_build, TAUS
from .render import describe_file

SITE = ROOT / "runs" / "site"

CSS = """
:root{--bg:#fff;--fg:#1a1a1a;--mut:#666;--line:#e3e3e3;--ok:#1b7f3b;--bad:#b3261e;--card:#f7f7f7}
@media(prefers-color-scheme:dark){:root{--bg:#141414;--fg:#eaeaea;--mut:#9a9a9a;--line:#2a2a2a;--ok:#5fc47f;--bad:#ff6b63;--card:#1e1e1e}}
body{margin:0;padding:24px 16px;background:var(--bg);color:var(--fg);font:15px/1.5 -apple-system,system-ui,sans-serif;max-width:1100px;margin:auto}
a{color:inherit}h1{font-size:22px;margin:0 0 4px}h2{font-size:17px;margin:28px 0 8px}.mut{color:var(--mut)}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:600}.num{text-align:right;font-variant-numeric:tabular-nums}
.ok{color:var(--ok);font-weight:600}.bad{color:var(--bad);font-weight:600}
pre{white-space:pre-wrap;background:var(--card);padding:12px;border-radius:6px;font-size:13px;max-height:600px;overflow:auto}
.card{background:var(--card);padding:12px 14px;border-radius:8px;margin:8px 0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:800px){.grid{grid-template-columns:1fr}}
.pill{display:inline-block;padding:1px 8px;border-radius:999px;background:var(--card);font-size:12px}
"""


def page(title: str, body: str, depth: int = 0) -> str:
    root = "../" * depth
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body>
<p class="mut"><a href="{root}index.html">Reliability tax runs</a></p>{body}</body></html>"""


def fmt_money(x):
    return "" if pd.isna(x) else f"${x:,.3f}"


def build_site(tau: float = 0.8):
    SITE.mkdir(parents=True, exist_ok=True)
    (SITE / "task").mkdir(exist_ok=True); (SITE / "attempt").mkdir(exist_ok=True)
    con = connect()
    df = load_gdpval().set_index("task_id", drop=False)
    a = pd.read_sql("SELECT * FROM attempts", con)
    g = pd.read_sql("SELECT * FROM grades", con)
    tm, reg, summ, ranks = econ_build(tau)

    # ---- index ----
    spend = pd.read_sql("SELECT phase, kind, SUM(cost_usd) cost, COUNT(*) n FROM spend GROUP BY 1,2", con)
    b = [f"<h1>Reliability tax runs</h1><p class='mut'>{len(a)} attempts, {len(g)} grades, "
         f"${spend.cost.sum():.2f} spent. Acceptance rule: rubric share ≥ {tau} and no penalty item.</p>"]
    if len(summ):
        b.append("<h2>Cost per accepted output, median across tasks</h2><table><tr><th>Model</th><th>R</th>"
                 "<th class=num>Tasks</th><th class=num>Feasible</th><th class=num>Naive</th><th class=num>Cost at R</th><th class=num>Tax</th><th class=num>Median p</th></tr>")
        for r in summ.itertuples():
            b.append(f"<tr><td>{r.model}</td><td>{r.R}</td><td class=num>{r.tasks}</td><td class=num>{r.feasible_share:.0%}</td>"
                     f"<td class=num>{fmt_money(r.median_naive)}</td><td class=num>{fmt_money(r.median_cost_R)}</td>"
                     f"<td class=num>{'' if pd.isna(r.median_tax) else f'{r.median_tax:.1f}×'}</td><td class=num>{r.median_p:.2f}</td></tr>")
        b.append("</table>")
    b.append("<h2>Tasks</h2><table><tr><th>Task</th><th>Sector</th><th>Attempts</th><th>Pass rate by model</th></tr>")
    for tid, grp in a.groupby("task_id"):
        t = df.loc[tid]
        pr = tm[tm.task_id == tid]
        cells = " ".join(f"<span class=pill>{r.model.replace('claude-','')}: {r.p:.0%} (n={r.n})</span>" for r in pr.itertuples())
        b.append(f"<tr><td><a href='task/{tid}.html'>{html.escape(t.occupation)}</a></td><td class=mut>{html.escape(t.sector)}</td>"
                 f"<td class=num>{len(grp)}</td><td>{cells}</td></tr>")
    b.append("</table>")
    (SITE / "index.html").write_text(page("Reliability tax runs", "\n".join(b)))

    # ---- task pages ----
    for tid, grp in a.groupby("task_id"):
        t = df.loc[tid]
        b = [f"<h1>{html.escape(t.occupation)}</h1><p class=mut>{html.escape(t.sector)} · {len(t.rubric)} rubric items · "
             f"deliverable: {', '.join(t.deliverable_list) or 'n/a'}</p>",
             f"<h2>Prompt</h2><pre>{html.escape(t.prompt)}</pre>",
             "<h2>Attempts</h2><table><tr><th>Model</th><th>k</th><th>Outcome</th><th class=num>Share</th><th class=num>Pen</th><th class=num>Cost</th><th class=num>Latency</th></tr>"]
        for r in grp.sort_values(["model", "k"]).itertuples():
            gg = g[g.attempt_id == r.attempt_id]
            share = gg.share.mean() if len(gg) else float("nan")
            pen = gg.penalties_hit.max() if len(gg) else float("nan")
            cls = "ok" if r.failure_mode == "ok" else "bad"
            b.append(f"<tr><td>{r.model}</td><td>{r.k}</td><td><a class={cls} href='../attempt/{r.attempt_id.replace(':','__')}.html'>{r.failure_mode}</a></td>"
                     f"<td class=num>{'' if pd.isna(share) else f'{share:.2f}'}</td><td class=num>{'' if pd.isna(pen) else int(pen)}</td>"
                     f"<td class=num>{fmt_money(r.cost_usd)}</td><td class=num>{'' if pd.isna(r.latency_s) else f'{r.latency_s:.0f}s'}</td></tr>")
        b.append("</table><h2>Rubric</h2><table>")
        for it in t.rubric:
            b.append(f"<tr><td class=num>{it['score']:+d}</td><td>{html.escape(it['criterion'])}</td></tr>")
        b.append("</table>")
        (SITE / "task" / f"{tid}.html").write_text(page(t.occupation, "\n".join(b), 1))

    # ---- attempt pages ----
    for r in a.itertuples():
        t = df.loc[r.task_id]
        rub = {it["rubric_item_id"]: it for it in t.rubric}
        gg = g[g.attempt_id == r.attempt_id].sort_values("rep")
        b = [f"<h1>{html.escape(t.occupation)} · {r.model} · attempt {r.k}</h1>",
             f"<p class=mut>outcome <b>{r.failure_mode}</b> · cost {fmt_money(r.cost_usd)} · in {r.input_tokens or 0} + cached {r.cached_input_tokens or 0} · out {r.output_tokens or 0} · {r.latency_s or 0:.0f}s"
             + (f" · <span class=bad>{html.escape(str(r.error))}</span>" if isinstance(r.error, str) else "") + "</p>"]
        if len(gg):
            reps = [json.loads(x) for x in gg["items"] if x != "[]"]
            b.append(f"<h2>Grades</h2><p class=mut>share per rep: {', '.join(f'{s:.2f}' for s in gg.share)} · penalties hit: {', '.join(str(int(p)) for p in gg.penalties_hit)}</p>")
            if reps:
                b.append("<table><tr><th class=num>Pts</th><th>Criterion</th>" + "".join(f"<th>Rep {i}</th>" for i in range(len(reps))) + "<th>Evidence (rep 0)</th></tr>")
                for idx, rid in enumerate(rub):
                    votes = [rep[idx]["pass"] if idx < len(rep) else None for rep in reps]
                    cells = "".join(f"<td class={'ok' if v else 'bad'}>{'pass' if v else 'fail'}</td>" if v is not None else "<td></td>" for v in votes)
                    ev = reps[0][idx]["evidence"] if idx < len(reps[0]) else ""
                    b.append(f"<tr><td class=num>{rub[rid]['score']:+d}</td><td>{html.escape(rub[rid]['criterion'])}</td>{cells}<td class=mut>{html.escape(ev)}</td></tr>")
                b.append("</table>")
        if isinstance(r.deliverable_path, str) and r.deliverable_path:
            b.append("<h2>Deliverable</h2>")
            for rel in json.loads(r.deliverable_path):
                d = describe_file(ROOT / rel); text = d.pop("text")
                b.append(f"<div class=card><b>{html.escape(d['name'])}</b> <span class=mut>{html.escape(json.dumps({k:v for k,v in d.items() if k!='name'}))}</span></div><pre>{html.escape(text)}</pre>")
        if isinstance(r.raw_text_path, str) and r.raw_text_path:
            b.append(f"<h2>Raw model output</h2><pre>{html.escape((ROOT / r.raw_text_path).read_text())}</pre>")
        (SITE / "attempt" / f"{r.attempt_id.replace(':','__')}.html").write_text(page(f"{t.occupation} attempt", "\n".join(b), 1))
    print(f"site written to {SITE}: {len(a)} attempts, {a.task_id.nunique()} tasks")
