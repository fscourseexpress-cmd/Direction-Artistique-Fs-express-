# Mardi 15 et mercredi 16 (importé par gen.py).
from lib import *

SERIES = 'Le Noël de Grâce'
MENTION = 'Personnage inspiré des vendeuses que nous accompagnons.'


def H():
    import gen
    return gen


def zone(label, w=820, h=260, dark=True):
    col = S if dark else B
    return (f'<div style="width:{w}px;height:{h}px;border:6px dashed {col};border-radius:40px;display:flex;align-items:center;justify-content:center;'
            f'color:{col};font:800 30px Inter;letter-spacing:.12em;text-transform:uppercase;text-align:center;background:rgba(255,255,255,.06)">{label}</div>')


def receipt():
    lines = [('Taxi aller', '… F'), ('Taxi retour', '… F'), ('Temps dehors', '… h'), ('Messages reçus pendant ce temps', '…'), ('Ventes ratées', '… F')]
    rows = ''.join(f'<div class="rc-l"><span>{fr(a)}</span><i></i><b>{fr(b)}</b></div>' for a, b in lines)
    return (f'<div class="rc"><div class="rc-h">Ticket de ta dernière course</div><div class="rc-sub">Yaoundé · décembre 2026</div>{rows}'
            f'<div class="rc-tot"><span>{fr("Ce que ça t’a vraiment coûté :")}</span><b>… F</b></div><div class="rc-zz"></div></div>')


def door():
    return (f'<svg class="obj" width="460" height="560" viewBox="0 0 460 560" fill="none">'
            f'<rect x="30" y="20" width="400" height="520" rx="14" fill="{N}"/><rect x="60" y="50" width="340" height="490" rx="8" fill="{B}"/>'
            f'<rect x="90" y="80" width="280" height="190" rx="8" fill="{S}" opacity=".5"/><rect x="90" y="300" width="280" height="210" rx="8" fill="{N}" opacity=".35"/>'
            f'<circle cx="360" cy="320" r="14" fill="{C}"/><path d="M230 120 L150 200 M230 120 L310 200" stroke="{C}" stroke-width="5"/>'
            f'<rect x="110" y="190" width="240" height="120" rx="12" fill="{C}" transform="rotate(-6 230 250)"/>'
            f'<text x="230" y="240" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="{R}" transform="rotate(-6 230 250)">DE RETOUR</text>'
            f'<text x="230" y="282" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="34" fill="{R}" transform="rotate(-6 230 250)">BIENTÔT</text>'
            f'<rect x="0" y="536" width="460" height="20" rx="8" fill="{DK}" opacity=".3"/></svg>')


def vib_phone():
    return (f'<svg class="obj" width="420" height="520" viewBox="0 0 420 520" fill="none">'
            f'<g transform="rotate(-12 210 260)"><rect x="110" y="60" width="200" height="400" rx="36" fill="{N}"/><rect x="126" y="90" width="168" height="340" rx="22" fill="{L}"/>'
            f'<rect x="146" y="130" width="128" height="40" rx="12" fill="{C}"/><rect x="146" y="185" width="128" height="40" rx="12" fill="{C}"/><rect x="146" y="240" width="128" height="40" rx="12" fill="{C}"/>'
            f'<circle cx="290" cy="80" r="34" fill="{R}"/><text x="290" y="94" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="38" fill="{C}">14</text></g>'
            f'<path d="M60 200 q-30 60 0 120 M30 170 q-40 90 0 180 M360 200 q30 60 0 120 M390 170 q40 90 0 180" stroke="{C}" stroke-width="10" stroke-linecap="round"/></svg>')


def gate(crossed=True, w=520):
    bars = ''.join(f'<rect x="{70 + i * 44}" y="90" width="20" height="330" rx="6" fill="#132B3A"/>' for i in range(9))
    x = (f'<path d="M30 40 L490 470" stroke="{R}" stroke-width="34" stroke-linecap="round"/>' if crossed else '')
    return (f'<svg class="obj" width="{w}" height="{int(w * .95)}" viewBox="0 0 520 494" fill="none">'
            f'<rect x="30" y="60" width="460" height="380" rx="14" fill="#06141C"/>{bars}<rect x="30" y="60" width="460" height="30" fill="#1E3A4B"/>'
            f'<rect x="257" y="90" width="6" height="330" fill="{N}"/><rect x="10" y="440" width="500" height="26" rx="8" fill="{DK}" opacity=".35"/>{x}</svg>')


