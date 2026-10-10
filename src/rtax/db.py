"""SQLite run log. One file, four tables, append-only."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from .data import ROOT

DB_PATH = ROOT / "runs" / "runs.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS attempts (
  attempt_id   TEXT PRIMARY KEY,          -- f"{task_id}:{model}:{arm}:{k}"
  task_id      TEXT NOT NULL,
  model        TEXT NOT NULL,
  arm          TEXT NOT NULL,             -- 'base' (markdown->render) or 'scaffold'
  k            INTEGER NOT NULL,          -- attempt index, 0-based
  phase        TEXT NOT NULL,             -- spend-cap bucket: pilot|main|scaffold
  started_at   TEXT NOT NULL,
  input_tokens INTEGER, cached_input_tokens INTEGER, cache_write_tokens INTEGER,
  output_tokens INTEGER, reasoning_tokens INTEGER,
  latency_s    REAL,
  cost_usd     REAL,
  stop_reason  TEXT,
  failure_mode TEXT NOT NULL,             -- ok|refusal|empty|truncated|format_error|render_error|api_error|timeout
  error        TEXT,
  raw_text_path TEXT,                     -- runs/outputs/<attempt_id>.md
  deliverable_path TEXT,                  -- runs/outputs/<attempt_id>.<ext>
  prompt_meta  TEXT                       -- json: reference file chars, truncation
);
CREATE TABLE IF NOT EXISTS grades (
  attempt_id   TEXT NOT NULL,
  grader_model TEXT NOT NULL,
  rep          INTEGER NOT NULL,
  graded_at    TEXT NOT NULL,
  cost_usd     REAL,
  items        TEXT NOT NULL,             -- json list: [{rubric_item_id, pass, evidence}]
  points       REAL,                      -- sum of score for passed items (penalties negative)
  max_points   REAL,
  share        REAL,                      -- points / max_points
  penalties_hit INTEGER,
  PRIMARY KEY (attempt_id, grader_model, rep)
);
CREATE TABLE IF NOT EXISTS spend (
  phase TEXT NOT NULL, at TEXT NOT NULL, kind TEXT NOT NULL, cost_usd REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS human_grades (
  attempt_id TEXT NOT NULL, grader TEXT NOT NULL, graded_at TEXT NOT NULL,
  items TEXT NOT NULL, share REAL, PRIMARY KEY (attempt_id, grader)
);
"""


def connect(path: Path = DB_PATH) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def phase_spend(con, phase: str) -> float:
    r = con.execute("SELECT COALESCE(SUM(cost_usd),0) FROM spend WHERE phase=?", (phase,)).fetchone()
    return float(r[0])


def record_spend(con, phase: str, kind: str, cost: float, at: str):
    con.execute("INSERT INTO spend VALUES (?,?,?,?)", (phase, at, kind, cost))
    con.commit()


def insert_attempt(con, row: dict):
    cols = ",".join(row)
    con.execute(f"INSERT OR REPLACE INTO attempts ({cols}) VALUES ({','.join('?'*len(row))})",
                tuple(json.dumps(v) if isinstance(v, (dict, list)) else v for v in row.values()))
    con.commit()


def insert_grade(con, row: dict):
    cols = ",".join(row)
    con.execute(f"INSERT OR REPLACE INTO grades ({cols}) VALUES ({','.join('?'*len(row))})",
                tuple(json.dumps(v) if isinstance(v, (dict, list)) else v for v in row.values()))
    con.commit()


def attempt_exists(con, attempt_id: str) -> bool:
    return con.execute("SELECT 1 FROM attempts WHERE attempt_id=?", (attempt_id,)).fetchone() is not None
