# Jeudi 17 au dimanche 20 (importé par gen.py).
from lib import *
from days_a import zone, icon_tile, pin, H

WA_PILL = 'Ta première livraison sur WhatsApp : 6 42 35 08 74'


def epb(n):
    return f'<div class="epb"><small>ÉP.</small>{n}/7</div>'


def nav(t, sub, col=B):
    return card3(f'<div style="font:900 44px/1.05 Archivo">{fr(t)}</div><div style="font:700 32px Inter;margin-top:8px;color:{col}">{fr(sub)}</div>', C, N, -2, 34, 560)


# ================================================================== JEUDI 17 (J-8)
def jeudi():
    g = H()
    d, s, j = g.D[3], [], 3
    steps = [(10, 'Tu nous envoies la commande sur WhatsApp', 170, .62, B, 1.5), (6, 'On récupère et on livre ton client', 150, .45, R, 1.25),
             (9, 'On encaisse et on te reverse', 60, .5, N, 1.3)]
    row = ''
    for i, (n, t, top, ox, pl, z) in enumerate(steps):
        row += ab(i * 322 - 6, 350 + i * 18, f'<div class="col" style="align-items:flex-start;gap:40px">'
                  f'{pop(n, 270, 370, int(top * .8), z, ox, (-2, 2, -1)[i], pl, str(i + 1), R if i != 1 else N)}'
                  f'<div style="font:800 36px/1.15 Archivo;color:{N};width:290px;padding-left:6px">{fr(t)}</div></div>', z=4 + i)
    s.append(frame(f'{d}_07h00_FB', j, bg=C, fg=N, cta=WA_PILL,
                   deco=blob(-260, 560, 1600, 560, L, '0', -6) + ghost('3', 760, B, 660, 360, .12, 5),
                   inner=kick('7 jours avant Noël') + title('Ton plan pour les <span class="hl">7 derniers jours</span>', 92, N, 960)
                   + row))

    sl = []
    sl.append(dict(bg=N, fg=C, deco=ghost('4', 900, S, 560, 240, .14, 5) + blob(600, -300, 800, 800, B, '50%', 0, .35),
                   inner=g.ep_head(4) + title('Le plan', 150, C, 760, .95) + body('Jeudi, Grâce a livré 6 clientes. Sans quitter son salon.', 38, S, 640)
                   + ab(80, 430, pop(2, 760, 460, 210, 1.0, .5, -2, B, 'Jeudi, 8 h', R), z=4) + ab(800, 150, epb(4), z=6)))
    eps = [(2, '8 h. <span class="hl">Étape 1</span>', 'Elle emballe ses 6 commandes et envoie la liste sur WhatsApp : nom, quartier, repère, montant.', 200, .45, 1.2, L, N),
           (6, '10 h. <span class="hl">Étape 2</span>', 'Le livreur récupère les 6 colis au salon. Elle n’a pas bougé.', 190, .35, 1.25, C, N),
           (1, 'Pendant ce temps : <span class="hlb">un live.</span>', '40 minutes en direct. De nouvelles commandes.', 180, .3, 1.25, B, C),
           (9, 'Le soir. <span class="hl">Étape 3</span>', 'Les clientes ont payé à la livraison. Le montant lui est reversé.', 80, .5, 1.2, L, N)]
    for k, (n, t, b, top, ox, z, bg, fg) in enumerate(eps):
        st = (ab(720, 330, sticker('<div><div style="font:900 40px/1 Archivo">LIVE</div><div style="font:800 18px Inter">● 40 min</div></div>', R, C, 10, 170), z=6) if n == 1 else '')
        sl.append(dict(bg=bg, fg=fg, deco=ghost(str(k + 1), 820, S if bg == B else B, 600, 260, .13, 5),
                       inner=g.ep_head(4, bg != B) + title(t, 96, fg, 900) + body(b, 38, fg, 860)
                       + ab(100, 400 if len(b) < 70 else 440, pop(n, 720, 400, top, z, ox, (-2, 2)[k % 2], (R, B, N, R)[k], '', R), z=4) + st))
    sl.append(dict(bg=R, fg=C, deco=ghost('?', 1000, C, 560, 100, .12, 5),
                   inner=g.ep_head(4) + title('Et ses questions d’hier ?', 96, C, 900)
                   + body('Client absent, argent, quartiers, frais : les réponses sont dans notre FAQ, aujourd’hui à 12 h 30 sur Facebook.', 40, C, 860)
                   + ab(0, 540, nav('Épisode 5 demain', '8 h · Le choix'), z=4) + g.mention(C, 820), cta='Écris-nous sur WhatsApp : 6 42 35 08 74', ctabg=N))
    s.append(g.carousel(f'{d}_08h30_IG', j, sl))

    qs = ['Et si le client est absent ?', 'Et s’il refuse le colis ?', 'Qui encaisse, et quand je reçois mon argent ?',
          'Vous livrez dans quels quartiers ?', 'Comment sont calculés les frais ?', 'Il faut beaucoup de commandes pour commencer ?']
    sl = [dict(bg=N, fg=C, deco=ghost('?', 1100, S, 520, 40, .12, 5) + blob(-300, 700, 900, 900, B, '50%', 0, .35),
               inner=kick('Avant d’essayer', S) + title('Vos 6 questions, <span class="hl">nos réponses</span>', 104, C, 900)
               + body('« Et si le client n’est pas là ? » Les vraies questions que vous nous posez.', 38, S, 820)
               + ab(120, 470, pop(19, 700, 420, 160, 1.1, .5, -2, B), z=4))]
    for k, q in enumerate(qs, 1):
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=ghost(str(k), 820, B, 600, 260, .12, 5),
                       inner=kick(f'Question {k} / 6') + title(f'« {q} »', 84, N, 900)
                       + ab(0, 330, card3(f'<div class="row" style="gap:20px;margin-bottom:18px">{ic("check", 54, B)}<div style="font:800 26px Inter;letter-spacing:.14em;text-transform:uppercase;color:{B}">Notre réponse</div></div>'
                                          f'<div class="ansz">Réponse à écrire et à valider par l’équipe FS Express</div>', C, N, -1, 40, 900), z=4)
                       + ab(660, 660, cut(19, 380, fade=85), z=5), cta='Pose ta question sur WhatsApp : 6 42 35 08 74'))
    s.append(g.carousel(f'{d}_12h30_FB-AVALIDER', j, sl))

    s.append(frame(f'{d}_13h00_IG-cover', j, story=True, bg=L, fg=N, deco=ghost('30 S', 520, B, -20, 1240, .14, 5),
                   inner=kick('Reel · tutoriel') + title('Un colis prêt à partir en <span class="hl">30 secondes</span>', 120, N, 900)
                   + ab(60, 560, pop(2, 780, 620, 230, 1.0, .45, -2, B), z=4)
                   + ab(650, 430, sticker('<div><div style="font:900 80px/1 Archivo">0:30</div><div style="font:800 20px Inter;letter-spacing:.14em">CHRONO</div></div>', R, C, 8, 240), z=6)
                   + ab(40, 1270, label_card(), z=6)))

    aff = [('Le livreur peut encaisser pour toi', 'VRAI'), ('Le portail noir est un bon repère', 'FAUX'),
           ('Il faut une boutique pour se faire livrer', 'FAUX'), ('Plus tu commandes tard, plus tu risques de livrer après Noël', 'VRAI')]
    sl = []
    for k, (a, r) in enumerate(aff, 1):
        sl.append(dict(bg=(B, N)[k % 2], fg=C, deco=ghost('?', 1100, C, 540, 60, .12, 5),
                       inner=kick(f'Vrai ou faux · {k} / 4', C) + title('Vrai ou faux ?', 100, C, 900)
                       + ab(0, 200, card3(f'<div style="font:900 64px/1.08 Archivo">« {fr(a)} »</div>', C, N, -2, 50, 900), z=4)
                       + ab(60, 620, '<div class="row" style="gap:60px"><div class="vf3" style="background:#1690C1">VRAI</div><div class="vf3" style="background:#93241E">FAUX</div></div>', z=5)))
    res = ''.join(f'<div class="resr"><span>{fr(a)}</span><b style="background:{B if r == "VRAI" else R}">{r}</b></div>' for a, r in aff)
    sl.append(dict(bg=C, fg=N, deco=blob(-200, 900, 1500, 600, L, '0', -5),
                   inner=kick('Les réponses') + title('Alors, <span class="hl">ton score ?</span>', 104, N, 900)
                   + ab(0, 230, f'<div class="col" style="gap:22px">{res}</div>', z=4), cta='Écris ton score sur 4 en commentaire'))
    s.append(g.carousel(f'{d}_19h30_FB', j, sl))

    st = [('Ta date limite de Noël, <span class="hl">tu l’as annoncée ?</span>', 'Autocollant QUIZ<br>Oui · Pas encore · C’est quoi ?', None, N),
          ('Tes colis ont une <span class="hlw">étiquette complète ?</span>', 'Autocollant QUIZ<br>Toujours · Parfois · Jamais', 2, B),
          ('Ce week-end, tu livres <span class="hl">encore toi-même ?</span>', 'Autocollant SONDAGE<br>Oui · Je délègue', 14, N),
          ('Ce week-end, laisse la route <span class="hl">à quelqu’un d’autre</span>', 'Autocollant LIEN<br>wa.me/237642350874', 10, R)]
    for k, (t, z, n, bg) in enumerate(st, 1):
        vis = pop(n, 700, 520, 220, 1.1, .5, (-2, 2)[k % 2], R if bg != R else N) if n else g.calendar_mini()
        s.append(frame(f'{d}_20h30_IG-story-{k}', j, story=True, bg=bg, fg=C, count=f'{k} / 4',
                       deco=blob(400, 1100, 900, 900, B if bg != B else N, '50%', 0, .35),
                       inner=kick('Teste ton plan anti-rush', S if bg != R else C) + title(t, 100, C, 900)
                       + ab(0 if n else 230, 470, vis, z=4, extra='' if n else 'transform:scale(1.3);transform-origin:0 0') + ab(60, 1180, zone(z, 820, 240), z=6)))
    return page('Jeudi 17 décembre', '\n'.join(s))


