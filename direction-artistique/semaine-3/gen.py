# Génère les créas de la semaine 3 (lundi 7 au dimanche 13 décembre 2026), Facebook et Instagram.
# Source : plan éditorial « FS Express semaine 7–13 décembre » (42 publications, TikTok exclu).
# Reprend le système de la semaine 2 v2 (style-v2.css, post(), carousel(), story_block()).
# Usage : python3 gen.py  puis  node ../semaine-2/v2/export.js html/<jour>.html png
import os, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'semaine-2', 'v2'))
import gen as G  # noqa: E402

B, R, N, C, L, S = G.B, G.R, G.N, G.C, G.L, G.S
G.LOGO = '<div class="logo"><img src="../../semaine-1/assets/logo.jpg" alt="Logo FS Express"></div>'
ic, fr, post, carousel, story_block = G.ic, G.fr, G.post, G.carousel, G.story_block
PH = '../../semaine-1/assets/v2/'
WA = 'Envoyez votre première livraison sur WhatsApp : 6 42 35 08 74'

EXTRA_ICONS = {
    'car': '<path d="M5 17h14M3 17v-5l2-5h14l2 5v5"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/><path d="M3 12h18"/>',
    'key': '<circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3L21 2M17 6l3 3M15 8l2 2"/>',
    'wind': '<path d="M9.6 4.6A2 2 0 1 1 11 8H2M12.6 19.4A2 2 0 1 0 14 16H2M17.7 7.7A2.5 2.5 0 1 1 19.5 12H2"/>',
    'tag': '<path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>',
    'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
    'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4L8.1 15.9M14.5 14.5L20 20M8.1 8.1L12 12"/>',
    'utensils': '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2M7 2v20M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3zm0 0v7"/>',
    'video': '<path d="M23 7l-7 5 7 5V7z"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
    'camera': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
    'heart': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    'sun': '<circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/>',
    'image': '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/>',
    'bag': '<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/>',
    'hand': '<path d="M18 11V6a2 2 0 0 0-4 0M14 10V4a2 2 0 0 0-4 0v2M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.9-6-2.4l-3.6-3.6a2 2 0 0 1 2.8-2.8L7 15"/>',
    'mic': '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v2a7 7 0 0 1-14 0v-2M12 19v3"/>',
    'list': '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    'home': '<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
}
SYMS = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
               f'stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in EXTRA_ICONS.items())

CSS = """
.hlb{background:#1690C1;color:#FBFBF8;padding:0 .14em;border-radius:.14em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.post>.pill,.story>.pill{max-width:820px}
.slot{border:6px dashed #7CCBEA;border-radius:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;text-align:center;color:#1690C1;font:800 28px/1.3 Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:30px;background:rgba(232,246,252,.55);width:100%}
.slot.dk{border-color:rgba(251,251,248,.65);color:#FBFBF8;background:rgba(251,251,248,.08)}
.bingo{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;width:100%}
.bingo div{position:relative;background:#FBFBF8;color:#0A3D57;border-radius:28px;padding:22px 20px;min-height:228px;display:flex;flex-direction:column;gap:12px;font:800 28px/1.18 Archivo,sans-serif}
.bingo div.c{background:#93241E;color:#FBFBF8}
.bingo small{font:800 20px Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;opacity:.85}
.bingo .chk{position:absolute;right:-6px;top:-14px;width:130px;height:110px}
.wr{display:flex;flex-direction:column;gap:16px;width:100%}
.wr div{display:flex;align-items:center;gap:26px;font:900 50px/1.1 Archivo,sans-serif}
.wr b{flex:0 0 96px;font-size:96px;line-height:.9;color:#7CCBEA}
.giant{font:900 230px/0.9 Archivo,sans-serif;letter-spacing:-.05em}
.qt{font:900 92px/1.05 Archivo,sans-serif;letter-spacing:-.03em}
.mini{font:700 24px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;opacity:.8}
.cardh{border-radius:40px;padding:44px;display:flex;flex-direction:column;gap:22px;width:100%;box-shadow:0 18px 40px rgba(10,61,87,.18)}
.gauge{height:26px;border-radius:13px;background:rgba(251,251,248,.25);overflow:hidden}
.gauge i{display:block;height:100%;background:#FBFBF8;border-radius:13px}
.glab{font:800 26px Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;opacity:.85}
.gtx{font:800 40px/1.2 Archivo,sans-serif}
.dict{display:flex;flex-direction:column;gap:18px;width:100%;border-top:6px solid #0A3D57;padding-top:30px}
.dict .w{font:900 64px/1.08 Archivo,sans-serif;color:#1690C1}
.dict .g{font:italic 600 32px Inter,sans-serif;color:#5B6B76}
.dict .d{font:600 52px/1.25 Inter,sans-serif;color:#0A3D57}
.crt{background:#06283A;border-radius:60px;padding:46px 50px;width:100%;box-shadow:inset 0 0 0 10px #0A3D57,0 30px 60px rgba(10,61,87,.35);background-image:repeating-linear-gradient(180deg,rgba(255,255,255,.04) 0 3px,transparent 3px 7px);font-family:VT323,monospace;color:#FBFBF8}
.crt .h{font-size:58px;line-height:1;margin-bottom:26px;color:#7CCBEA}
.crt .r{display:grid;grid-template-columns:270px 1fr;gap:20px;font-size:46px;line-height:1.05;margin-bottom:22px}
.crt .r b{font-weight:400;color:#E0675D}
.crt .r.win{background:#93241E;margin:8px -24px 0;padding:16px 24px;border-radius:16px}
.crt .r.win b{color:#FBFBF8}
.mcard{background:#FBFBF8;color:#0A3D57;border-radius:40px;overflow:hidden;width:100%;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.mcard .mh{background:#93241E;color:#FBFBF8;font:800 30px Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;padding:24px 40px;display:flex;align-items:center;gap:16px}
.mcard .mh i{width:20px;height:20px;border-radius:50%;background:#FBFBF8;display:inline-block}
.mcard .mb{padding:36px 40px;font:900 64px/1.08 Archivo,sans-serif}
.mcard .ms{padding:0 40px 36px;font:700 38px Inter,sans-serif;color:#1690C1}
.cal{max-width:700px;align-self:center;display:grid;grid-template-columns:repeat(7,1fr);gap:10px;width:100%}
.cal span{aspect-ratio:1;border-radius:18px;background:#E8F6FC;color:#0A3D57;font:900 40px Archivo,sans-serif;display:flex;align-items:center;justify-content:center;position:relative}
.cal span{font-size:32px}
.cal span.h{background:none;font:800 24px Inter,sans-serif;color:#1690C1;aspect-ratio:auto;padding-bottom:6px}
.cal span.e{background:none}
.cal span.pk{background:#93241E;color:#FBFBF8}
.cal span.td{background:#0A3D57;color:#FBFBF8}
.cal span.x{background:#1690C1;color:#FBFBF8}
.sheet{background:#FBFBF8;border-radius:30px;padding:46px 50px;width:100%;box-shadow:0 20px 44px rgba(10,61,87,.18);background-image:repeating-linear-gradient(180deg,transparent 0 92px,#CDE7F3 92px 96px);background-position:0 40px}
.sheet .l{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;font:700 42px/96px Inter,sans-serif;color:#0A3D57}
.sheet .l span{flex:1;border-bottom:4px dotted #1690C1;height:60px}
.sheet .l em{font-style:normal;color:#93241E}
.months{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;width:100%}
.months div{border-radius:24px;height:200px;background-size:cover;background-position:center;position:relative;overflow:hidden}
.months div b{position:absolute;left:14px;bottom:12px;font:900 34px Archivo,sans-serif;color:#FBFBF8;text-shadow:0 2px 10px rgba(0,0,0,.4)}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:18px;width:100%}
.duo .ph{height:100%}
.hud{display:flex;justify-content:space-between;align-items:center;width:100%}
.stars{font:900 56px Archivo,sans-serif;letter-spacing:.06em}
.stars s{text-decoration:none;opacity:.3}
.money{white-space:nowrap;background:#0A3D57;color:#FBFBF8;border:5px solid #FBFBF8;border-radius:20px;padding:12px 24px;font:900 46px Archivo,sans-serif}
.big-ok{font:900 120px/0.95 Archivo,sans-serif;letter-spacing:-.03em;text-align:center;color:#FBFBF8;text-shadow:6px 6px 0 #0A3D57,12px 12px 0 #93241E}
.ovl{position:relative;width:1080px;height:1920px;background:transparent;margin:0 0 40px}
.ovl>*{position:absolute}
.conf{background:#FBFBF8;color:#0A3D57;border-radius:34px;padding:30px 34px;font:italic 700 40px/1.25 Inter,sans-serif;border-bottom-left-radius:8px;width:88%}
.rep{background:#1690C1;color:#FBFBF8;border-radius:34px;padding:30px 34px;font:800 40px/1.25 Archivo,sans-serif;border-bottom-right-radius:8px;width:80%;align-self:flex-end}
.phone{width:400px;height:620px;border-radius:70px;background:#0A3D57;padding:22px;box-shadow:0 40px 70px rgba(10,61,87,.35);align-self:center}
.phone .post>.pill,.story>.pill{max-width:820px}
.slot{height:100%;border-radius:52px;background:#E8F6FC}
.pf{position:relative;flex:0 1 auto;min-height:0;align-self:center;transform:rotate(var(--tilt));margin:6px 22px 30px 4px}
.pf::before{content:"";position:absolute;inset:0;border-radius:44px;background:var(--plate);transform:rotate(3.5deg) translate(20px,16px);z-index:0}
.pf img{position:relative;z-index:1;width:100%;height:100%;object-fit:cover;border-radius:44px;border:12px solid #FBFBF8;box-shadow:0 30px 60px rgba(10,61,87,.35);display:block;box-sizing:border-box}
.pf .ptag{position:absolute;z-index:2;left:40px;bottom:-30px;color:#FBFBF8;border-radius:999px;padding:14px 28px;font:900 34px/1.1 Archivo,sans-serif;box-shadow:0 16px 32px rgba(10,61,87,.3);white-space:nowrap;display:flex;align-items:center;gap:12px}
.pf .ptag.r{left:auto;right:40px}
.pf .sticker{position:absolute;z-index:2;right:-14px;top:-24px}
.duo{min-height:0;flex:0 1 auto}
.duo .pf{width:auto;height:auto!important;aspect-ratio:3/4;margin:6px 14px 30px 4px}
.cake{display:block}
.mcard,.hud,.bubbles,.steps{flex-shrink:0}
"""


