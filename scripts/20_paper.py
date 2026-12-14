"""Build the paper: runs/report/Pandey_When_Is_AI_Cheaper.docx"""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
import json as _json
_HV = ROOT / "data" / "human" / "human_vs_reference.json"
HV = _json.loads(_HV.read_text()) if _HV.exists() else None       # blind human review, if done


def _robust():
    """Task A re-run at the 128K output maximum (phase 'robust'): counts, cost, implied reviewed-AI hours."""
    import sqlite3, sys
    sys.path.insert(0, str(ROOT / "src"))
    from rtax.labor import expected_ai_human, jeffreys
    ref = [c for c in _json.loads((ROOT / "data/derived/reference_checks.json").read_text())["checks"] if c.get("phase") == "robust"]
    if not ref:
        return None
    con = sqlite3.connect(f"file:{ROOT/'runs/runs.db'}?mode=ro", uri=True)
    G = _json.loads((ROOT / "data/human/params.json").read_text())["global"]
    out = {}
    for m in ("claude-haiku-5-5", "claude-sonnet-5-5"):
        rs = [c for c in ref if c["model"] == m]
        if not rs:
            continue
        rows = con.execute("SELECT cost_usd, latency_s, failure_mode, output_tokens FROM attempts WHERE phase='robust' AND model=?", (m,)).fetchall()
        n = len(rs); ok = sum(c["failure_mode"] == "ok" for c in rs); use = sum(c["usable"] for c in rs)
        cost = sum(r[0] for r in rows) / len(rows); wait = sum(r[1] for r in rows) / len(rows) / 3600
        q = jeffreys(use, n); ok_rate = ok / n
        t_check = ok_rate * G["t_review_hours"] + (1 - ok_rate) * G["t_reject_failed_hours"]
        _, hrs = expected_ai_human(q, cost, G["t_prompt_hours"], t_check, wait, G["T_H_hours"], G["k_max"], 0.0)
        out[m] = dict(n=n, ok=ok, usable=use, cost=cost, hours=hrs,
                      broken=sum("do not exist" in c["reason"] for c in rs), unverified=sum(c["verdict"] == "unverified" for c in rs))
    return out


ROB = _robust()
if ROB:
    _h, _s = ROB.get("claude-haiku-5-5"), ROB.get("claude-sonnet-5-5")
    ROB_N = sum(v["n"] for v in ROB.values()); ROB_OK = sum(v["ok"] for v in ROB.values()); ROB_USE = sum(v["usable"] for v in ROB.values())
    ROB_BEST_H = min(v["hours"] for v in ROB.values())
    ROB_SAVE = 1 - ROB_BEST_H / 6.733
    ROB_LEVEL = "large" if ROB_SAVE >= 0.5 else ("partial" if ROB_SAVE >= 0.1 else "none")
    ROB_HELPS = ROB_LEVEL != "none"
    ROB_TEXT = (
        "Robustness. To test whether the output cap drove this result, I re-ran Haiku and Sonnet on Task A eight "
        "more times each at 128,000 output tokens, the largest output either model allows. "
        f"Haiku delivered {_h['ok']} of {_h['n']} workbooks and Sonnet {_s['ok']} of {_s['n']}; "
        f"{ROB_USE} of the {ROB_N} attempts passed the reference checks"
        + (f" ({sum(v['unverified'] for v in ROB.values())} of them only provisionally, because the formula engine could not fully evaluate them)" if sum(v['unverified'] for v in ROB.values()) else "")
        + (f", and {sum(v['broken'] for v in ROB.values())} of the delivered workbooks again referenced sheets that did not exist" if sum(v['broken'] for v in ROB.values()) else "")
        + f". Mean API cost per attempt was ${_h['cost']:.2f} for Haiku and ${_s['cost']:.2f} for Sonnet. "
        + (f"With these success rates, reviewed AI on Task A would take about {ROB_BEST_H:.1f} expected hours against "
           "6.7 for the professional alone, so a large part of the Task A failure is the output cap: given room to "
           "finish, the spreadsheet task moves toward the memo result." if ROB_LEVEL == "large" else
           f"With these success rates, reviewed AI on Task A would take about {ROB_BEST_H:.1f} expected hours against "
           f"6.7 for the professional alone, a saving of about {ROB_SAVE:.0%}, well short of the 63% on the memo. The "
           "output cap explains part of the Task A failure, but most workbooks that finished were still wrong: some "
           "referenced sheets that were never written, and others produced totals far from the expert's (one "
           "included only 8 of the 103 musicians)." if ROB_LEVEL == "partial" else
           f"With these success rates, reviewed AI on Task A would still take about {ROB_BEST_H:.1f} expected hours "
           "against 6.7 for the professional alone. Doubling the cap lets more attempts finish but does not make "
           "the finished workbooks reliably correct, so the Task A result is not an artifact of the 64,000-token limit."))
