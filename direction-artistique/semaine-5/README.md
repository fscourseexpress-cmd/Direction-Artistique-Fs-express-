# Semaine 5 (lundi 21 au dimanche 27 décembre 2026) : content planning TikTok, Instagram, Facebook

Semaine test de la nouvelle approche : chaque plateforme a son rôle (TikTok visibilité, Instagram image de marque et communauté,
Facebook proximité et vente locale), chaque contenu a une étape de l’entonnoir (découverte → recommandation), et l’essentiel est tourné
par l’équipe. Claude fait 1 à 2 mises en page par jour (carrousels éducatifs, gabarits pour les photos de l’équipe).

21 contenus (3 par jour) : 16 pour le large public (série storytime en 3 épisodes, sketchs, POV, jeux, micro-trottoir, coulisses), 5 précis (carrousels pour les vendeurs, portrait de livreur). 54 publications (16 TikTok, 21 Instagram, 17 Facebook) + 3 stories par jour.
Trois piliers seulement, en alternance : humain, expertise, éducation (7 chacun, un de chaque par jour, ordre qui change). La preuve sociale et la promotion passent par les stories et les commentaires épinglés.

`plan.py` garde toutes les fiches écrites (bibliothèque) ; la liste `SEMAINE` choisit les 21 de la semaine et leur ordre.

Page du planning : artifact « FS Express content planning 21–27 décembre » (source `site/index.html`).

```
python3 plan.py     # planning.json (source unique) + contrôle de la répartition
python3 build.py    # site/index.html (template.html)
python3 suivi.py    # Suivi-performances-21-27-dec.xlsx (une ligne par publication, score et décision automatiques)
```

Étape suivante : scripts des 8 vidéos, puis mises en page à partir des photos et vidéos de l’équipe.
