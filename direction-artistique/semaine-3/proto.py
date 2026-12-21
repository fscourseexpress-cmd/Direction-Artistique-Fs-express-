# Prototypes « avec relief » (photos, aplats, étiquettes flottantes) à valider avant de refaire la semaine.
# Usage : python3 proto.py  puis  node export.js 0-proto
import os, importlib.util
_spec = importlib.util.spec_from_file_location('s3gen', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen.py'))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)

G, C, B, R, N, L = S.G, S.C, S.B, S.R, S.N, S.L
ic, fr = S.ic, S.fr
PH = '../../semaine-1/assets/v2/'
LOGO = S.G.LOGO

CSS = """
.pr{position:relative;overflow:hidden;width:1080px;height:1350px;margin:0 0 40px;font-family:Inter,sans-serif}
.pr>*{position:absolute}
.pr .logo{left:60px;top:60px;z-index:20}
.pr .t{font-family:Archivo,sans-serif;font-weight:900;letter-spacing:-.03em;line-height:1.0;z-index:10}
.pr .kick{font-weight:800;font-size:26px;letter-spacing:.2em;text-transform:uppercase;z-index:10}
.blob{border-radius:50%}
.photo{background-size:cover;background-repeat:no-repeat;border-radius:44px;box-shadow:0 40px 80px rgba(10,61,87,.35);z-index:4}
.photo.fr{border:14px solid #FBFBF8}
.cut{z-index:6;filter:drop-shadow(0 36px 40px rgba(10,61,87,.45))}
.tagf{z-index:12;display:flex;align-items:center;gap:18px;background:#FBFBF8;color:#0A3D57;border-radius:999px;padding:18px 30px 18px 18px;font:800 32px/1.15 Archivo,sans-serif;box-shadow:0 22px 44px rgba(10,61,87,.28);white-space:nowrap}
.tagf b{flex:0 0 62px;width:62px;height:62px;border-radius:50%;background:#93241E;color:#FBFBF8;display:flex;align-items:center;justify-content:center;font:900 34px Archivo}
.tagf.dk{background:#0A3D57;color:#FBFBF8}
.tagf.dk b{background:#1690C1}
.ctab{left:60px;right:60px;bottom:56px;z-index:15;background:#93241E;color:#FBFBF8;border-radius:32px;padding:26px 34px;font:900 32px/1.2 Archivo,sans-serif;display:flex;align-items:center;gap:20px;box-shadow:0 22px 44px rgba(147,36,30,.35)}
.ctab .ic{flex:0 0 56px}
.card7{z-index:8;width:420px;border-radius:30px;box-shadow:0 26px 50px rgba(10,61,87,.35);display:flex;align-items:center;gap:22px;padding:26px 28px;color:#FBFBF8;font:900 30px/1.1 Archivo}
.card7 small{font:800 20px Inter;letter-spacing:.16em;text-transform:uppercase;opacity:.85}
.grain{inset:0;z-index:1;opacity:.5;background-image:radial-gradient(rgba(10,61,87,.10) 1px,transparent 1.4px);background-size:14px 14px}
.bubb{z-index:12;background:#FBFBF8;color:#0A3D57;border-radius:34px;border-bottom-left-radius:8px;padding:26px 32px;font:800 40px/1.2 Archivo,sans-serif;box-shadow:0 22px 44px rgba(10,61,87,.3)}
"""


def section(name, bg, inner):
    return f'<section class="pr" data-name="{name}" style="background:{bg}">{inner}</section>'


def a_plan():
    return section('proto-A_plan-anti-rush', C,
        '<div class="grain"></div>'
        f'<div class="blob" style="left:330px;top:430px;width:900px;height:900px;background:{B}"></div>'
        f'<div class="blob" style="left:470px;top:570px;width:620px;height:620px;background:#3BB0E0;opacity:.55"></div>'
        f'<div class="blob" style="left:-120px;top:980px;width:360px;height:360px;background:{R};opacity:.12"></div>'
        + LOGO +
        f'<div class="kick" style="left:60px;top:200px;color:{B}">Du 19 au 24 décembre</div>'
        f'<div class="t" style="left:60px;top:246px;width:900px;font-size:104px;color:{N}">Ton plan <span class="hl">anti-rush</span></div>'
        f'<img class="cut" src="{PH}livreur-scooter-detoure.png" style="left:330px;top:470px;width:760px">'
        '<div class="tagf" style="left:50px;top:470px;transform:rotate(-3deg)"><b>1</b>Tu nous envoies la commande<br>sur WhatsApp</div>'
        '<div class="tagf dk" style="left:40px;top:690px;transform:rotate(2deg)"><b>2</b>On récupère et on livre<br>ton client</div>'
        '<div class="tagf" style="left:70px;top:905px;transform:rotate(-2deg)"><b>3</b>On encaisse<br>et on te reverse</div>'
        '<div class="tagf dk" style="left:60px;top:1100px;transform:rotate(-1deg)">Toi, tu continues à vendre.</div>'
        f'<div class="ctab">{ic("chat", 56, C)}<span>{fr("Envoyez votre première livraison sur WhatsApp : 6 42 35 08 74")}</span></div>')


def b_clients():
    cards = [(R, -3, 580, 560, 'clock', 'Client n°1', '« Je suis en route »'), (N, 2, 600, 780, 'pin', 'Client n°3', '« Livrez à Bastos »'),
             (B, -2, 570, 1000, 'cash', 'Client n°5', '« Je paie à la fin du mois »')]
    cs = ''.join(f'<div class="card7" style="left:{x}px;top:{y}px;background:{c};transform:rotate({r}deg)">{ic(i, 70, C)}<div><small>{k}</small><br>{fr(t)}</div></div>'
                 for c, r, x, y, i, k, t in cards)
    return section('proto-B_7-clients', C,
        '<div class="grain"></div>'
        f'<div style="left:0;right:0;bottom:0;height:520px;background:{N};z-index:0"></div>'
        + LOGO +
        f'<div class="kick" style="left:60px;top:200px;color:{B}">Collection décembre · 1 / 8</div>'
        f'<div class="t" style="left:60px;top:246px;width:960px;font-size:104px;color:{N}">Les 7 clients <span class="hl">de décembre</span></div>'
        f'<div class="photo fr" style="left:60px;top:520px;width:560px;height:700px;background-image:url({PH}cliente-surprise@2x.jpg);background-position:50% 30%;transform:rotate(-3deg)"></div>'
        + cs +
        f'<div class="tagf" style="left:60px;top:1240px;transform:rotate(-1deg)">{fr("Tous les vendeurs ont eu au moins 5 de ces clients")}</div>')


def c_paiement():
    return section('proto-C_paiement', N,
        f'<div class="blob" style="left:520px;top:-260px;width:820px;height:820px;background:{B};opacity:.35"></div>'
        + LOGO +
        f'<div class="kick" style="left:60px;top:200px;color:#7CCBEA">Paiement à la livraison · 1 / 5</div>'
        f'<div class="t" style="left:60px;top:246px;width:960px;font-size:100px;color:{C}">4 règles pour éviter <span class="hl">les histoires</span></div>'
        f'<div class="photo" style="left:60px;top:520px;width:960px;height:720px;background-image:url({PH}remise-whatsapp@2x.jpg);background-position:50% 40%"></div>'
        f'<div class="bubb" style="left:90px;top:580px;transform:rotate(-2deg)">{fr("« Vous avez la monnaie de 10 000 ? »")}</div>'
        f'<div style="right:40px;bottom:70px;z-index:12;transform:rotate(-9deg);filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))">{S.bill(520)}</div>'
        f'<div class="tagf" style="left:90px;bottom:110px;transform:rotate(2deg)">Glissez →</div>')


if __name__ == '__main__':
    html = S.page('Prototypes relief', '\n'.join([a_plan(), b_clients(), c_paiement()])).replace('</style>', CSS + '</style>', 1)
    open(os.path.join(S.HERE, 'html', '0-proto.html'), 'w', encoding='utf-8').write(html)
    print('ok')
