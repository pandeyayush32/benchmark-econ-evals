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
details.help{margin:12px 0 4px;border:1px solid var(--line);border-radius:8px;padding:8px 14px}
details.help summary{cursor:pointer;font-weight:600}details.help table{margin-top:8px}details.help td:first-child{white-space:nowrap;font-weight:600;width:130px}
details.help p{margin:8px 0}
"""


GLOSSARY = {
    "summary": {
        "intro": ("This is the main result. For each model and each reliability target R it asks: what does one "
                  "<i>accepted</i> output really cost, once you pay for retries and for checking the work? "
                  "An attempt is accepted when the grader gives it a rubric share at or above the threshold shown "
                  "at the top of the page and no penalty item is triggered. Every number is a median across tasks."),
        "rows": [
            ("Model", "The model that generated the attempts in this row."),
            ("R", "The reliability a buyer demands: the probability that at least one accepted output comes back. "
                  "0.95 means a 95% chance."),
            ("Tasks", "How many tasks have at least one attempt from this model."),
            ("Feasible", "Share of those tasks where the model passed at least once, so a reliability target is reachable "
                         "at all. A task the model never passed cannot reach any R by retrying."),
            ("Naive", "Median cost of a single attempt, generation only. This is the number token prices imply."),
            ("Cost at R", "Median cost of getting one accepted output at reliability R: the number of attempts needed, "
                          "times the cost of one attempt plus the cost of grading it. Only feasible tasks count."),
            ("Tax", "Cost at R divided by Naive. The reliability tax. 10× means a dependable output costs ten times "
                    "what one attempt costs."),
            ("Median p", "Median per-task pass rate: accepted attempts divided by attempts. With one attempt per task "
                         "this is 0 or 1 for every task, so the table only becomes informative with several attempts."),
        ],
        "outro": ("Attempts needed is ceil(log(1−R) / log(1−p)). A task with p = 0.5 needs 1 attempt for R = 0.5, "
                  "3 for R = 0.8, 4 for R = 0.9 and 5 for R = 0.95."),
    },
    "tasks": {
        "intro": "One row per task that has been run. Click the occupation to open the task.",
        "rows": [
            ("Task", "The GDPval occupation the task was written for. Each task is a real work deliverable "
                     "written by a professional in that occupation."),
            ("Sector", "The industry sector of the occupation."),
            ("Attempts", "Total attempts on this task across all models."),
            ("Pass rate by model", "Per model: share of attempts accepted, and n = number of attempts."),
        ],
    },
    "attempts": {
        "intro": ("One row per attempt on this task. An attempt is one model call plus rendering of whatever it "
                  "produced into a file. Click the outcome to see the deliverable, the raw output and the grades."),
        "rows": [
            ("Model", "The model that produced the attempt."),
            ("k", "Attempt index, starting at 0. Attempts are independent draws from the same prompt."),
            ("Outcome", "What happened. <b>ok</b>: a deliverable was produced and graded. <b>truncated</b>: the model "
                        "hit its output limit before finishing. <b>refusal</b>: the model declined. <b>empty</b>: no "
                        "output. <b>format_error</b> / <b>render_error</b>: output could not be turned into a file. "
                        "<b>api_error</b> / <b>timeout</b>: the call failed. Anything other than ok scores zero."),
            ("Share", "Rubric points earned divided by the maximum points available, averaged over grader reps. "
                      "0.78 means the grader credited 78% of the rubric."),
            ("Pen", "Number of penalty items the grader found. Penalty items describe defects. Any penalty "
                    "makes the attempt unacceptable regardless of share."),
            ("Cost", "Generation cost of this attempt in dollars, from the token counts and list prices. "
                     "Grading cost is not included here."),
            ("Latency", "Wall-clock seconds from sending the request to receiving the full response."),
        ],
    },
    "rubric": {
        "intro": ("The task's rubric, written by the occupational expert who authored the task. The grader checks "
                  "each item against the deliverable."),
        "rows": [
            ("Points", "Positive points are earned when the item is satisfied. Negative points are penalty items: "
                       "the grader marks them when the defect is present, and one hit makes the attempt unacceptable."),
            ("Criterion", "What the deliverable must do or contain."),
        ],
    },
    "attempt": {
        "intro": ("Everything recorded for a single attempt: the header, the grades, the deliverable as the grader "
                  "saw it, and the raw model output."),
        "rows": [
            ("outcome", "Same meaning as on the task page. Only ok attempts are graded by the model grader."),
            ("in / cached / out", "Input tokens billed at full price, input tokens served from the prompt cache at a "
                                  "discount, and output tokens including hidden reasoning."),
            ("Grades", "One column per grader rep. Each rep is an independent grading call. Share per rep is the "
                       "rubric share that rep assigned. Acceptance uses a majority vote across reps."),
            ("Evidence", "The grader's quoted justification for its pass or fail on that item, from rep 0. "
                         "This is where to check whether the grader is right."),
            ("Deliverable", "The file the model's output was rendered into, with its mechanical facts (type, pages, "
                            "sheets, word count) and the extracted text. The grader sees exactly this."),
            ("Raw model output", "The unprocessed text the model returned, including the deliverable tags."),
        ],
    },
}


def help_box(key: str, label: str = "What do these columns mean?") -> str:
    gl = GLOSSARY[key]
    rows = "".join(f"<tr><td>{k}</td><td class=mut>{v}</td></tr>" for k, v in gl["rows"])
    outro = f"<p class=mut>{gl['outro']}</p>" if gl.get("outro") else ""
    return (f"<details class=help><summary>{label}</summary><p class=mut>{gl['intro']}</p>"
            f"<table>{rows}</table>{outro}</details>")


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
         f"${spend.cost.sum():.2f} spent. Acceptance rule: rubric share ≥ {tau} and no penalty item.</p>",
         "<details class=help><summary>How this works</summary><p class=mut>"
         "Each task is a real piece of professional work from OpenAI's GDPval benchmark, with a rubric written by the "
         "expert who authored it. We ask a model to do the task several times, render each answer into a file, and have "
         "a separate grader model score it against the rubric. From the pass rate per task we compute how many attempts "
         "a buyer would need to reach a reliability target R, and therefore what one dependable output costs. "
         "The ratio of that cost to the cost of a single attempt is the <b>reliability tax</b>.</p>"
         "<p class=mut>Pipeline: generate → render to docx / pdf / xlsx → grade → compute cost at R → this site.</p></details>"]
    if len(summ):
        b.append("<h2>Cost per accepted output, median across tasks</h2>" + help_box("summary") + "<table><tr><th>Model</th><th>R</th>"
                 "<th class=num>Tasks</th><th class=num>Feasible</th><th class=num>Naive</th><th class=num>Cost at R</th><th class=num>Tax</th><th class=num>Median p</th></tr>")
        for r in summ.itertuples():
            b.append(f"<tr><td>{r.model}</td><td>{r.R}</td><td class=num>{r.tasks}</td><td class=num>{r.feasible_share:.0%}</td>"
                     f"<td class=num>{fmt_money(r.median_naive)}</td><td class=num>{fmt_money(r.median_cost_R)}</td>"
                     f"<td class=num>{'' if pd.isna(r.median_tax) else f'{r.median_tax:.1f}×'}</td><td class=num>{r.median_p:.2f}</td></tr>")
        b.append("</table>")
    b.append("<h2>Tasks</h2>" + help_box("tasks") + "<table><tr><th>Task</th><th>Sector</th><th>Attempts</th><th>Pass rate by model</th></tr>")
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
             "<h2>Attempts</h2>" + help_box("attempts") + "<table><tr><th>Model</th><th>k</th><th>Outcome</th><th class=num>Share</th><th class=num>Pen</th><th class=num>Cost</th><th class=num>Latency</th></tr>"]
        for r in grp.sort_values(["model", "k"]).itertuples():
            gg = g[g.attempt_id == r.attempt_id]
            share = gg.share.mean() if len(gg) else float("nan")
            pen = gg.penalties_hit.max() if len(gg) else float("nan")
            cls = "ok" if r.failure_mode == "ok" else "bad"
            b.append(f"<tr><td>{r.model}</td><td>{r.k}</td><td><a class={cls} href='../attempt/{r.attempt_id.replace(':','__')}.html'>{r.failure_mode}</a></td>"
                     f"<td class=num>{'' if pd.isna(share) else f'{share:.2f}'}</td><td class=num>{'' if pd.isna(pen) else int(pen)}</td>"
                     f"<td class=num>{fmt_money(r.cost_usd)}</td><td class=num>{'' if pd.isna(r.latency_s) else f'{r.latency_s:.0f}s'}</td></tr>")
        b.append("</table><h2>Rubric</h2>" + help_box("rubric") + "<table>")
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
             + (f" · <span class=bad>{html.escape(str(r.error))}</span>" if isinstance(r.error, str) else "") + "</p>",
             help_box("attempt", "What am I looking at?")]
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