def church(w=300):
    return (f'<svg class="obj" width="{w}" height="{w}" viewBox="0 0 200 200" fill="none"><rect x="50" y="80" width="100" height="100" fill="{B}"/>'
            f'<path d="M40 85 L100 35 L160 85Z" fill="{R}"/><rect x="96" y="2" width="8" height="34" fill="{N}"/><rect x="86" y="12" width="28" height="8" fill="{N}"/>'
            f'<rect x="85" y="130" width="30" height="50" rx="15" fill="{N}"/><circle cx="100" cy="100" r="12" fill="{C}"/></svg>')


def landmark(icon_html, name, phrase, accent):
    plate = (f'<div style="position:relative;width:620px;height:480px">'
             f'<div style="position:absolute;left:40px;right:40px;bottom:0;height:120px;border-radius:50%;background:{DK};opacity:.25;filter:blur(10px)"></div>'
             f'<div style="position:absolute;left:60px;bottom:30px;width:500px;height:300px;background:{L};border-radius:40px;transform:perspective(900px) rotateX(58deg);'
             f'box-shadow:0 30px 0 {S}"></div>'
             f'<div style="position:absolute;left:50%;bottom:110px;transform:translateX(-50%);filter:drop-shadow(0 24px 22px rgba(6,40,58,.35))">{icon_html}</div>'
             f'<div style="position:absolute;right:60px;top:0">{pin(110)}</div></div>')
    return plate


def pin(w=110, col=R):
    return (f'<svg class="obj" width="{w}" height="{int(w * 1.35)}" viewBox="0 0 100 135" fill="none"><ellipse cx="50" cy="128" rx="22" ry="6" fill="{DK}" opacity=".3"/>'
            f'<path d="M50 120 C10 70 4 52 4 44 A46 46 0 0 1 96 44 C96 52 90 70 50 120Z" fill="{col}"/><circle cx="50" cy="44" r="18" fill="{C}"/></svg>')


def icon_tile(name, col, size=260, bg=C):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:46px;background:{bg};display:flex;align-items:center;justify-content:center;'
            f'box-shadow:12px 12px 0 {N}">{ic(name, int(size * .58), col, 2.2)}</div>')


