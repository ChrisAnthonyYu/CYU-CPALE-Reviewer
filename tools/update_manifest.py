"""
update_manifest.py - generates data/manifest.json for local testing & offline fallback.

Usage:  python3 tools/update_manifest.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SKIP = {"catalog.json", "renames.json", "manifest.json", "progress.json", "cpale-progress.json"}
EXTS = {".json", ".md", ".pdf"}

def main():
    paths = []
    for p in sorted(DATA.rglob("*")):
        if not p.is_file():
            continue
        if p.name.startswith(".") or p.name in SKIP:
            continue
        if p.suffix.lower() not in EXTS:
            continue
        paths.append(p.relative_to(DATA).as_posix())
    out = DATA / "manifest.json"
    out.write_text(json.dumps({"files": paths}, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(paths)} paths to {out.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
