# Planning éditorial FS Express, semaine du lundi 14 au dimanche 20 décembre 2026 (Facebook et Instagram).
# Source unique des 42 fiches : python3 plan.py écrit planning.json, lu par la page du planning (planning.html).
# Chaque fiche porte son bloc StoryBrand (sb) : héros et désir, problème, guide, plan, appel, enjeu, transformation.
import json, os

WA = 'Envoie ta première livraison sur WhatsApp : 6 42 35 08 74'

P = []


def add(**k):
    P.append(k)


# ===================================================================== LUNDI 14 · J-11 · LE HÉROS ET SON DÉSIR
add(d=0, t='07:30', p='fb', c=9, step=1, tr='Compte à rebours de Noël (J-11)',
    ti='La semaine qui décide de ton Noël',
    hk='Ton Noël de vendeur ne se joue pas le 24. Il se joue cette semaine.',
    fmt='Visuel statique 1080×1350',
    de='On ouvre la semaine sur une idée simple et vraie : les commandes livrées avant le 20 sont les plus faciles à encaisser, parce que du 21 au 24 toute la ville roule au ralenti et les clients deviennent injoignables. Le visuel découpe les 11 jours en trois zones (cette semaine : on vend et on livre ; du 21 au 23 : la ville sature ; le 24 : trop tard pour rattraper). La légende pose l’enjeu sans vendre le service. Elle lance aussi le fil rouge de la semaine, le compte à rebours, présent sur chaque visuel.',
    vi='Calendrier en relief : 11 cases-tickets posées en escalier, chacune avec son ombre. Les 6 premières en bleu, du 21 au 23 en rouge, le 24 en bleu nuit avec un cadenas. Grand « J-11 » en contour derrière. Petit livreur dessiné qui avance sur les cases.',
    tx='LA SEMAINE QUI DÉCIDE DE TON NOËL\n14 → 20 : tu vends, ça roule\n21 → 23 : Yaoundé sature\n24 : trop tard pour rattraper',
    cap='Ton Noël de vendeur ne se joue pas le 24 décembre. Il se joue cette semaine.\n\nDu 21 au 23, tout Yaoundé sera dehors en même temps : bouchons, clients qui « arrivent », téléphones qui ne répondent plus. Les commandes que tu livres avant le 20 sont celles que tu encaisses tranquillement.\n\nAlors cette semaine, une seule question : qu’est-ce que tu peux vendre et livrer avant dimanche ?\n\nEnregistre ce post, et partage-le au vendeur qui dit toujours « j’ai encore le temps ».',
    cta='Enregistre et partage à un vendeur', ht='#Noël2026 #VendreEnLigne #Yaoundé #FSExpress',
    sb=dict(h='Le vendeur qui veut faire de décembre son meilleur mois.', pb='Externe : le temps qui manque avant le 24.', g='Autorité : on connaît le rythme de la ville en décembre.',
            pl='Implicite : livrer tôt.', ca='Transition : enregistrer, partager.', en='Échec : les ventes du 21 au 24 qui n’arrivent jamais. Réussite : un Noël encaissé avant la cohue.',
            tf='De « j’ai encore le temps » à « j’anticipe ».'),
    obj='Enregistrements et partages (portée chez les vendeurs).')

add(d=0, t='08:00', p='ig', c=4, step=1, tr='Feuilleton de la semaine (format série, 1 épisode par jour)',
    ti='Le Noël de Grâce · Épisode 1 : Le vœu',
    hk='Grâce vend des tenues de fête. Cette année, elle a fait un vœu.',
    fmt='Carrousel 6 slides 1080×1350 (épisode 1 sur 7)',
    de='Premier épisode d’une série de 7, un par jour, qui suit Grâce, vendeuse de tenues de fête à Biyem-Assi, jusqu’au 24. Chaque épisode correspond à une étape de StoryBrand. Ici, le héros et son désir : Grâce veut faire le meilleur mois de sa boutique ET passer le 24 au soir chez elle avec sa fille Maëlle, pas dans un taxi. L’épisode se termine sur une phrase qui donne envie de lire le suivant. Personnage présenté comme inspiré des vendeuses accompagnées.',
    vi='Photos de la même vendeuse tout au long de la série (photos 1, 2, 6, 10, 14, 20), détourées : elle sort de son cadre. Bandeau « Le Noël de Grâce » et pastille d’épisode sur chaque slide. Fonds bleu nuit et bleu, objets en relief (cintre, téléphone, horloge).',
    tx='S1 Le Noël de Grâce · Épisode 1 sur 7 : Le vœu\nS2 Grâce, 31 ans, Biyem-Assi. Elle coud et vend des tenues de fête depuis son salon.\nS3 Décembre, c’est son mois. Mariages, Noël, Saint-Sylvestre : tout le monde veut une tenue.\nS4 Son vœu : « Le 24 au soir, je veux être à la maison avec Maëlle. Pas dans un taxi. »\nS5 Lundi 14 décembre, 7 h 12 : 23 messages non lus.\nS6 Elle ne le sait pas encore… mais son vrai problème, ce n’est pas de vendre. Épisode 2 demain, 8 h 30.',
    cap='Voici Grâce 👗\nElle coud, elle photographie, elle vend, elle répond aux messages jusqu’à minuit. Décembre, c’est son meilleur mois.\n\nCette année, elle s’est fait une promesse : le 24 au soir, elle sera à la maison avec sa fille.\n\nOn va suivre son Noël, un épisode par jour, jusqu’à dimanche. Abonne-toi pour ne pas rater la suite.\n\n(Grâce est un personnage inspiré des vendeuses que nous accompagnons.)',
    cta='Abonne-toi pour l’épisode 2', ht='#LeNoëlDeGrâce #Entrepreneuse #VendreEnLigne #Yaoundé #FSExpress',
    sb=dict(h='Grâce, vendeuse de tenues de fête. Désir : son meilleur mois ET le 24 en famille.', pb='Annoncé seulement (« son vrai problème… »).', g='Absent volontairement : le héros d’abord.',
            pl='—', ca='Transition : s’abonner à la série.', en='Enjeu posé : la promesse faite à sa fille.', tf='Point de départ : vendeuse débordée.'),
    obj='Abonnements et enregistrements ; taux de lecture jusqu’à la slide 6.')

add(d=0, t='12:30', p='fb', c=3, step=4, tr='Série « Le Lundi du Vendeur »',
    ti='Le Lundi du Vendeur : ta date limite de Noël, et le message pour l’annoncer',
    hk='« Je peux commander le 24 à 17 h ? » Si tu n’as pas de date limite, tes clients en choisiront une pour toi.',
    fmt='Carrousel Facebook 5 images 1080×1350',
    de='Le conseil le plus utile de la semaine. 1) Pourquoi fixer une date limite de commande pour Noël (tu protèges ton stock, ton temps et la promesse faite au client). 2) Comment la choisir : compte à rebours depuis le 24, en gardant au moins deux jours de marge pour la livraison. 3) Le message prêt à copier pour tes statuts et ta liste de diffusion. 4) Prépare la veille : emballé, étiqueté, montant écrit. 5) Regroupe tes livraisons par quartier. L’appel est de transition : le Kit Noël du vendeur (PDF gratuit) contient ce message et quatre autres.',
    vi='Chaque image : une grosse étiquette de colis en relief avec le numéro de l’étape, une petite scène dessinée ou une photo détourée (vendeuse qui emballe). Image 3 : bulle de statut WhatsApp prête à copier, posée sur un téléphone en perspective.',
    tx='1 Fixe ta date limite\n2 Compte à rebours depuis le 24 : 2 jours de marge\n3 Annonce-la (message prêt à copier)\n4 Prépare la veille\n5 Regroupe par quartier',
    cap='Le Lundi du Vendeur 📌\n\nChaque année, c’est pareil : « Je peux encore commander ? » le 24 à 17 h. Et tu dis oui, parce que tu ne veux pas perdre la vente. Puis tu cours.\n\nCette année, fixe ta date limite et annonce-la dès aujourd’hui. Voici le message à coller dans tes statuts :\n\n« 🎄 Commandes de Noël : dernier délai le [date] à [heure] pour être livré(e) avant le 24. Après, on ne peut plus garantir. Réservez dès maintenant ! »\n\nLa règle : compte à partir du 24 et garde au moins deux jours de marge pour la livraison.\n\nTu veux les 5 messages de Noël prêts à copier, la checklist colis et le calendrier de la semaine ? Écris KIT sur WhatsApp au 6 42 35 08 74, on t’envoie le Kit Noël du vendeur, gratuit.',
    cta='Écris KIT sur WhatsApp pour recevoir le Kit Noël', ht='#LundiDuVendeur #VendreEnLigne #Noël2026 #Yaoundé',
    sb=dict(h='Le vendeur qui ne veut perdre aucune vente de Noël.', pb='Interne : la peur de dire non et de perdre le client.', g='Autorité : une méthode simple, prête à l’emploi.',
            pl='Plan en 5 gestes.', ca='Transition : le Kit Noël du vendeur (KIT sur WhatsApp).', en='Échec : courir le 24 pour une commande de 17 h.', tf='De vendeur qui subit à vendeur qui fixe les règles.'),
    obj='Enregistrements ; nombre de « KIT » reçus sur WhatsApp (premier vrai indicateur de prospects).')

add(d=0, t='13:00', p='ig', c=2, step=2, tr='Format « POV » avec son original (accessible aux comptes pro)',
    ti='POV : tu vends en ligne à Yaoundé et on est le 14 décembre',
    hk='POV : tu vends en ligne à Yaoundé, et on est le 14 décembre.',
    fmt='Reel 15 s',
    de='Un Reel sans paroles, tout dans le son et le rythme. Une vendeuse pose son téléphone sur la table pour manger ; les notifications s’enchaînent, de plus en plus vite (son original : bips WhatsApp montés en rythme). Elle repose sa fourchette, reprend le téléphone, le plat refroidit. Dernier plan : elle sourit à la caméra, résignée, et pousse son assiette. Texte final : « Décembre, le seul mois où on mange froid… et où on est contente. » Le problème est montré avec tendresse, sans dramatiser.',
    vi='Cadre fixe, table de salon avec un plat camerounais fumant, téléphone face visible. Lumière chaude. Le compteur de notifications grossit à l’écran (incrustation).',
    tx='POV : tu vends en ligne à Yaoundé · 14 décembre · (compteur de messages) · Décembre : on mange froid, mais on est contente.',
    cap='Le plat refroidit, le chiffre monte 😅\nVendeurs, c’est quoi le nombre de messages que vous avez reçus avant midi aujourd’hui ?',
    cta='Dis ton nombre de messages en commentaire', ht='#POV #VendreEnLigne #Yaoundé #Décembre #FSExpress',
    br=['Trépied fixe, plan large de la table, téléphone posé écran vers la caméra.', 'Son original : enregistrer 15 à 20 notifications WhatsApp et les monter en accélérant (de 1 par seconde à 4 par seconde).', 'Plans : 0-3 s elle s’assoit et sourit ; 3-10 s elle repose la fourchette trois fois ; 10-13 s plan serré sur le plat qui ne fume plus ; 13-15 s regard caméra, elle pousse l’assiette.', 'Incrustation : compteur « 12 messages », « 27 », « 41 » en haut à droite, en Archivo blanc sur pastille rouge.', 'Jeu : tendre et drôle, jamais exaspéré. Elle aime son mois de décembre.'],
    sb=dict(h='La vendeuse débordée mais fière.', pb='Externe : le volume de messages. Interne : ne plus avoir une minute à soi.', g='Empathie : on montre qu’on comprend, en riant.',
            pl='—', ca='Engagement : commenter.', en='—', tf='—'),
    obj='Vues et partages en story ; commentaires (chiffres réels des vendeurs, utiles pour les prochains contenus).')

