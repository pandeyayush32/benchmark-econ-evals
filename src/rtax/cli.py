"""`rtax` command line. python -m rtax.cli <cmd> ..."""
from __future__ import annotations

import argparse
import sys

from .data import DERIVED


def _tasks_from(args) -> list[str]:
    if args.tasks:
        return args.tasks
    import pandas as pd
    s = pd.read_csv(DERIVED / args.sample)
    return s.task_id.tolist()


def main(argv=None):
    p = argparse.ArgumentParser(prog="rtax")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="generate attempts")
    r.add_argument("--models", nargs="+", required=True)
    r.add_argument("--attempts", type=int, default=1)
    r.add_argument("--phase", default="pilot")
    r.add_argument("--arm", default="base")
    r.add_argument("--effort", default=None)
    r.add_argument("--max-tokens", type=int, default=32000)
    r.add_argument("--tasks", nargs="*", help="explicit task ids")
    r.add_argument("--sample", default="sample_core.csv", help="csv in data/derived with task_id column")

    g = sub.add_parser("grade", help="grade attempts")
    g.add_argument("--grader", required=True)
    g.add_argument("--reps", type=int, default=3)
    g.add_argument("--phase", default="grading")
    g.add_argument("--models", nargs="*", help="only attempts from these worker models")
    g.add_argument("--tasks", nargs="*")
    g.add_argument("--sample", default="sample_core.csv")

    s = sub.add_parser("status", help="spend and counts")
    v = sub.add_parser("site", help="build static viewer into runs/site")
    v.add_argument("--tau", type=float, default=0.8)
    e = sub.add_parser("econ", help="print core tables")
    e.add_argument("--tau", type=float, default=0.8)
    d = sub.add_parser("deploy", help="rebuild runs/site and push it to Vercel (reliability-tax.vercel.app)")
    d.add_argument("--tau", type=float, default=0.8)

    args = p.parse_args(argv)
    if args.cmd == "run":
        from .run import run_batch
        run_batch(_tasks_from(args), args.models, args.attempts, args.phase, args.arm,
                  args.effort, args.max_tokens)
    elif args.cmd == "grade":
        from .grade import grade_batch
        grade_batch(_tasks_from(args), args.grader, args.reps, args.phase, args.models)
    elif args.cmd == "site":
        from .viewer import build_site
        build_site(args.tau)
    elif args.cmd == "deploy":
        import subprocess
        from .viewer import build_site, SITE
        build_site(args.tau)
        subprocess.run(["vercel", "deploy", "--prod", "--yes"], cwd=SITE, check=True)
        print("live at https://reliability-tax.vercel.app")
    elif args.cmd == "econ":
        from .econ import build
        import pandas as pd
        pd.set_option("display.width", 200)
        tm, reg, summ, ranks = build(args.tau)
        print(summ.to_string(index=False)); print(); print("rank by R:"); print(ranks)
    elif args.cmd == "status":
        from .db import connect
        con = connect()
        print("spend by phase:")
        for row in con.execute("SELECT phase, kind, ROUND(SUM(cost_usd),4), COUNT(*) FROM spend GROUP BY 1,2"):
            print("  ", tuple(row))
        print("attempts by model / failure_mode:")
        for row in con.execute("SELECT model, failure_mode, COUNT(*) FROM attempts GROUP BY 1,2 ORDER BY 1,2"):
            print("  ", tuple(row))
        print("grades:", con.execute("SELECT COUNT(*) FROM grades").fetchone()[0])


if __name__ == "__main__":
    main()
