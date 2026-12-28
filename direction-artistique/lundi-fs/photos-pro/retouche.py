"""Même rendu que retouche_pro.py pour les autres photos de l'équipe (coordonnées pour une largeur de 1500).
Les personnes ne reçoivent que lumière, couleur et netteté. Usage : python3 retouche.py dossier_sources"""
import sys
import cv2
import numpy as np
P = {
 "equipe-large": dict(src="8839d315-image.jpg", sharp=[(1313,980),(1318,976),(1350,988),(1350,1053),(1326,1046),(1319,1037),(1316,1026),(1328,1013),(1340,1010),(1322,995)], gain=1.10, key=(760, 1000, 720, 640),
  win=[(0,530),(345,578),(368,985),(362,998),(0,1045)],
  walls=[[(345,203),(745,78),(840,72),(840,0),(1500,0),(1500,283),(1338,316),(1338,1395),(1232,1355),(1226,1300),(1160,1225),(1160,1110),(1080,1060),(1020,1000),(1000,935),(900,930),(860,1040),(826,1070),(722,1072),(722,938),(655,938),(380,985)],
         [(0,62),(332,195),(352,522),(0,462)]],
  keep=[(380,625,658,1035)],
  back=[(0,0),(1500,0),(1500,283),(1345,316),(1345,1100),(1180,1100),(830,1065),(722,1065),(718,945),(562,960),(555,1020),(370,1000),(0,1085)],
  labels=[[(1322,1735),(1440,1790),(1432,1862),(1322,1812)],[(1365,1630),(1430,1628),(1475,1695),(1420,1690)]]),
 "equipe-accueil": dict(src="d5cf407d-image.jpg", gain=1.0, key=(850, 1080, 760, 700), win=None,
  walls=[[(0,185),(350,112),(440,108),(440,42),(620,0),(1370,0),(1383,322),(960,398),(1030,1392),(940,1378),(885,1372),(890,1268),(862,1190),(800,1120),(750,1005),(615,1005),(575,1140),(538,1190),(532,1265),(502,1222),(500,1143),(385,1148),(380,1012),(290,1030),(205,1088),(0,1088)]],
  keep=[(0,675,298,1128)],
  back=[(0,0),(1370,0),(1383,322),(960,398),(1020,1200),(495,1145),(385,1145),(380,1012),(210,1085),(0,1085)],
  labels=[[(1083,1732),(1190,1770),(1215,1835),(1100,1800)]]),
 "polo-dos": dict(src="ca42dd7c-image.jpg", gain=1.24, key=(700, 1000, 1000, 1100),
  win=[(0,190),(305,232),(340,240),(480,272),(480,640),(330,730),(0,890)],
  walls=[[(628,0),(1500,0),(1500,600),(1470,740),(1365,785),(1290,712),(1005,612),(900,590)],
         [(0,0),(616,0),(560,95),(500,150),(478,195),(0,75)]],
  keep=[(890,330,1006,610),(1355,585,1500,860)],
  back=[(0,0),(1500,0),(1500,590),(1360,790),(900,600),(300,700),(0,860)], labels=[], bg=1.04,
  sharp=[(900,385),(922,385),(932,575),(885,575)]),
}
def lum(a): return (a @ np.float32([.114, .587, .299]))[..., None]
for name, c in P.items():
    im = cv2.imread(f"{sys.argv[1]}/{c['src']}").astype("float32") / 255
    H, W = im.shape[:2]; k = W / 1500
    G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s * k)
    def poly(pts, f=0):
        m = np.zeros((H, W), "float32"); cv2.fillPoly(m, [np.int32(np.array(pts) * k)], 1)
        return G(m, f) if f else m
    ppl = cv2.imread(f"masques/{name}.png", 0).astype("float32") / 255
    if "sharp" in c: ppl = np.maximum(ppl, poly(c["sharp"], 1))   # doigts, branche de lunettes
    im = cv2.bilateralFilter(im, 7, .035, 3)
    for l in c["labels"]:
        im += (G(im, 5) - im) * poly(l, 2)[..., None]
    if c["win"]:
        w = poly(c["win"], 3) * (1 - ppl)
        s = np.clip((im[..., 2] - im[..., 0]) / .23, 0, 1) * w
        im += (lum(im) * np.float32([1.10, 1.05, 1.0]) - im) * (s * .9)[..., None]
    for pts in c["walls"]:                                  # murs : taches, trous et prises effacés
        m = poly(pts)
        for x0, y0, x1, y1 in c["keep"]: m[int(y0*k):int(y1*k), int(x0*k):int(x1*k)] = 0
        m *= cv2.dilate((ppl > .05).astype("float32"), np.ones((int(9*k),)*2)) < .5
        ok = cv2.erode(m * (im.min(2) > (.42 if name == "polo-dos" else .50)), np.ones((9, 9)))
        fill = G(im * ok[..., None], 32) / (G(ok, 32)[..., None] + 1e-4)
        im += (fill - im) * (G(m, 2.5) * m * np.clip(G(ok, 32) * 20, 0, 1))[..., None]
    back = poly(c["back"], 5) * (1 - ppl)                   # profondeur
    w = 1 - ppl; b = G(im * w[..., None], 3.2) / (G(w, 3.2)[..., None] + 1e-3)
    im += (b - im) * back[..., None]
    im *= (c["gain"] * ppl + c.get("bg", c["gain"]) * (1 - ppl))[..., None]
    wall = np.clip((im.min(2) - .45) / .2, 0, 1) * (1 - ppl)
    im += (lum(im) * np.float32([1.035, 1.01, .985]) - im) * (wall * .8)[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype("float32") / k; x, y, sx, sy = c["key"]
    key = np.exp(-(((xx - x) / sx) ** 2 + ((yy - y) / sy) ** 2))
    im *= ((.80 + .28 * key) * (1 - ppl) + (.90 + .16 * key) * ppl)[..., None]
    im = np.clip(im, 0, 1); im = im * .62 + (im * im * (3 - 2 * im)) * .38
    L = lum(im)
    im += (L - G(L, 14)[..., None]) * .10 + (L - G(L, 1.2)[..., None]) * (.18 * (1 - back))[..., None]
    L = np.clip(lum(im), 0, 1)
    im += (1 - L) ** 3 * np.float32([.035, .012, -.006]) + L ** 2 * np.float32([-.018, 0, .012])
    hsv = cv2.cvtColor(np.clip(im, 0, 1), cv2.COLOR_BGR2HSV); hsv[..., 1] *= 1.04
    im = cv2.cvtColor(np.clip(hsv, 0, [360, 1, 1]).astype("float32"), cv2.COLOR_HSV2BGR)
    im += np.random.default_rng(1).normal(0, .007, (H, W, 1)).astype("float32")
    cv2.imwrite(f"{name}.jpg", np.clip(im * 255, 0, 255).astype("uint8"), [cv2.IMWRITE_JPEG_QUALITY, 94])
