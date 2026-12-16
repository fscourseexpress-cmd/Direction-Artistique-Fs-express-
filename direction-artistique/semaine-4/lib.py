# Système visuel v3 « relief » de FS Express (semaine du 14 au 20 décembre 2026).
# Charte : bleu #1690C1, rouge #93241E, bleu nuit #0A3D57, blanc cassé #FBFBF8 (+ bleu pâle et bleu clair).
# Titres Archivo 900, texte Inter, logo sur blanc en haut à gauche, un seul appel à l'action.
# Nouveautés v3 : personnes détourées qui sortent de leur cadre, objets en volume, grain, grands chiffres en contour,
# ticket de compte à rebours (J-11 → J-5) sur chaque visuel. Le texte ne passe jamais sur une photo.
import os, re, math
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
B, R, N, C, L, S = '#1690C1', '#93241E', '#0A3D57', '#FBFBF8', '#E8F6FC', '#7CCBEA'
DK = '#06283A'   # bleu nuit profond (ombres, fonds de nuit)
RD = '#6E1A15'   # rouge profond (faces d'ombre des objets)

ICONS = open(os.path.join(HERE, '..', 'semaine-2', 'v2', 'icons-defs.html'), encoding='utf-8').read()
EXTRA = {
    'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
    'home': '<path d="M3 10l9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    'tag': '<path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>',
    'video': '<path d="M23 7l-7 5 7 5V7z"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
    'heart': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    'sun': '<circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/>',
    'moon': '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    'bag': '<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/>',
    'list': '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    'cross': '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
    'school': '<path d="M2 10l10-6 10 6-10 6z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
    'fuel': '<path d="M3 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18M3 22h12M15 9h2a2 2 0 0 1 2 2v6a1 1 0 0 0 2 0V8l-3-3"/><rect x="6" y="5" width="6" height="5"/>',
    'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4L8.1 15.9M14.5 14.5L20 20M8.1 8.1L12 12"/>',
    'mic': '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v2a7 7 0 0 1-14 0v-2M12 19v3"/>',
    'whatsapp': '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.5A8.4 8.4 0 1 1 21 11.5z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1-1.6-2-1-1 1c-1-.4-2.4-1.8-2.9-2.9l1-1-1-2z"/>',
    'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>',
    'camera': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
    'help': '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
}
SYMS = ''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
               f'stroke-linecap="round" stroke-linejoin="round">{v}</symbol>' for k, v in EXTRA.items())

ASSETS = {1: 'vendeuse-photo-robe', 2: 'vendeuse-emballe', 3: 'etiquette-colis', 4: 'livreur-sac', 5: 'livreur-remise-commercant',
          6: 'livreur-remise-portail', 7: 'chef-sac', 8: 'cuisine-remise-livreur', 9: 'billets-main', 10: 'vendeuse-telephone',
          11: 'livreur-moto-taxis', 12: 'livreur-pluie', 13: 'telephone-appel-colis', 14: 'vendeuse-stress', 15: 'vendeuse-remise-sac',
          16: 'livreurs-tablette', 17: 'equipe-reunion', 18: 'sac-casque-colis', 19: 'vendeur-video', 20: 'famille-cadeau',
          21: 'marche-remise', 22: 'chef-barquettes'}
ASSETS.update({23: 'grace-stress', 24: 'livreur-encaisse', 25: 'livraison-tablette', 26: 'equipe-formation', 27: 'telephone-suivi'})
SRC = os.path.join(HERE, '..', 'semaine-3', 'assets')
SRC4 = os.path.join(HERE, 'assets', 'photos')  # photos ajoutées en semaine 4 (nouvelle actrice, etc.), préparées par prep_photos.py
_SZ = {}


def size(n):
    if n not in _SZ:
        _SZ[n] = Image.open(os.path.join(SRC4 if n >= 23 else SRC, f'{n:02d}-{ASSETS[n]}.jpg')).size
    return _SZ[n]


def orig(n):
    if n >= 23:
        return f'../assets/photos/{n:02d}-{ASSETS[n]}.jpg'
    return f'../../semaine-3/assets/{n:02d}-{ASSETS[n]}.jpg'


def cutp(n):
    return f'../assets/detoure-plein/{n:02d}-{ASSETS[n]}.png'


def cutc(n):
    return f'../assets/detoure/{n:02d}-{ASSETS[n]}.png'


