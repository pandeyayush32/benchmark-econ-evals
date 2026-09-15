# The Reliability Tax: what does a dependable unit of machine labor cost?

Independent study (Economics, advisor Prof. Michael Rizzo), 14 weeks starting 2026-09-15.

Measures the cost of one *accepted* piece of knowledge work from an AI model, including failed attempts, retries and verification, as a function of the reliability a buyer requires. Built on OpenAI's GDPval gold subset (220 tasks, 44 occupations, per-criterion rubrics).

## Layout

```
src/rtax/        library: dataset loading, task filtering, (later) harness, grader, cost meter
scripts/         one-off entry points, numbered in the order they are run
data/raw/        downloaded GDPval parquet + reference files (gitignored)
data/derived/    small derived tables that are committed (task universe, sample, price sheets)
runs/            attempt and grade logs (gitignored; archived separately)
docs/            pre-registration and memos that need to travel with the code
```

## Setup

```
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in keys
python scripts/00_fetch_gdpval.py
python scripts/01_task_universe.py
```

## Status

Week 1: dataset inspected, task universe filter built.
