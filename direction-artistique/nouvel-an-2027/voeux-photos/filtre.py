"""Filtre du post « Le lundi chez FS » sur les portraits, décor réel conservé (cadre 1080 x 1350).
Les personnes ne reçoivent que lumière et couleur. Usage : python3 filtre.py dossier_sources"""
import sys
import cv2
import numpy as np
# décalage vertical (positif : mur prolongé au-dessus), flou du fond, désaturation du fond, mur à nettoyer
P = [("f9ab328c", -40, 2.2, .25, None),
     ("41b882b0", -57, 2.5, .75, [(0,0),(1149,0),(1149,1010),(1000,1010),(84,1068),(84,262),(0,250)]),
     ("9cffde86", 0, 2.5, .75, [(0,0),(1145,0),(1145,1500),(1000,1480),(940,1385),(215,1200),(215,1355),(0,1325)]),
     ("d5f23edb", 300, 7.0, .60, None),
     ("22d0c01d", 140, 2.5, .60, None)]
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def lum(a): return (a @ np.float32([.114, .587, .299]))[..., None]
for i, (f, dy, flou, des, mur) in enumerate(P, 1):
    im = cv2.imread(f"{sys.argv[1]}/{f}-image.jpg").astype("float32") / 255
    a = cv2.imread(f"masques/{i}.png", 0).astype("float32") / 255
    k = im.shape[1] / {1: 1135, 2: 1149, 3: 1145, 4: 1141, 5: 1143}[i]
    if mur:
        m = np.zeros(a.shape, "float32"); cv2.fillPoly(m, [np.int32(np.array(mur) * k)], 1)
        m *= cv2.dilate((a > .05).astype("float32"), np.ones((11, 11))) < .5
        ok = cv2.erode(m * (im.min(2) > .3), np.ones((9, 9)))
        fill = G(im * ok[..., None], 34) / (G(ok, 34)[..., None] + 1e-4)
        im += (fill - im) * (G(m, 2.5) * m * np.clip(G(ok, 34) * 20, 0, 1))[..., None]
    h = int(im.shape[0] * 1080 / im.shape[1])
    im = cv2.resize(im, (1080, h), interpolation=cv2.INTER_AREA); a = cv2.resize(a, (1080, h), interpolation=cv2.INTER_AREA)
    if dy < 0: im, a = im[-dy:], a[-dy:]
    if dy > 0:                                   # le mur continue au-dessus de la photo
        ref = im[430:470, 5:140] if i == 4 else im[0:25, 250:940]
        c = np.median(ref.reshape(-1, 3), 0)
        top = np.ones((dy, 1080, 3), "float32") * c
        if i == 5:
            row = G(im[2:12].mean(0, keepdims=True), 25); row[:, :190] = row[:, 190:191]
            top = np.repeat(row, dy, 0)
        im = np.vstack([top, im]); a = np.vstack([np.zeros((dy, 1080), "float32"), a])
    im, a = im[:1350].copy(), a[:1350].copy()
    w = 1 - a; b = G(im * w[..., None], flou) / (G(w, flou)[..., None] + 1e-3)
    im = b * w[..., None] + im * a[..., None]
    # filtre : fond neutralisé vers un blanc bleuté, léger voile bleu, vignette douce
    B, A = (1 - a)[..., None], a[..., None]
    im += (lum(im) * np.float32([1.03, 1.005, .98]) - im) * B * des
    im *= 1 + B * np.float32([.035, .005, -.025]) * (1 if i in (1, 5) else .6)
    yy, xx = np.mgrid[0:1350, 0:1080].astype("float32")
    key = np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 720) / 760) ** 2))[..., None]
    im *= (.86 + .22 * key) * B + (.99 + .08 * key) * A
    im = np.clip(im, 0, 1); im = im * .72 + (im * im * (3 - 2 * im)) * .28
    L = np.clip(lum(im), 0, 1)
    im += (1 - L) ** 3 * np.float32([.045, .016, -.006]) + (L - G(L, 1.2)[..., None]) * .2 * A
    im += np.random.default_rng(1).normal(0, .006, (1350, 1080, 1)).astype("float32")
    cv2.imwrite(f"photo-{i}.jpg", np.clip(im * 255, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 95])
