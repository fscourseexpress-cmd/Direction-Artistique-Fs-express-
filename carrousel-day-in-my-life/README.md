# Carrousel « Une journée chez FS Express » (a day in my life)

9 slides 1080×1350 (format 4:5, Instagram et Facebook), dans `png/`. Même histoire que la vidéo `video-day-in-my-life/` : on suit une employée de 7h30 à 18h, et on comprend une commande de bout en bout.

| Slide | Heure | Message |
|---|---|---|
| 1 | 7h30 | Une journée avec moi chez FS Express |
| 2 | 8h00 | Le point du matin avec les livreurs |
| 3 | 8h30 | Les commandes tombent sur WhatsApp (exemple de commande) |
| 4 | 9h00 | Avant chaque course, j'appelle le client |
| 5 | 9h30 | C'est parti : le livreur récupère le colis |
| 6 | 11h00 | Livré… et encaissé |
| 7 | 14h00 | Bienvenue au nouveau livreur, autorisations remises, on recrute |
| 8 | 17h00 | Les comptes du soir, l'argent revient vite au vendeur |
| 9 | 18h00 | Récap en 5 étapes, dès 1 000 FCFA, WhatsApp 687 53 53 73 |

## Régénérer

```
python3 build.py   # écrit carrousel.html
node export.js     # exporte png/*.png et signale les débordements
```

## Légende à publier avec le carrousel

> Une journée avec moi chez FS Express 📦
>
> 8h : le point avec les livreurs. 8h30 : vos commandes arrivent sur WhatsApp. 9h : j'appelle chaque client pour confirmer. Et ensuite ? On récupère, on livre, on encaisse… et votre argent vous revient vite.
>
> Vous vendez, on livre. Dès 1 000 FCFA la course à Yaoundé.
> 👉 Une commande à livrer demain ? WhatsApp : 687 53 53 73
> 🛵 Livreur à moto ? Écrivez LIVREUR au même numéro.
>
> #Yaoundé #Livraison #VenteEnLigne #FSExpress

## À valider avant publication

- **Photos** : ce sont celles de la semaine 1 (`direction-artistique/semaine-1/assets/v2/`). Leur licence et leur source sont à confirmer, comme pour la semaine 1. Pour un vrai « day in my life », mieux vaut les remplacer par des photos de votre banque d'images (même cadrage).
- **Slides 3 et 8** : la commande et la notification sont des exemples, signalés sur l'image.
- **Slide 7** : le badge est une illustration. À adapter à ce que FS Express remet vraiment aux livreurs.
- **Slide 8** : « récupère vite son argent », à confirmer avec le délai réel de reversement.
- **Slide 9** : le tarif « dès 1 000 FCFA » à annoncer publiquement.
