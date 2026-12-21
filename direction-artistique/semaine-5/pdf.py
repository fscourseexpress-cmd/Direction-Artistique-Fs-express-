# PDF du content planning (semaine 5) : python3 pdf.py écrit pdf/planning.html, puis node pdf.js l'imprime en PDF A4.
import json, os
from html import escape as e
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'planning.json')))
C, G, PF, J, QUI, WA = P['contenus'], P['groupes'], P['plateformes'], P['jours'], P['qui'], P['wa']
OUT = os.path.join(HERE, 'pdf')
os.makedirs(OUT, exist_ok=True)
QUIC = {'moi': 'Claude', 'toi': 'Équipe', 'mix': 'Mix'}
n_pub = Counter(p for c in C for p, *_ in c['decl'])
n_et = Counter(c['et'] for c in C)


def br(t):
    return e(t).replace('\n', '<br>')


def badge(c):
    return f'<span class="id" style="background:{G[c["et"]]["couleur"]}">{e(c["id"])}</span>'


# ---------- tableau de la semaine
rows = ''
for d, j in enumerate(J):
    cs = [c for c in C if c['d'] == d]
    for i, c in enumerate(cs):
        pl = ' · '.join(f'{PF[p]["nom"]} {t.split(" ", 1)[1] if t.startswith(j["n"][:3]) else t}' for p, t, _ in c['decl'])
        day = f'<td rowspan="{len(cs)}" class="day"><b>{e(j["n"])}</b><small>{e(j["fil"])}</small></td>' if i == 0 else ''
        rows += (f'<tr>{day}<td>{badge(c)}</td><td><b>{e(c["titre"])}</b><small>{e(c["fmt"] or c["el"])}</small></td>'
                 f'<td><span class="g" style="--c:{G[c["et"]]["couleur"]}">{e(c["et"])}</span></td><td class="pl">{e(pl)}</td><td>{QUIC[c["qui"]]}</td></tr>')

# ---------- fiches
fiches = ''
for c in C:
    decl = ''.join(f'<li><b>{e(PF[p]["nom"])}</b> {e(t)} · {e(f)}</li>' for p, t, f in c['decl'])
    extra = ''
    if c['carrousel']:
        n = len([f for f in os.listdir(os.path.join(HERE, 'site', 'img')) if f.startswith(c['carrousel'] + '-')])
        extra += '<h4>Le carrousel (prêt)</h4><div class="strip">' + ''.join(f'<img src="../site/img/{c["carrousel"]}-{i}.jpg">' for i in range(1, n + 1)) + '</div>'
    elif c['slides']:
        extra += '<h4>Slides</h4><ol>' + ''.join(f'<li>{e(s)}</li>' for s in c['slides']) + '</ol>'
    if c['brief']:
        extra += '<h4>À tourner</h4><ul>' + ''.join(f'<li>{e(b)}</li>' for b in c['brief']) + '</ul>'
    if c['texte_ecran']:
        extra += f'<h4>Texte à l’écran</h4><p>{e(c["texte_ecran"])}</p>'
    val = ('<div class="val"><b>À valider</b><ul>' + ''.join(f'<li>{e(v)}</li>' for v in c['valider']) + '</ul></div>') if c['valider'] else ''
    tags = ' · '.join(x for x in (c['et'], c['fmt'], ('série « ' + c['serie'] + ' »') if c['serie'] else '', QUI[c['qui']]) if x)
    fiches += f'''<section class="fiche">
<div class="fh">{badge(c)}<div><small>{e(J[c["d"]]["n"])} · {e(tags)}</small><h3>{e(c["titre"])}</h3></div></div>
<div class="why"><div><b>Pourquoi</b><p>{e(c["pourquoi"])}</p></div><div><b>Ce qu’il doit inspirer</b><p>{e(c["inspirer"])}</p></div></div>
<p class="hook">{e(c["hook"])}</p>
<p>{e(c["idee"])}</p>
<div class="cols"><div><h4>Où et quand</h4><ul>{decl}</ul>{extra}</div>
<div><h4>Légende</h4><p class="cap">{br(c["legende"])}</p>
<p class="meta"><b>Appel à l’action :</b> {e(c["cta"])}<br><b>On mesure :</b> {e(c["kpi"])}<br><b>Carte de fin :</b> {e(c["et"])}</p>{val}</div></div>
</section>'''