add(d=0, t='19:30', p='fb', c=7, step=1, tr='Fin d’année, cadeaux',
    ti='Ce Noël, ta boutique te paie quoi ?',
    hk='Complète : « Grâce à mes ventes de décembre, je vais offrir… »',
    fmt='Visuel statique 1080×1350',
    de='Une question qui fait parler du vrai désir derrière les ventes : la scolarité des enfants, un cadeau à la maman, un voyage au village, un nouveau stock pour janvier. On fait parler les héros de leur but, ce que StoryBrand place au début de toute histoire. Les réponses nourriront le dimanche et la semaine suivante.',
    vi='Grosse étiquette cadeau en relief, ficelle rouge, avec la phrase à compléter et une ligne pointillée. Paquet cadeau dessiné aux couleurs FS Express en dessous, avec son ombre.',
    tx='Grâce à mes ventes de décembre, je vais offrir…',
    cap='On vend toute l’année. Mais en décembre, on vend pour quelqu’un 🎁\n\nComplète la phrase : « Grâce à mes ventes de décembre, je vais offrir… »\n\nÀ ta mère, à tes enfants, à toi-même : dis-nous. Les plus belles réponses seront partagées dimanche.',
    cta='Complète la phrase en commentaire', ht='#Noël2026 #Yaoundé #Entrepreneuriat',
    sb=dict(h='Le vendeur et la personne pour qui il travaille.', pb='—', g='Empathie : on s’intéresse au but, pas à la vente.', pl='—', ca='Engagement : commenter.',
            en='Réussite : offrir ce qu’on a promis.', tf='Le vendeur se voit comme quelqu’un qui fait vivre les siens.'),
    obj='Commentaires (matière pour dimanche).')

add(d=0, t='20:30', p='ig', c=1, step=4, tr='Série « Mission du jour » (univers GTA VI)',
    ti='Mission du jour : 6 colis, 4 quartiers, avant 18 h',
    hk='Nouvelle mission : 6 colis, 4 quartiers. La vendeuse ne bouge pas de sa boutique.',
    fmt='Reel 25 s + 4 calques transparents',
    de='Deuxième épisode de la série. Cette fois, une tournée groupée : la vendeuse a 6 commandes dans 4 quartiers (Bastos, Mvog-Mbi, Ekounou, Odza). Écran « Nouvelle mission », le livreur récupère les 6 colis en une fois, la mini-carte trace l’itinéraire quartier par quartier, un compteur « Colis livrés 1/6… 6/6 », puis « Mission accomplie » et la vendeuse, toujours dans sa boutique, qui sert une cliente. Le message : regrouper par quartier, c’est le plan.',
    vi='Interface de jeu dessinée par nous, comme la semaine dernière : carte de mission, compteur de colis, mini-carte, écran final. Aucun élément de Rockstar.',
    tx='NOUVELLE MISSION · 6 colis · 4 quartiers · avant 18 h\nColis livrés 1/6 → 6/6\nMISSION ACCOMPLIE · Vendeuse : 0 km parcouru',
    cap='Mission du jour 🎮\n6 colis, 4 quartiers, un seul passage à la boutique. La vendeuse n’a pas fait un pas dehors.\nLe secret : regrouper les livraisons par quartier.\n\nC’est quoi ta mission de la semaine ?',
    cta='Raconte ta mission en commentaire', ht='#MissionDuJour #GTA6 #Yaoundé #Livraison #FSExpress',
    br=['Plan 1 (3 s) : la vendeuse tend 6 colis étiquetés au livreur. Calque « Nouvelle mission ».', 'Plans 2 à 5 (14 s) : caméra au casque ou au guidon (moteur à l’arrêt pour les plans avec téléphone), un plan court par quartier avec son panneau ou un repère connu ; calque « Colis livrés n/6 » qui change.', 'Plan 6 (4 s) : la vendeuse sert une cliente dans sa boutique. Calque « Vendeuse : 0 km parcouru ».', 'Plan 7 (4 s) : calque « Mission accomplie ».', 'Son : synthwave libre de droits + bips d’interface.'],
    sb=dict(h='La vendeuse qui reste à sa boutique.', pb='Externe : livrer dans plusieurs quartiers le même jour.', g='Autorité : on montre la méthode (tournée groupée).',
            pl='Étape 2 du plan : on récupère et on livre.', ca='Engagement : commenter.', en='Réussite : 0 km pour la vendeuse.', tf='—'),
    obj='Vues complètes, partages ; reconnaissance du format de série.')

# ===================================================================== MARDI 15 · J-10 · LE PROBLÈME ET LE MÉCHANT
add(d=1, t='07:00', p='fb', c=3, step=2, tr='Rush des fêtes, coût caché des trajets',
    ti='Le vrai prix d’une livraison faite soi-même',
    hk='« Je livre moi-même, comme ça j’économise. » Fais le calcul une fois.',
    fmt='Visuel statique 1080×1350 (ticket à remplir)',
    de='Un ticket de caisse à remplir soi-même, sans aucun chiffre inventé de notre part : taxi aller, taxi retour, temps passé dehors, messages reçus pendant ce temps, ventes ratées, et une dernière ligne « Ce que ça t’a vraiment coûté ». La personne fait le calcul elle-même : c’est ce qui rend le problème réel. Dans la légende, on donne la méthode et on demande le total en commentaire.',
    vi='Long ticket de caisse en papier, légèrement froissé, qui tombe en perspective avec une ombre ; lignes pointillées vides ; tampon rouge « À REMPLIR » ; un stylo dessiné posé dessus.',
    tx='TICKET DE TA DERNIÈRE COURSE\nTaxi aller : … F\nTaxi retour : … F\nTemps dehors : … h\nMessages reçus pendant ce temps : …\nVentes ratées : … F\nCE QUE ÇA T’A VRAIMENT COÛTÉ : … F',
    cap='Livrer soi-même, ça paraît gratuit. Jusqu’au jour où on fait le calcul 🧾\n\nPrends ta dernière course :\n• le taxi aller, le taxi retour ;\n• le temps passé dehors ;\n• les messages auxquels tu n’as pas répondu pendant ce temps ;\n• la cliente qui est passée à la boutique et n’a trouvé personne.\n\nAdditionne. Puis dis-nous ton total en commentaire. On parie qu’il est plus élevé que tu ne pensais.',
    cta='Écris ton total en commentaire', ht='#VendreEnLigne #Yaoundé #Entrepreneuriat',
    sb=dict(h='Le vendeur qui croit économiser.', pb='Externe : le coût caché (argent et temps). Philosophique : ton temps de vendeur vaut plus qu’un trajet.', g='Autorité : une méthode de calcul, pas un sermon.',
            pl='—', ca='Engagement : calculer et commenter.', en='Échec : les ventes perdues pendant qu’on roule.', tf='De « je livre pour économiser » à « mon temps a un prix ».'),
    obj='Commentaires avec un total ; enregistrements.')

add(d=1, t='08:30', p='ig', c=4, step=2, tr='Feuilleton de la semaine',
    ti='Le Noël de Grâce · Épisode 2 : La course',
    hk='Mardi, Grâce a livré 3 tenues. Elle en a perdu 5.',
    fmt='Carrousel 6 slides 1080×1350 (épisode 2 sur 7)',
    de='Le problème sur ses trois niveaux. Externe : trois livraisons à trois bouts de la ville, les bouchons de la Poste centrale. Interne : pendant qu’elle roule, une cliente vient au salon pour 5 tenues, ne trouve personne et part ailleurs ; Grâce se sent nulle. Philosophique : « Est-ce que je suis une vendeuse… ou une livreuse ? ». C’est la phrase que les vendeurs vont reprendre.',
    vi='Slide 2 : petite carte dessinée de Yaoundé avec trois épingles depuis Biyem-Assi. Slide 3 : téléphone qui vibre, posé sur la banquette d’un taxi dessiné. Slide 4 : porte du salon fermée avec une pancarte « De retour bientôt ». Slide 5 : grand score « 3 livrées / 5 perdues ». Slide 6 : photo de Grâce (photo 14) détourée sur fond bleu nuit.',
    tx='S1 Épisode 2 sur 7 : La course\nS2 Mardi, 9 h. 3 commandes : Odza, Etoudi, Mendong. Trois bouts de la ville.\nS3 11 h 40, bouchons à la Poste centrale. Son téléphone vibre sans arrêt.\nS4 Pendant ce temps, au salon : une cliente venue pour 5 tenues. Personne pour ouvrir.\nS5 19 h. 3 tenues livrées. 5 ventes perdues.\nS6 Ce soir-là : « Est-ce que je suis une vendeuse… ou une livreuse ? » Épisode 3 demain, 8 h.',
    cap='Épisode 2 : la course 🚕\nGrâce a passé sa journée à livrer. Et pendant qu’elle roulait, sa meilleure cliente de la semaine est repartie les mains vides.\n\nÇa t’est déjà arrivé ? Raconte-nous en commentaire.\n\nÉpisode 3 demain à 8 h.\n(Grâce est un personnage inspiré des vendeuses que nous accompagnons.)',
    cta='Raconte en commentaire si ça t’est arrivé', ht='#LeNoëlDeGrâce #VendreEnLigne #Yaoundé #Entrepreneuse #FSExpress',
    sb=dict(h='Grâce.', pb='Externe : distances et bouchons. Interne : la honte d’avoir raté une cliente. Philosophique : une vendeuse ne devrait pas devenir livreuse.', g='Pas encore là.',
            pl='—', ca='Engagement : témoigner.', en='Échec montré : 5 ventes perdues.', tf='La question qui déclenche le changement.'),
    obj='Commentaires-témoignages ; enregistrements de la série.')

add(d=1, t='12:00', p='fb', c=3, step=2, tr='Rush de Noël, demandes impossibles',
    ti='5 phrases pour dire non à un client sans le perdre',
    hk='Dire oui à tout en décembre, c’est promettre ce que tu ne peux pas tenir.',
    fmt='Carrousel Facebook 6 images 1080×1350',
    de='Le problème interne du vendeur : la peur de perdre la vente. Cinq situations de décembre, cinq réponses polies qui gardent le client : 1) livraison impossible à l’heure demandée (proposer un créneau) ; 2) demande de rabais au dernier moment (offrir un petit plus plutôt qu’un prix) ; 3) commande le 24 au soir (renvoyer à la date limite, proposer le 26) ; 4) article épuisé (proposer l’équivalent et réserver le prochain) ; 5) le client qui veut payer « plus tard » (paiement à la livraison ou Mobile Money). Dernière image : « Un non bien dit fait revenir le client. Une promesse ratée le fait partir. »',
    vi='Chaque image : bulle grise du client en haut, bulle bleue de la réponse en bas, posées sur un téléphone en perspective avec ombre. Numéro géant en contour derrière. Dernière image : grand tampon « NON, MAIS… » en rouge.',
    tx='1 « Livrez-moi à 20 h ce soir » → « Ce soir c’est complet, demain 10 h c’est sûr. Je vous le réserve ? »\n2 « Faites un petit prix » → « Le prix ne bouge pas, mais je vous ajoute l’emballage cadeau. »\n3 « Je commande le 24 à 18 h » → « Les commandes de Noël sont closes, mais je vous livre le 26 au matin. »\n4 « Vous n’avez plus en rouge ? » → « Plus en rouge, mais le bordeaux est magnifique. Je vous envoie la photo ? »\n5 « Je paie la semaine prochaine » → « Vous payez à la livraison, en espèces ou Mobile Money. »\nUn non bien dit fait revenir le client.',
    cap='En décembre, on a envie de dire oui à tout. Mais une promesse non tenue coûte plus cher qu’un refus poli.\n\nVoici 5 situations et la phrase qui garde le client. Enregistre-les, et ajoute la tienne en commentaire : quelle demande impossible as-tu reçue cette semaine ?',
    cta='Enregistre le post', ht='#VendreEnLigne #RelationClient #Yaoundé',
    sb=dict(h='Le vendeur qui veut garder ses clients.', pb='Interne : la peur de décevoir, qui pousse à trop promettre.', g='Empathie (« on a envie de dire oui ») et autorité (des phrases qui marchent).',
            pl='5 réponses prêtes.', ca='Transition : enregistrer.', en='Échec : la promesse ratée. Réussite : le client qui revient.', tf='Du vendeur qui subit au vendeur qui cadre.'),
    obj='Enregistrements ; commentaires avec de nouvelles situations.')

