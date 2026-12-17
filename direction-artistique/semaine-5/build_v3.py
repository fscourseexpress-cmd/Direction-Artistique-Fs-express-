# Page du content planning (semaine 5) : python3 build.py écrit site/index.html à partir de planning.json.
import json, os
from html import escape as e
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'planning.json')))
C, PIL, PF, JOURS, QUI = P['contenus'], P['piliers'], P['plateformes'], P['jours'], P['qui']
WA = P['wa']
PFC = {'tt': '#0b1c26', 'ig': '#93241E', 'fb': '#0A3D57'}
QUIC = {'moi': 'Claude', 'toi': 'Équipe', 'mix': 'Mix'}


def br(t):
    return e(t).replace('\n', '<br>')


n_pub = Counter(p for c in C for p, *_ in c['decl'])
n_qui = Counter(c['qui'] for c in C)
n_pil = Counter(c['pil'] for c in C)

# ---------- grille de la semaine (l'image du haut)
grid = ''.join(f'<div class="gh"><b>{e(j["n"].split()[0][:3])}</b> {e(j["n"].split()[1])}<small>{e(j["fil"])}</small></div>' for j in JOURS)
cols = []
for d in range(7):
    cells = ''.join(
        f'<a class="gc{" lt" if c["pil"] == "exp" else ""}" href="#{c["id"]}" style="--c:{PIL[c["pil"]]["couleur"]}"><b>{e(c["id"])}</b><i>{e(c["titre"])}</i>'
        f'<span>{"".join(f"<em>{dict(tt='TikTok', ig='Insta', fb='FB')[p]}</em>" for p, *_ in c["decl"])}<u>{QUIC[c["qui"]]}</u>{"<s>Large</s>" if c["portee"] == "Large" else ""}</span></a>'
        for c in C if c['d'] == d)
    cols.append(f'<div class="gcol" data-n="{e(JOURS[d]["n"])}">{cells}</div>')
legend = ''.join(f'<span><em style="background:{"#FBFBF8" if k == "exp" else v["couleur"]}"></em>{e(v["nom"])} · {n_pil[k]}</span>' for k, v in PIL.items())

# ---------- répartition
bars = ''.join(
    f'<div class="bar"><div class="bl"><b>{e(v["nom"])}</b><span>{n_pil[k]} contenus · un par jour</span></div>'
    f'<div class="bt"><div style="width:{100 * n_pil[k] / max(n_pil.values()):.0f}%;background:{v["couleur"]}"></div></div><p>{e(v["role"])}</p></div>'
    for k, v in PIL.items())

# ---------- plateformes
pfcards = ''.join(
    f'<div class="pfc" style="--c:{PFC[k]}"><h3>{e(v["nom"])} <small>{n_pub[k]} publications</small></h3><p class="but">{e(v["but"])}</p>'
    f'<dl><dt>Formats</dt><dd>{e(v["formats"])}</dd><dt>Règle</dt><dd>{e(v["regle"])}</dd><dt>On mesure</dt><dd>{e(v["kpi"])}</dd></dl></div>'
    for k, v in PF.items())

# ---------- entonnoir
fun = []
for i, et in enumerate(P['etapes']):
    ids = [c for c in C if c['et'] == et]
    plats = sorted({PF[p]['nom'] for c in ids for p, *_ in c['decl']})
    fun.append(f'<div class="fs" style="--w:{100 - i * 9}%"><div><b>{e(et)}</b><span>{len(ids)} contenus · {", ".join(plats)}</span></div>'
               f'<p>{" ".join(f"<a href=#{c["id"]}>{c["id"]}</a>" for c in ids)}</p></div>')
funnel = ''.join(fun)

# ---------- 11 éléments à mettre en avant → contenus
ELEM = ['L’histoire de l’entreprise', 'La vision et les valeurs', 'Les produits et services', 'Les bénéfices pour les clients', 'Les collaborateurs',
        'Les méthodes de travail', 'Les réalisations', 'Les témoignages clients', 'Les éléments différenciants', 'Les actualités et projets', 'Les engagements']
OBJ = ['Créer un attachement', 'Construire une identité', 'Présenter les solutions', 'Donner envie d’acheter', 'Humaniser l’entreprise', 'Démontrer le professionnalisme',
       'Prouver le savoir-faire', 'Rassurer', 'Se distinguer de la concurrence', 'Montrer le dynamisme', 'Renforcer la confiance']
