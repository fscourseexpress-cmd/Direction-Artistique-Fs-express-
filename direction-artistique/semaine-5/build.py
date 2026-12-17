# Page du content planning (semaine 5, version 4) : python3 build.py écrit site/index.html à partir de planning.json.
import json, os, shutil
from html import escape as e
from collections import Counter
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'planning.json')))
C, G, PIL_, PF, JOURS, QUI, WA = P['contenus'], P['groupes'], P['piliers'], P['plateformes'], P['jours'], P['qui'], P['wa']
QUIC = {'moi': 'Claude', 'toi': 'Équipe', 'mix': 'Mix'}
PFN = {'tt': 'TikTok', 'ig': 'Insta', 'fb': 'FB'}
SITE = os.path.join(HERE, 'site')
os.makedirs(os.path.join(SITE, 'img'), exist_ok=True)


def br(t):
    return e(t).replace('\n', '<br>')


# ---------- images : carrousels (JPEG allégés pour la page) et cartes de fin
CARS = {}
for c in C:
    if c['carrousel']:
        n = len([f for f in os.listdir(os.path.join(HERE, 'carrousels', 'png')) if f.startswith(c['carrousel'] + '-')])
        CARS[c['carrousel']] = n
        for i in range(1, n + 1):
            Image.open(os.path.join(HERE, 'carrousels', 'png', f'{c["carrousel"]}-{i}.png')).convert('RGB').resize((540, 675), Image.LANCZOS) \
                .save(os.path.join(SITE, 'img', f'{c["carrousel"]}-{i}.jpg'), quality=86)
for v in ('decouverte', 'nurturing', 'conversion'):
    Image.open(os.path.join(HERE, '..', 'strategie', 'fin-video', f'fin-{v}.png')).convert('RGB').resize((360, 640), Image.LANCZOS) \
        .save(os.path.join(SITE, 'img', f'fin-{v}.jpg'), quality=86)

n_pub = Counter(p for c in C for p, *_ in c['decl'])
n_et = Counter(c['et'] for c in C)
n_qui = Counter(c['qui'] for c in C)

# ---------- grille de la semaine, colorée par groupe
grid = ''.join(f'<div class="gh"><b>{e(j["n"].split()[0][:3])}</b> {e(j["n"].split()[1])}<small>{e(j["fil"])}</small></div>' for j in JOURS)
cols = []
for d in range(7):
    cells = ''.join(
        f'<a class="gc gcell{" lt" if c["et"] == "Nurturing" else ""}" href="#{c["id"]}" style="--c:{G[c["et"]]["couleur"]}"><b>{e(c["id"])}</b><i>{e(c["titre"])}</i>'
        f'<span>{"".join(f"<em>{PFN[p]}</em>" for p, *_ in c["decl"])}<u>{QUIC[c["qui"]]}</u></span></a>'
        for c in C if c['d'] == d)
    cols.append(f'<div class="gcol" data-n="{e(JOURS[d]["n"])}">{cells}</div>')
legend = ''.join(f'<span><em style="background:{"#FBFBF8" if k == "Nurturing" else v["couleur"]}"></em>{e(k)} · {n_et[k]}</span>' for k, v in G.items())

# ---------- inspirations
VDC = lambda v: '#1690C1' if v.startswith('Oui') else ('#0A3D57' if v.startswith('Plus') else '#93241E')
insp = ''.join(
    f'<article class="ins"><span class="vd" style="--c:{VDC(i["verdict"])}">{e(i["verdict"])}</span><h3>{e(i["nom"])}</h3>'
    f'<span class="who">{e(i["compte"])}{(" · " + e(i["stats"])) if i["stats"] else ""}</span>'
    f'<p><b>Pourquoi :</b> {e(i["pourquoi"])}</p><p><b>Version FS :</b> {e(i["fs"])}</p>'
    f'{"<p>" + " ".join(f"<a href=#{x}>Voir {x}</a>" for x in i["ids"]) + "</p>" if i["ids"] else ""}</article>'
    for i in P['inspi'])

