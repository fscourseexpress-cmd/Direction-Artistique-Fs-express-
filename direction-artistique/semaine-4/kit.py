# Kit Noël du vendeur : PDF A4 de 6 pages, l'appel de transition StoryBrand de la semaine.
# python3 kit.py  puis  node kit-pdf.js  → kit/Kit-Noel-du-vendeur-FS-Express.pdf
import os
from lib import fr, ic, ICONS, SYMS, B, R, N, C, L, S

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = '../../semaine-1/assets/logo.jpg'


def page(n, kick, title, inner, bg=C, fg=N):
    return f'''<section class="pg" style="background:{bg};color:{fg}">
<header><img src="{LOGO}" class="logo"><div class="kp">KIT NOËL DU VENDEUR · P.{n}</div></header>
<div class="kick">{kick}</div><h1>{fr(title)}</h1>{inner}
<footer><span>FS Express · Livraison à Yaoundé</span><span class="wa">{ic('whatsapp', 22, C)} 6 42 35 08 74</span></footer></section>'''


cover = f'''<section class="pg cover">
<header><img src="{LOGO}" class="logo"><div class="kp" style="color:{S}">GRATUIT · DÉCEMBRE 2026</div></header>
<div class="ghostk">NOËL</div>
<div class="kick" style="color:{S}">Pour les vendeurs en ligne de Yaoundé</div>
<h1 class="big">Le Kit Noël<br><span class="hl">du vendeur</span></h1>
<p class="lead">{fr("Tout ce qu’il faut pour finir décembre sans courir : quand arrêter les commandes, quoi dire à tes clients, comment préparer tes colis et décrire une adresse qu’un livreur trouve du premier coup.")}</p>
<ol class="toc">
<li><b>2</b>{fr("Le calendrier des derniers jours")}</li>
<li><b>3</b>{fr("5 messages clients prêts à copier")}</li>
<li><b>4</b>{fr("La checklist du colis parfait")}</li>
<li><b>5</b>{fr("Les repères d’adresse qui marchent")}</li>
<li><b>6</b>{fr("La règle de la date limite")}</li>
</ol>
<footer><span>FS Express · Livraison à Yaoundé</span><span class="wa">{ic('whatsapp', 22, C)} 6 42 35 08 74</span></footer></section>'''

cal = [('Lun 14 → ven 18', 'Annonce ta date limite de commande', 'Statuts, liste de diffusion, épinglé en haut de ta page. Répète-la chaque jour.'),
       ('Sam 19 → dim 20', 'Fais ton stock et relance', 'Note ce qu’il te reste. Relance les clients qui ont demandé un prix sans commander.'),
       ('Lun 21', 'Confirme toutes tes commandes', 'Un message à chaque client : article, montant, quartier, repère, numéro qui répond.'),
       ('Mar 22', 'Envoie tes derniers colis', 'Prépare la veille, regroupe par quartier, transmets la liste complète d’un coup.'),
       ('Mer 23', 'Relance et clôture', 'Annonce la fin des commandes de Noël. Les nouvelles demandes passent après le 25.'),
       ('Jeu 24', 'Ferme à l’heure. Fête.', 'Ta date limite est passée : tu n’as plus rien à promettre. Profite de ta soirée.')]
cal_html = '<div class="cal">' + ''.join(
    f'<div class="cr"><div class="cd" style="background:{(B, B, N, N, R, R)[i]}">{fr(d)}</div><div><h3>{fr(t)}</h3><p>{fr(x)}</p></div><div class="box"></div></div>'
    for i, (d, t, x) in enumerate(cal)) + '</div>' + \
    f'<p class="note">{fr("Adapte ces jours à tes propres délais et à ceux de ton livreur : demande-lui jusqu’à quand il peut garantir une livraison avant le 24.")}</p>'