else:
    ROB_TEXT = None; ROB_HELPS = None
REP = ROOT / "runs" / "report"
OUTF = REP / "Pandey_When_Is_AI_Cheaper.docx"

d = Document()
for sec in d.sections:
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1)
st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.line_spacing = 1.15
for s_, sz in (("Heading 1", 13), ("Heading 2", 12), ("Title", 17)):
    h = d.styles[s_]; h.font.name = "Times New Roman"; h.font.size = Pt(sz); h.font.bold = True
    h.font.color.rgb = RGBColor(0, 0, 0); h.element.rPr.rFonts.set(qn("w:asciiTheme"), "") if False else None
    rf = h.element.rPr.find(qn("w:rFonts"))
    if rf is not None:
        for k in list(rf.attrib):
            if "Theme" in k: del rf.attrib[k]
        rf.set(qn("w:ascii"), "Times New Roman"); rf.set(qn("w:hAnsi"), "Times New Roman")
    h.paragraph_format.space_before = Pt(14 if s_ == "Heading 1" else 10); h.paragraph_format.space_after = Pt(4)
H2STYLE = d.styles["Heading 2"]; H2STYLE.font.italic = True

# page numbers, centered footer
fp = d.sections[0].footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    r_ = fp.add_run()
    if kind:
        el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), kind)
    else:
        el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = txt
    r_._r.append(el); r_.font.size = Pt(10)

cp = d.core_properties
cp.author = "Ayush Pandey"; cp.last_modified_by = "Ayush Pandey"
cp.title = "When Is AI Cheaper Than a Professional? Full-Cost Evidence from Two Finance Tasks"
cp.subject = "Independent Study in Economics"; cp.comments = ""; cp.keywords = ""; cp.category = ""


def P(text, italic=False, bold=False, align=None, size=None):
    p = d.add_paragraph(); r = p.add_run(text); r.italic = italic; r.bold = bold
    if size: r.font.size = Pt(size)
    p.alignment = align if align is not None else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(6)
    return p


def H1(t): d.add_heading(t, level=1)
def H2(t): d.add_heading(t, level=2)


def EQ(t):
    p = d.add_paragraph(); r = p.add_run(t); r.font.name = "Cambria Math"; r.italic = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER


def _shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_); tcPr.append(sh)


_TN = [0]


def TABLE(rows, caption=None, size=10):
    if caption:
        _TN[0] += 1
        cp_ = d.add_paragraph(); cp_.paragraph_format.space_before = Pt(6); cp_.paragraph_format.space_after = Pt(3)
        cp_.paragraph_format.keep_with_next = True
        r1 = cp_.add_run(f"Table {_TN[0]}. "); r1.bold = True; r1.font.size = Pt(10.5)
        r2 = cp_.add_run(caption); r2.font.size = Pt(10.5)
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = t.cell(i, j); c.text = ""
            para = c.paragraphs[0]; para.paragraph_format.space_after = Pt(0)
            r = para.add_run(str(v)); r.font.size = Pt(size); r.bold = i == 0
            if i == 0:
                _shade(c, "E7E6E6")
    d.add_paragraph().paragraph_format.space_after = Pt(2)


def FIG(path, caption):
    d.add_picture(str(path), width=Inches(6.5))
    d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    d.paragraphs[-1].paragraph_format.keep_with_next = True
    num, rest = caption.split(". ", 1)
    cp_ = d.add_paragraph(); cp_.paragraph_format.space_after = Pt(10)
    r1 = cp_.add_run(num + ". "); r1.bold = True; r1.font.size = Pt(10.5)
    r2 = cp_.add_run(rest); r2.font.size = Pt(10.5)


# ------------------------------------------------------------------ front matter
t = d.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("When Is AI Cheaper Than a Professional?\nFull-Cost Evidence from Two Finance Tasks"); r.bold = True; r.font.size = Pt(17)
P("Ayush Pandey", align=WD_ALIGN_PARAGRAPH.CENTER, size=12.5)
P("Independent Study in Economics · Supervisor: Professor Rizzo · December 2026", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11)