# ---------- VSL
vsl = ''.join(
    f'<article class="ins"><span class="vd" style="--c:#0A3D57">{e(v["t"])}</span><h3>{e(v["b"])}</h3><p>« {e(v["txt"])} »</p>'
    f'{"<p><b>Cette semaine :</b> " + " ".join(f"<a href=#{x}>{x}</a>" for x in v["ids"]) + "</p>" if v["ids"] else ""}<p><b>Ensuite :</b> {e(v["suite"])}</p></article>'
    for v in P['vsl'])

fmts = '<div class="rules">' + ''.join(f'<div><b>{e(f)} · {sum(1 for c in C if c.get("fmt") == f)}</b><p>{e(t)}</p></div>' for f, t in P['formats']) + '</div>'

# ---------- groupes
gbars = ''.join(
    f'<div class="gb"><div><b>{e(k)}</b><span>{n_et[k]} contenus · {round(100 * n_et[k] / len(C))} % (cible {v["part"]} %)</span></div>'
    f'<div class="bt"><div style="width:{100 * n_et[k] / max(n_et.values()):.0f}%;background:{v["couleur"]}"></div></div><p>{e(v["role"])}</p></div>'
    for k, v in G.items())
ends = ''.join(f'<figure><img src="img/fin-{v}.jpg" alt="Carte de fin {k}" loading="lazy" width="360" height="640"><figcaption><b>{e(k)}</b> · {e(P["fin"][v])}</figcaption></figure>'
               for k, v in (('Découverte', 'decouverte'), ('Nurturing', 'nurturing'), ('Conversion', 'conversion')))

# ---------- carrousels
rules = ''.join(f'<div><b>{e(t)}</b><p>{e(p)}</p></div>' for t, p in P['carrousel_regles'])
cars = ''
for c in C:
    if c['carrousel']:
        imgs = ''.join(f'<img src="img/{c["carrousel"]}-{i}.jpg" alt="{e(c["titre"])}, slide {i}" loading="lazy" width="540" height="675">' for i in range(1, CARS[c['carrousel']] + 1))
        cars += f'<div class="car"><h3>{e(c["titre"])} <a href="#{c["id"]}">{c["id"]} · {e(c["decl"][0][1])}</a></h3><div class="strip">{imgs}</div></div>'


# ---------- fiches
def fiche(c):
    g = G[c['et']]
    decl = ''.join(f'<li><em class="p{p}">{e(PF[p]["nom"])}</em><b>{e(t)}</b><span>{e(f)}</span></li>' for p, t, f in c['decl'])
    parts = []
    if c['carrousel']:
        parts.append('<h4>Le carrousel</h4><div class="cimg">' + ''.join(f'<img src="img/{c["carrousel"]}-{i}.jpg" alt="Slide {i}" loading="lazy">' for i in range(1, CARS[c['carrousel']] + 1)) + '</div>')
    elif c['slides']:
        parts.append('<h4>Slides</h4><ol class="sl">' + ''.join(f'<li><span>Slide {i + 1}</span>{e(s)}</li>' for i, s in enumerate(c['slides'])) + '</ol>')
    if c['brief']:
        parts.append('<h4>À tourner</h4><ul>' + ''.join(f'<li>{e(s)}</li>' for s in c['brief']) + '</ul>')
    if c['texte_ecran']:
        parts.append(f'<h4>Texte à l’écran</h4><p>{e(c["texte_ecran"])}</p>')
    val = ('<div class="val"><b>À valider</b><ul>' + ''.join(f'<li>{e(v)}</li>' for v in c['valider']) + '</ul></div>') if c['valider'] else ''
    src = next((f'{i["nom"]} ({i["compte"]})' for i in P['inspi'] if i['k'] == c['inspi']), c['inspi'])
    plats = ' '.join(p for p, *_ in c['decl'])
    fin = f'<div class="fin"><b>Carte de fin {e(c["et"])}</b> {e(c["fin_txt"])} WhatsApp {WA}</div>' if any(p in ('tt',) or 'Reel' in f or 'Vidéo' in f or 'vidéo' in f for p, _, f in c['decl']) else ''
    return f'''<details class="f" id="{c["id"]}" data-et="{c["et"]}" data-qui="{c["qui"]}" data-pf="{plats}">
<summary><span class="fid" style="background:{g["couleur"]}">{e(c["id"])}</span><span class="ft"><b>{e(c["titre"])}</b><small>{e(c["et"])} · {e(PIL_[c["pil"]]["nom"])} · {e(c["el"])}{(" · série « " + e(c["serie"]) + " »") if c["serie"] else ""}{(" · format " + e(c["fmt"])) if c.get("fmt") else ""}</small></span><span class="fq q{c["qui"]}">{QUIC[c["qui"]]}</span></summary>
<div class="fb2">
<div class="fl">
<p class="tr"><b>Inspiration</b> {e(src)}</p>
<div class="why"><div><b>Pourquoi ce contenu</b><p>{e(c["pourquoi"])}</p></div><div><b>Ce qu’il doit inspirer</b><p>{e(c["inspirer"])}</p></div></div>
<p class="hk">{e(c["hook"])}</p>
<p>{e(c["idee"])}</p>
<h4>Où et quand</h4><ul class="decl">{decl}</ul>
{''.join(parts)}
</div>
<div class="fr">
<div class="cap"><div class="caph"><h4>Légende</h4><button class="btn cp" type="button">Copier</button></div><p class="capt">{br(c["legende"])}</p></div>
{fin}
<dl class="meta"><dt>Qui fait quoi</dt><dd>{e(QUI[c["qui"]])}</dd><dt>Appel à l’action</dt><dd>{e(c["cta"])}</dd><dt>On mesure</dt><dd>{e(c["kpi"])}</dd>
<dt>Élément de FS mis en avant</dt><dd>{e(c["el"])}</dd></dl>
{val}
</div></div></details>'''


