# Tableau de suivi des performances de la semaine 6 : python3 suivi.py écrit Suivi-performances-28dec-3janv.xlsx
# Une ligne par publication (idée-mère × plateforme). On remplit les colonnes bleues 48 h après la mise en ligne.
import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, 'planning.json')))
PIL, PF, JOURS = P['piliers'], P['plateformes'], P['jours']
QUI = {'moi': 'Claude', 'toi': 'Équipe', 'mix': 'Mix'}

NUIT, BLEU, ROUGE, PALE, BLANC = '0A3D57', '1690C1', '93241E', 'E8F6FC', 'FBFBF8'
thin = Side(style='thin', color='D5E6EF')
B = Border(left=thin, right=thin, top=thin, bottom=thin)
H = Font(name='Arial', bold=True, color='FFFFFF')
F = Font(name='Arial', size=10)
IN = Font(name='Arial', size=10, color='0000FF')  # saisies en bleu

wb = Workbook()
ws = wb.active
ws.title = 'Suivi'
cols = [('ID', 8), ('Jour', 12), ('Plateforme', 11), ('Créneau', 14), ('Titre', 44), ('Pilier', 22), ('Groupe', 15), ('Fait par', 10),
        ('Portée / vues', 13), ('Visionnage complet (%)', 13), ('J’aime', 9), ('Commentaires', 13), ('Partages', 10), ('Enregistrements', 15),
        ('Messages WhatsApp', 12), ('Nouveaux abonnés', 12), ('Score', 9), ('Moyenne plateforme', 12), ('Décision', 11), ('Notes (accroche, heure, ce qu’on changerait)', 40)]
ws.append([c for c, _ in cols])
for i, (_, w) in enumerate(cols, 1):
    ws.column_dimensions[L(i)].width = w
    c = ws.cell(1, i)
    c.font, c.alignment, c.border = H, Alignment(wrap_text=True, vertical='center'), B
    c.fill = PatternFill('solid', fgColor=BLEU if 9 <= i <= 16 else (ROUGE if 17 <= i <= 19 else NUIT))
ws.row_dimensions[1].height = 44

rows = [(c, p, t) for c in P['contenus'] for p, t, _ in c['decl']]
N = len(rows)
last = N + 1
for r, (c, p, t) in enumerate(rows, 2):
    ws.append([c['id'], JOURS[c['d']]['n'], PF[p]['nom'], t, c['titre'], PIL[c['pil']]['nom'], c['et'], QUI[c['qui']]])
    # Score = (J’aime + 2 com + 3 partages + 3 enregistrements + 5 WhatsApp + 5 abonnés) / portée × 100
    ws.cell(r, 17, f'=IF(I{r}>0,(K{r}+2*L{r}+3*M{r}+3*N{r}+5*O{r}+5*P{r})/I{r}*100,"")')
    ws.cell(r, 18, f'=IFERROR(AVERAGEIFS($Q$2:$Q${last},$C$2:$C${last},C{r},$Q$2:$Q${last},">0"),"")')
    ws.cell(r, 19, f'=IF(OR(Q{r}="",R{r}=""),"",IF(Q{r}>=1.3*R{r},"Recycler",IF(Q{r}<0.7*R{r},"Revoir","Garder")))')
    for i in range(1, 21):
        cell = ws.cell(r, i)
        cell.border = B
        cell.font = IN if 9 <= i <= 16 or i == 20 else F
        cell.alignment = Alignment(vertical='top', wrap_text=i in (5, 20))
        if 9 <= i <= 16:
            cell.fill = PatternFill('solid', fgColor=PALE)
    ws.cell(r, 10).number_format = '0'
    ws.cell(r, 17).number_format = '0.0'
    ws.cell(r, 18).number_format = '0.0'
ws.freeze_panes = 'F2'
ws.auto_filter.ref = f'A1:T{last}'
dv = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', allow_blank=True, error='Un nombre positif, s’il te plaît.')
ws.add_data_validation(dv)
dv.add(f'I2:P{last}')
for txt, col in (('Recycler', 'C6E9D6'), ('Revoir', 'F6D2CF'), ('Garder', 'E8F6FC')):
    ws.conditional_formatting.add(f'S2:S{last}', CellIsRule(operator='equal', formula=[f'"{txt}"'], fill=PatternFill('solid', fgColor=col), font=Font(name='Arial', bold=True)))