H1("Abstract")
P("Benchmarks report how often AI models produce acceptable work, but a firm deciding whether to replace "
  "or assist a professional needs the full cost of getting usable output: prompting, waiting, checking, "
  "correcting, and paying for attempts that fail, plus the expected cost of the errors that slip through. "
  "I build that full-cost comparison for two finance tasks from OpenAI's GDPval benchmark, a labor-cost model "
  "for a unionized orchestra and a capital-budgeting memo to a board. Four Claude models attempted each task "
  "eight times (64 attempts). Usability was judged against the task's hard requirements and the expert "
  "author's own deliverable, independently of the AI grader. Professional time is priced with GDPval's "
  "validated expert completion and review times and BLS median wages. Three results stand out. First, the "
  "wage at which AI becomes worthwhile is not the binding margin: when a professional reviews the output, API "
  "costs are so small that AI pays at any wage above a fraction of a cent per hour, provided review actually "
  "saves time. Second, the cost of errors decides which workflow is optimal: shipping AI output unchecked is "
  "cheapest only while an error costs less than about $140 (memo) to $380 (spreadsheet); above that, the "
  "required reliability rises to the professional's own and the optimum is professional review. Third, "
  "whether review saves time depends on the task. On the memo, review cuts expected time from 6.7 to 2.5 "
  "hours (−63%). On the spreadsheet, all 32 attempts were unusable under a 64,000-token output cap and AI "
  "assistance saves essentially nothing"
  + ("" if ROB_TEXT is None else
     (f"; at the models' 128,000-token maximum, {ROB_USE} of {ROB_N} re-run attempts were usable, so much of that failure is the cap"
      if ROB_LEVEL == "large" else
      f"; at the models' 128,000-token maximum, {ROB_USE} of {ROB_N} re-run attempts were usable, which narrows the gap but does not close it"
      if ROB_LEVEL == "partial" else
      "; doubling the cap to the models' 128,000-token maximum does not change that conclusion"))
  + ". An AI grader agreed with the reference checks on 78% of attempts and passed 9 unusable "
  "deliverables, so agreement among AI graders does not establish correctness.")

# ------------------------------------------------------------------ 1
H1("1. Introduction")
P("The question this study asks is whether a unit of professional work is cheaper when produced by a "
  "professional alone or by a professional using AI, holding the usability of the final output fixed. "
  "Recent benchmarks, most prominently GDPval (Patwardhan et al., 2025), measure how often frontier models "
  "produce deliverables that experts rate as good as or better than an expert's own. A win rate is not a "
  "cost, however. A firm pays for every attempt, including the ones that fail, and pays a professional to "
  "write prompts, wait, check the output, correct it, and fall back to doing the work when the AI does not "
  "deliver. It also bears the cost of any unusable work that is shipped.")
P("I therefore compare four ways of producing the same deliverable: (i) a professional alone; (ii) AI output "
  "shipped unchecked; (iii) AI output retried until an AI grader passes it, then shipped; and (iv) AI output "
  "reviewed by a professional, retried up to three times, with the professional doing the task alone if no "
  "attempt is usable. Each option has an expected cost that is linear in the wage and in the cost of an "
  "error. That structure gives the two economic results the study is built around: the break-even wage at "
  "which an AI workflow becomes cheaper than the professional alone, and how the cost of errors determines "
  "which workflow, and therefore which reliability level, is optimal.")
P("The contribution is a full-cost accounting that (a) counts failed attempts, review time and fallback "
  "labor rather than only successful outputs, (b) lets the consequences of errors set the required "
  "reliability instead of fixing it in advance, and (c) judges usability against the expert's reference "
  "answer rather than relying on an AI grader whose agreement with itself says nothing about correctness.")

# ------------------------------------------------------------------ 2
H1("2. Related Literature")
P("Experimental work finds large productivity effects of generative AI on well-specified knowledge tasks. "
  "Noy and Zhang (2023) report that access to ChatGPT cut the time college-educated professionals spent on "
  "writing tasks by about 40% and raised quality. Brynjolfsson, Li and Raymond (2025) find a 14% average "
  "productivity gain among customer-support agents, concentrated among less experienced workers. Dell'Acqua "
  "et al. (2023) describe a 'jagged frontier': consultants using AI were faster and better on tasks inside "
  "the model's capability, but less accurate on a task just outside it. The present study finds the same "
  "jaggedness between two tasks from the same occupation.")
P("At the macro level, Eloundou et al. (2024) estimate occupational exposure to large language models, and "
  "Acemoglu (2024) argues that aggregate gains depend on the share of tasks where AI is actually cost-"
  "saving, not merely exposed. This study is a micro-level input to that question: it measures cost saving "
  "on specific tasks once verification and failure are counted.")
