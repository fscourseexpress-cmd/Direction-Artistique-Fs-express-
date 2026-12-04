# Carrousel BD « Quand on vous dit "je suis à côté" » (jeudi 09h, 6 slides), charte FS Express.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
B, R, N, C, L, S, W = '#1690C1', '#93241E', '#0A3D57', '#FBFBF8', '#E8F6FC', '#7CCBEA', '#FFFFFF'
SKIN, SKIN2 = '#6B4226', '#8D5A3B'
NB = ' '

# ---------- personnages ----------
def person(x, y, s=1.0, mood='confused', flip=False, shirt=R, cap=True, logo=True, phone=True, wave=False, skin=SKIN):
    g = []
    g.append(f'<rect x="-48" y="-150" width="40" height="150" rx="14" fill="{N}"/>')
    g.append(f'<rect x="8" y="-150" width="40" height="150" rx="14" fill="{N}"/>')
    g.append(f'<ellipse cx="-30" cy="-6" rx="36" ry="14" fill="{N}"/><ellipse cx="32" cy="-6" rx="36" ry="14" fill="{N}"/>')
    # bras gauche (le long du corps)
    g.append(f'<path d="M-78 -290 Q-112 -240 -112 -190" stroke="{shirt}" stroke-width="36" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M-112 -205 L-114 -150" stroke="{skin}" stroke-width="26" stroke-linecap="round"/>')
    g.append(f'<circle cx="-114" cy="-142" r="17" fill="{skin}" stroke="{N}" stroke-width="4"/>')
    # torse
    g.append(f'<path d="M-85 -145 L-82 -298 Q0 -338 82 -298 L85 -145 Z" fill="{shirt}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/>')
    g.append(f'<path d="M-30 -318 L0 -282 L30 -318" fill="{W}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>')
    if logo:
        g.append(f'<text x="22" y="-215" font-family="Archivo" font-weight="900" font-size="30" fill="{W}">FS</text>')
    arm = []
    if phone or wave:
        arm.append(f'<path d="M70 -292 Q108 -318 104 -352" stroke="{shirt}" stroke-width="36" fill="none" stroke-linecap="round"/>')
        if wave:
            arm.append(f'<path d="M104 -350 L124 -430" stroke="{skin}" stroke-width="26" stroke-linecap="round"/>')
            arm.append(f'<circle cx="126" cy="-440" r="22" fill="{skin}" stroke="{N}" stroke-width="4"/>')
            arm.append(f'<path d="M154 -470 l14 -12 M162 -440 l18 -2 M150 -500 l8 -16" stroke="{N}" stroke-width="5" stroke-linecap="round"/>')
        else:
            arm.append(f'<path d="M104 -350 L80 -398" stroke="{skin}" stroke-width="26" stroke-linecap="round"/>')
            arm.append(f'<rect x="56" y="-466" width="28" height="56" rx="8" fill="{N}" stroke="{W}" stroke-width="3"/>')
            arm.append(f'<circle cx="78" cy="-404" r="18" fill="{skin}" stroke="{N}" stroke-width="4"/>')
    # tête
    g.append(f'<circle cx="0" cy="-395" r="64" fill="{skin}" stroke="{N}" stroke-width="6"/>')
    g.append(f'<ellipse cx="-64" cy="-392" rx="10" ry="16" fill="{skin}" stroke="{N}" stroke-width="4"/>')
    if cap:
        g.append(f'<path d="M-66 -408 Q-62 -474 0 -476 Q62 -474 66 -408 Z" fill="{R}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/>')
        g.append(f'<path d="M30 -414 Q104 -416 116 -400 L30 -400 Z" fill="{R}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>')
    else:
        for cx, cy, r in [(-46, -440, 28), (-10, -462, 32), (30, -455, 30), (52, -425, 24), (-60, -405, 20)]:
            g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{N}"/>')
    # yeux
    for ex in (-22, 22):
        g.append(f'<ellipse cx="{ex}" cy="-392" rx="12" ry="15" fill="{W}" stroke="{N}" stroke-width="3"/>')
    px = 4 if mood != 'happy' else 2
    g.append(f'<circle cx="{-22+px}" cy="-388" r="6" fill="{N}"/><circle cx="{22+px}" cy="-388" r="6" fill="{N}"/>')
    if mood == 'confused':
        g.append(f'<path d="M10 -418 Q24 -432 38 -420" stroke="{N}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        g.append(f'<path d="M-36 -414 L-10 -414" stroke="{N}" stroke-width="5" stroke-linecap="round"/>')
        g.append(f'<path d="M-22 -350 Q-10 -360 2 -350 Q14 -342 26 -352" stroke="{N}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        g.append(f'<path d="M-96 -452 Q-104 -432 -96 -424 Q-86 -432 -96 -452 Z" fill="{B}" stroke="{N}" stroke-width="3"/>')
    elif mood == 'shock':
        g.append(f'<path d="M-36 -422 Q-22 -432 -8 -422 M8 -422 Q22 -432 36 -422" stroke="{N}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="0" cy="-352" rx="13" ry="17" fill="{N}"/>')
    else:
        g.append(f'<path d="M-34 -418 Q-22 -426 -10 -418 M10 -418 Q22 -426 34 -418" stroke="{N}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        g.append(f'<path d="M-28 -362 Q0 -330 28 -362 Z" fill="{W}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>')
    g += arm
    t = f'translate({x},{y}) scale({-s if flip else s},{s})'
    return f'<g transform="{t}">' + ''.join(g) + '</g>'


def parcel(x, y, w=110, h=84):
    return (f'<g><polygon points="{x},{y} {x+22},{y-20} {x+w+22},{y-20} {x+w},{y}" fill="{S}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="{x+w},{y} {x+w+22},{y-20} {x+w+22},{y+h-20} {x+w},{y+h}" fill="{N}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{B}" stroke="{N}" stroke-width="5"/>'
            f'<rect x="{x+w*0.42}" y="{y}" width="{w*0.16}" height="{h}" fill="{R}"/></g>')


# ---------- bulles ----------
def bubble(x, y, w, h, lines, tail, fs=40, dashed=False, color=N):
    px, py = tail
    bx = min(max(px, x + 60), x + w - 60)
    by = y + h if py > y + h else y
    dash = ' stroke-dasharray="20 12"' if dashed else ''
    out = [f'<polygon points="{bx-26},{by} {bx+26},{by} {px},{py}" fill="{W}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="44" fill="{W}" stroke="{N}" stroke-width="6"{dash}/>',
           f'<line x1="{bx-21}" y1="{by}" x2="{bx+21}" y2="{by}" stroke="{W}" stroke-width="10"/>']
    if dashed:  # petite icône téléphone : c'est la voix au bout du fil
        out.append(f'<rect x="{x+18}" y="{y-22}" width="34" height="50" rx="9" fill="{N}"/><rect x="{x+24}" y="{y-14}" width="22" height="30" rx="3" fill="{S}"/>')
    n = len(lines); lh = fs * 1.18
    y0 = y + h / 2 - (n - 1) * lh / 2 + fs * 0.36
    for i, t in enumerate(lines):
        out.append(f'<text x="{x+w/2}" y="{y0+i*lh}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="{fs}" fill="{color}">{t}</text>')
    return ''.join(out)


def burst(cx, cy, r, text, fs=48, fill=R):
    import math
    pts = []
    for i in range(28):
        rr = r if i % 2 == 0 else r * 0.7
        a = math.pi * 2 * i / 28
        pts.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>'
            f'<text x="{cx}" y="{cy+fs*0.36}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="{fs}" fill="{W}">{text}</text>')


def board(x, y, w, h, text, fill, point='right', fs=26):
    tip = 30
    if point == 'right':
        pts = f'{x},{y} {x+w},{y} {x+w+tip},{y+h/2} {x+w},{y+h} {x},{y+h}'
    else:
        pts = f'{x},{y} {x+w},{y} {x+w},{y+h} {x},{y+h} {x-tip},{y+h/2}'
    return (f'<polygon points="{pts}" fill="{fill}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>'
            f'<text x="{x+w/2}" y="{y+h/2+fs*0.36}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="{fs}" fill="{W}">{text}</text>')


def panel(h, inner):
    return (f'<svg class="panel" width="960" height="{h}" viewBox="0 0 960 {h}" fill="none">'
            f'<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="3.2" fill="{S}" opacity=".5"/></pattern>'
            f'<clipPath id="clip{h}"><rect x="0" y="0" width="960" height="{h}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#clip{h})"><rect width="960" height="{h}" fill="{L}"/><rect width="960" height="{h}" fill="url(#dots)"/>{inner}</g>'
            f'<rect x="5" y="5" width="950" height="{h-10}" rx="14" stroke="{N}" stroke-width="10"/></svg>')


# ---------- scènes ----------
def ground(h, color=S):
    return f'<rect x="0" y="{h-120}" width="960" height="120" fill="{color}" opacity=".55"/>'


def scene_cover(h):
    gy = h - 60
    icons = (f'<path d="M600 330 C584 330 576 342 576 352 C576 368 600 390 600 390 C600 390 624 368 624 352 C624 342 616 330 600 330 Z" fill="{R}" stroke="{N}" stroke-width="4"/>'
             f'<rect x="660" y="336" width="64" height="50" fill="{W}" stroke="{N}" stroke-width="4"/><rect x="656" y="326" width="72" height="16" fill="{B}" stroke="{N}" stroke-width="4"/>'
             f'<path d="M762 372 Q792 400 822 372 Z" fill="{N}"/><path d="M780 352 q6 -10 0 -20 M796 352 q6 -10 0 -20" stroke="{N}" stroke-width="4" fill="none"/>'
             f'<rect x="846" y="330" width="56" height="60" fill="{B}" stroke="{N}" stroke-width="4"/><path d="M860 330 V390 M874 330 V390 M888 330 V390" stroke="{W}" stroke-width="4"/>')
    cloud = (f'<ellipse cx="740" cy="360" rx="200" ry="92" fill="{W}" stroke="{N}" stroke-width="6"/>'
             f'<circle cx="520" cy="470" r="20" fill="{W}" stroke="{N}" stroke-width="5"/><circle cx="474" cy="512" r="12" fill="{W}" stroke="{N}" stroke-width="4"/>')
    return (ground(h) + cloud + icons +
            person(330, gy, 1.0, 'confused') +
            bubble(40, 40, 520, 150, [f'«{NB}Je suis', f'à côté{NB}!{NB}»'], (402, gy - 462), fs=52, dashed=True) +
            burst(150, 330, 74, f'?!', fs=60))


def scene_carrefour(h):
    gy = h - 60
    roads = (f'<rect x="0" y="{h-260}" width="960" height="130" fill="{N}" opacity=".16"/>'
             f'<path d="M0 {h-195} H960" stroke="{W}" stroke-width="8" stroke-dasharray="40 30"/>'
             f'<rect x="600" y="150" width="130" height="{h-150}" fill="{N}" opacity=".16"/>')
    post = (f'<rect x="692" y="230" width="18" height="{gy-230}" fill="{N}"/>'
            + board(500, 250, 190, 54, 'CARREFOUR', B, 'left') + board(712, 320, 170, 54, 'CARREFOUR', R, 'right', 24)
            + board(500, 390, 190, 54, 'CARREFOUR', N, 'left') + board(712, 460, 170, 54, 'CARREFOUR', B, 'right', 24))
    return (ground(h) + roads + post +
            person(345, gy, 1.0, 'confused') +
            bubble(40, 40, 440, 150, ['Je suis près', f'du carrefour{NB}!'], (417, gy - 462), fs=46, dashed=True) +
            bubble(36, 250, 226, 100, [f'Lequel{NB}?!'], (318, gy - 352), fs=42))


def shop(x, y, w, hgt, label):
    stripes = ''.join(f'<rect x="{x+i*w/6}" y="{y}" width="{w/6}" height="60" fill="{B if i%2==0 else R}"/>' for i in range(6))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{hgt}" fill="{W}" stroke="{N}" stroke-width="6"/>{stripes}'
            f'<rect x="{x}" y="{y}" width="{w}" height="60" fill="none" stroke="{N}" stroke-width="6"/>'
            f'<rect x="{x+20}" y="{y+80}" width="{w-40}" height="46" fill="{N}"/>'
            f'<text x="{x+w/2}" y="{y+113}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="28" fill="{W}">{label}</text>'
            f'<rect x="{x+w/2-40}" y="{y+hgt-150}" width="80" height="150" fill="{N}" opacity=".85"/>'
            f'<rect x="{x+20}" y="{y+150}" width="70" height="70" fill="{S}" stroke="{N}" stroke-width="5"/>'
            f'<rect x="{x+w-90}" y="{y+150}" width="70" height="70" fill="{S}" stroke="{N}" stroke-width="5"/>')


def scene_boutique(h):
    gy = h - 50
    shops = ''.join(shop(30 + i * 310, 190, 280, gy - 260, 'BOUTIQUE') for i in range(3))
    return (ground(h) + shops +
            person(480, gy, 0.85, 'confused') +
            bubble(40, 20, 520, 140, ['Je suis derrière', f'la boutique{NB}!'], (540, gy - 395), fs=44, dashed=True) +
            bubble(600, 20, 320, 140, ['Derrière…', f'laquelle{NB}?'], (492, gy - 300), fs=42))


def kiosk(x, y, w):
    stripes = ''.join(f'<polygon points="{x+i*w/5},{y+90} {x+(i+1)*w/5},{y+90} {x+(i+1)*w/5-6},{y+150} {x+i*w/5+6},{y+150}" fill="{B if i%2==0 else R}" stroke="{N}" stroke-width="4"/>' for i in range(5))
    return (f'<rect x="{x+10}" y="{y}" width="{w-20}" height="56" rx="8" fill="{N}"/>'
            f'<text x="{x+w/2}" y="{y+40}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="{W}">SNACK</text>'
            f'<rect x="{x+20}" y="{y+56}" width="12" height="40" fill="{N}"/><rect x="{x+w-32}" y="{y+56}" width="12" height="40" fill="{N}"/>'
            f'{stripes}<rect x="{x}" y="{y+150}" width="{w}" height="150" fill="{R}" stroke="{N}" stroke-width="6"/>'
            f'<rect x="{x+20}" y="{y+170}" width="{w-40}" height="20" fill="{W}"/>'
            f'<path d="M{x+60} {y+80} q10 -16 0 -30 M{x+w-60} {y+80} q10 -16 0 -30" stroke="{N}" stroke-width="4" fill="none" opacity=".6"/>')


def scene_snack(h):
    gy = h - 50
    kiosks = ''.join(kiosk(30 + i * 310, 180, 280) for i in range(3))
    return (ground(h) + kiosks +
            person(480, gy, 0.85, 'shock') +
            bubble(40, 10, 500, 140, ['Après le snack,', f'à gauche{NB}!'], (540, gy - 395), fs=44, dashed=True) +
            bubble(580, 10, 340, 140, ['Il y a…', 'trois snacks…'], (492, gy - 300), fs=42))


def gate(x, y, w, hgt):
    bars = ''.join(f'<path d="M{x+18+i*(w-36)/4} {y+30} V{y+hgt}" stroke="{W}" stroke-width="7"/>' for i in range(5))
    return (f'<path d="M{x} {y+hgt} V{y+40} Q{x+w/2} {y-20} {x+w} {y+40} V{y+hgt} Z" fill="{B}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/>{bars}')


def scene_portail(h):
    gy = h - 50
    wall = f'<rect x="0" y="270" width="960" height="{gy-310}" fill="{W}" stroke="{N}" stroke-width="6"/>'
    gates = ''.join(gate(50 + i * 225, 340, 185, gy - 380) for i in range(4))
    tags = (f'<rect x="319" y="200" width="96" height="50" rx="12" fill="{R}" stroke="{N}" stroke-width="4"/><text x="367" y="235" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="30" fill="{W}">2{NB}?</text>'
            f'<rect x="544" y="200" width="96" height="50" rx="12" fill="{R}" stroke="{N}" stroke-width="4"/><text x="592" y="235" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="30" fill="{W}">2{NB}?</text>')
    return (ground(h) + wall + gates + tags +
            person(480, gy, 0.85, 'shock') +
            bubble(40, 20, 500, 140, ['Le portail bleu,', f'le deuxième{NB}!'], (540, gy - 395), fs=44, dashed=True) +
            bubble(580, 20, 340, 140, ['Ils sont', f'TOUS bleus{NB}!'], (492, gy - 300), fs=42))


def scene_final(h):
    gy = h - 60
    house = (f'<rect x="360" y="170" width="250" height="{gy-200}" fill="{W}" stroke="{N}" stroke-width="6"/>'
             f'<rect x="440" y="{gy-210}" width="90" height="180" fill="{R}" stroke="{N}" stroke-width="6"/>'
             f'<polygon points="340,180 485,90 630,180" fill="{N}"/>')
    return (ground(h) + house +
            person(240, gy, 0.95, 'happy', phone=False, wave=True) +
            person(730, gy, 0.95, 'happy', flip=True, shirt=B, cap=False, logo=False, phone=False, wave=True, skin=SKIN2) +
            parcel(424, gy - 84, 110, 84) +
            bubble(30, 30, 380, 150, [f'Ah… c’était', f'«{NB}à côté{NB}»{NB}!'], (250, gy - 340), fs=42) +
            bubble(560, 30, 370, 150, [f'Juste là,', f'la porte rouge{NB}!'], (720, gy - 340), fs=42))


# ---------- mise en page ----------
LOGO = '<div class="logo"><img src="../../../semaine-1/assets/logo.jpg" alt="Logo FS Express"></div>'

def slide(n, kicker, title, fs, ptop, ph, scene, note=None, cta=None):
    note_html = f'<div class="note" style="top:{ptop+ph+30}px">{note}</div>' if note else ''
    cta_html = f'<div class="cta">{cta}</div>' if cta else ''
    return (f'<section class="s" data-name="2026-12-03_09h00_IG-{n}">{LOGO}<div class="count">{n} / 6</div>'
            f'<div class="kick">{kicker}</div><div class="t" style="font-size:{fs}px">{title}</div>'
            f'<div class="pw" style="top:{ptop}px">{panel(ph, scene(ph))}</div>{note_html}{cta_html}</section>')

CSS = f'''*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#7d8a92;font-family:Inter,sans-serif}}
.s{{position:relative;overflow:hidden;width:1080px;height:1350px;margin:0 0 40px;background:{C};color:{N}}}
.logo{{position:absolute;left:60px;top:60px;background:#fff;border-radius:20px;padding:12px 16px;box-shadow:0 12px 28px rgba(10,61,87,.22)}}
.logo img{{height:76px;display:block}}
.count{{position:absolute;right:60px;top:100px;font:700 26px Inter,sans-serif;letter-spacing:.06em}}
.kick{{position:absolute;left:60px;top:196px;font:800 28px Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:{B}}}
.t{{position:absolute;left:60px;right:60px;top:240px;font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.03em;line-height:1.02;color:{N}}}
.hl{{background:{R};color:{C};padding:0 .14em;border-radius:.14em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.pw{{position:absolute;left:60px;width:960px}}
.panel{{display:block;border-radius:14px;box-shadow:14px 14px 0 {N}}}
.note{{position:absolute;left:60px;right:74px;background:{W};border:6px solid {N};border-radius:12px;box-shadow:10px 10px 0 {R};padding:20px 30px;font:700 34px/1.25 Inter,sans-serif;color:{N}}}
.cta{{position:absolute;left:60px;bottom:60px;background:{R};color:{C};font:900 32px Archivo,sans-serif;border-radius:999px;padding:24px 36px}}
'''

def page():
    s = []
    s.append(slide(1, 'Humour · BD', f'Quand on vous dit «{NB}je suis à côté{NB}»{NB}: <span class="hl">4 interprétations</span>', 70, 470, 700, scene_cover,
                   note=f'Une phrase. Quatre façons de se perdre. Glissez{NB}→'))
    s.append(slide(2, 'Interprétation 1 · 4', 'Près du carrefour', 92, 380, 790, scene_carrefour,
                   note=f'Spoiler{NB}: il y a quatre carrefours dans le quartier.'))
    s.append(slide(3, 'Interprétation 2 · 4', 'Derrière la boutique', 86, 380, 790, scene_boutique,
                   note=f'Toutes les boutiques ont un «{NB}derrière{NB}».'))
    s.append(slide(4, 'Interprétation 3 · 4', 'Après le snack', 92, 380, 790, scene_snack,
                   note='Dans le quartier, les snacks se ressemblent tous.'))
    s.append(slide(5, 'Interprétation 4 · 4', 'Près du portail', 92, 380, 790, scene_portail,
                   note=f'Le deuxième… en partant de quel côté{NB}?'))
    s.append(slide(6, 'À vous de jouer', f'Quelle expression<br><span class="hl" style="white-space:nowrap">avons-nous oubliée{NB}?</span>', 74, 460, 680, scene_final,
                   cta='Ajoutez la vôtre en commentaire.'))
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>FS Express · BD je suis à côté</title>'
            f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..900&family=Inter:wght@400;500;600;700;800&display=swap">'
            f'<style>{CSS}</style></head><body>' + '\n'.join(s) + '</body></html>')

if __name__ == '__main__':
    out = os.path.join(HERE, '..', 'html', 'bd-a-cote.html')
    open(out, 'w', encoding='utf-8').write(page())
    print('ok', out)
