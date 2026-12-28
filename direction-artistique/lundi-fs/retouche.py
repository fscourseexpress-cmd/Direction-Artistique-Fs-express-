"""Photo équipe : jaune de la fenêtre atténué (hors charte), lumière relevée. Usage : python3 retouche.py source.jpg"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
im = Image.open(sys.argv[1]).convert("RGB"); k = im.width / 1500
m = Image.new("L", im.size, 0)
ImageDraw.Draw(m).polygon([(x*k, y*k) for x, y in [(55,475),(630,540),(640,925),(600,975),(400,1000),(95,1035)]], fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(3*k)), float)[..., None] / 255
a = np.asarray(im, float); g = a @ [.299, .587, .114]
# seuls les pixels jaunes/orangés changent : peau et vêtements intacts
sat = np.clip((a[..., 0] - a[..., 2]) / 60, 0, 1)[..., None]
cool = g[..., None] * np.array([.97, 1.02, 1.07])
a = a + (cool * .85 + a * .15 - a) * m * sat
im = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
# petits trous du mur rebouchés avec le mur voisin
for x, y, r in [(697,167,20),(937,388,9),(1150,507,9)]:
    x, y, r = int(x*k), int(y*k), int(r*k)
    patch = im.crop((x+2*r, y-r, x+4*r, y+r)); pm = Image.new("L", patch.size, 0)
    ImageDraw.Draw(pm).ellipse((3, 3, 2*r-3, 2*r-3), fill=255)
    im.paste(patch, (x-r, y-r), pm.filter(ImageFilter.GaussianBlur(3)))
im = ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.04)).enhance(1.06)
im.save("equipe.jpg", quality=93)