def label_card():
    rows = ''.join(f'<div style="display:flex;gap:14px;font:700 28px Inter;margin:6px 0"><b style="width:170px;color:{B}">{a}</b><span>{fr(b)}</span></div>'
                   for a, b in [('Client', 'Mme Ndzana'), ('Quartier', 'Bastos'), ('Repère', 'Pharmacie du carrefour'), ('Tél.', '6XX XX XX XX'), ('À encaisser', '15 000 F')])
    return card3(f'<div style="font:900 30px Archivo;letter-spacing:.14em;color:{R};margin-bottom:10px">ÉTIQUETTE</div>{rows}', C, N, -3, 30, 620)


# ================================================================== VENDREDI 18 (J-7)
def poster(name, j, story=False):
    crew = (ab(-40, 160, cut(4, 520, fade=55), z=3) + ab(620, 150, cut(16, 560, fade=55), z=3) + ab(260, 90, cut(11, 640, fade=66), z=5))
    y = 660 if not story else 1180
    if story:
        crew = (ab(-70, 330, cut(4, 760, fade=60), z=3) + ab(560, 300, cut(16, 800, fade=58), z=3) + ab(170, 200, cut(11, 960, fade=70), z=5))
    txt = (f'<div style="text-align:center;width:{940 if story else 960}px"><div style="font:900 40px/1 Archivo;letter-spacing:.32em;color:{S}">FS EXPRESS</div>'
           f'<div style="font:900 {120 if story else 104}px/.9 Archivo;letter-spacing:-.04em;color:{C};text-shadow:0 6px 0 {R},0 18px 40px rgba(0,0,0,.5);margin-top:10px">L’ÉQUIPE EST<br>AU COMPLET</div>'
           + ('' if story else f'<div style="font:700 21px/1.4 Inter;letter-spacing:.16em;color:{S};margin-top:20px;text-transform:uppercase">Une production des vendeurs de Yaoundé · En circulation tous les jours</div>')
           + '</div>')
    deco = ('<div style="position:absolute;inset:0;background:radial-gradient(600px 560px at 50% 42%,rgba(22,144,193,.8),transparent 70%),'
            'linear-gradient(180deg,#06283A 0%,#0A3D57 55%,#06283A 100%)"></div>')
    head = f'<div style="text-align:center;font:800 27px Inter;letter-spacing:.3em;color:{S}">{"LE 24 APPROCHE. ILS SONT PRÊTS." if not story else "DUNESDAY, VERSION YAOUNDÉ"}</div>'
    return frame(name, j, story=story, bg=DK, fg=C, cta='' if story else 'Écris A ou D en commentaire', deco=deco,
                 inner=head + crew + ab(0, y, txt, z=8))


def two_paths():
    return (f'<svg class="obj" width="940" height="620" viewBox="0 0 940 620" fill="none">'
            f'<path d="M470 620 C 470 480, 200 420, 150 250" stroke="{RD}" stroke-width="120" stroke-linecap="round"/>'
            f'<path d="M470 620 C 470 480, 740 420, 790 250" stroke="{N}" stroke-width="120" stroke-linecap="round"/>'
            f'<path d="M470 620 C 470 480, 200 420, 150 250" stroke="{C}" stroke-width="6" stroke-dasharray="18 22"/>'
            f'<path d="M470 620 C 470 480, 740 420, 790 250" stroke="{C}" stroke-width="6" stroke-dasharray="18 22"/></svg>')


