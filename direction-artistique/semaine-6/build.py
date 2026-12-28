# python3 build.py : écrit site/index.html et site/img/*.jpg à partir de planning.json.
import json, os, html
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'planning.json')))
J, C, WA = P['jours'], P['contenus'], P['wa']
os.makedirs(os.path.join(HERE, 'site/img'), exist_ok=True)
for c in C:
    if c['f'] == 'affiche':
        Image.open(os.path.join(HERE, 'affiches/png-v2', c['img'] + '.png')).convert('RGB').resize((540, 675), Image.LANCZOS) \
            .save(os.path.join(HERE, 'site/img', c['img'] + '.jpg'), quality=86)
e = html.escape
COL = {'video': '#1690C1', 'photo': '#0A3D57', 'affiche': '#93241E'}
FL = {'video': 'Vidéo', 'photo': 'Photo', 'affiche': 'Affiche'}
QUI = {'toi': 'Équipe', 'moi': 'Claude'}
PFN = {'tt': 'TikTok', 'ig': 'Instagram', 'fb': 'Facebook'}
br = lambda s: e(s).replace('\n', '<br>')
li = lambda xs: ''.join(f'<li>{e(x)}</li>' for x in xs)

def fiche(c):
    decl = ''.join(f'<li><em class="p{p}">{PFN[p]}</em><b>{e(t)}</b><span>{e(f)}</span></li>' for p, t, f in c['decl'])
    body = f'<div class="why"><div><b>Pourquoi ce contenu</b><p>{e(c["pourquoi"])}</p></div><div><b>Ce qu’il doit inspirer</b><p>{e(c["inspirer"])}</p></div></div>'
    if c['f'] == 'video':
        body += f'<p class="hk"><span class="soft">Première seconde :</span> {e(c["accroche"])}</p><p>{e(c["deroule"])}</p>'
        body += f'<h4>Les questions à poser</h4><ol class="qs">{li(c["questions"])}</ol>'
        body += f'<h4>Au tournage</h4><ul>{li(c["tournage"])}</ul><h4>Texte à l’écran</h4><p>{e(c["ecran"])}</p>'
    elif c['f'] == 'photo':
        body += f'<p class="hk">{e(c["scene"])}</p><h4>À la prise de vue</h4><ul>{li(c["conseils"])}</ul>'
    else:
        body += f'<img class="aff" src="img/{c["img"]}.jpg" alt="{e(c["titre"])}" loading="lazy" width="540" height="675">'
    body += f'<h4>Où et quand</h4><ul class="decl">{decl}</ul>'
    side = f'<div class="cap"><div class="caph"><h4>Légende</h4><button class="btn cp" type="button">Copier</button></div><p class="capt">{br(c["legende"])}</p></div>'
    if c['f'] == 'video':
        side += f'<div class="fin"><b>Carte de fin {e(c["et"])}</b> {e(P["fin"][c["et"]])} WhatsApp {WA}</div>'
    side += f'<dl class="meta"><dt>Qui fait quoi</dt><dd>{"Affiche faite par Claude" if c["qui"] == "moi" else "Tourné ou photographié par l’équipe"}</dd><dt>Pilier · groupe</dt><dd>{P["piliers"][c["pil"]]["nom"]} · {e(c["et"])}</dd><dt>On mesure</dt><dd>{e(c["mesure"])}</dd></dl>'
    if c.get('valider'):
        side += f'<div class="val"><b>À valider</b><ul>{li(c["valider"])}</ul></div>'
    return (f'<details class="f" id="{c["id"]}" data-f="{c["f"]}"><summary><span class="fid" style="background:{COL[c["f"]]}">{c["id"]}</span>'
            f'<span class="ft"><b>{e(c["titre"])}</b><small>{FL[c["f"]]} · {P["piliers"][c["pil"]]["nom"]} · {e(c["et"])}</small></span><span class="fq q{c["qui"]}">{QUI[c["qui"]]}</span></summary>'
            f'<div class="fb2"><div class="fl">{body}</div><div class="fr">{side}</div></div></details>')