# ---------- Bilan : moyennes par pilier, plateforme, étape, auteur
bs = wb.create_sheet('Bilan')
bs.column_dimensions['A'].width = 28
for c in 'BCDE':
    bs.column_dimensions[c].width = 16
bs['A1'] = 'Bilan de la semaine du 21 au 27 décembre (se remplit tout seul à partir de l’onglet Suivi)'
bs['A1'].font = Font(name='Arial', bold=True, size=13, color=NUIT)
R = 3


def block(title, col, values):
    global R
    for i, h in enumerate([title, 'Publications', 'Relevées', 'Score moyen', 'À recycler'], 1):
        c = bs.cell(R, i, h)
        c.font, c.fill, c.border = H, PatternFill('solid', fgColor=NUIT), B
    R += 1
    first = R
    for v in values:
        bs.cell(R, 1, v)
        bs.cell(R, 2, f'=COUNTIF(Suivi!${col}$2:${col}${last},A{R})')
        bs.cell(R, 3, f'=COUNTIFS(Suivi!${col}$2:${col}${last},A{R},Suivi!$Q$2:$Q${last},">0")')
        bs.cell(R, 4, f'=IFERROR(AVERAGEIFS(Suivi!$Q$2:$Q${last},Suivi!${col}$2:${col}${last},A{R},Suivi!$Q$2:$Q${last},">0"),"")')
        bs.cell(R, 5, f'=COUNTIFS(Suivi!${col}$2:${col}${last},A{R},Suivi!$S$2:$S${last},"Recycler")')
        bs.cell(R, 4).number_format = '0.0'
        for i in range(1, 6):
            bs.cell(R, i).border = B
            bs.cell(R, i).font = F
        R += 1
    bs.conditional_formatting.add(f'D{first}:D{R - 1}', FormulaRule(formula=[f'AND(D{first}<>"",D{first}=MAX($D${first}:$D${R - 1}))'],
                                                                     fill=PatternFill('solid', fgColor='C6E9D6'), font=Font(name='Arial', bold=True)))
    R += 1


block('Plateforme', 'C', [v['nom'] for v in PF.values()])
block('Pilier', 'F', [v['nom'] for v in PIL.values()])
block('Groupe (découverte, nurturing, conversion)', 'G', P['etapes'])
block('Fait par', 'H', list(QUI.values()))
bs.cell(R, 1, 'Le meilleur score de chaque bloc est surligné en vert. Comparer les plateformes entre elles n’a pas de sens : chacune a son objectif.').font = Font(name='Arial', italic=True, size=10)

# ---------- Mode d’emploi
me = wb.create_sheet('Mode d’emploi')
me.column_dimensions['A'].width = 110
lines = [
    ('Mode d’emploi', True),
    ('1. 48 heures après chaque publication, remplir les colonnes sur fond bleu clair (statistiques de la plateforme).', False),
    ('2. TikTok et Reels : « Portée / vues » = vues ; « Visionnage complet » = % de vues jusqu’au bout (statistiques de la vidéo).', False),
    ('3. Messages WhatsApp : compter les messages qui citent la publication (demander « vous nous avez connus comment ? »).', False),
    ('4. Le score se calcule tout seul : (J’aime + 2 × commentaires + 3 × partages + 3 × enregistrements + 5 × messages WhatsApp + 5 × nouveaux abonnés) ÷ portée × 100.', False),
    ('5. La décision compare chaque publication à la moyenne de SA plateforme : Recycler (≥ 1,3 × la moyenne), Garder, Revoir (< 0,7 × la moyenne).', False),
    ('6. Dimanche 27 : lire l’onglet Bilan (meilleur groupe, meilleure plateforme, meilleur pilier) et noter dans « Notes » ce qu’on garde pour la semaine suivante.', False),
    ('Recycler : refaire dans 3 à 4 semaines avec une nouvelle accroche, ou décliner (autre format, autre cible).  Revoir : changer l’accroche, l’heure ou le format avant d’abandonner.', False),
]
for i, (t, b) in enumerate(lines, 1):
    me.cell(i, 1, t).font = Font(name='Arial', bold=b, size=13 if b else 11, color=NUIT if b else '000000')
    me.cell(i, 1).alignment = Alignment(wrap_text=True)

out = os.path.join(HERE, 'Suivi-performances-28dec-3janv.xlsx')
wb.save(out)
print(out, N, 'publications')