msgs = [('Annoncer la date limite', 'Commandes de Noël : dernier délai le [date] à [heure] pour être livré(e) avant le 24. Après, on ne peut plus garantir. Réservez dès maintenant !'),
        ('Confirmer une commande', 'Bonjour [prénom] ! Je confirme votre commande : [article], [montant] F, livrée à [quartier], [repère]. Le livreur vous appellera avant d’arriver, gardez votre téléphone près de vous.'),
        ('Répondre « Livrez-moi ce soir »', 'Ce soir c’est complet, mais demain [heure] c’est sûr. Je vous le réserve ?'),
        ('Répondre « Je commande le 24 à 18 h »', 'Les commandes de Noël sont closes, mais je peux vous livrer le 26 au matin. Je vous le garde ?'),
        ('Remercier après la livraison', 'Merci pour votre confiance ! Votre colis est bien arrivé ? Une photo de vous avec nous ferait notre bonheur. Joyeux Noël !')]
msg_html = '<div class="msgs">' + ''.join(
    f'<div class="m"><div class="mn">{i + 1}</div><div><h3>{fr(t)}</h3><div class="bub">{fr(x)}</div></div></div>' for i, (t, x) in enumerate(msgs)) + '</div>' + \
    f'<p class="note">{fr("Copie, remplace ce qui est entre crochets, envoie. Garde-les dans tes réponses rapides WhatsApp Business.")}</p>'

chk = [('Article vérifié', 'Bonne taille, bonne couleur, rien d’abîmé.'), ('Sachet fermé et emballage solide', 'Un colis qui s’ouvre en route, c’est un client perdu.'),
       ('Étiquette complète', 'Nom du client, quartier, repère, numéro, montant à encaisser.'), ('Montant exact écrit sur le colis', 'Pas de discussion à la porte.'),
       ('Client prévenu', '« Un livreur va vous appeler aujourd’hui. »'), ('Numéro qui répond', 'Le livreur appelle avant d’arriver : le client doit décrocher.'),
       ('Colis prêt avant le passage du livreur', 'Il récupère et repart tout de suite.'), ('Petit mot de merci', 'Il fait revenir le client.')]
chk_html = '<div class="chk">' + ''.join(f'<div class="ci"><div class="box"></div><div><h3>{fr(t)}</h3><p>{fr(x)}</p></div></div>' for t, x in chk) + '</div>' + \
    f'''<div class="label"><div class="lt">MODÈLE D’ÉTIQUETTE</div>
<div class="lr"><span>Client</span><i></i></div><div class="lr"><span>Quartier</span><i></i></div><div class="lr"><span>Repère</span><i></i></div>
<div class="lr"><span>Téléphone</span><i></i></div><div class="lr"><span>À encaisser</span><i></i></div></div>'''

rep_ok = [('cross', 'Pharmacie', '« En face de la pharmacie du carrefour »'), ('school', 'École', '« Derrière l’école publique »'),
          ('fuel', 'Station', '« 50 m après la station »'), ('pin', 'Carrefour nommé', '« Carrefour Biscuiterie, côté boulangerie »'),
          ('users', 'Église ou mosquée', '« La rue de l’église, 3e maison »'), ('store', 'Boutique avec enseigne', '« À côté de la quincaillerie »')]
rep_html = '<div class="rep">' + ''.join(f'<div class="ri">{ic(i, 44, B)}<div><h3>{fr(t)}</h3><p>{fr(x)}</p></div></div>' for i, t, x in rep_ok) + '</div>' + \
    f'''<div class="bad"><h3>{fr("Et ceux qui ne marchent pas")}</h3><p>{fr("« Le portail noir » · « Le manguier » · « Derrière chez Paul » · « Vers le marché »")}</p></div>
<div class="bub big">{fr("Message à envoyer à ton client : « Pour que le livreur vous trouve vite, quel repère près de chez vous ? Pharmacie, école, station… »")}</div>'''

