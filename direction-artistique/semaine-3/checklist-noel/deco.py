# Ajoute des éléments de Noël (branche de sapin et boules, bonnet, cadeau, étincelles) sur les slides checklist fournies.
import math, random, sys, os
UP = '/root/.claude/uploads/5a3af03e-de4f-592a-b6f2-3d2e784927b7/'
OUT = sys.argv[1]
# fichier, numéro de slide, étape en cours, haut de la première case
SL = [('6eb56281', 2, 1, 505), ('864ec8a7', 3, 2, 505), ('d10d316d', 4, 3, 505), ('11943efd', 5, 4, 505),
      ('fab17d45', 6, 5, 505), ('14df5e3a', 7, 6, 505), ('5a7de340', 8, 7, 544)]
R, RD, B, N, C = '#93241E', '#6E1A15', '#1690C1', '#0A3D57', '#FBFBF8'

DEFS = f'''<defs>
<radialGradient id="gr" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#e2675d"/><stop offset=".45" stop-color="{R}"/><stop offset="1" stop-color="#4a100c"/></radialGradient>
<radialGradient id="gw" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#eef1f2"/><stop offset="1" stop-color="#b9c2c7"/></radialGradient>
<linearGradient id="cap" x1="0" x2="1"><stop offset="0" stop-color="#8d969b"/><stop offset=".5" stop-color="#e9edef"/><stop offset="1" stop-color="#7c858a"/></linearGradient>
<linearGradient id="hat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9453b"/><stop offset=".6" stop-color="{R}"/><stop offset="1" stop-color="#5e140f"/></linearGradient>
<radialGradient id="fur" cx="40%" cy="35%" r="80%"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#f1f3f4"/><stop offset="1" stop-color="#c8ced1"/></radialGradient>
<linearGradient id="box" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe4e6"/></linearGradient>
<linearGradient id="rib" x1="0" x2="1"><stop offset="0" stop-color="#b8342b"/><stop offset="1" stop-color="{RD}"/></linearGradient>
<filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#0A3D57" flood-opacity=".22"/></filter>
<filter id="sh2" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="2" dy="6" stdDeviation="5" flood-color="#0A3D57" flood-opacity=".28"/></filter>
</defs>'''


def branch(seed=3):
    random.seed(seed)
    g = []
    greens = ['#1d5a37', '#25693f', '#2f7a4b', '#3b8c57', '#174a2e']
    # tiges : (x0, y0, x1, y1, courbure, longueur des aiguilles)
    stems = [(1110, -30, 680, 40, 38, 48), (1110, 20, 850, 92, 22, 40), (910, 12, 760, -34, 10, 34)]
    for x0, y0, x1, y1, cv, L in stems:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + cv
        g.append(f'<path d="M{x0} {y0} Q{mx} {my} {x1} {y1}" stroke="#5b3a24" stroke-width="7" fill="none" stroke-linecap="round"/>')
        n = int(math.hypot(x1 - x0, y1 - y0) / 4.5)
        for i in range(n):
            t = i / n
            px = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1
            py = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1
            dx = 2 * (1 - t) * (mx - x0) + 2 * t * (x1 - mx); dy = 2 * (1 - t) * (my - y0) + 2 * t * (y1 - my)
            a = math.atan2(dy, dx)
            ln = L * (0.55 + 0.45 * math.sin(math.pi * min(1, t * 1.15 + .05)))
            for side in (-1, 1):
                for k in range(3):
                    aa = a + side * (0.95 + random.uniform(-.25, .25)) + (math.pi if k else 0) * 0 - side * 0.15 * k
                    l2 = ln * random.uniform(.75, 1.05)
                    ex, ey = px + math.cos(aa) * l2 - math.cos(a) * l2 * .35, py + math.sin(aa) * l2 - math.sin(a) * l2 * .35
                    g.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{random.choice(greens)}" stroke-width="{random.uniform(3.2, 4.6):.1f}" stroke-linecap="round"/>')
    under = ''.join(x.replace('stroke-width="', 'stroke-width="2.5" data-w="').replace('stroke="#', 'stroke="#0f3a22" data-c="#', 1) for x in g if x.startswith('<line'))
    return f'<g filter="url(#sh2)"><g opacity=".55" transform="translate(3 5)">{under}</g>{"".join(g)}</g>'


def ornament(x, top, y, r, kind):
    s = f'<line x1="{x}" y1="{top}" x2="{x}" y2="{y - r - 10}" stroke="#a9b0b4" stroke-width="2"/>'
    s += f'<rect x="{x - r * .28}" y="{y - r - 12}" width="{r * .56}" height="14" rx="3" fill="url(#cap)"/>'
    s += f'<path d="M{x - 6} {y - r - 12} q6 -10 12 0" stroke="#8d969b" stroke-width="2.5" fill="none"/>'
    if kind == 'r':
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gr)"/><ellipse cx="{x - r * .35}" cy="{y - r * .4}" rx="{r * .22}" ry="{r * .13}" fill="#fff" opacity=".55" transform="rotate(-35 {x - r * .35} {y - r * .4})"/>'
    else:
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gw)"/>'
        arms = ''.join(f'<g transform="rotate({k * 60} {x} {y})"><line x1="{x}" y1="{y - r * .55}" x2="{x}" y2="{y + r * .55}" stroke="{R}" stroke-width="3.5" stroke-linecap="round"/>'
                       f'<path d="M{x - 7} {y - r * .42} L{x} {y - r * .3} L{x + 7} {y - r * .42}" stroke="{R}" stroke-width="3" fill="none" stroke-linecap="round"/></g>' for k in range(3))
        s += arms
    return f'<g filter="url(#sh)">{s}</g>'