# ================================================================== MARDI 15 (J-10)
def mardi():
    g = H()
    d, s, j = g.D[1], [], 1
    s.append(frame(f'{d}_07h00_FB', j, bg=B, fg=C, cta='Écris ton total en commentaire', ctabg=R,
                   deco=ghost('F CFA', 330, C, -30, 980, .14, 4) + blob(560, -160, 700, 700, N, '50%', 0, .3),
                   inner=kick('Fais le calcul une fois', C) + title('Le vrai prix d’une livraison <span class="hl">faite soi-même</span>', 84, C, 900)
                   + ab(90, 300, receipt(), z=4) + ab(800, 200, sticker('À<br>REMPLIR', R, C, 12, 170), z=6)))

    sl = []
    sl.append(dict(bg=N, fg=C, deco=ghost('2', 900, S, 560, 240, .14, 5) + blob(-300, 600, 900, 900, R, '50%', 0, .3),
                   inner=g.ep_head(2) + title('La course', 150, C, 900, .95) + body('Mardi, Grâce a livré 3 tenues. Elle en a perdu 5.', 38, S, 620)
                   + ab(80, 420, pop(14, 760, 470, 200, 1.0, .5, 2.5, R, 'Mardi, 19 h', N), z=4)
                   + ab(800, 140, '<div class="epb"><small>ÉP.</small>2/7</div>', z=6)))
    sl.append(dict(bg=L, fg=N, deco=ghost('9 H', 500, B, 400, 760, .12, 5),
                   inner=g.ep_head(2, True) + title('Mardi, 9 h. <span class="hl">3 commandes.</span>', 96, N, 900)
                   + body('Odza, Etoudi, Mendong : trois bouts de la ville.', 40, N, 800) + ab(160, 400, map3(), z=4)))
    sl.append(dict(bg=B, fg=C, deco=ghost('11:40', 400, C, -20, 860, .14, 4),
                   inner=g.ep_head(2) + title('11 h 40. Bouchons à la <span class="hl">Poste centrale.</span>', 90, C, 900)
                   + body('Son téléphone vibre sans arrêt. Elle ne peut pas répondre.', 40, C, 800)
                   + ab(80, 360, vib_phone(), z=4) + ab(560, 420, clock(11, 40, 320, C, N, R), z=5)))
    sl.append(dict(bg=C, fg=N, deco=blob(-200, 820, 1500, 600, L, '0', -5),
                   inner=g.ep_head(2, True) + title('Pendant ce temps, <span class="hl">au salon…</span>', 92, N, 900)
                   + body('Une cliente venue pour 5 tenues. Personne pour ouvrir. Elle est allée ailleurs.', 40, N, 520)
                   + ab(520, 300, door(), z=4) + ab(40, 560, gift_count(), z=5)))
    sl.append(dict(bg=R, fg=C, deco=ghost('19 H', 520, C, 380, 780, .12, 5),
                   inner=g.ep_head(2) + title('19 h. Grâce rentre.', 96, C, 900)
                   + ab(0, 260, card3('<div style="font:900 180px/.9 Archivo;color:#1690C1">3</div><div style="font:800 46px/1.1 Archivo">tenues<br>livrées</div>', C, N, -4, 46, 420), z=4)
                   + ab(470, 380, card3('<div style="font:900 180px/.9 Archivo;color:#FBFBF8">5</div><div style="font:800 46px/1.1 Archivo">ventes<br>perdues</div>', N, C, 4, 46, 440, edge=DK), z=5)))
    sl.append(dict(bg=N, fg=C, deco=blob(500, 500, 900, 900, B, '50%', 0, .35),
                   inner=g.ep_head(2) + kick('Ce soir-là, elle se pose une question', S)
                   + title('« Est-ce que je suis une <span class="hlb">vendeuse</span>… ou une <span class="hl">livreuse</span> ? »', 80, C, 900, 1.04)
                   + ab(560, 410, pop(14, 380, 330, 160, 1.4, .5, 3, B), z=4)
                   + ab(0, 470, card3('<div style="font:900 44px/1.05 Archivo">Épisode 3 demain</div><div style="font:700 32px Inter;margin-top:8px;color:#1690C1">8 h · La rencontre</div>', C, N, -2, 36, 500), z=5)
                   + g.mention(C, 900), cta='Raconte en commentaire si ça t’est arrivé', ctabg=R))
    s.append(g.carousel(f'{d}_08h30_IG', j, sl))

    sit = [('Livrez-moi à 20 h ce soir', 'Ce soir c’est complet, demain 10 h c’est sûr. Je vous le réserve ?'),
           ('Faites un petit prix', 'Le prix ne bouge pas, mais je vous ajoute l’emballage cadeau.'),
           ('Je commande le 24 à 18 h', 'Les commandes de Noël sont closes, mais je vous livre le 26 au matin.'),
           ('Vous n’avez plus en rouge ?', 'Plus en rouge, mais le bordeaux est magnifique. Je vous envoie la photo ?'),
           ('Je paie la semaine prochaine', 'Vous payez à la livraison, en espèces ou Mobile Money.')]
    sl = [dict(bg=N, fg=C, deco=ghost('NON', 520, C, -20, 820, .13, 5),
               inner=kick('Le rush de Noël', S) + title('5 phrases pour dire <span class="hl">non</span> à un client sans le perdre', 96, C, 900)
               + body('Dire oui à tout en décembre, c’est promettre ce que tu ne peux pas tenir.', 40, S, 760)
               + ab(540, 560, f'<div class="stamp3">NON,<br>MAIS…</div>', z=5))]
    for k, (q, a) in enumerate(sit, 1):
        ph = phone(bub(q, 'l') + bub(a, 'r'), 780, 560, -2, -8)
        extra = (ab(0, 870, body('Un non bien dit fait revenir le client.', 40, R, 900, 800), z=6) if k == 5 else '')
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=ghost(str(k), 820, B, 600, 220, .13, 5),
                       inner=kick(f'Situation {k} / 5') + title(f'« {q} »', 84, N, 900) + ab(100, 260, ph, z=4) + extra,
                       cta='Enregistre le post'))
    s.append(g.carousel(f'{d}_12h00_FB', j, sl))

    s.append(frame(f'{d}_13h00_IG-cover', j, story=True, bg='#050F16', fg=C, light=False,
                   deco=('<div style="position:absolute;inset:0;background:radial-gradient(700px 600px at 50% 46%,rgba(147,36,30,.75),transparent 70%)"></div>'
                         + ghost('17:00', 420, C, -10, 1260, .10, 4)),
                   inner=f'<div style="text-align:center;font:800 30px Inter;letter-spacing:.34em;color:{S};margin-top:40px">CETTE ANNÉE… IL REVIENT</div>'
                   + ab(270, 330, clock(17, 0, 400, C, '#050F16', R), z=4)
                   + ab(0, 820, f'<div style="text-align:center;width:940px;font:900 210px/.86 Archivo;letter-spacing:-.05em;color:{C};text-shadow:0 8px 0 {R},0 30px 60px rgba(0,0,0,.6)">LE 24,<br>17 H</div>', z=6)
                   + ab(0, 1270, f'<div style="text-align:center;width:940px;font:700 34px/1.4 Inter;color:{S}">{fr("Tout le monde veut être livré. En même temps.")}</div>', z=6)))

    s.append(frame(f'{d}_19h30_FB', j, bg=L, fg=N, cta='Vote A, B ou C en commentaire',
                   deco=ghost('?', 1000, B, 560, 150, .12, 5),
                   inner=kick('Le dilemme de Noël') + title('Le client qui commande le 24 à 16 h : <span class="hl">tu acceptes ?</span>', 80, N, 900)
                   + ab(40, 290, card3(f'<div class="row" style="gap:22px">{ic("whatsapp", 70, B)}<div><div style="font:800 24px Inter;letter-spacing:.1em;color:{B};text-transform:uppercase">Nouveau message · 24 déc. 16:02</div>'
                                       f'<div style="font:800 44px/1.15 Archivo;margin-top:8px">{fr("« Vous pouvez me livrer avant 18 h ? »")}</div></div></div>', C, N, -2, 34, 860), z=5)
                   + ab(0, 500, vote3(), z=4) + ab(810, 520, clock(16, 2, 150), z=6)))

    st = [('Cette semaine, tu livres <span class="hl">toi-même ?</span>', 'Autocollant SONDAGE<br>Oui / Je délègue', 11, N),
          ('Ton niveau de <span class="hl">fatigue</span> de décembre', 'Autocollant CURSEUR', 14, B),
          ('Le méchant des vendeurs, <span class="hlw">c’est…</span>', 'Autocollant QUIZ<br>Le bouchon de la Poste · « Je suis à côté » · Le 24 à 17 h ✓', None, R),
          ('Ta pire course <span class="hl">de la semaine ?</span>', 'Autocollant QUESTIONS', 12, N)]
    for k, (t, z, n, bg) in enumerate(st, 1):
        vis = pop(n, 700, 520, 220, 1.1, .5, (-2, 2)[k % 2], R if bg != R else N) if n else clock(17, 0, 460, C, N, R)
        s.append(frame(f'{d}_20h30_IG-story-{k}', j, story=True, bg=bg, fg=C, count=f'{k} / 4',
                       deco=blob(400, 1100, 900, 900, B if bg != B else N, '50%', 0, .35),
                       inner=kick('Ton niveau de rush', S if bg != R else C) + title(t, 104, C, 900)
                       + ab(0 if n else 230, 470, vis, z=4) + ab(60, 1180, zone(z, 820, 240), z=6)))
    return page('Mardi 15 décembre', '\n'.join(s))


