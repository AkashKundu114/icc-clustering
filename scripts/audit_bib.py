import bibtexparser

with open('paper/manuscript/references.bib', 'r', encoding='utf-8') as f:
    db = bibtexparser.load(f)

for e in db.entries:
    print(f"{e.get('ID', ''):25} | {e.get('year', ''):4} | {e.get('author', '')[:30]:30} | {e.get('title', '')[:50]}")