def page(title, sections):
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Inter:ital,wght@0,400;0,500;0,600;0,700;0,800;1,600;1,700&family=VT323&display=swap">
<link rel="stylesheet" href="../../semaine-2/v2/style-v2.css"><style>{CSS}</style></head><body>
<div style="position:absolute;width:0;height:0;overflow:hidden">{G.ICONS}<svg>{SYMS}</svg></div>
{sections}
</body></html>'''


# ------------------------------------------------------------------ briques
def slot(label, h=520, dark=False, icon='camera'):
    col = C if dark else B
    return (f'<div class="slot{" dk" if dark else ""}" style="height:{h}px">{ic(icon, 110, col)}'
            f'<span>Photo à ajouter<br>{label}</span></div>')


A3 = 'assets/'
ASSETS = {n: f for n, f in [(1, 'vendeuse-photo-robe'), (2, 'vendeuse-emballe'), (3, 'etiquette-colis'), (4, 'livreur-sac'),
          (5, 'livreur-remise-commercant'), (6, 'livreur-remise-portail'), (7, 'chef-sac'), (8, 'cuisine-remise-livreur'),
          (9, 'billets-main'), (10, 'vendeuse-telephone'), (11, 'livreur-moto-taxis'), (12, 'livreur-pluie'),
          (13, 'telephone-appel-colis'), (14, 'vendeuse-stress'), (15, 'vendeuse-remise-sac'), (16, 'livreurs-tablette'),
          (17, 'equipe-reunion'), (18, 'sac-casque-colis'), (19, 'vendeur-video'), (20, 'famille-cadeau'),
          (21, 'marche-remise'), (22, 'chef-barquettes')]}


def img(n):
    return f'../assets/{n:02d}-{ASSETS[n]}.jpg'


def pic(n, h, pos='50% 40%', tilt=0, plate=B, tag='', tagbg=R, w='100%', right=False, sticker=''):
    """Photo en relief : cadre blanc, plaque de couleur décalée derrière, ombre. L'étiquette mord sur le bas du cadre, loin des visages."""
    src = img(n) if isinstance(n, int) else n
    t = f'<span class="ptag{" r" if right else ""}" style="background:{tagbg}">{fr(tag)}</span>' if tag else ''
    st = f'<span class="sticker">{sticker}</span>' if sticker else ''
    ww = w if isinstance(w, str) else f'{w}px'
    return (f'<div class="pf" style="height:{h}px;width:calc({ww} - 26px);--tilt:{tilt}deg;--plate:{plate}">'
            f'<img src="{src}" alt="" style="object-position:{pos}">{t}{st}</div>')


def cake(w=300):
    return (f'<svg class="cake" width="{w}" height="{w}" viewBox="0 0 200 200" fill="none">'
            f'<rect x="96" y="22" width="8" height="30" rx="4" fill="{N}"/><path d="M100 4 q8 10 0 18 q-8 -8 0 -18z" fill="{R}"/>'
            f'<rect x="40" y="52" width="120" height="52" rx="12" fill="{R}"/><path d="M40 78 q15 14 30 0 t30 0 t30 0 t30 0" stroke="{C}" stroke-width="8"/>'
            f'<rect x="22" y="104" width="156" height="62" rx="14" fill="{B}"/><path d="M22 130 h156" stroke="{C}" stroke-width="6"/>'
            f'<rect x="8" y="166" width="184" height="16" rx="8" fill="{N}"/></svg>')


def center(x, gap=30):
    return f'<div class="center" style="gap:{gap}px">{x}</div>'


def photo(src, h, pos='50% 50%', r=36):
    src = src if src.startswith('../') else PH + src
    return f'<img class="ph" src="{src}" alt="" style="height:{h}px;object-position:{pos};border-radius:{r}px">'


def check_mark(color=R):
    return (f'<svg class="chk" viewBox="0 0 130 110" fill="none"><path d="M10 60 C 28 70, 40 86, 48 100 C 66 62, 92 30, 124 8" '
            f'stroke="{color}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def clock(h, m=0, w=420, face=C, ink=N, hand=R):
    import math
    a_h = math.radians((h % 12 + m / 60) * 30 - 90)
    a_m = math.radians(m * 6 - 90)
    ticks = ''.join(f'<line x1="{100 + 78 * math.cos(math.radians(i * 30)):.1f}" y1="{100 + 78 * math.sin(math.radians(i * 30)):.1f}" '
                    f'x2="{100 + 88 * math.cos(math.radians(i * 30)):.1f}" y2="{100 + 88 * math.sin(math.radians(i * 30)):.1f}" '
                    f'stroke="{ink}" stroke-width="5" stroke-linecap="round"/>' for i in range(12))
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="{face}" stroke="{ink}" stroke-width="8"/>{ticks}'
            f'<line x1="100" y1="100" x2="{100 + 46 * math.cos(a_h):.1f}" y2="{100 + 46 * math.sin(a_h):.1f}" stroke="{ink}" stroke-width="11" stroke-linecap="round"/>'
            f'<line x1="100" y1="100" x2="{100 + 70 * math.cos(a_m):.1f}" y2="{100 + 70 * math.sin(a_m):.1f}" stroke="{hand}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="100" cy="100" r="9" fill="{hand}"/></svg>')


def scooter(w=300, col=R, rider=N):
    """Petit livreur à scooter, vu de profil (même dessin que les créas GTA de la semaine 2)."""
    return (f'<svg width="{w}" height="{int(w * .8)}" viewBox="0 0 250 200" fill="none">'
            f'<circle cx="55" cy="160" r="30" fill="{rider}"/><circle cx="55" cy="160" r="12" fill="{C}"/>'
            f'<circle cx="195" cy="160" r="30" fill="{rider}"/><circle cx="195" cy="160" r="12" fill="{C}"/>'
            f'<path d="M30 150 Q40 110 90 110 L150 110 L170 70 L190 70 L200 130 Q205 150 180 150 Z" fill="{col}"/>'
            f'<rect x="20" y="70" width="80" height="60" rx="10" fill="{B}"/><rect x="30" y="92" width="60" height="12" fill="{C}"/>'
            f'<path d="M120 110 L130 60 L165 60 L175 100" stroke="{rider}" stroke-width="22" stroke-linecap="round" fill="none"/>'
            f'<circle cx="150" cy="38" r="26" fill="{rider}"/><rect x="152" y="28" width="26" height="14" rx="6" fill="{S}"/></svg>')


def gates(cols=4, rows=3, w=900):
    gw, gh, gap = 200, 230, 30
    out = []
    for r in range(rows):
        for c in range(cols):
            x, y = c * (gw + gap), r * (gh + gap)
            bars = ''.join(f'<rect x="{x + 18 + i * 30}" y="{y + 34}" width="12" height="{gh - 40}" rx="4" fill="#132B3A"/>' for i in range(6))
            out.append(f'<rect x="{x}" y="{y + 20}" width="{gw}" height="{gh - 20}" rx="10" fill="#06141C"/>{bars}'
                       f'<rect x="{x}" y="{y + 20}" width="{gw}" height="14" fill="#1E3A4B"/>'
                       f'<rect x="{x + gw / 2 - 3}" y="{y + 34}" width="6" height="{gh - 40}" fill="#0A3D57"/>')
    vw, vh = cols * (gw + gap) - gap, rows * (gh + gap) - gap
    return f'<svg width="{w}" height="{int(w * vh / vw)}" viewBox="0 0 {vw} {vh}">{"".join(out)}</svg>'


def pot(w=520):
    badges = ''
    import math
    for i in range(11):
        a = math.radians(-200 + i * 22)
        x, y = 260 + 230 * math.cos(a), 250 + 200 * math.sin(a)
        badges += (f'<g transform="translate({x:.0f},{y:.0f})"><circle r="38" fill="{R}"/>'
                   f'<path d="M-16 -8 h32 v18 h-18 l-10 8 v-8 h-4 z" fill="{C}"/></g>')
    return (f'<svg width="{w}" height="{int(w * .92)}" viewBox="0 0 520 480" fill="none">'
            f'<path d="M210 120 q-20 -30 0 -60 q20 -30 0 -60" stroke="{S}" stroke-width="12" stroke-linecap="round" transform="translate(0,40)"/>'
            f'<path d="M270 120 q-20 -30 0 -60 q20 -30 0 -60" stroke="{S}" stroke-width="12" stroke-linecap="round" transform="translate(0,40)"/>'
            f'<path d="M330 120 q-20 -30 0 -60 q20 -30 0 -60" stroke="{S}" stroke-width="12" stroke-linecap="round" transform="translate(0,40)"/>'
            f'<rect x="120" y="180" width="280" height="34" rx="17" fill="{N}"/>'
            f'<path d="M140 214 L380 214 L362 380 Q360 410 330 410 L190 410 Q160 410 158 380 Z" fill="{B}"/>'
            f'<rect x="88" y="240" width="60" height="26" rx="13" fill="{N}"/><rect x="372" y="240" width="60" height="26" rx="13" fill="{N}"/>'
            f'<rect x="158" y="300" width="204" height="22" fill="{N}" opacity=".25"/>{badges}</svg>')


def bill(w=640):
    return (f'<svg width="{w}" height="{int(w * .5)}" viewBox="0 0 640 320" fill="none">'
            f'<rect x="10" y="10" width="620" height="300" rx="26" fill="{S}" stroke="{N}" stroke-width="8"/>'
            f'<rect x="40" y="40" width="560" height="240" rx="16" fill="none" stroke="{N}" stroke-width="4" stroke-dasharray="10 10"/>'
            f'<circle cx="470" cy="160" r="86" fill="{C}" stroke="{N}" stroke-width="6"/>'
            f'<text x="470" y="182" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="64" fill="{R}">?</text>'
            f'<text x="70" y="140" font-family="Archivo" font-weight="900" font-size="88" fill="{N}">10 000</text>'
            f'<text x="72" y="200" font-family="Inter" font-weight="800" font-size="36" fill="{N}">FRANCS</text></svg>')


def lioness(w=560, ink=C, bg=R):
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 300 300" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M78 92 Q70 40 112 52" /><path d="M222 92 Q230 40 188 52"/>'
            f'<path d="M150 52 Q232 52 236 140 Q238 214 150 262 Q62 214 64 140 Q68 52 150 52 Z"/>'
            f'<path d="M108 128 Q120 118 132 128"/><path d="M168 128 Q180 118 192 128"/>'
            f'<path d="M150 150 L150 196"/><path d="M128 168 L172 168 L150 196 Z" fill="{ink}"/>'
            f'<path d="M150 196 Q140 216 118 214"/><path d="M150 196 Q160 216 182 214"/>'
            f'<path d="M96 186 L58 180 M96 198 L60 204 M204 186 L242 180 M204 198 L240 204" stroke-width="5"/></svg>')


def posters():
    meteors = ''.join(f'<g transform="translate({x},{y}) rotate(25)"><rect x="-150" y="-6" width="140" height="12" rx="6" fill="{C}" opacity=".35"/>'
                      f'<rect x="-20" y="-26" width="64" height="52" rx="14" fill="{C}"/><path d="M-6 -8 h36 v16 h-20 l-10 8 v-8 h-6 z" fill="{R}"/></g>'
                      for x, y in [(300, 70), (140, 170), (360, 260), (230, 360)])
    dunes = (f'<path d="M0 420 Q120 330 250 380 T 470 360 V600 H0Z" fill="{S}"/>'
             f'<path d="M0 480 Q150 400 300 460 T 470 450 V600 H0Z" fill="{B}"/>'
             f'<path d="M0 540 Q160 490 470 530 V600 H0Z" fill="{N}"/>'
             f'<circle cx="360" cy="140" r="60" fill="{C}" opacity=".9"/>')
    def p(bg, inner, letter, title, sub, rot):
        return (f'<div style="flex:1;background:{bg};border-radius:30px;overflow:hidden;transform:rotate({rot}deg);box-shadow:0 30px 60px rgba(10,61,87,.3);position:relative">'
                f'<svg width="100%" viewBox="0 0 470 600" style="display:block">{inner}</svg>'
                f'<div style="position:absolute;left:28px;top:24px;width:76px;height:76px;border-radius:50%;background:{C};color:{R};font:900 52px/76px Archivo;text-align:center">{letter}</div>'
                f'<div style="padding:22px 28px 30px;background:{N};color:{C}"><div style="font:900 64px/1 Archivo;letter-spacing:.04em">{title}</div>'
                f'<div style="font:700 30px/1.25 Inter;margin-top:10px;color:{S}">{sub}</div></div></div>')
    sky = f'<rect width="470" height="600" fill="{R}"/><rect y="380" width="470" height="220" fill="#5E1712"/>' + meteors
    sand = f'<rect width="470" height="600" fill="{L}"/>' + dunes + f'<g transform="translate(250,360) scale(.42)">{scooter_inner()}</g>'
    return (f'<div style="display:flex;gap:34px;width:100%;padding:10px 6px">'
            + p(R, sky, 'A', 'DOOMSDAY', '15 commandes, 0 livreur', -2)
            + p(L, sand, 'D', 'DUNE', 'La poussière de Nkolbisson', 2) + '</div>')


def scooter_inner():
    s = scooter(250)
    return re.sub(r'^<svg[^>]*>|</svg>$', '', s)


def desert(w=960):
    return (f'<svg width="{w}" height="{int(w * .62)}" viewBox="0 0 960 600" fill="none">'
            f'<rect width="960" height="600" rx="40" fill="{L}"/>'
            f'<circle cx="760" cy="130" r="74" fill="{C}"/>'
            f'<path d="M0 300 L80 250 L140 270 L210 220 L260 245 L330 200 L400 240 L470 215 L540 250 L600 230 L960 300 V330 H0Z" fill="{S}" opacity=".7"/>'
            f'<g fill="{N}" opacity=".55">' + ''.join(f'<rect x="{x}" y="{300 - h}" width="{w2}" height="{h}"/>' for x, h, w2 in
                                                     [(120, 40, 30), (160, 60, 26), (200, 34, 34), (250, 70, 22), (290, 46, 30), (340, 56, 26), (380, 38, 30)]) + '</g>'
            f'<path d="M0 360 Q240 300 480 350 T 960 340 V600 H0Z" fill="{S}"/>'
            f'<path d="M0 450 Q260 380 520 440 T 960 430 V600 H0Z" fill="{B}"/>'
            f'<path d="M0 530 Q300 480 960 520 V600 H0Z" fill="{N}"/>'
            f'<path d="M480 600 C 470 540, 620 520, 560 470 S 360 420, 300 330" stroke="{C}" stroke-width="16" stroke-linecap="round" stroke-dasharray="2 26"/>'
            f'<g transform="translate(470,395) scale(.34)">{scooter_inner()}</g></svg>')


def podium(w=900):
    def blk(x, h, n, col):
        return (f'<polygon points="{x},{560 - h} {x + 40},{520 - h} {x + 300},{520 - h} {x + 260},{560 - h}" fill="{S}"/>'
                f'<rect x="{x}" y="{560 - h}" width="260" height="{h}" fill="{col}"/>'
                f'<polygon points="{x + 260},{560 - h} {x + 300},{520 - h} {x + 300},{520} {x + 260},{560}" fill="{N}"/>'
                f'<text x="{x + 130}" y="{560 - h + 120}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="110" fill="{C}">{n}</text>'
                f'<rect x="{x + 10}" y="{560 - h - 150}" width="240" height="90" rx="16" fill="{C}" stroke="{B}" stroke-width="5" stroke-dasharray="12 10"/>'
                f'<text x="{x + 130}" y="{560 - h - 96}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="{B}">QUARTIER À AJOUTER</text>')
    return f'<svg width="{w}" height="{int(w * .64)}" viewBox="0 0 960 610">{blk(20, 200, 2, B)}{blk(340, 300, 1, R)}{blk(660, 140, 3, N)}</svg>'


def garland(w=980):
    import math
    pts = [(i * 70 + 20, 60 + 40 * math.sin(i / 13 * math.pi * 2) + i * 2) for i in range(14)]
    path = 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    bulbs = ''.join(f'<rect x="{x - 3:.0f}" y="{y:.0f}" width="6" height="18" fill="{N}"/><ellipse cx="{x:.0f}" cy="{y + 40:.0f}" rx="20" ry="28" fill="{[R, C, B][i % 3]}"/>'
                    for i, (x, y) in enumerate(pts))
    return f'<svg width="{w}" height="{int(w * .2)}" viewBox="0 0 960 190"><path d="{path}" stroke="{N}" stroke-width="5" fill="none"/>{bulbs}</svg>'


def clap(w=560):
    stripes = ''.join(f'<polygon points="{40 + i * 90},40 {90 + i * 90},40 {60 + i * 90},110 {10 + i * 90},110" fill="{C}"/>' for i in range(6))
    return (f'<svg width="{w}" height="{int(w * .85)}" viewBox="0 0 600 510" fill="none">'
            f'<g transform="rotate(-10 40 130)"><rect x="10" y="40" width="560" height="70" rx="10" fill="{N}"/>{stripes}</g>'
            f'<rect x="10" y="130" width="560" height="360" rx="24" fill="{N}"/>'
            f'<line x1="10" y1="250" x2="570" y2="250" stroke="{S}" stroke-width="4"/><line x1="290" y1="250" x2="290" y2="490" stroke="{S}" stroke-width="4"/>'
            f'<text x="40" y="215" font-family="Archivo" font-weight="900" font-size="64" fill="{C}">BÊTISIER</text>'
            f'<text x="40" y="320" font-family="Inter" font-weight="800" font-size="26" fill="{S}">PRISE</text>'
            f'<text x="40" y="450" font-family="Archivo" font-weight="900" font-size="130" fill="{R}">7</text>'
            f'<text x="320" y="320" font-family="Inter" font-weight="800" font-size="26" fill="{S}">ÉQUIPE</text>'
            f'<text x="320" y="420" font-family="Archivo" font-weight="900" font-size="40" fill="{C}">FS Express</text></svg>')


def bow(w=340, col=S):
    return (f'<svg width="{w}" height="{int(w * .7)}" viewBox="0 0 300 210" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M150 90 C 90 10, 20 40, 60 90 C 80 115, 130 100, 150 90 Z"/><path d="M150 90 C 210 10, 280 40, 240 90 C 220 115, 170 100, 150 90 Z"/>'
            f'<path d="M150 90 L110 200 M150 90 L190 200"/><circle cx="150" cy="90" r="14" fill="{col}"/></svg>')


def wrapped_deco(variant):
    shapes = [
        f'<circle cx="900" cy="980" r="260" fill="{B}"/><circle cx="900" cy="980" r="150" fill="{N}"/><rect x="40" y="1060" width="420" height="60" rx="30" fill="{C}" opacity=".25"/>',
        f'<rect x="620" y="900" width="520" height="520" rx="260" fill="{R}"/><path d="M0 1350 L0 1000 L360 1350Z" fill="{S}" opacity=".5"/>',
        f'<path d="M1080 760 A 420 420 0 0 0 660 1180 L1080 1180 Z" fill="{S}" opacity=".35"/><circle cx="180" cy="1190" r="120" fill="{R}"/>',
    ][variant % 3]
    return f'<svg style="position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:0" viewBox="0 0 1080 1350">{shapes}</svg>'


def wr_slide(name, i, n, bg, kicker, title, vis='', variant=0, fs=None, cta=''):
    """Slide du « Wrapped » : aplats et formes géométriques derrière le contenu."""
    html = post(name, kicker, title, '', vis, cta, bg=bg, fg=C, count=f'{i} / {n}', fs=fs)
    return html.replace('<div class="top">', wrapped_deco(variant) + '<div class="top" style="position:relative;z-index:2">', 1) \
               .replace('<div class="main">', '<div class="main" style="position:relative;z-index:2">', 1)


D = {k: f'2026-12-{d:02d}' for k, d in zip(['lu', 'ma', 'me', 'je', 've', 'sa', 'di'], range(7, 14))}


# ================================================================== LUNDI 7
def lundi():
    d, s = D['lu'], []
    cells = [('car', 'Le taxi refuse ta direction'), ('clock', '40 min à la Poste centrale'),
             ('key', 'La voiture de tonton sort du garage pour les fêtes'), ('wind', 'Tes chaussures blanches deviennent beiges'),
             (None, 'Ton colis arrive avant toi'), ('phone', '« Je suis déjà devant » (il est encore à la maison)'),
             ('store', 'Mokolo bloqué dès 10 h'), ('chat', '15 promos de Noël dans tes statuts WhatsApp'),
             ('tag', 'On te demande « le dernier prix » d’un article à 2 000 F')]
    grid = '<div class="bingo">' + ''.join(
        (f'<div class="c"><small>Case libre</small>{fr(t)}</div>' if i is None else
         f'<div>{ic(i, 56, B)}{fr(t)}{check_mark() if k in (1, 6) else ""}</div>') for k, (i, t) in enumerate(cells)) + '</div>'
    s.append(post(f'{d}_07h30_FB', 'Décembre à Yaoundé', 'Bingo de décembre <span class="hl">à Yaoundé</span>', '', grid,
                  'Commente ton score ou BINGO', bg=N, fg=C, fs=74))

    n = 7
    s.append('\n'.join([
        wr_slide(f'{d}_08h00_IG-1', 1, n, R, 'Ton Wrapped 2026', 'Ton Wrapped 2026 de <span class="hlb">vendeur en ligne</span>', pic(10, 640, '50% 30%', -3, N), 0, 96),
        wr_slide(f'{d}_08h00_IG-2', 2, n, N, 'Ton top 5', 'Les messages que tu as reçus le plus',
                 '<div class="wr">' + ''.join(f'<div><b>{k}</b>{fr(t)}</div>' for k, t in enumerate(
                     ['« C’est à combien ? »', '« Dernier prix ? »', '« C’est disponible ? »', '« Le livreur est où ? »', '« Je paie à la livraison hein »'], 1))
                 + '</div><div class="mini" style="margin-top:14px">Chiffres et classement pour rire</div>', 1, 70),
        wr_slide(f'{d}_08h00_IG-3', 3, n, B, 'Ta phrase la plus répétée', '« Voir photo <span class="hl">en haut</span> »', pic(1, 700, '50% 30%', 3, R), 2, 120),
        wr_slide(f'{d}_08h00_IG-4', 4, n, R, 'Ton genre de l’année', 'Négociation makossa', '', 0, 150),
        wr_slide(f'{d}_08h00_IG-5', 5, n, N, 'Ton client fantôme', '1 vu · 0 réponse · <span class="hl">3 relances</span>', pic(14, 700, '50% 30%', -2, B), 1, 100),
        wr_slide(f'{d}_08h00_IG-6', 6, n, B, 'Ton lieu le plus visité', 'Un carrefour, en attendant un client', pic(11, 720, '50% 45%', 2, N), 2, 96),
        wr_slide(f'{d}_08h00_IG-7', 7, n, R, 'Et en 2027 ?', 'En 2027, ton top 1 peut être <span class="hlb">« Commande livrée »</span>', pic(6, 560, '50% 35%', -2, B), 0, 92,
                 'Enregistre et partage à un vendeur'),
    ]))

    rep = [('/prix', 'Bonjour ! Oui, l’article est disponible. Prix : … F. Je vous le réserve ?'),
           ('/zone', 'Nous livrons dans tout Yaoundé. Frais : … selon le quartier. Où êtes-vous ?'),
           ('/ok', 'Commande notée. Article : … Montant : … Adresse : … Un livreur vous appellera avant de passer.'),
           ('/paiement', 'Vous payez à la réception, en espèces ou Mobile Money. Merci de préparer le montant exact.'),
           ('/suivi', 'Votre colis est en route. Le livreur vous appelle à son arrivée.')]
    slides = []
    for k, (sc, t) in enumerate(rep, 1):
        vis = (f'<div class="center" style="justify-content:flex-start"><span class="pill" style="position:static;font-size:44px;background:#93241E">{sc}</span></div>'
               + G.bubbles([(t, 'l')], big=True))
        slides.append(dict(kicker=f'Le Lundi du Vendeur · {k} / 5',
                           title='5 réponses à préparer <span class="hl">avant le rush</span>' if k == 1 else f'Réponse rapide n°{k}',
                           vis=(pic(13, 330, '50% 55%', -2, B) if k == 1 else '') + vis, fs=72 if k == 1 else 90, bg=L, cta='Enregistre le post' if k == 5 else ''))
    s.append(carousel(f'{d}_12h30_FB', slides))

    s.append(post(f'{d}_13h00_IG-cover', 'Reel · coulisses', '6 h 45. Yaoundé dort encore. <span class="hl">Nous, on prépare tes commandes.</span>', '',
                  pic(16, 1080, '50% 35%', -2, B, sticker=clock(6, 45, 260, C, N, R)), '', bg=N, fg=C, story=True, fs=96))

    camps = (f'<div class="duo">{pic(21, 640, "30% 40%", -2, B, "TEAM MARCHÉ", B)}'
             f'{pic(10, 640, "60% 30%", 2, R, "TEAM EN LIGNE", R, right=True)}</div>')
    s.append(post(f'{d}_19h30_FB', 'Le débat des fêtes', 'Pour tes achats de fêtes, <span class="hl">tu es de quel camp ?</span>', '', camps,
                  'Choisis ton camp en commentaire', fs=78))

    mission = (f'<div class="hud"><div class="stars">BOUCHONS ★★★<s>★★</s></div><div class="money">+ 15 000 F</div></div>'
               f'<div class="mcard"><div class="mh"><i></i>Nouvelle mission</div><div class="mb">Livrer Odza avant 18 h</div>'
               f'<div class="ms">Récupérer à Essos · encaisser · reverser</div></div>'
               + pic(11, 760, '50% 40%', 2, R))
    s.append(post(f'{d}_20h30_IG-cover', 'Mission du jour', 'Yaoundé, <span class="hl">monde ouvert</span>', '', mission, '', bg=N, fg=C, story=True, fs=120))
    return page('Lundi 7 décembre', '\n'.join(s))


def overlays():
    """Calques transparents 1080x1920 pour le montage du Reel « Mission du jour » (LU 20h30 IG)."""
    d = D['lu']
    o = []
    o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-1-mission"><div style="left:70px;right:70px;top:220px">'
             f'<div class="mcard"><div class="mh"><i></i>Nouvelle mission</div><div class="mb">Livrer Odza avant 18 h</div></div></div></section>')
    o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-2-bouchons"><div style="left:70px;top:160px;color:{C}" class="stars">'
             f'<span style="background:{N};border-radius:20px;padding:10px 24px;border:5px solid {C}">NIVEAU BOUCHONS ★★★<s>★★</s></span></div>'
             f'<svg style="left:60px;bottom:200px" width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="150" r="140" fill="{N}" stroke="{C}" stroke-width="10"/>'
             f'<path d="M30 190 Q110 120 160 160 T 280 110" stroke="{S}" stroke-width="16" fill="none"/><path d="M90 40 L120 260" stroke="{S}" stroke-width="10" opacity=".6"/>'
             f'<path d="M60 175 Q130 135 165 160 T 250 120" stroke="{R}" stroke-width="10" stroke-dasharray="6 14" stroke-linecap="round" fill="none"/>'
             f'<circle cx="150" cy="150" r="16" fill="{C}"/><path d="M250 92 l14 -34 l14 34 z" fill="{R}"/></svg></section>')
    o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-3-encaisse"><div class="money" style="right:70px;top:170px;font-size:64px">+ 15 000 F encaissés</div></section>')
    o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-4-accomplie"><div class="big-ok" style="left:40px;right:40px;top:760px">MISSION<br>ACCOMPLIE</div>'
             f'<div class="pill" style="background:#93241E;left:50%;transform:translateX(-50%);top:1060px;bottom:auto;white-space:nowrap;font-size:40px">Vendeuse : +1 client content</div></section>')
    return page('Calques Mission du jour', '\n'.join(o)).replace('<body>', '<body style="background:transparent"><style>html,body{background:transparent!important}</style>')


# ================================================================== MARDI 8
def mardi():
    d, s = D['ma'], []
    s.append(post(f'{d}_07h00_FB', 'Histoire inspirée de faits réels',
                  '11 commandes refusées. <span class="hl">Pas de ndolè en moins.</span>', 'Juste personne pour livrer.',
                  pic(22, 640, '50% 40%', -2, R), 'Réponds en commentaire', bg=L, fs=84))

    clients = [('clock', 'Le « je suis en route »', 'depuis 2 h', B), ('gift', 'Le « ajoute un petit cadeau »', '', R),
               ('pin', 'Le « livrez à Bastos »', 'il est à Nkoabang', B), ('phone-off', 'Le « mon frère va récupérer »', 'le frère est injoignable', R),
               ('cash', 'Le « je paie à la fin du mois »', 'le 24 décembre', B), ('repeat', 'Le « vous avez la monnaie de 10 000 ? »', '', R)]
    slides = [dict(kicker='Collection décembre', title='Les 7 clients <span class="hl">de décembre</span>',
                   body='Tous les vendeurs ont eu au moins 5 de ces clients en décembre.',
                   vis=pic(15, 640, '50% 30%', -2, R))]
    for k, (i, name, sub, col) in enumerate(clients, 1):
        card = (f'<div class="cardh" style="background:{col};color:{C}"><div class="glab">Client n°{k}</div>{center(ic(i, 260, C))}'
                f'<div class="gtx" style="font-size:52px">{fr(name)}</div>' + (f'<div class="gtx" style="opacity:.85">({fr(sub)})</div>' if sub else '') + '</div>')
        slides.append(dict(kicker=f'Client {k} / 7', title=fr(name), vis=card, fs=72))
    slides.append(dict(kicker='Client 7 / 7 · le plus rare', title='Le client parfait',
                       vis=f'<div class="cardh" style="background:{C};color:{N};border:6px solid {B}"><div class="glab" style="color:{B}">Client n°7</div>'
                           f'{center(ic("star", 260, R))}<div class="gtx" style="font-size:52px">Répond, paie, dit merci.</div>'
                           f'<div class="gtx" style="color:{B}">Plus rare qu’un taxi vide à 18 h.</div></div>', fs=90, cta='Tague un vendeur'))
    s.append(carousel(f'{d}_08h30_IG', slides))

    tips = [(1, '50% 35%', 'Lumière du matin', B), (2, '50% 45%', 'Fond simple', R), (3, '55% 45%', 'Détail + main', N)]
    slides = []
    for k, (n, pos, t, col) in enumerate(tips, 1):
        slides.append(dict(kicker=f'Astuce {k} / 3', title=f'{k}. {t}', vis=pic(n, 760, pos, -2 if k % 2 else 2, col), fs=96))
    slides.append(dict(kicker='À retenir', title='Une belle photo vend. <span class="hl">Une livraison fiable fait revenir.</span>',
                       vis=pic(6, 600, '50% 35%', 2, B), cta='Poste ta photo en commentaire', fs=88))
    s.append(carousel(f'{d}_12h00_FB', slides))

    s.append(post(f'{d}_13h00_IG-cover', 'Reel · conseil vendeur', '« Vu » à 10 h. Pas de réponse à 18 h. <span class="hl">Voici quoi écrire.</span>', '',
                  pic(14, 600, '50% 30%', -2, R) + G.bubbles([('Relance 1 : utile', 'r'), ('Relance 2 : pratique', 'r'), ('Relance 3 : clôture', 'r')], big=True)
                  + f'<div class="center"><span class="stamp" style="color:{R};border-color:{R}">Jamais : « ??? »</span></div>',
                  '', bg=L, story=True, fs=100))

    s.append(post(f'{d}_19h30_FB', 'Dunesday · 18 décembre', '<span class="hl">A ou D ?</span>', '', posters(),
                  'Écris A ou D, et raconte ton Doomsday', fs=130))

    st = [dict(kicker='Sondage', title='Le quartier le plus compliqué pour trouver une adresse ?', bg=R, zone='Sondage : Odza / Nkoabang', fs=110,
               vis=pic(11, 900, '50% 40%', -2, S)),
          dict(kicker='Quiz', title='Combien de portails noirs dans une rue de Mendong ?', bg=N, zone='Quiz · bonne réponse : On a arrêté de compter', fs=104,
               vis=center(gates(4, 2, 860))),
          dict(kicker='Curseur', title='« Je suis à côté » : ton niveau de stress ?', bg=B, zone='Curseur de stress', fs=116,
               vis=pic(14, 900, '50% 30%', 2, N)),
          dict(kicker='Question', title='La pire indication d’adresse de ton quartier ?', bg=N, zone='Boîte à questions', fs=110,
               vis=pic(12, 900, '50% 35%', -2, B))]
    s.append('\n'.join(story_block(f'{d}_20h30_IG-story-{k}', x) for k, x in enumerate(st, 1)))
    return page('Mardi 8 décembre', '\n'.join(s))


# ================================================================== MERCREDI 9
def mercredi():
    d, s = D['me'], []
    gestes = [(18, '50% 50%', 'Sac fermé, toujours.'), (15, '50% 40%', 'Vêtements et perruques dans un sachet fermé.'),
              (8, '50% 40%', 'Plats dans un sac isotherme séparé.'), (2, '50% 40%', 'Vendeur : un emballage soigné fait partie de l’expérience.')]
    slides = []
    for k, (src, pos, t) in enumerate(gestes, 1):
        vis = pic(src, 580 if k > 1 else 520, pos, -2 if k % 2 else 2, [B, R, N, B][k - 1])
        slides.append(dict(kicker=f'Geste {k} / 4', title=('Saison sèche : <span class="hl">4 gestes pour un colis propre</span>' if k == 1 else fr(t)),
                           body=fr(t) if k == 1 else '', vis=vis, fs=76 if k == 1 else 70,
                           cta='Partage ton astuce d’emballage' if k == 4 else ''))
    s.append(carousel(f'{d}_07h30_FB', slides))

    s.append(post(f'{d}_08h00_IG-cover', 'Reel', 'Elle vend. Il livre. <span class="hl">Les clients sont contents.</span>', '',
                  pic(5, 1080, '45% 40%', -2, N), '', bg=B, fg=C, story=True, fs=104))

    s.append(post(f'{d}_12h30_FB', 'Ton plan anti-rush', 'Ton plan <span class="hl">anti-rush</span>', 'Toi, tu continues à vendre.',
                  G.steps(['Tu nous envoies la commande sur WhatsApp', 'On récupère et on livre ton client', 'On encaisse et on te reverse'], B)
                  + pic(5, 330, '45% 35%', -2, B), WA, fs=90))

    s.append(post(f'{d}_13h00_IG-cover', 'Reel · Yaoundé', '« C’est le <span class="hl">portail noir</span>. »', '',
                  pic(6, 1080, '40% 40%', 2, R), '', bg=N, fg=C, story=True, fs=130))

    s.append(post(f'{d}_19h00_FB', 'Complète la phrase', f'En décembre à Yaoundé, le vrai cadeau c’est<span style="color:{S}">…</span>', '',
                  pic(20, 640, '50% 40%', -2, N), 'Complète la phrase en commentaire', bg=R, fg=C, fs=100))

    av = [(6, 'Messages', 13), (11, 'Course à Odza', 11), (14, 'Cliente ratée', 14), (20, 'Pas de live', 12)]
    ap = [(9, 'Commandes envoyées', 'send'), (17, 'Live', 'video'), (19, 'Fonds reçus', 'cash')]
    slides = [dict(kicker='Personnage inspiré de vraies vendeuses', title='Mireille, vendeuse de perruques <span class="hl">à Essos</span>',
                   body='Mireille vendait bien. Elle était juste toujours en retard sur sa propre vie.',
                   vis=pic(14, 560, '50% 30%', -2, R), fs=80)]
    for h, t, i in av:
        slides.append(dict(kicker='Avant', title=f'{h} h · {t}', vis=pic(i, 720, '50% 35%', -2, R, sticker=clock(h % 12, 0, 240, C, N, R)), fs=104, bg=L))
    slides.append(dict(kicker='Après', title=f'9 h · Commandes envoyées<br><span class="hl">17 h · Live</span>',
                       vis=center(clock(9, 0, 380, C, N, B) + clock(5, 0, 380, C, N, B)), fs=96, bg=B, fg=C))
    slides.append(dict(kicker='Après', title='19 h · Fonds reçus', vis=pic(9, 720, '50% 50%', 2, N, sticker=clock(7, 0, 240, C, N, B)), fs=104, bg=B, fg=C))
    slides.append(dict(kicker='La fin', title='Mireille n’a pas vendu plus en travaillant plus. <span class="hl">Elle a arrêté de courir.</span>',
                       vis=pic(10, 560, '50% 30%', 2, B), cta='Dis « avant » ou « après » en commentaire', fs=80))
    s.append(carousel(f'{d}_20h30_IG', slides))
    return page('Mercredi 9 décembre', '\n'.join(s))


# ================================================================== JEUDI 10
def jeudi():
    d, s = D['je'], []
    regles = [('Montant exact annoncé', 9), ('Appoint ou Mobile Money', 13), ('Confirmation vocale', 10), ('Trace écrite', 3)]
    slides = [dict(kicker='Paiement à la livraison', title='4 règles pour éviter <span class="hl">les histoires</span>',
                   body='« Vous avez la monnaie de 10 000 ? »', vis=pic(9, 600, '50% 50%', -2, B, sticker=bill(300)), fs=88)]
    for k, (t, i) in enumerate(regles, 1):
        slides.append(dict(kicker=f'Règle {k} / 4', title=t, fs=100,
                           vis=pic(i, 560 if k == 4 else 700, '50% 45%', -2 if k % 2 else 2, B, sticker=f'<span class="giant" style="color:{R};font-size:200px;text-shadow:0 10px 24px rgba(10,61,87,.3)">{k}</span>')
                           + ('<div class="body" style="font-weight:700;color:#1690C1">Avec FS Express, on encaisse pour toi et on te reverse.</div>' if k == 4 else ''),
                           cta='Ajoute ta règle en commentaire' if k == 4 else ''))
    s.append(carousel(f'{d}_07h00_FB', slides))

    s.append(post(f'{d}_08h30_IG-cover-MODELE', 'Témoignage client', 'Sa première phrase forte, <span class="hl">mot pour mot</span>',
                  'Prénom · activité · quartier', slot('le commerçant, cadré à la taille', 980, dark=True), '', bg=N, fg=C, story=True, fs=96))

    codes = [('TAXIOK', 'le taxi accepte ta direction'), ('ZEROPOUSS', 'tes chaussures restent blanches'),
             ('CLIENTPAYE', 'il paie sans négocier'), ('WARDAVIDE', 'Warda sans bouchon à 18 h')]
    crt = ('<div class="crt"><div class="h">CODES DE TRICHE · YAOUNDÉ ÉDITION</div>'
           + ''.join(f'<div class="r"><b>{c}</b><span>{fr(t)}</span></div>' for c, t in codes)
           + '<div class="r win"><b>JEDELEGUE</b><span>tes colis partent sans toi (le seul qui marche vraiment)</span></div></div>')
    s.append(post(f'{d}_12h30_FB', 'GTA VI est sorti', 'Les codes de triche pour survivre <span class="hl">à décembre</span>', '', crt,
                  'Invente ton code en commentaire', fs=76))

    objets = ['Batterie externe', 'Carnet de reçus', 'Monnaie', 'Sachets', 'Sac isotherme', 'Ta commande']
    s.append(post(f'{d}_13h00_IG-cover', 'Reel · coulisses', 'On a vidé le sac d’un livreur. <span class="hl">Le dernier objet est le plus important.</span>', '',
                  pic(18, 520, '50% 50%', -2, B) + G.cards([(i, t, c, C) for (i, c), t in zip([('battery', B), ('book', N), ('cash', B), ('lock', N), ('box', B), ('star', R)], objets)], cols=2, h=170),
                  '', bg=L, story=True, fs=80))

    s.append(post(f'{d}_19h30_FB', 'Demain, le tirage', 'Fiers de <span class="hlb">nos Lionnes</span>',
                  '2 victoires face à la Turquie · Valentine Nguele, meilleure entraîneuse d’Afrique 2026. Demain : le tirage. On est derrière vous.',
                  center(lioness(470)), 'Donne ton pronostic', bg=R, fg=C, fs=110))

    heros = [(None, 'La couturière de Mokolo', 'Coudre une tenue de fête en 24 h', 'Livrer elle-même à l’autre bout de la ville', B),
             (7, 'Le restaurateur', 'Nourrir tout un quartier', 'Le samedi midi', R),
             (1, 'La vendeuse en live', 'Vendre 30 articles en 1 h', '30 livraisons à faire après', N),
             (20, 'Le particulier', 'Trouver le cadeau parfait', 'La tante est à Nkoabang', B)]
    slides = [dict(kicker='Avengers Doomsday sort le 18', title='Les Avengers du commerce <span class="hl">camerounais</span>',
                   body='Les vrais héros sont déjà à Yaoundé.', vis=pic(21, 600, '50% 40%', -2, R), fs=96)]
    for k, (i, n, p, f, col) in enumerate(heros, 1):
        top = (f'<img src="{img(i)}" alt="" style="width:100%;height:300px;object-fit:cover;object-position:50% 15%;border-radius:26px;border:8px solid {C};box-sizing:border-box">'
               if i else center(ic('scissors', 200, C)))
        card = (f'<div class="cardh" style="background:{col};color:{C}"><div class="glab">Héros {k} / 4</div>{top}'
                f'<div class="glab">Pouvoir</div><div class="gtx">{fr(p)}</div><div class="gauge"><i style="width:95%"></i></div>'
                f'<div class="glab">Faiblesse</div><div class="gtx">{fr(f)}</div><div class="gauge"><i style="width:30%;background:{R if col != R else N}"></i></div></div>')
        slides.append(dict(kicker='Carte de héros', title=fr(n), vis=card, fs=84))
    slides.append(dict(kicker='Le dernier mot', title='Même les héros ont besoin <span class="hl">d’une équipe.</span>',
                       vis=pic(17, 620, '50% 40%', 2, B), cta='Tague un héros', fs=96))
    s.append(carousel(f'{d}_20h30_IG', slides))
    return page('Jeudi 10 décembre', '\n'.join(s))


# ================================================================== VENDREDI 11
def vendredi():
    d, s = D['ve'], []
    s.append(post(f'{d}_07h30_FB-MODELE', 'Pourquoi FS Express existe', 'Citation courte du fondateur <span class="hl">(facultative)</span>', '',
                  slot('le fondateur avec l’équipe, ou une photo des débuts', 760), 'Laisse un mot à l’équipe', fs=76))

    items = ['Stock', 'Photos', 'Prix affichés', 'Livraison claire', 'Réponses rapides', 'Paiement', 'Livreur prévenu']
    def chk_list(done):
        rows = []
        for k, t in enumerate(items, 1):
            on = k <= done
            box = (f'<span class="box" style="border-color:{R};background:{R if on else C};display:flex;align-items:center;justify-content:center">'
                   + (ic('check', 40, C) if on else '') + '</span>')
            rows.append(f'<div class="chk" style="font-size:44px;{"font-weight:800" if k == done else "opacity:.75" if not on else ""}">{box}<span>{k}. {t}</span></div>')
        return '<div class="checks" style="gap:22px">' + ''.join(rows) + '</div>'
    slides = [dict(kicker='Noël dans 13 jours', title='Ton e-shop est-il prêt <span class="hl">pour Noël ?</span>',
                   vis=f'<div class="giant" style="color:{R};font-size:300px">J-13</div>', fs=96)]
    for k in range(1, 8):
        slides.append(dict(kicker=f'Checklist · {k} / 7', title=items[k - 1], vis=chk_list(k), fs=100,
                           body='Combien tu en as coché ?' if k == 7 else '', cta='Enregistre et dis ton score' if k == 7 else ''))
    s.append(carousel(f'{d}_08h00_IG', slides))

    meme = (f'<div style="display:flex;flex-direction:column;gap:18px;width:100%">'
            f'<div style="position:relative">{photo("agent-pouce@2x.jpg", 320, "50% 25%")}<span class="pill" style="background:#1690C1;left:24px;bottom:24px;top:auto">LE PLAN : soirée à Bastos, 20 h</span></div>'
            f'<div style="position:relative">{photo(img(11), 320, "50% 45%")}<span class="pill" style="background:#93241E;left:24px;bottom:24px;top:auto">LA RÉALITÉ : Warda, 21 h, batterie 4 %</span>'
            f'<span class="abs" style="right:24px;top:24px;background:{C};border-radius:16px;padding:10px 14px;display:flex;gap:10px;align-items:center;font:900 34px Archivo;color:{R}">{ic("battery", 50, R)}4 %</span></div></div>')
    s.append(post(f'{d}_12h00_FB', 'Vendredi soir à Yaoundé', 'Le plan <span class="hl">contre la réalité</span>', '', meme,
                  'Dis-nous où était ton bouchon', fs=76))

    mois = ['JANV.', 'FÉVR.', 'MARS', 'AVR.', 'MAI', 'JUIN', 'JUIL.', 'AOÛT', 'SEPT.', 'OCT.', 'NOV.', 'DÉC.']
    imgs = [16, 2, 4, 10, 8, 12, 5, 11, 19, 15, 21, 20]
    tiles = '<div class="months">' + ''.join(
        f'<div style="background-image:url({img(i)});background-position:50% 35%"><b>{m}</b></div>' for m, i in zip(mois, imgs)) + '</div>'
    s.append(post(f'{d}_13h00_IG-cover', 'Reel · bilan 2026', 'Un jour au hasard de chaque mois <span class="hl">de notre année 2026</span>', '',
                  tiles, '', bg=N, fg=C, story=True, fs=96))

    group = ('<div class="recap">' + ''.join(f'<div class="rrow"><b>{k}</b><span>Équipe à compléter</span></div>' for k in ['Cameroun', 'Adversaire 1', 'Adversaire 2', 'Adversaire 3']) + '</div>')
    s.append(post(f'{d}_18h30_FB-MODELE', 'Mondial 2027 · tirage', 'Le groupe <span class="hlb">des Lionnes</span>', 'On y croit !',
                  center(lioness(200)) + group, 'Pronostic en commentaire', bg=R, fg=C, fs=110))

    q = ['La pire excuse d’un client pour ne pas payer ?', 'Ta commande la plus bizarre de l’année ?', 'Le moment où tu as failli tout arrêter ?']
    curtain = (f'<svg width="760" height="460" viewBox="0 0 760 460"><rect width="760" height="40" rx="10" fill="{S}"/>'
               + ''.join(f'<path d="M{x} 40 q30 200 0 420 h60 q-30 -220 0 -420z" fill="{R if i % 2 else "#5E1712"}"/>' for i, x in enumerate(range(0, 760, 60)))
               + f'<rect x="250" y="150" width="260" height="220" rx="20" fill="{N}"/><text x="380" y="285" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="54" fill="{C}">Anonyme</text></svg>')
    s.append('\n'.join(story_block(f'{d}_20h30_IG-story-{k}',
                                   dict(kicker='Vendredi confessions · anonyme garanti', title=t, bg=N, zone='Boîte à questions', fs=110, vis=center(curtain)))
                       for k, t in enumerate(q, 1)))
    return page('Vendredi 11 décembre', '\n'.join(s))


# ================================================================== SAMEDI 12
def samedi():
    d, s = D['sa'], []
    s.append(post(f'{d}_08h00_FB-MODELE', 'Ce message nous a fait plaisir', 'Merci <span class="hl">à vous.</span>', '',
                  f'<div class="phone">{slot("capture réelle, nom et numéro masqués, avec accord", 576, icon="image")}</div>'
                  f'<div class="abs" style="right:170px;top:560px;transform:rotate(12deg)">{ic("heart", 140, R)}</div>',
                  'Partage ton plus beau compliment client', bg=L, fs=110))

    split = (f'<div class="center"><span class="money" style="font-size:64px">10:00</span></div>'
             f'<div class="duo">{pic(2, 700, "50% 35%", -2, B)}{pic(11, 700, "50% 40%", 2, R)}</div>'
             f'<div class="duo"><span class="pill" style="position:static;background:#1690C1;text-align:center">Elle : 0 course</span><span class="pill" style="position:static;text-align:center;background:#93241E">Sa commande : livrée</span></div>')
    s.append(post(f'{d}_09h00_IG-cover', 'Reel · samedi', 'Samedi 10 h. <span class="hl">Elle vend, la commande roule.</span>', '',
                  split, '', bg=N, fg=C, story=True, fs=96))

    s.append(post(f'{d}_13h00_FB-MODELE', 'Résultats du sondage', 'Le podium des quartiers les plus <span class="hl">compliqués à livrer</span>',
                  'Les meilleures indications : « Après le manguier… » (à remplacer par vos vraies réponses)', center(podium(800)),
                  'Défends ton quartier en commentaire', fs=78))

    entries = [('« Je suis à côté »', 'Je suis à 5 km.'), ('« J’arrive »', 'Je n’ai pas encore pris ma douche.'),
               ('« Le livreur peut attendre 5 minutes »', '40 minutes.'), ('« Je vous rappelle »', 'Vous ne me reverrez plus.'),
               ('« C’est combien le dernier prix ? »', 'Je viens de voir le prix et je veux le diviser par deux.')]
    slides = [dict(kicker='Dictionnaire officieux', title='Traduction camerounaise <span class="hl">des messages clients</span>',
                   body='Petit dictionnaire pour les vendeurs qui débutent.', vis=pic(13, 560, '50% 50%', -2, B), fs=96)]
    for k, (w, t) in enumerate(entries, 1):
        slides.append(dict(kicker=f'Entrée {k} / 5', title=fr(w), fs=86,
                           vis=f'<div class="dict"><div class="g">expr. client · se traduit par :</div><div class="d">{fr(t)}</div></div>',
                           cta='Ajoute ta traduction en commentaire' if k == 5 else ''))
    s.append(carousel(f'{d}_13h30_IG', slides))

    s.append(post(f'{d}_19h30_FB', 'Dune Partie Trois · 18 décembre', 'L’ÉPICE DOIT CIRCULER. <span class="hl">TES COMMANDES AUSSI.</span>', '',
                  center(desert(840)), 'Dis-nous si tu vas le voir', bg=N, fg=C, fs=80))

    s.append(post(f'{d}_20h30_IG-cover', 'Reel · bêtisier', 'Ce que vous n’avez pas vu <span class="hl">dans nos vidéos cette semaine.</span>', '',
                  pic(19, 1080, '45% 30%', -2, R, sticker=clap(300)), '', bg=L, story=True, fs=96))
    return page('Samedi 12 décembre', '\n'.join(s))


# ================================================================== DIMANCHE 13
def dimanche():
    d, s = D['di'], []
    moments = ['Un gâteau : un anniversaire', 'Une tenue : le mariage de samedi', 'Un colis : « Bonne fête maman »', 'Un plat : le dimanche en famille']
    slides = [dict(kicker='J-12 avant Noël', title='En décembre, on ne livre pas des colis. <span class="hl">On livre des moments.</span>',
                   vis=pic(20, 620, '50% 40%', -2, R), fs=88)]
    mvis = [center(cake(560)), pic(15, 720, '50% 30%', 2, B), pic(6, 720, '50% 35%', -2, R), pic(22, 720, '50% 40%', 2, N)]
    for k, m in enumerate(moments, 1):
        slides.append(dict(kicker=f'Moment {k} / 4', title=fr(m), vis=mvis[k - 1], fs=76,
                           cta='Dis-nous à qui tu vas faire une surprise' if k == 4 else ''))
    s.append(carousel(f'{d}_09h00_FB', slides))

    slides = [dict(kicker='Vendredi confessions', title='Vos confessions, <span class="hl">nos réponses</span>',
                   body='Vous nous avez tout dit vendredi. On a lu. On a ri. On a eu mal pour vous.', vis=center(ic('chat', 320, B)), bg=N, fg=C, fs=104)]
    for k in range(1, 5):
        slides.append(dict(kicker=f'Confession {k} / 4', title='Confession anonyme', bg=N, fg=C, fs=80,
                           vis='<div style="display:flex;flex-direction:column;gap:30px;width:100%">'
                               '<div class="conf">Texte réel de la confession, reçu vendredi (anonyme)</div>'
                               '<div class="rep">Réponse de FS Express, drôle ou empathique</div></div>'))
    slides.append(dict(kicker='Le conseil de la semaine', title='Pour la situation <span class="hl">la plus courante</span>', bg=N, fg=C, fs=96,
                       vis='<div class="rep" style="align-self:flex-start;width:100%">Conseil à écrire d’après les réponses reçues</div>',
                       cta='Dis-nous laquelle tu as vécue'))
    s.append(carousel(f'{d}_10h00_IG-MODELE', slides))

    lines = [('Commandes reçues', ''), ('Livrées', ''), ('Annulées', '(pourquoi ?)'), ('Encaissé', 'F'), ('Produit star', '')]
    sheet = ('<div class="sheet">' + ''.join(f'<div class="l">{t}<span></span><em>{fr(x)}</em></div>' for t, x in lines) + '</div>')
    s.append(post(f'{d}_13h00_FB', 'Capture et remplis chaque dimanche', 'Mon bilan <span class="hl">de la semaine</span>', '', sheet,
                  'Enregistre le post', fs=110))

    slides = [dict(kicker='Le commerçant de la semaine', title='Prénom, activité, <span class="hl">quartier</span>', vis=slot('portrait sur son lieu de travail', 700), fs=96),
              dict(kicker='Ses débuts', title='Comment tout a commencé', vis=slot('sa boutique ou son atelier', 700), fs=96),
              dict(kicker='Son produit phare', title='Ce qu’il faut lui acheter', vis=slot('le produit, en gros plan', 700), fs=96),
              dict(kicker='Son conseil', title='Son conseil aux vendeurs : …', vis=f'<div class="rep" style="align-self:flex-start;width:100%">Ses mots, recueillis à l’interview</div>', fs=96),
              dict(kicker='Où le trouver', title='Va le <span class="hl">soutenir</span>', vis=G.cards([('pin', 'Adresse ou quartier', B, C), ('chat', 'Page ou numéro', N, C)], cols=2, h=320),
                   fs=110, cta='Va soutenir ce commerçant')]
    s.append(carousel(f'{d}_13h30_IG-MODELE', slides))

    days = ['L', 'M', 'M', 'J', 'V', 'S', 'D']
    cells = ''.join(f'<span class="h">{x}</span>' for x in days) + '<span class="e"></span>'
    for n in range(1, 32):
        cls = 'pk' if 19 <= n <= 24 else 'td' if n == 13 else 'x' if n == 25 else ''
        cells += f'<span class="{cls}">{n}</span>'
    s.append(post(f'{d}_19h00_FB', 'Décembre 2026', '19 → 24 décembre : <span class="hl">le pic de Noël</span>', 'Commence avant le rush.',
                  f'<div class="cal">{cells}</div>', WA, fs=92))

    s.append(post(f'{d}_20h30_IG-cover', 'Reel · Noël', 'C’EST <span class="hl">L’HEURE</span>', '13 décembre. Chez les vendeurs de Yaoundé, c’est l’heure.',
                  center(garland(960)) + pic(20, 900, '50% 40%', 2, R), '', bg=N, fg=C, story=True, fs=150))
    return page('Dimanche 13 décembre', '\n'.join(s))


PAGES = {'1-lundi': lundi, '1b-calques-mission': overlays, '2-mardi': mardi, '3-mercredi': mercredi, '4-jeudi': jeudi,
         '5-vendredi': vendredi, '6-samedi': samedi, '7-dimanche': dimanche}

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'html'), exist_ok=True)
    for k, fn in PAGES.items():
        open(os.path.join(HERE, 'html', f'{k}.html'), 'w', encoding='utf-8').write(fn())
        print('ok', k)
