import sys, subprocess, json, os, re
from concurrent.futures import ThreadPoolExecutor
ocr, outdir, old, tsv = sys.argv[1:5]
cards = json.load(open(ocr))
with open(tsv, 'w') as f:
    for i, c in enumerate(cards, 1):
        f.write('\t'.join([str(i), str(c['row']), str(c['col']), c.get('domain', ''), c.get('path', ''), c['headline']]) + '\n')
doms = sorted({c['domain'] for c in cards if c.get('domain')})
skip = re.compile(r'(facebook\.com|fb\.me|topinjuryclaims|vercel\.app|typefor)$')
def root(d):
    p = d.split('.')
    n = 3 if d.endswith(('.co.uk', '.com.au')) else 2
    return '.'.join(p[-n:])
def fetch(d, name):
    f = os.path.join(outdir, name + '.json')
    subprocess.run(['curl', '-s', '-L', '-m', '20', '-o', f, 'https://%s/products.json?limit=250' % d], capture_output=True)
    try:
        return len(json.load(open(f, errors='ignore')).get('products', []))
    except Exception:
        return -1
def get(d):
    if skip.search(d): return d, 'skipped', -1
    if os.path.exists(os.path.join(old, d + '.json')):
        return d, 'seen', 0
    n = fetch(d, d)
    if n > 0: return d, d, n
    r = root(d)
    if r != d:
        if os.path.exists(os.path.join(old, r + '.json')): return d, 'seen', 0
        n = fetch(r, d)
        if n > 0: return d, r, n
    return d, 'none', n
with ThreadPoolExecutor(10) as ex:
    for d, used, n in ex.map(get, doms):
        print(d, used, n, sep='\t')
