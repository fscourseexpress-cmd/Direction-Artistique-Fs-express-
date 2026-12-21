# Génère les créas de la semaine 4 (lundi 14 au dimanche 20 décembre 2026), Facebook et Instagram.
# Textes : planning.json (plan.py). Système visuel : lib.py (v3 « relief »).
# Usage : python3 gen.py  puis  node export.js
import os, sys
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
D = {i: f'2026-12-{14 + i:02d}' for i in range(7)}
WA_PILL = 'Ta première livraison sur WhatsApp : 6 42 35 08 74'
KIT_PILL = 'Écris KIT sur WhatsApp : 6 42 35 08 74'
SERIES = 'Le Noël de Grâce'
MENTION = 'Personnage inspiré des vendeuses que nous accompagnons.'


# ------------------------------------------------------------------ gabarits communs
def carousel(prefix, day, slides):
    """slides : liste de dict(inner, bg, fg, deco, cta). L'appel à l'action n'apparaît que sur la dernière slide."""
    n = len(slides)
    return '\n'.join(frame(f'{prefix}-{i}', day, s['inner'], bg=s.get('bg', C), fg=s.get('fg', N), cta=s.get('cta', '') if i == n else '',
                           count=f'{i} / {n}', deco=s.get('deco', ''), ctabg=s.get('ctabg')) for i, s in enumerate(slides, 1))


def ep_head(ep, light=False):
    col = N if light else C
    return (f'<div class="row" style="gap:18px;margin-bottom:22px">{ribbon(SERIES, R, C, -2, 30)}'
            f'<span style="font:800 26px Inter;letter-spacing:.16em;text-transform:uppercase;color:{col};opacity:.85">Épisode {ep} / 7</span></div>')


def mention(fg=C, y=1040):
    return ab(0, y, f'<div style="font:600 22px Inter;color:{fg};opacity:.7">{MENTION}</div>', z=6)


def numbig(t, col=R, sh=N, size=150):
    return f'<div class="num3" style="font-size:{size}px;color:{col};text-shadow:6px 6px 0 {sh}">{t}</div>'


def tipcard(n, text, bg=C, fg=N, accent=R, rot=0, w=880, icon=None, fs=46):
    i = f'<div style="flex:0 0 auto">{ic(icon, 96, accent)}</div>' if icon else ''
    html = (f'<div class="row" style="gap:30px"><div style="flex:0 0 auto;font:900 110px/.9 Archivo;color:{accent};letter-spacing:-.05em">{n}</div>'
            f'<div style="flex:1;font:800 {fs}px/1.12 Archivo;letter-spacing:-.02em">{fr(text)}</div>{i}</div>')
    return card3(html, bg, fg, rot, 38, w)


