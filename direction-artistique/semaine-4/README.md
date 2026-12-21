# Semaine 4 (lundi 14 au dimanche 20 décembre 2026) : « Le Noël de Grâce »

42 publications Facebook et Instagram (3 par jour et par réseau, TikTok géré à part), construites avec StoryBrand (SB7) :
une étape par jour, un feuilleton Instagram en 7 épisodes, un méchant (« Le 24, 17 h »), un compte à rebours J-11 → J-5 sur chaque visuel,
un appel direct unique (WhatsApp 6 42 35 08 74) et un appel de transition (« Écris KIT », Kit Noël du vendeur).

Page du planning (fiches, légendes à copier, visuels, BrandScript, tournage, points à valider) : publiée comme artifact « FS Express semaine 14–20 décembre », source dans `site/`.

## Régénérer

```
python3 plan.py         # planning.json : les 42 fiches (une seule source pour la page et les visuels)
python3 gen.py          # html/*.html : les visuels (lib.py, days_a.py, days_b.py)
node export.js          # png/*.png (154 fichiers) + contrôle des chevauchements ; node export.js 4-jeudi pour un seul jour
python3 kit.py && node kit-pdf.js   # kit/Kit-Noel-du-vendeur-FS-Express.pdf + aperçus
python3 build_site.py   # site/index.html + site/v/*.jpg (page du planning)
```

Photos : celles du client (`../semaine-3/assets`), détourées dans `assets/detoure` et `assets/detoure-plein` pour l'effet de relief (la tête sort du cadre).
Palette FS Express uniquement (bleu #1690C1, bleu nuit #0A3D57, rouge #93241E, blanc cassé), titres Archivo 900, texte Inter, logo sur blanc en haut à gauche, jamais de texte posé sur une photo.

## Nommage

`AAAA-MM-JJ_HHhMM_RÉSEAU[-n].png` : date, heure du plan, réseau, numéro de slide.
- `-cover` : couverture de Reel 1080 × 1920 (la vidéo reste à tourner, voir le plan de tournage).
- `-story-n` : story 1080 × 1920.
- `-calque-n` : calque transparent pour le montage du Reel « Mission du jour » (lundi 20 h 30).
- `-MODELE` : à compléter avec du vrai contenu (dimanche 9 h, confessions reçues vendredi).
- `-AVALIDER` : réponses à écrire et valider par l'équipe (FAQ du jeudi 12 h 30).

## Contenu

| Jour (étape SB7) | Publications |
|---|---|
| Lundi 14, J-11 (le héros et son désir) | La semaine qui décide de ton Noël (FB) · Épisode 1 « Le vœu », 6 slides (IG) · Lundi du Vendeur : ta date limite, 6 slides (FB) · couverture Reel POV (IG) · Ce Noël, ta boutique te paie quoi ? (FB) · Mission du jour : couverture + 9 calques (IG) |
| Mardi 15, J-10 (le problème et le méchant) | Le vrai prix d'une livraison faite soi-même (FB) · Épisode 2 « La course » (IG) · 5 phrases pour dire non, 6 slides (FB) · couverture bande-annonce « Le 24, 17 h » (IG) · Le client du 24 à 16 h, vote (FB) · 4 stories « Ton niveau de rush » (IG) |
| Mercredi 16, J-9 (le guide) | Coulisses en 5 étapes, 7 slides (FB) · Épisode 3 « La rencontre » (IG) · Conseils des livreurs, 8 slides (FB) · couverture Reel « Ding » (IG) · Les vendeurs en 4 états (FB) · 6 repères d'adresse, 9 slides (IG) |
| Jeudi 17, J-8 (le plan) | Ton plan pour les 7 derniers jours (FB) · Épisode 4 « Le plan » (IG) · FAQ, 7 slides, à valider (FB) · couverture tutoriel 30 s (IG) · Vrai ou faux, 5 slides (FB) · 4 stories « Teste ton plan » (IG) |
| Vendredi 18, J-7 (l'appel à l'action) | Affiche « L'équipe est au complet » (FB) · Épisode 5 « Le choix » (IG) · Guide de survie des vacances, 6 slides (FB) · couverture « Rassemblement » (IG) · Vendredi confessions (FB) · 3 stories Dunesday et confessions (IG) |
| Samedi 19, J-6 (l'échec évité) | Deux vendeuses, un samedi (FB) · Épisode 6 « Le samedi qui n'a pas eu lieu » (IG) · 4 erreurs qui font perdre un client, 6 slides (FB) · couverture time-lapse (IG) · Ton stock le 1er / le 19 (FB) · Le Kit Noël du vendeur, 6 slides (IG) |
| Dimanche 20, J-5 (la réussite et la transformation) | Dimanche réponses, 5 slides, modèle (FB) · Épisode 7 « Le 24 au soir » (IG) · Lettre aux vendeurs de Yaoundé (FB) · couverture « Le mot de l'équipe » (IG) · Checklist du 21 au 24 (FB) · couverture « Derrière chaque colis » (IG) |

## À valider avant publication

- **FAQ du jeudi 12 h 30** : les 6 réponses (client absent, refus du colis, encaissement et reversement, quartiers, frais, volume minimum) sont à écrire avec les vraies règles de FS Express.
- **Coulisses du mercredi 7 h 30**, **quiz du jeudi 19 h 30** (« le livreur peut encaisser pour toi : vrai ») : à confirmer selon le fonctionnement réel.
- **Checklist du 21 au 24** et **calendrier du Kit** : à caler sur les vraies limites de prise en charge avant Noël.
- **Lettre aux vendeurs** : à relire et signer par la direction.
- **Personnages** (Grâce, Solange, Aïcha, Brenda) : fictifs, inspirés des vendeuses accompagnées ; la mention figure sur les épisodes.
- **Dunesday** : traité sans aucun visuel, logo ni extrait officiel (Marvel, Dune).
- Aucun chiffre de volume, de délai ou de satisfaction n'a été inventé : à ajouter seulement s'ils sont réels.