def mailbox(w=520):
    env = ''.join(f'<g transform="translate({x},{y}) rotate({r})"><rect width="150" height="100" rx="10" fill="{C}" stroke="{N}" stroke-width="5"/>'
                  f'<path d="M0 0 L75 56 L150 0" stroke="{N}" stroke-width="5" fill="none"/></g>' for x, y, r in [(150, 20, -14), (300, -10, 10), (40, 90, -30)])
    return (f'<svg class="obj" width="{w}" height="{int(w * 1.15)}" viewBox="0 0 520 600" fill="none">{env}'
            f'<ellipse cx="260" cy="580" rx="200" ry="18" fill="{DK}" opacity=".35"/>'
            f'<rect x="230" y="360" width="60" height="220" fill="{N}"/>'
            f'<path d="M80 250 Q80 160 170 160 L350 160 Q440 160 440 250 L440 380 L80 380 Z" fill="{R}"/>'
            f'<path d="M440 250 L480 230 L480 360 L440 380Z" fill="{RD}"/><path d="M170 160 L210 140 L390 140 Q470 140 480 230 L440 250 Q440 160 350 160Z" fill="#B23A33"/>'
            f'<rect x="150" y="225" width="220" height="26" rx="13" fill="{DK}"/><rect x="160" y="230" width="200" height="8" rx="4" fill="{S}" opacity=".8"/>'
            f'<rect x="400" y="190" width="14" height="110" fill="{C}"/><rect x="400" y="190" width="60" height="40" fill="{C}"/></svg>')


def vendredi():
    g = H()
    d, s, j = g.D[4], [], 4
    s.append(poster(f'{d}_07h30_FB', j))

    sl = []
    sl.append(dict(bg=N, fg=C, deco=ghost('5', 900, S, 560, 240, .14, 5) + blob(600, -300, 800, 800, B, '50%', 0, .35),
                   inner=g.ep_head(5) + title('Le choix', 150, C, 760, .95) + body('Vendredi 15 h 30, les écoles ferment. Grâce doit choisir.', 38, S, 640)
                   + ab(80, 430, pop(10, 760, 460, 230, 1.0, .55, 2, R, 'Vendredi, 15 h 30', N), z=4) + ab(800, 150, epb(5), z=6)))
    sl.append(dict(bg=L, fg=N, deco=ghost('15:30', 400, B, -20, 860, .13, 4),
                   inner=g.ep_head(5, True) + title('Vendredi 18, 15 h 30. <span class="hl">Les écoles ferment.</span>', 92, N, 900)
                   + body('Maëlle est en vacances. Le week-end le plus chargé de l’année commence.', 40, N, 860)
                   + ab(80, 470, icon_tile('school', B, 320, C), z=4) + ab(520, 450, clock(15, 30, 340), z=4)))
    sl.append(dict(bg=B, fg=C, deco='',
                   inner=g.ep_head(5) + title('Deux chemins.', 110, C, 900)
                   + ab(-10, 220, two_paths(), z=3)
                   + ab(0, 270, card3('<div style="font:900 46px/1.05 Archivo">Courir tout<br>le week-end</div>', R, C, -4, 30, 380, edge=RD), z=5)
                   + ab(540, 270, card3('<div style="font:900 46px/1.05 Archivo">Confier ses<br>livraisons</div>', C, N, 4, 30, 400), z=5)
                   + ab(60, 560, ic('alert', 120, C), z=5) + ab(780, 560, ic('home', 120, C), z=5)))
    sl.append(dict(bg=C, fg=N, deco=blob(-200, 760, 1500, 700, L, '0', -5),
                   inner=g.ep_head(5, True) + title('Elle fait <span class="hl">le calcul.</span>', 110, N, 900)
                   + ab(0, 330, card3(f'<div class="row" style="gap:34px;justify-content:center">{clock(1, 0, 200)}'
                                      f'<div style="font:900 120px Archivo;color:{R}">=</div>{ic("phone-off", 180, N)}</div>'
                                      f'<div style="font:800 48px/1.15 Archivo;text-align:center;margin-top:30px">{fr("Une heure dans un taxi, c’est une heure où elle ne répond à personne.")}</div>', C, N, -2, 50, 900), z=4)))
    sl.append(dict(bg=N, fg=C, deco=blob(-300, 300, 900, 900, B, '50%', 0, .4),
                   inner=g.ep_head(5) + title('Elle envoie <span class="hlb">le message.</span>', 96, C, 900)
                   + ab(170, 300, phone(f'<div class="wah">{ic("whatsapp", 40, C)}<span>FS Express</span></div>'
                                        + bub('C’est bon. À partir d’aujourd’hui, vous livrez tout.', 'r') + '<div class="ticks">✓✓ 15:42</div>'
                                        + bub('Bien reçu, Grâce ! On passe récupérer à 16 h 30.', 'l', True), 640, 760, -3, 10), z=4)))
    sl.append(dict(bg=R, fg=C, deco=ghost('?', 1000, C, 560, 80, .12, 5),
                   inner=g.ep_head(5) + title('Et toi, tu prends quel chemin <span class="hlw">ce week-end ?</span>', 100, C, 900)
                   + ab(0, 440, nav('Épisode 6 demain', '9 h · Le samedi qui n’a pas eu lieu'), z=4) + g.mention(C, 700), cta=WA_PILL, ctabg=N))
    s.append(g.carousel(f'{d}_08h00_IG', j, sl))

    tips = [('Tes lives pendant la sieste', 'Ou après le dîner, quand la maison est calme.', 'video', None),
            ('Les colis avant le réveil', 'Emballe le matin, tout est prêt quand le livreur arrive.', 'box', 2),
            ('Une mission pour les enfants', 'Plier les sachets, coller les étiquettes : ils adorent.', 'star', None),
            ('Une heure « famille » annoncée', 'Dis-la à tes clients : « Je réponds à partir de 15 h. »', 'heart', None),
            ('Ne sors plus pour livrer', 'Avec les enfants, chaque sortie prend le double de temps.', 'moto', 6)]
    sl = [dict(bg=B, fg=C, deco=doodles() + ghost('15:30', 360, C, -20, 960, .12, 4),
               inner=kick('Vacances de Noël · dès 15 h 30', C) + title('Vendre avec les enfants à la maison : <span class="hl">le guide de survie</span>', 84, C, 900)
               + ab(100, 400, pop(20, 740, 420, 190, 1.0, .5, -2, N), z=4))]
    for k, (t, b, icn, n) in enumerate(tips, 1):
        vis = (pop(n, 520, 300 if k == 5 else 340, 150, 1.3, .45, 2, (R, B)[k % 2]) if n else icon_tile(icn, (R, B)[k % 2], 320, C))
        extra = ab(0, 885, body('Les vacances, c’est aussi pour toi.', 44, R, 900, 900), z=6) if k == 5 else ''
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=doodles(.5) + ghost(str(k), 820, B, 600, 260, .12, 5),
                       inner=kick(f'Astuce {k} / 5') + title(t, 96, N, 900) + body(b, 40, N, 820)
                       + ab(200 if n else 300, (380 if k == 5 else 430) if n else 470, vis, z=4) + extra, cta='Partage ton astuce en commentaire'))
    s.append(g.carousel(f'{d}_12h00_FB', j, sl))

    s.append(poster(f'{d}_13h00_IG-cover', j, story=True))

    s.append(frame(f'{d}_18h30_FB', j, bg=N, fg=C, cta='Confesse-toi en commentaire ou en privé',
                   deco=ghost('?', 1000, S, 560, 120, .12, 5) + blob(-300, 600, 900, 900, B, '50%', 0, .35),
                   inner=kick('Vendredi confessions', S) + title('Ta pire erreur de livraison <span class="hl">de 2026 ?</span>', 100, C, 900)
                   + ab(200, 330, mailbox(520), z=4) + ab(700, 360, sticker('Anonymat<br>garanti', C, R, 10, 200), z=6)))

    s.append(frame(f'{d}_20h30_IG-story-1', j, story=True, bg=N, fg=C, count='1 / 3', deco=blob(400, 1100, 900, 900, B, '50%', 0, .35),
                   inner=kick('Dunesday', S) + title('Ce week-end : <span class="hl">Doomsday</span> ou <span class="hlb">Dune</span> ?', 104, C, 900)
                   + ab(0, 400, film_posters(), z=4) + ab(60, 1180, zone('Autocollant SONDAGE<br>A · D', 820, 240), z=6)))
    s.append(frame(f'{d}_20h30_IG-story-2', j, story=True, bg=R, fg=C, count='2 / 3', deco=blob(400, 1100, 900, 900, N, '50%', 0, .35),
                   inner=kick('Vendredi confessions', C) + title('Ta pire erreur de livraison de 2026 ? <span class="hlw">(anonyme)</span>', 96, C, 900)
                   + ab(210, 470, mailbox(520), z=4) + ab(60, 1180, zone('Autocollant QUESTIONS', 820, 240), z=6)))
    s.append(frame(f'{d}_20h30_IG-story-3', j, story=True, bg=B, fg=C, count='3 / 3', deco=blob(400, 1100, 900, 900, N, '50%', 0, .35),
                   inner=kick('Dernière ligne droite', C) + title('Ton niveau de préparation <span class="hl">pour le 24</span>', 104, C, 900)
                   + ab(80, 500, pop(2, 760, 480, 200, 1.0, .45, -2, N), z=4) + ab(60, 1180, zone('Autocollant CURSEUR', 820, 240), z=6)))
    return page('Vendredi 18 décembre', '\n'.join(s))