def hat(x, y, rot=-12, w=96):
    # x, y : coin haut gauche de la case
    return (f'<g transform="translate({x - 16} {y - 60}) rotate({rot} 50 50)" filter="url(#sh2)">'
            f'<path d="M8 52 C20 18 52 -2 84 6 C104 12 112 34 104 52 C96 40 84 30 70 30 C56 34 48 44 46 52 Z" fill="url(#hat)"/>'
            f'<path d="M84 6 C100 12 110 30 106 50" stroke="#5e140f" stroke-width="3" fill="none" opacity=".35"/>'
            f'<circle cx="104" cy="56" r="13" fill="url(#fur)"/>'
            f'<rect x="0" y="46" width="{w - 22}" height="22" rx="11" fill="url(#fur)"/>'
            f'<path d="M8 56 q8 -5 16 0 t16 0 t16 0 t16 0" stroke="#d4dadd" stroke-width="2" fill="none"/></g>')


def gift(x, y, w=118):
    h = w * .72
    return (f'<g filter="url(#sh)"><ellipse cx="{x + w / 2}" cy="{y + h + 22}" rx="{w * .55}" ry="8" fill="#0A3D57" opacity=".12"/>'
            f'<rect x="{x}" y="{y + 22}" width="{w}" height="{h}" rx="6" fill="url(#box)"/>'
            f'<rect x="{x - 6}" y="{y}" width="{w + 12}" height="30" rx="6" fill="#fff"/>'
            f'<rect x="{x + w / 2 - 9}" y="{y}" width="18" height="{h + 22}" fill="url(#rib)"/>'
            f'<rect x="{x - 6}" y="{y + 9}" width="{w + 12}" height="13" fill="url(#rib)" opacity=".95"/>'
            f'<path d="M{x + w / 2 - 6} {y + 6} l-18 34 l8 -2 l4 8 Z M{x + w / 2 + 6} {y + 6} l18 34 l-8 -2 l-4 8 Z" fill="{RD}"/>'
            f'<ellipse cx="{x + w / 2 - 24}" cy="{y - 10}" rx="28" ry="15" transform="rotate(-28 {x + w / 2 - 24} {y - 10})" fill="url(#rib)"/>'
            f'<ellipse cx="{x + w / 2 - 24}" cy="{y - 10}" rx="14" ry="6" transform="rotate(-28 {x + w / 2 - 24} {y - 10})" fill="#4a100c" opacity=".55"/>'
            f'<ellipse cx="{x + w / 2 + 24}" cy="{y - 10}" rx="28" ry="15" transform="rotate(28 {x + w / 2 + 24} {y - 10})" fill="url(#rib)"/>'
            f'<ellipse cx="{x + w / 2 + 24}" cy="{y - 10}" rx="14" ry="6" transform="rotate(28 {x + w / 2 + 24} {y - 10})" fill="#4a100c" opacity=".55"/>'
            f'<circle cx="{x + w / 2}" cy="{y + 3}" r="11" fill="{R}"/></g>')


def spark(x, y, s, col):
    return f'<path d="M{x} {y - s} C{x + s * .12} {y - s * .12} {x + s * .12} {y - s * .12} {x + s} {y} C{x + s * .12} {y + s * .12} {x + s * .12} {y + s * .12} {x} {y + s} C{x - s * .12} {y + s * .12} {x - s * .12} {y + s * .12} {x - s} {y} C{x - s * .12} {y - s * .12} {x - s * .12} {y - s * .12} {x} {y - s}Z" fill="{col}"/>'


def flake(x, y, s, op):
    arms = ''.join(f'<g transform="rotate({k * 60} {x} {y})"><line x1="{x}" y1="{y - s}" x2="{x}" y2="{y + s}"/><path d="M{x - s * .3} {y - s * .75} L{x} {y - s * .5} L{x + s * .3} {y - s * .75}"/></g>' for k in range(3))
    return f'<g stroke="{B}" stroke-width="3" stroke-linecap="round" fill="none" opacity="{op}">{arms}</g>'


html = ['<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@800&display=swap" rel="stylesheet"><style>body{margin:0}.s{position:relative;width:1080px;height:1350px;overflow:hidden}.s img{position:absolute;inset:0}.s svg{position:absolute;inset:0}</style></head><body>']
for f, n, cur, y0 in SL:
    by = y0 - 5 + (cur - 1) * 80  # haut de la case en cours (cases de 58 px, pas de 80)
    svg = [DEFS,
           f'<rect x="920" y="1185" width="140" height="125" fill="{C}"/>',  # masque le petit motif d'angle
           branch(n),
           ornament(905, 40, 178, 36, 'r'), ornament(1040, 95, 262, 28, 'w'), ornament(800, 30, 118, 22, 'w'),
           gift(932, 1206, 110),
           hat(54, 64, -18),
           spark(860, 640, 26, R), spark(905, 700, 13, R), spark(790, 935, 18, B), spark(1000, 1080, 16, R),
           f'<circle cx="842" cy="702" r="5" fill="{B}"/><circle cx="1012" cy="1020" r="5" fill="{N}"/>',
           f'<rect x="938" y="92" width="100" height="48" rx="24" fill="{C}" filter="url(#sh2)"/><text x="988" y="125" text-anchor="middle" font-family="Inter" font-weight="800" font-size="27" fill="{N}">{n}\u2009/\u20098</text>',
           flake(970, 520, 22, .22), flake(720, 1110, 16, .18), flake(1010, 860, 14, .2)]
    html.append(f'<div class="s" data-name="{n}"><img src="file://{UP}{f}-image.png"><svg width="1080" height="1350" viewBox="0 0 1080 1350">{"".join(svg)}</svg></div>')
html.append('</body></html>')
open(os.path.join(OUT, 'deco.html'), 'w').write(''.join(html))
print('ok')
