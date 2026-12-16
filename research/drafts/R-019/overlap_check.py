# R-019 overlap check (7-word shingles of stored text vs fetched docs in docs/<SRC>.bin; run from a folder holding docs/). Prototype for R-203.
import csv,subprocess,re,os,html,collections,json
B='C:/Users/richn/code/GBPowerMarkets/CSV/'
rd=lambda n:list(csv.DictReader(open(B+n+'.csv',encoding='utf-8-sig')))
src={s['source_id']:s for s in rd('SOURCES')}
def norm(t): return re.findall(r"[a-z0-9]+",t.lower())
# our texts
texts={}
keycol={}
import glob
for f in glob.glob(B+'*.csv'):
    n=os.path.basename(f)[:-4]
    if n.startswith('LK_') or n in('CHANGE_LOG','SOURCES'): continue
    rows=rd(n)
    if not rows: continue
    kc=list(rows[0])[0]
    for r in rows:
        for col,v in r.items():
            if col in('notes','summary_paragraph','quote_or_note') and len(v)>60:
                texts[(n,r[kc],col)]=norm(v)
print(len(texts))
K=7
sh=collections.defaultdict(set)
for k,w in texts.items():
    for i in range(len(w)-K+1): sh[tuple(w[i:i+K])].add(k)
# docs
def doctext(sid):
    p=f'docs/{sid}.bin'
    if not os.path.exists(p) or os.path.getsize(p)==0: return ''
    b=open(p,'rb').read(8)
    if b[:4]==b'%PDF':
        r=subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True)
        return r.stdout.decode('utf-8','ignore')
    t=open(p,encoding='utf-8',errors='ignore').read()
    t=re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>',' ',t); t=re.sub(r'(?s)<[^>]+>',' ',t)
    return html.unescape(t)
res=[]
for sid in sorted(src):
    d=norm(doctext(sid))
    if not d: continue
    hits=collections.defaultdict(list)
    for i in range(len(d)-K+1):
        g=tuple(d[i:i+K])
        if g in sh:
            for k in sh[g]: hits[k].append(i)
    for k,pos in hits.items():
        # longest run of consecutive positions
        pos=sorted(set(pos)); best=run=1
        for a,b in zip(pos,pos[1:]):
            run=run+1 if b==a+1 else 1; best=max(best,run)
        res.append((best+K-1,sid,k,len(pos)))
res.sort(reverse=True)
json.dump(res,open('ov.json','w'))
for r in res[:60]: print(r)
print(len(res))