P("The closest antecedent is GDPval's own speed and cost analysis (Patwardhan et al., 2025, Appendix A.2.4), "
  "which compares expert time with 'try once, then fix' and 'try n times, then fix' workflows using model "
  "win rates. I extend it in three ways: per-task success rates estimated from repeated attempts rather than "
  "a pooled win rate; an explicit error cost so that the required reliability is chosen, not assumed; and an "
  "AI-grader workflow evaluated against an independent correctness check. On automated grading, Zheng et al. "
  "(2023) show that LLM judges agree well with human preferences on open-ended chat but exhibit systematic "
  "biases; Section 6.2 shows why that agreement is not enough when the output must be correct.")

# ------------------------------------------------------------------ 3
H1("3. Tasks")
P("Both tasks come from GDPval's public gold set (220 tasks across 44 occupations), and both belong to the "
  "occupation 'Financial Managers'. Each was written by an industry expert, comes with reference files, an "
  "expert-authored rubric, and the expert's own completed deliverable. GDPval reports that experts needed "
  "404 minutes per task on average.")
TABLE(caption='The two tasks.', rows=[
    ["", "Task A: Orchestra labor cost", "Task B: Capital-budgeting memo"],
    ["Assignment", "Cost a new collective bargaining agreement for 103 musicians: compensation by type and quarter for the current year, input cells for renegotiated terms, and two-year projections with year-over-year growth.",
     "Evaluate two projects ($50M emerging-market expansion; $40M R&D with a 30% chance of failure) at a 9% WACC, give directional NPV/IRR, recommend one, set out risks and mitigations, and allocate $100M across both. Board report, at most 15 pages."],
    ["Deliverable", "Excel workbook", "PDF report"],
    ["Rubric items", "32", "51"],
    ["Expert reference", "Current-year total $16,220,885", "Recommends Project B; $40M B / $50M A / $10M reserve"],
])
P("Task A is labor economics in a literal sense: the deliverable is the cost of a labor contract. Task B is "
  "applied capital budgeting. Together they span a computation-heavy spreadsheet and a judgment-heavy memo.")

# ------------------------------------------------------------------ 4
H1("4. Cost Model")
P("Every option j has an expected cost per task that is linear in the professional's hourly wage w and in "
  "L, the cost to the firm of shipping an unusable deliverable:")
EQ("C_j(w, L) = a_j + b_j · w + e_j · L")
P("where a_j is the expected API spend, b_j the expected professional hours, and e_j the probability that "
  "an unusable deliverable is shipped.")
TABLE(caption='Expected cost components of each workflow.', rows=[
    ["Option", "API spend a", "Professional hours b", "Error probability e"],
    ["H: professional alone", "0", "T_H", "e_H"],
    ["AI shipped unchecked", "c", "t_p", "1 − q_s"],
    ["AI retried until AI grader passes", "(c + c_g) / g", "t_p", "1 − π"],
    ["AI reviewed by professional (≤ k tries, then alone)", "c · Σ(1−q)^(i−1)", "t_p + Σ(1−q)^(i−1)(t_w + t_r) + [1−(1−q)^k] t_e + (1−q)^k T_H", "e_H"],
])
P("Here c and c_g are the mean API costs of one generation and one grading; q_s is the share of attempts "
  "usable as delivered and q the share usable after a light edit; g is the AI grader's pass rate and π the "
  "share of grader-passed attempts that are usable as delivered; t_p, t_w, t_r and t_e are the times to "
  "prompt, wait, review and edit. The review time t_r applies to attempts that produce a deliverable; an "
  "attempt that produces nothing is rejected in two minutes.")
P("Break-even wage. Option j beats the professional alone when C_j < C_H, i.e. when")
EQ("w > w*_j(L) = [ (a_j − 0) + (e_j − e_H) · L ] / (T_H − b_j),   provided b_j < T_H.")
P("If an AI option does not save professional time (b_j ≥ T_H), it is never cheaper at any wage once its "
  "error disadvantage is positive. The break-even wage therefore rises linearly with the error cost for any "
  "option that is less reliable than the professional, with slope (e_j − e_H)/(T_H − b_j).")
P("Required reliability. For a given wage and error cost, the firm chooses the option with the lowest "
  "expected cost. Its reliability 1 − e_j is the reliability the consequences of error justify. As L rises, "
  "the optimum moves from cheap, unreliable workflows to reviewed workflows whose reliability equals the "
  "professional's.")
P("Small samples. With eight attempts per model and task, a raw success share of 0/8 or 8/8 would imply "
  "certainty. I estimate q, q_s and π as posterior means under a Jeffreys Beta(½, ½) prior, (k + ½)/(n + 1), "
  "and report a conservative variant that uses the lower bound of the 95% Wilson interval.")

