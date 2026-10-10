"""Cost per accepted output under reliability thresholds. Pure pandas over the run database."""
from __future__ import annotations

import json
import math

import pandas as pd

from .db import connect

# Pre-registration candidates. Reported as a sensitivity band, not a single pick.
TAUS = (0.7, 0.8, 0.9)
RS = (0.5, 0.8, 0.9, 0.95)
MAX_ATTEMPTS = 50  # beyond this, cost is reported as infeasible rather than extrapolated


def attempts_frame(con=None) -> pd.DataFrame:
    con = con or connect()
    a = pd.read_sql("SELECT * FROM attempts", con)
    g = pd.read_sql("SELECT attempt_id, grader_model, rep, share, penalties_hit, cost_usd AS grade_cost FROM grades", con)
    return a, g


def accepted(g: pd.DataFrame, tau: float) -> pd.DataFrame:
    """Majority vote across reps: accepted iff share >= tau and no penalty item hit."""
    g = g.copy()
    g["ok"] = (g.share >= tau) & (g.penalties_hit == 0)
    v = g.groupby(["attempt_id", "grader_model"]).agg(ok=("ok", "mean"), grade_cost=("grade_cost", "mean"), reps=("ok", "size")).reset_index()
    v["accepted"] = v.ok > 0.5
    return v


def task_model_table(a: pd.DataFrame, v: pd.DataFrame) -> pd.DataFrame:
    """One row per (task, model, grader): n, successes, p_hat, mean generation cost, mean grading cost."""
    m = a.merge(v, on="attempt_id", how="left")
    m["accepted"] = m.accepted.fillna(False)
    out = m.groupby(["task_id", "model", "grader_model"]).agg(
        n=("attempt_id", "size"), s=("accepted", "sum"),
        c_gen=("cost_usd", "mean"), c_grade=("grade_cost", "mean"),
        latency=("latency_s", "mean"),
    ).reset_index()
    out["p"] = out.s / out.n
    # Wilson 95% interval on p
    z = 1.96
    n, p = out.n, out.p
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * ((p * (1 - p) / n + z**2 / (4 * n**2)) ** 0.5) / denom
    out["p_lo"], out["p_hi"] = (centre - half).clip(0, 1), (centre + half).clip(0, 1)
    return out


def attempts_needed(p: float, R: float) -> float:
    """Smallest n with 1-(1-p)^n >= R. inf if p == 0."""
    if p <= 0:
        return math.inf
    if p >= 1:
        return 1
    return math.ceil(math.log(1 - R) / math.log(1 - p))


def regimes(tm: pd.DataFrame) -> pd.DataFrame:
    """Expand to (task, model, R) with cost per accepted output under each regime.

    naive          : mean cost of one attempt (what a token price sheet implies)
    single_shot    : one attempt, no verification; feasible only if p >= R
    retry_verified : attempts until the verifier passes one; each attempt pays generation + verification.
                     Expected cost per accepted = (c_gen + c_grade) / p, and reliability of the
                     accepted output equals grader accuracy (reported separately), so R is met iff
                     the batch size n(R) attempts are run: cost = n(R) * (c_gen + c_grade).
    tax            : retry_verified / naive
    """
    rows = []
    for r in tm.itertuples():
        for R in RS:
            nR = attempts_needed(r.p, R)
            feasible = nR <= MAX_ATTEMPTS
            rows.append(dict(
                task_id=r.task_id, model=r.model, grader_model=r.grader_model, R=R,
                p=r.p, p_lo=r.p_lo, p_hi=r.p_hi, n_obs=r.n,
                naive=r.c_gen,
                single_shot=r.c_gen if r.p >= R else math.nan,
                attempts_for_R=nR if feasible else math.nan,
                retry_verified=(nR * (r.c_gen + (r.c_grade or 0))) if feasible else math.nan,
                expected_per_accepted=((r.c_gen + (r.c_grade or 0)) / r.p) if r.p > 0 else math.nan,
            ))
    cols = ["task_id", "model", "grader_model", "R", "p", "p_lo", "p_hi", "n_obs", "naive",
            "single_shot", "attempts_for_R", "retry_verified", "expected_per_accepted"]
    df = pd.DataFrame(rows, columns=cols)
    df["tax"] = df.retry_verified / df.naive
    return df


def summary(df: pd.DataFrame) -> pd.DataFrame:
    """Median across tasks, per model and R. The core table."""
    return (df.groupby(["model", "R"])
              .agg(tasks=("task_id", "nunique"),
                   feasible_share=("retry_verified", lambda s: s.notna().mean()),
                   median_naive=("naive", "median"),
                   median_cost_R=("retry_verified", "median"),
                   median_tax=("tax", "median"),
                   median_p=("p", "median"))
              .reset_index())


def rank_reversal(summ: pd.DataFrame) -> pd.DataFrame:
    """Model rank by median cost at each R. A changing order across R is the reversal result."""
    s = summ.dropna(subset=["median_cost_R"]).copy()
    if s.empty:
        return pd.DataFrame()
    s["rank"] = s.groupby("R").median_cost_R.rank(method="min")
    return s.pivot(index="model", columns="R", values="rank")


def build(tau: float = 0.8, grader: str | None = None):
    a, g = attempts_frame()
    if grader:
        g = g[g.grader_model == grader]
    v = accepted(g, tau)
    tm = task_model_table(a, v)
    reg = regimes(tm)
    return tm, reg, summary(reg), rank_reversal(summary(reg))