# ================================================================== LUNDI 14 (J-11)
def lundi():
    d, s, j = D[0], [], 0
    # 07h30 FB : la semaine qui décide
    zones = [(B, '14 → 20', 'Tu vends, <span class="hlw">ça roule</span>', scooter(200, R, N, C), -3),
             (R, '21 → 23', 'Yaoundé sature', clock(17, 0, 170, C, N, B), 2),
             (N, '24', 'Trop tard pour rattraper', ic('lock', 120, S), -2)]
    cards = ''
    for i, (bg, dd, t, obj, rot) in enumerate(zones):
        html = (f'<div class="row" style="gap:30px;justify-content:space-between"><div><div style="font:900 84px/1 Archivo;letter-spacing:-.04em">{dd}</div>'
                f'<div style="font:800 46px/1.1 Archivo;margin-top:10px">{fr(t)}</div></div>{obj}</div>')
        cards += ab(30 + i * 50, 330 + i * 205, card3(html, bg, C, rot, 28, 800), z=5 + i)
    s.append(frame(f'{d}_07h30_FB', j, kick('Compte à rebours de Noël') + title('La semaine qui <span class="hl">décide</span> de ton Noël', 92, N, 900) + cards,
                   bg=L, cta='Enregistre et partage à un vendeur', deco=ghost('J-11', 620, B, 380, 560, .22, 5) + blob(-200, 900, 700, 700, S, '50%', 0, .35)))

    # 08h00 IG : épisode 1
    sl = []
    sl.append(dict(bg=N, fg=C, deco=ghost('1', 900, S, 540, 260, .14, 5) + blob(600, -300, 800, 800, B, '50%', 0, .35),
                   inner=ep_head(1) + title('Le vœu', 150, C, 900, .95) + body('Une histoire en 7 épisodes, un par jour, jusqu’à dimanche.', 36, S, 620)
                   + ab(60, 420, pop(10, 760, 470, 230, 1.0, .55, -2.5, B, 'Grâce · Biyem-Assi', R), z=4)
                   + ab(800, 150, '<div class="epb"><small>ÉP.</small>1/7</div>', z=6)))
    sl.append(dict(bg=L, fg=N, deco=blob(560, 300, 700, 900, B, '48% 52% 40% 60%', 8, .9),
                   inner=ep_head(1, True) + title('Grâce, 31 ans,<br><span class="hl">Biyem-Assi.</span>', 76, N, 450)
                   + body('Elle coud et vend des tenues de fête depuis son salon. WhatsApp, Instagram, et le bouche-à-oreille du quartier.', 36, N, 430)
                   + ab(500, 300, pop(1, 400, 600, 170, 1.25, .22, 3, R, '', R, plate_dx=-24), z=4)
                   + ab(380, 860, sticker(ic('scissors', 70, C), R, C, -10, 130), z=6)))
    hangers = ''.join(ab(40 + k * 300, 420 + (k % 2) * 40, f'<div class="col" style="align-items:center">{ic("tag", 0)}'
                                                           f'{tshirt(col)}</div>', z=4) for k, col in enumerate([R, B, C]))
    sl.append(dict(bg=B, fg=C, deco=ghost('DÉC.', 380, C, -20, 820, .14, 4),
                   inner=ep_head(1) + title('Décembre, c’est <span class="hl">son</span> mois.', 104, C, 900)
                   + body('Mariages, Noël, Saint-Sylvestre : tout le monde veut une tenue.', 40, C, 820) + hangers))
    sl.append(dict(bg=C, fg=N, deco=blob(-180, 760, 1440, 700, L, '0', -5),
                   inner=ep_head(1, True) + kick('Son vœu, cette année', B)
                   + f'<div class="qm">“</div>' + title('Le 24 au soir, je veux être <span class="hl">à la maison</span> avec Maëlle. Pas dans un taxi.', 84, N, 920, 1.04)
                   + ab(20, 760, clock(18, 0, 200), z=4) + ab(260, 790, ribbon('24 décembre, 18 h', N, C, -3, 34), z=5)
                   + ab(640, 700, f'<div style="color:{B}">{ic("home", 230, B, 1.6)}</div>', z=4)))
    notif = ''.join(f'<div class="nt" style="opacity:{1 - k * .12}"><b>{ic("whatsapp", 40, B)}</b><span>{fr(t)}</span><i>7:{12 - k:02d}</i></div>'
                    for k, t in enumerate(['« La robe rouge, c’est encore dispo ? »', '« Vous livrez à Odza ? »', '« Il me faut 2 tenues pour samedi »',
                                           '« Dernier prix ? »', '« Vous êtes où exactement ? »']))
    sl.append(dict(bg=N, fg=C, deco=blob(-300, 200, 900, 900, B, '50%', 0, .4),
                   inner=ep_head(1) + title('Lundi 14 décembre, <span style="color:#7CCBEA">7 h 12.</span>', 92, C, 900)
                   + ab(190, 300, phone(f'<div class="nstack">{notif}</div><div class="nbig">23 messages non lus</div>', 600, 760, -5, 12, True), z=4)))
    sl.append(dict(bg=R, fg=C, deco=ghost('?', 1100, C, 520, 80, .12, 5),
                   inner=ep_head(1) + title('Elle ne le sait pas encore…', 96, C, 900)
                   + body('…mais son vrai problème, ce n’est pas de vendre.', 54, C, 820, 800)
                   + ab(0, 520, card3(f'<div class="row" style="gap:28px">{ic("clock", 90, R)}<div><div style="font:900 50px/1.05 Archivo">Épisode 2 demain</div>'
                                      f'<div style="font:700 34px Inter;margin-top:8px;color:{B}">8 h 30 · La course</div></div></div>', C, N, -2, 40, 700), z=4)
                   + mention(C, 900), cta='Abonne-toi pour l’épisode 2', ctabg=N))
    s.append(carousel(f'{d}_08h00_IG', j, sl))

    # 12h30 FB : Lundi du Vendeur
    sl = []
    sl.append(dict(bg=C, fg=N, deco=blob(-200, 700, 1500, 800, L, '0', -6) + ghost('24', 700, B, 470, 520, .12, 5),
                   inner=kick('Le Lundi du Vendeur') + title('Ta <span class="hl">date limite</span> de Noël', 112, N, 900)
                   + body('« Je peux commander le 24 à 17 h ? » Si tu ne fixes pas de date limite, tes clients le feront pour toi.', 38, N, 860)
                   + ab(560, 470, pop(2, 380, 400, 150, 1.25, .4, 3, B), z=4)
                   + ab(40, 560, calendar_mini(), z=5)))
    tips = [('Fixe-la. Tiens-la.', 'Tu protèges ton stock, ton temps et la promesse faite au client.', 'lock'),
            ('Compte depuis le 24', 'Garde au moins deux jours de marge pour la livraison.', 'clock'),
            ('Annonce-la aujourd’hui', None, 'chat'),
            ('Prépare la veille', 'Emballé, étiqueté, montant écrit sur le colis.', 'box'),
            ]
    for k, (t, b, icn) in enumerate(tips, 1):
        if k == 3:
            status = ('<div class="stt"><div class="stt-h"><i></i>Mon statut</div><div class="stt-b">🎄 Commandes de Noël : dernier délai le [date] à [heure] '
                      'pour être livré(e) avant le 24. Après, on ne peut plus garantir. Réservez dès maintenant !</div></div>')
            inner = (kick(f'Le Lundi du Vendeur · étape {k}') + title('Annonce-la <span class="hl">aujourd’hui</span>', 96, N, 900)
                     + body('Le message à coller dans tes statuts et ta liste de diffusion :', 36, N, 800)
                     + ab(110, 330, phone(status, 740, 760, -3, -10, False), z=4))
            sl.append(dict(bg=L, fg=N, inner=inner, deco=ghost('3', 800, B, 600, 300, .14, 5)))
            continue
        pv = {1: pop(10, 520, 380, 200, 1.1, .55, -2, R), 2: clock(22, 0, 360), 4: pop(2, 520, 380, 170, 1.3, .4, 2, N)}[k]
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=ghost(str(k), 820, B, 560, 260, .13, 5),
                       inner=kick(f'Le Lundi du Vendeur · étape {k}') + title(t, 104, N, 900) + body(b, 40, N, 760)
                       + ab(200 if k != 2 else 300, 380 if k != 2 else 420, pv, z=4)))
    sl.append(dict(bg=N, fg=C, deco=ghost('5', 820, S, 560, 260, .13, 5) + blob(-300, 700, 900, 900, B, '50%', 0, .35),
                   inner=kick('Le Lundi du Vendeur · étape 5', S) + title('Regroupe par <span class="hl">quartier</span>', 104, C, 900)
                   + body('Un passage, plusieurs colis : tout le monde gagne du temps.', 40, C, 760)
                   + ab(40, 400, map_card(), z=4) + ab(560, 380, parcel(300), z=5) + ab(700, 600, parcel(200, R, B), z=6),
                   cta='Écris KIT sur WhatsApp : 6 42 35 08 74', ctabg=R))
    s.append(carousel(f'{d}_12h30_FB', j, sl))

    # 13h00 IG : couverture Reel POV
    s.append(frame(f'{d}_13h00_IG-cover', j, story=True, bg=R, fg=C, deco=ghost('POV', 560, C, -40, 1180, .14, 5),
                   inner=kick('Reel · 15 s', S) + title('POV : tu vends en ligne à Yaoundé et on est le <span class="hlw">14 décembre</span>', 104, C, 920)
                   + ab(60, 640, pop(10, 800, 760, 240, 1.0, .55, -2, N), z=4)
                   + ab(680, 610, sticker('<div><div style="font:900 72px/1 Archivo">41</div><div style="font:800 20px Inter;letter-spacing:.1em">MESSAGES</div></div>', C, R, 8, 220), z=6)))

    # 19h30 FB : ce Noël, ta boutique te paie quoi
    tagsvg = gift_tag()
    s.append(frame(f'{d}_19h30_FB', j, bg=B, fg=C, cta='Complète la phrase en commentaire', ctabg=R,
                   deco=ghost('?', 1000, C, 560, 150, .12, 5) + blob(-260, 760, 900, 900, N, '50%', 0, .35),
                   inner=kick('À toi de compléter', C) + title('Ce Noël, ta boutique te paie <span class="hl">quoi ?</span>', 100, C, 900)
                   + ab(40, 320, tagsvg, z=4) + ab(620, 560, gift_box(320), z=5)))

    # 20h30 IG : Mission du jour (couverture)
    hud = (f'<div class="hud"><div class="mcard"><div class="mh"><i></i>Nouvelle mission</div><div class="mb">6 colis · 4 quartiers</div>'
           f'<div class="ms">Avant 18 h · Vendeuse : 0 km</div></div></div>')
    s.append(frame(f'{d}_20h30_IG-cover', j, story=True, bg=N, fg=C, deco=ghost('6/6', 520, S, -30, 1230, .12, 5) + blob(500, -200, 900, 900, B, '50%', 0, .35),
                   inner=kick('Mission du jour · épisode 2', S) + title('Yaoundé, <span class="hl">monde ouvert</span>', 120, C, 900)
                   + ab(0, 330, hud, z=6, w=940) + ab(90, 640, pop(11, 740, 600, 220, 1.15, .5, 2, R), z=4)
                   + ab(380, 1340, counter('Colis livrés', '6/6'), z=6)))
    return page('Lundi 14 décembre', '\n'.join(s))


