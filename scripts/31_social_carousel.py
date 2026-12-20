"""Six-slide social media carousel (1080x1350) summarizing the study: paper/social/slide_*.png.
Numbers from runs/report/results.json and data/derived/reference_checks.json."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle

BLUE, GRAY, RED = "#257de0", "#b5b5b5", "#ec4647"
INK, MUT, NAVY, LIGHT = "#141414", "#6b6b6b", "#0f1b2d", "#f2f2f2"
plt.rcParams.update({"font.family": "Helvetica Neue", "text.parse_math": False})
N = 6
OUT = "paper/social/slide_{}.png"


def slide(i, dark=False):
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor=NAVY if dark else "white")
    c = "#8fa3bf" if dark else MUT
    fig.text(0.08, 0.04, "Ayush Pandey · Independent study in economics · Advised by Prof. Michael Rizzo", fontsize=13, color=c)
    fig.text(0.92, 0.04, f"{i}/{N}", fontsize=13, color=c, ha="right")
    return fig


def head(fig, kicker, title, y=0.86, dark=False):
    fig.text(0.08, y + 0.045, kicker.upper(), fontsize=15, weight="bold", color=BLUE if not dark else "#7fb3ff")
    fig.text(0.08, y, title, fontsize=40, weight="bold", color="white" if dark else INK, va="top", linespacing=1.15)


def source(fig, text):
    fig.text(0.08, 0.085, text, fontsize=13, color=MUT, va="bottom", linespacing=1.4)


# 1 ---------------------------------------------------------------- cover
fig = slide(1, dark=True)
fig.text(0.08, 0.80, "Is AI actually\ncheaper than\nhiring a\nprofessional?", fontsize=72, weight="bold", color="white",
         va="top", linespacing=1.05)
fig.text(0.08, 0.36, "We gave 4 AI models 2 real finance jobs,\n80 attempts in all, and counted the full cost:\n"
         "failed tries, checking, fixing, and redoing.", fontsize=24, color="#c9d6e8", va="top", linespacing=1.45)
for k, (big, small) in enumerate([("4", "AI models"), ("2", "real finance jobs"), ("80", "attempts")]):
    x = 0.08 + k * 0.29
    fig.text(x, 0.17, big, fontsize=54, weight="bold", color="#7fb3ff")
    fig.text(x, 0.135, small, fontsize=18, color="#c9d6e8")
fig.savefig(OUT.format(1), facecolor=NAVY); plt.close(fig)

# 2 ---------------------------------------------------------------- memo saving
fig = slide(2)
head(fig, "Finding 1", "For a board memo,\nAI plus a professional's\nreview cost 63% less.")
ax = fig.add_axes([0.08, 0.27, 0.84, 0.38])
for x, v, col, lab in [(0, 361, GRAY, "Professional\nwrites it alone"), (1, 132, BLUE, "AI drafts it,\nprofessional reviews")]:
    ax.bar(x, v, 0.62, color=col)
    ax.text(x, v + 10, f"${v}", ha="center", fontsize=44, weight="bold", color=INK)
    ax.text(x, -32, lab, ha="center", va="top", fontsize=20, color=INK, linespacing=1.3)
ax.set_xlim(-0.55, 1.55); ax.set_ylim(0, 430); ax.axis("off")
ax.annotate("", xy=(0.66, 200), xytext=(0.36, 330), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3, mutation_scale=28))
ax.text(0.62, 300, "−63%", fontsize=34, weight="bold", color=BLUE)
source(fig, "Cost per usable memo. Task: advise a board on splitting $100M between two projects.\n"
            "Professional time from GDPval's expert averages at $53.60/h. AI success rates measured.")
fig.savefig(OUT.format(2), facecolor="white"); plt.close(fig)

# 3 ---------------------------------------------------------------- AI is 1 cent
fig = slide(3)
head(fig, "Finding 2", "Of that $132,\nthe AI itself cost\none cent.")
ax = fig.add_axes([0.08, 0.36, 0.84, 0.16])
ax.barh(0, 131.6, 0.7, color=GRAY); ax.barh(0, 0.9, 0.7, left=131.6, color=BLUE)
ax.set_xlim(0, 132.5); ax.set_ylim(-0.6, 0.6); ax.axis("off")
ax.text(3, 0, "Professional's time to review and fix: $131.60", va="center", fontsize=22, weight="bold", color=INK)
ax.annotate("AI: $0.01", xy=(132.1, 0.36), xytext=(116, 1.15), fontsize=22, weight="bold", color=BLUE,
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=2), annotation_clip=False)
fig.text(0.08, 0.29, "The price of AI barely matters.\nWhat you pay for is a person's time\nto check its work.",
         fontsize=30, color=INK, va="top", linespacing=1.35)
source(fig, "Cheapest model (Haiku) on the board memo. The priciest try in the whole study cost $3.23.")
fig.savefig(OUT.format(3), facecolor="white"); plt.close(fig)

# 4 ---------------------------------------------------------------- spreadsheet failed
fig = slide(4)
head(fig, "Finding 3", "On a complex Excel\nmodel, AI mostly\nfailed.")
def dots(y0, n, filled, cols, label):
    fig.text(0.08, y0 + 0.045, label, fontsize=21, weight="bold", color=INK)
    ax = fig.add_axes([0.08, y0 - 0.15, 0.84, 0.18]); ax.set_xlim(-0.6, 15.6); ax.set_ylim(-0.6, 1.6); ax.axis("off")
    ax.set_aspect("equal")
    for j in range(n):
        x, y = j % cols, 1 - j // cols
        ax.add_patch(Circle((x, y), 0.38, fc=BLUE if j < filled else "none", ec=BLUE if j < filled else GRAY, lw=2))
dots(0.56, 32, 0, 16, "Standard output limit: 0 of 32 usable")
dots(0.32, 16, 3, 16, "Twice the room: 3 of 16 usable")
fig.text(0.08, 0.17, "Most runs ran out of room or built sheets that pointed to\nsheets that didn't exist. Net saving with review: about 7%.",
         fontsize=20, color=MUT, linespacing=1.4)
source(fig, "Task: model an orchestra's union labor costs for 103 musicians. Usable = recalculates\n"
            "cleanly and lands within 3% of the expert's $16.2M total.")
fig.savefig(OUT.format(4), facecolor="white"); plt.close(fig)

# 5 ---------------------------------------------------------------- don't let AI check AI
fig = slide(5)
head(fig, "Finding 4", "Don't let AI\ncheck AI.")
fig.text(0.08, 0.66, "An AI grader approved 27 outputs.\n9 of them failed basic checks.", fontsize=28, color=INK, va="top",
         linespacing=1.35)
ax = fig.add_axes([0.08, 0.27, 0.84, 0.28]); ax.set_xlim(-0.1, 9.1); ax.set_ylim(-0.1, 3.1); ax.axis("off"); ax.set_aspect("equal")
for j in range(27):
    x, y = j % 9, 2 - j // 9
    ax.add_patch(FancyBboxPatch((x + 0.08, y + 0.08), 0.84, 0.84, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=BLUE if j < 18 else RED, ec="none"))
for x, col, lab in [(0.08, BLUE, "18 actually usable"), (0.5, RED, "9 failed: wrong totals, missing sheets, too long")]:
    fig.patches.append(Rectangle((x, 0.215), 0.022, 0.018, transform=fig.transFigure, fc=col, ec="none"))
    fig.text(x + 0.032, 0.215, lab, fontsize=17, color=INK)
source(fig, "Every output was also checked by code against the expert's own answer.")
fig.savefig(OUT.format(5), facecolor="white"); plt.close(fig)

# 6 ---------------------------------------------------------------- conclusion
fig = slide(6, dark=True)
head(fig, "What we learned", "AI pays when checking\nis faster than doing.", dark=True)
items = [("1", "Budget for the reviewer, not the AI.", "The model cost cents. The professional's time was the whole bill."),
         ("2", "It depends on the job.", "A memo got 63% cheaper. A complex spreadsheet barely changed."),
         ("3", "A person still has to check.", "An AI grader passed work that failed against the expert's answer.")]
for k, (n, a, b) in enumerate(items):
    y = 0.6 - k * 0.15
    fig.text(0.08, y, n, fontsize=50, weight="bold", color="#7fb3ff", va="top")
    fig.text(0.18, y - 0.005, a, fontsize=27, weight="bold", color="white", va="top")
    fig.text(0.18, y - 0.055, b, fontsize=19, color="#c9d6e8", va="top")
fig.text(0.08, 0.1, "Code, data and every AI output: github.com/pandeyayush32/benchmark-econ-evals", fontsize=15, color="#8fa3bf")
fig.savefig(OUT.format(6), facecolor=NAVY); plt.close(fig)
print("done")