def ic(name, size=96, color=N, sw=None):
    st = f';stroke-width:{sw}' if sw else ''
    return f'<svg class="ic" width="{size}" height="{size}" style="color:{color}{st}"><use href="#i-{name}"/></svg>'


def _txt(s):
    s = re.sub(r' ([?!:;»])', '\u202f\\1', s)
    s = re.sub(r'« ', '«\u202f', s)
    s = re.sub(r'(\d) (h|F|min|%|km|m)\b', '\\1\u00a0\\2', s)
    s = re.sub(r'\bh (\d)', 'h\u00a0\\1', s)
    s = re.sub(r'\b(\d+) (\d{3})\b', '\\1\u00a0\\2', s)
    s = re.sub(r'([\wÀ-ÿ’]+(?:-[\wÀ-ÿ’]+)+)', r'<span style="white-space:nowrap">\1</span>', s)
    return s


def fr(s):
    """Typographie française : espaces fines insécables, mots composés et heures jamais coupés. Les balises restent intactes."""
    parts = re.split(r'(<[^>]+>)', s)
    return ''.join(x if x.startswith('<') else _txt(x) for x in parts)


# ------------------------------------------------------------------ photos en relief
def pop(n, w, h, top, zoom=1.0, ox=0.5, tilt=0.0, plate=B, tag='', tagbg=R, tagside='l', fill=None, gray=False,
        border=14, radius=40, plate_dx=22, plate_dy=18, shadow=True, extra=''):
    """Cadre photo dont la personne détourée sort par le haut.
    w, h : taille intérieure du cadre ; top : pixels de photo (à l'échelle) au-dessus du cadre, rendus seulement là où il y a la personne.
    fill : couleur unie à la place de la photo d'origine (effet « autocollant »)."""
    w0, h0 = size(n)
    s = zoom * w / w0
    dw, dh = w0 * s, h0 * s
    left = -(dw - w) * ox
    top = min(top, dh - h)
    filt = 'filter:grayscale(.85) brightness(.9);' if gray else ''
    inner = (f'<div class="pp-fill" style="background:{fill}"></div>' if fill else
             f'<img src="{orig(n)}" alt="" style="left:{left:.0f}px;top:{-top:.0f}px;width:{dw:.0f}px;height:{dh:.0f}px;{filt}">')
    t = (f'<span class="ptag {"r" if tagside == "r" else ""}" style="background:{tagbg}">{fr(tag)}</span>' if tag else '')
    pl = (f'<div class="pp-plate" style="top:{top}px;background:{plate};transform:translate({plate_dx}px,{plate_dy}px) rotate(2.5deg);border-radius:{radius + 6}px"></div>'
          if plate else '')
    return (f'<div class="pp" style="width:{w + 2 * border}px;height:{h + top + 2 * border}px;transform:rotate({tilt}deg)">{pl}'
            f'<div class="pp-frame{" sh" if shadow else ""}" style="top:{top}px;width:{w + 2 * border}px;height:{h + 2 * border}px;border-width:{border}px;border-radius:{radius}px">{inner}</div>'
            f'<div class="pp-cut" style="left:{border}px;top:0;width:{w}px;height:{h + top + border * 0}px">'
            f'<img src="{cutp(n)}" alt="" style="left:{left:.0f}px;top:0;width:{dw:.0f}px;height:{dh:.0f}px;{filt}"></div>{t}{extra}</div>')


def cut(n, h, flip=False, shadow=True, gray=False, style='', fade=None):
    """Personne détourée libre (sans cadre), hauteur h."""
    f = 'transform:scaleX(-1);' if flip else ''
    g = 'grayscale(.85) brightness(.9) ' if gray else ''
    sh = 'drop-shadow(0 26px 30px rgba(6,40,58,.45))' if shadow else ''
    m = (f'-webkit-mask-image:linear-gradient(180deg,#000 {fade}%,transparent 98%);mask-image:linear-gradient(180deg,#000 {fade}%,transparent 98%);' if fade else '')
    return f'<img class="cutf" src="{cutc(n)}" alt="" style="height:{h}px;{f}filter:{g}{sh};{m}{style}">'


