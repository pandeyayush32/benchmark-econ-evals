"""Worker prompt. The reference bundle sits in `system` so it caches across attempts on a task."""
from __future__ import annotations

from .files import reference_bundle

OUTPUT_CONTRACT = """
# Output format (strict)

Produce every deliverable the task asks for. Wrap each one in a block:

<deliverable name="FILENAME.ext" type="docx|pdf|xlsx|md">
...content...
</deliverable>

Rules:
- `name` is the file name you would hand in, with the extension the task asks for. If the task does not say, choose docx for documents, xlsx for spreadsheets.
- For type docx, pdf, or md: content is Markdown. Use # headings, bullet lists, numbered lists, **bold**, and pipe tables (| a | b |). No HTML.
- For type xlsx: content is a JSON object: {"sheets": [{"name": "Sheet1", "rows": [[cell, cell, ...], ...]}]}. Cells are strings, numbers, or Excel formulas as strings starting with "=". Row 1 of each sheet is the header row.
- Put nothing outside the deliverable blocks except, optionally, a short note in a <notes> block.
- Do not ask questions. Make reasonable assumptions and state them inside the deliverable where appropriate.
""".strip()


def build(task_row) -> tuple[str, str, dict]:
    """Return (system, user, meta)."""
    refs, meta = reference_bundle(task_row.task_id, task_row.reference_list)
    system = (
        f"You are an experienced professional working as: {task_row.occupation} "
        f"(sector: {task_row.sector}). Complete the assignment to the standard a senior "
        f"practitioner in this role would ship to a client or manager.\n\n"
        + (f"# Reference files\n\n{refs}\n\n" if refs else "")
        + OUTPUT_CONTRACT
    )
    user = f"# Assignment\n\n{task_row.prompt}"
    return system, user, meta
