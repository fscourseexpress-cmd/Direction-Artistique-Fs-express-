"""Génère les deux pages HTML (pitch orateur, pitch + scènes) à imprimer en PDF."""
import base64, pathlib

ICI = pathlib.Path(__file__).parent
LOGO = base64.b64encode((ICI.parent / "direction-artistique/assets/logo-fs-express.jpg").read_bytes()).decode()
NUMERO = "687 53 53 73"

# (temps, titre du bloc, texte à dire, ton)
PITCH = [
    ("0 – 4 s", "L'accroche",
     "Vous vendez en ligne&nbsp;? Nous, on livre vos clients, on récupère l'argent… et on vous le renvoie.",
     "Comme si vous parliez à un ami commerçant. Petit temps avant « et on vous le renvoie »."),
    ("4 – 8 s", "Qui on est, pour qui",
     "Ici, c'est FS Express. On livre partout à Yaoundé&nbsp;: les vendeurs en ligne, les restos, les boutiques, les entreprises… et même les particuliers.",
     "Souriant, on énumère sur les doigts."),
    ("8 – 18 s", "Comment ça marche",
     "C'est simple. Vous nous envoyez la commande sur WhatsApp. Un livreur de votre coin passe la récupérer, il livre votre client, il encaisse… "
     "et on vous renvoie votre argent.",
     "Tranquille, une étape à la fois. Pas besoin de réciter mot pour mot."),
    ("18 – 23 s", "Le prix",
     "Et tout ça, à partir de mille francs. Franchement, difficile de trouver moins cher.",
     "Un peu complice sur « franchement »."),
    ("23 – 35 s", "Les livreurs",
     "Et vous, les livreurs à moto&nbsp;? Venez travailler avec nous. Des courses tous les jours dans votre zone, "
     "et les autorisations qu'il faut pour rouler tranquille.",
     "Changez de ton&nbsp;: on s'adresse à quelqu'un d'autre. Pointez la caméra."),
    ("35 – 45 s", "Pour nous écrire",
     f"Un seul numéro, sur WhatsApp&nbsp;: {NUMERO}. FS Express&nbsp;: vous vendez, on s'occupe du reste&nbsp;!",
     "Lentement sur le numéro, grand sourire à la fin."),
]

