"""Filtre léger et uniforme sur les photos entières (aucun détourage), en 2160 px de large.
Usage : python3 filtre.py hd lanczos : deux dossiers hd1.png à hd5.png (x2 par Swin2SR, x2 simple)"""
import sys
import cv2
import numpy as np
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def lum(a): return (a @ np.float32([.114, .587, .299]))[..., None]
def box(shape, b, f):
    m = np.zeros(shape[:2], "float32"); x0, y0, x1, y1 = [2 * v for v in b]; m[y0:y1, x0:x1] = 1; return G(m, 2 * f)[..., None]
for i in range(1, 6):
    im = cv2.imread(f"{sys.argv[1]}/hd{i}.png").astype("float32") / 255
    im = .4 * im + .6 * cv2.imread(f"{sys.argv[2]}/hd{i}.png").astype("float32") / 255   # texture de peau d'origine conservée
    im = cv2.resize(im, (2160, round(im.shape[0] * 2160 / im.shape[1])), interpolation=cv2.INTER_AREA)
    if i == 3:                                   # interrupteur sous le texte : effacé
        b = (190, 95, 332, 252); m = 1 - (box(im.shape, b, 1) > .02)
        fill = G(im * m, 80) / (G(m.astype("float32")[..., 0], 80)[..., None] + 1e-4)
        im += (fill - im) * np.clip(box(im.shape, b, 5) * 1.3, 0, 1)
    if i == 4:                                   # ancien numéro sur les affiches : illisible
        for b in [(66, 318, 180, 358), (630, 318, 745, 358), (930, 316, 1050, 358), (815, 780, 940, 822)]:
            im += (G(im, 16) - im) * np.clip(box(im.shape, b, 3) * 1.4, 0, 1)
    L = np.clip(lum(im), 0, 1); w = np.clip((L - .42) / .3, 0, 1); w = w * w * (3 - 2 * w)
    w = w * (1 - np.clip((im[..., 2:] - im[..., :1] - .2) / .14, 0, 1))   # les tons chauds soutenus gardent leur couleur
    im += (L * np.float32([1.045, 1.01, .965]) - im) * w * (.35 if i == 1 else .7)
    im *= np.float32([1.03, 1.0, .98]) * 1.03
    im += (1 - L) ** 3 * np.float32([.03, .012, -.004])
    # finition : contraste local doux puis netteté, sur la lumière seulement
    L = lum(im); im += (L - G(L, 40)[..., None]) * .10 + np.clip(L - G(L, 1.6)[..., None], -.04, .04) * .45
    im += np.random.default_rng(1).normal(0, .005, im.shape[:2] + (1,)).astype("float32")
    cv2.imwrite(f"photo-{i}.jpg", np.clip(im * 255, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 94])