stories = ''.join(f'<tr><td><b>{e(J[s["d"]]["n"])}</b></td><td>{e(s["matin"])}</td><td>{e(s["midi"])}</td><td>{e(s["soir"])}</td></tr>' for s in P['stories'])
vals = ''.join(f'<li>{badge(c)} {e(v)}</li>' for c in C for v in c['valider'] if v not in P['story_regles'])
fmts = ''.join(f'<li><b>{e(f)}</b> : {e(t)} ({sum(1 for c in C if c["fmt"] == f)})</li>' for f, t in P['formats'])

html = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>FS Express · Content planning 21–27 décembre</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:14mm 13mm 16mm}}
*{{box-sizing:border-box}}body{{font:400 9.6pt/1.42 Inter,sans-serif;color:#0b1c26;margin:0}}
h1,h2,h3{{font-family:Archivo;letter-spacing:-.02em;margin:0;color:#0A3D57}}h1{{font-size:34pt;font-weight:900;line-height:1}}h2{{font-size:17pt;font-weight:900;margin:0 0 8px}}
h3{{font-size:12.5pt;font-weight:800}}h4{{font:800 8pt Inter;text-transform:uppercase;letter-spacing:.05em;color:#1690C1;margin:9px 0 3px}}
p{{margin:0 0 6px}}ul,ol{{margin:0;padding-left:15px}}li{{margin:1px 0}}small{{display:block;color:#4f6370;font-size:8pt}}
.cover{{height:265mm;display:flex;flex-direction:column;page-break-after:always}}
.logo{{width:70px;height:66px;border-radius:14px;background:#fff url(../../strategie/fin-video/logo.jpg) center/72% no-repeat;box-shadow:0 2px 10px #0A3D5722}}
.band{{background:#0A3D57;color:#fff;border-radius:18px;padding:30px 30px 26px;margin-top:28px}}.band h1{{color:#fff}}.band p{{color:#cfe8f4;font-size:11pt;margin-top:12px}}
.hl{{background:#93241E;padding:0 8px;border-radius:6px}}
.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:18px}}.kpis div{{background:#E8F6FC;border-radius:12px;padding:12px 14px}}.kpis b{{font:900 22pt Archivo;color:#0A3D57;display:block}}
.box{{border:1px solid #d5e6ef;border-radius:12px;padding:12px 14px;margin-top:14px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
table{{width:100%;border-collapse:collapse;font-size:8.4pt}}th{{text-align:left;font:800 7.5pt Inter;text-transform:uppercase;letter-spacing:.04em;color:#4f6370;border-bottom:2px solid #0A3D57;padding:5px}}
td{{border-bottom:1px solid #d5e6ef;padding:5px;vertical-align:top}}tr{{page-break-inside:avoid}}td.day{{background:#F2F8FB;width:72px}}td.pl{{font-size:7.6pt;color:#33505f;width:150px}}
.id{{display:inline-block;color:#fff;font:800 8pt Inter;border-radius:5px;padding:2px 6px;white-space:nowrap}}
.g{{font:700 7.6pt Inter;color:var(--c);border:1.5px solid var(--c);border-radius:20px;padding:1px 7px;white-space:nowrap}}
.page{{page-break-before:always}}
.fiche{{border:1px solid #d5e6ef;border-radius:12px;padding:12px 14px;margin-bottom:10px;page-break-inside:avoid}}
.fh{{display:flex;gap:10px;align-items:flex-start;margin-bottom:8px}}.fh .id{{font-size:10pt;padding:4px 8px}}
.why{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:6px}}.why div{{background:#F2F8FB;border-radius:8px;padding:7px 9px}}.why b{{font-size:8pt;color:#0A3D57}}.why p{{margin:2px 0 0;font-size:8.8pt}}
.hook{{font-weight:700;border-left:3px solid #93241E;padding-left:8px;color:#0A3D57}}
.cols{{display:grid;grid-template-columns:1.15fr 1fr;gap:14px}}
.cap{{background:#FBFBF8;border:1px dashed #b9d3e0;border-radius:8px;padding:7px 9px;font-size:8.8pt}}.meta{{font-size:8.4pt}}
.val{{background:#93241E10;border-left:3px solid #93241E;border-radius:6px;padding:6px 9px;font-size:8.4pt}}.val b{{color:#93241E}}
.strip{{display:flex;gap:4px;flex-wrap:wrap}}.strip img{{width:48px;height:60px;border-radius:4px;object-fit:cover}}
.foot{{margin-top:auto;font-size:8.5pt;color:#4f6370}}
</style></head><body>
<div class="cover"><div class="logo"></div>
<div class="band"><small style="color:#9fd3ea;font:800 9pt Inter;letter-spacing:.08em;text-transform:uppercase">Content planning · TikTok, Instagram, Facebook</small>
<h1 style="margin-top:10px">Semaine du 21 au<br><span class="hl">27 décembre 2026</span></h1>
<p>Découverte sur TikTok, nurturing tiré de la VSL sur Instagram et Facebook, conversion par les témoignages. Un seul appel à l’action : WhatsApp {WA}.</p></div>
<div class="kpis"><div><b>{len(C)}</b>contenus</div><div><b>{sum(n_pub.values())}</b>publications</div><div><b>{n_pub["tt"]} · {n_pub["ig"]} · {n_pub["fb"]}</b>TikTok · Insta · FB</div><div><b>3</b>stories par jour</div></div>
<div class="two"><div class="box"><h4 style="margin-top:0">Les 3 groupes</h4><ul>{"".join(f'<li><b style="color:{v["couleur"]}">{e(k)}</b> · {n_et[k]} contenus : {e(v["role"])}</li>' for k, v in G.items())}</ul></div>
<div class="box"><h4 style="margin-top:0">Découverte : 5 formats cette semaine</h4><ul>{fmts}</ul><p style="margin-top:6px;font-size:8.6pt;color:#4f6370">Si une vidéo qui marche passe sous les yeux, on l’ajoute en plus, sur le moment.</p></div></div>
<p class="foot">FS Express · Vous vendez. On livre. · Document de travail interne. Rien n’est inventé : ce qui manque est marqué « À valider ».</p></div>

<h2>La semaine en un coup d’œil</h2>
<table><tr><th>Jour</th><th></th><th>Contenu</th><th>Groupe</th><th>Où et quand</th><th>Qui</th></tr>{rows}</table>
<p style="margin-top:8px;font-size:8pt;color:#4f6370">Qui : Claude = visuel créé par Claude · Équipe = tourné par l’équipe · Mix = images de l’équipe, mise en page par Claude.</p>

<div class="page"><h2>Les fiches, une par contenu</h2>{fiches}</div>

<div class="page"><h2>Les stories, tous les jours</h2>
<table><tr><th>Jour</th><th>Matin</th><th>Midi</th><th>Soir</th></tr>{stories}</table>
<h2 style="margin-top:20px">Ce qu’il reste à me donner</h2><p>Sans ces informations, le contenu concerné est décalé : on n’invente rien.</p><ul style="list-style:none;padding:0">{vals}</ul>
<h2 style="margin-top:20px">Le storytime : les règles</h2><ul>{"".join(f"<li>{e(r)}</li>" for r in P["story_regles"])}</ul></div>
</body></html>'''
open(os.path.join(OUT, 'planning.html'), 'w').write(html)
print('pdf/planning.html')