# ------------------------------------------------------------------ objets en volume (SVG maison)
def parcel(w=300, face=B, tape=R, label=True):
    """Colis en perspective isométrique avec ruban FS Express."""
    lab = (f'<rect x="118" y="150" width="64" height="40" rx="5" fill="{C}" transform="skewY(26) translate(0,-52)"/>' if label else '')
    return (f'<svg class="obj" width="{w}" height="{int(w * 0.95)}" viewBox="0 0 300 285" fill="none">'
            f'<ellipse cx="150" cy="268" rx="120" ry="14" fill="{DK}" opacity=".25"/>'
            f'<path d="M150 20 L280 80 L150 140 L20 80 Z" fill="{S}"/>'
            f'<path d="M20 80 L150 140 L150 270 L20 210 Z" fill="{face}"/>'
            f'<path d="M280 80 L150 140 L150 270 L280 210 Z" fill="{N}"/>'
            f'<path d="M85 50 L215 110 L215 130 L85 70 Z" fill="{tape}"/>'
            f'<path d="M215 110 L215 240 L230 233 L230 103 Z" fill="{RD}"/>'
            f'<path d="M150 140 L150 270" stroke="{DK}" stroke-width="2" opacity=".3"/>'
            f'<path d="M45 130 L105 158 L105 196 L45 168 Z" fill="{C}"/><path d="M55 145 L95 163 M55 157 L85 171" stroke="{N}" stroke-width="5" stroke-linecap="round"/>'
            f'{lab if False else ""}</svg>')


def clock(h, m=0, w=220, face=C, ink=N, hand=R):
    a_h = math.radians((h % 12 + m / 60) * 30 - 90)
    a_m = math.radians(m * 6 - 90)
    ticks = ''.join(f'<line x1="{100 + 74 * math.cos(math.radians(i * 30)):.1f}" y1="{100 + 74 * math.sin(math.radians(i * 30)):.1f}" '
                    f'x2="{100 + 86 * math.cos(math.radians(i * 30)):.1f}" y2="{100 + 86 * math.sin(math.radians(i * 30)):.1f}" '
                    f'stroke="{ink}" stroke-width="6" stroke-linecap="round"/>' for i in range(12))
    return (f'<svg class="obj" width="{w}" height="{w}" viewBox="0 0 210 210"><circle cx="106" cy="108" r="96" fill="{DK}" opacity=".35"/>'
            f'<circle cx="100" cy="100" r="96" fill="{face}" stroke="{ink}" stroke-width="9"/>{ticks}'
            f'<line x1="100" y1="100" x2="{100 + 44 * math.cos(a_h):.1f}" y2="{100 + 44 * math.sin(a_h):.1f}" stroke="{ink}" stroke-width="12" stroke-linecap="round"/>'
            f'<line x1="100" y1="100" x2="{100 + 68 * math.cos(a_m):.1f}" y2="{100 + 68 * math.sin(a_m):.1f}" stroke="{hand}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="100" cy="100" r="10" fill="{hand}"/></svg>')


def scooter(w=300, col=R, rider=N, box=B):
    return (f'<svg class="obj" width="{w}" height="{int(w * .8)}" viewBox="0 0 250 200" fill="none">'
            f'<ellipse cx="125" cy="192" rx="110" ry="8" fill="{DK}" opacity=".3"/>'
            f'<circle cx="55" cy="160" r="30" fill="{rider}"/><circle cx="55" cy="160" r="12" fill="{C}"/>'
            f'<circle cx="195" cy="160" r="30" fill="{rider}"/><circle cx="195" cy="160" r="12" fill="{C}"/>'
            f'<path d="M30 150 Q40 110 90 110 L150 110 L170 70 L190 70 L200 130 Q205 150 180 150 Z" fill="{col}"/>'
            f'<rect x="20" y="70" width="80" height="60" rx="10" fill="{box}"/><rect x="30" y="92" width="60" height="12" fill="{C}"/>'
            f'<path d="M120 110 L130 60 L165 60 L175 100" stroke="{rider}" stroke-width="22" stroke-linecap="round" fill="none"/>'
            f'<circle cx="150" cy="38" r="26" fill="{rider}"/><rect x="152" y="28" width="26" height="14" rx="6" fill="{S}"/></svg>')


def phone(inner, w=520, h=900, rot=-8, ry=14, dark=False):
    """Téléphone en perspective, écran avec contenu HTML (bulles…)."""
    scr = DK if dark else '#EEF7FB'
    return (f'<div class="phone3d" style="width:{w}px;height:{h}px;transform:perspective(1800px) rotateY({ry}deg) rotate({rot}deg)">'
            f'<div class="ph-scr" style="background:{scr}"><div class="ph-notch"></div>{inner}</div></div>')


