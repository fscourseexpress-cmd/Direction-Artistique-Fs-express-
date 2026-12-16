# Nouvelles photos du mercredi 16 (fournies par le client) : recadrage, retouches couleur aux tons FS Express, détourage.
# python3 prep_photos.py <dossier des images reçues>  → assets/photos/NN-nom.jpg + assets/detoure-plein/NN-nom.png
import colorsys, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from rembg import new_session, remove

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]
OUT = os.path.join(HERE, 'assets', 'photos')
CUT = os.path.join(HERE, 'assets', 'detoure-plein')
os.makedirs(OUT, exist_ok=True)


def hsv(a):
    """a : tableau RGB uint8 → h (0-360), s, v (0-1)."""
    f = a.astype(np.float32) / 255
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mx, mn = f.max(-1), f.min(-1)
    d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h, d / (mx + 1e-6), mx


def recolor(a, mask, target, vscale=1.0, smin=None):
    """Remplace la teinte des pixels du masque (0-1) par celle de target, en gardant le modelé (luminosité)."""
    th, ts, tv = colorsys.rgb_to_hsv(*[int(target[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    h, s, v = hsv(a)
    v2 = np.clip(v * vscale, 0, 1)
    s2 = np.full_like(s, ts) if smin is None else np.maximum(s * 0 + smin, ts * 0 + smin)
    hh = np.full_like(h, th * 6)
    i = np.floor(hh).astype(int) % 6
    f = hh - np.floor(hh)
    p, q, t = v2 * (1 - s2), v2 * (1 - s2 * f), v2 * (1 - s2 * (1 - f))
    r = np.choose(i, [v2, q, p, p, t, v2]); g = np.choose(i, [t, v2, v2, q, p, p]); b = np.choose(i, [p, p, t, v2, v2, q])
    new = np.stack([r, g, b], -1) * 255
    m = mask[..., None]
    return (a * (1 - m) + new * m).clip(0, 255).astype(np.uint8)


def soft(mask, r=2):
    return np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def poly(size, pts):
    im = Image.new('L', size, 0)
    ImageDraw.Draw(im).polygon(pts, fill=255)
    return np.asarray(im, np.float32) / 255


SES = new_session('isnet-general-use')


def person(img):
    return np.asarray(remove(img, session=SES, only_mask=True), np.float32) / 255


def save(n, name, img, cut=True):
    img.save(os.path.join(OUT, f'{n:02d}-{name}.jpg'), quality=94)
    if cut:
        remove(img, session=SES).save(os.path.join(CUT, f'{n:02d}-{name}.png'))
    print(n, name, img.size)


def up(img, k=2):
    return img.resize((img.width * k, img.height * k), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))


# 23 · Grâce (nouvelle actrice), extraite de la couverture de l'épisode 2 : chemise moutarde → bleu FS
im = Image.open(os.path.join(SRC, 'ee6300e5-image.jpg')).convert('RGB').crop((100, 480, 820, 1080)).rotate(2.0, resample=Image.BICUBIC, fillcolor=(10, 61, 87))
im = up(im.crop((44, 30, 648, 528)))
a = np.asarray(im)
h, s, v = hsv(a)
pm = person(im)
shirt = ((h > 10) & (h < 65) & (s > .25) & (v > .12)).astype(np.float32) * (pm > .5)
for pts in ([(440, 227), (773, 227), (760, 400), (690, 420), (640, 500), (600, 610), (560, 610), (480, 440)],   # visage, cou
            [(693, 187), (867, 173), (880, 573), (747, 587), (707, 440)],                            # main sur le front
            [(420, 835), (813, 835), (827, 973), (420, 973)],                                         # mains sur le cahier
            [(0, 0), (1208, 0), (1208, 300), (0, 300)]):  # tête
    shirt *= 1 - poly(im.size, pts)
face = poly(im.size, [(440, 227), (773, 227), (760, 400), (690, 420), (640, 500), (600, 610), (560, 610), (480, 440)])
loose = ((h > 25) & (h < 58) & (s > .45) & (v > .2)).astype(np.float32)
strict = ((h > 28) & (h < 56) & (s > .5) & (v > .25)).astype(np.float32)
extra = np.where(face > 0, strict, loose) * (pm > .5) * (1 - poly(im.size, [(0, 0), (1208, 0), (1208, 300), (0, 300)]))
extra *= 1 - poly(im.size, [(0, 668), (245, 668), (245, 996), (0, 996)])  # carton
shirt = np.maximum(shirt * (1 - poly(im.size, [(0, 668), (245, 668), (245, 996), (0, 996)])), extra)
collar = (poly(im.size, [(530, 500), (650, 500), (650, 620), (530, 620)]) + poly(im.size, [(700, 480), (780, 480), (780, 570), (700, 570)])).clip(0, 1)
shirt = np.maximum(shirt, collar * ((h > 24) & (h < 55) & (s > .4) & (v > .12)) * (pm > .5))
a = recolor(a, soft(shirt), '#1690C1')
save(23, 'grace-stress', Image.fromarray(a))

# 24 · Livreur qui encaisse : sac jaune → bleu FS, t-shirt moutarde du client → bleu nuit, billets flous (billets non camerounais)
im = up(Image.open(os.path.join(SRC, '7986eb5a-image.jpg')).convert('RGB'))
a = np.asarray(im)
h, s, v = hsv(a)
W, H = im.size
bag = ((h > 30) & (h < 70) & (s > .45) & (v > .35)).astype(np.float32) * poly(im.size, [(4, 314), (420, 314), (420, 850), (90, 850), (90, 820), (4, 820)])
a = recolor(a, soft(bag), '#1690C1', vscale=.85)
h, s, v = hsv(a)
pm = person(Image.fromarray(a))
tee = ((s > .25) & (v > .12)).astype(np.float32) * (pm > .5) * poly(im.size, [(985, 320), (1450, 320), (1470, 660), (1470, 980), (985, 980)])
for pts in ([(1013, 53), (1267, 53), (1280, 333), (1120, 400), (1013, 333)], [(760, 507), (1020, 507), (1020, 667), (760, 667)],
            [(780, 707), (1320, 707), (1320, 833), (780, 867)]):
    tee *= 1 - poly(im.size, pts)
arm = poly(im.size, [(960, 640), (1440, 640), (1440, 860), (960, 860)])
cand = ((h > 28) & (h < 58) & (s > .45) & (v > .3)).astype(np.float32)
cand = np.where((arm > 0) & (poly(im.size, [(1230, 600), (1400, 600), (1400, 770), (1230, 770)]) + poly(im.size, [(1050, 820), (1150, 820), (1150, 880), (1050, 880)]) == 0), cand * (v > .55), cand)
tee = np.maximum(tee * (1 - arm), cand * (pm > .5) * poly(im.size, [(940, 200), (1470, 200), (1470, 980), (940, 980)]))
a = recolor(a, soft(tee), '#0A3D57', vscale=.55)
im = Image.fromarray(a)
notes = poly(im.size, [(615, 395), (835, 390), (895, 600), (700, 695), (605, 620)])
blur = im.filter(ImageFilter.GaussianBlur(13))
im = Image.composite(blur, im, Image.fromarray((soft(notes, 6) * 255).astype(np.uint8)))
save(24, 'livreur-encaisse', im)

# 25 · Livraison signée sur tablette : mur de briques un peu refroidi
im = up(Image.open(os.path.join(SRC, '44ba3878-image.jpg')).convert('RGB'))
a = np.asarray(im).astype(np.float32)
pm = person(im)
cool = a * np.array([.94, .98, 1.04])
a = a * pm[..., None] + cool * (1 - pm[..., None])
save(25, 'livraison-tablette', Image.fromarray(a.clip(0, 255).astype(np.uint8)))

# 26 · Équipe en réunion (couverture des coulisses) : rideaux ramenés vers le rouge FS
im = up(Image.open(os.path.join(SRC, '5dde0717-image.jpg')).convert('RGB'))
a = np.asarray(im)
h, s, v = hsv(a)
pm = person(im)
cur = (1 - pm) * (((h < 18) | (h > 345)) & (s > .35) & (v > .35)).astype(np.float32) * poly(im.size, [(500, 0), (1436, 0), (1436, 1300), (500, 1300)])
a = recolor(a, soft(cur), '#B02A22', vscale=.92)
save(26, 'equipe-formation', Image.fromarray(a))

# 27 · Téléphone de suivi : coussin orange → bleu clair, écran remplacé par l'écran FS Express (screen.png)
im = up(Image.open(os.path.join(SRC, 'fc99584e-image.jpg')).convert('RGB'))
a = np.asarray(im)
h, s, v = hsv(a)
pil = ((h > 22) & (h < 50) & (s > .35)).astype(np.float32) * poly(im.size, [(0, 0), (380, 0), (360, 620), (0, 640)])
a = recolor(a, soft(pil, 3), '#7CCBEA', smin=.45)
im = Image.fromarray(a)
scr = Image.open(os.path.join(HERE, 'assets', 'ecran-suivi.png')).convert('RGB')
quad = [(400, 335), (750, 270), (1005, 940), (625, 1005)]  # haut gauche, haut droite, bas droite, bas gauche (×2)


def coeffs(dst, src):
    A, B = [], []
    for (x, y), (X, Y) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]
        B += [X, Y]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


sw, sh = scr.size
warp = scr.transform(im.size, Image.PERSPECTIVE, coeffs(quad, [(0, 0), (sw, 0), (sw, sh), (0, sh)]), Image.BICUBIC)
m = poly(im.size, quad)
thumb = poly(im.size, [(400, 615), (520, 620), (548, 680), (544, 748), (450, 765), (395, 720)])
m = soft(np.clip(m - thumb, 0, 1), 1.2)
im = Image.composite(warp, im, Image.fromarray((m * 255).astype(np.uint8)))
save(27, 'telephone-suivi', im)
