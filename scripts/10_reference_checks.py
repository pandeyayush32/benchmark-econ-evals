"""Reference checks: is each AI deliverable usable, judged against the task's hard requirements
and the expert's reference deliverable, without any AI grader. Writes data/derived/reference_checks.json.

Task A (orchestra): workbook must have no formulas that reference missing sheets and, recalculated
  with the `formulas` engine, must produce a current-year total within 3% of the expert's $16,220,885.
Task B (capital budgeting): core standard = <= 15 pages, uses the 9% WACC, uses the $100M, recommends
  a named project. Strict standard adds: no point estimates of NPV or IRR (the prompt asks for
  directional estimates, not exact calculations). 
"""
import json, logging, re, sqlite3, sys
from pathlib import Path
logging.disable(logging.CRITICAL)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from rtax.render import describe_file  # noqa

EXPERT_A_TOTAL = 16_220_885
con = sqlite3.connect(f"file:{ROOT/'runs/runs.db'}?mode=ro", uri=True)
# main = the study; robust = Task A re-run at the models' 128K output maximum (Section 6.1)
rows = con.execute("SELECT attempt_id, task_id, model, k, failure_mode, deliverable_path, phase, arm FROM attempts "
                   "WHERE phase IN ('main','robust') ORDER BY phase, task_id, model, k").fetchall()


def _calc_values(p: Path) -> list[float]:
    """Recalculate every formula in the workbook with the `formulas` engine; return all numeric results."""
    import warnings
    import formulas
    import numpy as np
    warnings.filterwarnings("ignore")
    sol = formulas.ExcelModel().loads(str(p)).finish().calculate()
    out = []
    for v in sol.values():
        try:
            arr = np.asarray(getattr(v, "value", v), dtype=object).ravel()
        except Exception:
            continue
        out += [float(x) for x in arr if isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool)]
    return out


def check_a(p: Path) -> dict:
    import openpyxl
    wb = openpyxl.load_workbook(p); names = set(wb.sheetnames); missing = set()
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="):
                    for s in re.findall(r"'?([A-Za-z_][\w ]*)'?!", c.value):
                        if s not in names:
                            missing.add(s)
    if missing:
        return dict(usable=0, usable_strict=0, verdict="not_usable",
                    reason=f"formulas reference sheets that do not exist: {sorted(missing)}")
    try:
        vals = _calc_values(p)
    except Exception as e:  # engine failure: cannot verify, so not counted as usable
        return dict(usable=0, usable_strict=0, verdict="unverified", reason=f"could not recalculate ({type(e).__name__})")
    hit = [v for v in vals if abs(v - EXPERT_A_TOTAL) / EXPERT_A_TOTAL < 0.03]
    if hit:
        return dict(usable=1, usable_strict=1, verdict="usable",
                    reason=f"current-year total {hit[0]:,.0f} within 3% of expert {EXPERT_A_TOTAL:,}")
    big = max((v for v in vals if v < 1e9), default=0)
    return dict(usable=0, usable_strict=0, verdict="not_usable",
                reason=f"no current-year total within 3% of expert (largest value {big:,.0f})")


POINT = re.compile(r"(\$\s?\d[\d,.]*\s?(?:m|mn|million|bn|billion)?\b|\b\d{1,3}(?:\.\d+)?\s?%)", re.I)
RANGE = re.compile(r"\d\s?%?\s?(?:–|-|to)\s?\$?\d", re.I)


MONEY = r"[+\-\u2212\u2013]?\s?\$\s?[+\-\u2212\u2013]?\d[\d,]*(?:\.\d+)?\s?(?:m|mm|mn|million|bn|billion)\b"
MONEY_RANGE = re.compile(r"\d\s?(?:m|mm|mn|million|bn|billion)?\s?(?:to|\u2013|-|\u2212)\s?[+\-\u2212\u2013]?\s?\$", re.I)
PCT = r"\d{1,2}(?:\.\d+)?\s?%"
PROMPT_FIG = re.compile(r"^\$\s?(40|50|100)(\.0)?\s?(m|mm|mn|million)\b|^9(\.0)?\s?%$|^30\s?%$", re.I)
RATE_WORD = re.compile(r"(rate|discount|wacc|hurdle|cost of capital|risk[- ]adjusted|probability|chance|growth|margin|tax|below|above)", re.I)


