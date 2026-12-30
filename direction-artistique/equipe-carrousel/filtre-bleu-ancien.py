"""Photo d'équipe : filtre du carrousel, sans détourage. Vert du mur et des affiches ramené au bleu FS, choisi par teinte et par zone.
Usage : python3 filtre.py source.jpg"""
import sys
import cv2
import numpy as np
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def lum(a): return (a @ np.float32([.114, .587, .299]))[..., None]
im = cv2.imread(sys.argv[1]).astype("float32") / 255
W = 2160; im = cv2.resize(im, (W, round(im.shape[0] * W / im.shape[1])), interpolation=cv2.INTER_LANCZOS4); im = np.clip(im, 0, 1)
k = W / 1500; H = im.shape[0]
def zone(*boxes, f=4):
    m = np.zeros((H, W), "float32")
    for x0, y0, x1, y1 in boxes: m[max(0,int(y0*k)):int(y1*k), max(0,int(x0*k)):int(x1*k)] = 1
    return G(m, f * k)
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); h, s = hsv[..., 0], hsv[..., 1]
def teinte(a, b, d=8): return np.clip((h - a + d) / d, 0, 1) * np.clip((b + d - h) / d, 0, 1)
L = lum(im)
def vers(im, w, bgr, ref): return im + (np.clip(np.float32(bgr) * L / ref, 0, 1) - im) * w[..., None]
mur = teinte(66, 108) * np.clip((s - .09) / .20, 0, 1) * zone((-20, 250, 1520, 790), (672, 770, 745, 1330), (860, 770, 910, 900))
im = vers(im, mur, (.90, .845, .76), .74)
aff = teinte(100, 165) * np.clip((s - .18) / .25, 0, 1) * zone((-20, 880, 425, 1330), (1082, 1010, 1520, 1330))
im = vers(im, aff, (.66, .52, .30), .52)
# même filtre que le carrousel des vœux
L = np.clip(lum(im), 0, 1); w = np.clip((L - .42) / .3, 0, 1); w = w * w * (3 - 2 * w)
w = w * (1 - np.clip((im[..., 2:] - im[..., :1] - .2) / .14, 0, 1))
im += (L * np.float32([1.045, 1.01, .965]) - im) * w * .45 * (1 - .8 * zone((280, 640, 1500, 1340), f=20)[..., None])
im *= np.float32([1.03, 1.0, .98]) * 1.03
im += (1 - L) ** 3 * np.float32([.03, .012, -.004])
L = lum(im); im += (L - G(L, 40)[..., None]) * .12 + np.clip(L - G(L, 1.6)[..., None], -.05, .05) * .6
im += np.random.default_rng(1).normal(0, .004, (H, W, 1)).astype("float32")
cv2.imwrite("equipe.jpg", np.clip(im * 255, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 96])
