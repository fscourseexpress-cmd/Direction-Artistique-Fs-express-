# Stratégie de contenu FS Express

- `site/` : page de référence (parcours, 3 groupes, éléments FS, idées TikTok, storytime, nurturing VSL, carrousels originaux, cartes de fin, grille des inspirations, organisation, besoins).
- `fin-video/` : cartes de fin vidéo 1080×1920 (3,5 s) à coller à la fin de chaque vidéo.
  - `fin-decouverte` : sketchs, trends, storytime.
  - `fin-nurturing` : conseils, explications.
  - `fin-conversion` : témoignages, offres.
  - Regénérer : `node render.js` (HTML `endcard.html?v=...`, Playwright + ffmpeg).