def map3():
    pins = [(150, 110, 'Etoudi'), (420, 250, 'Odza'), (90, 440, 'Mendong')]
    p = ''.join(f'<g transform="translate({x},{y})"><path d="M0 0 C-24 -32 -24 -58 0 -58 C24 -58 24 -32 0 0Z" fill="{R}"/><circle cy="-38" r="9" fill="{C}"/>'
                f'<text x="18" y="-6" font-family="Inter" font-weight="800" font-size="26" fill="{N}">{t}</text></g>' for x, y, t in pins)
    home = f'<g transform="translate(250,290)"><circle r="34" fill="{B}"/><path d="M-16 4 L0 -12 L16 4 V18 H-16Z" fill="{C}"/><text x="40" y="10" font-family="Inter" font-weight="900" font-size="26" fill="{B}">Biyem-Assi</text></g>'
    lines = ''.join(f'<path d="M230 300 Q{(230 + x) / 2 + 40} {(300 + y) / 2 - 60} {x} {y - 30}" stroke="{R}" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round" fill="none"/>' for x, y, _ in pins)
    return card3(f'<svg width="560" height="480" viewBox="0 0 560 480"><rect width="560" height="480" rx="24" fill="{C}"/>'
                 f'<path d="M0 170 Q240 140 560 220 M70 0 Q140 230 100 480 M320 0 Q360 240 470 480 M0 400 Q280 360 560 420" stroke="{S}" stroke-width="16" fill="none" opacity=".55"/>'
                 f'{lines}{home}{p}</svg>', C, N, -3, 18)


