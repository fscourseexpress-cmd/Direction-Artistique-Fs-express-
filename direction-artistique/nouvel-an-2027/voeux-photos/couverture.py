"""Couverture typographique, deux versions : python3 couverture.py && node couverture.js"""
import re, random
D = re.search(r'<svg width="0".*?</svg>', open("../fete.html", encoding="utf-8").read(), re.S).group(0)
clair = re.sub(r'id="(\w)"', r'id="\1L"', D).replace('id="star"', 'id="starL"').replace('url(#m)', '#0A3D5A').replace('url(#r)', '#93241E').replace('url(#g)', 'none')
clair = clair.replace('-62-28Z" fill="#fff"', '-62-28Z" fill="#7cc6e4"').replace('#cfe6f1', '#1690C1').replace('#9fcbe0', '#0f6f97').replace('0Q-3-3 0-62Z" fill="#fff"', '0Q-3-3 0-62Z" fill="#1690C1"')
def cover(id, s, bg, navy, red, small, blue_a, red_a, pill, pts):
    random.seed(8)
    dots = "".join(f'<circle cx="{random.random()*1080:.0f}" cy="{y:.0f}" r="{1.5+random.random()**2*6:.1f}" fill="{random.choice(pts)}" opacity="{.35+random.random()*.6:.2f}"/>'
                   for y in [random.random()**1.6*230 for _ in range(46)] + [1350-random.random()**1.6*200 for _ in range(34)])
    return f'''<div class="crea" id="{id}" style="background:{bg};color:{navy}">
 <svg style="left:0;top:0" width="1080" height="1350"><path d="M380 150C760 20 1130 130 1160 470C1170 640 1110 790 1030 880C1080 740 1080 600 1010 480C890 290 640 170 380 150Z" fill="{blue_a}"/>
 <path d="M60 640C-110 820-130 1090 130 1210C420 1330 820 1260 1120 1050C860 1180 480 1230 250 1110C60 1010 10 820 60 640Z" fill="{red_a}"/>{dots}</svg>
 <div class="logo" style="left:56px;top:56px"><img src="../../assets/logo-fs-express.jpg" height="100"></div>
 <div class="t" style="right:58px;top:86px;font-size:58px">Bonne année</div>
 <svg style="left:62px;top:258px;overflow:visible;--w:24" width="952" height="424" viewBox="0 0 926 412"><use href="#n{s}"/><use href="#star{s}" transform="translate(916 10) scale(1.1)"/><use href="#star{s}" transform="translate(476 400) scale(.75)"/><use href="#star{s}" transform="translate(196 44) scale(.6)"/></svg>
 <div class="t" style="left:52px;top:766px;font-size:141px">Les vœux<br><i style="color:{red}">de l'équipe FS</i></div>
 <div class="s" style="left:62px;top:1096px;font-size:34px;color:{small}">Kevin, Priscille, Rose, Dorcas et Loic<br>ont un mot pour vous.</div>
 <div class="go" style="{pill}">Glissez →</div></div>'''
A = cover("ca", "L", "linear-gradient(170deg,#fff,#dfe7eb)", "#0A3D5A", "#93241E", "#0A3D5A", "#1690C124", "#93241E1c", "background:#93241E;color:#fff", ["#1690C1", "#93241E", "#7cc6e4", "#0A3D5A"])
B = cover("cb", "", "radial-gradient(ellipse at 55% 38%,#1a9fd4,#1277a6 42%,#0A3D5A 95%)", "#fff", "#fff", "#fff", "#ffffff17", "#ffffff17", "background:#fff;color:#93241E", ["#fff", "#fff", "#8fd3f2", "#d8493f"])
open("couverture.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Couverture — Les vœux de l'équipe FS</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,800;0,900;1,900&family=Inter:wght@500;600&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}.crea{{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:Archivo,sans-serif;margin-bottom:30px}}.crea>*{{position:absolute}}
.logo{{background:#fff;border-radius:18px;padding:10px 16px}}.logo img{{display:block}}.t{{font-weight:900;letter-spacing:-.045em;line-height:1.04;white-space:nowrap}}
.s{{font-family:Inter,sans-serif;font-weight:500;line-height:1.4;white-space:nowrap}}.go{{right:56px;bottom:56px;border-radius:99px;font-weight:800;font-size:32px;padding:18px 34px}}</style></head>
<body>{D}{clair}{A}{B}</body></html>''')