def doodles(op=.9):
    return (f'<svg style="position:absolute;left:0;top:0;opacity:{op}" width="1080" height="1350" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<g stroke="{S}" stroke-width="7"><circle cx="930" cy="1010" r="44"/><path d="M930 940v-24M930 1104v-24M860 1010h-24M1024 1010h-24M881 961l-16-16M995 1075l-16-16M881 1059l-16 16M995 945l-16 16"/></g>'
            f'<g stroke="{R}" stroke-width="7" opacity=".7"><path d="M40 1150 l70 -60 l70 60 v80 h-140z M90 1230 v-40 h40 v40"/></g>'
            f'<path d="M820 180 q20 -30 40 0 t40 0 t40 0" stroke="{S}" stroke-width="7" opacity=".7"/></svg>')


def film_posters():
    from lib import scooter
    met = ''.join(f'<g transform="translate({x},{y}) rotate(25)"><rect x="-150" y="-6" width="140" height="12" rx="6" fill="{C}" opacity=".35"/>'
                  f'<rect x="-20" y="-26" width="64" height="52" rx="14" fill="{C}"/><path d="M-6 -8 h36 v16 h-20 l-10 8 v-8 h-6 z" fill="{R}"/></g>'
                  for x, y in [(300, 90), (140, 200), (360, 300), (230, 400)])
    dunes = (f'<rect width="470" height="600" fill="{L}"/><circle cx="360" cy="140" r="60" fill="{C}"/>'
             f'<path d="M0 420 Q120 330 250 380 T 470 360 V600 H0Z" fill="{S}"/><path d="M0 480 Q150 400 300 460 T 470 450 V600 H0Z" fill="{B}"/>'
             f'<path d="M0 540 Q160 490 470 530 V600 H0Z" fill="{N}"/>')

    def p(inner, letter, t, sub, rot):
        return (f'<div style="flex:1;border-radius:30px;overflow:hidden;transform:rotate({rot}deg);box-shadow:0 30px 60px rgba(0,0,0,.4),10px 10px 0 #06283A;position:relative">'
                f'<svg width="100%" viewBox="0 0 470 600" style="display:block">{inner}</svg>'
                f'<div style="position:absolute;left:24px;top:22px;width:80px;height:80px;border-radius:50%;background:{C};color:{R};font:900 54px/80px Archivo;text-align:center">{letter}</div>'
                f'<div style="padding:22px 26px 28px;background:{N};color:{C}"><div style="font:900 56px/1 Archivo">{t}</div><div style="font:700 26px/1.25 Inter;margin-top:8px;color:{S}">{fr(sub)}</div></div></div>')
    sky = f'<rect width="470" height="600" fill="{R}"/><rect y="400" width="470" height="200" fill="#5E1712"/>' + met
    return (f'<div style="display:flex;gap:34px;width:940px">' + p(sky, 'A', 'DOOMSDAY', '15 commandes, 0 livreur', -2)
            + p(dunes, 'D', 'DUNE', 'La poussière de Nkolbisson', 2) + '</div>')


# ================================================================== SAMEDI 19 (J-6)
def shelf(full=True, w=420):
    boxes = ''
    if full:
        for r, y in enumerate([60, 190, 320]):
            for c in range(4):
                col = [B, R, N, S][(r + c) % 4]
                boxes += (f'<rect x="{40 + c * 88}" y="{y + 20}" width="76" height="90" rx="6" fill="{col}"/><rect x="{40 + c * 88}" y="{y + 20}" width="76" height="14" fill="{C}" opacity=".35"/>')
    else:
        boxes = f'<g transform="rotate(-14 230 430)"><rect x="190" y="360" width="80" height="90" rx="6" fill="{R}"/><rect x="190" y="360" width="80" height="14" fill="{C}" opacity=".35"/></g>'
    planks = ''.join(f'<rect x="20" y="{y}" width="380" height="16" fill="{N}"/><path d="M400 {y} L430 {y - 20} L430 {y - 4} L400 {y + 16}Z" fill="{DK}"/>' for y in [170, 300, 430])
    return (f'<svg class="obj" width="{w}" height="{int(w * 1.15)}" viewBox="0 0 440 500" fill="none"><rect x="20" y="30" width="380" height="420" fill="{L}"/>'
            f'<path d="M400 30 L430 10 L430 430 L400 450Z" fill="{S}"/><path d="M20 30 L50 10 L430 10 L400 30Z" fill="{S}" opacity=".7"/>{boxes}{planks}'
            f'<rect x="10" y="450" width="400" height="20" rx="6" fill="{DK}" opacity=".3"/></svg>')


