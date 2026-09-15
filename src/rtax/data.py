"""GDPval dataset loading and task-universe filtering."""
from __future__ import annotations

import ast
import json
import os
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
DERIVED = ROOT / "data" / "derived"
PARQUET = RAW / "gdpval.parquet"
HF_PARQUET_URL = (
    "https://huggingface.co/datasets/openai/gdpval/resolve/main/data/train-00000-of-00001.parquet"
)

# Deliverable types the renderer can produce and the grader can read.
FEASIBLE_DELIVERABLE_EXT = {".docx", ".pdf", ".xlsx", ".csv", ".md", ".txt"}
# Reference types we can turn into text for the prompt.
FEASIBLE_REFERENCE_EXT = {".docx", ".pdf", ".xlsx", ".csv", ".txt", ".pptx"}


def _lst(s) -> list[str]:
    if s is None:
        return []
    if isinstance(s, str):
        return ast.literal_eval(s) if s.strip() else []
    return list(s)


def _exts(files: list[str]) -> set[str]:
    return {os.path.splitext(f)[1].lower() for f in files}


def load_gdpval(path: Path = PARQUET) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"{path} missing; run scripts/00_fetch_gdpval.py")
    df = pd.read_parquet(path)
    df["deliverable_list"] = df.deliverable_files.map(_lst)
    df["reference_list"] = df.reference_files.map(_lst)
    df["rubric"] = df.rubric_json.map(json.loads)
    return df


def describe_task(row) -> dict:
    rub = row.rubric
    d_ext = _exts(row.deliverable_list)
    r_ext = _exts(row.reference_list)
    pos = [it["score"] for it in rub if it["score"] > 0]
    neg = [it["score"] for it in rub if it["score"] < 0]
    return {
        "task_id": row.task_id,
        "sector": row.sector,
        "occupation": row.occupation,
        "n_deliverables": len(row.deliverable_list),
        "deliverable_ext": "|".join(sorted(d_ext)),
        "n_references": len(row.reference_list),
        "reference_ext": "|".join(sorted(r_ext)),
        "prompt_chars": len(row.prompt),
        "n_rubric_items": len(rub),
        "max_points": sum(pos),
        "n_penalty_items": len(neg),
        "penalty_points": sum(neg),
        "deliverable_feasible": d_ext <= FEASIBLE_DELIVERABLE_EXT,
        "reference_feasible": r_ext <= FEASIBLE_REFERENCE_EXT,
    }


def task_universe(df: pd.DataFrame) -> pd.DataFrame:
    """One row per task with the fields needed to decide inclusion and stratify."""
    out = pd.DataFrame([describe_task(r) for r in df.itertuples()])
    out["in_universe"] = out.deliverable_feasible & out.reference_feasible
    return out