add(d=1, t='13:00', p='ig', c=1, step=2, tr='Fièvre « Dunesday » (bandes-annonces d’Avengers Doomsday, sortie le 18)',
    ti='Bande-annonce : LE 24, 17 H',
    hk='Cette année encore, il revient. Le méchant de tous les vendeurs.',
    fmt='Reel 20 s (parodie de bande-annonce)',
    de='On donne un visage au méchant de l’histoire, comme StoryBrand le recommande : « Le 24, 17 h », l’heure où tout le monde veut être livré en même temps. Parodie de bande-annonce de film catastrophe : écran noir, voix grave, cartons « Cette année… », « …il revient », plans de rue saturée, téléphone qui sonne, une vendeuse qui court. Puis un plan calme : une vendeuse tend ses colis au livreur dès le 15 décembre. Carton final : « Le 24, 17 h. Pas cette année. »',
    vi='Cartons noirs à lettres blanches en Archivo, effet de lumière rouge. Plans de rue au crépuscule. Aucun visuel ni logo Marvel. Couverture : grande affiche « LE 24, 17 H » avec horloge et silhouettes.',
    tx='CETTE ANNÉE… · IL REVIENT · LE 24, 17 H · Tout le monde veut être livré. En même temps. · (plan calme) · Pas cette année.',
    cap='Tout le monde attend Doomsday au cinéma. Les vendeurs, eux, connaissent déjà le leur : le 24 décembre à 17 h 🎬\n\nCette année, on le bat avant qu’il arrive : tes commandes, on les livre dès maintenant.\n\nTague le vendeur qui a besoin de voir cette bande-annonce.',
    cta='Tague un vendeur', ht='#Dunesday #Noël2026 #Yaoundé #VendreEnLigne #FSExpress',
    br=['Plan 1 (2 s) : noir, carton « Cette année… » ; son : grondement grave.', 'Plan 2 (2 s) : rue saturée à 17 h (plan large depuis un trottoir, visages non reconnaissables), carton « …il revient ».', 'Plans 3 à 5 (8 s) : téléphone qui sonne sur une table, vendeuse qui court avec un sac, carrefour bloqué ; coupes de plus en plus rapides.', 'Plan 6 (2 s) : carton rouge « LE 24, 17 H ».', 'Plan 7 (4 s) : silence, lumière du matin : la vendeuse tend calmement ses colis au livreur FS Express. Carton « 15 décembre ».', 'Plan 8 (2 s) : carton « Pas cette année. »', 'Son : nappe cinématique libre de droits ; pas de musique de film.'],
    sb=dict(h='Le vendeur.', pb='Le méchant personnifié : « Le 24, 17 h », la cohue de dernière minute.', g='Le plan calme du 15 décembre.', pl='Implicite : confier tôt.',
            ca='Engagement : taguer.', en='Échec : affronter le 24 seul.', tf='—'),
    obj='Partages et tags ; installe le « méchant » réutilisé toute la semaine.')

add(d=1, t='19:30', p='fb', c=7, step=2, tr='Commandes de dernière minute',
    ti='Le client qui commande le 24 à 16 h : tu acceptes ?',
    hk='Commande reçue le 24 à 16 h, livraison voulue avant 18 h. Tu fais quoi ?',
    fmt='Visuel statique 1080×1350 (vote)',
    de='Un dilemme réel que tous les vendeurs vont vivre. Trois choix : A) J’accepte et je cours ; B) J’accepte mais pour le 26 ; C) Je refuse poliment. On relance les commentaires en demandant pourquoi. On ne donne pas « la bonne réponse » : on montre que le problème existe, et le post de midi a déjà donné les mots pour dire non.',
    vi='Notification de téléphone géante en relief (« Nouveau message · 24 déc. 16:02 ») qui flotte au-dessus de trois boutons de vote A, B, C, chacun avec son ombre portée. Horloge à 16 h en sticker.',
    tx='24 décembre, 16 h 02 : « Vous pouvez me livrer avant 18 h ? »\nA J’accepte et je cours\nB J’accepte, pour le 26\nC Je refuse poliment',
    cap='Le scénario arrive chaque année 😬\nLe 24, 16 h 02 : « Vous pouvez me livrer avant 18 h ? »\n\nA, B ou C ? Et surtout : pourquoi ?',
    cta='Vote A, B ou C en commentaire', ht='#Yaoundé #VendreEnLigne #Noël2026',
    sb=dict(h='Le vendeur face au dilemme.', pb='Externe : l’impossible. Interne : la culpabilité de refuser.', g='Empathie : on pose le débat sans juger.', pl='—',
            ca='Engagement : voter.', en='Échec : courir le 24.', tf='—'),
    obj='Commentaires (le format vote en a beaucoup sur Facebook).')

add(d=1, t='20:30', p='ig', c=7, step=2, tr='Stories interactives',
    ti='Ton niveau de rush',
    hk='On mesure le rush de Yaoundé. Réponds en 10 secondes.',
    fmt='Série de 4 stories (sondage, curseur, quiz, question)',
    de='Story 1 : sondage « Cette semaine, tu livres toi-même ? » Oui / Je délègue. Story 2 : curseur « Ton niveau de fatigue de décembre ». Story 3 : quiz « Le méchant des vendeurs, c’est… » (Le bouchon de la Poste / Le client « je suis à côté » / Le 24 à 17 h, bonne réponse). Story 4 : boîte à questions « Ta pire course de la semaine ? ». Les réponses de la story 4 nourrissent les confessions de vendredi et les réponses de dimanche.',
    vi='Fonds pleins bleu nuit et rouge, gros titres Archivo, photo détourée de Grâce qui dépasse sur la story 2 (photo 14), espace libre réservé aux autocollants natifs d’Instagram.',
    tx='1 Cette semaine, tu livres toi-même ?\n2 Ton niveau de fatigue de décembre\n3 Le méchant des vendeurs, c’est…\n4 Ta pire course de la semaine ?',
    cap='Sans légende (stories). Garder en « À la une » sous « Noël ».',
    cta='Répondre aux stories', ht='Aucun (stories)',
    sb=dict(h='Le vendeur.', pb='Externe et interne : la charge de décembre.', g='Empathie : on écoute.', pl='—', ca='Engagement : répondre.', en='—', tf='—'),
    obj='Taux de réponse ; récolte de vraies histoires pour vendredi et dimanche.')

# ===================================================================== MERCREDI 16 · J-9 · LE GUIDE
add(d=2, t='07:30', p='fb', c=5, step=3, tr='Coulisses du rush',
    ti='Ce qui se passe entre ton message et la porte de ton client',
    hk='Tu envoies un message. Voici les 5 étapes que tu ne vois pas.',
    fmt='Carrousel photo 6 images 1080×1350',
    de='L’autorité du guide par la transparence, sans chiffres inventés. 1) Ton message arrive et on note la commande (article, adresse, repère, montant). 2) On regroupe les courses par quartier. 3) Le livreur passe récupérer chez toi. 4) Il appelle ton client avant d’arriver. 5) Il encaisse et l’argent t’est reversé. Image 6 : « Toi, pendant ce temps : tu vends. » À faire valider par l’équipe FS Express avant publication (étapes 2 et 5 notamment).',
    vi='Photos de l’équipe détourées (photos 16, 17, 4, 5, 9), qui sortent de cadres numérotés en escalier. Une ligne pointillée rouge relie les étapes d’une image à l’autre.',
    tx='1 Ton message arrive : on note tout\n2 On regroupe par quartier\n3 Le livreur passe chez toi\n4 Il appelle ton client avant d’arriver\n5 Il encaisse, on te reverse\nToi, pendant ce temps : tu vends.',
    cap='On nous demande souvent : « Concrètement, il se passe quoi après mon message ? » 👀\n\nVoici les coulisses, étape par étape. Rien de magique : de l’organisation, et des livreurs qui connaissent Yaoundé.\n\nUne question sur une étape ? Pose-la en commentaire, l’équipe répond.',
    cta='Pose ta question en commentaire', ht='#Coulisses #LivraisonYaoundé #FSExpress',
    sb=dict(h='Le vendeur qui veut comprendre avant de confier.', pb='Interne : la peur de perdre le contrôle de sa commande.', g='Autorité : on montre le processus. Empathie : on répond aux questions.',
            pl='Le plan détaillé en 5 étapes.', ca='Engagement : poser sa question.', en='Réussite : vendre pendant que ça roule.', tf='—'),
    obj='Commentaires-questions (objections à traiter jeudi).')

add(d=2, t='08:00', p='ig', c=4, step=3, tr='Feuilleton de la semaine',
    ti='Le Noël de Grâce · Épisode 3 : La rencontre',
    hk='« L’an dernier, j’ai passé le 24 dans un taxi. Plus jamais. »',
    fmt='Carrousel 6 slides 1080×1350 (épisode 3 sur 7)',
    de='Le guide entre en scène, mais par la voix d’une autre vendeuse : Solange, qui vend des sacs à Mokolo. Elle a vécu la même chose (empathie) et a trouvé une solution (autorité par l’expérience). Grâce écrit à FS Express : on voit la conversation, la réponse commence par de l’empathie avant de parler du service. L’épisode se termine sur ses doutes (« Et si le client est absent ? Et l’argent ? »), qui annoncent la FAQ de jeudi.',
    vi='Slide 2 : Solange (photo 15, détourée) en face de Grâce, cadres qui se chevauchent. Slides 3 et 4 : grandes bulles de citation en relief. Slide 5 : conversation WhatsApp sur un téléphone incliné.',
    tx='S1 Épisode 3 sur 7 : La rencontre\nS2 Mercredi, 7 h. Grâce raconte sa journée à Solange, qui vend des sacs à Mokolo.\nS3 « L’an dernier, j’ai passé le 24 dans un taxi. Plus jamais. »\nS4 « Maintenant, j’envoie mes commandes à FS Express. Ils récupèrent, ils livrent, ils encaissent. Moi, je vends. »\nS5 Grâce : « Bonjour, je vends des tenues à Biyem-Assi. Décembre me dépasse… » FS Express : « Bonjour Grâce ! Décembre, on le connaît par cœur. Envoyez-nous vos commandes : on s’occupe de la route, vous gardez vos clientes. »\nS6 Elle hésite encore : « Et si le client est absent ? Et l’argent ? » Épisode 4 demain, 8 h 30.',
    cap='Épisode 3 : la rencontre 🤝\nParfois, la solution vient d’une autre vendeuse qui a déjà vécu la même chose.\n\nGrâce a encore deux questions. Et toi, qu’est-ce qui te fait hésiter à confier tes livraisons ? Écris-le en commentaire : on y répond demain.\n\n(Grâce et Solange sont des personnages inspirés des vendeuses que nous accompagnons.)',
    cta='Écris ta question en commentaire', ht='#LeNoëlDeGrâce #VendreEnLigne #Yaoundé #Entrepreneuse #FSExpress',
    sb=dict(h='Grâce.', pb='Interne : le doute, la peur de confier.', g='Empathie (« on le connaît par cœur ») + autorité par l’expérience d’une pair.',
            pl='Annoncé.', ca='Engagement : poser ses objections.', en='Échec évoqué : le 24 dans un taxi.', tf='—'),
    obj='Commentaires-objections ; partages entre vendeuses.')

