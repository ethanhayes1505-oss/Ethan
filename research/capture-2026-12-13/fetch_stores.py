import sys, subprocess, json, os
from concurrent.futures import ThreadPoolExecutor
ads, outdir = sys.argv[1], sys.argv[2]
doms = sorted({l.rstrip('\n').split('\t')[3] for l in open(ads)})
def get(d):
    f = os.path.join(outdir, d + '.json')
    r = subprocess.run(['curl','-s','-L','-m','25','-o',f,'-w','%{http_code}',
                        'https://%s/products.json?limit=250' % d], capture_output=True, text=True)
    code = r.stdout.strip()
    n = -1
    try:
        n = len(json.load(open(f, errors='ignore')).get('products', []))
    except Exception:
        pass
    return d, code, n
with ThreadPoolExecutor(8) as ex:
    for d, code, n in ex.map(get, doms):
        print(d, code, n, sep='\t')