def kit_pages(hi):
    names = ['Calendrier des derniers jours', '5 messages prêts à copier', 'Checklist du colis parfait', 'Repères d’adresse qui marchent']
    out = ''
    for k, n in enumerate(names):
        on = (k == hi)
        lines = ''.join(f'<i style="width:{w}%"></i>' for w in (90, 70, 84, 60, 76, 50))
        out += (f'<div class="kp" style="left:{60 + k * 150}px;top:{(40 if on else 90) + (k % 2) * 20}px;transform:rotate({(-8, -3, 3, 8)[k]}deg);z-index:{10 if on else k};'
                f'{"box-shadow:0 40px 70px rgba(6,40,58,.5),0 0 0 8px #93241E" if on else ""}">'
                f'<div class="kp-h" style="background:{R if on else N}">Kit Noël · p.{k + 2}</div><div class="kp-t">{fr(n)}</div><div class="kp-l">{lines}</div></div>')
    return f'<div style="position:relative;width:940px;height:640px">{out}</div>'


def samedi():
    g = H()
    d, s, j = g.D[5], [], 5
    la = [('10 h', 'Bloquée à Mvog-Mbi'), ('13 h', 'Une cliente annule'), ('17 h', 'Batterie à 3 %'), ('21 h', 'Elle compte ses pertes')]
    lb = [('10 h', 'Ses colis partent'), ('13 h', 'Elle reçoit en boutique'), ('17 h', 'Live : nouvelles commandes'), ('21 h', 'Elle prépare lundi')]

    def colv(rows, fg, hcol):
        return '<div class="col" style="gap:16px">' + ''.join(f'<div class="vr"><b style="color:{hcol}">{h}</b><span style="color:{fg}">{fr(t)}</span></div>' for h, t in rows) + '</div>'
    split = ('<div style="position:absolute;left:540px;top:0;bottom:0;right:0;background:#E8F6FC"></div>'
             '<div style="position:absolute;left:0;top:0;bottom:0;width:540px;background:#0A3D57"></div>')
    s.append(frame(f'{d}_08h00_FB', j, bg=N, fg=C, deco=split, light=False, cta='Dis « Aïcha » ou « Brenda » en commentaire',
                   inner=card3('<div class="t" style="font-size:58px;line-height:1;text-align:center">Deux vendeuses, <span class="hl" style="white-space:nowrap">un samedi.</span></div>', C, N, -1, 26, 960)
                   + ab(0, 170, ribbon('AÏCHA · livre elle-même', R, C, -2, 26), z=6) + ab(510, 170, ribbon('BRENDA · a confié', B, C, 2, 26), z=6)
                   + ab(0, 290, pop(14, 400, 230, 100, 1.3, .5, -2, R, gray=True), z=4)
                   + ab(510, 290, pop(10, 400, 230, 110, 1.3, .55, 2, B), z=4)
                   + ab(0, 680, colv(la, C, '#E0675D'), z=5, w=440) + ab(510, 680, colv(lb, N, B), z=5, w=440)))

    sl = []
    sl.append(dict(bg=DK, fg=C, deco=ghost('6', 900, S, 560, 240, .12, 5),
                   inner=g.ep_head(6) + title('Le samedi qui <span class="hl">n’a pas eu lieu</span>', 104, C, 760, .98)
                   + ab(80, 470, pop(14, 760, 440, 190, 1.0, .5, -2.5, N, 'Ce qui aurait pu arriver', R, gray=True), z=4) + ab(800, 150, epb(6), z=6)))
    tl_a = ''.join(f'<div class="tli"><b style="color:#E0675D">{h}</b><span>{fr(t)}</span></div>' for h, t in
                   [('10 h', 'Bloquée à Mvog-Mbi'), ('13 h', 'La robe du mariage arrive trop tard'), ('17 h', 'Batterie à 3 %'), ('21 h', 'Maëlle dort déjà')])
    tl_b = ''.join(f'<div class="tli"><b style="color:#1690C1">{h}</b><span>{fr(t)}</span></div>' for h, t in
                   [('10 h', '8 colis partent du salon'), ('13 h', 'Essayages au salon'), ('17 h', 'Un live'), ('21 h', 'L’histoire du soir avec Maëlle')])
    sl.append(dict(bg=DK, fg=C, deco=ghost('✕', 900, R, 560, 200, .14, 5),
                   inner=g.ep_head(6) + ribbon('Ce qui aurait pu arriver', R, C, -2, 34)
                   + ab(0, 140, f'<div class="tl" style="color:#FBFBF8">{tl_a}</div>', z=4, w=900) + ab(620, 620, clock(21, 0, 260, '#9fb6c4', DK, R), z=4)))
    sl.append(dict(bg=C, fg=N, deco=ghost('✓', 900, B, 560, 200, .12, 5) + blob(-200, 900, 1500, 600, L, '0', -5),
                   inner=g.ep_head(6, True) + ribbon('Ce qui s’est vraiment passé', B, C, 2, 34)
                   + ab(0, 140, f'<div class="tl" style="color:#0A3D57">{tl_b}</div>', z=4, w=900) + ab(560, 560, pop(10, 360, 300, 140, 1.4, .55, 3, B), z=4)))
    sl.append(dict(bg=B, fg=C, deco=ghost('=', 900, C, 520, 160, .12, 5),
                   inner=g.ep_head(6) + kick('La différence ?', C) + title('Pas plus de travail.<br><span class="hl">Moins de route.</span>', 120, C, 900)
                   + ab(80, 560, scooter(340, R, N, C), z=4) + ab(520, 560, parcel(280), z=4)))
    sl.append(dict(bg=C, fg=N, deco=ghost('“', 1100, R, 420, -200, .10, 5),
                   inner=g.ep_head(6, True) + '<div class="qm">“</div>'
                   + title('Je croyais que livrer moi-même, c’était économiser. En fait, ça me coûtait <span class="hl">mes meilleures ventes.</span>', 74, N, 900, 1.06)
                   + ab(540, 600, pop(10, 400, 300, 150, 1.4, .55, 3, B, 'Grâce', R), z=4)))
    sl.append(dict(bg=R, fg=C, deco=ghost('7', 1000, C, 560, 100, .12, 5),
                   inner=g.ep_head(6) + title('Demain, dernier épisode : <span class="hlw">le 24 de Grâce.</span>', 100, C, 900)
                   + ab(0, 440, nav('Épisode 7 demain', '10 h · Le 24 au soir'), z=4) + g.mention(C, 700), cta='Enregistre la série', ctabg=N))
    s.append(g.carousel(f'{d}_09h00_IG', j, sl))

    errs = [('Promettre une heure impossible', 'Donne un créneau, pas une heure.', 'clock'), ('Se taire en cas de retard', 'Préviens avant que le client appelle.', 'phone'),
            ('Un colis mal fermé', 'Sachet fermé + emballage solide.', 'box'), ('Disparaître après la vente', 'Le message de merci (page suivante).', 'heart')]
    sl = [dict(bg=N, fg=C, deco=ghost('4', 900, S, 560, 220, .13, 5) + blob(-300, 700, 900, 900, R, '50%', 0, .3),
               inner=kick('Fidéliser à Noël', S) + title('4 erreurs qui font perdre un client <span class="hl">à Noël</span>', 100, C, 900)
               + body('Tu peux perdre un client pour toujours en une seule livraison de Noël.', 40, S, 800)
               + ab(120, 500, pop(14, 700, 360, 170, 1.1, .5, -2, R), z=4))]
    for k, (e, pa, icn) in enumerate(errs, 1):
        sl.append(dict(bg=L if k % 2 else C, fg=N, deco=ghost(str(k), 820, B, 620, 240, .12, 5),
                       inner=kick(f'Erreur {k} / 4') + title(e, 96, N, 900)
                       + ab(20, 330, card3(f'<div class="row" style="gap:24px">{ic("x", 80, C)}<div style="font:900 52px/1.08 Archivo;text-decoration:line-through;text-decoration-thickness:6px">{fr(e)}</div></div>', R, C, -5, 40, 820, edge=RD), z=4)
                       + ab(120, 600, card3(f'<div class="row" style="gap:24px">{ic(icn, 80, B)}<div><div style="font:800 24px Inter;letter-spacing:.14em;color:{B};text-transform:uppercase">La parade</div>'
                                            f'<div style="font:900 50px/1.08 Archivo;margin-top:6px">{fr(pa)}</div></div></div>', C, N, 3, 40, 820), z=5)))
    sl.append(dict(bg=B, fg=C, deco=ghost('♥', 900, C, 560, 220, .12, 5),
                   inner=kick('Le message de merci, à copier', C) + title('Il est gratuit, et il <span class="hl">fait revenir.</span>', 96, C, 900)
                   + ab(120, 300, phone(bub('Merci pour votre confiance ! Votre colis est bien arrivé ? Une photo de vous avec nous ferait notre bonheur.', 'r'), 720, 560, -3, 8), z=4),
                   cta='Enregistre le post'))
    s.append(g.carousel(f'{d}_13h00_FB', j, sl))

    s.append(frame(f'{d}_13h30_IG-cover', j, story=True, bg=N, fg=C, deco=ghost('7→21', 440, S, -20, 1240, .13, 5) + blob(500, -200, 900, 900, B, '50%', 0, .35),
                   inner=kick('Reel · time-lapse', S) + title('Le samedi le plus chargé de l’année, <span class="hl">en 20 secondes</span>', 104, C, 900)
                   + ab(80, 640, pop(17, 760, 560, 160, 1.0, .5, 2, R), z=4)
                   + ab(640, 480, clock(21, 0, 260), z=6) + ab(40, 520, clock(7, 0, 180), z=6)))

    s.append(frame(f'{d}_19h30_FB', j, bg=L, fg=N, cta='Dis ce qu’il te reste en stock',
                   inner=kick('Le plus beau problème de décembre') + title('Ton stock le 1er décembre. <span class="hl">Ton stock aujourd’hui.</span>', 84, N, 900)
                   + ab(20, 330, shelf(True, 420), z=4) + ab(520, 330, shelf(False, 420), z=4)
                   + ab(40, 820, ribbon('1er décembre', B, C, -3, 34), z=6) + ab(560, 820, ribbon('19 décembre', R, C, 3, 34), z=6)))

    kit = [('Le Kit Noël du vendeur', 'gratuit', -1), ('Le calendrier des derniers jours', '', 0), ('5 messages clients prêts à copier', '', 1),
           ('La checklist du colis parfait', '', 2), ('Les repères d’adresse qui marchent', '', 3)]
    sl = []
    for k, (t, sub, hi) in enumerate(kit):
        sl.append(dict(bg=(N if k == 0 else (C if k % 2 else L)), fg=(C if k == 0 else N), deco=ghost('KIT', 520, S if k == 0 else B, 300, 820, .12, 5),
                       inner=kick('Aimant à vendeurs · gratuit' if k == 0 else f'Dans le Kit · {k} / 4', S if k == 0 else B)
                       + title(t + (' <span class="hl">gratuit</span>' if sub else ''), 100 if k == 0 else 92, C if k == 0 else N, 900)
                       + ab(0, 330, kit_pages(hi if hi >= 0 else 1), z=4)))
    sl.append(dict(bg=R, fg=C, deco=ghost('KIT', 600, C, 200, 780, .12, 5),
                   inner=kick('Pour le recevoir', C) + title('Écris <span class="hlw">KIT</span> sur WhatsApp', 120, C, 900)
                   + body('On te l’envoie tout de suite. C’est gratuit.', 44, C, 820, 700) + ab(220, 420, card3(f'<div style="font:900 96px Archivo;letter-spacing:-.02em">6 42 35 08 74</div>', C, N, -3, 46), z=4),
                   cta='Écris KIT sur WhatsApp : 6 42 35 08 74', ctabg=N))
    s.append(g.carousel(f'{d}_20h30_IG', j, sl))
    return page('Samedi 19 décembre', '\n'.join(s))