def gift_count():
    return card3(f'<div class="row" style="gap:20px">{ic("bag", 80, R)}<div style="font:900 46px/1.05 Archivo">5 tenues<br><span style="color:#93241E">parties ailleurs</span></div></div>', C, N, -4, 34, 440)


def vote3():
    out = ''
    for k, (l, t, col) in enumerate([('A', 'J’accepte et je cours', R), ('B', 'J’accepte, pour le 26', B), ('C', 'Je refuse poliment', N)]):
        out += (f'<div class="vbtn" style="margin-left:{k * 40}px"><b style="background:{col}">{l}</b><span>{fr(t)}</span></div>')
    return f'<div class="col" style="gap:26px">{out}</div>'


# ================================================================== MERCREDI 16 (J-9)
def mercredi():
    g = H()
    d, s, j = g.D[2], [], 2
    steps = [(17, 'Ton message arrive : on note tout', 'Article, adresse, repère, montant.', 230, .5, 1.05),
             (16, 'On regroupe par quartier', 'Les courses d’un même coin partent ensemble.', 160, .5, 1.0),
             (25, 'Le livreur passe chez toi', 'Tu n’as pas à sortir.', 130, .5, 1.3),
             (27, 'Il appelle ton client avant d’arriver', 'Pas de surprise à la porte.', 160, .45, 1.15),
             (24, 'Il encaisse, on te reverse', 'Le paiement à la livraison, sans courir.', 110, .5, 1.3)]
    sl = [dict(bg=N, fg=C, deco=ghost('5', 900, S, 560, 200, .13, 5) + blob(-300, 700, 900, 900, B, '50%', 0, .35),
               inner=kick('Coulisses', S) + title('Ce qui se passe entre ton message et <span class="hl">la porte de ton client</span>', 86, C, 900)
               + ab(80, 400, pop(26, 760, 420, 170, 1.0, .5, -2, R, '5 étapes que tu ne vois pas', R), z=4))]
    for k, (n, t, b, top, ox, z) in enumerate(steps, 1):
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=ghost(str(k), 820, B, 600, 240, .13, 5) + dotted(k),
                       inner=kick(f'Étape {k} / 5') + title(t, 88, N, 900) + body(b, 40, B, 800, 700)
                       + ab(120, 360 if len(t) < 30 else 420, pop(n, 680, 420, top, z, ox, (-2, 2)[k % 2], (B, R)[k % 2], str(k), N), z=4)))
    sl.append(dict(bg=B, fg=C, deco=ghost('TOI', 560, C, 300, 760, .13, 5),
                   inner=kick('Et toi, pendant ce temps ?', C) + title('<span class="hl">Tu vends.</span>', 150, C, 900)
                   + ab(140, 300, pop(19, 680, 500, 120, 1.15, .56, -2, N, 'Le live de 17 h', R), z=4),
                   cta='Pose ta question en commentaire'))
    s.append(g.carousel(f'{d}_07h30_FB', j, sl))

    sl = []
    sl.append(dict(bg=N, fg=C, deco=ghost('3', 900, S, 560, 240, .14, 5) + blob(600, -300, 800, 800, B, '50%', 0, .35),
                   inner=g.ep_head(3) + title('La rencontre', 124, C, 760, .95) + body('« L’an dernier, j’ai passé le 24 dans un taxi. Plus jamais. »', 38, S, 640)
                   + ab(80, 440, pop(15, 760, 460, 200, 1.0, .45, -2, B, 'Solange · Mokolo', R), z=4)
                   + ab(800, 160, '<div class="epb"><small>ÉP.</small>3/7</div>', z=6)))
    sl.append(dict(bg=L, fg=N, deco=blob(-200, 760, 1500, 700, S, '0', -6, .5),
                   inner=g.ep_head(3, True) + title('Mercredi, 7 h. Grâce raconte sa journée à <span class="hl">Solange.</span>', 80, N, 900)
                   + body('Solange vend des sacs à Mokolo.', 38, B, 800, 700)
                   + ab(0, 400, pop(23, 440, 420, 141, 1.55, .52, -3, B, 'Grâce', N), z=4)
                   + ab(480, 470, pop(15, 440, 420, 160, 1.35, .3, 3, R, 'Solange', R, 'r'), z=5)))
    sl.append(dict(bg=C, fg=N, deco=ghost('“', 1100, R, 400, -200, .10, 5),
                   inner=g.ep_head(3, True) + '<div class="qm">“</div>' + title('L’an dernier, j’ai passé <span class="hl">le 24 dans un taxi.</span> Plus jamais.', 92, N, 900)
                   + ab(0, 560, ribbon('Solange, vendeuse de sacs à Mokolo', N, C, -2, 34), z=5)
                   + ab(520, 640, pop(15, 400, 300, 150, 1.5, .3, 3, R), z=4)))
    sl.append(dict(bg=B, fg=C, deco=ghost('“', 1100, C, 420, -200, .12, 5),
                   inner=g.ep_head(3) + '<div class="qm" style="color:#FBFBF8">“</div>'
                   + title('Maintenant, j’envoie mes commandes à FS Express. Ils récupèrent, ils livrent, ils encaissent. <span class="hl">Moi, je vends.</span>', 74, C, 900, 1.06)
                   + ab(80, 660, parcel(240), z=4) + ab(340, 700, parcel(200, R, B), z=5) + ab(560, 640, scooter(300, R, N, C), z=4)))
    chat = (bub('Bonjour, je vends des tenues à Biyem-Assi. Décembre me dépasse…', 'r', True)
            + bub('Bonjour Grâce ! Décembre, on le connaît par cœur. Envoyez-nous vos commandes : on s’occupe de la route, vous gardez vos clientes.', 'l', True))
    sl.append(dict(bg=N, fg=C, deco=blob(-300, 300, 900, 900, B, '50%', 0, .4),
                   inner=g.ep_head(3) + title('Le soir, elle <span class="hlb">écrit.</span>', 100, C, 900)
                   + ab(170, 200, phone(f'<div class="wah">{ic("whatsapp", 40, C)}<span>FS Express</span></div>{chat}', 640, 860, -3, 10, False), z=4)))
    sl.append(dict(bg=R, fg=C, deco=ghost('?', 1100, C, 540, 60, .12, 5),
                   inner=g.ep_head(3) + title('Elle hésite encore.', 100, C, 900)
                   + ab(0, 300, card3('<div style="font:900 52px/1.1 Archivo">« Et si le client est absent ? »</div>', C, N, -3, 40, 760), z=4)
                   + ab(140, 470, card3('<div style="font:900 52px/1.1 Archivo">« Et l’argent ? »</div>', N, C, 2, 40, 600, edge=DK), z=5)
                   + ab(0, 700, body('Épisode 4 demain, 8 h 30 : le plan.', 40, C, 800, 800), z=5) + g.mention(C, 820),
                   cta='Écris ta question en commentaire', ctabg=N))
    s.append(g.carousel(f'{d}_08h00_IG', j, sl))

    tips = [('Un repère, pas un portail', 'Pharmacie, école, station : le livreur trouve du premier coup.', 'pin'),
            ('Un numéro qui répond', 'Le client doit décrocher quand le livreur appelle.', 'phone'),
            ('Le montant exact sur le colis', 'Écrit sur l’étiquette : pas de discussion à la porte.', 'cash'),
            ('Le colis prêt et fermé', 'Quand le livreur arrive, il repart tout de suite.', 'box'),
            ('Préviens ton client', '« Un livreur va vous appeler aujourd’hui. »', 'chat'),
            ('Le nom sur l’étiquette', 'Surtout quand tu envoies plusieurs colis d’un coup.', 'tag')]
    sl = [dict(bg=C, fg=N, deco=blob(-200, 760, 1500, 700, L, '0', -5) + ghost('6', 900, B, 560, 220, .12, 5),
               inner=kick('Conseils du terrain') + title('Ce que nos livreurs aimeraient que <span class="hl">tous les vendeurs</span> sachent', 84, N, 900)
               + ab(60, 400, pop(4, 760, 430, 200, 1.0, .5, 2, B, '6 conseils qui font gagner du temps', R), z=4))]
    for k, (t, b, icn) in enumerate(tips, 1):
        sl.append(dict(bg=(L, N)[k % 2], fg=(N, C)[k % 2], deco=ghost(str(k), 820, (B, S)[k % 2], 600, 260, .13, 5),
                       inner=kick(f'Conseil {k} / 6', (B, S)[k % 2]) + title(t, 96, (N, C)[k % 2], 900) + body(b, 40, (N, S)[k % 2], 760)
                       + ab(60, 560, icon_tile(icn, (R, B)[k % 2], 300, C), z=4)
                       + ab(420, 380, cut((4, 18, 11, 18, 4, 11)[k - 1], 620 if k not in (2, 4) else 460, k in (1, 5), fade=82), z=5)))
    sl.append(dict(bg=B, fg=C, deco=ghost('✓', 900, C, 520, 260, .12, 5),
                   inner=kick('À retenir', C) + title('Un colis bien préparé <span class="hl">arrive plus vite.</span>', 110, C, 900)
                   + ab(120, 460, parcel(340), z=4) + ab(480, 500, parcel(260, R, B), z=5),
                   cta='Enregistre et partage à ton équipe'))
    s.append(g.carousel(f'{d}_12h30_FB', j, sl))

    s.append(frame(f'{d}_13h00_IG-cover', j, story=True, bg=B, fg=C, deco=ghost('DING', 460, C, -20, 1240, .14, 5),
                   inner=kick('Reel · coulisses', C) + title('Ding. <span class="hl">Et après ?</span>', 150, C, 900)
                   + ab(40, 360, card3(f'<div class="row" style="gap:22px">{ic("whatsapp", 80, B)}<div><div style="font:800 24px Inter;letter-spacing:.1em;color:{B};text-transform:uppercase">Nouvelle commande</div>'
                                       f'<div style="font:800 44px/1.15 Archivo;margin-top:6px">Robe rouge · Bastos · 15 000 F</div></div></div>', C, N, -3, 34, 840), z=6)
                   + ab(80, 760, pop(16, 760, 600, 240, 1.0, .5, 2, N), z=4)))

    states = [(19, '1er déc. : motivée', B), (3, '8 déc. : organisée', R), (23, '16 déc. : 47 onglets ouverts', N), (None, '24 déc. : ?', R)]
    grid = ''
    for k, (n, lab, col) in enumerate(states):
        x, y = (k % 2) * 480, 220 + (k // 2) * 350
        if n:
            v = pop(n, 400, 220, {19: 90, 3: 90, 23: 100}[n], 1.2, {19: .56, 3: .5, 23: .52}[n], (-3, 2, 2, -2)[k], col, '', R)
        else:
            v = (f'<div style="width:428px;height:338px;position:relative;transform:rotate(-2deg)"><div class="qbox" style="height:248px;margin-top:90px">?</div></div>')
        grid += ab(x, y, v, z=4) + ab(x + 20, y + 300, ribbon(lab, col if col != N else R, C, (-3, 2, 2, -2)[k], 26 if len(lab) > 22 else 30), z=7)
    s.append(frame(f'{d}_19h00_FB', j, bg=L, fg=N, cta='Complète la case du 24 en commentaire', deco='',
                   inner=kick('On est le 16. On ne juge personne.') + title('Les vendeurs en décembre, <span class="hl">en 4 états</span>', 84, N, 900) + grid))

    places = [('cross', 'Pharmacie', '« En face de la pharmacie du carrefour »', R), ('school', 'École', '« Derrière l’école publique »', B),
              ('fuel', 'Station', '« 50 m après la station »', R), ('pin', 'Carrefour nommé', '« Carrefour Biscuiterie, côté boulangerie »', B),
              ('church', 'Église ou mosquée', '« La rue de l’église, 3e maison »', R), ('store', 'Boutique avec enseigne', '« À côté de la quincaillerie »', B)]
    sl = [dict(bg=N, fg=C, deco=blob(-300, 600, 900, 900, B, '50%', 0, .35),
               inner=kick('À enregistrer', S) + title('« Le portail noir » <span class="hl">n’est pas une adresse</span>', 96, C, 900)
               + body('6 repères qui marchent vraiment à Yaoundé.', 40, S, 800) + ab(240, 480, gate(True, 480), z=4))]
    for k, (icn, name, phrase, col) in enumerate(places, 1):
        ih = church(300) if icn == 'church' else icon_tile(icn, col, 280, C)
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=ghost(str(k), 820, B, 620, 260, .12, 5),
                       inner=kick(f'Repère {k} / 6') + title(name, 112, N, 900) + body(phrase, 44, col, 860, 800)
                       + ab(170, 460, landmark(ih, name, phrase, col), z=4, extra='transform:scale(1.25);transform-origin:50% 0')))
    bad = ''.join(f'<div class="badr">{ic("x", 56, R)}<span>{fr(t)}</span></div>' for t in ['« Le portail noir »', '« Le manguier »', '« Derrière chez Paul »'])
    msg = bub('Pour que le livreur vous trouve vite : quel repère près de chez vous ? Pharmacie, école, station…', 'r')
    sl[-1]['inner'] += ''
    sl.append(dict(bg=R, fg=C, deco=ghost('✕', 900, C, 560, 200, .12, 5),
                   inner=kick('Et ceux qui ne marchent pas', C) + title('À oublier', 130, C, 900) + ab(0, 260, f'<div class="col" style="gap:26px">{bad}</div>', z=4)
                   + ab(600, 300, gate(True, 330), z=3)))
    sl.append(dict(bg=B, fg=C, deco=ghost('✓', 900, C, 560, 200, .12, 5),
                   inner=kick('Le message à envoyer à ton client', C) + title('Copie-le dans tes <span class="hl">réponses rapides</span>', 92, C, 900)
                   + ab(130, 300, phone(msg, 700, 560, -3, 8), z=4), cta='Enregistre le carrousel'))
    s.append(g.carousel(f'{d}_20h30_IG', j, sl))
    return page('Mercredi 16 décembre', '\n'.join(s))


