"""Compare a person's blind verdicts (data/human/ai_checks.json, exported from runs/site/check.html)
with the reference checks. Writes data/human/human_vs_reference.json, which the paper reads."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
key = json.loads((ROOT / "data/human/check_key.json").read_text())
ref = {c["attempt_id"]: c for c in json.loads((ROOT / "data/derived/reference_checks.json").read_text())["checks"]}
hum = json.loads((ROOT / "data/human/ai_checks.json").read_text())["checks"]
rows = []
for h in hum:
    aid = key[h["attempt_id"]]; r = ref[aid]
    rows.append(dict(item=h["attempt_id"], attempt_id=aid, human=int(h["usable"]), reference=int(r["usable"]),
                     reference_strict=int(r["usable_strict"]), check_minutes=h.get("check_minutes"), note=h.get("note", "")))
n = len(rows); agree = sum(x["human"] == x["reference"] for x in rows)
a_unver = [x for x in rows if ref[x["attempt_id"]]["verdict"] == "unverified"]
out = dict(n=n, agree=agree, human_usable=sum(x["human"] for x in rows), reference_usable=sum(x["reference"] for x in rows),
           median_check_minutes=sorted(x["check_minutes"] or 0 for x in rows)[n // 2] if n else None,
           unverified_workbook_human_verdict=(a_unver[0]["human"] if a_unver else None), rows=rows)
(ROOT / "data/human/human_vs_reference.json").write_text(json.dumps(out, indent=1))
print(f"human agreed with reference checks on {agree}/{n}")
for x in rows:
    if x["human"] != x["reference"]:
        print("  disagree:", x["item"], x["attempt_id"].split(":")[1], "human", x["human"], "ref", x["reference"], x["note"][:80])