# ================================================================== DIMANCHE 20 (J-5)
def garland_bg():
    import math
    pts = ''.join(f'<circle cx="{40 + i * 60}" cy="{90 + 40 * math.sin(i / 2.2)}" r="12" fill="{[R, C, S][i % 3]}" opacity=".9"/>' for i in range(18))
    path = 'M' + ' L'.join(f'{40 + i * 60} {90 + 40 * math.sin(i / 2.2) - 14:.0f}' for i in range(18))
    stars = ''.join(f'<circle cx="{(i * 197) % 1080}" cy="{(i * 331) % 1350}" r="{2 + i % 3}" fill="{C}" opacity=".35"/>' for i in range(40))
    return f'<svg style="position:absolute;left:0;top:0" width="1080" height="1350">{stars}<g transform="translate(0,1080)"><path d="{path}" stroke="{S}" stroke-width="3" fill="none" opacity=".6"/>{pts}</g></svg>'


def letter():
    rows = ''.join(f'<div class="lt-r">· {fr(t)}</div>' for t in ['le portail noir n’est pas une adresse', 'un client prévenu est un client patient',
                                                               'une vendeuse qui reste à sa boutique vend plus', 'décembre ne s’improvise pas'])
    return (f'<div class="lt"><div class="lt-h">Lettre aux vendeurs de Yaoundé</div><div class="lt-p">Cette année, vous nous avez appris que :</div>{rows}'
            f'<div class="lt-s">Merci.<br><b>L’équipe FS Express</b></div><div class="lt-st">YAOUNDÉ<br>20 DÉC. 2026</div></div>')


