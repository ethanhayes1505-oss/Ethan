import sys, json, os
ads, stores, out = sys.argv[1], sys.argv[2], sys.argv[3]
cache = {}
def load(d):
    if d not in cache:
        try:
            cache[d] = json.load(open(os.path.join(stores, d + '.json'), errors='ignore')).get('products', [])
        except Exception:
            cache[d] = None
    return cache[d]
def info(p):
    vs = p.get('variants', [])
    prices = sorted(float(v['price']) for v in vs if v.get('price'))
    comp = sorted(float(v['compare_at_price']) for v in vs if v.get('compare_at_price'))
    grams = sorted(v.get('grams') or 0 for v in vs)
    return dict(handle=p.get('handle', ''), title=(p.get('title') or '')[:70], ptype=(p.get('product_type') or '')[:25],
                pmin=prices[0] if prices else None, pmax=prices[-1] if prices else None,
                comp=comp[0] if comp else None, grams=grams[0] if grams else 0, nvar=len(vs))
rows = []
for l in open(ads):
    n, brand, desc, dom, kind, hint = l.rstrip('\n').split('\t')
    prods = load(dom)
    if prods is None:
        rows.append((n, brand, dom, 'STORE NOT READ', '', '', '', '', '')); continue
    cands = [p for p in prods if kind == 'products' and hint and p.get('handle', '').startswith(hint)]
    how = 'matched' if len(cands) == 1 else ('multi:%d' % len(cands) if cands else 'nomatch')
    show = cands[:3] if cands else prods[:3]
    for p in show:
        i = info(p)
        rows.append((n, brand, dom, how + '/%d' % len(prods), i['handle'][:40], i['title'], i['pmin'], i['pmax'], i['comp'], i['grams'], i['ptype']))
with open(out, 'w') as f:
    for r in rows:
        f.write('\t'.join(str(x) for x in r) + '\n')
print(len(rows))