add(d=2, t='12:30', p='fb', c=3, step=3, tr='Conseils du terrain',
    ti='Ce que nos livreurs aimeraient que tous les vendeurs sachent',
    hk='On a demandé à nos livreurs : qu’est-ce qui fait gagner le plus de temps ? Voici leurs 6 réponses.',
    fmt='Carrousel Facebook 7 images 1080×1350',
    de='Six conseils concrets venus du terrain, l’autorité du guide sans fanfaronner : 1) Un repère, pas un portail (pharmacie, école, station). 2) Un numéro qui répond. 3) Le montant exact écrit sur le colis. 4) Le colis prêt et fermé avant l’arrivée du livreur. 5) Prévenir le client qu’un livreur va l’appeler. 6) Le nom du client sur l’étiquette. Dernière image : « Un colis bien préparé arrive plus vite. »',
    vi='Livreur détouré (photos 4 et 18) qui « tient » chaque conseil sur une carte en relief ; numéros géants en contour derrière. Pictogrammes au trait en bleu.',
    tx='1 Un repère, pas un portail\n2 Un numéro qui répond\n3 Le montant exact sur le colis\n4 Le colis prêt et fermé\n5 Préviens ton client\n6 Le nom sur l’étiquette\nUn colis bien préparé arrive plus vite.',
    cap='Nos livreurs traversent Yaoundé toute la journée. On leur a demandé ce qui leur fait gagner (ou perdre) le plus de temps 🛵\n\nLe n°1 revient chez tous : « Le portail noir, ce n’est pas une adresse. »\n\nEnregistre et envoie-le à ton équipe : tes clients seront livrés plus vite.',
    cta='Enregistre et partage à ton équipe', ht='#ConseilVendeur #LivraisonYaoundé #VendreEnLigne',
    sb=dict(h='Le vendeur qui veut des livraisons sans accroc.', pb='Externe : les détails qui font perdre du temps.', g='Autorité : l’expérience du terrain.',
            pl='Étape 1 du plan bien faite.', ca='Transition : enregistrer, partager.', en='Réussite : un client livré plus vite.', tf='—'),
    obj='Enregistrements et partages.')

add(d=2, t='13:00', p='ig', c=5, step=3, tr='Format « Ding → départ » (son original)',
    ti='Ding. Et après ?',
    hk='Ding. Ton message est arrivé. Voici les 20 secondes qui suivent.',
    fmt='Reel 20 s',
    de='La version vidéo et rythmée des coulisses du matin. Notification « Ding » ; l’opératrice note la commande ; le livreur reçoit l’adresse et le repère ; casque ; départ ; récupération chez la vendeuse ; appel au client ; remise et paiement. Chaque plan dure 2 secondes, calé sur un « ding ». Fin : la vendeuse, qui n’a pas bougé, envoie déjà la commande suivante.',
    vi='Plans serrés, mains, écrans, casques ; couleurs bleu et rouge des tenues bien visibles. Texte minimal en bas.',
    tx='Ding · Commande notée · Repère reçu · Départ · Récupéré · « Je suis devant ! » · Payé · (la vendeuse) Ding.',
    cap='Ce qui se passe après ton « ding » 🔔\nToi, tu peux déjà envoyer la commande suivante.\nTu veux voir quelle autre étape en coulisses ?',
    cta='Dis-nous ce que tu veux voir en commentaire', ht='#Coulisses #Livraison #Yaoundé #FSExpress',
    br=['10 plans de 2 s, chacun commence sur un son de notification.', 'Ordre : téléphone qui sonne ; main qui note ; écran avec l’adresse et le repère ; casque attaché ; moto qui démarre (plan de dos) ; récupération du colis chez la vendeuse ; livreur moteur coupé qui appelle ; remise ; paiement ; la vendeuse qui envoie un nouveau message.', 'Son original : les « ding » + une boucle afrobeat libre de droits.', 'Sécurité : aucun téléphone en main en roulant.'],
    sb=dict(h='La vendeuse.', pb='Interne : « je ne sais pas ce qui se passe une fois le colis parti ».', g='Autorité : on montre la machine.', pl='Le plan en images.',
            ca='Engagement.', en='Réussite : elle enchaîne les ventes.', tf='—'),
    obj='Vues complètes ; partages.')

add(d=2, t='19:00', p='fb', c=2, step=3, tr='Humour de fin d’année',
    ti='Les vendeurs en décembre, en 4 états',
    hk='Le 1er décembre vs le 16 décembre. Tu en es à quel état ?',
    fmt='Visuel statique 1080×1350 (grille de 4)',
    de='Un mème en 4 cases, chacune avec une photo détourée et une étiquette : « 1er déc. : motivée » ; « 8 déc. : organisée » ; « 16 déc. : 47 onglets ouverts dans la tête » ; « 24 déc. : … ». La dernière case est un point d’interrogation : le public la complète. L’empathie du guide passe par le rire.',
    vi='4 cadres en relief légèrement tournés, chacun sur une plaque de couleur différente ; photos détourées de la vendeuse (10, 1, 14) et une case vide avec un gros « ? ». Étiquettes de date en ruban rouge.',
    tx='1er déc. : motivée · 8 déc. : organisée · 16 déc. : 47 onglets ouverts dans la tête · 24 déc. : ?',
    cap='On est le 16. On ne juge personne 😂\nComment tu remplis la dernière case, toi ?',
    cta='Complète la case du 24 en commentaire', ht='#Yaoundé #VendreEnLigne #Humour',
    sb=dict(h='Le vendeur fatigué.', pb='Interne : la fatigue qui s’installe.', g='Empathie : on rit avec, pas de.', pl='—', ca='Engagement.', en='—', tf='—'),
    obj='Commentaires et partages.')

add(d=2, t='20:30', p='ig', c=3, step=3, tr='Callback « portail noir » (semaine dernière)',
    ti='6 repères d’adresse qui marchent vraiment à Yaoundé',
    hk='« Le portail noir » n’est pas une adresse. Voici ce qui en est une.',
    fmt='Carrousel 8 slides 1080×1350',
    de='Le carrousel à enregistrer de la semaine. Couverture : le portail noir barré. Puis 6 repères qui fonctionnent, chacun avec un exemple de phrase : pharmacie, école, station-service, carrefour qui a un nom, église ou mosquée, boutique avec enseigne. Avant-dernière slide : 3 repères qui ne marchent pas (« le manguier », « derrière chez Paul », « le portail noir »). Dernière : le message type à envoyer au client pour lui demander son repère.',
    vi='Chaque repère est un petit bâtiment dessiné en 3D isométrique aux couleurs FS Express (pharmacie avec croix, école avec drapeau, station, etc.), posé sur une plaque avec ombre ; une épingle rouge flotte au-dessus. Couverture : portail noir dessiné, barré d’un trait rouge.',
    tx='S1 « Le portail noir » n’est pas une adresse\nS2 Pharmacie : « En face de la pharmacie du carrefour »\nS3 École : « Derrière l’école publique »\nS4 Station : « 50 m après la station »\nS5 Carrefour nommé : « Carrefour Biscuiterie, côté boulangerie »\nS6 Église ou mosquée : « La rue de l’église, 3e maison »\nS7 Boutique avec enseigne : « À côté de la quincaillerie »\nS8 Le message à envoyer : « Pour que le livreur vous trouve vite, quel repère près de chez vous ? Pharmacie, école, station… »',
    cap='Le portail noir, le manguier, « derrière chez Paul » : on les a tous reçus 😅\nUn bon repère fait gagner du temps à tout le monde : au livreur, au client, et à toi.\n\nEnregistre, et copie le message de la dernière slide dans tes réponses rapides.',
    cta='Enregistre le carrousel', ht='#Yaoundé #Livraison #ConseilVendeur #VendreEnLigne #FSExpress',
    sb=dict(h='Le vendeur.', pb='Externe : les adresses introuvables.', g='Autorité : la connaissance fine de la ville.', pl='Étape 1 bien faite.',
            ca='Transition : enregistrer.', en='Réussite : un client trouvé du premier coup.', tf='—'),
    obj='Enregistrements (format le plus enregistré de la semaine attendu).')

# ===================================================================== JEUDI 17 · J-8 · LE PLAN
add(d=3, t='07:00', p='fb', c=8, step=4, tr='Rush des fêtes',
    ti='Ton plan pour les 7 derniers jours avant Noël',
    hk='Il te reste une semaine. Voici le plan en 3 étapes.',
    fmt='Visuel statique 1080×1350',
    de='Le plan de processus de StoryBrand, dit simplement, centré sur la vendeuse : 1) Tu nous envoies la commande sur WhatsApp. 2) On récupère chez toi et on livre ton client. 3) On encaisse et on te reverse. Avec ce que ça change, en une ligne : tu restes là où tu gagnes de l’argent. Un des appels directs de la semaine.',
    vi='Trois cadres en escalier, chacun avec une photo détourée qui dépasse : Grâce au téléphone (10), le livreur qui récupère (6), les billets (9). Gros chiffres 1, 2, 3 en relief rouge. Bandeau bas avec le numéro WhatsApp.',
    tx='TON PLAN POUR LES 7 DERNIERS JOURS\n1 Tu nous envoies la commande sur WhatsApp\n2 On récupère et on livre ton client\n3 On encaisse et on te reverse\nToi, tu restes là où tu gagnes de l’argent.',
    cap='Plus que 7 jours avant Noël. Le meilleur moment pour vendre, le pire pour livrer soi-même.\n\nLe plan est simple :\n1. Tu nous envoies la commande sur WhatsApp.\n2. On récupère chez toi et on livre ton client.\n3. On encaisse au paiement et on te reverse.\n\nToi, tu restes à ta boutique, à ton live, avec tes clients.\n\nEnvoie ta première livraison sur WhatsApp : 6 42 35 08 74.',
    cta=WA, ht='#LivraisonYaoundé #Noël2026 #FSExpress',
    sb=dict(h='La vendeuse qui veut rester avec ses clients.', pb='Externe : le temps perdu sur la route.', g='Autorité : un service clair.', pl='Plan de processus en 3 étapes.',
            ca='Direct : WhatsApp.', en='Réussite : rester là où on gagne de l’argent.', tf='De vendeuse-livreuse à vendeuse.'),
    obj='Messages WhatsApp entrants (premières commandes).')

add(d=3, t='08:30', p='ig', c=4, step=4, tr='Feuilleton de la semaine',
    ti='Le Noël de Grâce · Épisode 4 : Le plan',
    hk='Jeudi, Grâce a livré 6 clientes. Sans quitter son salon.',
    fmt='Carrousel 6 slides 1080×1350 (épisode 4 sur 7)',
    de='Le plan vécu par l’héroïne : 8 h elle emballe et envoie la liste ; 10 h le livreur récupère les 6 colis ; pendant ce temps elle fait le live qu’elle n’avait plus le temps de faire ; fin de journée, les clientes ont payé à la livraison et le montant lui est reversé. Dernière slide : ses doutes d’hier ont leur réponse dans la FAQ de midi.',
    vi='Photos 2 (elle emballe), 6 (remise au livreur), 1 (elle filme une robe), 9 (billets), détourées, sortant de cadres. Grandes étiquettes « Étape 1/2/3 » en ruban.',
    tx='S1 Épisode 4 sur 7 : Le plan\nS2 8 h. Étape 1 : elle emballe ses 6 commandes et envoie la liste sur WhatsApp. Nom, quartier, repère, montant.\nS3 10 h. Étape 2 : le livreur récupère les 6 colis au salon. Elle n’a pas bougé.\nS4 Pendant ce temps : un live de 40 minutes. De nouvelles commandes.\nS5 Le soir. Étape 3 : les clientes ont payé à la livraison. Le montant lui est reversé.\nS6 Et ses questions d’hier ? Réponses dans notre FAQ, aujourd’hui à 12 h 30 sur Facebook. Épisode 5 demain, 8 h.',
    cap='Épisode 4 : le plan 📦\nTrois étapes. Grâce n’a rien appris de compliqué : elle a juste arrêté de faire elle-même ce qui l’empêchait de vendre.\n\nTu veux le même plan pour ta boutique ? Écris-nous sur WhatsApp : 6 42 35 08 74.\n\n(Grâce est un personnage inspiré des vendeuses que nous accompagnons.)',
    cta='Écris-nous sur WhatsApp : 6 42 35 08 74', ht='#LeNoëlDeGrâce #VendreEnLigne #Yaoundé #Entrepreneuse #FSExpress',
    sb=dict(h='Grâce.', pb='Résolu par étapes.', g='FS Express en coulisses.', pl='Plan de processus vécu.', ca='Direct : WhatsApp.', en='Réussite : un live et de nouvelles commandes.', tf='Elle redevient vendeuse.'),
    obj='Messages WhatsApp ; enregistrements.')

