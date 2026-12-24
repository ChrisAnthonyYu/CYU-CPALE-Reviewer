# One-command patcher for CYU CPALE Reviewer v1.6
from pathlib import Path

p = Path("index.html")
if not p.exists():
    raise FileNotFoundError("Place this script in the same folder as your index.html and run: python3 patch_index.py")

html = p.read_text(encoding="utf-8")

replacements = [
    (
        "arr.forEach(q=>{const x={...q,set:title,file:f,group,sub:subId||f.split('/')[0],topicName:t.name};o.push(x);set.qs.push(x)});",
        "arr.forEach(q=>{const x={...q,id:`${f}::${q.id}`,rawId:q.id,set:title,file:f,group,sub:subId||f.split('/')[0],topicName:t.name};o.push(x);set.qs.push(x)});",
    ),
    (
        "<div class=\"qhdr-sub\">[${fx(q.id)}] ${fx(q.topicName||q.topic||'')}</div>",
        "<div class=\"qhdr-sub\">[${fx(q.rawId??q.id)}] ${fx(q.topicName||q.topic||'')}</div>",
    ),
    (
        "caches.open('cpale-v7')",
        "caches.open('cpale-v8')",
    ),
]

for old, new in replacements:
    if old in html:
        html = html.replace(old, new)
        print("Patched:", old[:50])
    else:
        print("Already patched or not found:", old[:50])

old_recall = """function parseRecallFromMd(text){
  const fcRows=parseMdTableRows(extractMdSection(text,/^#{2,3}\s+.*flashcard/i));
  const ioRows=parseMdTableRows(extractMdSection(text,/^#{2,3}\s+.*in\s+or\s+out/i));
  const mRows=parseMdTableRows(extractMdSection(text,/^#{2,3}\s+.*matching/i));
  return{
    flashcards:fcRows.filter(r=>r.length>=2).map(r=>({front:r[0],back:r[1]})),
    inout:ioRows.filter(r=>r.length>=2).map(r=>({item:r[0],ans:/out/i.test(r[1])?'OUT':'IN',why:r[2]||''})),
    matching:mRows.filter(r=>r.length>=2).map(r=>({term:r[0],match:r[1]}))
  };
}"""

new_recall = """function parseRecallFromMd(text){
  const fcRows=parseMdTableRows(extractMdSection(text,/^#{2,3}\s+.*(flashcard|30-second\s+recall|recall)/i));
  const ioRows=parseMdTableRows(extractMdSection(text,/^#{2,3}\s+.*in\s+or\s+out/i));
  const mRows=parseMdTableRows(extractMdSection(text,/^#{2,3}\s+.*(matching|all\s+the\s+hooks)/i));
  return{
    flashcards:fcRows.filter(r=>r.length>=2).map(r=>({front:r[0],back:r[1]})),
    inout:ioRows.filter(r=>r.length>=2).map(r=>{
      const shifted=r.length>=4&&/^\d+$/.test(r[0]);
      const item=shifted?r[1]:r[0],ansRaw=shifted?r[2]:r[1],why=shifted?r[3]:(r[2]||'');
      return{item,ans:/out/i.test(ansRaw)?'OUT':'IN',why};
    }),
    matching:mRows.filter(r=>r.length>=2).map(r=>({term:r[0],match:r[1]}))
  };
}"""

if old_recall in html:
    html = html.replace(old_recall, new_recall)
    print("Patched: parseRecallFromMd()")
else:
    print("parseRecallFromMd() already patched or differs slightly.")

p.write_text(html, encoding="utf-8")
print("Done! Saved updated index.html")
