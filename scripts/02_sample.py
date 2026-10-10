"""Select the core sample by a written rule. Output: data/derived/sample_core.csv.

Rule (to be pre-registered, not hand-tuned after seeing results):
  Universe: in_universe tasks from task_universe.csv (doc/pdf/xlsx deliverable, text-readable references).
  Exclude:
    E1 prompt requires live internet or external tools (keyword classifier, list below)
    E2 more than one deliverable file (zero is fine: the human's file just wasn't shared)
    E3 reference text exceeds 120k characters total (prompt budget; truncation would change the task)
    E4 fewer than 15 rubric items (too coarse to estimate a pass share)
  Compute checkable_share: fraction of rubric criteria a regex classifier marks as mechanically
    checkable (file type, name, length, sheet/section presence, exact string/number).
  Stratify: within each of the 9 sectors, split eligible tasks at the sector median checkable_share;
    draw 1 from the upper half and 1 from the lower half (seed 20261010). Then 2 more drawn from the
    global remainder with the same seed. Total 20. This gives sector coverage and spread on
    verifiability instead of maximising it.
The checkable_share is also the verifiability covariate in the mechanism analysis.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import pandas as pd
from rtax.data import load_gdpval, DERIVED
from rtax.files import reference_bundle

INTERNET = re.compile(r"\b(search (the )?(web|internet|online)|look ?up (current|live|online)|download|goodrx|"
                      r"current (market )?price|latest (news|data)|scrape|browse|website)\b", re.I)
CHECKABLE = re.compile(r"\b(\.?(docx|xlsx|pdf|word|excel|powerpoint) (file|document|workbook)|file (name|type|format)|"
                       r"basename|worksheet named|sheet named|tab named|column (named|titled|labeled|header)|"
                       r"(is|contains|includes|has) (a|an|the)? ?(section|heading|header|title|table|column|row|chart|footer|signature|date)\b|"
                       r"\b(one|two|three|\d+) pages?\b|page (count|length)|word count|between \d+ and \d+|"
                       r"exactly|at least \d|no more than \d|formula|totals?|sums? to|equals?)\b", re.I)

df = load_gdpval().set_index("task_id", drop=False)
u = pd.read_csv(DERIVED / "task_universe.csv")
u = u[u.in_universe].copy()

rows = []
for r in u.itertuples():
    t = df.loc[r.task_id]
    ex = []
    if INTERNET.search(t.prompt): ex.append("E1")
    if r.n_deliverables > 1: ex.append("E2")
    ref_chars = 0
    if r.n_references:
        try:
            _, meta = reference_bundle(t.task_id, t.reference_list)
            ref_chars = sum(m["chars"] for m in meta.values())
        except Exception as e:  # noqa: BLE001
            ex.append(f"E3:{type(e).__name__}")
    if ref_chars > 120_000: ex.append("E3")
    if r.n_rubric_items < 15: ex.append("E4")
    crit = [it["criterion"] for it in t.rubric]
    share = sum(bool(CHECKABLE.search(c)) for c in crit) / len(crit)
    rows.append(dict(task_id=r.task_id, sector=r.sector, occupation=r.occupation, deliverable_ext=r.deliverable_ext,
                     n_references=r.n_references, ref_chars=ref_chars, n_rubric_items=r.n_rubric_items,
                     checkable_share=round(share, 3), excluded=",".join(ex)))
cand = pd.DataFrame(rows)
cand.to_csv(DERIVED / "sample_candidates.csv", index=False)
elig = cand[cand.excluded == ""].sort_values("task_id")
SEED = 20261010
picked = []
for sector, grp in elig.groupby("sector", sort=True):
    med = grp.checkable_share.median()
    hi, lo = grp[grp.checkable_share >= med], grp[grp.checkable_share < med]
    if lo.empty: lo = hi
    picked += hi.sample(1, random_state=SEED).task_id.tolist()
    picked += lo.sample(1, random_state=SEED).task_id.tolist()
rest = elig[~elig.task_id.isin(picked)].sample(20 - len(picked), random_state=SEED)
picked += rest.task_id.tolist()
sample = elig[elig.task_id.isin(picked)].copy()
sample.to_csv(DERIVED / "sample_core.csv", index=False)

print(f"universe {len(cand)} | eligible {len(elig)} | excluded: " +
      ", ".join(f"{k}={v}" for k, v in cand.excluded.str.split(",").explode().value_counts().items() if k))
print(f"sample {len(sample)} tasks; checkable_share median {sample.checkable_share.median():.2f} "
      f"(eligible median {elig.checkable_share.median():.2f})")
print(sample[["sector", "occupation", "deliverable_ext", "n_references", "n_rubric_items", "checkable_share"]].to_string(index=False))