def calendar_mini():
    days = ''.join(f'<span class="{c}">{t}</span>' for t, c in
                   [('L', 'h'), ('M', 'h'), ('M', 'h'), ('J', 'h'), ('V', 'h'), ('S', 'h'), ('D', 'h')]
                   + [(str(x), 'x' if x <= 20 else ('pk' if x < 24 else 'td')) for x in range(14, 25)] + [('', 'e')] * 3)
    return card3(f'<div style="font:900 34px Archivo;margin-bottom:14px">Décembre</div><div class="cal">{days}</div>', C, N, -3, 28, 470)


def map_card():
    pins = [(120, 110, 'Bastos'), (300, 200, 'Mvog-Mbi'), (170, 290, 'Ekounou'), (330, 360, 'Odza')]
    p = ''.join(f'<g transform="translate({x},{y})"><path d="M0 0 C-22 -30 -22 -54 0 -54 C22 -54 22 -30 0 0Z" fill="{R}"/><circle cy="-36" r="8" fill="{C}"/>'
                f'<text x="16" y="-8" font-family="Inter" font-weight="800" font-size="22" fill="{N}">{t}</text></g>' for x, y, t in pins)
    return card3(f'<svg width="420" height="400" viewBox="0 0 460 420"><rect width="460" height="420" rx="24" fill="{L}"/>'
                 f'<path d="M0 150 Q200 120 460 190 M60 0 Q120 200 80 420 M260 0 Q300 220 400 420 M0 330 Q240 300 460 360" stroke="{S}" stroke-width="14" fill="none" opacity=".7"/>'
                 f'<path d="M120 110 Q220 150 300 200 Q230 250 170 290 Q260 330 330 360" stroke="{B}" stroke-width="8" stroke-dasharray="4 16" stroke-linecap="round" fill="none"/>{p}</svg>',
                 C, N, -3, 18)


