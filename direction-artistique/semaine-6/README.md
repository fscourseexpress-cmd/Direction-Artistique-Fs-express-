# Semaine 6 : 28 décembre – 3 janvier

Répartition : Claude fait une affiche par jour (`affiches/`, `node render.js`) ; l'équipe fait les photos et vidéos.
- TikTok : 8 vidéos où les gens parlent (résolutions, bilan, vœux, témoignage) — plus de sketchs.
- Instagram : photos pro des employés en action.

## Affiches (1080 × 1350, WhatsApp 6 42 35 08 74)
| Jour | Sujet | Source |
|---|---|---|
| Lun 28 | Ton groupe WhatsApp, tes colis livrés | VSL « Comment ça marche » |
| Mar 29 | Ton client paie, tu es payé en 24 h | VSL |
| Mer 30 | Merci à tous les vendeurs | Fin d'année |
| Jeu 31 | En 2027, tu vends. On livre ! | Fin d'année |
| Ven 1er | Bonne année 2027 ! | Nouvel an |
| Sam 2 | Ton stock, chez nous | VSL « Le stockage » |
| Dim 3 | Plus de 50 livreurs partenaires | VSL « Notre force » (à confirmer) |

v2 (retenue) : `affiches/v2.html` + `render-v2.js` → `png-v2/` et `png-v2-story/`, un style par jour, sans photo de banque d’images (le client trouvait la v1 répétitive et les photos trop « banque d’images »). Couvertures vidéo v2 : `creas/couverture-v2.html` (autocollants).

## Planning
`python3 plan.py && python3 build.py && python3 suivi.py` → `planning.json`, `site/` (page https://claude.ai/artifact/GGaNK7kyjjeNNEHTRUyfon, slug 7ba5ccc4-8ead-4c15-be4e-b283136453e1) et `Suivi-performances-28dec-3janv.xlsx` (59 lignes).
Chaque jour : affiche 8 h (IG+FB), photo pro midi (IG+FB+TikTok mode photo), vidéo le soir (TikTok+Reel+FB).

## Affiche festive « Bonne année 2027 » (demande du client, d'après une référence)
`affiches/bonne-annee.html` + `render-bonne-annee.js` → `png-v2/bonne-annee-2027-post.png` et `-story.png`. Tout est dessiné (ballons métallisés bleu/rouge FS au lieu de dorés, sapin bleu nuit au lieu de vert, casquette FS sur le 7). Polices festives : Great Vibes (titre) et Baloo 2 (ballons), exception à la charte.

## Carte de vœux 2027 pour les partenaires
`affiches/partenaires.html` + `render-partenaires.js` → `png-v2/voeux-partenaires-2027.png`. Concept « Votre colis 2027 est arrivé ! » : un colis ouvert et une étiquette d'expédition dont le contenu = nos vœux pour LEUR business (prospérité, clients fidèles, ventes, santé). Centré sur eux, pas sur FS. Générale, même carte pour tous.
Version sobre et professionnelle (retenue) : `affiches/partenaires-pro.html` → `png-v2/voeux-partenaires-2027-sobre.png` (fond blanc cassé, cadre fin, « Meilleurs vœux 2027 », feuillage discret). Rendu : ouvrir la page dans Playwright 1080 × 1350 et attendre `body[data-ok]`.
