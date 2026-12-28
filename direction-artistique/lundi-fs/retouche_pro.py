"""Photo équipe, rendu studio : mur nettoyé, fond adouci, lumière de fenêtre, étalonnage.
Les personnes ne reçoivent que lumière et netteté. Usage : python3 retouche_pro.py source.jpg (opencv requis)"""
import sys
import cv2
import numpy as np
im = cv2.imread(sys.argv[1]).astype("float32") / 255
H, W = im.shape[:2]; k = W / 1500
def poly(*pts, f=0):
    m = np.zeros((H, W), "float32"); cv2.fillPoly(m, [np.int32(np.array(pts) * k)], 1)
    return cv2.GaussianBlur(m, (0, 0), f * k) if f else m
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s * k)
lum = lambda a: (a @ np.float32([.114, .587, .299]))[..., None]
ppl = cv2.imread("masque-equipe.png", 0).astype("float32") / 255
ppl = cv2.resize(ppl, (W, H))
ppl[:int(900*k)] = 0

# 1. débruitage léger
im = cv2.bilateralFilter(im, 7, .035, 3)

# 2. fenêtre jaune -> lumière du jour neutre
win = poly((55,475),(630,540),(640,925),(600,975),(400,1000),(95,1035), f=3) * (1 - ppl)
s = np.clip((im[..., 2] - im[..., 0]) / .23, 0, 1) * win
cool = lum(im) * np.float32([1.10, 1.05, 1.0])
im += (cool - im) * (s * .9)[..., None]

ppl = np.maximum(ppl, poly((572,1000),(600,962),(640,955),(640,1015),(600,1022), f=3))  # queue de cheval

# 3. murs : taches, trous et prise effacés, chaque mur lissé séparément
def clean(im, area, keep, sig):
    m = area.copy()
    for x0, y0, x1, y1 in keep: m[int(y0*k):int(y1*k), int(x0*k):int(x1*k)] = 0
    m *= cv2.dilate((ppl > .05).astype("float32"), np.ones((int(9*k),)*2)) < .5
    ok = m * (im.min(2) > .50)
    ok = cv2.erode(ok, np.ones((9, 9)))
    fill = G(im * ok[..., None], sig) / (G(ok, sig)[..., None] + 1e-4)
    a = G(m, 2.5) * m
    return im + (fill - im) * a[..., None]
right = poly((648,140),(925,0),(1500,0),(1500,1130),(1420,1040),(1390,960),(1210,960),(1200,1075),(1010,1075),(1012,930),(655,1010))
im = clean(im, right, [(655,580,950,1015),(835,925,1016,1200)], 32)
left = poly((0,0),(250,0),(632,140),(642,480),(20,392),(0,395))
im = clean(im, left, [], 32)

# 4. profondeur : l'arrière-plan passe en léger flou, plus fort vers le mur du fond
back = poly((0,0),(1500,0),(1500,1060),(1120,1060),(1012,1000),(1008,935),(840,955),(835,1000),(650,1010),(520,1080),(0,1110), f=5)
back *= 1 - ppl
w = 1 - ppl; b = G(im * w[..., None], 3.2) / (G(w, 3.2)[..., None] + 1e-3)
im += (b - im) * back[..., None]

# 5. lumière : clé douce venant de la fenêtre, fond assombri, équipe détachée
yy, xx = np.mgrid[0:H, 0:W].astype("float32") / k
key = np.exp(-(((xx - 760) / 620) ** 2 + ((yy - 930) / 560) ** 2))
wall = np.clip((im.min(2) - .45) / .2, 0, 1) * (1 - ppl)
im += (lum(im) * np.float32([1.035, 1.01, .985]) - im) * (wall * .8)[..., None]  # murs blancs neutres
im *= ((.80 + .28 * key) * (1 - ppl) + (.90 + .16 * key) * ppl)[..., None]

# 6. contraste en S, micro-contraste, étalonnage (ombres bleues, lumières neutres-chaudes)
im = np.clip(im, 0, 1)
im = im * .62 + (im * im * (3 - 2 * im)) * .38
L = lum(im)
im += (L - G(L, 14)[..., None]) * .10 + (L - G(L, 1.2)[..., None]) * (.18 * (1 - back))[..., None]
L = np.clip(lum(im), 0, 1)
im += (1 - L) ** 3 * np.float32([.035, .012, -.006]) + L ** 2 * np.float32([-.018, 0, .012])
hsv = cv2.cvtColor(np.clip(im, 0, 1), cv2.COLOR_BGR2HSV)
hsv[..., 1] *= 1.04; im = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
im += np.random.default_rng(1).normal(0, .007, (H, W, 1)).astype("float32")
cv2.imwrite("equipe-pro.jpg", np.clip(im * 255, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 94])

# version story : bande de mur vide étirée au-dessus de l'équipe pour descendre celle-ci dans le cadre
o = cv2.imread("equipe-pro.jpg"); a, b, add = int(160*k), int(430*k), int(225*k)
o = np.vstack([o[:a], cv2.resize(o[a:b], (W, b - a + add), interpolation=cv2.INTER_CUBIC), o[b:]])[:H]
cv2.imwrite("equipe-pro-story.jpg", o, [cv2.IMWRITE_JPEG_QUALITY, 94])
