"""Build a local inventory only on explicit request. Never import candidate modules."""
import csv,re,sys,pathlib,ast
from importlib import metadata
root=pathlib.Path(__file__).resolve().parent
def norm(n): return re.sub('[-_.]+','-',n).lower()
if '--capture' in sys.argv:
    mapping=metadata.packages_distributions()
    rows=sorted({(m,d,metadata.version(d)) for m,ds in mapping.items() if m.isidentifier() and m.isascii() and not m.startswith('_') for d in ds})
    with (root/'inventory.csv').open('w',newline='') as f: csv.writer(f).writerows(rows)
mapping={}
names=set()
with (root/'inventory.csv').open() as f:
    for m,d,v in csv.reader(f):
        mapping.setdefault(m,set()).add(d)
        names.add(norm(d))
def check(code):
    for node in ast.walk(ast.parse(code)):
        if isinstance(node,ast.Import): imports=[a.name for a in node.names]
        elif isinstance(node,ast.ImportFrom) and node.module and not node.level: imports=[node.module]
        else: continue
        for item in imports:
            m=item.split('.')[0]
            yield (m,norm(m) in names, bool(mapping.get(m)),','.join(sorted(mapping.get(m,[]))))
rows=[next(check('import '+m)) for m in sorted(mapping) if not __import__('keyword').iskeyword(m)]
print('Known module labels, direct misses, mapped misses',len(rows),sum(not r[1] for r in rows),sum(not r[2] for r in rows))
print('Multiple owners',sum(len(mapping[r[0]])>1 for r in rows))
for r in check('from PIL import Image\nimport aiohttp\nimport unavailable_course_placeholder_000'): print(r)
(root/'results').mkdir(exist_ok=True)
with (root/'results'/'audit.csv').open('w',newline='') as f:
    csv.writer(f).writerows([['module','direct_match','mapped_match','owners']]+rows)
with (root/'files.csv').open() as f: known={m for m,d,v in csv.reader(f)}
gold=[next(check('import '+m)) for m in sorted(known)]
for i in [1,2]:
    misses=[r[0] for r in gold if not r[i]]
    print('File-backed module labels, misses, miss rate',len(gold),len(misses),100*len(misses)/len(gold),misses)
with (root/'results'/'verified.csv').open('w',newline='') as f:
    csv.writer(f).writerows([['module','direct_match','mapped_match','owners']]+gold)