# ------------------------------------------------------------------ 5
H1("5. Data and Measurement")
H2("5.1 AI attempts")
P("Four Anthropic models, from cheapest to most expensive, attempted each task eight times: Claude Haiku 5.5, "
  "Sonnet 5.5, Opus 5.5 and Fable 5.1 (list prices $0.10/$0.50, $2/$10, $4/$20 and $10/$50 per million "
  "input/output tokens). Each attempt received the expert's prompt and the full text of the reference files, "
  "with medium reasoning effort and a 64,000-token output limit. The limit was set after a pilot in which "
  "6 of 23 attempts were cut off at 32,000 tokens (in three of them the model's internal reasoning, which "
  "counts against the same limit, used up the entire budget), and it was held at 64,000 to keep the cost of "
  "a single attempt bounded: a Fable attempt that uses the whole limit costs about $3.20. A cap of this kind "
  "is also what a firm deploying AI sets in practice. It limits what the firm will pay for any one attempt, "
  "and attempts that hit the cap are still billed. Models returned the deliverable as "
  "structured text that a fixed renderer converted to .xlsx, .docx or .pdf, so every model faced the same "
  "file-production constraint. Tokens, latency, cost and failure mode were logged for every attempt. Total "
  "API spend for the study was $62, of which $53 was generation and $9 grading; the robustness re-run in Section 6.1 cost a further $5.")
H2("5.2 Usability")
P("Each of the 64 attempts was judged usable or not against the task's hard requirements and the expert's "
  "reference deliverable, using deterministic checks rather than an AI model:")
P("Task A. The workbook must contain no formulas that reference non-existent sheets and, recalculated with "
  "an open-source Excel formula engine, must produce a current-year total within 3% of the expert's "
  "$16,220,885.")
P("Task B. The core standard requires at most 15 pages, use of the 9% WACC and of the $100M budget, and a "
  "named project recommendation. The strict standard adds the prompt's explicit instruction to give "
  "'directional estimates, not exact calculations': the memo must not present point estimates of NPV or IRR. "
  "A memo that meets the core but not the strict standard is treated as usable after a 15-minute edit.")
if HV:
    P(f"As a check on these rules, a reviewer judged {HV['n']} of the deliverables blind, without knowing which "
      "model produced them or how the AI grader had scored them, against the same question: could this be "
      "handed to a manager as is or after minor edits? The sample contains every Task A workbook that was "
      "delivered and three Task B memos per model.")
H2("5.3 AI grader")
P("Separately, Claude Sonnet 5.5 graded every attempt against the full expert rubric three times. An attempt "
  "passes if the majority of the three gradings award at least 80% of rubric points with no penalty item "
  "triggered. Attempts that produced no deliverable receive zero.")
H2("5.4 Professional time and wage")
P("Professional time is priced with GDPval's validated expert measurements (Patwardhan et al., 2025, "
  "Appendix A.2.4): the mean expert completion time across the gold set, T_H = 404 minutes, and the mean "
  "expert time to review one model deliverable, t_r = 109 minutes. The benchmark wage is $53.60 per hour, "
  "the wage implied by GDPval's mean completion cost ($361 for 404 minutes) at BLS May 2024 median "
  "occupational wages. Prompting takes 15 minutes, a light edit 15 minutes, and the professional's own "
  "residual error rate is e_H = 5%; the professional allows k = 3 AI attempts before doing the task alone. "
  "Section 6.4 varies each of these.")
TABLE(caption='Parameters and sources.', rows=[
    ["Parameter", "Value", "Source"],
    ["Professional completion time T_H", "404 min (6.73 h)", "GDPval mean expert completion time"],
    ["Review of one AI deliverable t_r", "109 min", "GDPval mean expert review time"],
    ["Benchmark wage w₀", "$53.60/h", "GDPval completion cost ÷ time, BLS May 2024 medians"],
    ["Prompting t_p / light edit t_e", "15 min / 15 min", "Assumption, varied in §6.4"],
    ["Reject a run with no deliverable", "2 min", "Assumption"],
    ["Professional error rate e_H", "5%", "Assumption, 1–15% in §6.4"],
    ["AI tries before fallback k", "3", "As in GDPval 'try n times, then fix'"],
])