def court(s):
    for p in ('Affiche : ', 'Photo : ', 'Micro-trottoir : ', 'Témoignage : '):
        if s.startswith(p):
            s = s[len(p):]
    return s[0].upper() + s[1:]

grid = ''
for d, j in enumerate(J):
    cells = ''.join(f'<a class="gc" href="#{c["id"]}" style="--c:{COL[c["f"]]}"><b>{FL[c["f"]]}</b><i>{e(court(c["titre"]))}</i></a>' for c in C if c['d'] == d)
    grid += f'<div class="gcol"><div class="gh"><b>{j["court"]}</b><small>{e(j["fil"])}</small></div>{cells}</div>'
days = ''.join(f'<section class="day"><div class="dayh"><h3>{j["n"]}</h3><span class="fil">{e(j["fil"])}</span></div>{"".join(fiche(c) for c in C if c["d"] == d)}</section>' for d, j in enumerate(J))
nv, nph, na = (sum(1 for c in C if c['f'] == k) for k in ('video', 'photo', 'affiche'))
npub = sum(len(c['decl']) for c in C)
vids = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(c["titre"])} <span class="soft">({J[c["d"]]["court"]})</span></li>' for c in C if c['f'] == 'video')
shoot = ''.join(f'<li><a href="#{c["id"]}">{c["id"]}</a> {e(c["titre"].replace("Photo : ", ""))} : {e(c["scene"])}</li>' for c in C if c['f'] == 'photo')
stories = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in P['stories'])

page = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FS Express content planning 28 déc – 3 janv</title>
<meta name="claude:search" content="Content planning d’un service de livraison à Yaoundé pour la semaine du 28 décembre au 3 janvier : vidéos TikTok où les gens parlent (résolutions, bilan, vœux, témoignage), photos pro des employés pour Instagram, Facebook et TikTok, une affiche par jour, légendes à copier.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800;900&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#FBFBF8,#061f2d);--ink:light-dark(#0b1c26,#e9f4fa);--soft:light-dark(#4f6370,#9fb6c4);--line:light-dark(#d5e6ef,#1d4257);--pale:light-dark(#E8F6FC,#0c2d40);--card:light-dark(#fff,#0b2a3b);--bleut:light-dark(#0f6f99,#7CCBEA);--rouget:light-dark(#93241E,#ef7d72)}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:20px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3,h4{{font-family:Archivo,Inter,sans-serif;line-height:1.1;letter-spacing:-.02em;text-wrap:balance;margin:0}}
h2{{font-size:clamp(28px,3.6vw,40px);font-weight:900;margin-bottom:10px}}h3{{font-size:20px;font-weight:800}}h4{{font-size:15px;font-weight:800;margin:16px 0 6px}}
a{{color:var(--bleut)}}.soft{{color:var(--soft)}}
.band{{padding:clamp(28px,4vw,56px) max(5vw,16px)}}.alt{{background:var(--pale)}}.wrap{{max-width:1200px;margin:0 auto}}
.lead{{font-size:17px;max-width:70ch;color:var(--soft);margin:0 0 16px}}
.hero{{background:radial-gradient(900px 500px at 85% 0%,#1690C155,transparent 70%),#0A3D57;color:#fff}}
.hero h1{{font-size:clamp(34px,4.6vw,52px);font-weight:900;max-width:20ch}}.hero h1 span{{background:#93241E;padding:0 .18em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.hero p{{color:#d6ecf6;max-width:62ch}}
.kf{{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 26px}}.kf div{{background:#ffffff14;border-radius:10px;padding:10px 16px}}.kf b{{display:block;font:900 32px/1 Archivo}}.kf span{{font-size:13.5px;color:#cfe8f4}}
.week{{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}}.gcol{{display:flex;flex-direction:column;gap:6px}}
.gh{{color:#fff;padding:0 2px 4px;font:800 15px Archivo}}.gh small{{display:block;font:500 12px/1.3 Inter;color:#bfe3f3}}
.gc{{display:flex;flex-direction:column;gap:3px;text-decoration:none;color:#fff;background:var(--c);border-radius:8px;padding:8px;min-height:78px;box-shadow:0 3px 0 #06283A}}
.gc:hover,.gc:focus-visible{{outline:2px solid #fff}}.gc b{{font:800 11px Inter;text-transform:uppercase;letter-spacing:.06em;opacity:.85}}.gc i{{font-style:normal;font-size:13px;line-height:1.25}}
.legend{{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:14px;font-size:13.5px;color:#d6ecf6}}.legend span{{display:flex;align-items:center;gap:6px}}.legend em{{width:14px;height:14px;border-radius:3px;border:1px solid #fff6}}
@media(max-width:900px){{.week{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.cols{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:16px}}@media(max-width:860px){{.cols{{grid-template-columns:minmax(0,1fr)}}}}
.box{{background:var(--card);border:1px solid var(--line);border-top:6px solid var(--c);border-radius:10px;padding:16px}}.box ul,.box ol{{padding-left:20px;margin:8px 0 0;font-size:14.5px}}.box li{{margin:4px 0}}.box p{{margin:6px 0 0;font-size:14.5px}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}}.btn,.filters button{{font:600 14px Inter;min-height:44px;padding:8px 14px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}}
.filters button[aria-pressed=true]{{background:#0A3D57;color:#fff;border-color:#0A3D57}}button:focus-visible,a:focus-visible,summary:focus-visible{{outline:3px solid #1690C1;outline-offset:2px}}
.day{{margin-top:30px}}.dayh{{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;border-bottom:3px solid var(--ink);padding-bottom:8px}}.dayh h3{{font-size:26px;font-weight:900}}
.fil{{font:800 14px Archivo;background:#93241E;color:#fff;padding:3px 9px;border-radius:5px}}
details.f{{background:var(--card);border:1px solid var(--line);border-radius:10px;margin:10px 0;box-shadow:0 3px 0 var(--line)}}
details.f>summary{{list-style:none;cursor:pointer;display:grid;grid-template-columns:62px minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 14px}}details.f>summary::-webkit-details-marker{{display:none}}
.fid{{color:#fff;font:900 12.5px Archivo;border-radius:6px;text-align:center;padding:8px 0}}.ft b{{display:block;font:800 17px/1.2 Archivo}}.ft small{{color:var(--soft);font-size:13.5px}}
.fq{{font:700 12.5px Inter;border-radius:20px;padding:4px 10px;border:1.5px solid currentColor}}.qmoi{{color:var(--bleut)}}.qtoi{{color:var(--rouget)}}
.fb2{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;padding:4px 18px 18px}}@media(max-width:860px){{.fb2{{grid-template-columns:minmax(0,1fr)}}}}
.why{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;margin:10px 0 4px}}.why div{{background:#0A3D57;color:#fff;border-radius:8px;padding:10px 12px}}.why div+div{{background:#93241E}}
.why b{{font:800 13px Archivo;color:#bfe3f3}}.why div+div b{{color:#f6d2cf}}.why p{{margin:4px 0 0;font-size:14.5px;line-height:1.45}}@media(max-width:600px){{.why{{grid-template-columns:minmax(0,1fr)}}}}
.hk{{font:800 17px/1.35 Archivo;color:var(--bleut);margin:12px 0 6px}}.fl ul,.fl ol{{margin:0;padding-left:20px;font-size:14.5px}}.fl li{{margin:3px 0}}
ol.qs li{{font-weight:600}}.aff{{width:min(100%,320px);height:auto;border-radius:10px;display:block;margin-top:10px;box-shadow:0 6px 18px #0A3D5722}}
ul.decl{{list-style:none;padding:0!important;display:grid;gap:6px}}ul.decl li{{display:grid;grid-template-columns:84px 112px minmax(0,1fr);gap:8px;align-items:baseline;font-size:14px}}
@media(max-width:520px){{ul.decl li{{grid-template-columns:84px minmax(0,1fr)}}ul.decl li span{{grid-column:1/-1}}}}
em.ptt,em.pig,em.pfb{{font:700 12px Inter;font-style:normal;color:#fff;border-radius:4px;padding:2px 6px;text-align:center}}em.ptt{{background:#0b1c26}}em.pig{{background:#93241E}}em.pfb{{background:#0A3D57}}
.cap{{background:var(--pale);border-radius:10px;padding:12px 14px}}.caph{{display:flex;justify-content:space-between;align-items:center;gap:8px}}.caph h4{{margin:0}}.capt{{font-size:14.5px;margin:8px 0 0}}
.fin{{border-left:4px solid #1690C1;background:var(--pale);border-radius:0 8px 8px 0;padding:8px 12px;font-size:14px;margin-top:10px}}
dl.meta{{font-size:14px;margin:12px 0 0}}dl.meta dt{{font-weight:700;margin-top:8px}}dl.meta dd{{margin:0;color:var(--soft)}}
.val{{margin-top:12px;border-left:4px solid #93241E;padding:8px 12px;background:light-dark(#fbeeed,#2b1210);border-radius:0 8px 8px 0;font-size:14px}}.val ul{{margin:4px 0 0;padding-left:18px}}
.scroll{{overflow-x:auto}}table{{width:100%;border-collapse:collapse;font-size:14.5px;background:var(--card)}}th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}th{{font:800 13.5px Archivo;background:#0A3D57;color:#fff}}
@media(max-width:600px){{.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{border:0;padding:3px 0}}}}
.affs{{display:flex;gap:10px;overflow-x:auto;padding:8px 0 12px}}.affs img{{width:min(220px,58vw);height:auto;border-radius:8px;flex:none}}
</style></head><body>
<header class="band hero"><div class="wrap">
<h1>28 déc – 3 janv&nbsp;: <span>les gens parlent</span>.</h1>
<p>Fini les sketchs : sur TikTok, on donne la parole à l’équipe et aux vendeurs (résolutions, bilan de l’année, vœux, un témoignage). Le reste, ce sont des photos pro des employés en action, postées sur Instagram, Facebook et TikTok en mode photo, et une affiche par jour que je fais.</p>
<div class="kf"><div><b>{nv}</b><span>vidéos où les gens parlent</span></div><div><b>{nph}</b><span>photos pro</span></div><div><b>{na}</b><span>affiches</span></div><div><b>{npub}</b><span>publications, + stories</span></div></div>
<div class="week">{grid}</div>
<div class="legend"><span><em style="background:#1690C1"></em>Vidéo (équipe)</span><span><em style="background:#0A3D57"></em>Photo pro (équipe)</span><span><em style="background:#93241E"></em>Affiche (Claude)</span></div>
</div></header>

<section class="band alt"><div class="wrap">
<h2>Qui fait quoi</h2>
<p class="lead">Chaque jour : une affiche le matin, une photo à midi, une vidéo le soir. Toutes les vidéos finissent par la carte de fin WhatsApp de leur groupe.</p>
<div class="cols">
<div class="box" style="--c:#1690C1"><h3>Les {nv} vidéos (toi)</h3><p>TikTok d’abord, puis Reel Instagram et vidéo Facebook.</p><ul>{vids}</ul></div>
<div class="box" style="--c:#0A3D57"><h3>Les {nph} photos pro (toi)</h3><p>Vraies situations, pas de pose. Lumière du jour, polo FS visible, format 4:5. Prends 3 ou 4 versions : je choisis et je retouche aux couleurs FS.</p><ol>{shoot}</ol></div>
<div class="box" style="--c:#93241E"><h3>Les {na} affiches (moi)</h3><p>Prêtes, au nouveau numéro. Un style différent chaque jour, sans photo de banque d’images : conversation WhatsApp, reçu, tuiles, bloc-notes, grand chiffre, étagères, casques.</p><div class="affs">{"".join(f'<a href="#{c["id"]}"><img src="img/{c["img"]}.jpg" alt="{e(c["titre"])}" loading="lazy" width="540" height="675"></a>' for c in C if c["f"] == "affiche")}</div></div>
</div>
<h3 style="margin:26px 0 8px">Les règles des vidéos où les gens parlent</h3>
<div class="cols">
<div class="box" style="--c:#1690C1"><b>Leurs mots, pas les nôtres</b><p>On pose la question, on n’écrit jamais la réponse. Les réponses simples et vraies passent mieux que les phrases préparées.</p></div>
<div class="box" style="--c:#1690C1"><b>La meilleure phrase en premier</b><p>Pas d’introduction. La première seconde, c’est la réponse la plus drôle, la plus forte ou la plus vraie.</p></div>
<div class="box" style="--c:#1690C1"><b>Sous-titres et accord</b><p>Sous-titres toujours, la question écrite à l’écran. Chaque personne filmée donne son accord.</p></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Le planning, jour par jour</h2>
<p class="lead">Chaque fiche dit pourquoi on fait ce contenu, ce qu’il doit inspirer, les questions à poser, où et quand publier, et la légende à copier.</p>
<div class="filters" role="group" aria-label="Filtrer"><button type="button" data-f="all" aria-pressed="true">Tout</button><button type="button" data-f="video" aria-pressed="false">Vidéos</button><button type="button" data-f="photo" aria-pressed="false">Photos</button><button type="button" data-f="affiche" aria-pressed="false">Affiches</button><button type="button" id="openall">Tout ouvrir</button></div>
{days}
</div></section>

<section class="band alt"><div class="wrap">
<h2>Les stories, tous les jours</h2>
<p class="lead">Trois par jour sur Instagram et Facebook. Elles renvoient vers WhatsApp ({WA}).</p>
<div class="scroll"><table class="stack"><thead><tr><th>Jour</th><th>Matin</th><th>Midi</th><th>Soir</th></tr></thead><tbody>{stories}</tbody></table></div>
</div></section>

<section class="band"><div class="wrap">
<h2>À valider avant de poster</h2>
<ul>
<li>Le chiffre « plus de 50 livreurs » de l’affiche du dimanche (il vient de la VSL).</li>
<li>Une vendeuse d’accord pour témoigner samedi, avec un accord écrit. Sinon, on décale le témoignage.</li>
<li>L’accord de chaque personne filmée ou photographiée, clients compris.</li>
</ul>
<p class="lead">48 heures après chaque publication, les statistiques vont dans le tableau de suivi ({npub} lignes). Dimanche, on regarde quelles vidéos ont le plus fait parler : ce sont elles qu’on garde comme séries.</p>
</div></section>
<script>
{{
const btns=[...document.querySelectorAll('.filters button[data-f]')],fiches=[...document.querySelectorAll('details.f')],days=[...document.querySelectorAll('section.day')];
btns.forEach(b=>b.addEventListener('click',()=>{{const f=b.dataset.f;btns.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));fiches.forEach(x=>x.hidden=!(f==='all'||x.dataset.f===f));days.forEach(d=>d.hidden=!d.querySelector('details.f:not([hidden])'))}}));
const oa=document.getElementById('openall');oa.addEventListener('click',()=>{{const o=oa.textContent==='Tout ouvrir';fiches.forEach(x=>x.open=o);oa.textContent=o?'Tout fermer':'Tout ouvrir'}});
document.querySelectorAll('.cp').forEach(b=>b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(b.closest('.cap').querySelector('.capt').innerText);b.textContent='Copié'}}catch(err){{b.textContent='Sélectionne le texte'}}setTimeout(()=>b.textContent='Copier',1800)}}));
function openHash(){{const el=document.getElementById(location.hash.slice(1));if(el&&el.tagName==='DETAILS'){{el.hidden=false;el.open=true;el.closest('section.day').hidden=false}}}}
window.addEventListener('hashchange',openHash);openHash();
}}
</script>
</body></html>'''
open(os.path.join(HERE, 'site/index.html'), 'w').write(page)
print('site/index.html', len(page) // 1024, 'Ko')
