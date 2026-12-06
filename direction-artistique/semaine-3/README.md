# Semaine 3 (lundi 7 au dimanche 13 décembre 2026) : créas Facebook et Instagram

Source : plan éditorial « FS Express semaine 7–13 décembre » (42 publications, TikTok géré à part).
Style : système de la semaine 2 v2 (`../semaine-2/v2/style-v2.css`, fonctions `post()`, `carousel()`, `story_block()` de `gen.py`), photos de `../semaine-1/assets/`.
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
| Dimanche 13 | Ce qu'on livre, 5 slides, modèle (FB) · Confessions et réponses, 6 slides, modèle (IG) · Bilan de la semaine (FB) · Commerçant de la semaine, 5 slides, modèle (IG) · Calendrier du pic (FB) · couverture Reel « C'est l'heure » (IG) |

## Écarts avec le plan, à valider

- **Personnages illustrés** : le plan parlait de personnages à grosse tête pour Mama Ndolè, les 7 clients et Mireille. Les créas utilisent à la place des objets et pictogrammes plats (marmite, cartes, horloges), comme en semaine 2.
- **Avengers du commerce** : 6 slides (couverture, 4 héros, conclusion) au lieu de 7 ; le plan ne décrivait que 4 héros.
- **Checklist de Noël** : 8 slides (couverture + 7 points) au lieu de 7.
- **Quiz des portails noirs** (story mardi) : seule la bonne réponse est dans le plan (« On a arrêté de compter ») ; les deux autres choix sont à écrire dans Instagram.
- **Plan anti-rush** : l'accroche « le double de commandes » n'est pas reprise sur le visuel (chiffre non vérifié).
- **Photos** : photos existantes de la semaine 1 (livreurs, vendeuse, rue). Même réserve qu'en semaine 1 sur leur licence.

## À compléter avant publication

Tous les fichiers `-MODELE`, plus la slide 2 du carrousel saison sèche (photo du sachet) et les 6 zones avant/après du carrousel photos produit (mardi midi).