def tshirt(col):
    return (f'<svg class="obj" width="250" height="330" viewBox="0 0 250 330" fill="none">'
            f'<path d="M125 8 q14 0 14 14 q0 10 -14 16 l-100 40" stroke="{C}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M125 38 L230 78" stroke="{C}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M70 80 L100 70 Q125 92 150 70 L180 80 L210 300 Q125 320 40 300 Z" fill="{col}" stroke="{N}" stroke-width="5"/>'
            f'<path d="M70 80 L40 150 L70 160 M180 80 L210 150 L180 160" fill="{col}" stroke="{N}" stroke-width="5"/>'
            f'<path d="M60 220 Q125 240 190 220" stroke="{C if col != C else B}" stroke-width="6" opacity=".7"/></svg>')


def gift_tag():
    return (f'<div style="transform:rotate(-6deg);filter:drop-shadow(0 30px 34px rgba(6,40,58,.4))">'
            f'<svg width="760" height="470" viewBox="0 0 760 470"><path d="M120 20 H730 a20 20 0 0 1 20 20 V430 a20 20 0 0 1 -20 20 H120 L10 235 Z" fill="{C}"/>'
            f'<circle cx="110" cy="235" r="26" fill="{B}"/><path d="M110 235 C 40 120, -40 160, -120 60" stroke="{R}" stroke-width="10" fill="none"/>'
            f'<text x="180" y="130" font-family="Archivo" font-weight="900" font-size="46" fill="{N}">Grâce à mes ventes</text>'
            f'<text x="180" y="190" font-family="Archivo" font-weight="900" font-size="46" fill="{N}">de décembre,</text>'
            f'<text x="180" y="250" font-family="Archivo" font-weight="900" font-size="46" fill="{R}">je vais offrir…</text>'
            f'<line x1="180" y1="340" x2="700" y2="340" stroke="{B}" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>'
            f'<line x1="180" y1="400" x2="600" y2="400" stroke="{B}" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/></svg></div>')


