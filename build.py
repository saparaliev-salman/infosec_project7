from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
from xml.sax.saxutils import escape
import csv, re,runpy
T=runpy.run_path('tables.py')['tables']
for n,f in [('R','Serif-Regular'),('B','Serif-Bold'),('S','Sans-Regular'),('H','Sans-Bold')]:
    fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/liberation/Liberation'+f+'.ttf'))
refs=Path('references.txt').read_text().strip()
titles={'D1':'Topic registration','D2':'Research proposal','D3':'Literature review','D4':'Live demonstration','paper':'Package Hallucinations in AI Coding Assistants'}
names=['D1_Topic','D2_Proposal','D3_Literature_Review','D4_Live_Demo','D5_Paper']
def table(x):
    if x=='%compare':return 'Prior approaches',['Study','Evidence','Main limitation'],[['Spracklen [1]','Counts and retries','Older model cohort'],['Churilov [2]','Revised registry checks','Different refusal rates'],['Raj and Sahu [4]','Metadata classifier','Requires reliable labels'],['Liu et al. [6]','Constrained decoding','Needs decoder access'],['Spracklen et al. [7]','Model updates','Requires weight access']]
    i=int(x[1:]);title,h,r=T[i-1]
    return 'TABLE '+['I','II','III','IV','V','VI','VII','VIII'][i-1]+'.  '+title,h,r
def item(l,w,sz,draw=None):
    if l.startswith('%'):
        title,h,r=table(l)
        rows=[h]+r
        f=min(sz-.4,9 if paper else 10.5)
        def widths():return [max(fm.stringWidth(str(t),'B',f) for t in col)+5 for col in zip(*rows)]
        while sum(widths())>w:f-=.1
        widths0=widths();ws=[x+(w-sum(widths0))/len(h) for x in widths0]
        ht=f*1.55
        if draw:
            x,y=draw;c.setFont('B',min(9.5,f+.8));c.drawCentredString(x+w/2,y-11,title)
            y-=18
            for i,row in enumerate(rows):
                c.setLineWidth(.45 if i<2 else .13);c.line(x,y,x+w,y)
                xx=x;c.setFont('B' if not i else 'R',f)
                for j,t in enumerate(row):
                    if j==0 or l=='%compare':c.drawString(xx+1,y-ht*.73,str(t))
                    else:c.drawRightString(xx+ws[j]-1,y-ht*.73,str(t))
                    xx+=ws[j]
                y-=ht
            c.line(x,y,x+w,y)
        return 26+ht*len(rows)
    head=l.startswith('#');ref=l.startswith('[')
    font=('B' if head else 'R') if paper else ('H' if head else 'R')
    f=sz+1 if head else (min(sz,9 if paper else 10.5) if ref else sz)
    st=ParagraphStyle('s',fontName=font,fontSize=f,leading=f*(1.22 if ref else 1.28 if paper else 1.32),alignment=0 if head or ref else 4,textColor=('#005E5B' if head and not paper else '#101820'))
    p=Paragraph(escape(l.lstrip('#')),st);hh=p.wrap(w,900)[1]
    if draw:p.drawOn(c,draw[0],draw[1]-hh)
    return hh+(4 if ref else 6 if paper else 9)
for num,(key,title) in enumerate(titles.items()):
    paper=key=='paper';c=Canvas('submission/'+names[num]+'.pdf',pagesize=(612,792));c.setTitle(title);c.setAuthor('Salman Saparaliev')
    pages=Path(key+'.txt').read_text().replace('%refs',refs).strip().split('\n@\n')
    for k,page in enumerate(pages):
        lines=page.splitlines();w=251 if paper else 492;top=733 if paper else 648
        if paper and not k:
            c.setFont('R',23);c.drawCentredString(306,724,title);c.setFont('R',15);c.drawCentredString(306,695,'Salman Saparaliev');c.setFont('R',11);c.drawCentredString(306,677,'ComCIF24, Information Security');top=655
        if not paper:
            c.setFillColorRGB(.03,.18,.23);c.setFont('H',10);c.drawString(60,738,'INFORMATION SECURITY     /     '+key+'     /     PROJECT 7');c.setFont('H',25);c.drawString(60,694,title);c.setFont('S',11);c.drawString(60,669,'Salman Saparaliev, ComCIF24     •     Package hallucinations in AI coding assistants')
        sz=11 if paper else 12
        while True:
            hs=[item(l,w,sz) for l in lines]
            if paper:
                cut=min((i for i in range(1,len(lines)) if not lines[i-1].startswith('#')),key=lambda i:max(sum(hs[:i]),sum(hs[i:])))
            else: cut=len(lines)
            if max(sum(hs[:cut]),sum(hs[cut:]))<=top-57:break
            sz-=.1
        print(key,k+1,round(sz,2),int(sum(hs[:cut])),int(sum(hs[cut:])))
        for col,part in enumerate([lines[:cut],lines[cut:]]):
            y=top
            for l in part:y-=item(l,w,sz,((46 if paper else 60)+col*269,y))
        c.setFont('R',9);c.drawCentredString(306,31,str(k+1));c.showPage()
    c.save()
def esc(t):return t.replace('%',r'\%').replace('_',r'\_').replace('−','$-$').replace('“',"``").replace('”',"''").replace('’',"'").replace('–','--')
with open('paper.tex','w') as out:
    def put(t):print(t,file=out)
    put(r'''\documentclass[conference]{IEEEtran}
\usepackage{graphicx,url}
\begin{document}
\title{Package Hallucinations in AI Coding Assistants}
\author{\IEEEauthorblockN{Salman Saparaliev}\IEEEauthorblockA{ComCIF24, Information Security}}
\maketitle''')
    for l in Path('paper.txt').read_text().splitlines():
        if l=='@':continue
        if l=='#Abstract':put(r'\begin{abstract}')
        elif l=='#References':continue
        elif l=='%refs':
            put(r'\begin{thebibliography}{12}')
            for i,r in enumerate(refs.splitlines(),1):
                t=esc(r.split('] ',1)[1]);t=re.sub('(https://.*)',lambda m:r'\url{'+m[1]+'}',t)
                put(r'\bibitem{r'+str(i)+'} '+t)
            put(r'\end{thebibliography}')
        elif l.startswith('%'):
            t,h,r=table(l);put(r'\begin{table}[!ht]\centering\caption{'+esc(t.split('  ',1)[1])+r'}\resizebox{\columnwidth}{!}{\begin{tabular}{l'+'r'*(len(h)-1)+r'}\hline')
            for row in [h]+r:put(' & '.join(esc(str(t)) for t in row)+r' \\')
            put(r'\hline\end{tabular}}\end{table}')
        elif l.startswith('#'):
            if l.startswith('#I. '):put(r'\end{abstract}')
            put((r'\section*{' if l.startswith('#Appendix') else r'\subsection*{' if re.match(r'#[A-F]\.',l) else r'\section*{')+esc(l[1:])+'}')
        else:put(esc(l)+'\n')
    put(r'\end{document}')
