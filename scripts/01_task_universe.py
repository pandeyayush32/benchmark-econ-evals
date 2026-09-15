"""Build data/derived/task_universe.csv and print the inclusion summary."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rtax.data import load_gdpval, task_universe, DERIVED

df = load_gdpval()
u = task_universe(df)
DERIVED.mkdir(parents=True, exist_ok=True)
u.to_csv(DERIVED / "task_universe.csv", index=False)

print(f"tasks: {len(u)}  in_universe: {u.in_universe.sum()}")
print("excluded by deliverable type:", (~u.deliverable_feasible).sum())
print("excluded by reference type:  ", (~u.reference_feasible & u.deliverable_feasible).sum())
print()
print("in-universe tasks by sector:")
print(u[u.in_universe].groupby("sector").size().to_string())
print()
print("in-universe tasks by deliverable ext:")
print(u[u.in_universe].deliverable_ext.value_counts().to_string())
print()
print("rubric size in universe: median", u[u.in_universe].n_rubric_items.median(),
      "| penalty items present in", (u[u.in_universe].n_penalty_items > 0).sum(), "tasks")
