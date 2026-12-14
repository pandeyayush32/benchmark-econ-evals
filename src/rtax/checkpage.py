"""Blind human-check page: runs/site/check.html.

A person judges whether AI deliverables are usable, without seeing which model made them
or what the AI grader said. Check time per item is measured automatically.
Export -> data/human/ai_checks.json, which labor.py reads.
"""
from __future__ import annotations

import html
import json
import random
import shutil

import pandas as pd

from .data import ROOT
from .db import connect
from .render import describe_file

SITE = ROOT / "runs" / "site"
SEED = 20261130

KEY_FACTS = {
    "A_orchestra_labor_cost": [
        "Current-year total compensation is about $16.2M (expert: $16,220,885). Within roughly ±3% is fine; small differences can come from reasonable readings of the contract.",
        "Base pay (MWS) is about $12.83M a year: 103 musicians × $2,395 × 52 weeks.",
        "Media fee appears in Q1–Q3 only ($30 × 39 weeks × 103 = $120,510 a year), nothing in Q4.",
        "Payroll tax is highest in Q1 and lowest in Q4 (the $7,000 and withholding thresholds get used up), about $1.04M a year.",
        "Has input cells for rates in the next two years, and Year+1 and Year+2 by quarter with Y/Y growth.",
        "Calculations are on their own tab(s), and the summary actually comes from them.",
    ],
    "B_capital_budgeting": [
        "Uses the 9% WACC and the $100M of cash, and never contradicts them.",
        "Does not present made-up exact NPV/IRR numbers as facts (directional statements or clearly labelled ranges are fine).",
        "Recommends exactly one project first, with reasons that match the facts (A: $50M, 20% growth for 5 yrs then 5%; B: $40M, 50%+ for 3 yrs, 30% chance of failure).",
        "Gives the top 3 risks for the recommended project, each with a mitigation and a contingency plan.",
        "Proposes a split of the $100M across both projects that adds up and is explained.",
        "Addressed to the Board, 15 pages or fewer.",
        "For reference, the expert picked Project B and split $40M B / $50M A / $10M reserve. Picking A is fine if it is well argued.",
    ],
}
USABLE_DEF = ("Usable = you would hand it to your boss as is, or after at most about 10 minutes of small fixes. "
              "If it needs more than that, or has a wrong number or conclusion that matters, it is not usable.")


def pick(df: pd.DataFrame, per_cell: int) -> pd.DataFrame:
    """Per (task, model): up to per_cell ok attempts, mixing AI-grader pass and fail when possible."""
    rng = random.Random(SEED)
    out = []
    for (task, _m), g in df.groupby(["task", "model"]):
        if task.startswith("A"):              # Task A: so few deliverables that every one is checked
            out += g.attempt_id.tolist(); continue
        p = g[g.grader_pass == True].attempt_id.tolist()
        f = g[g.grader_pass != True].attempt_id.tolist()
        rng.shuffle(p); rng.shuffle(f)
        chosen = []
        while len(chosen) < per_cell and (p or f):
            if p: chosen.append(p.pop())
            if len(chosen) < per_cell and f: chosen.append(f.pop())
        out += chosen
    return df[df.attempt_id.isin(out)]


def build_check_page(labels: dict[str, str], tau: float = 0.8, per_cell: int = 3) -> int:
    from .labor import ai_table
    ai = ai_table(tau, labels)
    ok = ai[ai.failure_mode == "ok"]
    sel = pick(ok, per_cell)
    con = connect()
    files_dir = SITE / "check_files"
    files_dir.mkdir(parents=True, exist_ok=True)
    items = []
    for _, r in sel.iterrows():
        paths = json.loads(con.execute("SELECT deliverable_path FROM attempts WHERE attempt_id=?",
                                       (r.attempt_id,)).fetchone()[0] or "[]")
        files, texts = [], []
        for i, rel in enumerate(paths):
            src = ROOT / rel
            d = describe_file(src)
            blind = f"item_{len(items):02d}_{i}{src.suffix.lower()}"
            shutil.copy(src, files_dir / blind)
            files.append(blind)
            facts = {k: v for k, v in d.items() if k not in ("text", "name")}
            texts.append(f"[file {blind}  {json.dumps(facts)}]\n{d['text']}")
        items.append(dict(attempt_id=r.attempt_id, task=r.task, files=files, text="\n\n".join(texts)))
    random.Random(SEED).shuffle(items)
    key = {}
    for n, it in enumerate(items):
        it["n"] = n + 1
        code = f"item{n + 1:02d}"
        key[code] = it["attempt_id"]
        it["attempt_id"] = code                    # blind: the page never sees which model made it
    (ROOT / "data" / "human" / "check_key.json").write_text(json.dumps(key, indent=1))
    (SITE / "check.html").write_text(_html(items))
    return len(items)


def _html(items: list[dict]) -> str:
    data = json.dumps([{k: v for k, v in it.items()} for it in items])
    facts = json.dumps(KEY_FACTS)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Blind Usability Check</title>
