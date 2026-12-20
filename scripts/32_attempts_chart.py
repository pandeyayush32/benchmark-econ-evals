"""Every main-run attempt as one square: usable / AI grader approved but not usable / not usable.
Output: paper/every_attempt.png. Data: runs/runs.db (grades) and data/derived/reference_checks.json."""
import json, sqlite3
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BLUE, RED, GRAY = "#257de0", "#ec4647", "#dcdcdc"
INK, MUT = "#141414", "#6b6b6b"
plt.rcParams.update({"font.family": "Helvetica Neue", "text.parse_math": False})

con = sqlite3.connect("file:runs/runs.db?mode=ro", uri=True)
passes = {}
for aid, share, pen in con.execute("SELECT attempt_id, share, penalties_hit FROM grades"):
    passes.setdefault(aid, []).append(share >= 0.8 and pen == 0)
grader = {a: sum(v) * 2 > len(v) for a, v in passes.items()}
checks = [c for c in json.load(open("data/derived/reference_checks.json"))["checks"] if c["phase"] == "main"]

def states(prefix):
    s = []
    for c in checks:
        if not c["attempt_id"].startswith(prefix): continue
        s.append(0 if c["usable"] else (1 if grader.get(c["attempt_id"]) else 2))
    return sorted(s)

memo, sheet = states("b78f"), states("b39a")
fig = plt.figure(figsize=(16, 10), dpi=150, facecolor="white")
fig.text(0.06, 0.90, "We checked 64 pieces of AI-written finance work against an expert's answer.",
         fontsize=27, weight="bold", color=INK)
fig.text(0.06, 0.855, "Four AI models, two real tasks, eight tries each. One square per try.", fontsize=17, color=MUT)

def grid(x0, title, sub, s):
    fig.text(x0, 0.75, title, fontsize=21, weight="bold", color=INK)
    fig.text(x0, 0.715, sub, fontsize=16, color=MUT)
    ax = fig.add_axes([x0, 0.22, 0.4, 0.46]); ax.set_xlim(0, 8); ax.set_ylim(0, 4); ax.axis("off"); ax.set_aspect("equal")
    for j, st in enumerate(s):
        x, y = j % 8, 3 - j // 8
        ax.add_patch(FancyBboxPatch((x + 0.07, y + 0.07), 0.86, 0.86, boxstyle="round,pad=0,rounding_size=0.1",
                                    fc=[BLUE, RED, GRAY][st], ec="none"))

grid(0.06, "Board memo", f"{memo.count(0)} of 32 usable after a light edit", memo)
grid(0.54, "Payroll spreadsheet", f"{sheet.count(0)} of 32 usable", sheet)

for x, col, lab in [(0.06, BLUE, "Usable"), (0.17, RED, "AI grader said it was good. It wasn't."), (0.48, GRAY, "Not usable")]:
    fig.patches.append(FancyBboxPatch((x, 0.135), 0.018, 0.028, boxstyle="round,pad=0,rounding_size=0.004",
                                      transform=fig.transFigure, fc=col, ec="none"))
    fig.text(x + 0.026, 0.139, lab, fontsize=17, color=INK)
fig.text(0.06, 0.06, "None of the memos was usable exactly as delivered: all of them invented figures the task said not to. "
         "Given twice the room, 3 of 16 spreadsheets worked.\nAyush Pandey, independent study in economics, advised by Prof. Michael Rizzo. "
         "Tasks from OpenAI's GDPval benchmark.", fontsize=12.5, color=MUT, linespacing=1.6)
fig.savefig("paper/every_attempt.png", dpi=150, facecolor="white")
print("memo", [memo.count(i) for i in range(3)], "sheet", [sheet.count(i) for i in range(3)])
