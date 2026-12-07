"""Figures and tables for the labor-cost paper -> runs/report/.

python -m rtax.report   (or ./rtax-report)
"""
from __future__ import annotations

import json
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from .data import ROOT, DERIVED
from .labor import (ai_table, build_options, break_even_wage, cheapest, grader_vs_human, grid,
                    load_checks, load_params, load_sessions, wilson)

OUT = ROOT / "runs" / "report"
TEXT, TEXT2, MUTED, SURFACE, GRID = "#0b0b0b", "#52514e", "#8a8984", "#fcfcfb", "#e6e5e1"
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]          # reference palette slots 1-4, fixed order
MODEL_ORDER = ["claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5", "claude-fable-5-1"]
MODEL_NAME = {"claude-haiku-5-5": "Haiku 5.5", "claude-sonnet-5-5": "Sonnet 5.5",
              "claude-opus-5-5": "Opus 5.5", "claude-fable-5-1": "Fable 5.1"}
TASK_NAME = {"A_orchestra_labor_cost": "Task A: orchestra labor-cost model",
             "B_capital_budgeting": "Task B: capital-budgeting board memo"}
OPT_NAME = {"H": "Human alone", "AI_raw": "AI, unchecked", "AI_grader": "AI + AI grader",
            "AI_human": "AI + human check"}


def _style(ax):
    ax.set_facecolor(SURFACE)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=TEXT2, labelsize=9)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def labels() -> dict[str, str]:
    s = pd.read_csv(DERIVED / "sample_econ2.csv")
    return dict(zip(s.task_id, s.label))