rule_html = f'''<div class="rule"><div class="rs">{fr("Date limite = le 24 − ton temps de livraison − deux jours de marge")}</div></div>
<div class="why">
<div><h3>{fr("Tu protèges ton stock")}</h3><p>{fr("Tu sais ce que tu peux encore vendre, et tu ne promets pas un article que tu n’as plus.")}</p></div>
<div><h3>{fr("Tu protèges ton temps")}</h3><p>{fr("Fini le « Je peux encore commander ? » le 24 à 17 h. Ta règle répond à ta place.")}</p></div>
<div><h3>{fr("Tu protèges ta parole")}</h3><p>{fr("Un client livré à l’heure revient. Un client déçu le 24 ne revient pas.")}</p></div></div>
<div class="cta"><div class="ck">{fr("Et pour tes livraisons ?")}</div>
<div class="ct">{fr("Tu vends. On livre.")}</div>
<p>{fr("Envoie-nous tes commandes sur WhatsApp : on récupère tes colis, on livre tes clients à Yaoundé et on encaisse pour toi.")}</p>
<div class="pill">{ic('whatsapp', 30, C)} {fr("Ta première livraison sur WhatsApp : 6 42 35 08 74")}</div></div>'''

pages = [cover,
         page(2, 'Semaine du 14 au 24 décembre', 'Le calendrier des derniers jours', cal_html),
         page(3, 'Copie, colle, envoie', '5 messages clients prêts à copier', msg_html),
         page(4, 'Avant chaque envoi', 'La checklist du colis parfait', chk_html),
         page(5, 'Pour que le livreur trouve du premier coup', 'Les repères d’adresse qui marchent', rep_html),
         page(6, 'La règle d’or de décembre', 'La règle de la date limite', rule_html)]

