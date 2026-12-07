"""Paper figures -> runs/report/fig*.png. python -m rtax.figures"""
from __future__ import annotations

import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .labor import ai_table, build_options, load_checks, load_params, load_sessions
from .report import OUT, TASK_NAME, labels, TEXT, TEXT2, SURFACE, GRID, _style

# reference palette, fixed order: slot 1-4
COL = {"H": "#52514e", "AI_raw": "#eb6834", "AI_grader": "#eda100", "AI_human": "#2a78d6"}
NAME = {"H": "Professional alone", "AI_raw": "AI, shipped unchecked",
        "AI_grader": "AI, retried until AI grader passes", "AI_human": "AI, reviewed by the professional"}
LS = {"H": "--", "AI_raw": "-", "AI_grader": "-", "AI_human": "-"}


def best_per_workflow(opts, w, L):
    out = {}
    for o in opts:
        c = o.cost(w, L)
        if o.name not in out or c < out[o.name][0]:
            out[o.name] = (c, o)
    return out


def be_per_workflow(opts, L):
    H = next(o for o in opts if o.name == "H")
    out = {}
    for o in opts:
        if o.name == "H":
            continue
        da = (o.a + o.e * L) - (H.a + H.e * L); db = H.b - o.b
        w = (0.0 if da < 0 else math.inf) if db <= 0 else max(0.0, da / db)
        if o.name not in out or w < out[o.name]:
            out[o.name] = w
    return out


def main():
    P = load_params(); G = P["global"]; w0 = G["base_wage"]
    lab = labels(); ai = ai_table(0.8, lab); checks = load_checks(); sessions = load_sessions()
    Ls = np.logspace(0, 6, 121)

    # Figure 1: break-even wage by workflow vs cost of an error
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2), sharey=True, facecolor=SURFACE)
    for ax, task in zip(axes, TASK_NAME):
        _style(ax)
        opts = build_options(task, ai, checks, sessions, P)
        for wf in ("AI_raw", "AI_grader", "AI_human"):
            ys = [be_per_workflow(opts, L).get(wf, math.nan) for L in Ls]
            ys = [y if math.isfinite(y) else math.nan for y in ys]
            if all(math.isnan(y) for y in ys):
                continue
            ax.plot(Ls, np.maximum(ys, 1e-3), color=COL[wf], lw=2, label=NAME[wf])
        ax.axhline(w0, color=TEXT2, lw=1, ls=":")
        ax.text(1.2, w0 * 1.25, f"benchmark wage ${w0:.0f}/h", color=TEXT2, fontsize=8)
        ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-3, 1e6)
        ax.set_title(TASK_NAME[task], color=TEXT, fontsize=11, loc="left")
        ax.set_xlabel("Cost of shipping an unusable deliverable ($)", color=TEXT2, fontsize=9)
    axes[0].set_ylabel("Break-even wage ($/hour)\nAI workflow is cheaper above its line", color=TEXT2, fontsize=9)
    h, l = axes[1].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, frameon=False, fontsize=9, labelcolor=TEXT2)
    fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(OUT / "fig1_break_even_wage.png", dpi=200, facecolor=SURFACE); plt.close(fig)

    # Figure 2: expected cost per task at the benchmark wage vs cost of an error
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2), sharey=True, facecolor=SURFACE)
    for ax, task in zip(axes, TASK_NAME):
        _style(ax)
        opts = build_options(task, ai, checks, sessions, P)
        for wf in ("H", "AI_raw", "AI_grader", "AI_human"):
            ys = [best_per_workflow(opts, w0, L)[wf][0] if wf in best_per_workflow(opts, w0, L) else math.nan for L in Ls]
            ax.plot(Ls, ys, color=COL[wf], lw=2, ls=LS[wf], label=NAME[wf])
        ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(5, 2e6)
        ax.set_title(TASK_NAME[task], color=TEXT, fontsize=11, loc="left")
        ax.set_xlabel("Cost of shipping an unusable deliverable ($)", color=TEXT2, fontsize=9)
    axes[0].set_ylabel(f"Expected cost per task ($)\nat ${w0:.0f}/hour", color=TEXT2, fontsize=9)
    h, l = axes[1].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=4, frameon=False, fontsize=9, labelcolor=TEXT2)
    fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(OUT / "fig2_expected_cost.png", dpi=200, facecolor=SURFACE); plt.close(fig)

    # Figure 3: usable vs AI-grader verdict, per model and task (grouped bars)
    import pandas as pd
    m = checks.merge(ai[["attempt_id", "task", "model", "grader_pass"]], on="attempt_id")
    m["grader_pass"] = m.grader_pass.fillna(False).astype(bool)
    g = m.groupby(["task", "model"]).agg(grader=("grader_pass", "sum"), core=("usable", "sum"), strict=("usable_strict", "sum")).reset_index()
    order = ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5", "claude-fable-5-1"]
    short = {"claude-haiku-5-5": "Haiku 5.5", "claude-sonnet-5-5": "Sonnet 5.5", "claude-opus-5-5": "Opus 5.5", "claude-fable-5-1": "Fable 5.1"}
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.8), sharey=True, facecolor=SURFACE)
    bars = [("grader", "Passed by AI grader", "#eda100"), ("core", "Usable (reference check)", "#2a78d6"), ("strict", "Usable as delivered", "#1baf7a")]
    for ax, task in zip(axes, TASK_NAME):
        _style(ax); ax.grid(axis="x", visible=False)
        sub = g[g.task == task].set_index("model").reindex(order)
        x = np.arange(len(order)); wdt = 0.26
        for i, (col, lbl, c) in enumerate(bars):
            v = sub[col].fillna(0).values
            ax.bar(x + (i - 1) * wdt, v, wdt - 0.03, color=c, label=lbl, edgecolor=SURFACE, linewidth=1)
            for xi, vi in zip(x + (i - 1) * wdt, v):
                ax.text(xi, vi + 0.15, f"{int(vi)}", ha="center", fontsize=7.5, color=TEXT2)
        ax.set_xticks(x, [short[o] for o in order]); ax.set_ylim(0, 9.2)
        ax.set_title(TASK_NAME[task] + " (of 8 attempts)", color=TEXT, fontsize=11, loc="left")
    axes[0].set_ylabel("Attempts", color=TEXT2, fontsize=9)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, frameon=False, fontsize=9, labelcolor=TEXT2)
    fig.tight_layout(rect=(0, 0, 1, 0.88)); fig.savefig(OUT / "fig3_grader_vs_reference.png", dpi=200, facecolor=SURFACE); plt.close(fig)
    print("figures written to", OUT)


if __name__ == "__main__":
    main()
