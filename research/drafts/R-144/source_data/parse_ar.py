import re,html,json,sys
def money(s):
    s=html.unescape(s).replace('\xa0',' ').strip()
    neg='-' in s
    m=re.search(r'([\d,]+\.\d+|[\d,]+)',s)
    if not m: return None
    v=float(m.group(1).replace(',',''))
    return -v if neg else v
def parse(fn):
    b=open(fn,encoding='utf-8').read()
    secs=re.split(r'(?i)<h2[^>]*>',b)
    out={}
    for s in secs:
        m=re.match(r'\s*\(([B-D])\)',re.sub('<[^>]+>','',s))
        if not m: continue
        key=m.group(1); rows=[]
        for t in re.findall(r'(?is)<table.*?</table>',s):
            yrs=re.findall(r'(?is)<th[^>]*scope="col"[^>]*>(.*?)</th>',t)
            yrs=[re.sub('<[^>]+>','',y).strip() for y in yrs]
            body=re.search(r'(?is)<tbody>(.*?)</tbody>',t).group(1)
            for tr in re.findall(r'(?is)<tr>(.*?)</tr>',body):
                cells=[re.sub('<[^>]+>','',x).strip() for x in re.findall(r'(?is)<t[dh][^>]*>(.*?)</t[dh]>',tr)]
                if yrs and yrs[0].replace('\xa0',' ').startswith('Pot'):
                    pot=yrs[0].replace('\xa0',' '); yy=yrs[1:]; vals=[c for c in cells if c.replace('\xa0','').strip()]
                else:
                    pot=cells[0].replace('\xa0',' '); yy=yrs; vals=cells[1:]
                assert len(yy)==len(vals),(pot,yy,vals)
                for y,v in zip(yy,vals): rows.append((pot,y,money(v),v))
        out[key]=rows
    return out
if __name__=='__main__':
    for n in (4,5,6):
        d=parse(f'ar{n}.html')
        print(n,{k:len(v) for k,v in d.items()})
        print([ (a,b,c) for a,b,c,_ in d['B']] if n==5 else '')