# ------------------------------------------------------------------ 6
H1("6. Results")
H2("6.1 What the AI produced")
TABLE(caption='AI attempts and usability by model (8 attempts per model and task).', rows=[
    ["Model", "API $ / attempt (A)", "Delivered (A)", "Usable (A)", "API $ / attempt (B)", "Usable core (B)", "Usable strict (B)"],
    ["Haiku 5.5", "$0.03", "0/8", "0/8", "$0.01", "8/8", "0/8"],
    ["Sonnet 5.5", "$0.57", "4/8", "0/8", "$0.14", "8/8", "0/8"],
    ["Opus 5.5", "$1.29", "0/8", "0/8", "$0.47", "0/8", "0/8"],
    ["Fable 5.1", "$3.23", "0/8", "0/8", "$0.83", "7/8", "0/8"],
])
P("Task A defeated every model. Twenty-eight of 32 attempts exhausted the 64,000-token output limit before "
  "finishing, because writing out a three-year, quarterly, 103-musician model cell by cell is long. Of the "
  "four Sonnet workbooks that were delivered, three contained formulas pointing to sheets that were never "
  "created, so they would display reference errors when opened, and the fourth included only 3 of the 103 "
  "musicians, giving a current-year total of about $0.5 million instead of $16.2 million. A failed Fable attempt still cost $3.23.")
P("This is a result about the task under this setup, in which the model has no spreadsheet software or code "
  "execution and may write at most 64,000 tokens, not a finding that AI cannot build payroll models. It is "
  "nonetheless the economically relevant result for a firm that caps what it spends per attempt: the firm "
  "faces exactly these failures and pays for every one of them.")
if ROB_TEXT:
    P(ROB_TEXT)
P("Task B was the opposite. Haiku and Sonnet met the core standard on all eight attempts and Fable on seven. "
  "Opus, despite being the second most expensive model, met it on none: every Opus memo ran 18 to 23 pages "
  "against a 15-page limit. Price is therefore a poor guide to usability. And no memo from any model met "
  "the strict standard: all 32 gave point estimates of NPV or IRR (for example, 'NPV ≈ +$27M') built on "
  "cash flows the models invented, although the prompt asked for directional estimates only.")
FIG(REP / "fig3_grader_vs_reference.png",
    "Figure 1. Attempts passed by the AI grader versus attempts usable by the reference checks, per model. "
    "No attempt on either task was usable as delivered under the strict standard.")

H2("6.2 Does the AI grader establish correctness?")
TABLE(caption='AI grader verdict against the reference checks, all 64 attempts.', rows=[
    ["", "Usable (core)", "Not usable", "Total"],
    ["AI grader: pass", "18", "9", "27"],
    ["AI grader: fail", "5", "32", "37"],
    ["Total", "23", "41", "64"],
])
P("The AI grader's three gradings agreed with one another on 83% of attempts, yet the grader agreed with "
  "the reference checks on only 78% (95% CI 67–86%). It passed nine unusable deliverables: all four "
  "delivered Sonnet workbooks (three with broken references and one covering 3 of 103 musicians), four of the over-length Opus memos and one over-length Fable "
  "memo. A 51-item rubric can be 80% satisfied by a document that fails the one requirement that matters. "
  "It also failed five usable memos. Under the strict standard, all 27 deliverables it passed were unusable "
  "as delivered, because each contained invented NPV or IRR figures. A firm that relied on the grader to "
  "ship work would have shipped an unusable deliverable 33% of the time on the core standard and every "
  "time on the strict one. Agreement among AI graders, or of a grader with itself, is not evidence of "
  "correctness.")
if HV:
    dis = HV["n"] - HV["agree"]
    P(f"The blind human review agreed with the reference checks on {HV['agree']} of {HV['n']} deliverables"
      + ("." if dis == 0 else f"; the {dis} disagreement{'s' if dis > 1 else ''} are listed in the replication files.")
      + (" The rule-based checks therefore track a person's judgment of usability closely, while the AI grader "
         "does not." if HV["agree"] / HV["n"] >= 0.8 else
         " The rule-based checks capture the hard requirements but not everything a person weighs, so the "
         "usability rates in Table 4 should be read with that caveat."))

H2("6.3 Break-even wage and the cost of errors")
P("Table 6 gives the expected professional hours and cost at the benchmark wage when errors are free "
  "(L = 0). Figure 2 shows how the break-even wage of each workflow changes with the error cost, and "
  "Figure 3 the expected cost of each workflow.")
TABLE(caption='Expected professional hours and cost per task at the benchmark wage, errors costless (L = 0).', rows=[
    ["Workflow (best model)", "Hours (A)", "Cost at $53.60/h, L=0 (A)", "Hours (B)", "Cost at $53.60/h, L=0 (B)"],
    ["Professional alone", "6.73", "$361", "6.73", "$361"],
    ["AI shipped unchecked", "0.25", "$13", "0.25", "$13"],
    ["AI reviewed by professional", "6.22 (Haiku)", "$334", "2.46 (Haiku/Sonnet)", "$132"],
    ["AI reviewed, Opus", "6.41", "$347", "11.25", "$604"],
])
FIG(REP / "fig1_break_even_wage.png",
    "Figure 2. Break-even wage of each AI workflow against the cost of shipping an unusable deliverable "
    "(log-log). An AI workflow is cheaper than the professional alone at wages above its line. Dotted line: "
    "benchmark wage.")