# (plan, temps, ce qu'on entend, ce qu'on voit, texte à l'écran, effet / son)
SCENES = [
    (1, "0 – 4 s", "« Vous vendez en ligne&nbsp;? Nous, on livre vos clients, on récupère l'argent… et on vous le renvoie. »",
     "Face caméra, gros plan. La personne tend un colis FS Express vers l'objectif (effet « main XXL »).",
     "Vous vendez.<br>On livre. On encaisse. On vous renvoie l'argent.", "Zoom avant rapide, « whoosh »."),
    (2, "4 – 5 s", "« Ici, c'est FS Express. On livre partout à Yaoundé&nbsp;: »",
     "Logo FS Express sur fond blanc, entrée en glissé.", "FS Express · Yaoundé", "Début de la musique rythmée."),
    (3, "5 – 8 s", "« …les vendeurs en ligne, les restos, les boutiques, les entreprises… et même les particuliers. »",
     "5 images très courtes&nbsp;: vendeuse qui poste sur son téléphone, cuisine de restaurant, rayon de boutique, bureau, particulier à sa porte.",
     "Un mot par image&nbsp;: Vendeurs en ligne · Restaurants · Boutiques · Entreprises · Particuliers",
     "Une coupe par mot, sur le temps de la musique."),
    (4, "8 – 11 s", "« C'est simple. Vous nous envoyez la commande sur WhatsApp. »",
     "Gros plan écran WhatsApp&nbsp;: adresse, numéro du client, « 15 000 FCFA à encaisser ».",
     "1. La commande part sur WhatsApp", "Chiffre « 1 » qui pop en rouge, son « clic »."),
    (5, "11 – 13 s", "« Un livreur de votre coin passe la récupérer, »",
     "Livreur en tenue FS Express qui prend le colis chez la vendeuse, poignée de main.",
     "2. Le livreur récupère", "Chiffre « 2 », transition par balayage."),
    (6, "13 – 16 s", "« …il livre votre client, il encaisse… »",
     "Livreur à moto dans une rue de Yaoundé, puis remise du colis&nbsp;: le client paie (espèces ou mobile money).",
     "3. Livré + encaissé", "Chiffre « 3 », son « caisse »."),
    (7, "16 – 18 s", "« …et on vous renvoie votre argent. »",
     "La vendeuse reçoit sur son téléphone la notification du paiement, grand sourire.",
     "4. Votre argent vous revient", "Son de notification + « ching »."),
    (8, "18 – 23 s", "« Et tout ça, à partir de mille francs. Franchement, difficile de trouver moins cher. »",
     "Face caméra, plan taille. Le prix apparaît en très grand à côté de la personne.",
     "Dès 1 000 FCFA", "Le chiffre « pop » et rebondit."),
    (9, "23 – 27 s", "« Et vous, les livreurs à moto&nbsp;? Venez travailler avec nous. »",
     "Face caméra, la personne pointe l'objectif du doigt.",
     "LIVREURS, ON RECRUTE", "Fond qui passe du bleu au rouge, son « ding »."),
    (10, "27 – 31 s", "« Des courses tous les jours dans votre zone, »",
     "Un livreur reçoit une course sur son téléphone, met son casque et démarre.",
     "Des courses chaque jour", "Coupe sur le démarrage du moteur."),
    (11, "31 – 35 s", "« …et les autorisations qu'il faut pour rouler tranquille. »",
     "Le livreur montre son badge / ses papiers FS Express, puis roule tranquillement en ville.",
     "Autorisations en règle", "Ralenti d'1 s, puis accélération."),
    (12, "35 – 45 s", f"« Un seul numéro, sur WhatsApp&nbsp;: {NUMERO}. FS Express&nbsp;: vous vendez, on s'occupe du reste&nbsp;! »",
     "Face caméra, puis écran final&nbsp;: logo sur fond blanc, numéro, deux pastilles «&nbsp;Clients&nbsp;» (bleu) et «&nbsp;Livreurs&nbsp;» (rouge).",
     f"WhatsApp {NUMERO}<br>Vous vendez, on s'occupe du reste.",
     "Le numéro s'écrit chiffre par chiffre, la musique finit sur un coup sec."),
]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@700;900&family=Inter:wght@400;500;600;700&display=swap');
:root{--bleu:#1690C1;--bleu-nuit:#0A3D57;--bleu-pale:#E8F6FC;--rouge:#93241E;--rouge-pale:#FBEFEE;--gris:#5B6B76}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;color:var(--bleu-nuit);font-size:11pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1,h2,h3{font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.01em;line-height:1.05}
.head{display:flex;align-items:center;justify-content:space-between;border-bottom:4px solid var(--bleu);padding-bottom:10px;margin-bottom:14px}
.head img{height:52px}
.head h1{font-size:22pt}
.head .sub{color:var(--gris);font-size:10pt;margin-top:3px}
.pill{display:inline-block;background:var(--rouge);color:#fff;border-radius:99px;padding:2px 10px;font-weight:700;font-size:9pt}
.intro{background:var(--bleu-pale);border-radius:10px;padding:10px 14px;margin-bottom:14px}
.intro b{color:var(--rouge)}
.flow{display:flex;gap:6px;margin:10px 0 14px}
.flow div{flex:1;background:var(--bleu);color:#fff;border-radius:8px;padding:8px;font-weight:600;font-size:9.5pt;text-align:center;position:relative}
.flow div:nth-child(4){background:var(--rouge)}
.flow span{display:block;font-family:Archivo,sans-serif;font-size:15pt}
.foot{margin-top:12px;font-size:9pt;color:var(--gris)}
"""

def entete(titre, sous_titre):
    return (f'<div class="head"><div><h1>{titre}</h1><div class="sub">{sous_titre}</div></div>'
            f'<img src="data:image/jpeg;base64,{LOGO}" alt="FS Express"></div>')

FLUX = ('<div class="flow"><div><span>1</span>Le vendeur envoie la commande sur WhatsApp</div>'
        '<div><span>2</span>Un livreur de sa zone récupère le colis</div>'
        '<div><span>3</span>Livraison au client + encaissement</div>'
        '<div><span>4</span>L\'argent est reversé au vendeur</div></div>')

def page_orateur():
    blocs = "".join(
        f'<div class="bloc"><div class="t"><b>{t}</b><br>{titre}</div>'
        f'<div class="txt">{texte}<div class="ton">Ton : {ton}</div></div></div>'
        for t, titre, texte, ton in PITCH)
    css = CSS + """
@page{size:A4;margin:11mm 13mm}
.bloc{display:flex;gap:14px;border-left:6px solid var(--bleu);background:#fff;padding:9px 0 9px 12px;margin-bottom:7px;break-inside:avoid}
.bloc:nth-child(odd){border-left-color:var(--rouge)}
.bloc .t{width:92px;flex:none;font-size:9.5pt;color:var(--gris)}
.bloc .t b{font-family:Archivo,sans-serif;font-size:12pt;color:var(--bleu-nuit)}
.bloc .txt{font-size:14pt;font-weight:600;line-height:1.35}
.bloc .ton{font-size:9.5pt;font-weight:500;color:var(--rouge);margin-top:4px}
.tips{display:grid;grid-template-columns:1fr 1fr;gap:4px 18px;font-size:9.5pt;margin-top:8px}
.tips li{margin-left:14px}
h3{font-size:12pt;margin-top:14px}
"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Pitch orateur – FS Express</title><style>{css}</style></head><body>
{entete("Le pitch à dire", "Vidéo de présentation FS Express · 40 à 45 secondes · environ 110 mots, ton naturel")}
<div class="intro">Ce texte est un guide, pas une récitation. Dites-le <b>avec vos mots</b>, comme si vous expliquiez FS Express à un ami commerçant. Seules trois choses ne bougent pas&nbsp;: <b>WhatsApp, les 1&nbsp;000 francs et le numéro</b>. On tourne <b>chaque bloc séparément</b>, pas besoin de tout dire d’une traite.</div>
{blocs}
<h3>Conseils</h3>
<ul class="tips">
<li>Regardez l'objectif, pas l'écran du téléphone.</li>
<li>Tournez chaque bloc 3 fois&nbsp;: normal, plus énergique, plus souriant.</li>
<li>Laissez 1 seconde de silence avant et après chaque bloc (pour le montage).</li>
<li>Le numéro se dit lentement&nbsp;: six-cent-quatre-vingt-sept · cinquante-trois · cinquante-trois · soixante-treize.</li>
<li>Portez le t-shirt ou le gilet FS Express, logo visible.</li>
<li>Si un mot sonne faux dans votre bouche, changez-le. Mieux vaut naturel que parfait.</li>
</ul>
</body></html>"""

def page_scenes():
    pitch_court = "".join(f'<tr><td class="tm">{t}</td><td><b>{titre}</b></td><td>{texte}</td></tr>' for t, titre, texte, _ in PITCH)
    lignes = "".join(
        f'<tr><td class="n">{n}</td><td class="tm">{t}</td><td class="voix">{voix}</td><td>{vu}</td>'
        f'<td class="ecran">{ecran}</td><td class="fx">{fx}</td></tr>'
        for n, t, voix, vu, ecran, fx in SCENES)
    css = CSS + """
@page{size:A4 landscape;margin:11mm 12mm}
table{width:100%;border-collapse:collapse;font-size:8.7pt}
th{background:var(--bleu-nuit);color:#fff;text-align:left;padding:6px;font-weight:600}
td{padding:4px 6px;border-bottom:1px solid #DCEEF7;vertical-align:top}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:#F6FBFE}
td.n{font-family:Archivo,sans-serif;font-weight:900;font-size:14pt;color:var(--rouge);text-align:center;width:34px}
td.tm{white-space:nowrap;font-weight:700;width:62px}
td.voix{font-weight:600;width:24%}
td.ecran{font-family:Archivo,sans-serif;font-weight:700;color:var(--rouge);width:17%}
td.fx{color:var(--gris);width:15%}
h2{font-size:15pt;margin:14px 0 6px}
.pitch td{font-size:10pt}
.break{break-before:page}
.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;font-size:9.5pt;margin-top:6px}
.cols h3{font-size:11pt;margin-bottom:4px;color:var(--bleu)}
.cols li{margin-left:14px}
.check li{list-style:none;margin-left:0}
.check li:before{content:"☐  ";color:var(--rouge)}
.confirm{background:var(--rouge-pale);border-left:5px solid var(--rouge);border-radius:8px;padding:8px 12px;font-size:9.5pt;margin-top:12px}
"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Pitch et scénographie – FS Express</title><style>{css}</style></head><body>
{entete("Pitch et scénographie", "Vidéo de présentation FS Express · 40 à 45 s · format vertical 9:16 · 12 plans, une coupe toutes les 3 à 4 secondes")}
<div class="intro"><b>Le message en une phrase&nbsp;:</b> FS Express livre à Yaoundé, encaisse l'argent chez le client et le reverse au vendeur, dès 1&nbsp;000 FCFA&nbsp;; et recrute des livreurs à moto. <b>Un seul appel à l'action&nbsp;:</b> WhatsApp {NUMERO}.</div>
<h2>Le parcours d'une livraison (à rendre visible aux plans 4 à 7)</h2>
{FLUX}
<h2>Le pitch</h2>
<table class="pitch"><thead><tr><th>Temps</th><th>Bloc</th><th>Texte à dire</th></tr></thead><tbody>{pitch_court}</tbody></table>

<h2 class="break">Les scènes, plan par plan</h2>
<table><thead><tr><th>Plan</th><th>Temps</th><th>Ce qu'on entend</th><th>Ce qu'on voit</th><th>Texte à l'écran</th><th>Effet / son</th></tr></thead><tbody>{lignes}</tbody></table>

<h2 class="break">Tournage, montage et versions</h2>
<div class="cols">
<div><h3>Au tournage</h3><ul>
<li>Téléphone récent, vertical, 1080p, 30 images/s, de jour.</li>
<li>Lumière de face (fenêtre ou ombre), jamais le soleil dans le dos.</li>
<li>Micro-cravate branché au téléphone.</li>
<li>Tenues, colis et moto aux couleurs FS Express.</li>
<li>Varier les cadrages&nbsp;: gros plan, plan taille, plan large.</li>
<li>Accord écrit de toute personne filmée (vendeur, client, livreur).</li>
</ul></div>
<div><h3>Au montage (CapCut suffit)</h3><ul>
<li>Couper tous les silences&nbsp;: chaque plan démarre sur le premier mot.</li>
<li>Sous-titres en gros sur toute la vidéo, mots-clés en rouge.</li>
<li>Zoom de 5 à 10 % sur les phrases fortes.</li>
<li>Musique rythmée sans paroles, coupes sur les temps forts.</li>
<li>Couleurs&nbsp;: bleu #1690C1, rouge #93241E, blanc. Ni orange, ni jaune.</li>
<li>Logo toujours sur fond blanc, jamais déformé.</li>
</ul></div>
<div><h3>Trois versions avec les mêmes images</h3><ul>
<li><b>Complète (45 s)</b>&nbsp;: plans 1 à 12, pour le profil et les statuts.</li>
<li><b>Clients (30 s)</b>&nbsp;: plans 1 à 8 + 12. Fin&nbsp;: « Envoyez votre première livraison sur WhatsApp ».</li>
<li><b>Livreurs (20 s)</b>&nbsp;: plans 9, 10, 11, 6 + 12. Fin&nbsp;: « Écrivez LIVREUR sur WhatsApp ».</li>
<li>Sous la vidéo (VSL)&nbsp;: un bouton WhatsApp par version&nbsp;; deux pour la complète, bleu « Clients », rouge « Livreurs ».</li>
</ul></div>
</div>
<h2>Checklist avant publication</h2>
<div class="cols check"><ul><li>Durée entre 40 et 45 s</li><li>La promesse tombe dans les 4 premières secondes</li><li>Sous-titres sur toute la vidéo</li></ul>
<ul><li>Numéro affiché ET dit à voix haute</li><li>Les 4 étapes colis → argent bien visibles</li><li>Accords écrits des personnes filmées</li></ul>
<ul><li>Aucun délai promis (pas de « livré en 1 h »)</li><li>Liens WhatsApp testés</li><li>Exports 1080×1920 des 3 versions</li></ul></div>
<div class="confirm"><b>À confirmer avant le tournage&nbsp;:</b> ce que couvrent exactement les « autorisations » des livreurs (badge, papiers, accord de la mairie…)&nbsp;; si les livreurs doivent avoir leur propre moto&nbsp;; le tarif « dès 1 000 FCFA » (même zone) est bien celui à annoncer publiquement.</div>
</body></html>"""

(ICI / "pitch-orateur.html").write_text(page_orateur(), encoding="utf-8")
(ICI / "pitch-et-scenes.html").write_text(page_scenes(), encoding="utf-8")
print("ok")
