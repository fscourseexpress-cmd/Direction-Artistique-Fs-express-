"""Couverture : efface le tuyau du plafond derrière le titre."""
import cv2, numpy as np
im = cv2.imread("photos/equipe.jpg"); k = 2160 / 1500; m = np.zeros(im.shape[:2], "uint8")
for a, b, e in [((-5, 212), (562, 174), 24), ((716, 160), (1505, 124), 26), ((-5, 232), (18, 232), 44)]:
    cv2.line(m, [int(v*k) for v in a], [int(v*k) for v in b], 255, int(e*k))
m[:, int(563*k):int(712*k)] = 0
f = im.astype("float32"); w = (m == 0).astype("float32"); w[:, int(560*k):int(716*k)] = 0; w[int(262*k):] = 0
G = lambda a: cv2.GaussianBlur(a, (0, 0), 26)
fill = G(f * w[..., None]) / (G(w)[..., None] + 1e-4) + np.random.default_rng(2).normal(0, 1.6, im.shape[:2] + (1,))
a = cv2.GaussianBlur(m.astype("float32") / 255, (0, 0), 3)[..., None]; a[:, int(563*k):int(712*k)] = 0
cv2.imwrite("photos/equipe-couverture.jpg", np.clip(f + (fill - f) * a, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 96])
