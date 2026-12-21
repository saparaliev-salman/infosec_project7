import csv,pathlib,html,runpy
root=pathlib.Path(__file__).resolve().parent
s=runpy.run_path(str(root/'study.py'))
a=runpy.run_path(str(root/'audit.py'))
P=s['pairs']
N=s['new']
G=a['gold']
tables=[
('Historical package mentions',['Model','Py errors / total','JS errors / total'],[[n,f'{h}/{t}',f'{j}/{u}' if j else 'N/A'] for n,h,t,j,u in s['old']]),
('Frontier rates (%)',['Model','Py mentions','JS mentions','Py outputs','JS outputs'],[[n,*[f'{x:.2f}' for x in v]] for n,*v in N]),
('Matched model rates (%)',['Model','Py','JS','JS minus Py (pp)'],[[n,f'{p:.2f}',f'{j:.2f}',f'{j-p:+.2f}'] for n,p,j in P]),
('Sensitivity to model selection (pp)',['Cohort','Mean','2.5th','97.5th','Min','Max'],[[n,*[f'{x:.2f}' for x in v]] for n,*v in s['stats']]),
('Rates by Python mention share (%)',['Model','0%','25%','50%','75%','100%'],[[n,*[f'{s["mix"](p,j,w/100):.3f}' for w in range(0,101,25)]] for n,p,j,*_ in N]),
('Rank changes by Python mention share',['First model','Second model','Share (%)'],[[x,y,f'{z:.2f}'] for x,y,z in s['cuts']]),
('Local validation of known labels',['Check','Matched','Missed','Miss rate'],[[n,sum(r[i] for r in G),sum(not r[i] for r in G),f'{100*sum(not r[i] for r in G)/len(G):.2f}%'] for i,n in [(1,'Distribution name'),(2,'Module mapping')]]),
('Examples from the file inventory',['Module','Distribution','Version'],[r for r in list(csv.reader((root/'files.csv').open())) if r[0] in ['PIL','yaml','sklearn','dateutil','aiohttp','docx']])]
doc='<meta charset="utf-8"><title>Project 7 results</title><style>body{font:17px Arial;margin:5% auto;max-width:900px;color:#12334a}td,th{padding:8px;text-align:right;border-bottom:1px solid #c9dada}td:first-child,th:first-child{text-align:left}table{width:100%}h2{margin-top:45px}</style><h1>Package hallucinations</h1>Salman Saparaliev, ComCIF24'
for i,(title,head,rows) in enumerate(tables,1):
    with (root/'results'/f'T{i}.csv').open('w',newline='') as f: csv.writer(f).writerows([head]+rows)
    doc+='<h2>'+title+'</h2><table>'+''.join('<tr>'+''.join('<td>'+html.escape(str(x))+'</td>' for x in row)+'</tr>' for row in [head]+rows)+'</table>'
(root/'results'/'tables.html').write_text(doc,encoding='utf8')