add(d=3, t='12:30', p='fb', c=8, step=4, tr='Objections des vendeurs (réponses aux commentaires de mercredi)',
    ti='Avant d’essayer : vos 6 questions, nos réponses',
    hk='« Et si le client n’est pas là ? » Les vraies questions que vous nous posez.',
    fmt='Carrousel Facebook 7 images 1080×1350 (réponses à faire valider)',
    de='Lever les objections, une étape que StoryBrand traite à travers le plan d’engagement : 1) Et si le client est absent ? 2) Et s’il refuse le colis ? 3) Qui encaisse, et quand je reçois mon argent ? 4) Vous livrez dans quels quartiers ? 5) Comment sont calculés les frais ? 6) Je dois avoir beaucoup de commandes pour commencer ? Les réponses DOIVENT être écrites ou validées par FS Express : elles engagent l’entreprise. Le visuel est livré en modèle, avec les questions et la place des réponses.',
    vi='Chaque image : la question dans une grosse bulle grise en relief, la réponse dans une carte blanche avec un liseré bleu, petite photo détourée d’un membre de l’équipe (19, 17) qui « répond ». Fichiers nommés -AVALIDER.',
    tx='1 Et si le client est absent ?\n2 Et s’il refuse le colis ?\n3 Qui encaisse, et quand je reçois mon argent ?\n4 Vous livrez dans quels quartiers ?\n5 Comment sont calculés les frais ?\n6 Il faut beaucoup de commandes pour commencer ?\n(réponses : à fournir par FS Express)',
    cap='Vous nous avez posé vos questions hier. Voici nos réponses, sans détour.\n[Reprendre ici les 6 réponses validées par l’équipe.]\n\nUne autre question ? Écris-la en commentaire ou sur WhatsApp : 6 42 35 08 74.',
    cta='Pose ta question sur WhatsApp : 6 42 35 08 74', ht='#LivraisonYaoundé #FSExpress #VendreEnLigne',
    sb=dict(h='Le vendeur qui hésite.', pb='Interne : la peur du risque (argent, client absent).', g='Autorité et transparence : des réponses nettes.', pl='Plan d’engagement : ce qu’on garantit.',
            ca='Direct : WhatsApp.', en='Échec évité : ne jamais essayer par peur.', tf='—'),
    obj='Messages WhatsApp ; baisse des questions répétitives en privé.')

add(d=3, t='13:00', p='ig', c=3, step=4, tr='Format tutoriel « en 30 secondes »',
    ti='Un colis prêt à partir en 30 secondes',
    hk='Le livreur arrive dans 5 minutes. Ton colis est prêt ?',
    fmt='Reel 30 s (tutoriel)',
    de='Tutoriel en accéléré sur les mains d’une vendeuse : 1) article plié dans un sachet fermé ; 2) carton ou sac solide ; 3) ruban adhésif en croix ; 4) étiquette : nom du client, quartier, repère, téléphone, montant à encaisser ; 5) colis posé près de la porte. Chronomètre à l’écran. Fin : le livreur sonne, le colis est déjà dans sa main.',
    vi='Vue de dessus sur une table claire, mains seules, chronomètre rouge en incrustation. Étiquette dessinée en gros plan à la fin.',
    tx='30 s chrono · 1 Sachet fermé · 2 Emballage solide · 3 Ruban en croix · 4 Étiquette complète · 5 Près de la porte · Prêt.',
    cap='Le livreur arrive, et toi tu cherches encore le scotch 😅\nVoici l’emballage en 30 secondes. L’étiquette (étape 4), c’est ce qui évite 90 % des appels… ou presque.\nEnregistre pour ton prochain colis.',
    cta='Enregistre le Reel', ht='#Emballage #VendreEnLigne #ConseilVendeur #Yaoundé #FSExpress',
    br=['Caméra au-dessus de la table (fixée sur un trépied à bras), lumière du jour.', '5 étapes de 5 s, accélérées ×2 au montage ; chronomètre en incrustation.', 'Gros plan final sur l’étiquette remplie (nom et numéro fictifs).', 'Dernier plan (3 s) : sonnette, la main tend le colis hors champ.', 'Son : boucle rythmée libre de droits + tic-tac.'],
    sb=dict(h='La vendeuse.', pb='Externe : le colis pas prêt qui fait perdre du temps.', g='Autorité : la bonne méthode.', pl='Étape 1 du plan.', ca='Transition : enregistrer.', en='—', tf='—'),
    obj='Enregistrements.')

add(d=3, t='19:30', p='fb', c=7, step=4, tr='Quiz de fin de journée',
    ti='Vrai ou faux : la livraison à Yaoundé',
    hk='4 affirmations. Combien tu en as justes ?',
    fmt='Carrousel Facebook 5 images 1080×1350',
    de='Un quiz qui fait réviser le plan en s’amusant. 1) « Le livreur peut encaisser pour toi » : VRAI. 2) « Le portail noir est un bon repère » : FAUX. 3) « Il faut une boutique pour utiliser un service de livraison » : FAUX, beaucoup de vendeurs vendent depuis chez eux. 4) « Plus tu commandes tard, plus tu risques de livrer après Noël » : VRAI. Image 5 : les réponses, avec la règle à retenir. Les réponses sont révélées sur la dernière image pour pousser à faire défiler.',
    vi='Chaque affirmation sur une grande carte en relief ; deux boutons « VRAI » (bleu) et « FAUX » (rouge) en 3D sous la carte. Dernière image : les 4 cartes avec leur tampon.',
    tx='1 Le livreur peut encaisser pour toi\n2 Le portail noir est un bon repère\n3 Il faut une boutique pour se faire livrer\n4 Plus tu commandes tard, plus tu risques de livrer après Noël\nRéponses : VRAI · FAUX · FAUX · VRAI',
    cap='Petit quiz du jeudi 🤓\nNote tes réponses avant de regarder la dernière image, puis dis-nous ton score sur 4.',
    cta='Écris ton score sur 4 en commentaire', ht='#Quiz #Yaoundé #VendreEnLigne',
    sb=dict(h='Le vendeur.', pb='Idées fausses qui empêchent d’essayer.', g='Autorité ludique.', pl='Révision du plan.', ca='Engagement : score.', en='—', tf='—'),
    obj='Commentaires.')

add(d=3, t='20:30', p='ig', c=8, step=5, tr='Stories interactives avec lien',
    ti='Teste ton plan anti-rush',
    hk='3 questions pour savoir si ton Noël est prêt.',
    fmt='Série de 4 stories (quiz, quiz, sondage, lien)',
    de='Story 1 : quiz « Ta date limite de commandes de Noël, tu l’as annoncée ? » Story 2 : quiz « Tes colis ont une étiquette complète ? » Story 3 : sondage « Tu livres encore toi-même ce week-end ? ». Story 4 : « Ce week-end, laisse la route à quelqu’un d’autre » avec l’autocollant lien vers WhatsApp (wa.me/237642350874). Un appel direct, placé après trois histoires de la journée.',
    vi='Fonds bleu nuit, rouge, bleu ; photo détourée de Grâce qui emballe (2) sur la story 2 ; dernière story avec Grâce au téléphone (10) et un grand espace pour l’autocollant lien.',
    tx='1 Ta date limite de Noël, tu l’as annoncée ?\n2 Tes colis ont une étiquette complète ?\n3 Ce week-end, tu livres encore toi-même ?\n4 Ce week-end, laisse la route à quelqu’un d’autre → WhatsApp 6 42 35 08 74',
    cap='Sans légende (stories). Autocollant lien : https://wa.me/237642350874',
    cta='Autocollant lien WhatsApp', ht='Aucun (stories)',
    sb=dict(h='Le vendeur.', pb='Externe : le week-end le plus chargé.', g='Le guide pose les bonnes questions.', pl='Récapitulatif.', ca='Direct : lien WhatsApp.', en='—', tf='—'),
    obj='Clics sur le lien ; réponses au sondage.')

# ===================================================================== VENDREDI 18 · J-7 · DUNESDAY, VACANCES · L'APPEL
add(d=4, t='07:30', p='fb', c=1, step=3, tr='« Dunesday » : Avengers Doomsday et Dune Partie Trois sortent aujourd’hui',
    ti='L’équipe est au complet',
    hk='Aujourd’hui, deux équipes de héros sortent au cinéma. La nôtre aussi.',
    fmt='Visuel statique 1080×1350 (affiche parodique)',
    de='Le jour de la sortie, on joue l’affiche de film d’équipe avec nos livreurs, sans rien emprunter à Marvel ni à Dune. Titre : « FS EXPRESS : L’ÉQUIPE EST AU COMPLET ». Accroche d’affiche : « Le 24 approche. Ils sont prêts. » Mention en bas façon générique : « Une production des vendeurs de Yaoundé. En circulation tous les jours. » Le vrai héros reste le vendeur, qui « produit » le film : c’est lui qui donne les missions. On termine par la question du jour : A ou D ?',
    vi='Composition d’affiche : 5 à 6 livreurs détourés (photos 4, 16, 11, 12, 18) en pyramide, de plus en plus grands vers le centre, lumière de contre-jour bleue, ciel bleu nuit avec un halo, grain de cinéma. Titre en Archivo 900 étiré, bandeau de générique en bas en Inter condensé.',
    tx='LE 24 APPROCHE. ILS SONT PRÊTS.\nFS EXPRESS : L’ÉQUIPE EST AU COMPLET\nUne production des vendeurs de Yaoundé · En circulation tous les jours',
    cap='C’est le jour de Dunesday 🎬 Avengers Doomsday et Dune Partie Trois sortent aujourd’hui.\n\nPendant que le monde choisit son film, notre équipe à nous est au complet pour la dernière semaine avant Noël. Et le réalisateur, c’est toi : tu donnes les missions, on livre.\n\nAlors, ce week-end : A (Avengers) ou D (Dune) ?',
    cta='Écris A ou D en commentaire', ht='#Dunesday #AvengersDoomsday #DunePartieTrois #Yaoundé',
    sb=dict(h='Le vendeur, « réalisateur » qui donne les missions.', pb='—', g='Autorité : une équipe prête pour le rush.', pl='Implicite.', ca='Engagement : A ou D.', en='—', tf='—'),
    obj='Portée (sujet du jour) ; commentaires.')

