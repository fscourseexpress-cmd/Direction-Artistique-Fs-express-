# Semaine 5 (lundi 21 au dimanche 27 décembre 2026) : content planning TikTok, Instagram, Facebook (version 4)

Refait le 17 décembre à partir des inspirations TikTok et Instagram envoyées, et de la page « Stratégie de contenu » (`../strategie`).

- 20 contenus, en 3 groupes : 11 découverte (sketchs, trends, storytime, coulisses), 5 nurturing (expliquer FS un détail à la fois), 4 conversion (témoignage, dernier appel, résultats).
- 53 publications (15 TikTok, 20 Instagram, 18 Facebook) + 3 stories par jour.
- Chaque fiche dit d’où vient l’idée (inspiration), pourquoi on la fait, ce qu’elle doit inspirer, et la carte de fin à coller (`../strategie/fin-video`).
- 3 carrousels Instagram prêts (`carrousels/png`, zip `Carrousels-21-27-dec.zip`) : mode d’emploi (6), bulletin de ton adresse (8), seul ou avec FS (6).

```
python3 plan.py              # planning.json + contrôle de la répartition
node carrousels/render.js    # carrousels/png (1080 × 1350)
python3 build.py             # site/index.html (template_head.part + template_body.part)
python3 suivi.py             # Suivi-performances-21-27-dec.xlsx
```

La version 3 (avant les inspirations) est gardée : `plan_v3.py`, `build_v3.py`, `template_v3.html`.
