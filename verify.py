from importlib import metadata
import pathlib,keyword,csv
root=pathlib.Path(__file__).resolve().parent
rows=set()
for dist in metadata.distributions():
    for file in dist.files or []:
        parts=file.parts
        if len(parts)==2 and parts[1]=='__init__.py': m=parts[0]
        elif len(parts)==1 and file.suffix=='.py': m=file.stem
        else: continue
        if m.isascii() and m.isidentifier() and not keyword.iskeyword(m) and not m.startswith('_') and dist.locate_file(file).is_file():
            rows.add((m,dist.name,dist.version))
with (root/'files.csv').open('w',newline='') as f: csv.writer(f).writerows(sorted(rows))