add(d=4, t='08:00', p='ig', c=4, step=5, tr='Feuilleton de la semaine ; vacances scolaires (vendredi 18, 15 h 30)',
    ti='Le Noël de Grâce · Épisode 5 : Le choix',
    hk='Vendredi 15 h 30, les écoles ferment. Grâce doit choisir.',
    fmt='Carrousel 6 slides 1080×1350 (épisode 5 sur 7)',
    de='L’appel à l’action vécu par l’héroïne. Les vacances de Noël commencent à 15 h 30 (calendrier scolaire officiel) : Maëlle sera à la maison, le week-end le plus chargé commence. Deux chemins : courir tout le week-end, ou confier ses livraisons. Elle fait le calcul (une heure dans un taxi, c’est une heure sans répondre à personne) et envoie le message : « À partir d’aujourd’hui, vous livrez tout. » La dernière slide retourne la question au public, avec l’appel direct.',
    vi='Slide 3 : deux chemins dessinés en perspective qui partent du même point, l’un vers un bouchon rouge, l’autre vers une maison éclairée. Slide 5 : téléphone en relief avec le message envoyé (double coche bleue).',
    tx='S1 Épisode 5 sur 7 : Le choix\nS2 Vendredi 18, 15 h 30. Les écoles ferment. Maëlle est en vacances.\nS3 Deux chemins : courir tout le week-end, ou confier ses livraisons.\nS4 Elle fait le calcul : une heure dans un taxi, c’est une heure où elle ne répond à personne.\nS5 « C’est bon. À partir d’aujourd’hui, vous livrez tout. » ✓✓\nS6 Et toi, tu prends quel chemin ce week-end ? WhatsApp 6 42 35 08 74',
    cap='Épisode 5 : le choix 🛣️\nLe week-end le plus chargé de l’année commence, et Maëlle est en vacances. Grâce a choisi.\n\nToi aussi, tu peux choisir ton chemin ce week-end. Envoie ta première livraison sur WhatsApp : 6 42 35 08 74.\n\n(Grâce est un personnage inspiré des vendeuses que nous accompagnons.)',
    cta=WA, ht='#LeNoëlDeGrâce #VendreEnLigne #Yaoundé #Entrepreneuse #FSExpress',
    sb=dict(h='Grâce.', pb='Externe : le week-end chargé. Interne : sa fille à la maison.', g='Disponible et clair.', pl='Rappelé.', ca='Direct : WhatsApp (dans l’histoire et pour le public).',
            en='Échec possible : le week-end dans les taxis.', tf='Elle choisit d’être cheffe d’entreprise.'),
    obj='Messages WhatsApp.')

add(d=4, t='12:00', p='fb', c=3, step=5, tr='Début des vacances de Noël (vendredi 18 décembre, 15 h 30)',
    ti='Vendre avec les enfants à la maison : le guide de survie',
    hk='À 15 h 30, les enfants sont en vacances. Ton business, lui, ne l’est pas.',
    fmt='Carrousel Facebook 6 images 1080×1350',
    de='Un sujet de calendrier vérifié et très concret pour les parents qui vendent : 1) Fais tes lives pendant la sieste ou après le dîner. 2) Prépare les colis le matin, avant qu’ils se lèvent. 3) Donne-leur une mission (plier les sachets, coller les étiquettes : ils adorent). 4) Bloque une heure « famille » par jour et annonce-la à tes clients. 5) Ne sors plus pour livrer : chaque sortie avec les enfants prend le double de temps. Dernière image : « Les vacances, c’est aussi pour toi. »',
    vi='Photos détourées (20 pour la famille, 2 pour l’emballage) dans des cadres, petits dessins d’enfant au crayon bleu et rouge en marge (soleil, maison), comme griffonnés sur la page : relief et chaleur.',
    tx='1 Tes lives pendant la sieste\n2 Les colis avant le réveil\n3 Une mission pour les enfants\n4 Une heure « famille » annoncée\n5 Ne sors plus pour livrer\nLes vacances, c’est aussi pour toi.',
    cap='Cet après-midi à 15 h 30, l’école est finie jusqu’au 4 janvier 🎒\nPour les parents qui vendent, voici notre guide de survie. Le n°3 fait gagner du temps ET fait plaisir aux enfants.\n\nEt chez toi, comment tu t’organises ?',
    cta='Partage ton astuce en commentaire', ht='#VacancesDeNoël #MamanEntrepreneuse #VendreEnLigne #Yaoundé',
    sb=dict(h='Le parent qui vend.', pb='Externe : les enfants à la maison. Interne : la culpabilité de ne pas être disponible.', g='Empathie : on connaît cette double vie.',
            pl='5 astuces ; la 5e renvoie au service sans le nommer.', ca='Engagement.', en='Réussite : des vacances partagées.', tf='Parent ET entrepreneur, pas l’un contre l’autre.'),
    obj='Partages et commentaires.')

add(d=4, t='13:00', p='ig', c=1, step=3, tr='« Dunesday » (sortie du jour)',
    ti='Rassemblement',
    hk='Le jour de Dunesday, notre équipe aussi se rassemble.',
    fmt='Reel 15 s',
    de='Le Reel « marche des héros » : les livreurs arrivent un par un au ralenti dans la cour, casque sous le bras, puis s’alignent face caméra ; le dernier fait un signe de tête. Texte : « Le 24 approche. L’équipe est au complet. » Fin : une vendeuse leur tend la première commande de la journée. On joue le code du film d’équipe, sans emprunter de musique ni de logo.',
    vi='Contre-plongée, ralenti 50 %, lumière de fin de matinée dans le dos des livreurs. Tenues bleu et rouge bien visibles.',
    tx='Le 24 approche. · L’équipe est au complet. · (la vendeuse) Mission n°1.',
    cap='Dunesday, version Yaoundé 🎬\nL’équipe est au complet pour la dernière semaine avant Noël. La première mission vient de toi.',
    cta='Tague le vendeur qui donne la première mission', ht='#Dunesday #Yaoundé #Livraison #Coulisses #FSExpress',
    br=['Tourner en 60 images/seconde, ralenti au montage.', 'Plans 1 à 5 (2 s chacun) : un livreur à la fois entre dans le cadre en marchant vers la caméra (contre-plongée, téléphone au niveau des genoux).', 'Plan 6 (3 s) : les 5 alignés, le chef d’équipe fait un signe de tête.', 'Plan 7 (2 s) : une vendeuse entre dans le cadre et tend un colis : texte « Mission n°1 ».', 'Son : nappe épique libre de droits, montée sur le plan 6.'],
    sb=dict(h='La vendeuse qui donne la mission.', pb='—', g='Autorité : une équipe soudée et prête.', pl='—', ca='Engagement : taguer.', en='—', tf='—'),
    obj='Vues, partages.')

add(d=4, t='18:30', p='fb', c=7, step=6, tr='Série « Vendredi confessions, dimanche réponses »',
    ti='Vendredi confessions : ta pire erreur de livraison de l’année',
    hk='On a tous une histoire de livraison qu’on n’a jamais racontée. C’est le moment.',
    fmt='Visuel statique 1080×1350',
    de='La série continue. On invite à raconter sa pire erreur de livraison de 2026 (anonymat garanti si la personne écrit en privé). On montre l’exemple avec une confession de l’équipe, vraie et légère, à faire fournir par FS Express (sinon, l’exemple fictif proposé, présenté comme tel). Les meilleures histoires reçoivent une réponse dimanche.',
    vi='Grande boîte aux lettres en relief, fente lumineuse, enveloppes qui y tombent avec leur ombre ; sticker « Anonymat garanti ».',
    tx='VENDREDI CONFESSIONS\nTa pire erreur de livraison de 2026 ?\nAnonymat garanti en message privé',
    cap='Vendredi confessions 🤫\nOn commence : un jour, un de nos livreurs a sonné 10 minutes chez le voisin… qui avait le même portail noir. [Remplacer par une vraie anecdote de l’équipe si possible.]\n\nÀ toi : ta pire erreur de livraison de l’année ? En commentaire, ou en privé si tu veux rester anonyme. On répond aux meilleures dimanche.',
    cta='Confesse-toi en commentaire ou en privé', ht='#VendrediConfessions #Yaoundé #VendreEnLigne',
    sb=dict(h='Le vendeur.', pb='Les erreurs vécues.', g='Empathie : on se confesse aussi.', pl='—', ca='Engagement.', en='Échec raconté avec humour.', tf='—'),
    obj='Commentaires et messages privés.')

add(d=4, t='20:30', p='ig', c=1, step=6, tr='« Dunesday » ; confessions',
    ti='A ou D ? et ta confession',
    hk='Ce soir, tu vas voir quel film ? Et ta confession de l’année ?',
    fmt='Série de 3 stories (sondage, question, curseur)',
    de='Story 1 : sondage « Ce week-end : Doomsday ou Dune ? » (et un troisième choix humoristique dans la légende : « Mes livraisons »). Story 2 : boîte à questions « Ta pire erreur de livraison de 2026 ? (anonyme) ». Story 3 : curseur « Ton niveau de préparation pour le 24 ».',
    vi='Story 1 : deux affiches dessinées (ciel rouge à météores, désert de dunes) reprises de la semaine dernière, en relief. Stories 2 et 3 : fonds pleins avec photo détourée.',
    tx='1 Ce week-end : Doomsday ou Dune ?\n2 Ta pire erreur de livraison de 2026 ? (anonyme)\n3 Ton niveau de préparation pour le 24',
    cap='Sans légende (stories).',
    cta='Répondre aux stories', ht='Aucun (stories)',
    sb=dict(h='Le vendeur.', pb='—', g='Empathie.', pl='—', ca='Engagement.', en='—', tf='—'),
    obj='Réponses (matière pour dimanche).')

# ===================================================================== SAMEDI 19 · J-6 · L'ÉCHEC ÉVITÉ
add(d=5, t='08:00', p='fb', c=4, step=6, tr='Le samedi le plus chargé avant Noël',
    ti='Deux vendeuses, un samedi',
    hk='Même stock. Même nombre de clientes. Deux samedis complètement différents.',
    fmt='Texte long + visuel 1080×1350 en deux colonnes',
    de='Récit en miroir, l’enjeu de StoryBrand rendu visible : Aïcha et Brenda vendent les mêmes chaussures, à Ngoa-Ekellé. Aïcha livre elle-même : à 10 h elle est bloquée, à 13 h une cliente annule, à 17 h sa batterie lâche, à 21 h elle compte ses pertes. Brenda a confié ses livraisons : à 10 h ses colis partent, à 13 h elle reçoit en boutique, à 17 h elle fait un live, à 21 h elle prépare lundi. Chute : « La différence n’était pas le talent. C’était la route. » Présenté comme une histoire inspirée de situations réelles.',
    vi='Visuel coupé en deux verticalement : à gauche (Aïcha) cadres penchés, couleurs plus sombres, horloges rouges ; à droite (Brenda) cadres droits, lumineux, horloges bleues. Photos détourées : 14 à gauche, 10 à droite. Les heures en relief au centre, comme une colonne vertébrale.',
    tx='AÏCHA · BRENDA\n10 h Bloquée à Mvog-Mbi · 10 h Ses colis partent\n13 h Une cliente annule · 13 h Elle reçoit en boutique\n17 h Batterie à 3 % · 17 h Live : nouvelles commandes\n21 h Elle compte ses pertes · 21 h Elle prépare lundi\nLa différence n’était pas le talent. C’était la route.',
    cap='Aïcha et Brenda vendent les mêmes chaussures, au même endroit, aux mêmes clientes.\n\nSamedi 19 décembre.\n10 h. Aïcha est bloquée à Mvog-Mbi avec trois paires dans son sac. Les colis de Brenda viennent de partir avec un livreur.\n13 h. Une cliente d’Aïcha annule : elle voulait ses chaussures pour un mariage à 14 h. Brenda reçoit deux clientes en boutique.\n17 h. Le téléphone d’Aïcha est à 3 %. Brenda lance un live.\n21 h. Aïcha fait ses comptes et ne comprend pas. Brenda prépare ses commandes de lundi.\n\nLa différence n’était pas le talent. C’était la route.\n\n(Histoire inspirée de ce que vivent beaucoup de vendeuses à Yaoundé.)\n\nTu es plutôt Aïcha ou Brenda ce samedi ?',
    cta='Dis « Aïcha » ou « Brenda » en commentaire', ht='#VendreEnLigne #Yaoundé #Entrepreneuse',
    sb=dict(h='Deux vendeuses, deux choix.', pb='Externe : la route. Interne : ne pas comprendre pourquoi on perd.', g='Implicite (le livreur de Brenda).', pl='Implicite.',
            ca='Engagement : se situer.', en='Échec (Aïcha) et réussite (Brenda) côte à côte.', tf='La prise de conscience : le problème, c’est la route, pas soi.'),
    obj='Commentaires ; partages entre vendeuses.')

