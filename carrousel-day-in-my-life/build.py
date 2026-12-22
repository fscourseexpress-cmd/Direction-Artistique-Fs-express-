"""Carrousel « Une journée chez FS Express » (a day in my life), 9 slides 1080×1350.

Reprend le texte de video-day-in-my-life/. Photos : direction-artistique/semaine-1/assets/v2/.
Usage : python3 build.py  puis  node export.js   (PNG dans png/)
Palette FS Express uniquement : bleu #1690C1, rouge #93241E, bleu nuit #0A3D57, blanc.
"""
import pathlib

ICI = pathlib.Path(__file__).parent
PH = "../direction-artistique/semaine-1/assets/v2/"
LOGO = "../direction-artistique/assets/logo-fs-express.jpg"
WA = "687 53 53 73"
HEURES = ["7h30", "8h00", "8h30", "9h00", "9h30", "11h00", "14h00", "17h00", "18h00"]
N = len(HEURES)
BLEU, ROUGE, NUIT, BLANC = "#1690C1", "#93241E", "#0A3D57", "#FFFFFF"

CHECK = ('<svg viewBox="0 0 24 24" width="1em" height="1em" style="vertical-align:-.12em">'
         '<path d="M4 12.5l5 5L20 6.5" fill="none" stroke="currentColor" stroke-width="3.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
HORLOGE = ('<svg viewBox="0 0 24 24" width=".62em" height=".62em" style="vertical-align:.02em;margin-right:.14em">'
           '<circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2.6"/>'
           '<path d="M12 6.5V12l3.6 2.4" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>')


# ---------- briques ----------
def abs_(html, x, y, w=None, style=""):
    ww = f"width:{w}px;" if w else ""
    return f'<div class="abs" style="left:{x}px;top:{y}px;{ww}{style}">{html}</div>'

def frise(i, fond_sombre=True):
    """Frise de la journée en haut de chaque slide : un point par étape, l'étape du jour en rouge."""
    c = "rgba(255,255,255,.35)" if fond_sombre else "rgba(10,61,87,.18)"
    plein = BLANC if fond_sombre else NUIT
    pts = []
    for k in range(N):
        x = k * (700 / (N - 1))
        if k == i:
            pts.append(f'<div class="pt cur" style="left:{x}px"></div>')
        else:
            pts.append(f'<div class="pt" style="left:{x}px;background:{plein if k < i else c}"></div>')
    fait = 700 * i / (N - 1)
    return (f'<div class="frise" style="--c:{c}"><div class="ligne" style="background:{c}"></div>'
            f'<div class="ligne" style="width:{fait}px;background:{plein}"></div>{"".join(pts)}</div>')

def logo():
    return f'<div class="logo"><img src="{LOGO}" alt="FS Express"></div>'

def compteur(i, couleur):
    return f'<div class="cpt" style="color:{couleur}">{i + 1}/{N}</div>'

def heure(h, couleur, x=56, y=150, taille=120):
    return abs_(f'<div class="heure" style="color:{couleur};font-size:{taille}px">{HORLOGE}{h}</div>', x, y)

def photo(src, x, y, w, h, pos="center", rot=0, bord=14):
    return (f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({PH}{src});'
            f'background-position:{pos};transform:rotate({rot}deg);border-width:{bord}px"></div>')

def detoure(src, x, y, w, extra=""):
    return f'<img class="cut" src="{PH}{src}" style="left:{x}px;top:{y}px;width:{w}px;{extra}">'

def titre(html, x, y, w, couleur, taille=84):
    return abs_(f'<h1 style="color:{couleur};font-size:{taille}px">{html}</h1>', x, y, w)

def texte(html, x, y, w, couleur, taille=36):
    return abs_(f'<p style="color:{couleur};font-size:{taille}px">{html}</p>', x, y, w)

def pastille(t, fond, couleur=BLANC, taille=30):
    return f'<span class="pill" style="background:{fond};color:{couleur};font-size:{taille}px">{t}</span>'

def glissez(couleur):
    return f'<div class="gl" style="color:{couleur}">Glissez →</div>'

def mention_exemple(couleur):
    return f'<div class="ex" style="color:{couleur}">Exemple</div>'

SLIDES = []

def slide(fond, html):
    SLIDES.append((fond, html))


# ---------- 1 · 7h30 · couverture ----------
slide(BLEU, "".join([
    frise(0), logo(),
    abs_(f'<div class="kick">A day in my life</div>', 56, 160),
    photo("operatrice-colis@2x.jpg", 455, 230, 570, 640, "center 30%", 3),
    abs_(pastille("7h30 → 18h00", ROUGE, taille=34), 56, 240),
    titre('Une journée avec moi<br>chez <span class="hl">FS&nbsp;Express</span>', 56, 925, 968, BLANC, 80),
    texte("Je vous montre comment vos colis arrivent chez vos clients… et comment votre argent revient.", 56, 1135, 820, BLANC, 32),
    glissez(BLANC), compteur(0, BLANC),
]))

# ---------- 2 · 8h00 · le point du matin ----------
slide(BLANC, "".join([
    frise(1, False), logo(),
    heure("8h00", ROUGE),
    photo("agent-pouce@2x.jpg", 500, 300, 524, 660, "center 25%", -2.5, 0),
    titre("Le point du matin avec les livreurs.", 56, 320, 410, NUIT, 66),
    texte("Chacun connaît sa zone. Et on commence toujours avec le sourire.", 56, 640, 400, NUIT, 34),
    abs_(pastille("Livreurs identifiés", BLEU), 56, 1080),
    abs_(pastille("Une zone chacun", NUIT), 56, 1150),
    compteur(1, NUIT),
]))

# ---------- 3 · 8h30 · les commandes WhatsApp ----------
commande = f"""
<div class="chat">
  <div class="chat-h"><div class="av">FS</div><div><b>FS Express</b><span>en ligne</span></div></div>
  <div class="b in">Bonjour&nbsp;! Nouvelle commande pour aujourd'hui&nbsp;:</div>
  <div class="b in carte">
    <div><span>Produit</span><b>Robe wax</b></div>
    <div><span>Quartier</span><b>Bastos</b></div>
    <div><span>Client</span><b>6XX XX XX XX</b></div>
    <div class="m"><span>À encaisser</span><b>15&nbsp;000&nbsp;F</b></div>
  </div>
  <div class="b out">Bien reçu&nbsp;! On s'en occupe {CHECK}</div>
</div>"""
slide(NUIT, "".join([
    frise(2), logo(),
    heure("8h30", BLANC),
    titre("Les commandes tombent sur WhatsApp.", 56, 290, 968, BLANC, 72),
    texte("Adresse, numéro du client, montant à encaisser&nbsp;: tout est là.", 56, 520, 400, "#C9E7F5", 36),
    abs_(commande, 500, 470, 524),
    mention_exemple("#C9E7F5"),
    abs_(f'<div class="pills">{pastille("Vendeurs en ligne", BLEU)}{pastille("Restos", BLEU)}{pastille("Boutiques", BLEU)}{pastille("Entreprises", BLEU)}</div>', 56, 1060, 420),
    compteur(2, BLANC),
]))

# ---------- 4 · 9h00 · l'appel au client ----------
slide(BLEU, "".join([
    frise(3), logo(),
    heure("9h00", BLANC),
    photo("operatrice-tel@2x.jpg", 56, 300, 560, 700, "center 30%", -2),
    abs_('<div class="bulle">« Bonjour madame, vous êtes bien à la maison vers 10&nbsp;h&nbsp;? »</div>', 560, 380, 470),
    titre("Avant chaque course, j'appelle le client.", 56, 1040, 960, BLANC, 76),
    texte("On confirme l'heure et l'adresse. Moins d'allers-retours, plus de clients contents.", 56, 1215, 860, BLANC, 30),
    compteur(3, BLANC),
]))

# ---------- 5 · 9h30 · départ ----------
slide(BLANC, "".join([
    frise(4, False), logo(),
    heure("9h30", ROUGE),
    photo("rue-yaounde-fs@2x.jpg", 440, 300, 584, 660, "center", 0, 0),
    detoure("livreur-scooter-detoure.png", 330, 440, 600, "filter:drop-shadow(0 30px 40px rgba(10,61,87,.35))"),
    titre("C'est parti&nbsp;!", 56, 320, 360, NUIT, 92),
    texte("Le livreur de la zone récupère le colis chez le vendeur.", 56, 560, 300, NUIT, 34),
    abs_(f'<div class="etapes"><div class="ok">{CHECK} Récupéré</div><div>Livré</div><div>Encaissé</div></div>', 56, 1050, 968),
    compteur(4, NUIT),
]))

# ---------- 6 · 11h00 · livré et encaissé ----------
slide(ROUGE, "".join([
    frise(5), logo(),
    heure("11h00", BLANC),
    photo("remise-whatsapp@2x.jpg", 500, 290, 524, 660, "center 40%", 2.5),
    titre("Livré…<br>et encaissé.", 56, 320, 440, BLANC, 60),
    texte("Le client paie à la réception, en espèces ou par mobile money. Le livreur encaisse pour vous.", 56, 500, 400, BLANC, 33),
    abs_(f'<div class="etapes clair"><div class="ok">{CHECK} Récupéré</div><div class="ok">{CHECK} Livré</div><div class="ok">{CHECK} Encaissé</div></div>', 56, 1050, 968),
    compteur(5, BLANC),
]))

# ---------- 7 · 14h00 · nouveau livreur ----------
badge = f"""
<div class="badge">
  <div class="bh"><img src="{LOGO}" alt="FS Express"></div>
  <div class="bt">LIVREUR</div>
  <div class="bn">Identifié FS Express</div>
  <div class="bl">Autorisations remises</div>
</div>"""
slide(NUIT, "".join([
    frise(6), logo(),
    heure("14h00", BLANC),
    detoure("livreur-sac-repas-detoure.png", 470, 250, 560, "filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))"),
    abs_(badge, 640, 830),
    titre("Bienvenue au nouveau livreur&nbsp;!", 56, 300, 440, BLANC, 76),
    texte("On lui remet ses autorisations pour rouler tranquille dans Yaoundé.", 56, 620, 400, "#C9E7F5", 34),
    abs_('<div class="stk">Et on recrute encore&nbsp;!</div>', 56, 1060),
    texte("Livreur à moto&nbsp;? Écrivez <b>LIVREUR</b> sur WhatsApp.", 56, 1180, 560, BLANC, 30),
    compteur(6, BLANC),
]))

# ---------- 8 · 17h00 · les comptes ----------
slide(BLANC, "".join([
    frise(7, False), logo(),
    heure("17h00", ROUGE),
    photo("vendeuse-cash@2x.jpg", 500, 300, 524, 660, "center 40%", -2, 0),
    abs_(f'<div class="notif"><div class="av">FS</div><div><b>Reversement commande</b><span>Robe wax · Bastos</span></div><div class="mt">15&nbsp;000&nbsp;F</div></div>', 400, 880, 600),
    titre("Le soir, on fait les comptes.", 56, 320, 410, NUIT, 70),
    texte("Pour que chaque vendeur récupère vite son argent.", 56, 560, 400, NUIT, 36),
    mention_exemple(NUIT),
    compteur(7, NUIT),
]))

# ---------- 9 · 18h00 · récap + appel à l'action ----------
parcours = "".join(f'<div><b>{k}</b>{t}</div>' for k, t in enumerate(
    ["Commande sur WhatsApp", "Appel au client", "Le livreur récupère", "Il livre et encaisse", "Votre argent revient"], 1))
slide(BLEU, "".join([
    frise(8), logo(),
    heure("18h00", BLANC),
    titre('Vous vendez.<br><span class="hl">On livre.</span>', 56, 290, 968, BLANC, 104),
    abs_(f'<div class="parcours">{parcours}</div>', 56, 560, 968),
    abs_(f'<div class="prix"><span>Dès</span> 1&nbsp;000&nbsp;FCFA <span>la course</span></div>', 56, 790),
    abs_(f'<div class="wa"><small>Une commande à livrer demain&nbsp;?</small>WhatsApp {WA}</div>', 56, 935, 968),
    abs_(f'<div class="pills">{pastille("Vendeurs&nbsp;: envoyez votre commande", NUIT, taille=28)}{pastille("Livreurs&nbsp;: écrivez LIVREUR", ROUGE, taille=28)}</div>', 56, 1180, 968),
    compteur(8, BLANC),
]))


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:ital,wght@0,700;0,900;1,900&family=Inter:wght@400;500;600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
body{background:#ddd;font-family:Inter,sans-serif;padding:20px;display:flex;flex-wrap:wrap;gap:20px}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;flex:none}
.abs{position:absolute}
h1{font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.025em;line-height:.95}
p{font-weight:500;line-height:1.3}
.hl{background:#93241E;color:#fff;padding:0 .14em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.frise{position:absolute;left:56px;top:84px;width:700px;height:20px}
.frise .ligne{position:absolute;left:0;top:8px;height:4px;width:700px;border-radius:4px}
.frise .pt{position:absolute;top:2px;width:16px;height:16px;border-radius:50%;margin-left:-8px}
.frise .pt.cur{top:-6px;width:32px;height:32px;margin-left:-16px;background:#93241E;border:5px solid #fff;box-shadow:0 4px 12px rgba(0,0,0,.25)}
.logo{position:absolute;right:56px;top:40px;background:#fff;border-radius:18px;padding:8px 14px;box-shadow:0 6px 20px rgba(10,61,87,.15)}
.logo img{height:78px;display:block}
.cpt{position:absolute;right:56px;bottom:46px;font-family:Archivo,sans-serif;font-weight:700;font-size:28px;opacity:.8}
.gl{position:absolute;left:56px;bottom:46px;font-family:Archivo,sans-serif;font-weight:700;font-size:30px;text-transform:uppercase;letter-spacing:.08em}
.ex{position:absolute;right:56px;top:1150px;font-size:22px;font-weight:600;opacity:.75;font-style:italic}
.heure{font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.03em;line-height:1}
.kick{font-family:Archivo,sans-serif;font-weight:900;font-style:italic;font-size:44px;color:#fff;text-transform:uppercase;letter-spacing:.02em}
.ph{position:absolute;background-size:cover;border:14px solid #fff;border-radius:34px;box-shadow:0 24px 60px rgba(10,61,87,.3)}
.cut{position:absolute}
.pill{display:inline-block;border-radius:999px;padding:12px 26px;font-weight:700;margin:0 12px 12px 0;white-space:nowrap}
.pills{display:flex;flex-wrap:wrap}
/* discussion */
.chat{background:#E8F6FC;border-radius:30px;padding:0 0 24px;box-shadow:0 24px 60px rgba(0,0,0,.35);overflow:hidden;transform:rotate(2deg)}
.chat-h{display:flex;align-items:center;gap:16px;background:#1690C1;color:#fff;padding:20px 24px;font-size:28px}
.chat-h span{display:block;font-size:20px;opacity:.85}
.chat .av,.notif .av{width:60px;height:60px;border-radius:50%;background:#fff;color:#93241E;font-family:Archivo,sans-serif;font-weight:900;font-size:24px;display:flex;align-items:center;justify-content:center;flex:none}
.chat .b{margin:18px 22px 0;padding:16px 20px;border-radius:22px;font-size:26px;line-height:1.3;color:#0A3D57;max-width:88%}
.chat .in{background:#fff;border-top-left-radius:6px}
.chat .out{background:#1690C1;color:#fff;margin-left:auto;border-top-right-radius:6px;font-weight:600}
.chat .carte div{display:flex;justify-content:space-between;gap:16px;padding:7px 0;border-bottom:1px solid #DCEEF7}
.chat .carte span{color:#5B6B76}
.chat .carte .m{border:0}
.chat .carte .m b{color:#93241E;font-size:30px}
/* bulle d'appel */
.bulle{background:#fff;color:#0A3D57;border-radius:34px;border-bottom-left-radius:8px;padding:30px 34px;font-family:Archivo,sans-serif;font-weight:700;font-size:40px;line-height:1.15;box-shadow:0 20px 50px rgba(10,61,87,.3);transform:rotate(2deg)}
/* étapes */
.etapes{display:flex;gap:16px}
.etapes div{flex:1;border-radius:24px;padding:26px 10px;text-align:center;font-family:Archivo,sans-serif;font-weight:900;font-size:40px;background:#E8F6FC;color:rgba(10,61,87,.35)}
.etapes .ok{background:#1690C1;color:#fff}
.etapes.clair div{background:rgba(255,255,255,.15);color:rgba(255,255,255,.5)}
.etapes.clair .ok{background:#fff;color:#93241E}
/* badge */
.badge{width:330px;background:#fff;border-radius:26px;padding:22px 26px;transform:rotate(-5deg);box-shadow:0 24px 50px rgba(0,0,0,.4);border-top:16px solid #93241E}
.badge .bh img{height:64px}
.badge .bt{font-family:Archivo,sans-serif;font-weight:900;font-size:46px;color:#0A3D57;margin-top:10px;letter-spacing:.02em}
.badge .bn{font-size:22px;font-weight:600;color:#1690C1}
.badge .bl{margin-top:12px;display:inline-block;background:#E8F6FC;color:#0A3D57;border-radius:999px;padding:6px 14px;font-size:20px;font-weight:700}
.stk{display:inline-block;background:#93241E;color:#fff;font-family:Archivo,sans-serif;font-weight:900;font-size:50px;padding:14px 26px;border-radius:18px;transform:rotate(-3deg);box-shadow:0 12px 30px rgba(0,0,0,.3)}
/* notification */
.notif{display:flex;align-items:center;gap:18px;background:#fff;border-radius:28px;padding:20px 24px;box-shadow:0 20px 50px rgba(10,61,87,.35);font-size:24px;color:#0A3D57;transform:rotate(-2deg)}
.notif .av{background:#93241E;color:#fff}
.notif b{display:block;font-size:28px}
.notif span{color:#5B6B76}
.notif .mt{margin-left:auto;font-family:Archivo,sans-serif;font-weight:900;font-size:40px;color:#1690C1;white-space:nowrap}
/* récap */
.parcours{display:flex;gap:12px}
.parcours div{flex:1;background:rgba(255,255,255,.14);border-radius:20px;padding:16px 12px;color:#fff;font-weight:600;font-size:23px;line-height:1.2;text-align:center}
.parcours div:last-child{background:#93241E}
.parcours b{display:block;font-family:Archivo,sans-serif;font-weight:900;font-size:40px}
.prix{font-family:Archivo,sans-serif;font-weight:900;font-size:88px;color:#fff;letter-spacing:-.02em}
.prix span{font-size:40px;opacity:.9}
.wa{background:#fff;color:#93241E;border-radius:30px;padding:26px 34px;font-family:Archivo,sans-serif;font-weight:900;font-size:68px;line-height:1.05;box-shadow:0 20px 50px rgba(10,61,87,.3)}
.wa small{display:block;font-size:30px;color:#0A3D57;font-weight:700;margin-bottom:6px}
"""

html = "".join(f'<div class="slide" id="s{k + 1}" style="background:{fond}">{h}</div>' for k, (fond, h) in enumerate(SLIDES))
(ICI / "carrousel.html").write_text(
    f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Carrousel · Une journée chez FS Express</title>'
    f'<style>{CSS}</style></head><body>{html}</body></html>', encoding="utf-8")
print(f"{len(SLIDES)} slides")
