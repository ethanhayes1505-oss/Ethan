import sys, json, os, re
tsv, d1, d2, out = sys.argv[1:5]
cache = {}
def load(d):
    if d in cache: return cache[d]
    r = None
    for base in (d2, d1):
        f = os.path.join(base, d + '.json')
        if os.path.exists(f):
            try:
                ps = json.load(open(f, errors='ignore')).get('products', [])
                if ps: r = ps; break
            except Exception: pass
    cache[d] = r
    return r
rows = []; seen = set(); stats = dict(no_store=0, no_product_path=0, nomatch=0, matched=0)
for l in open(tsv):
    n, row, col, dom, path, head = l.rstrip('\n').split('\t')
    ps = load(dom)
    if not ps: stats['no_store'] += 1; continue
    m = re.match(r'/products/([^.\s?]*)', path)
    if not m: stats['no_product_path'] += 1; rows.append((n, dom, 'PAGE', '', head[:60], '', '', '', len(ps))); continue
    pre = m.group(1)
    c = [p for p in ps if p.get('handle', '').startswith(pre)] if pre else []
    if not c: stats['nomatch'] += 1; rows.append((n, dom, 'NOMATCH', pre, head[:60], '', '', '', len(ps))); continue
    stats['matched'] += 1
    p = c[0]
    key = (dom, p['handle'])
    if key in seen: continue
    seen.add(key)
    vs = p.get('variants', [])
    pr = sorted(float(v['price']) for v in vs if v.get('price'))
    g = max([(v.get('grams') or 0) for v in vs] or [0])
    rows.append((n, dom, 'OK%d' % len(c), p['handle'][:45], (p.get('title') or '')[:60], pr[0] if pr else '', pr[-1] if pr else '', g, len(ps)))
with open(out, 'w') as f:
    for r in rows: f.write('\t'.join(str(x) for x in r) + '\n')
print(stats, len(rows))
