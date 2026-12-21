"""Offline secondary analysis. No package installation or model calls."""
import csv, itertools, statistics as st, pathlib, sys, random
root=pathlib.Path(__file__).resolve().parent
out=root/'results'
out.mkdir(exist_ok=True)
def read(name):
    with (root/name).open(encoding='utf8') as f:
        return list(csv.reader(f))[1:]
def save(name,head,rows):
    with (out/name).open('w',newline='',encoding='utf8') as f:
        csv.writer(f).writerows([head]+rows)
old=read('counts.csv')
assert len(old)==16 and len(set(r[0] for r in old))==16
pairs=[(n,100*int(a)/int(b),100*int(c)/int(d)) for n,a,b,c,d in old if c]
assert len(pairs)==14
py=[100*int(r[1])/int(r[2]) for r in old]
js=[r[2] for r in pairs]
gap=[j-p for _,p,j in pairs]
print('Full Python, JavaScript, paired Python, paired JS minus Python (pp)',st.mean(py),st.mean(js),st.mean(p for n,p,j in pairs),st.mean(gap))
save('baseline.csv',['model','Python %','JavaScript %','JS minus Python pp'],[[n,p,j,j-p] for n,p,j in pairs])
new=[(n,*map(float,v)) for n,*v in read('frontier.csv')]
assert len(new)==5 and all(0<=x<=100 for n,*v in new for x in v)
def mix(p,j,w): return w*p+(1-w)*j
def rank(w,k=1):
    return sorted((mix(r[k],r[k+1],w),r[0]) for r in new)
grid=[]
for k,metric in [(1,'mention'),(3,'generation')]:
    for i in range(101):
        for pos,(v,n) in enumerate(rank(i/100,k),1):
            grid.append([metric,i,n,round(v,6),pos])
save('mix.csv',['metric','Python share %','model','rate %','rank'],grid)
for w in [0,.25,.5,.75,1]:
    print(w,rank(w),rank(w,3)[0])
def cross(a,b):
    x,y=a[2]-b[2],a[1]-b[1]
    return x/(x-y) if x*y<0 else None
cuts=[]
for a,b in itertools.combinations(new,2):
    v=cross(a,b)
    if v is not None: cuts.append([a[0],b[0],100*v])
save('crossings.csv',['a','b','Python share %'],cuts)
print('Crossings',cuts)
rng=random.Random(20261221)
def interval(values):
    draws=sorted(st.mean(rng.choices(values,k=len(values))) for _ in range(10000))
    return [st.mean(values),draws[249],draws[9749],min(values),max(values)]
stats=[['USENIX',*interval(gap)],['Frontier',*interval([j-p for n,p,j,*_ in new])]]
print(stats)
save('sensitivity.csv',['cohort','mean JS-Py','p2.5','p97.5','min','max'],stats)
a,b=new[:2]
bounds=[cross([a[0],a[1]+u,a[2]+v],[b[0],b[1]+s,b[2]+t])*100 for u,v,s,t in itertools.product([-.005,.005],repeat=4)]
print('Rounding envelope %',min(bounds),max(bounds))
save('rounding.csv',['corner','Python share %'],list(enumerate(bounds,1)))
if len(sys.argv)>1:
    w=float(sys.argv[1])/100
    if not 0<=w<=1: raise ValueError('Use a share from 0 to 100')
    print('Selected Python share',100*w)
    for value,name in rank(w): print(f'{name:22} {value:.4f}%')
