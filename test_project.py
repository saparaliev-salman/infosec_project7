import runpy,pathlib
root=pathlib.Path(__file__).resolve().parent
s=runpy.run_path(str(root/'tables.py'))
d=s['s']
assert len(d['grid'])==1010
assert all(j>p for n,p,j in s['P'])
assert all(p>j for n,p,j,*_ in s['N'])
assert abs(d['cuts'][0][2]-100*37/112)<1e-9
assert sum(d['rank'](i/100)[0][1]=='Claude Sonnet 4.6' for i in range(101))==34
assert all(d['rank'](i/100,3)[0][1]=='GPT-5.4-mini' for i in range(101))
assert len(s['G'])==139 and sum(not x[1] for x in s['G'])==22 and all(x[2] for x in s['G'])
assert len(s['tables'])==8
print('All frozen-data checks passed.')