elrows = ''.join(f'<tr><td>{e(el)}</td><td>{e(o)}</td><td>{" ".join(f"<a href=#{c["id"]}>{c["id"]}</a>" for c in C if el in c["el"]) or "<span class=soft>Janvier</span>"}</td></tr>'
                 for el, o in zip(ELEM, OBJ))

# ---------- doc branding B2B (Keller) appliqué
KELLER = [
    ('Toute l’équipe porte la marque', 'Les livreurs sont les visages de la semaine : storytime, sketchs, POV, vœux, « 3 phrases » (LU-1, LU-3, JE-1, VE-1, VE-2). Même tenue, même phrase au client : « je vous appelle avant d’arriver ».'),
    ('Une marque mère claire', 'Une seule signature, FS Express, et des séries reconnaissables : « La livraison qui a chauffé », « Les clients de Yaoundé », « Devine le quartier », « Paroles de livreur ».'),
    ('Cadrer la valeur', 'Les contenus précis montrent ce qu’une bonne livraison évite : le client introuvable, la discussion à la porte, l’argent qui ne rentre pas (MA-2, JE-2, SA-2, DI-1).'),
    ('Des associations au-delà du service', 'La relation (on appelle avant d’arriver), la connaissance de la ville (MA-1), le soin des colis (DI-3) : ce qui fait dire « ils sont sérieux » sans qu’on le dise.'),
    ('Des émotions', 'Le rire (les sketchs), le suspense (le storytime), la tendresse (la dernière course du 24, les vœux). On se souvient d’une émotion, pas d’une affiche.'),
    ('Segmenter finement', 'Cette semaine, on ouvre large pour se faire connaître ; les contenus précis parlent aux vendeurs. Les restaurateurs et les futurs livreurs auront leurs contenus dédiés en janvier.'),
    ('Vidéo et réseaux sociaux', 'La vidéo devient le format principal : 16 vidéos TikTok, reprises en Reels et en vidéos Facebook.'),
]
keller = ''.join(f'<div class="kc"><b>{e(t)}</b><p>{e(p)}</p></div>' for t, p in KELLER)

# ---------- fiches
def fiche(c):
    pil = PIL[c['pil']]
    decl = ''.join(f'<li><em class="p{p}">{e(PF[p]["nom"])}</em><b>{e(t)}</b><span>{e(f)}</span></li>' for p, t, f in c['decl'])
    parts = []
    if c.get('slides'):
        parts.append('<h4>Slides</h4><ol class="sl">' + ''.join(f'<li><span>Slide {i + 1}</span>{e(s)}</li>' for i, s in enumerate(c['slides'])) + '</ol>')
    if c.get('brief'):
        parts.append('<h4>À tourner ou photographier</h4><ul>' + ''.join(f'<li>{e(s)}</li>' for s in c['brief']) + '</ul>')
    if c.get('photos'):
        parts.append('<h4>Photos à prendre</h4><ul>' + ''.join(f'<li>{e(s)}</li>' for s in c['photos']) + '</ul>')
    if c.get('texte_ecran'):
        parts.append(f'<h4>Texte à l’écran</h4><p>{e(c["texte_ecran"])}</p>')
    val = ('<div class="val"><b>À valider</b><ul>' + ''.join(f'<li>{e(v)}</li>' for v in c['valider']) + '</ul></div>') if c['valider'] else ''
    plats = ' '.join(p for p, *_ in c['decl'])
    return f'''<details class="f" id="{c["id"]}" data-pil="{c["pil"]}" data-qui="{c["qui"]}" data-pf="{plats}" data-portee="{c["portee"]}">
<summary><span class="fid" style="background:{pil["couleur"]}">{e(c["id"])}</span><span class="ft"><b>{e(c["titre"])}</b><small>{"<s class=lg>Large public</s> " if c["portee"] == "Large" else ""}{e(pil["nom"])} · {e(c["et"])} · {e(c["cible"])}{(" · série « " + e(c["serie"]) + " »") if c["serie"] else ""}</small></span><span class="fq q{c["qui"]}">{QUIC[c["qui"]]}</span></summary>
<div class="fb2">
<div class="fl">
<div class="why"><div><b>Pourquoi ce contenu</b><p>{e(c["pourquoi"])}</p></div><div><b>Ce qu’il doit inspirer</b><p>{e(c["inspirer"])}</p></div></div>
<p class="hk">{e(c["hook"])}</p>
<p>{e(c["idee"])}</p>
{f'<p class="tr"><b>Tendance</b> {e(c["tendance"])}</p>' if c["tendance"] else ''}
<h4>Où et quand</h4><ul class="decl">{decl}</ul>
{''.join(parts)}
</div>
<div class="fr">
<div class="cap"><div class="caph"><h4>Légende</h4><button class="btn cp" type="button">Copier</button></div><p class="capt">{br(c["legende"])}</p>
{f'<p class="lp"><b>Par plateforme</b> {e(c["leg_plat"])}</p>' if c["leg_plat"] else ''}</div>
<dl class="meta"><dt>Qui fait quoi</dt><dd>{e(QUI[c["qui"]])}</dd><dt>Appel à l’action</dt><dd>{e(c["cta"])}</dd><dt>On mesure</dt><dd>{e(c["kpi"])}</dd>
<dt>StoryBrand</dt><dd>{e(c["sb"])}</dd><dt>Élément mis en avant</dt><dd>{e(c["el"])}</dd><dt>Recyclage</dt><dd>{e(c["recycle"])}</dd></dl>
{val}
</div></div></details>'''


