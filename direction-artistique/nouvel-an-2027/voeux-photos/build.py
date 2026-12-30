"""Prénoms (et postes) : modifier EQUIPE, puis python3 build.py && node export.js"""
LOGO = "../../assets/logo-fs-express.jpg"
EQUIPE = [  # prénom, poste, ligne 1, ligne 2, phrase, x du texte, logo, (haut, centre) de la bande sur la couverture
 ("Prénom", "", "une année", "de prospérité.", "Que chaque route vous mène à la réussite.", 56, "right:56px;top:64px", 655),
 ("Prénom", "", "une année", "de santé.", "Pour vous et pour tous ceux que vous aimez.", 104, "right:56px;top:64px", 555),
 ("Prénom", "", "une année", "de réussite.", "Que vos projets avancent, un pas après l'autre.", 56, "right:56px;top:64px", 580),
 ("Prénom", "", "une année", "de belles ventes.", "Des clients fidèles et des commandes chaque jour.", 56, "right:56px;top:64px", 420),
 ("Prénom", "", "une année", "de joie.", "Avec une bonne nouvelle<br>à chaque livraison.", 610, "left:56px;top:36px", 525),
]
H = [414, 368, 345, 513, 627]     # haut de la tête dans photo-N.jpg
Z = [.80, .74, .80, .78, .86]
C = [(0, 380, 354, 480), (363, 380, 354, 480), (726, 380, 354, 480), (0, 869, 535, 481), (545, 869, 535, 481)]
bandes = ""
for i, e in enumerate(EQUIPE):
    z = Z[i]; x, y, w, hh = C[i]
    bandes += (f'<div class="bande" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px"><img src="photo-{i+1}.jpg" style="width:{1080*z:.0f}px;left:{min(0,max(w-1080*z,w/2-e[7]*z)):.0f}px;top:{55-H[i]*z:.0f}px">'
               f'<div class="nom p">{e[0]}</div></div>')
S = [f'''<div class="crea" id="s0" style="background:linear-gradient(180deg,#d9dee1,#f1f3f4)">{bandes}
 <div class="logo" style="right:56px;top:64px"><img src="{LOGO}" height="78"></div>
 <div class="s" style="left:58px;top:64px">Bonne année 2027</div>
 <div class="t" style="left:54px;top:108px;font-size:78px">Les vœux<br><i>de l'équipe FS.</i></div>
 <div class="s" style="left:58px;top:290px">Cinq visages, cinq souhaits pour votre année.</div></div>''']
for i, (nom, poste, l1, l2, ph, x, lg, _) in enumerate(EQUIPE):
    S.append(f'''<div class="crea" id="s{i+1}"><img style="left:0;top:0" src="photo-{i+1}.jpg">
 <div class="logo" style="{lg}"><img src="{LOGO}" height="{78 if x < 600 else 68}"></div>
 <div class="s" style="left:{x+2}px;top:60px">Je vous souhaite</div>
 <div class="t" style="left:{x-1}px;top:100px;font-size:66px">{l1}<br><i>{l2}</i></div>
 <div class="s" style="left:{x+2}px;top:250px">{ph}</div>
 <div class="nom">{nom}{f"<span>{poste}</span>" if poste else ""}</div></div>''')
open("carrousel.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Les vœux de l'équipe FS</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,800;0,900;1,900&family=Inter:wght@500;600&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}
.crea{{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:Archivo,sans-serif;color:#0A3D5A;margin-bottom:30px}}.crea>*{{position:absolute}}
.logo{{background:#fff;border-radius:16px;padding:9px 14px}}.logo img{{display:block}}
.t{{font-weight:900;letter-spacing:-.04em;line-height:1.04;white-space:nowrap}}.t i{{color:#93241E}}
.s{{font-family:Inter,sans-serif;font-weight:500;font-size:28px;line-height:1.35;white-space:nowrap}}
.nom{{left:56px;bottom:56px;background:#fff;border-radius:16px;padding:12px 24px 14px;font-weight:900;font-size:40px;letter-spacing:-.03em;line-height:1}}
.nom span{{font-family:Inter;font-weight:600;font-size:23px;letter-spacing:0;color:#93241E;margin-left:14px}}
.bande{{overflow:hidden}}.nom.p{{position:absolute;left:18px;bottom:18px;font-size:27px;padding:8px 16px 10px;border-radius:12px}}.bande img{{position:absolute}}
</style></head><body>{"".join(S)}</body></html>''')
