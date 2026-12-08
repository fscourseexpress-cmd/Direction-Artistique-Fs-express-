# Page du planning (artifact) : python3 build_site.py → site/index.html + site/v/*.jpg (aperçus des visuels et du Kit).
import glob, json, os, re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, 'site')
os.makedirs(os.path.join(SITE, 'v'), exist_ok=True)

P = json.load(open(os.path.join(HERE, 'planning.json')))


def nat(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]


def order(f):
    b = os.path.basename(f)
    k = 0 if 'cover' in b else (2 if 'calque' in b else 1)
    return (k, nat(b))


for x in P:
    pre = f"2026-12-{14 + x['d']}_{x['t'].replace(':', 'h')}_{x['p'].upper()}"
    files = sorted(glob.glob(os.path.join(HERE, 'png', pre + '*.png')), key=order)
    x['img'] = []
    for f in files:
        n = os.path.basename(f)[:-4] + '.jpg'
        out = os.path.join(SITE, 'v', n)
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(f):
            im = Image.open(f).convert('RGB')
            im.thumbnail((720, 1280))
            im.save(out, quality=82, optimize=True)
        x['img'].append(n)
    assert x['img'], pre

kit = []
for f in sorted(glob.glob(os.path.join(HERE, 'kit', 'apercu-p*.png')), key=nat):
    n = 'kit-' + os.path.basename(f)[:-4] + '.jpg'
    im = Image.open(f).convert('RGB'); im.thumbnail((720, 1020)); im.save(os.path.join(SITE, 'v', n), quality=82, optimize=True)
    kit.append(n)

data = json.dumps({'P': P, 'kit': kit}, ensure_ascii=False).replace('</', '<\\/')
tpl = open(os.path.join(HERE, 'site-template.html'), encoding='utf-8').read()
open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8').write(tpl.replace('/*DATA*/null', data))
print(len(P), 'fiches,', sum(len(x['img']) for x in P), 'visuels,', len(kit), 'pages du Kit')