P("Result 1: the wage is rarely the binding margin. When a professional reviews the output, the API cost "
  "per task is a few cents to a few dollars while the time saved is measured in hours. The break-even wage "
  "of the reviewed workflow is $0.003 per hour on Task B and $0.18 per hour on Task A. Any professional "
  "wage clears it. What decides the comparison is whether review saves time at all.")
P("Result 2: error costs set the workflow and the required reliability. Shipping AI output unchecked costs "
  "$13 per task, but is usable as delivered on at most a small fraction of attempts, so its break-even wage "
  "rises by about $0.14 per hour for every dollar of error cost. It equals the benchmark wage at an error "
  "cost of about $390. In expected-cost terms (Figure 3), unchecked AI is the cheapest option only while an "
  "unusable deliverable costs the firm less than about $140 on Task B and $380 on Task A. Beyond those "
  "levels the optimum switches to professional review and the chosen reliability jumps from about 6% to the "
  "professional's 95%. For a board memo steering $100M or a budget for a $16M labor contract, plausible "
  "error costs are far above these thresholds, so the economically relevant comparison is reviewed AI "
  "against the professional alone. Retrying until the AI grader passes adds almost nothing over shipping "
  "unchecked, because the grader's passes are not reliably usable (Section 6.2).")
FIG(REP / "fig2_expected_cost.png",
    "Figure 3. Expected cost per task at the benchmark wage, by workflow, against the cost of shipping an "
    "unusable deliverable. Where the professional-review line lies below the dashed line, AI assistance "
    "saves money at every error cost.")
P("Result 3: the gain is task-specific, the 'jagged frontier'. On Task B, review by the professional "
  "replaces 6.7 hours of work with 2.5 hours (prompting, a 109-minute review, a short edit, and rare "
  "retries), a 63% saving worth about $229 per memo at the benchmark wage, at every error cost. On Task A, "
  "all 32 attempts failed, so the professional pays for prompting and attempts and then does the work "
  "anyway. The model still shows an expected saving of about half an hour, but only because the prior assigns "
  "a small chance of success to models that never succeeded; under the conservative estimates it disappears.")
P("Two further patterns matter for practice. First, failures that are visible are cheap and failures that "
  "look plausible are expensive. Haiku's Task A runs produced nothing, which takes two minutes to reject. "
  "Sonnet's produced workbooks that look complete and require a full review to discover broken references "
  "or a missing roster, "
  "so reviewing Sonnet on Task A (8.80 hours) is slower than doing the task alone. Second, an expensive "
  "model can be the most costly to supervise: because every Opus memo needs review and then fails a hard "
  "constraint, reviewed Opus on Task B takes 11.25 hours, more than the professional alone.")

H2("6.4 Sensitivity")
TABLE(caption='Sensitivity of the main results (error cost L = $10,000 where stated).', rows=[
    ["Variant", "Task A: cheapest at $53.60/h, L = $10,000", "Task B: cheapest at $53.60/h, L = $10,000", "Task B break-even wage (reviewed)"],
    ["Base case", "Reviewed AI (≈0.5 h saved)", "Reviewed AI (Haiku)", "$0.003/h"],
    ["Professional time × 0.5 (202 min)", "Professional alone", "Reviewed AI", "$0.015/h"],
    ["Professional time × 2 (808 min)", "Reviewed AI", "Reviewed AI", "$0.001/h"],
    ["Review time 30 min instead of 109", "Reviewed AI", "Reviewed AI", "$0.002/h"],
    ["Professional error rate 1% or 15%", "Reviewed AI", "Reviewed AI", "$0.003/h"],
    ["Conservative rates (Wilson lower bound)", "Professional alone", "Reviewed AI", "$0.005/h"],
])
P("The Task B conclusion is robust: reviewed AI is cheaper than the professional alone under every "
  "variant, and its break-even wage never exceeds two cents per hour. The Task A conclusion is fragile in the "
  "informative direction: the small saving vanishes if the expert would have finished in half the benchmark "
  "time or if success rates are estimated conservatively. The thresholds at which unchecked AI stops being "
  "optimal scale with the professional's wage and time and stay in the low hundreds of dollars throughout.")

