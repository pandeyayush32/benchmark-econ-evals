"""Download the GDPval parquet (prompts, rubrics, file URLs). Reference files are fetched lazily later."""
import ssl, sys, urllib.request
import certifi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rtax.data import PARQUET, HF_PARQUET_URL

PARQUET.parent.mkdir(parents=True, exist_ok=True)
if PARQUET.exists():
    print("already have", PARQUET)
else:
    print("fetching", HF_PARQUET_URL)
    ctx = ssl.create_default_context(cafile=certifi.where())
    with urllib.request.urlopen(HF_PARQUET_URL, context=ctx) as r, open(PARQUET, 'wb') as f:
        f.write(r.read())
    print("saved", PARQUET, PARQUET.stat().st_size, "bytes")
