"""Carrousel « Les vœux de l'équipe ». Prénoms, postes et vœux : modifier EQUIPE, puis
python3 build.py && node export.js"""
import re
EQUIPE = [  # prénom, poste, vœu (2 lignes), phrase, fond, (largeur, x, y) de la photo sur la slide, (largeur, x, y) sur la couverture
 ("Prénom 1", "Poste", "une année<br>de prospérité.", "Que chaque route vous mène à la réussite.", "b", (985, 0, 22), (560, -239, 0)),
 ("Prénom 2", "Poste", "une année<br>de santé.", "Pour vous et pour tous ceux que vous aimez.", "b", (1090, 0, -10), (500, -163, 0)),
 ("Prénom 3", "Poste", "une année<br>de réussite.", "Que vos projets avancent, un pas après l'autre.", "r", (1010, -10, 105), (560, -207, 0)),
 ("Prénom 4", "Poste", "une année de<br>belles ventes.", "Des clients fidèles et des commandes chaque jour.", "b", (970, 110, 230), (470, -89, 0)),
 ("Prénom 5", "Poste", "une année<br>de joie.", "Avec une bonne nouvelle à chaque livraison.", "b", (985, 60, -10), (590, -192, 0)),
]
YTETE = [490, 460, 372, 230, 525]     # haut de la tête, pour une photo de 1170 px de large
fete = open("../fete.html", encoding="utf-8").read()
DEFS = re.search(r"<svg width=\"0\".*?</svg>", fete, re.S).group(0)
LOGO = "../../assets/logo-fs-express.jpg"
def n27(x, y, w, sw=19, stars=True):
    st = '<use href="#star" transform="translate(916 10) scale(1.3)"/><use href="#star" transform="translate(476 400) scale(.8)"/>' if stars else ""
    return f'<svg style="left:{x}px;top:{y}px;overflow:visible;--w:{sw}" width="{w}" height="{w*412/926:.0f}" viewBox="0 0 926 412"><use href="#n"/>{st}</svg>'
fx = '<svg class="fx" width="1080" height="1350"></svg>'
W5, GAP = 188, 11
tiles = ""
for i, (nom, *_, c) in enumerate(EQUIPE):
    w, x, _y = c; k = w / 1170
    tiles += (f'<div class="tile {"r" if i % 2 else "w"}" style="left:{48 + i*(W5+GAP)}px"><img src="p{i+1}.png" style="width:{w}px;left:{x}px;top:{70 - YTETE[i]*k:.0f}px"></div>'
              f'<div class="tn" style="left:{48 + i*(W5+GAP)}px">{nom}</div>')
S = [f'''<div class="crea b" id="s0">{fx}
 <div class="logo" style="left:48px;top:52px"><img src="{LOGO}" height="88"></div>{n27(700, 54, 320, 24)}
 <div class="t" style="left:46px;top:236px;font-size:104px">Les vœux<br>de l'équipe FS</div>
 <div class="s" style="left:50px;top:470px;font-size:34px">Cinq visages, cinq souhaits pour votre année 2027.</div>
 {tiles}<div class="cta" style="right:48px;bottom:44px;font-size:28px;padding:15px 30px">Glissez →</div></div>''']
for i, (nom, poste, voeu, ph, bg, (w, x, y), _) in enumerate(EQUIPE):
    S.append(f'''<div class="crea {bg}" id="s{i+1}">{fx}
 <img class="pers" src="p{i+1}.png" style="width:{w}px;left:{x}px;top:{y}px"><div class="low {bg}"></div>
 <div class="logo" style="left:48px;top:48px"><img src="{LOGO}" height="66"></div>{n27(818, 52, 210, 28)}
 <div class="s" style="left:50px;top:172px;font-size:32px">Je vous souhaite</div>
 <div class="t" style="left:46px;top:216px;font-size:92px">{voeu}</div>
 <div class="nom"><b>{nom}</b><span>{poste}</span></div>
 <div class="s ph" >{ph}</div></div>''')
js = re.search(r"<script>.*?</script>", fete, re.S).group(0).replace("+e.dataset.n", "170").replace("r=1+R()*R()*5;", "r=1+R()*R()*5;if(x<900&&y>150&&y<540)continue;")
open("carrousel.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Les vœux de l'équipe FS</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,800;0,900;1,900&family=Inter:wght@500;600&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}
.crea{{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:Archivo,sans-serif;color:#fff;margin-bottom:30px}}.crea>*{{position:absolute}}.fx{{left:0;top:0}}
.crea.b{{background:radial-gradient(ellipse at 50% 55%,#1a9fd4,#1277a6 40%,#0A3D5A 92%)}}
.crea.r{{background:radial-gradient(ellipse at 50% 55%,#c2453c,#93241E 45%,#5a120e 95%)}}
.logo{{background:#fff;border-radius:15px;padding:8px 13px}}.logo img{{display:block}}
.t{{font-weight:900;letter-spacing:-.04em;line-height:1;white-space:nowrap}}.s{{font-family:Inter,sans-serif;font-weight:500;white-space:nowrap}}
.cta{{background:#93241E;border-radius:99px;font-weight:800}}
.pers{{filter:drop-shadow(0 18px 30px #0005)}}
.low{{left:0;right:0;bottom:0;height:285px}}.low.b{{background:linear-gradient(180deg,#0A3D5A00,#0A3D5Aee 62%,#0A3D5A)}}.low.r{{background:linear-gradient(180deg,#5a120e00,#5a120eee 62%,#5a120e)}}
.nom{{left:48px;bottom:112px;background:#fff;color:#0A3D5A;border-radius:18px;padding:14px 28px 16px;display:flex;align-items:baseline;gap:18px;font-size:50px;letter-spacing:-.03em;line-height:1}}
.nom b{{font-weight:900}}.nom span{{font-family:Inter;font-weight:600;font-size:27px;letter-spacing:0;color:#93241E}}
.ph{{left:50px;bottom:48px;font-size:31px}}
.tile{{top:570px;width:{W5}px;height:560px;border-radius:26px;overflow:hidden}}.tile.w{{background:linear-gradient(180deg,#fff,#bfe0ef)}}.tile.r{{background:linear-gradient(180deg,#c2453c,#7a1a15)}}
.tile img{{position:absolute}}.tn{{top:1148px;width:{W5}px;text-align:center;font-weight:800;font-size:27px}}
</style></head><body>{DEFS}{"".join(S)}{js}</body></html>''')