# ------------------------------------------------------------------ 7
H1("7. Limitations")
P("Two tasks from one occupation cannot support claims about professions or the labor market; the purpose "
  "is to show how the full-cost answer depends on the task, and the two tasks give opposite answers. "
  "Professional time comes from GDPval's averages across its 220-task gold set rather than from times "
  "specific to these two tasks; Section 6.4 shows which conclusions survive halving or doubling it. The "
  "reference checks are deterministic and transparent but encode only the hard requirements; they do not "
  "judge the quality of the memo's reasoning, so 'usable' is a necessary rather than a sufficient condition. "
  "The models wrote deliverables as structured text rendered by a fixed converter, not with spreadsheet "
  "software or code execution"
  + (", and the Task A results hold for a 64,000-token output cap. " if ROB_TEXT is None else
     (". Raising the cap to the 128,000-token maximum moved Task A toward Task B (Section 6.1), and code "
      "execution could move it further. " if ROB_LEVEL == "large" else
      f". Raising the cap to the 128,000-token maximum made {ROB_USE} of {ROB_N} Task A attempts usable (Section 6.1); "
      "code execution, which would let a model build the workbook with a short program instead of writing every "
      "cell, is the remaining untested setting and could move Task A further toward Task B. " if ROB_LEVEL == "partial" else
      ". The Task A failure survived raising the cap to the 128,000-token maximum (Section 6.1); code execution, "
      "which would let a model build the workbook with a short program instead of writing every cell, is the "
      "remaining untested setting. "))
  + "Prices are list prices on the run date, eight attempts per cell leave wide "
  "intervals, and the error cost L is a free parameter that the firm, not the model, must supply.")

# ------------------------------------------------------------------ 8
H1("8. Conclusion")
P("Is AI labor cheaper than human labor? On these tasks, the answer depends almost entirely on time, not on "
  "wages or token prices. Once error costs exceed a few hundred dollars, which they do for any consequential "
  "finance deliverable, AI output must be reviewed by a professional, and AI is worthwhile exactly when "
  "reviewing it is faster than doing the work. That was true for the capital-budgeting memo, where reviewed "
  "AI cut expected cost by 63% at every error cost, and false for the labor-cost spreadsheet, where every "
  "attempt failed under the study's output cap and the professional ended up doing the work"
  + ("" if ROB_TEXT is None else
     (" (with the cap raised to the models' maximum, the gap narrows considerably)" if ROB_LEVEL == "large" else
      " (raising the cap to the models' maximum narrows this only partly)" if ROB_LEVEL == "partial" else
      " (raising the cap to the models' maximum did not change this)"))
  + ". Cheaper models were as usable as, or "
  "more usable than, expensive ones, and an AI grader was not a substitute for checking the work: it passed "
  "deliverables that were broken or violated the brief. For firms, the practical rule is to measure the "
  "review-to-completion time ratio and the visible-failure rate on their own tasks before counting on "
  "savings.")

# ------------------------------------------------------------------ refs
H1("References")
for ref in [
    "Acemoglu, D. (2024). The simple macroeconomics of AI. NBER Working Paper 32487.",
    "Brynjolfsson, E., Li, D., & Raymond, L. (2025). Generative AI at work. Quarterly Journal of Economics, 140(2), 889–942.",
    "Dell'Acqua, F., McFowland, E., Mollick, E., et al. (2023). Navigating the jagged technological frontier: Field experimental evidence of the effects of AI on knowledge worker productivity and quality. Harvard Business School Working Paper 24-013.",
    "Eloundou, T., Manning, S., Mishkin, P., & Rock, D. (2024). GPTs are GPTs: Labor market impact potential of LLMs. Science, 384(6702), 1306–1308.",
    "Noy, S., & Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. Science, 381(6654), 187–192.",
    "Patwardhan, T., et al. (2025). GDPval: Evaluating AI model performance on real-world economically valuable tasks. OpenAI.",
    "U.S. Bureau of Labor Statistics (2025). Occupational Employment and Wage Statistics, May 2024 national estimates.",
    "Zheng, L., Chiang, W.-L., Sheng, Y., et al. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. Advances in Neural Information Processing Systems 36.",
]:
    p = P(ref, size=10); p.paragraph_format.left_indent = Inches(0.3); p.paragraph_format.first_line_indent = Inches(-0.3)

H1("Appendix: Replication")
P("Code, prompts, raw outputs and the run database are in the project repository (benchmark-econ-evals). "
  "scripts/02_sample.py and data/derived/sample_econ2.csv define the tasks; ./rtax run and ./rtax grade "
  "produce the attempts and AI grades; scripts/10_reference_checks.py produces the usability verdicts; "
  "data/human/params.json holds every time and wage parameter with its source; python -m rtax.report and "
  "python -m rtax.figures produce every table and figure from those inputs.", size=10)

d.save(OUTF)
print("wrote", OUTF)
