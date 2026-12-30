LOGO = "../assets/logo-fs-express.jpg"
V = {"a": ("FS Express, c'est nous", "Derrière chaque colis,", "une équipe.", "Glissez pour nous découvrir."),
     "b": ("Bonne année 2027", "Les vœux", "de l'équipe FS.", "Glissez pour les découvrir.")}
S = "".join(f'''<div class="crea" id="{i}"><img style="left:0;top:0;width:1080px" src="equipe.jpg"><div class="v"></div>
 <div class="logo" style="right:56px;top:56px"><img src="{LOGO}" height="86"></div>
 <div class="s" style="left:58px;top:50px">{a}</div><div class="t" style="left:54px;top:90px">{b}<br><i>{c}</i></div>
 <div class="go">Glissez →</div></div>''' for i, (a, b, c, d) in V.items())
open("couverture.html", "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Couverture carrousel — équipe FS</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,800;0,900;1,900&family=Inter:wght@500;600&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}.crea{{position:relative;overflow:hidden;width:1080px;height:1350px;font-family:Archivo,sans-serif;color:#0A3D5A;margin-bottom:30px}}.crea>*{{position:absolute}}
.v{{left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,#eaf1f5d9 45%,#eaf1f500)}}
.logo{{background:#fff;border-radius:16px;padding:9px 14px}}.logo img{{display:block}}.t{{font-weight:900;font-size:73px;letter-spacing:-.045em;line-height:1.03;white-space:nowrap}}.t i{{color:#93241E}}
.s{{font-family:Inter;font-weight:600;font-size:29px;white-space:nowrap}}.go{{right:56px;bottom:56px;background:#93241E;color:#fff;border-radius:99px;font-weight:800;font-size:32px;padding:18px 34px}}</style></head><body>{S}</body></html>''')
