"""Render one frame of every scene in the catalog and check the gallery's files."""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
catalog = json.loads((ROOT / "web" / "catalog.json").read_text(encoding="utf-8"))
pieces = catalog if isinstance(catalog, list) else next(v for v in catalog.values() if isinstance(v, list))


def check(piece):
    name = piece["id"]
    missing = [ext for ext in ("mp4", "png", "txt") if not (ROOT / "web" / "media" / f"{name}.{ext}").is_file()]
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder) / "frame.txt"
        run = subprocess.run([sys.executable, "render.py", name, "--text", str(out)], cwd=ROOT, capture_output=True, text=True)
        lines = out.read_text(encoding="utf-8").splitlines() if out.exists() else []
    ok = run.returncode == 0 and len(lines) == 50 and max(map(len, lines)) <= 112 and any(line.strip() for line in lines)
    return name, ok and not missing, missing or run.stderr[-300:]


with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(check, pieces))
for name, ok, detail in results:
    print("ok  " if ok else "FAIL", name, "" if ok else detail)
print(f"{sum(ok for _, ok, _ in results)} of {len(results)} scenes render and have their media")
sys.exit(not results or any(not ok for _, ok, _ in results))