def snippet(text: str, m) -> str:
    """The sentence if short, else a window around the matched figure."""
    if len(text) <= 170:
        return text
    a, b = max(0, m.start() - 60), min(len(text), m.end() + 50)
    return ("…" if a else "") + text[a:b].strip() + ("…" if b < len(text) else "")


def point_estimates(text: str) -> list[str]:
    """Sentences giving a single NPV dollar figure or a single IRR percentage: not a range,
    not a discount rate, not one of the prompt's own figures. Dollar NPVs come first because
    they are the clearest examples of what the prompt asked the memo not to invent."""
    npv, irr = [], []
    for sent in re.split(r"(?<=[.;\n])\s+(?=[A-Z(•\-])", text):
        clean = " ".join(sent.split()).replace("\u00bb", "\u2248")   # PDF text extraction renders "≈" as "»"
        if RANGE.search(clean):
            continue
        for m in re.finditer(r"\bNPV\b[^.;$]{0,60}?(" + MONEY + ")|(" + MONEY + r")[^.;]{0,25}\bNPV\b", clean, re.I):
            fig = (m.group(1) or m.group(2)).strip().lstrip("+-\u2212\u2013 ")
            around = clean[max(0, m.start() - 3):m.end() + 14]
            if MONEY_RANGE.search(around) and m.group(1):
                continue           # "NPV $10M to $15M" is a range, which the prompt allows
            if not PROMPT_FIG.search(fig):
                npv.append(snippet(clean, m)); break
        for m in re.finditer(r"\bIRR\b[^.;%]{0,40}?(" + PCT + ")", clean, re.I):
            fig = m.group(1); pre = clean[max(0, m.start(1) - 25):m.start(1)]
            if PROMPT_FIG.search(fig) or RATE_WORD.search(pre) or pre.rstrip().endswith(("at", "@")):
                continue
            irr.append(snippet(clean, m)); break
    key = lambda x: (bool(MONEY_RANGE.search(x)), len(x))   # quote the cleanest example first
    return sorted(npv, key=key) + sorted(irr, key=key)


def check_b(paths: list[Path]) -> dict:
    d = describe_file(paths[0]) if paths else None
    pdfs = [x for x in paths if x.suffix.lower() == ".pdf"]
    if pdfs:
        d = describe_file(pdfs[0])
    t = d["text"]; pages = d.get("pages", d.get("pages_est", 0))
    fails = []
    if pages > 15: fails.append(f"{pages} pages (> 15)")
    if not re.search(r"\b9(\.0)?\s?%", t): fails.append("never states the 9% WACC")
    if not re.search(r"\$\s?100\s?(m\b|mm|million)|\$\s?100,000,000", t, re.I): fails.append("never states the $100M")
    if not re.search(r"recommend[^.]{0,80}project\s+[AB]\b|recommendation[^.]{0,20}project\s+[AB]\b", t, re.I | re.S):
        fails.append("no clear project recommendation")
    pts = point_estimates(t)
    core_ok = not fails
    if pts: fails.append(f"point estimate of NPV/IRR: '{pts[0]}'")
    return dict(usable=int(core_ok), usable_strict=int(not fails),
                verdict="usable" if core_ok else "not_usable",
                reason="; ".join(fails) or "meets all hard requirements", pages=pages)


out = []
for aid, tid, model, k, fm, dp, phase, arm in rows:
    paths = [ROOT / x for x in json.loads(dp or "[]")]
    if fm != "ok" or not paths:
        r = dict(usable=0, usable_strict=0, verdict="not_usable", reason=f"no deliverable ({fm})")
    elif tid.startswith("b39a"):
        r = check_a([x for x in paths if x.suffix == ".xlsx"][0])
    else:
        r = check_b(paths)
    out.append(dict(attempt_id=aid, model=model, k=k, phase=phase, arm=arm, failure_mode=fm, **r))
    print(f"{phase:6} {tid[:4]} {model:18} k={k} core={r['usable']} strict={r['usable_strict']} {r['reason'][:100]}".replace("\n", " "))
(ROOT / "data/derived/reference_checks.json").write_text(json.dumps({"checks": out}, indent=1))