def gift_box(w=320):
    return (f'<svg class="obj" width="{w}" height="{w}" viewBox="0 0 300 300" fill="none">'
            f'<ellipse cx="150" cy="282" rx="120" ry="14" fill="{DK}" opacity=".35"/>'
            f'<path d="M150 90 L270 140 L150 190 L30 140 Z" fill="{S}"/><path d="M30 140 L150 190 L150 285 L30 235 Z" fill="{R}"/>'
            f'<path d="M270 140 L150 190 L150 285 L270 235 Z" fill="{RD}"/>'
            f'<path d="M90 115 L210 165 L210 260 L190 268 L190 172 L70 122 Z" fill="{C}"/><path d="M210 115 L90 165 L90 252 L110 260 L110 172 L230 122 Z" fill="{C}" opacity=".9"/>'
            f'<path d="M150 112 C 100 40, 60 80, 110 112 Z M150 112 C 200 40, 240 80, 190 112 Z" fill="{C}" stroke="{N}" stroke-width="4"/></svg>')


def counter(label, val):
    return (f'<div class="money"><span style="font:800 22px Inter;letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin-right:16px">{label}</span>{val}</div>')


EXTRA_CSS = """
.nstack{display:flex;flex-direction:column;gap:14px}
.nt{display:flex;align-items:center;gap:14px;background:#FBFBF8;border-radius:24px;padding:16px 18px;color:#0A3D57;box-shadow:0 8px 18px rgba(0,0,0,.25)}
.nt b{flex:0 0 auto}.nt span{flex:1;font:700 25px/1.2 Inter,sans-serif}.nt i{font:700 20px Inter;font-style:normal;opacity:.6}
.nbig{margin-top:auto;background:#93241E;color:#FBFBF8;border-radius:24px;padding:22px;text-align:center;font:900 40px Archivo,sans-serif}
.stt{background:#0A3D57;border-radius:30px;overflow:hidden;box-shadow:0 10px 24px rgba(0,0,0,.2)}
.stt-h{display:flex;align-items:center;gap:12px;color:#7CCBEA;font:800 22px Inter;letter-spacing:.12em;text-transform:uppercase;padding:20px 24px 0}
.stt-h i{width:44px;height:44px;border-radius:50%;background:#1690C1;border:4px solid #7CCBEA;display:inline-block}
.stt-b{color:#FBFBF8;font:800 40px/1.25 Archivo,sans-serif;padding:24px}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.cal span{aspect-ratio:1;border-radius:12px;background:#E8F6FC;color:#0A3D57;font:900 24px Archivo,sans-serif;display:flex;align-items:center;justify-content:center}
.cal span.h{background:none;font:800 18px Inter;color:#1690C1}
.cal span.e{background:none}.cal span.x{background:#1690C1;color:#FBFBF8}.cal span.pk{background:#93241E;color:#FBFBF8}.cal span.td{background:#0A3D57;color:#FBFBF8}
.hud{width:100%}
.mcard{background:#FBFBF8;color:#0A3D57;border-radius:40px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.4),10px 10px 0 #06283A;transform:rotate(-2deg)}
.mcard .mh{background:#93241E;color:#FBFBF8;font:800 30px Inter;letter-spacing:.2em;text-transform:uppercase;padding:24px 40px;display:flex;align-items:center;gap:16px}
.mcard .mh i{width:20px;height:20px;border-radius:50%;background:#FBFBF8;display:inline-block}
.mcard .mb{padding:30px 40px 8px;font:900 76px/1.05 Archivo}
.mcard .ms{padding:0 40px 32px;font:700 36px Inter;color:#1690C1}
.money{display:inline-flex;align-items:center;white-space:nowrap;background:#0A3D57;color:#FBFBF8;border:5px solid #FBFBF8;border-radius:20px;padding:14px 26px;font:900 56px Archivo;box-shadow:0 16px 30px rgba(0,0,0,.35)}
"""
import lib
lib.CSS += EXTRA_CSS


from days_a import mardi, mercredi, CSS_A
lib.CSS += CSS_A
from days_b import jeudi, vendredi, samedi, dimanche, overlays, CSS_B
lib.CSS += CSS_B
DAYS = [lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche]

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'html'), exist_ok=True)
    names = ['1-lundi', '2-mardi', '3-mercredi', '4-jeudi', '5-vendredi', '6-samedi', '7-dimanche']
    for k, f in enumerate(DAYS):
        open(os.path.join(HERE, 'html', names[k] + '.html'), 'w').write(f())
    open(os.path.join(HERE, 'html', '1b-calques-mission.html'), 'w').write(overlays())
    print('ok', len(DAYS), 'jours')
