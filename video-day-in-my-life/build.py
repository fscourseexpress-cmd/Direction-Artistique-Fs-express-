"""« A day in my life » chez FS Express : texte de l'employée + texte et scènes, en HTML à imprimer en PDF.

Base : le script motion design « Qui sommes-nous / C'est quoi FS Express »
(Vous vendez. On livre. · vendeurs en ligne à Yaoundé · livreurs identifiés ·
argent reversé vite · livraison dans les zones de Yaoundé · commande à livrer demain ?).
"""
import base64, pathlib

ICI = pathlib.Path(__file__).parent
LOGO = base64.b64encode((ICI.parent / "direction-artistique/assets/logo-fs-express.jpg").read_bytes()).decode()
NUMERO = "687 53 53 73"
FC, VO = "Face caméra", "Voix off"

# (heure de la journée, temps dans la vidéo, mode, texte à dire, ton) — les mots <u> déclenchent une image
TEXTE = [
    ("7h30", "0 – 5 s", FC,
     "Une journée avec moi chez FS Express. On livre les commandes des <u>vendeurs en ligne</u> à Yaoundé.",
     "En marchant, téléphone en selfie. Comme une note vocale à une copine."),
    ("8h00", "5 – 9 s", VO,
     "Ça commence toujours par le <u>point avec les livreurs</u>. Chacun connaît sa zone.",
     "Détendu, on entend le sourire."),
    ("8h30", "9 – 17 s", VO,
     "Et là, les commandes tombent sur <u>WhatsApp</u>&nbsp;: vendeurs en ligne, restos, boutiques… "
     "Adresse, numéro du client, montant à encaisser&nbsp;: <u>tout est là</u>.",
     "Un peu plus rapide, on sent que ça bouge."),
    ("9h00", "17 – 22 s", FC,
     "Avant chaque course, <u>j'appelle le client</u>. « Bonjour madame, vous êtes bien à la maison vers 10 h&nbsp;? »",
     "La deuxième phrase se dit vraiment au téléphone, avec la voix du service client."),
    ("9h30", "22 – 30 s", VO,
     "Et c'est parti&nbsp;! Le livreur <u>récupère</u> le colis, il <u>livre</u>… et il <u>encaisse</u>.",
     "Rythmé, une petite pause avant « et il encaisse »."),
    ("14h00", "30 – 36 s", VO,
     "Cet après-midi, on accueille un nouveau livreur&nbsp;: on lui remet ses <u>autorisations</u> pour rouler tranquille. "
     "<i>(face caméra)</i> Et on recrute encore&nbsp;!",
     "Fière de l'équipe. Clin d'œil à la caméra sur « on recrute encore »."),
    ("17h00", "36 – 40 s", VO,
     "Le soir, on fait les comptes, pour que chaque vendeur <u>récupère vite son argent</u>.",
     "Posé, rassurant."),
    ("18h00", "40 – 48 s", FC,
     f"Tout ça, dès <u>mille francs</u> la course. Vous vendez, on livre&nbsp;! "
     f"Une commande à livrer demain&nbsp;? WhatsApp&nbsp;: <u>{NUMERO}</u>.",
     "Fin de journée, détendue. Lentement sur le numéro."),
]

BANQUE, TOURNER, ECRAN = "Banque d'images", "À tourner", "Capture d'écran"

