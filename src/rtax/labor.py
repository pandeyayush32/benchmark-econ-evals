"""Labor-cost comparison: human alone vs human + AI (Rizzo's reframe, 2026-11-30).

Every option's expected cost is linear in the wage w and the error cost L:

    C(w, L) = a + b*w + e*L

    a = money spent on API calls (generation + AI grading)
    b = expected human hours
    e = probability that an unusable deliverable gets shipped

Options per task (and per AI model):
    H          human alone                     a=0              b=T_H                     e=e_H
    AI_raw     ship the first AI output         a=c_gen          b=T_prompt                e=1-q
    AI_grader  retry until AI grader passes     a=(c_gen+c_gr)/g b=T_prompt                e=1-precision
    AI_human   human checks each AI output,     see expected_ai_human()                    e=e_H
               regenerates up to k times,
               falls back to doing it alone

    q          share of AI outputs a person judged usable (human check)
    g          AI-grader pass rate (majority over reps, share >= tau, no penalty)
    precision  share of AI-grader-passed outputs a person judged usable

Break-even wage at error cost L: the lowest w at which some AI option is cheaper than H.
Required reliability at (w, L): 1 - e of the cheapest option. It rises with L.

All human times are in hours. Benchmarks live in data/human/params.json; usability verdicts in
data/derived/reference_checks.json.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

from .data import DERIVED
from .db import connect

HUMAN = DERIVED.parent / "human"


def jeffreys(k: float, n: int) -> float:
    """Posterior mean of a rate under a Beta(0.5, 0.5) prior. Keeps 2/2 from reading as 100%."""
    return (k + 0.5) / (n + 1)


CONSERVATIVE = False   # report.py flips this for the sensitivity run: use Wilson bounds instead


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


# ---------------------------------------------------------------- inputs

def load_params() -> dict:
    p = HUMAN / "params.json"
    return json.loads(p.read_text()) if p.exists() else {}


def load_sessions() -> pd.DataFrame:
    rows = []
    for f in sorted(HUMAN.glob("session_*.json")):
        j = json.loads(f.read_text())
        m = j.get("minutes_by_stage", {})
        rows.append(dict(file=f.name, who=j.get("who"), task=j.get("task"), cond=j.get("cond"),
                         model=j.get("model"), usable=j.get("usable"),
                         minutes_total=j.get("minutes_total", 0.0),
                         ai_generations=j.get("ai_generations", 0),
                         ai_discarded=j.get("ai_attempts_discarded", 0),
                         **{f"min_{k}": v for k, v in m.items()}))
    return pd.DataFrame(rows)


def load_checks() -> pd.DataFrame:
    """Usability verdict for every AI attempt, judged against the task's hard requirements and the
    expert reference deliverable (scripts/10_reference_checks.py). Columns: attempt_id, usable
    (core standard: usable after light edits), usable_strict (usable as delivered)."""
    f = DERIVED / "reference_checks.json"
    if not f.exists():
        return pd.DataFrame(columns=["attempt_id", "usable", "usable_strict", "failure_mode"])
    return pd.DataFrame(json.loads(f.read_text())["checks"])[["attempt_id", "usable", "usable_strict", "failure_mode", "reason"]]


def ai_table(tau: float, labels: dict[str, str]) -> pd.DataFrame:
    """Per (task, model): attempts, API cost, AI-grader verdict per attempt."""
    con = connect()
    att = pd.read_sql("SELECT attempt_id, task_id, model, k, cost_usd, failure_mode, latency_s FROM attempts "
                      "WHERE phase='main' AND task_id IN (%s)" % ",".join("?" * len(labels)),
                      con, params=list(labels))
    gr = pd.read_sql("SELECT attempt_id, rep, share, penalties_hit, cost_usd AS grade_cost FROM grades", con)
    gr["pass"] = (gr.share >= tau) & (gr.penalties_hit == 0)
    agg = gr.groupby("attempt_id").agg(reps=("rep", "count"), pass_votes=("pass", "sum"),
                                       mean_share=("share", "mean"), grade_cost=("grade_cost", "mean")).reset_index()
    agg["grader_pass"] = agg.pass_votes * 2 > agg.reps
    agg["reps_unanimous"] = (agg.pass_votes == 0) | (agg.pass_votes == agg.reps)
    df = att.merge(agg, on="attempt_id", how="left")
    df["task"] = df.task_id.map(labels)
    return df


# ---------------------------------------------------------------- model

@dataclass
class Option:
    name: str
    model: str | None
    a: float          # $ API
    b: float          # human hours
    e: float          # P(unusable shipped)
    note: str = ""
    inputs: dict = field(default_factory=dict)

    def cost(self, w: float, L: float) -> float:
        return self.a + self.b * w + self.e * L


def expected_ai_human(q: float, c_gen: float, t_prompt: float, t_check: float, t_wait: float,
                      t_fallback: float, k_max: int, t_fix: float = 0.0) -> tuple[float, float]:
    """Human checks each AI output; regenerate on reject, up to k_max; then do it yourself.
    q counts 'usable after small fixes' as usable; t_fix is paid once on acceptance.
    Returns (expected API $, expected human hours)."""
    a = b = 0.0
    reach = 1.0                      # probability we reach attempt j
    for _ in range(k_max):
        a += reach * c_gen
        b += reach * (t_wait + t_check)
        reach *= (1 - q)
    b += t_prompt + (1 - reach) * t_fix + reach * t_fallback
    return a, b


def build_options(task: str, ai: pd.DataFrame, checks: pd.DataFrame, sessions: pd.DataFrame,
                  params: dict) -> list[Option]:
    P = params.get("tasks", {}).get(task, {})
    G = params.get("global", {})
    e_H = P.get("e_H", G.get("e_H", 0.05))
    k_max = G.get("k_max", 3)

    # Human time inputs: benchmark estimates from params.json (GDPval expert completion and review
    # times), overridden by logged sessions in data/human/ if any exist.
    s = sessions[(sessions.task == task)] if len(sessions) else sessions
    alone = s[s.cond == "alone"] if len(s) else s
    T_H = (alone.minutes_total.mean() / 60) if len(alone) else P.get("T_H_hours", G.get("T_H_hours"))
    t_prompt = G.get("t_prompt_hours", 0.25)
    t_review = G.get("t_review_hours", 109 / 60)          # expert review of one AI deliverable
    t_reject = G.get("t_reject_failed_hours", 2 / 60)    # seeing that a run produced nothing
    t_edit = G.get("t_edit_hours", 0.25)                 # light edit: core-usable but not usable as is

    opts: list[Option] = []
    if T_H is not None:
        opts.append(Option("H", None, 0.0, T_H, e_H, "human alone", dict(T_H_hours=T_H, e_H=e_H)))

    t = ai[ai.task == task]
    ch = checks.merge(t[["attempt_id", "model", "grader_pass"]], on="attempt_id") if len(checks) else checks
    for model, mt in t.groupby("model"):
        c_gen = mt.cost_usd.mean()
        c_gr = mt.grade_cost.fillna(0).mean()
        t_wait = mt.latency_s.mean() / 3600
        ok_rate = (mt.failure_mode == "ok").mean()
        mc = ch[ch.model == model] if len(ch) else ch
        if not len(mc):
            continue
        n = len(mc); k_core = int(mc.usable.sum()); k_strict = int(mc.usable_strict.sum())
        est = (lambda k, n: wilson(k, n)[0]) if CONSERVATIVE else jeffreys
        q_strict = est(k_strict, n)                 # usable as delivered
        q_fix = est(k_core, n)                      # usable after a light edit
        t_check = ok_rate * t_review + (1 - ok_rate) * t_reject
        t_fix = t_edit * (1 - k_strict / k_core) if k_core else 0.0
        passed = mc[mc.grader_pass == True]
        precision = est(int(passed.usable_strict.sum()), len(passed)) if len(passed) else float("nan")
        precision_core = est(int(passed.usable.sum()), len(passed)) if len(passed) else float("nan")
        g = mt.grader_pass.fillna(False).astype(bool).mean()
        inp = dict(n_attempts=len(mt), ok_rate=ok_rate, usable_core=k_core, usable_strict=k_strict,
                   q_strict=q_strict, q_fix=q_fix, q_fix_ci=wilson(k_core, n),
                   grader_pass_rate=g, grader_passed=len(passed), precision_strict=precision,
                   precision_core=precision_core, c_gen=c_gen, c_grade=c_gr,
                   t_check_hours=t_check, t_fix_hours=t_fix, t_wait_hours=t_wait)
        opts.append(Option("AI_raw", model, c_gen, t_prompt, 1 - q_strict, "ship first AI output", inp))
        if g > 0 and not math.isnan(precision):
            opts.append(Option("AI_grader", model, (c_gen + c_gr) / g, t_prompt, 1 - precision,
                               "retry until AI grader passes, ship", inp))
        if T_H is not None:
            a_, b_ = expected_ai_human(q_fix, c_gen, t_prompt, t_check, t_wait, T_H, k_max, t_fix)
            opts.append(Option("AI_human", model, a_, b_, e_H,
                               f"human reviews each output, edits lightly, <= {k_max} tries, then does it alone", inp))
    return opts


def break_even_wage(opts: list[Option], L: float) -> tuple[float, Option | None]:
    """Lowest wage at which the cheapest AI option beats H. inf if never."""
    H = next((o for o in opts if o.name == "H"), None)
    if H is None:
        return float("nan"), None
    best_w, best_o = float("inf"), None
    for o in opts:
        if o.name == "H":
            continue
        da = (o.a + o.e * L) - (H.a + H.e * L)      # fixed-cost disadvantage of AI option
        db = H.b - o.b                               # hours saved
        if db <= 0:
            w = 0.0 if da < 0 else float("inf")
        else:
            w = max(0.0, da / db)
        if w < best_w:
            best_w, best_o = w, o
    return best_w, best_o


def cheapest(opts: list[Option], w: float, L: float) -> Option:
    return min(opts, key=lambda o: o.cost(w, L))


def grid(opts: list[Option], wages: list[float], losses: list[float]) -> pd.DataFrame:
    rows = []
    for L in losses:
        wstar, o = break_even_wage(opts, L)
        for w in wages:
            c = cheapest(opts, w, L)
            H = next(x for x in opts if x.name == "H")
            rows.append(dict(L=L, w=w, best=c.name, best_model=c.model, best_cost=c.cost(w, L),
                             human_cost=H.cost(w, L), reliability=1 - c.e,
                             break_even_w=wstar, break_even_option=(o.name if o else None),
                             break_even_model=(o.model if o else None)))
    return pd.DataFrame(rows)


def grader_vs_human(ai: pd.DataFrame, checks: pd.DataFrame) -> pd.DataFrame:
    if not len(checks):
        return pd.DataFrame()
    m = checks.merge(ai[["attempt_id", "task", "model", "grader_pass", "reps_unanimous", "mean_share"]], on="attempt_id")
    m["grader_pass"] = m.grader_pass.fillna(False).astype(bool)
    m["agree"] = m.grader_pass == m.usable.astype(bool)
    m["agree_strict"] = m.grader_pass == m.usable_strict.astype(bool)
    return m
