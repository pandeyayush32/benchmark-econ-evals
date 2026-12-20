# When Is AI Cheaper Than a Professional?

Independent study in economics (advisor: Prof. Michael Rizzo), fall 2026. Author: Ayush Pandey.

**Question.** Is a unit of professional work cheaper when a professional does it alone, or when a professional uses AI, once you count everything: prompting, waiting, checking, correcting, attempts that fail, professional time, and the cost of errors that slip through?

**Paper:** [`paper/Pandey_When_Is_AI_Cheaper.docx`](paper/Pandey_When_Is_AI_Cheaper.docx). Figures and result tables are next to it in `paper/`.

## What was done

1. **Two real finance tasks** from OpenAI's [GDPval](https://huggingface.co/datasets/openai/gdpval) benchmark, both from the occupation *Financial Managers*. Each comes with an expert-written prompt, reference files, a rubric and the expert's own finished deliverable.
   - **Task A, orchestra labor cost** (`b39a5aa7…`): an Excel model of compensation under a new union contract for 103 musicians, by quarter, with two-year projections. The expert's current-year total is $16,220,885.
   - **Task B, capital budgeting** (`b78fd844…`): a board memo of at most 15 pages that evaluates a $50M and a $40M project at a 9% WACC, recommends one, and allocates $100M.
2. **AI attempts.** Four Claude models (Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.1) attempted each task 8 times with a 64K-token output cap: 64 attempts. Task A was re-run 8 more times for Haiku and Sonnet at the 128K maximum (16 attempts). Every attempt's tokens, latency, API cost, failure mode and output file are logged.
3. **Usability checks without AI.** `scripts/10_reference_checks.py` judges each attempt against the task's hard requirements and the expert's deliverable:
   - Task A: the workbook is fully recalculated, and its total must be within 3% of the expert's figure.
   - Task B: page limit, 9% WACC, $100M, a named recommendation; the strict standard adds no invented NPV/IRR point estimates.
4. **AI grader.** Sonnet 5.5 scored every attempt against the full expert rubric three times, to compare with the usability checks.
5. **Cost model.** `src/rtax/labor.py` compares four workflows (professional alone; AI shipped unchecked; AI retried until the AI grader passes; AI reviewed by the professional with fallback). Each has expected cost `a + b·wage + e·error_cost`. The model yields the break-even wage and the cheapest workflow at each error cost.

## Where every number comes from

| Source | What | Where in the repo |
|---|---|---|
| **Measured in this study** | All 80 AI attempts on the two tasks: cost, tokens, latency, failure mode, output files | `runs/runs.db` (table `attempts`), `runs/outputs/` |
| **Measured in this study** | Usability verdict for every attempt against the expert reference | `data/derived/reference_checks.json` |
| **Measured in this study** | AI grader scores (3 reps per attempt, per rubric item with evidence) | `runs/runs.db` (table `grades`) |
| **GDPval benchmark** (Patwardhan et al. 2025, App. A.2.4) | Professional completion time 404 min; review time for one AI deliverable 109 min; wage $53.60/h (GDPval cost ÷ time, BLS May 2024 medians) | `data/human/params.json` |
| **Assumption** | Prompting 15 min, light edit 15 min, rejecting an empty run 2 min, professional error rate 5%, 3 AI tries before fallback. All varied in the paper's sensitivity section. | `data/human/params.json` |

The professional times are GDPval's published averages across its 220-task gold set. They were not measured on these two tasks in this repository. See `data/human/README.md`.

## Headline results

| | Task A (spreadsheet) | Task B (memo) |
|---|---|---|
| Usable, 64K cap | 0 / 32 (28 hit the output limit; the 4 delivered workbooks had broken or wrong totals) | Haiku 8/8, Sonnet 8/8, Fable 7/8, Opus 0/8 (every Opus memo was 18–23 pages) |
| Usable, 128K re-run | 3 / 16 (Haiku 2, Sonnet 1) | not re-run |
| Usable as delivered (strict) | same as above | 0 / 32: every memo gives invented NPV/IRR point estimates |
| AI grader | passed several unusable workbooks | passed over-length and rule-breaking memos |

- **The wage is not the binding margin.** Reviewed AI costs cents to dollars in API fees, so it pays at any wage whenever review is faster than doing the task.
- **Error cost decides the workflow.** Unchecked AI is cheapest only while an error costs less than a few hundred dollars. Above that, professional review is optimal.
- **The gain depends on the task.** On Task B, expected professional time falls from 6.7 to about 2.5 hours. On Task A there is essentially no saving.

## Repository layout

```
paper/                 the paper (.docx), figures, result tables
src/rtax/              library: data loading, prompting, rendering, providers, run harness, grader,
                       labor.py (cost model), report.py, figures.py, viewer.py, checkpage.py
scripts/               00–02 build the task sample; 10_reference_checks.py usability verdicts;
                       11_human_check.py scores a blind human review if one is done; 20_paper.py builds the paper
data/derived/          task universe, samples, price sheet, reference_checks.json
data/human/            params.json (times, wage, assumptions, with sources); see its README
runs/runs.db           SQLite: attempts, grades, spend
runs/outputs/          every model's raw output and rendered deliverable (.md, .xlsx, .docx, .pdf)
runs/report/           generated tables and figures
runs/site/             static viewer of every task, attempt and grade (open runs/site/index.html)
tools/timer.html       stopwatch for timing human sessions (see data/human/README.md)
data/raw/              GDPval parquet and reference files (gitignored; scripts/00_fetch_gdpval.py re-downloads)
```

`runs/` also contains the October pilot (23 single Haiku attempts on other GDPval tasks, phase `pilot`), which predates this design and is not used in the paper.

## Reproduce

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env                       # ANTHROPIC_API_KEY, only needed to generate new attempts
python scripts/00_fetch_gdpval.py          # downloads GDPval into data/raw/

# analysis from the committed run database (no API calls):
python scripts/10_reference_checks.py
PYTHONPATH=src python -m rtax.report
PYTHONPATH=src python -m rtax.figures
python scripts/20_paper.py

# browse every attempt:
./rtax site && cd runs/site && python3 -m http.server 8787
```

To regenerate attempts from scratch (costs money):
```
./rtax run --models claude-haiku-5-5 claude-sonnet-5-5 claude-opus-5-5 claude-fable-5-1 \
  --attempts 8 --phase main --effort medium --max-tokens 64000 --sample sample_econ2.csv
./rtax grade --grader claude-sonnet-5-5 --reps 3 --phase grading --sample sample_econ2.csv
```

Total API spend: $69 (generation $57.59 including the 128K re-run, grading $9.18, pilot $1.21). Spend caps per phase are in `.env.example`.
