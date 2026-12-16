import json,os,re,csv,collections
cards=json.load(open('cap4/cards.json'))
def root(d):
    p=d.split('.'); n=3 if d.endswith(('.co.uk','.com.au','.co.nz','.com.br')) else 2
    return '.'.join(p[-n:])
cache={}
def load(d):
    if d in cache: return cache[d]
    r=None
    for base in('stores3','stores2','stores'):
        for dd in(d,root(d)):
            f=f'{base}/{dd}.json'
            if os.path.exists(f):
                try:
                    j=json.load(open(f,errors='ignore')); ps=j.get('products',[]) if isinstance(j,dict) else []
                    ps=[p for p in ps if isinstance(p,dict) and p.get('title') and p.get('handle')]
                    if ps: r=ps;break
                except: pass
        if r: break
    cache[d]=r; return r
ING=re.compile(r'supplement|capsule|gumm|vitamin|powder|drops|tincture|probiotic|softgel|tablet|serum|cream|balm|\boil\b|soap|shampoo|lotion|spray|patch|collagen|protein|coffee|tea\b|snack|sauce|candle|perfume|fragrance|cleanser|moisturi|mask\b|deodorant|toothpaste|gel\b|wash\b',re.I)
APP=re.compile(r'shirt|tee\b|hoodie|sweater|jacket|pants|jeans|legging|dress|bra\b|brief|underwear|sock|shoe|sneaker|boot|sandal|slipper|hat\b|cap\b|beanie|glove|scarf|skirt|shorts|coat|vest|bikini|swim|jersey|pajama|robe|cardigan|blouse|top\b|trouser|polo|suit',re.I)
PROT=re.compile(r'protection|warranty|insurance|priority|gift card|e-?book|guide|digital|route|shipping',re.I)
STOP=set('the a an and or for of to with in on your my our is are this that com www pages products collections'.split())
def toks(s): return {t for t in re.findall(r'[a-z0-9]+',s.lower()) if len(t)>2 and t not in STOP}
out=[]
for i,c in enumerate(cards,1):
    d=c.get('domain','')
    ps=load(d) if d else None
    if not ps: out.append(dict(n=i,row=c['row'],col=c['col'],domain=d,days=c.get('days'),status='nostore')); continue
    cands=[p for p in ps if p.get('variants') and not PROT.search(p['title'])]
    if not cands: out.append(dict(n=i,row=c['row'],col=c['col'],domain=d,days=c.get('days'),status='nostore')); continue
    path=c.get('path','')
    m=re.search(r'/products/([^.\s?…]*)',path)
    best=None;how=''
    if m and len(m.group(1))>=4:
        hit=[p for p in cands if p['handle'].startswith(m.group(1))]
        if hit: best=hit[0];how='link'
    if not best:
        q=toks(path+' '+c.get('headline',''));bs=0
        for p in cands:
            s=len(q&toks(p['title']+' '+p['handle']))
            if s>bs: bs=s;best=p
        how=f'words{bs}' if best else ''
    if not best:
        best=max(cands,key=lambda p:len(p.get('images',[])));how='guess'
    pr=sorted(float(v['price'] or 0) for v in best['variants'])
    txt=best['title']+' '+(best.get('product_type') or '')
    ing=sum(1 for p in cands if ING.search(p['title']+' '+(p.get('product_type') or '')))
    app=sum(1 for p in cands if APP.search(p['title']+' '+(p.get('product_type') or '')))
    out.append(dict(n=i,row=c['row'],col=c['col'],domain=d,days=c.get('days'),status=how,title=best['title'],handle=best['handle'],lo=pr[0],hi=pr[-1],nprod=len(cands),ing=ing,app=app,
        kind='ing' if ING.search(txt) else 'app' if APP.search(txt) else 'other',grams=best['variants'][0].get('grams')))
json.dump(out,open('cap4/matched.json','w'),indent=1)
c=collections.Counter(o['status'].rstrip('0123456789') for o in out); print(dict(c))
k=collections.Counter(o.get('kind','-') for o in out); print(dict(k))