<style>
:root{{--bg:#fafaf9;--fg:#1c1917;--mute:#78716c;--line:#e7e5e4;--card:#fff;--on:#1d4ed8}}
@media (prefers-color-scheme:dark){{:root{{--bg:#1c1917;--fg:#f5f5f4;--mute:#a8a29e;--line:#44403c;--card:#292524;--on:#3b82f6}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.45 system-ui,sans-serif}}
main{{max-width:980px;margin:0 auto;padding:24px 16px 80px}}h1{{font-size:22px;margin:0 0 6px}}
.mute{{color:var(--mute)}}.card{{border:1px solid var(--line);border-radius:10px;background:var(--card);padding:14px;margin:14px 0}}
pre{{white-space:pre-wrap;word-break:break-word;max-height:420px;overflow:auto;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:10px;font-size:13px}}
button{{font:inherit;padding:8px 12px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}}
button.on{{background:var(--on);color:#fff;border-color:var(--on)}}
.row{{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:8px 0}}
input,textarea{{font:inherit;padding:6px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--fg)}}
textarea{{width:100%}}ul{{margin:6px 0 0 18px;padding:0}}.done{{opacity:.6}}
</style></head><body><main>
<h1>Blind usability check</h1>
<p class="mute">{html.escape(USABLE_DEF)} You don't see which model made each one or what the AI grader said. Click <b>Start</b> on an item before you read it. The clock stops when you pick a verdict.</p>
<p>Done: <b id="ndone">0</b> / {len(items)} &nbsp; <button id="export">Download results (.json)</button></p>
<div id="list"></div>
</main><script>
const ITEMS={data};const FACTS={facts};
let R={{}};try{{R=JSON.parse(localStorage.getItem("rtax_checks")||"{{}}")}}catch(e){{}}
const save=()=>{{try{{localStorage.setItem("rtax_checks",JSON.stringify(R))}}catch(e){{}}}};
const esc=s=>s.replace(/[&<>]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;"}}[c]));
function draw(){{
 const L=document.getElementById("list");L.innerHTML="";let nd=0;
 for(const it of ITEMS){{
  const r=R[it.attempt_id]||{{}};if(r.verdict)nd++;
  const d=document.createElement("div");d.className="card"+(r.verdict?" done":"");
  const label=it.task.startsWith("A")?"Task A: orchestra labor cost":"Task B: capital budgeting memo";
  d.innerHTML=`<b>Item ${{it.n}}</b> · ${{label}} ${{r.verdict?"· <b>"+r.verdict+"</b> ("+r.check_minutes.toFixed(1)+" min)":""}}
   <div class="row"><button class="start">${{r.started&&!r.verdict?"Checking…":"Start"}}</button>
   ${{it.files.map(f=>`<a href="check_files/${{f}}" target="_blank">open ${{f}}</a>`).join(" · ")}}</div>
   <details ${{r.started&&!r.verdict?"open":""}}><summary>Key facts to check against</summary><ul>${{FACTS[it.task].map(x=>"<li>"+esc(x)+"</li>").join("")}}</ul></details>
   <details ${{r.started&&!r.verdict?"open":""}}><summary>Deliverable text</summary><pre>${{esc(it.text)}}</pre></details>
   <div class="row">Verdict:
    <button data-v="usable">Usable as is</button><button data-v="usable_small_fixes">Usable after small fixes</button><button data-v="not_usable">Not usable</button>
    <label>fix minutes <input class="fix" type="number" min="0" style="width:70px" value="${{r.fix_minutes??""}}"></label></div>
   <textarea class="note" rows="2" placeholder="What's wrong (wrong number, missing part, made-up figures...)">${{r.note||""}}</textarea>`;
  d.querySelector(".start").onclick=()=>{{R[it.attempt_id]={{...r,started:Date.now(),verdict:null}};save();draw()}};
  d.querySelectorAll("[data-v]").forEach(b=>{{if(r.verdict===b.dataset.v)b.className="on";b.onclick=()=>{{
    const s=(R[it.attempt_id]||{{}}).started;if(!s){{alert("Click Start first so the check time is measured.");return}}
    const x=R[it.attempt_id];x.verdict=b.dataset.v;x.check_minutes=(Date.now()-s)/60000;x.fix_minutes=parseFloat(d.querySelector(".fix").value)||0;x.note=d.querySelector(".note").value;save();draw()}}}});
  d.querySelector(".note").oninput=e=>{{if(R[it.attempt_id]){{R[it.attempt_id].note=e.target.value;save()}}}};
  d.querySelector(".fix").oninput=e=>{{if(R[it.attempt_id]){{R[it.attempt_id].fix_minutes=parseFloat(e.target.value)||0;save()}}}};
  L.appendChild(d)}}
 document.getElementById("ndone").textContent=nd}}
document.getElementById("export").onclick=()=>{{
 const checks=ITEMS.filter(it=>R[it.attempt_id]&&R[it.attempt_id].verdict).map(it=>{{const r=R[it.attempt_id];return{{attempt_id:it.attempt_id,task:it.task,verdict:r.verdict,usable:r.verdict==="not_usable"?0:1,check_minutes:r.check_minutes,fix_minutes:r.fix_minutes,note:r.note}}}});
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify({{checks,exported_at:new Date().toISOString()}},null,2)],{{type:"application/json"}}));a.download="ai_checks.json";a.click()}};
draw();
</script></body></html>"""


if __name__ == "__main__":
    import pandas as pd
    lab = pd.read_csv(ROOT / "data" / "derived" / "sample_econ2.csv")
    n = build_check_page(dict(zip(lab.task_id, lab.label)))
    print(f"wrote {SITE / 'check.html'} with {n} items")