def run(tau: float = 0.8):
    OUT.mkdir(parents=True, exist_ok=True)
    P = load_params(); G = P.get("global", {})
    lab = labels()
    ai = ai_table(tau, lab)
    checks = load_checks()
    sessions = load_sessions()
    losses = G.get("loss_grid", [0, 1e2, 1e3, 1e4, 1e5, 1e6])
    wages = G.get("wage_grid", [25])
    w0 = G.get("base_wage", 25)
    results = {"tau": tau, "tasks": {}}

    # ---- AI-only descriptive table
    desc = (ai.groupby(["task", "model"]).agg(
        attempts=("attempt_id", "count"), ok=("failure_mode", lambda x: (x == "ok").sum()),
        api_cost_mean=("cost_usd", "mean"), api_cost_total=("cost_usd", "sum"),
        minutes_mean=("latency_s", lambda x: x.mean() / 60), grader_share_mean=("mean_share", "mean"),
        grader_pass=("grader_pass", lambda x: x.fillna(False).astype(bool).sum()),
        reps_unanimous=("reps_unanimous", lambda x: x.fillna(False).astype(bool).mean()))
        .reset_index())
    desc.to_csv(OUT / "ai_attempts_summary.csv", index=False)

    # ---- AI grader vs reference checks
    gv = grader_vs_human(ai, checks)
    if len(gv):
        gv.to_csv(OUT / "grader_vs_reference.csv", index=False)
        res = {}
        for std, col in (("core", "usable"), ("strict", "usable_strict")):
            tab = pd.crosstab(gv.grader_pass.map({True: "grader pass", False: "grader fail"}),
                              gv[col].map({1: "usable", 0: "not usable"}))
            tab.to_csv(OUT / f"grader_vs_reference_{std}.csv")
            agree = (gv.grader_pass == gv[col].astype(bool))
            passed = gv[gv.grader_pass]
            res[std] = dict(n=len(gv), agreement=float(agree.mean()), agreement_ci=wilson(int(agree.sum()), len(gv)),
                            grader_passed=len(passed), passed_and_usable=int(passed[col].sum()),
                            crosstab={str(k): v for k, v in tab.to_dict().items()})
        res["reps_unanimous_share"] = float(gv.reps_unanimous.fillna(False).astype(bool).mean())
        res["by_task_model"] = (gv.groupby(["task", "model"]).agg(n=("attempt_id", "count"), grader_pass=("grader_pass", "sum"),
                                usable_core=("usable", "sum"), usable_strict=("usable_strict", "sum"),
                                mean_share=("mean_share", "mean")).reset_index().to_dict("records"))
        results["grader_vs_reference"] = res

    # ---- economics per task
    fig1, axes1 = plt.subplots(1, 2, figsize=(10, 4), sharey=True, facecolor=SURFACE)
    fig2, axes2 = plt.subplots(1, 2, figsize=(10, 4), sharey=True, facecolor=SURFACE)
    for i, task in enumerate(TASK_NAME):
        opts = build_options(task, ai, checks, sessions, P)
        tr = {"options": [dict(name=o.name, model=o.model, api=o.a, hours=o.b, p_error=o.e,
                               note=o.note, inputs={k: (list(v) if isinstance(v, tuple) else v)
                                                    for k, v in o.inputs.items()}) for o in opts]}
        has_H = any(o.name == "H" for o in opts)
        tr["has_human_alone"] = has_H
        if has_H and len(opts) > 1:
            g = grid(opts, wages, losses); g.to_csv(OUT / f"grid_{task}.csv", index=False)
            be = []
            for L in losses:
                w, o = break_even_wage(opts, L)
                be.append(dict(L=L, break_even_wage=w, via=(o.name if o else None), model=(o.model if o else None)))
            tr["break_even"] = be
            tr["at_base_wage"] = [dict(L=L, best=cheapest(opts, w0, L).name, model=cheapest(opts, w0, L).model,
                                       reliability=1 - cheapest(opts, w0, L).e) for L in losses]
            ax = axes1[i]; _style(ax)
            ax2 = axes2[i]; _style(ax2)
            H = [o for o in opts if o.name == "H"]
            xs = [max(L, 10) for L in losses]
            for j, m in enumerate(MODEL_ORDER):
                sub = H + [o for o in opts if o.model == m]
                if len(sub) < 2:
                    continue
                ys = [break_even_wage(sub, L)[0] for L in losses]
                ys = [y if math.isfinite(y) else float("nan") for y in ys]
                ax.plot(xs, ys, color=SERIES[j], lw=2, marker="o", ms=4, label=MODEL_NAME[m])
                rel = [1 - cheapest(sub, w0, L).e for L in losses]
                ax2.plot(xs, rel, color=SERIES[j], lw=2, marker="o", ms=4, label=MODEL_NAME[m])
            ax.set_xscale("log"); ax2.set_xscale("log")
            ax.set_title(TASK_NAME[task], color=TEXT, fontsize=11, loc="left")
            ax2.set_title(TASK_NAME[task], color=TEXT, fontsize=11, loc="left")
            ax.set_xlabel("Cost of shipping an unusable deliverable ($, log scale)", color=TEXT2, fontsize=9)
            ax2.set_xlabel("Cost of shipping an unusable deliverable ($, log scale)", color=TEXT2, fontsize=9)
        else:
            for ax in (axes1[i], axes2[i]):
                _style(ax); ax.set_title(TASK_NAME[task], color=TEXT, fontsize=11, loc="left")
                ax.text(0.5, 0.5, "waiting for human-alone session", ha="center", va="center",
                        color=MUTED, transform=ax.transAxes)
        results["tasks"][task] = tr
    axes1[0].set_ylabel("Break-even wage ($/hour)\nAI is cheaper above the line", color=TEXT2, fontsize=9)
    axes2[0].set_ylabel(f"Reliability of cheapest option\n(at ${w0}/hour)", color=TEXT2, fontsize=9)
    for f, axes, name in ((fig1, axes1, "fig1_break_even_wage.png"), (fig2, axes2, "fig2_required_reliability.png")):
        h, l = axes[0].get_legend_handles_labels() or axes[1].get_legend_handles_labels()
        if not h:
            h, l = axes[1].get_legend_handles_labels()
        if h:
            f.legend(h, l, loc="upper center", ncol=4, frameon=False, fontsize=9, labelcolor=TEXT2)
        f.tight_layout(rect=(0, 0, 1, 0.92))
        f.savefig(OUT / name, dpi=200, facecolor=SURFACE)
        plt.close(f)

    # ---- sensitivity: break-even wage at a few error costs under alternative assumptions
    import copy
    from . import labor as LB
    sens = []
    variants = [("base", {}), ("expert time x0.5", {"T_H_hours": G.get("T_H_hours", 6.733) * 0.5}),
                ("expert time x2", {"T_H_hours": G.get("T_H_hours", 6.733) * 2}),
                ("review 30 min", {"t_review_hours": 0.5}), ("e_H 1%", {"e_H": 0.01}), ("e_H 15%", {"e_H": 0.15}),
                ("conservative rates (Wilson lower bound)", "CONS")]
    for name, ch_ in variants:
        PP = copy.deepcopy(P)
        if ch_ == "CONS":
            LB.CONSERVATIVE = True
        else:
            PP.setdefault("global", {}).update(ch_)
        for task in TASK_NAME:
            o = build_options(task, ai, checks, sessions, PP)
            for L in (0, 1000, 10000, 100000):
                w, best = break_even_wage(o, L)
                sens.append(dict(variant=name, task=task, L=L, break_even_wage=w,
                                 via=(best.name if best else None), model=(best.model if best else None),
                                 best_at_base_wage=cheapest(o, w0, L).name,
                                 best_model_at_base_wage=cheapest(o, w0, L).model))
        LB.CONSERVATIVE = False
    pd.DataFrame(sens).to_csv(OUT / "sensitivity.csv", index=False)
    results["sensitivity"] = sens
    results["sessions"] = sessions.to_dict("records")
    results["spend"] = dict(generation=float(ai.cost_usd.sum()),
                            grading=float(ai.grade_cost.fillna(0).sum()))
    (OUT / "results.json").write_text(json.dumps(results, indent=2, default=str))
    print(desc.to_string(index=False))
    print(json.dumps({k: v for k, v in results.items() if k != "sessions"}, indent=1, default=str)[:4000])
    print("wrote", OUT)


if __name__ == "__main__":
    run()