add(d=5, t='09:00', p='ig', c=4, step=6, tr='Feuilleton de la semaine',
    ti='Le Noël de Grâce · Épisode 6 : Le samedi qui n’a pas eu lieu',
    hk='Voici le samedi que Grâce aurait pu vivre. Et celui qu’elle a vécu.',
    fmt='Carrousel 6 slides 1080×1350 (épisode 6 sur 7)',
    de='L’échec évité, étape de StoryBrand souvent oubliée. Les slides 2 et 3 opposent le samedi qu’elle aurait vécu (bloquée à Mvog-Mbi, la robe de mariage livrée trop tard, batterie à 3 %, Maëlle endormie à son retour) et celui qu’elle a vécu (8 colis partis du salon, essayages au salon, un live, l’histoire du soir avec Maëlle). Puis la phrase qui résume : « Pas plus de travail. Moins de route. » Et une citation de Grâce, qui retourne l’idée d’économie.',
    vi='Slide 2 en tons bleu nuit, photo désaturée et cadre penché, ruban « CE QUI AURAIT PU ARRIVER ». Slide 3 lumineuse, cadre droit, ruban « CE QUI S’EST PASSÉ ». Horloges en relief à chaque ligne.',
    tx='S1 Épisode 6 sur 7 : Le samedi qui n’a pas eu lieu\nS2 Ce qui aurait pu arriver : 10 h bloquée à Mvog-Mbi · 13 h la robe du mariage arrive trop tard · 17 h batterie à 3 % · 21 h Maëlle dort déjà\nS3 Ce qui s’est passé : 10 h 8 colis partent du salon · 13 h essayages au salon · 17 h un live · 21 h l’histoire du soir avec Maëlle\nS4 La différence ? Pas plus de travail. Moins de route.\nS5 « Je croyais que livrer moi-même, c’était économiser. En fait, ça me coûtait mes meilleures ventes. »\nS6 Demain, dernier épisode : le 24 de Grâce. Enregistre la série pour la relire.',
    cap='Épisode 6 : le samedi qui n’a pas eu lieu 🌙\nLe plus beau, dans cette histoire, c’est ce qui n’est pas arrivé.\n\nDemain, 10 h : le dernier épisode. Enregistre la série pour la relire (ou l’envoyer à une vendeuse qui court encore).\n\n(Grâce est un personnage inspiré des vendeuses que nous accompagnons.)',
    cta='Enregistre la série', ht='#LeNoëlDeGrâce #VendreEnLigne #Yaoundé #Entrepreneuse #FSExpress',
    sb=dict(h='Grâce.', pb='Montré par son absence.', g='En arrière-plan.', pl='Vécu.', ca='Transition : enregistrer, partager.', en='Échec évité, montré en contraste.', tf='Elle a compris où était sa valeur.'),
    obj='Enregistrements et partages.')

add(d=5, t='13:00', p='fb', c=3, step=6, tr='Fidélisation de fin d’année',
    ti='4 erreurs qui font perdre un client à Noël (et comment les éviter)',
    hk='Tu peux perdre un client pour toujours en une seule livraison de Noël.',
    fmt='Carrousel Facebook 6 images 1080×1350',
    de='Le prix de l’échec, version conseils. 1) Promettre une heure qu’on ne tiendra pas. 2) Ne pas prévenir quand il y a un retard. 3) Un colis abîmé ou mal fermé. 4) Disparaître après la vente (pas de merci, pas de suivi). Pour chaque erreur, la parade en une phrase. Dernière image : le message de remerciement à envoyer après chaque livraison, prêt à copier.',
    vi='Chaque erreur sur une carte rouge légèrement froissée en relief, la parade sur une carte bleue posée par-dessus, de travers, comme un pansement. Icônes au trait.',
    tx='1 Promettre une heure impossible → Donne un créneau, pas une heure\n2 Se taire en cas de retard → Préviens avant que le client appelle\n3 Un colis mal fermé → Sachet fermé + emballage solide\n4 Disparaître après la vente → Le message de merci\n« Merci pour votre confiance ! Votre colis est bien arrivé ? Une photo de vous avec nous ferait notre bonheur. »',
    cap='Une livraison ratée à Noël, le client s’en souvient en janvier, en mars, et l’année d’après.\n\nLes 4 erreurs qu’on voit le plus, et la parade pour chacune. La 4e est gratuite et fait revenir les clients : le message de merci (à copier sur la dernière image).\n\nEnregistre pour ton rush.',
    cta='Enregistre le post', ht='#RelationClient #VendreEnLigne #Yaoundé',
    sb=dict(h='Le vendeur qui veut des clients fidèles.', pb='Externe et interne : la peur du client perdu.', g='Autorité : ce qu’on voit sur le terrain.', pl='4 parades.',
            ca='Transition : enregistrer.', en='Échec : le client perdu pour toujours.', tf='Du vendeur qui vend à celui qui fidélise.'),
    obj='Enregistrements.')

add(d=5, t='13:30', p='ig', c=5, step=6, tr='Format « Time-lapse d’une journée » (son original)',
    ti='Le samedi le plus chargé de l’année, en 20 secondes',
    hk='7 h → 21 h. Le samedi avant Noël, vu de l’intérieur.',
    fmt='Reel 20 s',
    de='Une journée de rush en accéléré, plan fixe sur la base FS Express ou sur le trottoir d’une vendeuse partenaire : départs, retours, colis, lumière qui tourne du matin au soir. Une horloge en incrustation file de 7 h à 21 h. Dernier plan : la vendeuse ferme sa boutique en souriant, son téléphone affiche « Tous vos colis ont été livrés ». À vérifier : ce message est un texte ajouté au montage, pas une fonction de l’application.',
    vi='Time-lapse fixe (une photo toutes les 10 s pendant la journée, ou accélération ×60), horloge ronde FS Express en incrustation, compteur d’heure.',
    tx='7 h → 21 h · Samedi 19 décembre · Tous vos colis ont été livrés.',
    cap='Le samedi le plus chargé de l’année, en 20 secondes ⏱️\nMerci à tous les vendeurs qui nous ont confié leurs colis aujourd’hui. Vous avez vendu, on a roulé.',
    cta='Partage en story', ht='#Coulisses #Yaoundé #Noël2026 #Livraison #FSExpress',
    br=['Téléphone sur trépied, mode time-lapse, de 7 h à 21 h, branché sur secteur.', 'Cadre fixe qui voit les allers et retours (cour de la base ou devant une boutique partenaire, avec accord).', 'Montage : 18 s de time-lapse + 2 s finales en vitesse normale sur la vendeuse qui ferme.', 'Incrustation : horloge qui tourne en haut à droite.', 'Son original : ambiance de rue accélérée + boucle libre de droits.'],
    sb=dict(h='Les vendeurs qui ont confié leurs colis.', pb='—', g='Autorité : la preuve par le travail.', pl='Vécu.', ca='Transition : partager.', en='Réussite collective.', tf='—'),
    obj='Vues ; partages en story.')

add(d=5, t='19:30', p='fb', c=2, step=6, tr='Humour de rush',
    ti='Ton stock le 1er décembre / ton stock le 19 décembre',
    hk='Ton stock le 1er décembre. Ton stock aujourd’hui.',
    fmt='Visuel statique 1080×1350 (avant / après)',
    de='Un mème simple qui célèbre les ventes : à gauche une étagère pleine, à droite une étagère vide avec un seul article triste. La morale, dans la légende : vendre, c’est bien ; livrer tout ce qui a été vendu, c’est mieux. Question : « Il te reste quoi en stock ? »',
    vi='Deux étagères dessinées en 3D (perspective isométrique) : l’une pleine de cartons et de sacs aux couleurs FS Express, l’autre vide avec un seul carton qui penche. Étiquettes de date en ruban.',
    tx='1er décembre · 19 décembre',
    cap='Le plus beau problème de décembre 😂\nIl te reste quoi en stock ? Dis-le en commentaire, quelqu’un cherche peut-être exactement ça.',
    cta='Dis ce qu’il te reste en stock', ht='#Yaoundé #VendreEnLigne #Humour',
    sb=dict(h='Le vendeur qui a bien vendu.', pb='—', g='Empathie.', pl='—', ca='Engagement : commentaire utile (le public peut acheter).', en='Réussite : un stock qui part.', tf='—'),
    obj='Commentaires ; le post devient une petite vitrine pour les vendeurs.')

add(d=5, t='20:30', p='ig', c=3, step=5, tr='Aimant à prospects : Kit Noël du vendeur (PDF gratuit)',
    ti='Le Kit Noël du vendeur',
    hk='Tout ce qu’il te faut pour finir décembre, en un seul fichier gratuit.',
    fmt='Carrousel 6 slides 1080×1350',
    de='L’appel de transition de StoryBrand : un document gratuit et utile qui fait entrer le vendeur dans la conversation WhatsApp, même s’il n’est pas prêt à commander. Le carrousel montre le contenu du Kit (fourni avec ce plan) : le calendrier des derniers jours, 5 messages clients prêts à copier, la checklist du colis parfait, la fiche des repères d’adresse, la règle de la date limite. Dernière slide : « Écris KIT sur WhatsApp au 6 42 35 08 74. »',
    vi='Le PDF du Kit représenté en objet 3D : pages qui s’ouvrent en éventail avec ombre, une page différente mise en avant sur chaque slide.',
    tx='S1 Le Kit Noël du vendeur · gratuit\nS2 Le calendrier des derniers jours\nS3 5 messages clients prêts à copier\nS4 La checklist du colis parfait\nS5 Les repères d’adresse qui marchent\nS6 Écris KIT sur WhatsApp : 6 42 35 08 74',
    cap='On a tout mis dans un seul fichier 🎁\nLe calendrier des derniers jours, 5 messages prêts à copier pour tes clients, la checklist du colis parfait et les repères d’adresse qui marchent.\n\nC’est gratuit : écris KIT sur WhatsApp au 6 42 35 08 74 et on te l’envoie.',
    cta='Écris KIT sur WhatsApp : 6 42 35 08 74', ht='#VendreEnLigne #Noël2026 #Yaoundé #ConseilVendeur #FSExpress',
    sb=dict(h='Le vendeur pas encore prêt à commander.', pb='Externe : s’organiser pour la fin de mois.', g='Autorité et générosité : on donne avant de demander.', pl='Le Kit est le plan.',
            ca='Transition : KIT sur WhatsApp.', en='—', tf='—'),
    obj='Nombre de « KIT » reçus (prospects).')

# ===================================================================== DIMANCHE 20 · J-5 · LA RÉUSSITE ET LA TRANSFORMATION
add(d=6, t='09:00', p='fb', c=6, step=7, tr='Série « Vendredi confessions, dimanche réponses »',
    ti='Dimanche réponses',
    hk='Vous vous êtes confessés vendredi. On vous répond.',
    fmt='Carrousel Facebook 5 images 1080×1350 (modèle à compléter)',
    de='On reprend 3 ou 4 vraies confessions reçues vendredi (avec accord, anonymisées) et on y répond avec humour et un conseil utile. C’est la preuve qu’on écoute, et la boucle de la série se ferme. Modèle livré : la mise en page est prête, les textes sont à remplacer par les vraies confessions.',
    vi='Bulles de confession blanches (en italique) et bulles de réponse bleues, posées en relief sur un téléphone incliné ; enveloppe ouverte sur la couverture.',
    tx='DIMANCHE RÉPONSES\n(3 ou 4 confessions réelles et nos réponses)',
    cap='Vous avez été nombreux à vous confesser vendredi 🙏\nVoici nos réponses aux histoires qui nous ont le plus fait rire (ou pleurer). Merci pour votre confiance.\n\nLa tienne n’y est pas ? Elle sera peut-être dans la prochaine édition.',
    cta='Réagis à ta confession préférée', ht='#DimancheRéponses #Yaoundé #VendreEnLigne',
    sb=dict(h='Les vendeurs qui se sont confiés.', pb='—', g='Empathie : on répond à chacun.', pl='Conseils.', ca='Engagement.', en='—', tf='—'),
    obj='Commentaires ; fidélité à la série.')