def dotted(k):
    return f'<svg style="position:absolute;left:0;top:0" width="1080" height="1350"><path d="M-20 1200 C 300 1100, 700 1250, 1100 1080" stroke="#93241E" stroke-width="8" stroke-dasharray="6 22" stroke-linecap="round" fill="none" opacity=".55"/></svg>'


CSS_A = """
.rc{width:760px;background:#FBFBF8;color:#0A3D57;padding:44px 48px 70px;transform:rotate(-4deg) perspective(1400px) rotateX(8deg);box-shadow:0 40px 60px rgba(6,40,58,.45),inset 0 0 60px rgba(10,61,87,.06);position:relative;
  -webkit-mask:linear-gradient(#000,#000) top/100% calc(100% - 24px) no-repeat,conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) bottom/36px 24px repeat-x}
.rc-h{font:900 44px/1.05 Archivo;text-transform:uppercase;letter-spacing:-.01em;text-align:center}
.rc-sub{font:600 22px Inter;text-align:center;opacity:.6;margin:8px 0 26px;letter-spacing:.14em;text-transform:uppercase;border-bottom:4px dashed #CDE7F3;padding-bottom:22px}
.rc-l{display:flex;align-items:flex-end;gap:14px;font:700 32px/1.2 'Courier New',monospace;margin:20px 0}
.rc-l span{flex:0 1 auto}.rc-l i{flex:1;border-bottom:4px dotted #1690C1;margin-bottom:8px}.rc-l b{color:#93241E}
.rc-tot{display:flex;justify-content:space-between;align-items:center;gap:20px;border-top:5px solid #0A3D57;margin-top:30px;padding-top:24px;font:900 36px/1.15 Archivo}
.rc-tot b{font-size:56px;color:#93241E;white-space:nowrap}
.stamp3{display:inline-block;border:12px solid #93241E;color:#93241E;background:#FBFBF8;border-radius:26px;padding:16px 34px;font:900 92px/0.95 Archivo;transform:rotate(-9deg);box-shadow:0 26px 40px rgba(0,0,0,.35)}
.vbtn{display:flex;align-items:center;gap:26px;background:#FBFBF8;border-radius:30px;padding:18px 34px 18px 18px;width:760px;box-shadow:10px 10px 0 #0A3D57,0 24px 40px rgba(6,40,58,.25)}
.vbtn b{width:92px;height:92px;border-radius:22px;color:#FBFBF8;font:900 58px/92px Archivo;text-align:center;box-shadow:inset 0 -8px 0 rgba(0,0,0,.2)}
.vbtn span{font:800 42px/1.1 Archivo;color:#0A3D57}
.wah{display:flex;align-items:center;gap:14px;background:#0A3D57;color:#FBFBF8;margin:-80px -28px 10px;padding:80px 28px 22px;font:800 30px Inter}
.qbox{position:absolute;left:0;top:0;width:428px;height:278px;margin-top:100px;border-radius:40px;border:8px dashed #93241E;background:#FBFBF8;display:flex;align-items:center;justify-content:center;font:900 200px Archivo;color:#93241E;box-shadow:0 30px 50px rgba(6,40,58,.25)}
.badr{display:flex;align-items:center;gap:24px;background:#FBFBF8;color:#0A3D57;border-radius:28px;padding:22px 30px;width:560px;font:800 44px/1.1 Archivo;text-decoration:line-through;text-decoration-color:#93241E;text-decoration-thickness:6px;box-shadow:10px 10px 0 #6E1A15}
"""