days = ''
for d, j in enumerate(JOURS):
    days += (f'<section class="day" data-d="{d}"><div class="dayh"><h3>{e(j["n"])} décembre</h3><span class="fil">{e(j["fil"])}</span></div>'
             f'<p class="soft">{e(j["idee"])}</p>' + ''.join(fiche(c) for c in C if c['d'] == d) + '</section>')

# ---------- stories
st = ''.join(f'<tr><td><b>{e(JOURS[s["d"]]["n"])}</b></td><td>{e(s["matin"])}</td><td>{e(s["midi"])}</td><td>{e(s["soir"])}</td></tr>' for s in P['stories'])

# ---------- besoins : tournage par jour + points à valider
shoot = ''
for d, j in enumerate(JOURS):
    items = [(c, b) for c in C if c['d'] == d and c['qui'] in ('toi', 'mix') for b in c.get('brief', [])]
    if items:
        shoot += f'<div class="sh"><h4>{e(j["n"])}</h4><ul>' + ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(b)}</li>' for c, b in items) + '</ul></div>'
whyrows = ''.join(f'<tr><td><a href="#{c["id"]}">{c["id"]}</a></td><td><b>{e(c["titre"])}</b><br><small class="soft">{e(PIL[c["pil"]]["nom"])} · {e(c["portee"])}</small></td><td>{e(c["pourquoi"])}</td><td>{e(c["inspirer"])}</td></tr>' for c in C)
photos = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(p)}</li>' for c in C for p in c.get('photos', []))
vals = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(v)}</li>' for c in C for v in c['valider'])
moi = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(c["titre"])}</li>' for c in C if c['qui'] == 'moi')
mix = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(c["titre"])}</li>' for c in C if c['qui'] == 'mix')

NB = {'edu': 'éducatifs', 'exp': 'd’expertise', 'hum': 'humains', 'pre': 'de preuve sociale', 'pro': 'commerciaux'}
repart = ', '.join(f"{n_pil[k]} {NB[k]} ({round(100 * n_pil[k] / len(C))} %)" for k in PIL)
st1 = next(c for c in C if c['id'] == 'LU-3')
storyrules = ''.join(f'<li>{e(r)}</li>' for r in st1['valider'])

html = open(os.path.join(HERE, 'template.html')).read()
for k, v in dict(GRID=grid, COLS=''.join(cols), LEGEND=legend, BARS=bars, PFCARDS=pfcards, FUNNEL=funnel, ELROWS=elrows, KELLER=keller, DAYS=days, STORIES=st,
                 SHOOT=shoot, VALS=vals, MOI=moi, MIX=mix, N=str(len(C)), NPUB=str(sum(n_pub.values())), NTT=str(n_pub['tt']), NIG=str(n_pub['ig']), NFB=str(n_pub['fb']),
                 WHYROWS=whyrows, PHOTOS=photos, NLARGE=str(sum(c['portee'] == 'Large' for c in C)), NVID=str(n_pub['tt']), REPART=repart, STORYRULES=storyrules, NMOI=str(n_qui['moi']), NMIX=str(n_qui['mix']), NTOI=str(n_qui['toi']), WA=WA).items():
    html = html.replace('{{' + k + '}}', v)
os.makedirs(os.path.join(HERE, 'site'), exist_ok=True)
open(os.path.join(HERE, 'site', 'index.html'), 'w').write(html)
assert '{{' not in html, html[html.index('{{'):html.index('{{') + 40]
print('site/index.html', len(html) // 1024, 'Ko')
