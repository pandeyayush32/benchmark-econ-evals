# Human data

## What is here

- `params.json`: every professional-time, wage and assumption parameter used by the cost model, each with its source:
  - **From GDPval** (Patwardhan et al. 2025, Appendix A.2.4): completion time 404 min, review time 109 min per AI deliverable, wage $53.60/h.
  - **Assumptions**: prompting 15 min, light edit 15 min, rejecting an empty run 2 min, professional error rate 5%, 3 AI tries before fallback. Each is varied in the paper's sensitivity section.
- `check_key.json`: the answer key for the blind review page (`runs/site/check.html`). It maps the 16 coded items to attempt IDs, so a reviewer can judge deliverables without seeing which model made them.

## What is not here

**No human timing logs or human review verdicts are included in this repository.** The professional completion and review times used in the analysis are GDPval's published averages across its 220-task gold set, not measurements of these two tasks. The paper states this in Sections 5.4 and 7.

The usability of every AI attempt was judged by the deterministic checks in `scripts/10_reference_checks.py` against the expert's reference deliverable, not by a person.

## Tools built for human measurement

These exist so that human data can be added. None has been used to produce data in this repository.

- `tools/timer.html`: a stopwatch that logs minutes by stage (reading, working, prompting, waiting, checking, fixing, discarded attempts) and exports `session_<who>_<task>_<cond>.json`.
- `runs/site/check.html` (built by `src/rtax/checkpage.py`): a blind review page for 16 AI deliverables that records a verdict and the review time per item and exports `ai_checks.json`. `scripts/11_human_check.py` scores those verdicts against the reference checks, and the paper picks them up automatically if `human_vs_reference.json` exists.

If session logs or review verdicts are added here, `src/rtax/labor.py` uses logged session times in place of the GDPval values, and the paper should say which source each number comes from.
