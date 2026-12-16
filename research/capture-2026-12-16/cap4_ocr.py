import sys, os, glob, json, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
outdir = sys.argv[1]
lefts = [163 - 150, 512 - 150, 861 - 150, 1210 - 150, 1559 - 150]
os.makedirs(outdir + '/tmp', exist_ok=True)
def isblue(c): return c[0] < 90 and 60 < c[1] < 140 and c[2] > 190
def ocr(img, tag):
    img = img.resize((img.size[0] * 3, img.size[1] * 3), Image.LANCZOS)
    f = f'{outdir}/tmp/{tag}.png'; img.save(f)
    r = subprocess.run(['tesseract', f, '-', '--psm', '7', '-l', 'eng'], capture_output=True, text=True, env=dict(os.environ, OMP_THREAD_LIMIT='1'))
    os.remove(f)
    return ' '.join(r.stdout.split())
def dorow(f):
    ri = int(os.path.basename(f)[4:7]); im = Image.open(f).convert('RGB'); h = im.size[1]; sy = h - 30; px = im.load(); out = []
    for ci, L in enumerate(lefts):
        if not any(isblue(px[x, sy]) for x in range(L + 190, L + 320, 3)): continue
        d = dict(row=ri, col=ci + 1)
        d['link'] = ocr(im.crop((L + 12, sy - 96, L + 236, sy - 68)), f'{ri}_{ci}_l')
        d['headline'] = ocr(im.crop((L + 12, sy - 176, L + 322, sy - 146)), f'{ri}_{ci}_h')
        d['dates'] = ocr(im.crop((L + 55, 46, L + 300, 74)), f'{ri}_{ci}_d')
        out.append(d)
    return out
files = sorted(glob.glob(outdir + '/rows/row_*.jpg'))
cards = []
with ThreadPoolExecutor(int(sys.argv[2])) as ex:
    for i, res in enumerate(ex.map(dorow, files)):
        cards += res
        if (i + 1) % 40 == 0:
            print('rows', i + 1, 'cards', len(cards), flush=True)
            json.dump(cards, open(outdir + '/ocr.json', 'w'))
json.dump(cards, open(outdir + '/ocr.json', 'w'), indent=1)
print('done', len(files), 'rows', len(cards), 'cards', flush=True)
