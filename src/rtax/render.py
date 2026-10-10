"""Parse <deliverable> blocks from model text and render real files."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

_BLOCK = re.compile(
    r'<deliverable\s+name="([^"]+)"\s+type="(docx|pdf|xlsx|md)"\s*>\s*(.*?)\s*</deliverable>',
    re.S | re.I,
)


class FormatError(Exception):
    pass


@dataclass
class Deliverable:
    name: str
    type: str
    content: str


def parse(text: str) -> list[Deliverable]:
    found = [Deliverable(n, t.lower(), c) for n, t, c in _BLOCK.findall(text)]
    if not found:
        raise FormatError("no <deliverable> block found")
    return found


def render_all(text: str, out_dir: Path, stem: str) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, d in enumerate(parse(text)):
        ext = d.type
        safe = re.sub(r"[^A-Za-z0-9._ -]", "_", Path(d.name).stem)[:80]
        p = out_dir / f"{stem}__{i}__{safe}.{ext}"
        if ext == "docx":
            _md_to_docx(d.content, p)
        elif ext == "pdf":
            _md_to_pdf(d.content, p)
        elif ext == "xlsx":
            _json_to_xlsx(d.content, p)
        else:
            p.write_text(d.content)
        paths.append(p)
    return paths


# ---------- markdown mini-parser (headings, bullets, numbered, tables, paragraphs) ----------

def _md_blocks(md: str):
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)", ln)
        if m:
            yield ("h", len(m.group(1)), m.group(2).strip()); i += 1; continue
        if ln.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            yield ("table", rows); continue
        m = re.match(r"^\s*[-*•]\s+(.*)", ln)
        if m:
            yield ("ul", m.group(1)); i += 1; continue
        m = re.match(r"^\s*\d+[.)]\s+(.*)", ln)
        if m:
            yield ("ol", m.group(1)); i += 1; continue
        para = [ln.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,6}\s|\s*[-*•]\s|\s*\d+[.)]\s|\s*\|)", lines[i]):
            para.append(lines[i].strip()); i += 1
        yield ("p", " ".join(para))


def _add_runs(par, text):
    """Bold via **x**; everything else plain."""
    for tok in re.split(r"(\*\*[^*]+\*\*)", text):
        if tok.startswith("**") and tok.endswith("**"):
            par.add_run(tok[2:-2]).bold = True
        elif tok:
            par.add_run(tok)


def _md_to_docx(md: str, path: Path):
    import docx
    doc = docx.Document()
    for b in _md_blocks(md):
        if b[0] == "h":
            doc.add_heading(b[2], level=min(b[1], 4))
        elif b[0] == "ul":
            _add_runs(doc.add_paragraph(style="List Bullet"), b[1])
        elif b[0] == "ol":
            _add_runs(doc.add_paragraph(style="List Number"), b[1])
        elif b[0] == "table":
            rows = b[1]
            ncol = max(len(r) for r in rows)
            t = doc.add_table(rows=len(rows), cols=ncol)
            t.style = "Table Grid"
            for r_i, r in enumerate(rows):
                for c_i, c in enumerate(r):
                    _add_runs(t.cell(r_i, c_i).paragraphs[0], c)
        else:
            _add_runs(doc.add_paragraph(), b[1])
    doc.save(str(path))


def _md_to_pdf(md: str, path: Path):
    from reportlab.lib.pagesizes import LETTER
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem
    from xml.sax.saxutils import escape

    styles = getSampleStyleSheet()
    def fmt(t):
        t = escape(t)
        return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    story = []
    for b in _md_blocks(md):
        if b[0] == "h":
            story.append(Paragraph(fmt(b[2]), styles[f"Heading{min(b[1], 4)}"]))
        elif b[0] in ("ul", "ol"):
            story.append(ListFlowable([ListItem(Paragraph(fmt(b[1]), styles["BodyText"]))],
                                      bulletType="bullet" if b[0] == "ul" else "1", start=None))
        elif b[0] == "table":
            rows = b[1]
            ncol = max(len(r) for r in rows)
            data = [[Paragraph(fmt(c), styles["BodyText"]) for c in r] + [""] * (ncol - len(r)) for r in rows]
            t = Table(data, repeatRows=1)
            t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey)]))
            story.append(t)
        else:
            story.append(Paragraph(fmt(b[1]), styles["BodyText"]))
        story.append(Spacer(1, 6))
    SimpleDocTemplate(str(path), pagesize=LETTER).build(story)


def _json_to_xlsx(content: str, path: Path):
    import openpyxl
    content = content.strip()
    content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content)
    try:
        spec = json.loads(content)
    except json.JSONDecodeError as e:
        raise FormatError(f"xlsx JSON invalid: {e}") from e
    if not isinstance(spec, dict) or "sheets" not in spec:
        raise FormatError("xlsx JSON missing 'sheets'")
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for sh in spec["sheets"]:
        ws = wb.create_sheet(title=str(sh.get("name", "Sheet"))[:31])
        for row in sh.get("rows", []):
            ws.append(row)
    wb.save(str(path))


# ---------- what the grader sees ----------

def describe_file(path: Path) -> dict:
    """Mechanical facts the grader gets alongside extracted text."""
    from .files import extract_text
    info = {"name": path.name, "ext": path.suffix.lower(), "bytes": path.stat().st_size}
    if path.suffix.lower() == ".pdf":
        from pdfminer.pdfpage import PDFPage
        with open(path, "rb") as f:
            info["pages"] = sum(1 for _ in PDFPage.get_pages(f))
    if path.suffix.lower() == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True)
        info["sheets"] = wb.sheetnames
    if path.suffix.lower() == ".docx":
        import docx
        d = docx.Document(str(path))
        words = sum(len(p.text.split()) for p in d.paragraphs)
        info["words"] = words
        info["pages_est"] = round(words / 450, 1)
    text = extract_text(path)
    info["chars"] = len(text)
    return info | {"text": text}
