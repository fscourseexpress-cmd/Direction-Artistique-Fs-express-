"""Qualité seulement, sans filtre : couleurs d'origine, ombres un peu ouvertes, contraste local et netteté. Sortie 2160 x 2700.
Usage : python3 qualite.py dossier_sources dossier_agrandies"""
import sys
import cv2
import numpy as np
U, S = sys.argv[1:3]
P = [("equipe", "4aaa1789", 0, None), ("equipe-2", "83d1a1bb", .035, None), ("facade", "18cb5206", 0, None),
     ("facade-enseigne-bleue", "b09dc6b2", 0, "g1"), ("facade-enseigne-grise", "1581c40f", 0, "g2")]
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def lum(a): return (a @ np.float32([.114, .587, .299]))[..., None]
for nom, f, haut, sr in P:
    im = cv2.imread(f"{U}/{f}-image.jpg"); h, w = im.shape[:2]; y = int(h * haut); H = round(w * 1.25)
    im = im[y:y + H]
    big = cv2.resize(im, (2160, 2700), interpolation=cv2.INTER_LANCZOS4).astype("float32") / 255
    if sr:
        x = cv2.imread(f"{S}/{sr}.png")[2 * y:2 * (y + H)]
        big = .3 * big + .7 * cv2.resize(x, (2160, 2700), interpolation=cv2.INTER_LANCZOS4).astype("float32") / 255
    im = np.clip(big, 0, 1); L = lum(im)
    base = G(L, 60)[..., None]                       # ombres ouvertes d'après la lumière ambiante, teinte inchangée
    gain = 1 + .16 * np.clip(1 - base / .55, 0, 1)
    d1, d2 = L - G(L, 30)[..., None], L - G(L, 1.7)[..., None]
    N = np.clip(L * gain + d1 * .12 + np.clip(d2, -.06, .06) * (.5 if sr else .65), 0, 1)
    im = im * (N + .02) / (L + .02)                  # même facteur sur les trois couches : couleurs d'origine
    im += np.random.default_rng(1).normal(0, .003, (2700, 2160, 1)).astype("float32")
    cv2.imwrite(f"photos/{nom}.jpg", np.clip(im * 255 + .5, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 96])