# (plan, heure, temps, ce qu'on entend, ce qu'on voit, sources, texte à l'écran, effet / son)
SCENES = [
    (1, "7h30", "0 – 2 s", "« Une journée avec moi chez FS Express. »",
     "Elle, en selfie, marche vers l'agence et montre la façade derrière elle.",
     [TOURNER], "7h30 · Une journée chez FS Express", "Bruit de rue, musique douce qui démarre."),
    (2, "", "2 – 5 s", "« On livre les commandes des <u>vendeurs en ligne</u> à Yaoundé. »",
     "Elle entre, pose son sac. Les colis du jour attendent, empilés.",
     [BANQUE, TOURNER], "Vous vendez. On livre.", "Coupe sur la porte qui s'ouvre."),
    (3, "8h00", "5 – 9 s", "« Ça commence toujours par le <u>point avec les livreurs</u>. Chacun connaît sa zone. »",
     "Le briefing du matin&nbsp;: l'équipe en cercle, café, rires, checks.",
     [BANQUE], "8h00 · Le point du matin", "Rires de l'équipe en fond, à bas volume."),
    (4, "8h30", "9 – 12 s", "« Et là, les commandes tombent sur <u>WhatsApp</u>&nbsp;: »",
     "Le téléphone de l'agence&nbsp;: les notifications WhatsApp s'empilent. <b>Apparaît pile sur le mot « WhatsApp ».</b>",
     [ECRAN], "8h30 · Les commandes arrivent", "Rafale de sons de notification."),
    (5, "", "12 – 14 s", "« …vendeurs en ligne, restos, boutiques… »",
     "3 messages de commande de 3 clients différents, un par mot.",
     [ECRAN], "Vendeurs en ligne · Restos · Boutiques", "Une coupe par mot."),
    (6, "", "14 – 17 s", "« Adresse, numéro du client, montant à encaisser&nbsp;: <u>tout est là</u>. »",
     "Gros plan sur une commande. Les 3 infos s'entourent en rouge, une par une, au rythme de la voix.",
     [ECRAN], "Adresse · Numéro · Montant", "Petit « pop » à chaque info entourée."),
    (7, "9h00", "17 – 22 s", "« Avant chaque course, <u>j'appelle le client</u>. « Bonjour madame, vous êtes bien à la maison vers 10 h&nbsp;? » »",
     "Elle au bureau, téléphone à l'oreille, souriante, note sur un carnet.",
     [TOURNER], "9h00 · On confirme avec le client", "Sa voix au téléphone, légèrement filtrée."),
    (8, "9h30", "22 – 25 s", "« Et c'est parti&nbsp;! »",
     "Les livreurs quittent l'agence avec leurs colis, l'un après l'autre.",
     [BANQUE], "9h30 · Départ", "Démarrage de moto, la musique monte."),
    (9, "", "25 – 28 s", "« Le livreur <u>récupère</u> le colis, il <u>livre</u>… »",
     "Un livreur récupère un colis chez une vendeuse, puis le remet à une cliente à sa porte.",
     [BANQUE, TOURNER], "Récupéré · Livré", "Transition par balayage."),
    (10, "", "28 – 30 s", "« …et il <u>encaisse</u>. »",
     "La cliente paie (espèces ou mobile money), sourires.",
     [TOURNER], "Encaissé", "Son « caisse »."),
    (11, "14h00", "30 – 34 s", "« Cet après-midi, on accueille un nouveau livreur&nbsp;: on lui remet ses <u>autorisations</u> pour rouler tranquille. »",
     "À l'agence, elle remet au nouveau livreur ses autorisations (document + badge FS Express). Poignée de main, l'équipe applaudit. <b>Apparaît pile sur le mot « autorisations ».</b>",
     [TOURNER], "14h00 · Bienvenue au nouveau livreur", "Applaudissements, ralenti d'1 s sur la poignée de main."),
    (12, "", "34 – 36 s", "« Et on recrute encore&nbsp;! »",
     "Elle, face caméra, clin d'œil.",
     [TOURNER], "Livreurs&nbsp;: on recrute", "Son « ding » discret."),
    (13, "17h00", "36 – 40 s", "« Le soir, on fait les comptes, pour que chaque vendeur <u>récupère vite son argent</u>. »",
     "Elle vérifie le cahier de caisse, puis capture&nbsp;: notification « Reversement commande&nbsp;: 15 000 F ».",
     [TOURNER, ECRAN], "17h00 · L'argent part chez les vendeurs", "Son de notification + « ching »."),
    (14, "18h00", "40 – 48 s", f"« Tout ça, dès <u>mille francs</u> la course. Vous vendez, on livre&nbsp;! Une commande à livrer demain&nbsp;? WhatsApp&nbsp;: <u>{NUMERO}</u>. »",
     "Elle, face caméra devant l'agence au coucher du soleil, les livreurs rentrent derrière elle. Puis écran final&nbsp;: logo sur fond blanc, numéro.",
     [TOURNER], f"Dès 1 000 FCFA<br>WhatsApp {NUMERO}", "Le numéro s'écrit chiffre par chiffre, la musique finit sur un coup sec."),
]

