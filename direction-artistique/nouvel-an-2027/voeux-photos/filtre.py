"""Filtre léger et uniforme sur les photos entières : aucun détourage, aucun masque de personne.
Usage : python3 filtre.py dossier_sources"""
import sys
import cv2
import numpy as np
# décalage vertical (positif : mur prolongé au-dessus de la photo)
P = [("f9ab328c", -40), ("41b882b0", -57), ("9cffde86", 0), ("d5f23edb", 275), ("22d0c01d", 140)]
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def lum(a): return (a @ np.float32([.114, .587, .299]))[..., None]
def box(shape, b, f):
    m = np.zeros(shape[:2], "float32"); x0, y0, x1, y1 = b; m[y0:y1, x0:x1] = 1; return G(m, f)[..., None]
yy = np.mgrid[0:1350, 0:1080][0].astype("float32")[..., None]
for i, (f, dy) in enumerate(P, 1):
    im = cv2.imread(f"{sys.argv[1]}/{f}-image.jpg").astype("float32") / 255
    im = cv2.resize(im, (1080, int(im.shape[0] * 1080 / im.shape[1])), interpolation=cv2.INTER_AREA)
    if i == 3:                                   # interrupteur sous le texte : effacé
        b = (190, 95, 332, 252); m = 1 - (box(im.shape, b, 1) > .02)
        fill = G(im * m, 40) / (G(m.astype("float32")[..., 0], 40)[..., None] + 1e-4)
        im += (fill - im) * np.clip(box(im.shape, b, 5) * 1.3, 0, 1)
    if i == 4:                                   # ancien numéro sur les affiches : illisible
        for b in [(66, 318, 180, 358), (630, 318, 745, 358), (930, 316, 1050, 358), (815, 780, 940, 822)]:
            im += (G(im, 8) - im) * np.clip(box(im.shape, b, 3) * 1.4, 0, 1)
    if dy < 0: im = im[-dy:]
    if dy > 0:
        if i == 4: row = np.ones((1, 1080, 3), "float32") * np.median(im[430:470, 5:140].reshape(-1, 3), 0)
        else: row = G(im[2:12].mean(0, keepdims=True), 25); row[:, :190] = row[:, 190:191]
        im = np.vstack([np.repeat(row, dy, 0).astype("float32"), im])
    im = im[:1350].copy()
    # filtre : clairs refroidis vers un blanc bleuté, ombres légèrement bleues, même réglage partout
    L = np.clip(lum(im), 0, 1); w = np.clip((L - .42) / .3, 0, 1); w = w * w * (3 - 2 * w)
    w = w * (1 - np.clip((im[..., 2:] - im[..., :1] - .2) / .14, 0, 1))   # les tons chauds soutenus gardent leur couleur
    im += (L * np.float32([1.045, 1.01, .965]) - im) * w * (.35 if i == 1 else .7)
    im *= np.float32([1.03, 1.0, .98]) * 1.03
    im += (1 - L) ** 3 * np.float32([.03, .012, -.004])
    if i in (4, 5):                              # voile clair en haut, sous le texte
        a, b, o = ((290, 440, 1) if i == 4 else (100, 330, .35))
        v = np.clip((b - yy) / (b - a), 0, 1); v = v * v * (3 - 2 * v) * o
        im += (np.float32([.885, .872, .85]) - im) * v
    im += np.random.default_rng(1).normal(0, .005, (1350, 1080, 1)).astype("float32")
    cv2.imwrite(f"photo-{i}.jpg", np.clip(im * 255, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 95])
