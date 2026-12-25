"""
verify_recall.py  -  deterministic audit for a *-recall.json file (no AI needed).

Usage:  python3 verify_recall.py estate-tax-recall.json estate-tax.md

Checks
  1. every item has a unique id and a known type
  2. every cloze sentence has exactly one {{blank}}
  3. every sort item has a bucket that exists in its set's bucket list
  4. every item's "src" quote really appears in the note (this catches invented facts)
  5. coverage: lists the note's headings that produced no items
"""
import json, re, sys
from collections import Counter

TYPES = {"term", "fact", "list", "steps", "sort", "cloze"}
norm = lambda s: re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).lower().strip()

def main(recall_path, note_path):
    data = json.load(open(recall_path, encoding="utf-8"))
    note_raw = open(note_path, encoding="utf-8").read()
    note = norm(note_raw)
    items, sets, problems = data.get("items", []), data.get("sets", {}), []
    ids = Counter(i.get("id") for i in items)
    for i in items:
        iid = i.get("id")
        if not iid or ids[iid] > 1: problems.append((iid, "missing or duplicate id"))
        if i.get("type") not in TYPES: problems.append((iid, f"unknown type {i.get('type')!r}"))
        if i.get("type") == "cloze" and len(re.findall(r"\{\{.+?\}\}", i.get("text", ""))) != 1:
            problems.append((iid, "cloze must contain exactly one {{blank}}"))
        if i.get("type") == "sort":
            b = (sets.get(i.get("set")) or {}).get("buckets")
            if b and i.get("bucket") not in b: problems.append((iid, f"bucket {i.get('bucket')!r} not in {b}"))
        src = i.get("src")
        if not src: problems.append((iid, "no src quote"))
        elif norm(src) not in note: problems.append((iid, f"src quote not found in the note: {src[:60]!r}"))
    # coverage: split the note by headings and see which sections have at least one item quoted from them
    sections, cur, buf = [], None, []
    for line in note_raw.split("\n"):
        if re.match(r"^#{2,3}\s", line):
            if cur is not None: sections.append((cur, "\n".join(buf)))
            cur, buf = line.strip(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None: sections.append((cur, "\n".join(buf)))
    quotes = [norm(i.get("src", "")) for i in items if i.get("src")]
    empty = [h for h, body in sections if len(body) > 600 and not any(q and q in norm(body) for q in quotes)]
    print(f"items: {len(items)} {dict(Counter(i.get('type') for i in items))}")
    print(f"problems: {len(problems)}")
    for p in problems[:40]: print("  ", p)
    print(f"sections longer than 600 characters with no item quoted from them: {len(empty)} of {len(sections)}")
    for h in empty[:25]: print("   -", h[:90])
    return 1 if problems else 0

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
