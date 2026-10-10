"""Fetch GDPval reference files and turn them into prompt text."""
from __future__ import annotations

import csv
import io
import ssl
import urllib.parse
import urllib.request
from pathlib import Path

import certifi

from .data import RAW

REF_DIR = RAW / "reference_files"
HF_BASE = "https://huggingface.co/datasets/openai/gdpval/resolve/main/"
_CTX = ssl.create_default_context(cafile=certifi.where())

# Hard ceiling on characters per reference file in the prompt. Large sheets get truncated
# with an explicit marker so the model knows. Logged per attempt.
MAX_CHARS_PER_FILE = 60_000


def fetch(task_id: str, rel_path: str) -> Path:
    """Download one reference file (cached on disk). rel_path is e.g. 'reference_files/<hash>/x.xlsx'."""
    dest = REF_DIR / task_id / Path(rel_path).name
    if dest.exists():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = HF_BASE + urllib.parse.quote(rel_path)
    with urllib.request.urlopen(url, context=_CTX, timeout=120) as r:
        dest.write_bytes(r.read())
    return dest


def extract_text(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".xlsx":
        return _xlsx(path)
    if ext == ".csv":
        return path.read_text(errors="replace")
    if ext == ".txt" or ext == ".md":
        return path.read_text(errors="replace")
    if ext == ".docx":
        return _docx(path)
    if ext == ".pptx":
        return _pptx(path)
    if ext == ".pdf":
        return _pdf(path)
    raise ValueError(f"unsupported reference type: {path.name}")


def _xlsx(path: Path) -> str:
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    out = []
    for ws in wb.worksheets:
        out.append(f"### Sheet: {ws.title}")
        buf = io.StringIO()
        w = csv.writer(buf)
        for row in ws.iter_rows(values_only=True):
            if any(c is not None for c in row):
                w.writerow(["" if c is None else c for c in row])
        out.append(buf.getvalue())
    return "\n".join(out)


def _docx(path: Path) -> str:
    import docx
    d = docx.Document(str(path))
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        parts.append("")
        for row in t.rows:
            parts.append(" | ".join(c.text.strip() for c in row.cells))
    return "\n".join(parts)


def _pptx(path: Path) -> str:
    from pptx import Presentation
    prs = Presentation(str(path))
    out = []
    for i, slide in enumerate(prs.slides, 1):
        out.append(f"### Slide {i}")
        for shape in slide.shapes:
            if shape.has_text_frame:
                out.append(shape.text_frame.text)
    return "\n".join(out)


def _pdf(path: Path) -> str:
    from pdfminer.high_level import extract_text as pdf_extract
    return pdf_extract(str(path))


def reference_bundle(task_id: str, rel_paths: list[str]) -> tuple[str, dict]:
    """Return (prompt_text, meta). meta records per-file chars and truncation."""
    blocks, meta = [], {}
    for rp in rel_paths:
        p = fetch(task_id, rp)
        txt = extract_text(p)
        truncated = len(txt) > MAX_CHARS_PER_FILE
        if truncated:
            txt = txt[:MAX_CHARS_PER_FILE] + "\n[... TRUNCATED: file continues ...]"
        meta[p.name] = {"chars": len(txt), "truncated": truncated}
        blocks.append(f"<reference_file name=\"{p.name}\">\n{txt}\n</reference_file>")
    return "\n\n".join(blocks), meta
