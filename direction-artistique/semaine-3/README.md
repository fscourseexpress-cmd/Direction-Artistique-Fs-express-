# Semaine 3 (lundi 7 au dimanche 13 décembre 2026) : créas Facebook et Instagram

Source : plan éditorial « FS Express semaine 7–13 décembre » (42 publications, TikTok géré à part).
Style : système de la semaine 2 v2 (`../semaine-2/v2/style-v2.css`, fonctions `post()`, `carousel()`, `story_block()` de `gen.py`), photos du client dans `assets/` (22 images, version 2 : photos en relief).
Palette FS Express uniquement (bleu, bleu nuit, rouge, blanc cassé), titres Archivo 900, texte Inter, logo sur blanc en haut à gauche.

## Régénérer

```
python3 gen.py      # écrit html/*.html
node export.js      # exporte png/*.png (115 fichiers) et signale les débordements
```

## Nommage

`AAAA-MM-JJ_HHhMM_RÉSEAU[-n].png` : date, heure du plan, réseau, numéro de slide.
- `-cover` : couverture de Reel en 1080 × 1920 (la vidéo reste à tourner, voir les mini-briefs du plan).
- `-story-n` : story 1080 × 1920.
- `-MODELE` : gabarit à compléter avec du vrai contenu (zones « Photo à ajouter » ou textes à remplacer).
- `-calque-n` : calques PNG transparents pour le montage du Reel « Mission du jour » (lundi 20 h 30).

## Contenu

| Jour | Publications |
|---|---|
| Lundi 7 | Bingo de décembre (FB) · Wrapped du vendeur, 7 slides (IG) · Lundi du Vendeur, 5 slides (FB) · couverture Reel 6 h 45 (IG) · Team marché / en ligne (FB) · couverture et 4 calques « Mission du jour » (IG) |
| Mardi 8 | Mama Ndolè (FB) · Les 7 clients de décembre, 8 slides (IG) · Photos produit avant/après, 4 slides (FB) · couverture Reel relances (IG) · Dunesday A ou D (FB) · 4 stories quartiers (IG) |
| Mercredi 9 | Saison sèche, 4 slides (FB) · couverture Reel vendeuse et livreur (IG) · Plan anti-rush (FB) · couverture Reel portail noir (IG) · Complète la phrase (FB) · Mireille, 8 slides (IG) |
| Jeudi 10 | Paiement à la livraison, 5 slides (FB) · couverture témoignage, modèle (IG) · Codes de triche (FB) · couverture Reel sac du livreur (IG) · Lionnes (FB) · Avengers du commerce, 6 slides (IG) |
| Vendredi 11 | Fondateur, modèle (FB) · Checklist Noël, 8 slides (IG) · Le plan / la réalité (FB) · couverture Reel bilan 2026 (IG) · Groupe des Lionnes, modèle (FB) · 3 stories confessions (IG) |
| Samedi 12 | Message client, modèle (FB) · couverture Reel samedi (IG) · Podium des quartiers, modèle (FB) · Dictionnaire, 6 slides (IG) · L'épice doit circuler (FB) · couverture Reel bêtisier (IG) |
| Dimanche 13 | Ce qu'on livre, 5 slides (FB) · Confessions et réponses, 6 slides, modèle (IG) · Bilan de la semaine (FB) · Commerçant de la semaine, 5 slides, modèle (IG) · Calendrier du pic (FB) · couverture Reel « C'est l'heure » (IG) |

## Écarts avec le plan, à valider

- **Personnages** : le plan parlait de personnages à grosse tête pour Mama Ndolè, les 7 clients et Mireille. La version 2 utilise à la place les photos fournies par le client.
- **Photos produit (mardi midi)** : les paires avant/après sont remplacées par une photo par astuce. Pour un vrai avant/après, il faut deux photos du même produit.
- **Ce qu'on livre (dimanche)** : illustré avec les photos fournies (et un gâteau dessiné, faute de photo). On peut les remplacer par de vraies livraisons de la semaine, avec accord.
- **Avengers du commerce** : 6 slides (couverture, 4 héros, conclusion) au lieu de 7 ; le plan ne décrivait que 4 héros.
- **Checklist de Noël** : 8 slides (couverture + 7 points) au lieu de 7.
- **Quiz des portails noirs** (story mardi) : seule la bonne réponse est dans le plan (« On a arrêté de compter ») ; les deux autres choix sont à écrire dans Instagram.
- **Plan anti-rush** : l'accroche « le double de commandes » n'est pas reprise sur le visuel (chiffre non vérifié).
- **Photos** : les 22 images envoyées par le client (libres de droits selon lui ; site d'origine à noter ici). Elles sont arrivées dans une planche contact, à environ 276 × 231 px chacune : elles ont été découpées, débarrassées de leur numéro, agrandies ×4 par IA (Real-ESRGAN) et les taxis jaunes de l'image 11 ont été désaturés. Le rendu reste un peu lissé de près : les originaux en pleine résolution, déposés sous le même nom dans `assets/`, remplaceront tout à la prochaine génération.

## Photos (`assets/`)

| N° | Fichier | Utilisée dans |
|---|---|---|
| 1 | vendeuse-photo-robe | Wrapped 3, astuce photo 1, héros vendeuse en live |
| 2 | vendeuse-emballe | astuce 2, geste 4, Reel samedi, bilan |
| 3 | etiquette-colis | astuce 3, règle 4 |
| 4 | livreur-sac | bilan 2026 |
| 5 | livreur-remise-commercant | Reel « Elle vend », plan anti-rush, bilan |
| 6 | livreur-remise-portail | Wrapped 7, astuce finale, portail noir, moment 3 |
| 7 | chef-sac | héros restaurateur |
| 8 | cuisine-remise-livreur | geste 3, bilan |
| 9 | billets-main | Mireille 19 h, paiement (couverture, règle 1) |
| 10 | vendeuse-telephone | Wrapped 1, Team en ligne, Mireille fin, règle 3 |
| 11 | livreur-moto-taxis | Wrapped 6, Mission du jour, sondage, Mireille 11 h, la réalité, Reel samedi |
| 12 | livreur-pluie | story question, Mireille 20 h, bilan |
| 13 | telephone-appel-colis | Lundi du Vendeur, Mireille 6 h, règle 2, dictionnaire |
| 14 | vendeuse-stress | Wrapped 5, Reel relances, curseur, Mireille |
| 15 | vendeuse-remise-sac | 7 clients, geste 2, moment 2, bilan |
| 16 | livreurs-tablette | Reel 6 h 45, bilan |
| 17 | equipe-reunion | héros, dernier mot |
| 18 | sac-casque-colis | geste 1, sac du livreur |
| 19 | vendeur-video | Reel bêtisier, bilan |
| 20 | famille-cadeau | complète la phrase, héros particulier, moments, « C'est l'heure », bilan |
| 21 | marche-remise | Team marché, Avengers, bilan |
| 22 | chef-barquettes | Mama Ndolè, moment 4 |

## À compléter avant publication

Tous les fichiers `-MODELE` (témoignage, fondateur, message client, podium, groupe des Lionnes, confessions, commerçant de la semaine) : ils demandent de vraies photos ou de vrais textes.

`proto.py` et `png/proto-*.png` : les 3 visuels tests de la direction « relief ».