days = ''
for d, j in enumerate(JOURS):
    days += (f'<section class="day" data-d="{d}"><div class="dayh"><h3>{e(j["n"])} décembre</h3><span class="fil">{e(j["fil"])}</span></div>'
             + ''.join(fiche(c) for c in C if c['d'] == d) + '</section>')

st = ''.join(f'<tr><td><b>{e(JOURS[s["d"]]["n"])}</b></td><td>{e(s["matin"])}</td><td>{e(s["midi"])}</td><td>{e(s["soir"])}</td></tr>' for s in P['stories'])
shoot = ''
for d, j in enumerate(JOURS):
    items = [(c, b) for c in C if c['d'] == d and c['qui'] in ('toi', 'mix') for b in c['brief'] if not b.startswith('Carte de fin')]
    if items:
        shoot += f'<div class="sh"><h4>{e(j["n"])}</h4><ul>' + ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(b)}</li>' for c, b in items) + '</ul></div>'
vals = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(v)}</li>' for c in C for v in c['valider'] if v not in P['story_regles'])
storyrules = ''.join(f'<li>{e(r)}</li>' for r in P['story_regles'])

html = open(os.path.join(HERE, 'template_head.part')).read() + open(os.path.join(HERE, 'template_body.part')).read()
for k, v in dict(FMTS=fmts, VSL=vsl, GRID=grid, COLS=''.join(cols), LEGEND=legend, INSP=insp, GBARS=gbars, ENDS=ends, RULES=rules, CARS=cars, DAYS=days, STORIES=st, SHOOT=shoot, VALS=vals,
                 STORYRULES=storyrules, N=str(len(C)), NDEC=str(n_et['Découverte']), NNUR=str(n_et['Nurturing']), NCON=str(n_et['Conversion']),
                 NPUB=str(sum(n_pub.values())), NTT=str(n_pub['tt']), NIG=str(n_pub['ig']), NFB=str(n_pub['fb']),
                 NMOI=str(n_qui['moi']), NMIX=str(n_qui['mix']), NTOI=str(n_qui['toi']), WA=WA).items():
    html = html.replace('{{' + k + '}}', v)
assert '{{' not in html, html[html.index('{{'):html.index('{{') + 40]
open(os.path.join(SITE, 'index.html'), 'w').write(html)
print('site/index.html', len(html) // 1024, 'Ko,', len(os.listdir(os.path.join(SITE, 'img'))), 'images')
