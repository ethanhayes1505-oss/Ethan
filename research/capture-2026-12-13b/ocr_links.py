import sys, subprocess, os, json
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
big_path, out_path, tmp = sys.argv[1], sys.argv[2], sys.argv[3]
big = Image.open(big_path).convert('RGB')
W, H = big.size
px = big.load()
def isblue(c):
    r, g, b = c
    return r < 70 and 70 < g < 130 and b > 200
# find Save-button rows
bands = []; cur = None
for y in range(0, H, 2):
    n = sum(1 for x in range(340, 1880, 4) if isblue(px[x, y]))
    if n > 60:
        if cur is None: cur = [y, y]
        else: cur[1] = y
    elif cur and y - cur[1] > 6:
        bands.append(tuple(cur)); cur = None
if cur: bands.append(tuple(cur))
rows = [b[0] + 17 for b in bands if 28 <= b[1] - b[0] <= 40]
lefts = [163, 512, 861, 1210, 1559]
def ocr(img, psm='7'):
    img = img.resize((img.size[0] * 3, img.size[1] * 3), Image.LANCZOS)
    f = os.path.join(tmp, 'c.png'); img.save(f)
    r = subprocess.run(['tesseract', f, '-', '--psm', psm, '-l', 'eng'], capture_output=True, text=True)
    return ' '.join(r.stdout.split())
out = []
for ri, s in enumerate(rows):
    hs = (rows[ri - 1] + 50) if ri > 0 else (s - 627)
    for ci, L in enumerate(lefts):
        # skip empty card slots (white where the Save button would be)
        if not any(isblue(px[x, s]) for x in range(L + 190, L + 320, 3)):
            continue
        link = ocr(big.crop((L + 12, s - 96, L + 236, s - 68)))
        brand = ''
        dates = ''
        head = ocr(big.crop((L + 12, s - 176, L + 322, s - 146)))
        out.append(dict(row=ri + 1, col=ci + 1, brand=brand, dates=dates, headline=head, link=link))
json.dump(out, open(out_path, 'w'), indent=1)
print(len(rows), 'rows', len(out), 'cards')