def cal_stack():
    days = [('Lun 21', 'Confirme toutes tes commandes', B), ('Mar 22', 'Envoie tes derniers colis', N), ('Mer 23', 'Relance et clôture', B), ('Jeu 24', 'Ferme à l’heure. Fête.', R)]
    out = ''
    for k, (dd, t, col) in enumerate(days):
        out += (f'<div class="cs" style="top:{k * 158}px;left:{k * 26}px;transform:rotate({(-2, 1.5, -1, 2)[k]}deg);z-index:{k}">'
                f'<div class="cs-d" style="background:{col}">{dd}</div><div class="cs-t">{fr(t)}</div><div class="cs-b"></div></div>')
    return f'<div style="position:relative;width:940px;height:720px">{out}</div>'


def dimanche():
    g = H()
    d, s, j = g.D[6], [], 6
    sl = [dict(bg=N, fg=C, deco=blob(-300, 700, 900, 900, B, '50%', 0, .35),
               inner=kick('Dimanche réponses', S) + title('Vous vous êtes confessés vendredi. <span class="hl">On vous répond.</span>', 96, C, 900)
               + ab(240, 440, mailbox(460), z=4))]
    mb = mailbox
    for k in range(1, 4):
        sl.append(dict(bg=C if k % 2 else L, fg=N, deco=ghost(str(k), 820, B, 620, 240, .12, 5),
                       inner=kick(f'Confession {k}') + title('Confession à remplacer', 84, N, 900)
                       + ab(60, 260, phone('<div class="conf">« Texte de la confession reçue vendredi, anonymisé, avec accord. »</div>'
                                           + bub('Notre réponse : humour + un conseil utile, en deux ou trois phrases.', 'r'), 820, 640, -2, -6), z=4)))
    sl.append(dict(bg=B, fg=C, deco=ghost('♥', 900, C, 560, 220, .12, 5),
                   inner=kick('Merci pour votre confiance', C) + title('La tienne n’y est pas ? <span class="hl">Prochaine édition vendredi.</span>', 96, C, 900)
                   + ab(260, 420, mb(420), z=4), cta='Réagis à ta confession préférée'))
    s.append(g.carousel(f'{d}_09h00_FB-MODELE', j, sl))

    sl = []
    sl.append(dict(bg=DK, fg=C, deco=garland_bg() + ghost('7', 900, S, 560, 240, .12, 5),
                   inner=g.ep_head(7) + title('Le 24 au soir', 140, C, 760, .95) + body('Le 24 à 18 h, Grâce a fermé sa boutique. Et elle a tenu sa promesse.', 38, S, 640)
                   + ab(80, 440, pop(20, 760, 440, 200, 1.0, .5, -2, R, '24 décembre, 18 h', B), z=4) + ab(800, 150, epb(7), z=6)))
    sl.append(dict(bg=N, fg=C, deco=garland_bg(),
                   inner=g.ep_head(7) + title('24 décembre, 18 h.', 104, C, 900)
                   + body('Les dernières tenues sont livrées. La boutique ferme.', 44, S, 820)
                   + ab(80, 470, clock(18, 0, 360), z=4)
                   + ab(500, 490, card3('<div style="font:900 64px/1 Archivo;color:#93241E">FERMÉ</div><div style="font:800 36px/1.2 Archivo;margin-top:10px">Joyeux Noël !<br>Réouverture le 26</div>', C, N, 6, 40, 400), z=5)))
    sl.append(dict(bg=DK, fg=C, deco=garland_bg(),
                   inner=g.ep_head(7) + title('Maëlle ouvre son cadeau. <span class="hl">Grâce est là.</span>', 96, C, 900)
                   + ab(60, 380, pop(20, 800, 480, 200, 1.0, .5, 2, B), z=4)))
    sl.append(dict(bg=C, fg=N, deco=blob(-200, 900, 1500, 600, L, '0', -5),
                   inner=g.ep_head(7, True) + title('Ce qui a changé', 110, N, 900)
                   + ab(0, 230, f'<div class="col" style="align-items:center;gap:24px">{pop(14, 380, 300, 130, 1.3, .5, -3, N, gray=True)}{ribbon("AVANT", N, C, -3, 34)}<div style="font:800 40px/1.15 Archivo;text-align:center;color:#0A3D57">Vendeuse ET livreuse</div></div>', z=4)
                   + ab(480, 230, f'<div class="col" style="align-items:center;gap:24px">{pop(10, 380, 300, 140, 1.3, .55, 3, R)}{ribbon("APRÈS", R, C, 3, 34)}<div style="font:800 40px/1.15 Archivo;text-align:center;color:#93241E">Cheffe d’entreprise</div></div>', z=5)))
    sl.append(dict(bg=B, fg=C, deco=ghost('7', 1000, C, 560, 100, .12, 5),
                   inner=g.ep_head(7) + title('Elle n’a pas vendu plus en courant plus. <span class="hl">Elle a vendu plus parce qu’elle a arrêté de courir.</span>', 92, C, 900, 1.04)
                   + ''.join(ab(10 + k * 315, 760 + (k % 2) * 26, card3(f'<div class="col" style="gap:14px;align-items:flex-start">{ic(icn, 64, col)}<div style="font:800 34px/1.12 Archivo">{fr(t)}</div></div>', C, N, (-2, 1.5, -1)[k], 28, 290), z=4 + k)
                             for k, (icn, t, col) in enumerate([('moto', 'Moins de route', R), ('video', 'Plus de lives', B), ('heart', 'Plus de soirées avec Maëlle', R)]))))
    sl.append(dict(bg=R, fg=C, deco=garland_bg(),
                   inner=g.ep_head(7) + title('Ton histoire peut finir <span class="hlw">comme ça.</span>', 110, C, 900)
                   + body('Il reste 4 jours avant Noël.', 44, C, 820, 700) + ab(520, 420, gift_box_(320), z=4) + g.mention(C, 760), cta=WA_PILL, ctabg=N))
    s.append(g.carousel(f'{d}_10h00_IG', j, sl))

    s.append(frame(f'{d}_13h00_FB', j, bg=B, fg=C, cta='Réponds à la lettre en commentaire', deco=ghost('MERCI', 300, C, -20, 1060, .14, 4),
                   inner=ab(30, 0, letter(), z=4) + ab(760, 760, parcel(220), z=5)))

    s.append(frame(f'{d}_13h30_IG-cover', j, story=True, bg=N, fg=C, deco=ghost('5', 1000, S, 520, 700, .12, 5) + blob(500, -200, 900, 900, B, '50%', 0, .35),
                   inner=kick('Reel · le mot de l’équipe', S) + title('5 jours avant Noël, <span class="hl">l’équipe a un message pour toi</span>', 100, C, 900)
                   + ab(80, 640, pop(17, 760, 560, 160, 1.0, .5, -2, R), z=4) + ab(700, 520, sticker(ic('mic', 110, C), R, C, 8, 220), z=6)))

    s.append(frame(f'{d}_19h00_FB', j, bg=L, fg=N, cta=WA_PILL, deco=ghost('24', 700, B, 520, 500, .12, 5),
                   inner=kick('La dernière ligne droite') + title('Ta checklist <span class="hl">du 21 au 24</span>', 100, N, 900) + ab(0, 290, cal_stack(), z=4)))

    s.append(frame(f'{d}_20h30_IG-cover', j, story=True, bg=DK, fg=C, deco=garland_bg() + ghost('♥', 900, R, 400, 900, .14, 5),
                   inner=kick('Reel · émotion', S) + title('Derrière chaque colis, <span class="hl">il y a un Noël</span>', 110, C, 900)
                   + ab(80, 600, pop(15, 760, 560, 200, 1.1, .45, 2, R), z=4) + ab(640, 1120, gift_box_(300), z=6)))
    return page('Dimanche 20 décembre', '\n'.join(s))