def bub(text, side='l', small=False):
    return f'<div class="bb {"bb-r" if side == "r" else "bb-l"}{" sm" if small else ""}">{fr(text)}</div>'


def ribbon(text, bg=R, fg=C, rot=-3, size=30):
    return f'<span class="ribbon" style="background:{bg};color:{fg};transform:rotate({rot}deg);font-size:{size}px">{fr(text)}</span>'


def sticker(html, bg=C, fg=N, rot=6, size=140, round_=True):
    return (f'<div class="stk" style="background:{bg};color:{fg};transform:rotate({rot}deg);width:{size}px;height:{size}px;'
            f'border-radius:{"50%" if round_ else "28px"}">{html}</div>')


def ghost(text, size=520, color=None, x=0, y=0, op=.16, stroke=4, rot=0):
    col = color or C
    return (f'<div class="ghost" style="left:{x}px;top:{y}px;font-size:{size}px;-webkit-text-stroke:{stroke}px {col};opacity:{op};transform:rotate({rot}deg)">{text}</div>')


def blob(x, y, w, h, color, r='50%', rot=0, op=1):
    return f'<div class="blob" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{color};border-radius:{r};transform:rotate({rot}deg);opacity:{op}"></div>'


def card3(html, bg=C, fg=N, rot=0, pad=40, w=None, depth=14, edge=None):
    """Carte épaisse : un bord plein décalé donne l'épaisseur."""
    e = edge or (N if bg in (C, L, '#FFFFFF') else DK)
    ww = f'width:{w}px;' if w else ''
    return (f'<div class="c3" style="{ww}transform:rotate({rot}deg);--d:{depth}px;--e:{e}">'
            f'<div class="c3i" style="background:{bg};color:{fg};padding:{pad}px">{html}</div></div>')


# ------------------------------------------------------------------ gabarit de page
GRAIN = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")

DAYJ = {0: 'J-11', 1: 'J-10', 2: 'J-9', 3: 'J-8', 4: 'J-7', 5: 'J-6', 6: 'J-5'}
LOGO = '<div class="logo"><img src="../../semaine-1/assets/logo.jpg" alt="Logo FS Express"></div>'


def jticket(day, dark=False):
    return (f'<div class="jt{" dk" if dark else ""}"><b>{DAYJ[day]}</b><span>avant<br>Noël</span></div>')


def frame(name, day, inner, bg=C, fg=N, cta='', count='', story=False, deco='', grain=True, ctabg=None, light=True, jdark=None):
    """Un visuel. inner : contenu de la zone principale (positionnement libre ou flux).
    deco : éléments d'arrière-plan (blobs, ghost) placés sous le contenu."""
    cls = 'story' if story else 'post'
    dark = bg in (N, R, B, DK)
    jd = (not dark) if jdark is None else jdark
    lt = (f'<div class="light"></div>' if light else '')
    cnt = f'<div class="cnt" style="color:{fg}">{count}</div>' if count else ''
    pill = (f'<div class="pill" style="background:{ctabg or (R if bg != R else N)}">{ic("whatsapp", 40, C) if "687" in cta or "WhatsApp" in cta else ""}<span>{fr(cta)}</span></div>'
            if cta else '')
    gr = '<div class="grain"></div>' if grain else ''
    return (f'<section class="{cls}" data-name="{name}" style="background:{bg};color:{fg}">'
            f'<div class="bgfx">{lt}{deco}</div>'
            f'<div class="top">{LOGO}<div class="tr">{cnt}{jticket(day, jd)}</div></div>'
            f'<div class="main">{inner}</div>{pill}{gr}</section>')


def title(t, size=92, color=None, mw=None, lh=1.0, align='left'):
    mwx = f'max-width:{mw}px;' if mw else ''
    col = f'color:{color};' if color else ''
    return f'<div class="t" style="font-size:{size}px;{col}{mwx}line-height:{lh};text-align:{align}">{fr(t)}</div>'


def kick(t, color=B):
    return f'<div class="kick" style="color:{color}">{fr(t)}</div>'


def body(t, size=40, color=None, mw=None, weight=500):
    mwx = f'max-width:{mw}px;' if mw else ''
    col = f'color:{color};' if color else ''
    return f'<div class="body" style="font-size:{size}px;font-weight:{weight};{col}{mwx}">{fr(t)}</div>'