add(d=6, t='10:00', p='ig', c=4, step=7, tr='Feuilleton de la semaine (final)',
    ti='Le Noël de Grâce · Épisode 7 : Le 24 au soir',
    hk='Le 24 à 18 h, Grâce a fermé sa boutique. Et elle a tenu sa promesse.',
    fmt='Carrousel 6 slides 1080×1350 (épisode 7 sur 7)',
    de='La réussite et la transformation d’identité, la fin de toute histoire StoryBrand. Le 24, 18 h : les dernières tenues sont livrées, la boutique ferme. Maëlle ouvre son cadeau, Grâce est là. « Avant : vendeuse ET livreuse. Après : cheffe d’entreprise. » Puis la phrase qui résume la série : « Elle n’a pas vendu plus en courant plus. Elle a vendu plus parce qu’elle a arrêté de courir. » Dernière slide : l’appel direct, et la mention du personnage.',
    vi='Photo 20 (famille, cadeau) détourée qui sort largement de son cadre, sur fond bleu nuit étoilé de petites lumières de guirlande dessinées. Slide 4 : deux badges en relief « AVANT / APRÈS ».',
    tx='S1 Épisode 7 sur 7 : Le 24 au soir\nS2 24 décembre, 18 h. Les dernières tenues sont livrées. La boutique ferme.\nS3 Maëlle ouvre son cadeau. Grâce est là.\nS4 Avant : vendeuse ET livreuse. Après : cheffe d’entreprise.\nS5 Elle n’a pas vendu plus en courant plus. Elle a vendu plus parce qu’elle a arrêté de courir.\nS6 Ton histoire peut finir comme ça. WhatsApp 6 42 35 08 74',
    cap='Épisode 7 : le 24 au soir 🎄\nGrâce avait fait un vœu lundi. Elle l’a tenu.\n\nIl reste 4 jours avant Noël. Ton histoire peut finir comme la sienne : envoie ta première livraison sur WhatsApp au 6 42 35 08 74.\n\nMerci d’avoir suivi Grâce toute la semaine. On refait une série en janvier ? Dis-nous en commentaire.\n\n(Grâce est un personnage inspiré des vendeuses que nous accompagnons.)',
    cta=WA, ht='#LeNoëlDeGrâce #VendreEnLigne #Yaoundé #Entrepreneuse #FSExpress',
    sb=dict(h='Grâce.', pb='Résolu.', g='Discret, en arrière-plan.', pl='Accompli.', ca='Direct : WhatsApp.', en='Réussite : la promesse tenue.', tf='De vendeuse-livreuse à cheffe d’entreprise.'),
    obj='Messages WhatsApp ; enregistrements ; demandes d’une nouvelle série.')

add(d=6, t='13:00', p='fb', c=6, step=7, tr='Fin d’année, gratitude',
    ti='Lettre aux vendeurs de Yaoundé',
    hk='Cette année, vous nous avez confié vos colis. Vous nous avez surtout appris des choses.',
    fmt='Visuel statique 1080×1350 (lettre) + texte long',
    de='Le guide parle avec humilité, au moment où l’on fait les bilans. Une lettre signée « L’équipe FS Express » qui dit ce que les vendeurs ont appris à l’équipe cette année : que le portail noir n’est pas une adresse, qu’un client prévenu est un client patient, qu’une vendeuse qui reste à sa boutique vend plus, que décembre ne s’improvise pas. On termine par un merci, sans rien vendre. Le texte est à relire par le fondateur pour qu’il soit dans sa voix.',
    vi='Feuille de papier en relief, légèrement inclinée, avec son ombre, posée sur un fond bleu ; écriture en Archivo et Inter ; un petit colis et une enveloppe posés sur le coin ; tampon « Yaoundé, 20 décembre 2026 ».',
    tx='LETTRE AUX VENDEURS DE YAOUNDÉ\nCette année, vous nous avez appris que :\n· le portail noir n’est pas une adresse\n· un client prévenu est un client patient\n· une vendeuse qui reste à sa boutique vend plus\n· décembre ne s’improvise pas\nMerci. L’équipe FS Express',
    cap='Chers vendeurs, chères vendeuses de Yaoundé,\n\nCette année, vous nous avez confié vos colis, vos clients, et un peu de votre réputation. On ne le prend pas à la légère.\n\nVous nous avez aussi appris beaucoup de choses. Que le portail noir n’est pas une adresse. Qu’un client prévenu est un client patient. Qu’une vendeuse qui reste à sa boutique vend plus. Et que décembre ne s’improvise pas.\n\nAlors merci. Pour votre confiance, pour vos messages, pour vos fous rires en commentaire.\n\nIl reste 4 jours avant Noël. On est là.\n\nL’équipe FS Express',
    cta='Réponds à la lettre en commentaire', ht='#Merci #Yaoundé #FSExpress',
    sb=dict(h='Les vendeurs.', pb='—', g='Empathie et humilité : le guide qui a appris du héros.', pl='—', ca='Engagement.', en='Réussite collective de l’année.', tf='—'),
    obj='Réactions et commentaires ; image de marque.')

add(d=6, t='13:30', p='ig', c=5, step=7, tr='Format face caméra « un mot chacun »',
    ti='5 jours avant Noël : le mot de l’équipe',
    hk='Nos livreurs ont un message pour toi avant Noël.',
    fmt='Reel 25 s',
    de='Chaque livreur, casque à la main, dit une phrase courte à la caméra, en enchaînement rapide : « Prépare tes colis la veille. » ; « Donne-nous un repère, pas un portail. » ; « Ton client sera appelé avant qu’on arrive. » ; « Reste à ta boutique, on s’occupe de la route. » ; « Joyeux Noël ! ». Le dernier plan les montre ensemble. Le guide se montre humain et proche, ce qui crée la confiance.',
    vi='Même cadrage poitrine pour tous, même fond (mur de la base ou rue), lumière naturelle. Sous-titres complets en bas.',
    tx='Sous-titres des 5 phrases · Joyeux Noël, les vendeurs de Yaoundé.',
    cap='Cinq jours avant Noël, l’équipe avait quelque chose à te dire 💙\nLequel de ces conseils tu appliques déjà ?',
    cta='Dis-nous lequel en commentaire', ht='#Coulisses #Noël2026 #Yaoundé #Livraison #FSExpress',
    br=['5 livreurs, une phrase chacun (moins de 4 s), dite naturellement, pas récitée.', 'Même cadrage et même hauteur de caméra pour un montage fluide ; coupe franche sur chaque phrase.', 'Dernier plan (4 s) : les 5 ensemble, « Joyeux Noël ! » en chœur.', 'Son : voix + boucle douce libre de droits. Sous-titres obligatoires.'],
    sb=dict(h='Le vendeur.', pb='—', g='Empathie et autorité : des conseils dits par ceux qui roulent.', pl='Rappel du plan.', ca='Engagement.', en='—', tf='—'),
    obj='Vues ; commentaires.')

add(d=6, t='19:00', p='fb', c=8, step=4, tr='Derniers jours avant Noël (21 au 24 décembre)',
    ti='Ta checklist du 21 au 24',
    hk='4 jours, 4 tâches. Et un Noël au calme.',
    fmt='Visuel statique 1080×1350',
    de='Le plan d’action des 4 derniers jours, un jour par case : lundi 21, confirmer toutes les commandes en cours ; mardi 22, dernier jour pour envoyer les colis à livrer ; mercredi 23, relancer les retardataires et clore les commandes ; jeudi 24, fermer à l’heure et fêter. Les dates « dernier jour » sont des conseils pour le vendeur : à aligner avec les vraies limites de FS Express avant publication. Appel direct pour envoyer les livraisons dès lundi.',
    vi='4 grandes cases de calendrier en relief, arrachables, empilées avec un léger décalage, chacune avec sa case à cocher dessinée ; la case du 24 en rouge avec un petit paquet cadeau.',
    tx='TA CHECKLIST DU 21 AU 24\nLun 21 : confirme toutes tes commandes\nMar 22 : envoie tes derniers colis\nMer 23 : relance et clôture\nJeu 24 : ferme à l’heure. Fête.',
    cap='La dernière ligne droite commence demain 🏁\n\nLundi 21 : confirme toutes tes commandes en cours.\nMardi 22 : envoie tes derniers colis à livrer.\nMercredi 23 : relance les retardataires et clôture.\nJeudi 24 : ferme à l’heure. Et fête.\n\nTes livraisons de lundi, envoie-les dès ce soir : 6 42 35 08 74 sur WhatsApp.',
    cta=WA, ht='#Noël2026 #LivraisonYaoundé #FSExpress',
    sb=dict(h='Le vendeur qui veut finir proprement.', pb='Externe : les derniers jours.', g='Autorité : un calendrier clair.', pl='Plan en 4 jours.', ca='Direct : WhatsApp.', en='Réussite : fermer à l’heure le 24.', tf='—'),
    obj='Messages WhatsApp dimanche soir et lundi matin.')

add(d=6, t='20:30', p='ig', c=4, step=7, tr='Émotion de Noël',
    ti='Derrière chaque colis, il y a un Noël',
    hk='Ce n’est pas un colis. C’est la robe du réveillon, le cadeau de Maëlle, le gâteau de mamie.',
    fmt='Reel 20 s',
    de='Le Reel émotion de fin de semaine. Gros plans de colis qui passent de main en main, puis on révèle ce qu’il y a dedans et pour qui : la robe du réveillon, le jouet d’un enfant, le gâteau d’une grand-mère, le parfum d’un mari. Chaque fois, le visage de la personne qui reçoit (avec accord). Fin : « Derrière chaque colis, il y a un Noël. Merci de nous confier les vôtres. »',
    vi='Lumière chaude de fin de journée, plans serrés de mains et de sourires, guirlandes floues en arrière-plan. Couleurs FS Express dans les tenues.',
    tx='Ce n’est pas un colis. · C’est la robe du réveillon. · C’est le premier jouet de Noël. · C’est le gâteau de mamie. · Derrière chaque colis, il y a un Noël.',
    cap='Depuis le début de décembre, on transporte bien plus que des colis 🎁\nMerci de nous confier vos Noëls.\n\nQu’est-ce que tu attends, toi, sous le sapin ?',
    cta='Dis-nous ce que tu attends sous le sapin', ht='#Noël2026 #Yaoundé #Livraison #FSExpress',
    br=['4 mini-scènes de 4 s : colis remis → ouverture → visage qui s’illumine.', 'Toujours avec l’accord des personnes filmées ; enfants seulement avec l’accord des parents.', 'Textes simples en bas, en blanc, sur bandeau bleu nuit (jamais sur les visages).', 'Son : piano ou guitare douce libre de droits.'],
    sb=dict(h='Les clients des vendeurs, et les vendeurs eux-mêmes.', pb='—', g='Empathie : on comprend ce qu’on transporte.', pl='—', ca='Engagement.', en='Réussite : des Noëls livrés.', tf='Le vendeur se voit comme celui qui rend Noël possible.'),
    obj='Partages ; image de marque.')

DAYS = ['Lundi 14', 'Mardi 15', 'Mercredi 16', 'Jeudi 17', 'Vendredi 18', 'Samedi 19', 'Dimanche 20']

if __name__ == '__main__':
    assert len(P) == 42, len(P)
    for d in range(7):
        for pf in ('fb', 'ig'):
            n = sum(1 for x in P if x['d'] == d and x['p'] == pf)
            assert n == 3, (d, pf, n)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'planning.json')
    json.dump(P, open(out, 'w'), ensure_ascii=False, indent=1)
    print(len(P), 'fiches ->', out)