# Ordre de tournage = l'ordre de la vraie journée
TOURNAGE = [
    ("7h30", "Arrivée à l'agence en selfie (plan 1), entrée et colis empilés (plan 2)."),
    ("8h30", "Enregistrer l'écran du téléphone pendant que les commandes arrivent (plans 4, 5, 6). Flouter les numéros."),
    ("9h00", "L'appel de confirmation à un client (plan 7)."),
    ("9h30–12h", "Une vraie livraison&nbsp;: récupération, remise, paiement (plans 9 et 10), avec l'accord du vendeur et du client."),
    ("14h00", "La remise des autorisations à un livreur + « Et on recrute encore&nbsp;! » (plans 11 et 12)."),
    ("17h00", "Les comptes du soir + capture de la notification de reversement (plan 13)."),
    ("18h00", "Le face caméra final devant l'agence (plan 14)."),
    ("Le soir", "Enregistrer toutes les voix off au calme, téléphone près de la bouche."),
]

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@700;900&family=Inter:wght@400;500;600;700&display=swap');
:root{--bleu:#1690C1;--bleu-nuit:#0A3D57;--bleu-pale:#E8F6FC;--rouge:#93241E;--rouge-pale:#FBEFEE;--gris:#5B6B76}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;color:var(--bleu-nuit);font-size:11pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1,h2,h3{font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.01em;line-height:1.05}
.head{display:flex;align-items:center;justify-content:space-between;border-bottom:4px solid var(--bleu);padding-bottom:10px;margin-bottom:12px}
.head img{height:52px}
.head h1{font-size:22pt}
.head .sub{color:var(--gris);font-size:10pt;margin-top:3px}
.intro{background:var(--bleu-pale);border-radius:10px;padding:9px 14px;margin-bottom:12px}
.intro b{color:var(--rouge)}
u{text-decoration:none;color:var(--rouge);border-bottom:2px solid var(--rouge)}
.mode{display:inline-block;white-space:nowrap;border-radius:99px;padding:1px 8px;font-size:8pt;font-weight:700;color:#fff;background:var(--bleu)}
.mode.fc{background:var(--rouge)}
.src{display:inline-block;border-radius:99px;padding:1px 7px;font-size:7.5pt;font-weight:700;margin:0 3px 3px 0;white-space:nowrap;color:#fff}
.src.b{background:var(--bleu)}.src.t{background:var(--rouge)}.src.e{background:var(--bleu-nuit)}
.flow{display:flex;gap:6px;margin:8px 0 12px}
.flow div{flex:1;background:var(--bleu);color:#fff;border-radius:8px;padding:7px;font-weight:600;font-size:9pt;text-align:center}
.flow div:last-child{background:var(--rouge)}
.flow span{display:block;font-family:Archivo,sans-serif;font-size:14pt}
"""

def entete(titre, sous_titre):
    return (f'<div class="head"><div><h1>{titre}</h1><div class="sub">{sous_titre}</div></div>'
            f'<img src="data:image/jpeg;base64,{LOGO}" alt="FS Express"></div>')

def mode(m):
    return f'<span class="mode{" fc" if m == FC else ""}">{m}</span>'

def etiquette(src):
    return f'<span class="src {dict([(BANQUE, "b"), (TOURNER, "t"), (ECRAN, "e")])[src]}">{src}</span>'

FLUX = ('<div class="flow"><div><span>1</span>Le vendeur envoie la commande sur WhatsApp</div>'
        '<div><span>2</span>On appelle le client pour confirmer</div>'
        '<div><span>3</span>Le livreur de la zone récupère le colis</div>'
        '<div><span>4</span>Il livre et encaisse</div>'
        '<div><span>5</span>Le vendeur récupère vite son argent</div></div>')

def page_employee():
    blocs = "".join(
        f'<div class="bloc"><div class="t"><b>{h}</b><br>{t}<br>{mode(m)}</div>'
        f'<div class="txt">{texte}<div class="ton">{ton}</div></div></div>'
        for h, t, m, texte, ton in TEXTE)
    css = CSS + """
@page{size:A4;margin:11mm 13mm}
.bloc{display:flex;gap:14px;border-left:6px solid var(--bleu);padding:6px 0 6px 12px;margin-bottom:6px;break-inside:avoid}
.bloc:nth-child(odd){border-left-color:var(--rouge)}
.bloc .t{width:96px;flex:none;font-size:9pt;color:var(--gris)}
.bloc .t b{font-family:Archivo,sans-serif;font-size:14pt;color:var(--bleu-nuit)}
.bloc .txt{font-size:12.5pt;font-weight:600;line-height:1.3}
.bloc .ton{font-size:9pt;font-weight:500;color:var(--rouge);margin-top:3px}
.tips{display:grid;grid-template-columns:1fr 1fr;gap:3px 18px;font-size:9pt;margin-top:6px}
.tips li{margin-left:14px}
h3{font-size:12pt;margin-top:10px}
"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>A day in my life – texte de l'employée</title><style>{css}</style></head><body>
{entete("Une journée chez FS Express", "« A day in my life » · texte de l'employée · 45 à 50 secondes")}
<div class="intro">Vous racontez <b>votre vraie journée</b>, comme une note vocale à une amie. Ce texte est un guide&nbsp;: changez les mots s'ils ne sonnent pas comme vous. Ne changez pas <b>WhatsApp, « mille francs » et le numéro</b>.
<br>{mode(FC)} = filmé en selfie pendant la journée. {mode(VO)} = enregistré le soir, au calme. Les <u>mots soulignés</u> déclenchent une image au montage&nbsp;: articulez-les bien.</div>
{blocs}
<h3>Conseils</h3>
<ul class="tips">
<li>Filmez au fil de la vraie journée, dans l'ordre des heures.</li>
<li>En face caméra, bras tendu, regardez l'objectif.</li>
<li>Voix off&nbsp;: pièce calme, téléphone à 15 cm de la bouche.</li>
<li>Dites chaque phrase 2 ou 3 fois, de façons différentes.</li>
<li>Le numéro, lentement&nbsp;: six-cent-quatre-vingt-sept · cinquante-trois · cinquante-trois · soixante-treize.</li>
<li>Tenue FS Express, logo visible. Souriez, c'est une bonne journée&nbsp;!</li>
</ul>
</body></html>"""

# Libellé court de chaque image à préparer, par source
A_PREPARER = {
    BANQUE: [(2, "Colis du jour empilés"), (3, "Le briefing du matin, dans la bonne humeur"),
             (8, "Les livreurs quittent l'agence avec leurs colis"), (9, "Un livreur récupère un colis")],
    TOURNER: [(1, "Arrivée en selfie devant l'agence"), (2, "Elle entre et pose son sac"),
              (7, "L'appel de confirmation au client"), (9, "La remise du colis à une cliente"),
              (10, "Le paiement"), (11, "La remise des autorisations"), (12, "« Et on recrute encore ! »"),
              (13, "Les comptes du soir"), (14, "Le face caméra final devant l'agence")],
    ECRAN: [(4, "Les notifications WhatsApp qui s'empilent"), (5, "3 messages de commande"),
            (6, "Une commande en gros plan"), (13, "La notification de reversement")],
}

def a_preparer(src):
    return "".join(f"<li><b>Plan {n}</b>&nbsp;: {txt}</li>" for n, txt in A_PREPARER[src])

def page_scenes():
    texte = "".join(f'<tr><td class="tm"><b>{h}</b></td><td class="tm">{t}</td><td>{mode(m)}</td><td>{x}</td></tr>' for h, t, m, x, _ in TEXTE)
    def lignes(plans):
        return "".join(
            f'<tr><td class="n">{n}</td><td class="tm"><b>{h}</b><br>{t}</td><td class="voix">{voix}</td><td>{vu}</td>'
            f'<td>{"".join(etiquette(x) for x in src)}</td><td class="ecran">{ecran}</td><td class="fx">{fx}</td></tr>'
            for n, h, t, voix, vu, src, ecran, fx in plans)
    tete = "<thead><tr><th>Plan</th><th>Heure · temps</th><th>Ce qu'on entend</th><th>Ce qu'on voit</th><th>Image</th><th>Texte à l'écran</th><th>Effet / son</th></tr></thead>"
    tournage = "".join(f"<li><b>{h}</b>&nbsp;: {x}</li>" for h, x in TOURNAGE)
    css = CSS + """
@page{size:A4 landscape;margin:10mm 12mm}
table{width:100%;border-collapse:collapse;font-size:8.6pt}
th{background:var(--bleu-nuit);color:#fff;text-align:left;padding:5px 6px;font-weight:600}
td{padding:4px 6px;border-bottom:1px solid #DCEEF7;vertical-align:top}
tr{break-inside:avoid}
tbody tr:nth-child(even) td{background:#F6FBFE}
td.n{font-family:Archivo,sans-serif;font-weight:900;font-size:14pt;color:var(--rouge);text-align:center;width:32px}
td.tm{white-space:nowrap;width:58px}
td.voix{font-weight:600;width:22%}
td.ecran{font-family:Archivo,sans-serif;font-weight:700;color:var(--rouge);width:14%}
td.fx{color:var(--gris);width:12%}
h2{font-size:14pt;margin:10px 0 5px}
.texte td{font-size:9.5pt}
.break{break-before:page}
.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;font-size:8.8pt;margin-top:4px}
.cols h3{font-size:10.5pt;margin-bottom:4px;color:var(--bleu)}
.cols li{margin-left:14px}
.check li{list-style:none;margin-left:0}
.check li:before{content:"☐  ";color:var(--rouge)}
.confirm{background:var(--rouge-pale);border-left:5px solid var(--rouge);border-radius:8px;padding:7px 12px;font-size:9pt;margin-top:10px}
"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>A day in my life – texte et scènes</title><style>{css}</style></head><body>
{entete("Une journée chez FS Express · texte et scènes", "Format « a day in my life » · 45 à 50 s · vertical 9:16 · 14 plans · l'heure de la journée s'affiche à chaque étape")}
<div class="intro"><b>L'idée&nbsp;:</b> on suit une employée de FS Express de 7h30 à 18h. En la regardant travailler, on comprend ce qu'on fait, pour qui, et <b>comment une commande va du WhatsApp du vendeur jusqu'à son argent</b>. Ambiance&nbsp;: une équipe qui bosse dans la bonne humeur. <b>Un seul appel à l'action&nbsp;:</b> WhatsApp {NUMERO}.</div>
<h2>Le parcours d'une commande, que la journée fait comprendre</h2>
{FLUX}
<h2>Le texte</h2>
<table class="texte"><thead><tr><th>Heure</th><th>Temps</th><th>Mode</th><th>Texte à dire</th></tr></thead><tbody>{texte}</tbody></table>

<h2 class="break">Les scènes · le matin (plans 1 à 7)</h2>
<table>{tete}<tbody>{lignes(SCENES[:7])}</tbody></table>
<h2 class="break">Les scènes · de 9h30 au soir (plans 8 à 14)</h2>
<table>{tete}<tbody>{lignes(SCENES[7:])}</tbody></table>

<h2 class="break">Le jour du tournage</h2>
<div class="cols"><div><h3>Dans l'ordre de la journée</h3><ul>{tournage}</ul></div>
<div><h3>Au montage (CapCut suffit)</h3><ul>
<li>L'heure s'affiche en haut à gauche à chaque nouvelle étape (7h30, 8h00…).</li>
<li>Coupes rapides, 2 à 4 s par plan, sur le rythme de la musique.</li>
<li>Sous-titres en gros, mots soulignés en rouge.</li>
<li>Garder les vrais sons de l'agence (rires, motos) sous la musique.</li>
<li>Couleurs&nbsp;: bleu #1690C1, rouge #93241E, blanc. Ni orange, ni jaune.</li>
<li>Logo toujours sur fond blanc, jamais déformé.</li>
</ul></div>
<div><h3>Trois versions avec les mêmes images</h3><ul>
<li><b>Complète (45–50 s)</b>&nbsp;: plans 1 à 14.</li>
<li><b>Clients (35 s)</b>&nbsp;: plans 1 à 10, 13, 14.</li>
<li><b>Livreurs (20 s)</b>&nbsp;: plans 3, 8, 11, 12, 14. Fin&nbsp;: « Écrivez LIVREUR sur WhatsApp ».</li>
<li>Sous la vidéo (VSL)&nbsp;: bouton WhatsApp bleu « Clients », rouge « Livreurs ».</li>
</ul></div></div>
<h2>Ce qu'il faut préparer</h2>
<div class="cols"><div><h3>{etiquette(BANQUE)} (déjà là)</h3><ul>{a_preparer(BANQUE)}</ul></div>
<div><h3>{etiquette(TOURNER)}</h3><ul>{a_preparer(TOURNER)}</ul></div>
<div><h3>{etiquette(ECRAN)} (numéros floutés)</h3><ul>{a_preparer(ECRAN)}</ul></div></div>
<div class="confirm"><b>À confirmer avant le tournage&nbsp;:</b> le prénom et le poste de l'employée&nbsp;; le délai réel de reversement (le texte dit «&nbsp;vite&nbsp;», comme le motion design)&nbsp;; ce que couvrent les autorisations des livreurs&nbsp;; le tarif «&nbsp;dès 1&nbsp;000 FCFA&nbsp;» à annoncer publiquement&nbsp;; l'accord écrit de toute personne filmée.</div>
</body></html>"""

(ICI / "texte-employee.html").write_text(page_employee(), encoding="utf-8")
(ICI / "texte-et-scenes.html").write_text(page_scenes(), encoding="utf-8")
print("ok")