def ab(x, y, html, z=3, w=None, extra=''):
    """Élément positionné en absolu dans la zone principale (origine : coin haut gauche de .main)."""
    ww = f'width:{w}px;' if w else ''
    return f'<div class="ab" style="left:{x}px;top:{y}px;z-index:{z};{ww}{extra}">{html}</div>'


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#7d8a92;font-family:Inter,sans-serif}
.post,.story{position:relative;overflow:hidden;width:1080px;margin:0 0 40px;display:flex;flex-direction:column;isolation:isolate}
.post{height:1350px;padding:56px 60px 0}
.story{height:1920px;padding:110px 70px 0}
.bgfx{position:absolute;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.light{position:absolute;inset:0;background:radial-gradient(1100px 800px at 78% 8%,rgba(255,255,255,.16),transparent 60%),radial-gradient(900px 700px at 0% 100%,rgba(6,40,58,.20),transparent 60%)}
.grain{position:absolute;inset:0;z-index:40;pointer-events:none;background-image:url("%GRAIN%");opacity:.20;mix-blend-mode:soft-light}
.top{position:relative;z-index:30;display:flex;justify-content:space-between;align-items:center;height:118px;flex:0 0 auto}
.logo{background:#fff;border-radius:22px;padding:12px 16px;box-shadow:0 14px 30px rgba(10,61,87,.28),0 3px 0 rgba(10,61,87,.12)}
.logo img{height:80px;width:auto;display:block}
.tr{display:flex;align-items:center;gap:22px}
.cnt{font:800 26px Inter,sans-serif;letter-spacing:.08em;opacity:.8}
.jt{display:flex;align-items:center;gap:14px;background:#93241E;color:#FBFBF8;border-radius:16px;padding:10px 22px 10px 20px;transform:rotate(3deg);
  box-shadow:0 12px 26px rgba(10,61,87,.30);position:relative;-webkit-mask:radial-gradient(circle 9px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 9px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat}
.jt b{font:900 50px/1 Archivo,sans-serif;letter-spacing:-.02em}
.jt span{font:800 17px/1.1 Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;border-left:3px dashed rgba(251,251,248,.55);padding-left:12px}
.jt.dk{background:#FBFBF8;color:#93241E}
.jt.dk span{border-color:rgba(147,36,30,.4)}
.main{position:relative;z-index:10;flex:1;min-height:0;margin-top:26px}
.kick{font:800 27px Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;margin-bottom:18px}
.t{font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.035em}
.hl{background:#93241E;color:#FBFBF8;padding:0 .12em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.hlb{background:#1690C1;color:#FBFBF8;padding:0 .12em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.hln{background:#0A3D57;color:#FBFBF8;padding:0 .12em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.hlw{background:#FBFBF8;color:#0A3D57;padding:0 .12em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.ul{background:linear-gradient(transparent 72%,#7CCBEA 72%,#7CCBEA 92%,transparent 92%)}
.body{font-family:Inter,sans-serif;line-height:1.3;margin-top:18px}
.pill{position:absolute;z-index:35;left:60px;bottom:56px;display:flex;align-items:center;gap:14px;white-space:nowrap;font:900 30px/1.1 Archivo,sans-serif;color:#FBFBF8;border-radius:999px;padding:20px 34px 20px 24px;box-shadow:0 14px 30px rgba(6,40,58,.35),inset 0 -5px 0 rgba(0,0,0,.18)}
.pill .ic{flex:0 0 auto}
.story .pill{bottom:120px;left:70px}
.ab{position:absolute}
.ic{display:block}
.obj{display:block;overflow:visible}
.pp{position:relative;flex:0 0 auto}
.pp-plate{position:absolute;left:0;right:0;bottom:0;z-index:0}
.pp-frame{position:absolute;left:0;z-index:1;overflow:hidden;border-style:solid;border-color:#FBFBF8;background:#FBFBF8}
.pp-frame.sh{box-shadow:0 34px 60px rgba(6,40,58,.38),0 8px 16px rgba(6,40,58,.18)}
.pp-frame img{position:absolute;max-width:none}
.pp-fill{position:absolute;inset:0}
.pp-cut{position:absolute;z-index:2;overflow:hidden;pointer-events:none}
.pp-cut img{position:absolute;max-width:none;filter:drop-shadow(0 -2px 0 rgba(0,0,0,0))}
.ptag{position:absolute;z-index:4;left:44px;bottom:-26px;color:#FBFBF8;border-radius:999px;padding:14px 28px;font:900 32px/1.1 Archivo,sans-serif;box-shadow:0 16px 32px rgba(6,40,58,.32),inset 0 -4px 0 rgba(0,0,0,.18);white-space:nowrap}
.ptag.r{left:auto;right:44px}
.cutf{display:block}
.ghost{position:absolute;font-family:Archivo,sans-serif;font-weight:900;color:transparent;line-height:.85;letter-spacing:-.05em;white-space:nowrap}
.blob{position:absolute}
.ribbon{display:inline-block;font:900 30px/1.1 Archivo,sans-serif;padding:12px 24px;border-radius:10px;box-shadow:0 12px 24px rgba(6,40,58,.28);white-space:nowrap}
.stk{display:flex;align-items:center;justify-content:center;text-align:center;box-shadow:0 16px 30px rgba(6,40,58,.32),inset 0 -6px 0 rgba(0,0,0,.12);font:900 30px/1.05 Archivo,sans-serif}
.c3{position:relative;filter:drop-shadow(0 26px 30px rgba(6,40,58,.30))}
.c3::before{content:"";position:absolute;inset:0;transform:translate(var(--d),var(--d));background:var(--e);border-radius:36px}
.c3i{position:relative;border-radius:36px}
.phone3d{position:relative;border-radius:76px;background:#0A3D57;padding:22px;box-shadow:30px 40px 70px rgba(6,40,58,.45),inset 0 0 0 4px #1E5675,10px 10px 0 #06283A}
.ph-scr{width:100%;height:100%;border-radius:56px;overflow:hidden;padding:80px 28px 28px;display:flex;flex-direction:column;gap:18px;position:relative}
.ph-notch{position:absolute;top:22px;left:50%;transform:translateX(-50%);width:150px;height:34px;border-radius:20px;background:#0A3D57}
.bb{max-width:88%;padding:24px 30px;border-radius:30px;font:700 40px/1.22 Inter,sans-serif;box-shadow:0 8px 18px rgba(10,61,87,.14)}
.bb.sm{font-size:28px;padding:18px 22px}
.bb-l{background:#FBFBF8;color:#0A3D57;align-self:flex-start;border-bottom-left-radius:8px}
.bb-r{background:#1690C1;color:#FBFBF8;align-self:flex-end;border-bottom-right-radius:8px}
.row{display:flex;align-items:center}
.col{display:flex;flex-direction:column}
.num3{font:900 150px/0.9 Archivo,sans-serif;letter-spacing:-.05em;color:#93241E;text-shadow:6px 6px 0 #0A3D57}
.eph{display:flex;align-items:center;gap:16px}
.epb{width:150px;height:150px;border-radius:50%;background:#93241E;color:#FBFBF8;display:flex;flex-direction:column;align-items:center;justify-content:center;
  box-shadow:0 14px 30px rgba(6,40,58,.35),inset 0 -8px 0 rgba(0,0,0,.18);transform:rotate(-8deg);font:900 64px/0.9 Archivo,sans-serif}
.epb small{font:800 18px Inter,sans-serif;letter-spacing:.14em;margin-bottom:4px}
.series{font:900 30px Archivo,sans-serif;letter-spacing:.06em;text-transform:uppercase}
.quote{font:900 76px/1.06 Archivo,sans-serif;letter-spacing:-.03em}
.qm{font:900 260px/0.6 Archivo,sans-serif;color:#93241E;height:120px}
.tl{display:flex;flex-direction:column;gap:22px}
.tli{display:flex;align-items:center;gap:26px;font:700 40px/1.2 Inter,sans-serif}
.tli b{flex:0 0 150px;font:900 52px Archivo,sans-serif}
.dash{border-top:5px dashed currentColor;opacity:.35}
"""


def page(title_, sections, transparent=False):
    css = CSS.replace('%GRAIN%', GRAIN)
    bgs = '<style>html,body{background:transparent!important}</style>' if transparent else ''
    return f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{title_}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Inter:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,600;1,700&display=swap">
<style>{css}</style>{bgs}</head><body>
<div style="position:absolute;width:0;height:0;overflow:hidden">{ICONS}<svg>{SYMS}</svg></div>
{sections}
</body></html>'''