def gift_box_(w):
    import gen
    return gen.gift_box(w)


def overlays():
    """Calques transparents 1080×1920 pour le Reel « Mission du jour » de lundi (20 h 30)."""
    g = H()
    d = g.D[0]
    o = [f'<section class="ovl" data-name="{d}_20h30_IG-calque-1-mission"><div style="left:70px;right:70px;top:220px">'
         f'<div class="mcard"><div class="mh"><i></i>Nouvelle mission</div><div class="mb">6 colis · 4 quartiers</div><div class="ms">Avant 18 h</div></div></div></section>']
    for k in range(1, 7):
        o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-{k + 1}-colis-{k}-sur-6"><div style="right:70px;top:170px">{g.counter("Colis livrés", f"{k}/6")}</div></section>')
    o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-8-vendeuse-0-km"><div style="left:70px;top:1400px">{g.counter("Vendeuse", "0 km parcouru")}</div></section>')
    o.append(f'<section class="ovl" data-name="{d}_20h30_IG-calque-9-accomplie"><div class="big-ok" style="left:40px;right:40px;top:760px">MISSION<br>ACCOMPLIE</div></section>')
    return page('Calques Mission du jour', '\n'.join(o), transparent=True)


CSS_B = """
.ansz{border:6px dashed #7CCBEA;border-radius:28px;padding:40px;font:800 38px/1.25 Inter;color:#1690C1;text-align:center;min-height:260px;display:flex;align-items:center;justify-content:center}
.vf3{width:360px;height:170px;border-radius:40px;color:#FBFBF8;font:900 76px/170px Archivo;text-align:center;box-shadow:0 14px 0 #06283A,0 30px 40px rgba(0,0,0,.35)}
.resr{display:flex;align-items:center;justify-content:space-between;gap:30px;background:#FBFBF8;border-radius:28px;padding:24px 30px;box-shadow:8px 8px 0 #0A3D57;font:800 36px/1.15 Archivo;color:#0A3D57;width:940px}
.resr b{flex:0 0 auto;color:#FBFBF8;border-radius:16px;padding:12px 20px;font:900 32px Archivo;transform:rotate(-4deg)}
.ticks{align-self:flex-end;font:800 24px Inter;color:#1690C1;margin-top:-8px}
.vr{display:flex;gap:16px;align-items:baseline}
.vr b{flex:0 0 104px;font:900 36px Archivo;white-space:nowrap}.vr span{font:700 32px/1.15 Inter}
.kp{position:absolute;width:400px;height:540px;background:#FBFBF8;border-radius:20px;overflow:hidden;box-shadow:0 26px 40px rgba(6,40,58,.35)}
.kp-h{color:#FBFBF8;font:800 22px Inter;letter-spacing:.12em;text-transform:uppercase;padding:18px 24px}
.kp-t{font:900 40px/1.08 Archivo;color:#0A3D57;padding:24px 24px 10px}
.kp-l{padding:10px 24px;display:flex;flex-direction:column;gap:18px}.kp-l i{display:block;height:14px;border-radius:7px;background:#CDE7F3}
.conf{background:#FBFBF8;color:#0A3D57;border-radius:30px;padding:24px 28px;font:italic 700 38px/1.25 Inter;border-bottom-left-radius:8px;max-width:90%;box-shadow:0 8px 18px rgba(10,61,87,.14)}
.lt{position:relative;width:900px;background:#FBFBF8;color:#0A3D57;border-radius:12px;padding:60px 64px 70px;transform:rotate(-2deg);box-shadow:0 40px 70px rgba(6,40,58,.45),inset 0 0 80px rgba(10,61,87,.06)}
.lt-h{font:900 64px/1.02 Archivo;letter-spacing:-.03em;color:#0A3D57;border-bottom:5px solid #93241E;padding-bottom:24px;margin-bottom:26px}
.lt-p{font:700 36px Inter;color:#1690C1;margin-bottom:14px}
.lt-r{font:700 38px/1.3 Inter;margin:10px 0}
.lt-s{font:600 38px/1.3 Inter;margin-top:30px}.lt-s b{font:900 44px Archivo}
.lt-st{position:absolute;right:50px;bottom:60px;border:6px solid #93241E;color:#93241E;border-radius:50%;width:190px;height:190px;display:flex;align-items:center;justify-content:center;text-align:center;font:900 26px/1.2 Archivo;transform:rotate(-14deg);opacity:.85}
.cs{position:absolute;width:880px;background:#FBFBF8;border-radius:28px;overflow:hidden;display:flex;align-items:center;gap:30px;box-shadow:0 24px 40px rgba(6,40,58,.28),8px 8px 0 #0A3D57}
.cs-d{flex:0 0 220px;align-self:stretch;color:#FBFBF8;font:900 50px/150px Archivo;text-align:center}
.cs-t{flex:1;font:800 42px/1.1 Archivo;color:#0A3D57}
.cs-b{flex:0 0 60px;height:60px;border:7px solid #1690C1;border-radius:14px;margin-right:34px}
.ovl{position:relative;width:1080px;height:1920px;background:transparent;margin:0 0 40px}
.ovl>*{position:absolute}
.big-ok{font:900 150px/0.95 Archivo;letter-spacing:-.03em;text-align:center;color:#FBFBF8;text-shadow:6px 6px 0 #0A3D57,12px 12px 0 #93241E}
"""
