"""Prénoms et vœux : modifier EQUIPE, puis python3 build.py && node export.js (sortie 2160 x 2700)"""
LOGO = "../../assets/logo-fs-express.jpg"
EQUIPE = [  # prénom, ligne 1, ligne 2, phrase, décalage de la photo, texte en haut/bas, x, tête sur la couverture (haut, hauteur, centre)
 ("Kevin", "une année", "de prospérité.", "Que chaque route vous mène à la réussite.", -40, "h", 56, (454, 368, 655)),
 ("Priscille", "une année", "de santé.", "Pour vous et pour tous ceux que vous aimez.", -57, "h", 104, (425, 460, 560)),
 ("Rose", "une année", "de réussite.", "Que vos projets avancent, un pas après l'autre.", 0, "h", 56, (345, 396, 578)),
 ("Dorcas", "une année", "de belles ventes.", "Des clients fidèles et des commandes chaque jour.", -100, "b", 56, (213, 505, 420)),
 ("Loic", "une année", "de joie.", "Avec une bonne nouvelle à chaque livraison.", -330, "b", 56, (487, 406, 530)),
]
cases = ""
for i, e in enumerate(EQUIPE):
    haut, h, cx = e[7]; z = 300 / h; n = i + 1; x, y = (n % 2) * 543, (n // 2) * 452
    cases += (f'<div class="case" style="left:{x}px;top:{y}px"><img src="photo-{n}.jpg" style="width:{1080*z:.0f}px;left:{min(0, max(537-1080*z, 268-cx*z)):.0f}px;top:{74-haut*z:.0f}px">'
              f'<div class="nom p">{e[0]}</div></div>')
S = [f'''<div class="crea" id="s0" style="background:#fff">{cases}
 <div class="titre"><div class="logo" style="left:44px;top:40px;padding:0"><img src="{LOGO}" height="92"></div>
 <div class="s" style="left:50px;top:160px;font-size:26px">Bonne année 2027</div>
 <div class="t" style="left:46px;top:204px;font-size:66px">Les vœux<br><i>de l'équipe FS</i></div>
 <div class="s" style="left:50px;top:362px;font-size:26px">Glissez pour les découvrir →</div></div></div>''']
for i, (nom, l1, l2, ph, dy, pos, x, _) in enumerate(EQUIPE):
    y = 60 if pos == "h" else 1078
    S.append(f'''<div class="crea" id="s{i+1}"><img style="left:0;top:{dy}px;width:1080px" src="photo-{i+1}.jpg">{'<div class="voile"></div>' if pos == "b" else ""}
 <div class="logo" style="right:56px;top:64px"><img src="{LOGO}" height="78"></div>
 <div class="s" style="left:{x+2}px;top:{y}px">Je vous souhaite</div>
 <div class="t" style="left:{x-1}px;top:{y+40}px;font-size:66px">{l1}<br><i>{l2}</i></div>
 <div class="s" style="left:{x+2}px;top:{y+190}px">{ph}</div>
 <div class="nom" style="{'left' if pos == 'h' else 'right'}:56px;bottom:{56 if pos == 'h' else 190}px">{nom}</div></div>''')
open("carrousel.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Les vœux de l'équipe FS</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,800;0,900;1,900&family=Inter:wght@500;600&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}
.crea{{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:Archivo,sans-serif;color:#0A3D5A;margin-bottom:30px}}.crea>*,.titre>*{{position:absolute}}
.logo{{background:#fff;border-radius:16px;padding:9px 14px}}.logo img{{display:block}}
.t{{font-weight:900;letter-spacing:-.04em;line-height:1.04;white-space:nowrap}}.t i{{color:#93241E}}
.s{{font-family:Inter,sans-serif;font-weight:500;font-size:28px;line-height:1.35;white-space:nowrap}}
.nom{{background:#fff;border-radius:16px;padding:12px 24px 14px;font-weight:900;font-size:40px;letter-spacing:-.03em;line-height:1}}
.nom.p{{position:absolute;left:20px;bottom:20px;font-size:30px;padding:9px 18px 11px;border-radius:12px}}
.voile{{left:0;right:0;bottom:0;height:430px;background:linear-gradient(180deg,#e4e9ec00,#e4e9ecd9 34%,#e4e9ec 52%)}}
.case{{width:537px;height:446px;overflow:hidden}}.case img{{position:absolute}}.titre{{left:0;top:0;width:537px;height:446px;background:#fff}}
</style></head><body>{"".join(S)}</body></html>''')