CSS = f'''
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;padding:20mm 18mm 26mm;page-break-after:always}}
header{{display:flex;justify-content:space-between;align-items:center;margin-bottom:14mm}}
.logo{{height:16mm;border-radius:3mm;box-shadow:0 2mm 5mm rgba(10,61,87,.18)}}
.kp{{font:800 9pt Inter;letter-spacing:.18em;color:{R}}}
.kick{{font:800 9.5pt Inter;letter-spacing:.2em;text-transform:uppercase;color:{B};margin-bottom:3mm}}
h1{{font:900 30pt/1.02 Archivo;letter-spacing:-.03em;margin-bottom:9mm}}
h3{{font:800 12.5pt/1.2 Archivo;letter-spacing:-.01em}}
p{{font:500 10.5pt/1.45 Inter}}
footer{{position:absolute;left:18mm;right:18mm;bottom:10mm;display:flex;justify-content:space-between;align-items:center;font:600 9pt Inter;opacity:.9}}
.wa{{display:flex;align-items:center;gap:2mm;background:{R};color:{C};padding:2mm 4mm;border-radius:20mm;font:800 10pt Inter}}
.cover{{background:radial-gradient(130mm 110mm at 70% 30%,{B} 0%,transparent 70%),{N};color:{C}}}
.cover .big{{font-size:52pt;margin-top:24mm}}
.hl{{background:{R};padding:0 3mm;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.lead{{font-size:13pt;max-width:150mm;margin-bottom:12mm;color:#dfeef6}}
.toc{{list-style:none;display:grid;gap:3.4mm}}
.toc li{{display:flex;align-items:center;gap:5mm;font:800 14pt Archivo;background:rgba(251,251,248,.08);border:1px solid rgba(251,251,248,.2);border-radius:4mm;padding:3.5mm 5mm}}
.toc b{{width:10mm;height:10mm;border-radius:50%;background:{R};display:flex;align-items:center;justify-content:center;font:900 12pt Archivo}}
.ghostk{{position:absolute;right:-10mm;bottom:20mm;font:900 120pt Archivo;color:transparent;-webkit-text-stroke:1.5px rgba(251,251,248,.14)}}
.cal{{display:grid;gap:4mm}}
.cr{{display:grid;grid-template-columns:42mm 1fr 8mm;gap:5mm;align-items:center;background:#fff;border-radius:4mm;padding:4mm;box-shadow:0 2mm 0 {N}22,0 4mm 10mm rgba(10,61,87,.08)}}
.cd{{color:{C};font:900 12.5pt/1.1 Archivo;border-radius:3mm;padding:4mm 3mm;text-align:center}}
.cr p,.ci p,.ri p{{color:#3f5f70;margin-top:1mm}}
.box{{width:7mm;height:7mm;border:2px solid {B};border-radius:1.5mm}}
.note{{margin-top:7mm;padding:4mm 5mm;border-left:3px solid {R};background:{L};font-weight:600}}
.msgs{{display:grid;gap:4.5mm}}
.m{{display:grid;grid-template-columns:10mm 1fr;gap:4mm;align-items:start}}
.mn{{width:10mm;height:10mm;border-radius:50%;background:{R};color:{C};font:900 13pt Archivo;display:flex;align-items:center;justify-content:center}}
.m h3{{margin-bottom:2mm}}
.bub{{background:{B};color:{C};font:600 10.5pt/1.45 Inter;padding:3.5mm 5mm;border-radius:4mm 4mm 4mm 1mm;box-shadow:0 2mm 0 {N}}}
.bub.big{{margin-top:6mm}}
.chk{{display:grid;grid-template-columns:1fr 1fr;gap:4mm}}
.ci{{display:grid;grid-template-columns:8mm 1fr;gap:3mm;background:#fff;border-radius:4mm;padding:4mm;box-shadow:0 2mm 0 {N}22}}
.label{{margin-top:8mm;border:2px dashed {N};border-radius:4mm;padding:5mm 6mm;background:#fff;transform:rotate(-1deg)}}
.lt{{font:900 10pt Inter;letter-spacing:.18em;color:{R};margin-bottom:3mm}}
.lr{{display:flex;gap:4mm;align-items:flex-end;margin:2.6mm 0;font:700 10pt Inter;color:{N}}}
.lr span{{width:28mm}}.lr i{{flex:1;border-bottom:1.5px solid #9fb6c3;height:5mm}}
.rep{{display:grid;grid-template-columns:1fr 1fr;gap:4mm}}
.ri{{display:grid;grid-template-columns:14mm 1fr;gap:3mm;align-items:center;background:#fff;border-radius:4mm;padding:4mm;box-shadow:0 2mm 0 {N}22}}
.bad{{margin-top:7mm;background:{R};color:{C};border-radius:4mm;padding:5mm 6mm}}
.bad p{{margin-top:1.5mm;text-decoration:line-through;text-decoration-thickness:1.5px}}
.rule{{background:{N};color:{C};border-radius:5mm;padding:8mm;box-shadow:0 3mm 0 {R}}}
.rs{{font:900 19pt/1.2 Archivo;text-align:center}}
.why{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm;margin:9mm 0}}
.why div{{background:#fff;border-radius:4mm;padding:5mm;box-shadow:0 2mm 0 {N}22}}
.why p{{color:#3f5f70;margin-top:2mm}}
.cta{{background:{B};color:{C};border-radius:5mm;padding:8mm}}
.ck{{font:800 9.5pt Inter;letter-spacing:.2em;text-transform:uppercase;opacity:.85}}
.ct{{font:900 26pt Archivo;margin:2mm 0 3mm}}
.pill{{display:inline-flex;align-items:center;gap:3mm;background:{R};padding:3.5mm 6mm;border-radius:20mm;font:800 12pt Inter;margin-top:5mm;white-space:nowrap}}
'''

html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Kit Noël du vendeur · FS Express</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Inter:wght@400;500;600;700;800;900&display=swap">
<style>{CSS}</style></head><body><div style="position:absolute;width:0;height:0;overflow:hidden">{ICONS}<svg>{SYMS}</svg></div>{''.join(pages)}</body></html>'''
os.makedirs(os.path.join(HERE, 'html'), exist_ok=True)
open(os.path.join(HERE, 'html', 'kit.html'), 'w').write(html)
print('ok')
