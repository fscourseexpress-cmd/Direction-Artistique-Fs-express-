"""Bannières à incruster dans une vidéo (placement de produit), une par sous-dossier.

Pour chaque bannière, PNG à fond transparent, à poser en calque dans CapCut :
  <nom>/banniere-seule.png   la bannière seule, à placer et animer librement
  <nom>/overlay-9x16.png     1080×1920, bannière déjà placée pour TikTok / Reels / Stories
  <nom>/overlay-16x9.png     1920×1080, bannière déjà placée pour une vidéo horizontale
  <nom>/apercu-9x16.png      aperçu sur une photo, pour vérifier le rendu (ne pas publier)
Usage : python3 build.py && node export.js
"""
import pathlib

ICI = pathlib.Path(__file__).parent
LOGO = "../direction-artistique/assets/logo-fs-express.jpg"
APERCU = "../direction-artistique/semaine-1/assets/v2/operatrice-colis@2x.jpg"
DATE = "31 janvier 2027"   # à changer ici si besoin
WA = "687 53 53 73"

CARTON = ('<svg viewBox="0 0 64 64" width="100%" height="100%"><g fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round">'
          '<path d="M8 20 32 8l24 12v26L32 58 8 46z"/><path d="M8 20l24 12 24-12M32 32v26"/>'
          '<path d="M20 14l24 12v9" stroke-linecap="round"/></g></svg>')

SCOOTER = ('<svg viewBox="0 0 64 64" width="100%" height="100%"><g fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'
           '<circle cx="14" cy="46" r="7"/><circle cx="50" cy="46" r="7"/>'
           '<path d="M21 46h16l6-16h-8M43 30l7 16M40 18h6l-3 12"/><path d="M8 24h18v12H8z"/><path d="M14 36v3"/></g></svg>')

# nom du sous-dossier : (icône, étiquette, ligne 1, ligne 2)
BANNIERES = {
    "stockage-gratuit": (CARTON, "Offre FS Express", "Stockage <span>GRATUIT</span>", f"jusqu'au {DATE}"),
    "qui-sommes-nous": (SCOOTER, "C'est quoi FS Express&nbsp;?", "Vous vendez.<br><span>On livre.</span>", "Livraison et encaissement à Yaoundé"),
}

def banniere(nom):
    ico, tag, t1, t2 = BANNIERES[nom]
    return f"""<div class="ban">
  <div class="ico">{ico}</div>
  <div class="txt">
    <div class="tag">{tag}</div>
    <div class="t1">{t1}</div>
    <div class="t2{" long" if len(t2) > 30 else ""}">{t2}</div>
  </div>
  <div class="droite">
    <div class="logo"><img src="{LOGO}" alt="FS Express"></div>
    <div class="wa">WhatsApp<br><b>{WA}</b></div>
  </div>
</div>"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@700;900&family=Inter:wght@600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:transparent}
.cadre{position:relative;overflow:hidden}
.ban{position:absolute;display:flex;align-items:stretch;width:900px;height:230px;border-radius:30px;overflow:hidden;
     box-shadow:0 18px 40px rgba(10,61,87,.35);font-family:Inter,sans-serif}
.ban .ico{width:170px;flex:none;background:#93241E;display:flex;align-items:center;justify-content:center;padding:36px}
.ban .txt{flex:1;min-width:0;background:#1690C1;color:#fff;padding:24px 26px;display:flex;flex-direction:column;justify-content:center}
.ban .tag{align-self:flex-start;background:#fff;color:#93241E;font-weight:700;font-size:20px;text-transform:uppercase;letter-spacing:.08em;padding:4px 12px;border-radius:8px;margin-bottom:8px}
.ban .t1{font-family:Archivo,sans-serif;font-weight:900;font-size:58px;line-height:1;letter-spacing:-.02em}
.ban .t1 span{background:#93241E;padding:0 10px;border-radius:10px}
.ban .t2{font-weight:700;font-size:28px;margin-top:8px;white-space:nowrap;letter-spacing:-.01em}
.ban .t2.long{font-size:24px}
.ban .droite{width:200px;flex:none;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:16px}
.ban .logo img{height:92px;display:block}
.ban .wa{text-align:center;color:#0A3D57;font-size:17px;font-weight:600;line-height:1.2}
.ban .wa b{font-family:Archivo,sans-serif;font-weight:900;font-size:24px;color:#93241E;white-space:nowrap}
"""

def page(nom, id_, w, h, x, y, scale=1, fond=""):
    style = f"width:{w}px;height:{h}px;{fond}"
    return (f'<div class="cadre" id="{nom}/{id_}" style="{style}">'
            f'<div style="position:absolute;left:{x}px;top:{y}px;width:900px;height:230px;transform:scale({scale});transform-origin:0 0">'
            f'{banniere(nom).replace("class=\"ban\"", "class=\"ban\" style=\"left:0;top:0\"")}</div></div>')

corps = "".join(
    page(nom, "banniere-seule", 980, 310, 40, 24)
    # 9:16 : au-dessus de la zone des légendes et à gauche des boutons de TikTok / Reels
    + page(nom, "overlay-9x16", 1080, 1920, 50, 1180, 0.94)
    + page(nom, "overlay-16x9", 1920, 1080, 70, 800, 0.95)
    + page(nom, "apercu-9x16", 1080, 1920, 50, 1180, 0.94, f"background:url({APERCU}) center/cover")
    for nom in BANNIERES)
for nom in BANNIERES:
    (ICI / nom).mkdir(exist_ok=True)
(ICI / "banniere.html").write_text(
    f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Bannière stockage gratuit</title>'
    f'<style>{CSS}</style></head><body>{corps}</body></html>', encoding="utf-8")
print("ok")
