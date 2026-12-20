"""One-image summary for social media: paper/social_chart.png. Numbers from runs/report/results.json and reference_checks.json."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

BLUE, GRAY = "#257de0", "#a3a3a3"
INK, MUT, GRID, TRACK = "#191919", "#666666", "#e6e6e6", "#f0f0f0"
plt.rcParams.update({"font.family": "Helvetica Neue", "font.size": 13, "text.color": INK, "text.parse_math": False,
                     "axes.edgecolor": GRID, "xtick.color": MUT})

fig = plt.figure(figsize=(16, 9), dpi=150, facecolor="white")
fig.text(0.05, 0.925, "AI cut the cost of a finance memo by 63%. On a spreadsheet, it saved almost nothing.",
         fontsize=24, weight="bold")
fig.text(0.05, 0.88, "4 Claude models × 2 real finance tasks from OpenAI's GDPval benchmark × 8 tries each. "
         "Every output checked against the expert's answer.", fontsize=14, color=MUT)

# ---------------- left: cost per usable deliverable
fig.text(0.05, 0.80, "Cost to get one usable deliverable", fontsize=17, weight="bold")
for x, c, lab in [(0.05, GRAY, "Professional alone"), (0.19, BLUE, "AI draft + professional review")]:
    fig.patches.append(Rectangle((x, 0.762), 0.011, 0.02, transform=fig.transFigure, fc=c, ec="none"))
    fig.text(x + 0.016, 0.765, lab, fontsize=13, color=MUT)

ax = fig.add_axes([0.05, 0.27, 0.43, 0.46])
groups = [("Board memo: how to split $100M between two projects", 361, 132, "63% cheaper", 3.0),
          ("Excel model: an orchestra's union labor costs", 361, 334, "7% cheaper", 0.9)]
h = 0.5
for name, p, a, lab, base in groups:
    ax.text(0, base + 0.62, name, fontsize=14, weight="bold", va="bottom")
    ax.barh(base + 0.27, p, h, color=GRAY)
    ax.barh(base - 0.27, a, h, color=BLUE)
    ax.text(p + 6, base + 0.27, f"${p}", va="center", fontsize=14)
    ax.text(a + 6, base - 0.27, f"${a}", va="center", fontsize=14, weight="bold")
    ax.text(a + 52, base - 0.27, lab, va="center", fontsize=14, weight="bold", color=BLUE)
ax.set_xlim(0, 430); ax.set_ylim(0.2, 3.9); ax.set_yticks([])
ax.set_xticks([0, 100, 200, 300, 400]); ax.xaxis.set_major_formatter(lambda v, _: f"${v:.0f}")
ax.grid(axis="x", color=GRID, lw=1); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)

# ---------------- right: usable rate
fig.text(0.56, 0.80, "How often the AI's work was usable", fontsize=17, weight="bold")
fig.text(0.56, 0.765, "Checked by code against the expert's own answer", fontsize=13, color=MUT)
ax2 = fig.add_axes([0.56, 0.27, 0.39, 0.46])
rows = [("Board memo", None, None, 4.15),
        ("After a light edit", 23, 32, 3.55), ("Exactly as delivered (all invented NPV figures)", 0, 32, 2.65),
        ("Excel model", None, None, 1.75),
        ("Standard output limit", 0, 32, 1.15), ("With twice the room", 3, 16, 0.25)]
for lab, k, n, yy in rows:
    if k is None:
        ax2.text(0, yy, lab, fontsize=14, weight="bold", va="center"); continue
    ax2.text(0, yy + 0.33, lab, fontsize=13, color=MUT, va="center")
    ax2.barh(yy - 0.05, 100, 0.42, color=TRACK)
    if k: ax2.barh(yy - 0.05, 100 * k / n, 0.42, color=BLUE)
    inside = k / n > 0.3
    ax2.text(100 * k / n - 1.5 if inside else 100 * k / n + 1.5, yy - 0.05, f"{k} of {n}", va="center",
             fontsize=14, weight="bold", color="white" if inside else INK, ha="right" if inside else "left")
ax2.set_xlim(0, 100); ax2.set_ylim(-0.1, 4.4); ax2.axis("off")

# ---------------- bottom callouts
def callout(x, big, small):
    fig.patches.append(FancyBboxPatch((x, 0.085), 0.43, 0.105, boxstyle="round,pad=0,rounding_size=0.012",
                                      transform=fig.transFigure, fc="#f3f6fb", ec="none"))
    fig.text(x + 0.016, 0.148, big, fontsize=16, weight="bold")
    fig.text(x + 0.016, 0.108, small, fontsize=13, color=MUT)
callout(0.05, "The AI itself is nearly free: $0.01 to $3.23 per try.",
        "The real cost is a professional's time to check and fix it.")
callout(0.52, "An AI grader approved 9 outputs that failed basic checks.",
        "Checking AI with AI is not enough. A person still has to look.")
fig.text(0.05, 0.045, "Professional time: GDPval's published expert averages (6.7 h to do a task, 1.8 h to review) at $53.60/h. "
         "AI costs and success rates measured in the study.", fontsize=10.5, color=MUT)
fig.text(0.05, 0.022, "Ayush Pandey, independent study in economics, advised by Prof. Michael Rizzo, fall 2026.",
         fontsize=10.5, color=MUT)
fig.savefig("paper/social_chart.png", dpi=150, facecolor="white")
