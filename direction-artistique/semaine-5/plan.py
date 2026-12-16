# Content planning FS Express, semaine du lundi 21 au dimanche 27 décembre 2026 (TikTok, Instagram, Facebook).
# Source unique : python3 plan.py écrit planning.json, lu par build.py (page) et suivi.py (tableau de suivi).
# Chaque contenu = une idée-mère déclinée par plateforme (on tourne une fois, on publie partout en adaptant).
import json, os

WA = '687 53 53 73'

# Piliers et répartition demandée (sur les 20 contenus de la semaine)
PILIERS = {
    'edu': dict(nom='Éducation et conseil', part=30, couleur='#1690C1',
                role='Apprendre quelque chose d’utile au vendeur (ou à son client) en moins d’une minute. C’est ce qui fait enregistrer et partager.'),
    'exp': dict(nom='Expertise et réalisations', part=25, couleur='#0A3D57',
                role='Montrer comment on travaille vraiment : préparation, méthode, terrain. On prouve le savoir-faire au lieu de le promettre.'),
    'hum': dict(nom='Humain', part=20, couleur='#93241E',
                role='Les visages, les prénoms, les valeurs. Les livreurs et l’équipe portent la marque : c’est l’âme de la page.'),
    'pre': dict(nom='Preuve sociale', part=15, couleur='#2a7fb0',
                role='Ce sont les clients qui parlent : témoignages, messages reçus, commerçants mis en avant. Rassure et donne envie d’essayer.'),
    'pro': dict(nom='Promotion', part=10, couleur='#6E1A15',
                role='L’offre, clairement, avec un seul appel à l’action : WhatsApp ' + WA + '. Rare, donc écoutée.'),
}

ETAPES = ['Découverte', 'Intérêt', 'Confiance', 'Conversion', 'Fidélisation', 'Recommandation']

PLATEFORMES = {
    'tt': dict(nom='TikTok', but='Visibilité : toucher le plus grand nombre, puis resserrer vers nos cibles.',
               formats='Vidéos courtes verticales (15 à 45 s) : storytelling, tutoriels, coulisses, tendances du moment.',
               regle='Accroche dans les 2 premières secondes, visage humain, sous-titres, son tendance quand il colle. Pas d’affiche.',
               kpi='Vues, taux de visionnage complet, partages, nouveaux abonnés.'),
    'ig': dict(nom='Instagram', but='Visibilité et image de marque, communauté de proximité.',
               formats='Reels (la vidéo TikTok, sans filigrane), carrousels éducatifs, portraits, stories tous les jours.',
               regle='Feed soigné et cohérent avec la DA ; les carrousels apprennent, les Reels font découvrir, les stories font passer à l’action.',
               kpi='Enregistrements, partages, portée des Reels, réponses aux stories, clics WhatsApp.'),
    'fb': dict(nom='Facebook', but='Communauté de proximité, vente et activité locale à Yaoundé.',
               formats='Vidéos natives, carrousels, photos réelles avec légende longue, témoignages, posts qui lancent la discussion.',
               regle='Ton local et chaleureux, une question en fin de légende, réponse à chaque commentaire, l’offre clairement dite.',
               kpi='Commentaires, partages, messages et appels WhatsApp.'),
}

QUI = {
    'moi': 'Visuel généré par Claude (charte FS)',
    'toi': 'Tourné ou photographié par l’équipe',
    'mix': 'Photo ou vidéo de l’équipe, mise en page par Claude',
}

JOURS = [
    dict(n='Lundi 21', fil='Le rush commence', idee='On ouvre la semaine la plus chargée de l’année en montrant qu’on est prêts, et on donne aux vendeurs les réflexes pour la traverser.'),
    dict(n='Mardi 22', fil='Ce que le terrain nous apprend', idee='Les livreurs prennent la parole : ce qu’ils savent de Yaoundé, ce qui fait une livraison réussie, et une vendeuse qui raconte.'),
    dict(n='Mercredi 23', fil='Le jour le plus chargé', idee='On montre la journée en vrai, on parle aux restaurateurs, et on ouvre la porte aux futurs livreurs.'),
    dict(n='Jeudi 24', fil='La dernière tournée', idee='La veille de Noël : l’émotion de la dernière course, les dernières questions à poser au client, le dernier appel à l’action de l’année.'),
    dict(n='Vendredi 25', fil='Merci', idee='Noël : on ne vend rien. On remercie, avec les visages de l’équipe et les mots des clients.'),
    dict(n='Samedi 26', fil='Ce que cette semaine nous a appris', idee='Le bilan honnête : les erreurs vues sur le terrain, la semaine en vrais chiffres, un commerçant mis à l’honneur.'),
    dict(n='Dimanche 27', fil='Préparer janvier', idee='On aide les vendeurs à transformer les clients de Noël en clients de janvier.'),
]

C = []


def add(**k):
    C.append(k)


# ============================================================ LUNDI 21 · LE RUSH COMMENCE
add(id='LU-1', d=0, pil='exp', et='Découverte', cible='Large (vendeurs, clients, futurs livreurs)', el='Les méthodes de travail · Les collaborateurs',
    qui='toi', tendance='« Get ready with me » (Prépare-toi avec moi)',
    titre='Prépare-toi avec moi : livreur, version 21 décembre',
    hook='« Il est 6 h 45. C’est la semaine où tout Yaoundé veut être livré. »',
    idee='La tendance « Get ready with me », appliquée à un vrai livreur FS Express le premier jour du rush. On le suit pendant sa préparation : polo, casquette, téléphone chargé, contrôle de la moto, sac rangé, liste des courses regroupées par quartier, premier appel au client. Personne ne montre ces gestes : c’est notre méthode, filmée comme un rituel. Large au départ (tout le monde aime voir les coulisses d’un métier), précis à la fin (le vendeur comprend que ses colis sont entre de bonnes mains).',
    decl=[('tt', 'Lun 19 h 00', 'Vidéo verticale 25 à 35 s, son tendance discret + voix off du livreur, sous-titres'),
          ('ig', 'Lun 20 h 00', 'Reel (même montage, sans filigrane TikTok) + couverture aux couleurs FS'),
          ('fb', 'Mar 7 h 30', 'Vidéo native, légende plus longue qui présente le livreur par son prénom')],
    brief=['Plan 1 : porte qui s’ouvre ou réveil, lumière du matin',
           'Plan 2 : le polo FS enfilé, gros plan sur le logo',
           'Plan 3 : la casquette, puis le casque',
           'Plan 4 : téléphone chargé, batterie externe dans la poche',
           'Plan 5 : contrôle rapide de la moto (pneus, phare)',
           'Plan 6 : sac ouvert, colis rangés et étiquetés',
           'Plan 7 : la liste WhatsApp des courses par quartier (noms et numéros floutés)',
           'Plan 8 : premier appel au client (« Bonjour, c’est FS Express, je suis en route »)',
           'Plan 9 : démarrage de la moto, plan large de la rue'],
    texte_ecran='6 h 45 · Polo · Casquette · Batterie à 100 % · Les courses par quartier · « Je vous appelle avant d’arriver » · 4 jours avant Noël. On y va.',
    legende='4 jours avant Noël. Avant ta première livraison, il y a ça.\n\nLe polo, le casque, le téléphone chargé, les colis rangés par quartier et un appel à chaque client avant d’arriver. Tous les matins, le même rituel, pour que tes colis arrivent et que ton client soit prévenu.\n\nCette semaine, on te montre le rush de Noël de l’intérieur. Abonne-toi pour la suite.',
    leg_plat='TikTok : légende courte (« 4 jours avant Noël. Le rituel du matin d’un livreur à Yaoundé. ») + #yaounde #livreur #noel #getreadywithme. Facebook : ajouter le prénom du livreur et une question : « Et toi, ta journée commence à quelle heure en décembre ? »',
    cta='S’abonner pour suivre la semaine', kpi='Vues et visionnage complet (TikTok), portée du Reel, nouveaux abonnés',
    sb='Héros : le vendeur qui veut que ses colis partent pendant le rush. Guide : le livreur, prêt avant tout le monde. Ce que ça dit : « ici, rien n’est improvisé ».',
    recycle='Plans 2, 6 et 8 en photos pour les stories de la semaine ; le format revient chaque grande date (« version 31 décembre », « version rentrée »).',
    valider=['Prénom du livreur et son accord pour apparaître à visage découvert'])

add(id='LU-2', d=0, pil='edu', et='Intérêt', cible='E-commerçants et boutiques', el='Les bénéfices pour les clients · Les méthodes de travail',
    qui='moi', tendance='',
    titre='Du 21 au 24 : 5 réflexes pour que tes colis arrivent (et que tu sois payé)',
    hook='Cette semaine, une livraison ratée te coûte deux fois : la vente, et le client.',
    idee='Le carrousel éducatif du jour. Cinq réflexes concrets, un par slide, tirés de ce qu’on voit sur le terrain pendant les fêtes. Le vendeur repart avec une méthode applicable dès ce soir, qu’il ait recours à nous ou pas : c’est ce qui crée la confiance et les enregistrements.',
    decl=[('ig', 'Lun 12 h 30', 'Carrousel 7 slides 1080 × 1350'),
          ('fb', 'Lun 12 h 30', 'Même carrousel, légende plus locale + question en fin de texte')],
    slides=['Titre : Du 21 au 24, 5 réflexes pour que tes colis arrivent (et que tu sois payé)',
            '1. Prépare tes colis la veille : étiquette avec le nom, le quartier et le montant à encaisser',
            '2. Demande un repère, pas seulement un quartier : « portail bleu après la pharmacie », pas « Bastos »',
            '3. Confirme avec ton client le jour et le moment où il est joignable',
            '4. Écris le montant exact à encaisser : pas de discussion à la porte',
            '5. Envoie tes commandes tôt : plus tu nous écris tôt, plus ta course part dans la bonne tournée',
            'Enregistre ce post · Tu as des colis cette semaine ? WhatsApp ' + WA],
    texte_ecran='',
    legende='Du 21 au 24, tout Yaoundé se fait livrer en même temps. Les livraisons qui passent sont celles qui sont préparées.\n\n5 réflexes à appliquer dès ce soir :\n1. Colis prêts la veille, bien étiquetés\n2. Un repère précis, pas juste un quartier\n3. Un client prévenu du jour et du moment\n4. Le montant exact écrit sur le colis\n5. Tes commandes envoyées tôt\n\nEnregistre ce post pour la semaine. Et si tu as des colis à faire partir, écris-nous sur WhatsApp : ' + WA + '.',
    leg_plat='Facebook : finir par « Lequel de ces 5 réflexes tu oublies le plus souvent ? Dis-le en commentaire. »',
    cta='Enregistrer · WhatsApp', kpi='Enregistrements et partages (Instagram), commentaires (Facebook)',
    sb='Problème : la peur de perdre des ventes pendant le rush. Guide : on partage notre méthode. Plan : 5 réflexes. Réussite : un Noël encaissé.',
    recycle='Chaque réflexe devient une story « Le réflexe du jour » ; le réflexe 2 devient le tutoriel TikTok de mardi.',
    valider=['Réflexe 5 : confirmer qu’envoyer tôt permet bien de regrouper les courses dans la même tournée'])

add(id='LU-3', d=0, pil='pro', et='Conversion', cible='Vendeurs qui ont des commandes de Noël', el='Les produits et services',
    qui='mix', tendance='',
    titre='Tes commandes de Noël, on les prend dès maintenant',
    hook='Tu vends. On livre. Même cette semaine.',
    idee='La première des deux publications commerciales de la semaine. Une vraie photo de livreur qui charge des colis (pas d’affiche « sans âme »), posée dans un gabarit FS avec l’offre en clair : ramassage chez toi, livraison partout à Yaoundé, appel au client avant d’arriver, encaissement à la livraison et reversement. Une seule action : écrire sur WhatsApp.',
    decl=[('fb', 'Lun 18 h 30', 'Photo réelle dans un gabarit FS (photo en cadre, texte à côté, jamais sur la photo)'),
          ('ig', 'Lun, toute la journée', '3 stories : photo du livreur · sondage « Combien de colis cette semaine ? 1 à 5 / Plus de 5 » · lien WhatsApp')],
    brief=['Photo : un livreur en polo FS qui charge des colis étiquetés dans son sac, de trois quarts, visage visible, lumière du jour',
           'Variante verticale pour les stories (même scène, cadrée en hauteur)'],
    texte_ecran='Story 1 : « Tes colis de Noël, on s’en occupe. » · Story 2 : sondage · Story 3 : « Écris-nous : ' + WA + ' » + sticker lien',
    legende='Tes commandes de Noël, on les prend dès maintenant.\n\nOn passe chercher tes colis chez toi, on les livre partout à Yaoundé, le livreur appelle ton client avant d’arriver, il encaisse à la livraison et on te reverse ton argent.\n\nToi, tu restes à ta boutique et tu continues de vendre.\n\nÉcris-nous sur WhatsApp : ' + WA + '.',
    leg_plat='',
    cta='WhatsApp ' + WA, kpi='Messages WhatsApp reçus, réponses au sondage, clics sur le lien',
    sb='Appel à l’action direct. Héros : le vendeur débordé. Guide : FS Express. Plan : tu nous écris, on ramasse, on livre, on te reverse.',
    recycle='Le gabarit sert à chaque publication commerciale, avec une nouvelle photo à chaque fois.',
    valider=['Heure ou date limite de prise en charge avant Noël', 'Délai de reversement à mentionner ou non', 'Tarif à afficher ou non'])

# ============================================================ MARDI 22 · CE QUE LE TERRAIN NOUS APPREND
add(id='MA-1', d=1, pil='edu', et='Découverte', cible='Large (vendeurs et acheteurs en ligne)', el='Les méthodes de travail',
    qui='toi', tendance='Tutoriel face caméra',
    titre='L’adresse parfaite à Yaoundé, en 3 éléments',
    hook='« "Je suis vers le carrefour." Lequel ? »',
    idee='Un tutoriel de 30 secondes que tout le monde peut utiliser : le livreur, sur sa moto, explique ce qu’il faut pour qu’une adresse soit trouvée du premier coup. Le sujet touche tous ceux qui achètent en ligne à Yaoundé (large), et chaque vendeur se reconnaît (précis). C’est le contenu à partager : « envoie ça à celui qui t’écrit "je suis vers…" ».',
    decl=[('tt', 'Mar 19 h 00', 'Face caméra 25 à 35 s, sous-titres, 3 chiffres à l’écran'),
          ('ig', 'Mar 20 h 00', 'Reel'),
          ('fb', 'Mer 7 h 30', 'Vidéo native')],
    brief=['Livreur face caméra sur sa moto à l’arrêt, cadré à hauteur de poitrine, rue en arrière-plan',
           'Insert 1 : un repère réel (pharmacie, école, portail de couleur)',
           'Insert 2 : le téléphone qui sonne, le client qui répond',
           'Insert 3 : une localisation WhatsApp reçue à l’écran (données floutées)',
           'Son : micro-cravate ou téléphone proche de la bouche'],
    texte_ecran='1. Le quartier + un repère qu’on voit · 2. Un numéro qui répond (et un deuxième) · 3. Une localisation ou une photo du portail',
    legende='« Je suis vers le carrefour. » Lequel ? 😅\n\nPour être livré du premier coup à Yaoundé, il faut 3 choses : un repère qu’on voit, un numéro qui répond, une localisation.\n\nEnvoie cette vidéo à celui qui t’écrit toujours « je suis vers… ».',
    leg_plat='Retirer l’emoji si la charte du compte n’en utilise pas. TikTok : #yaounde #livraison #astuce #ecommerce237.',
    cta='Partager à quelqu’un', kpi='Partages, vues, visionnage complet',
    sb='Problème : les adresses introuvables. Guide : le livreur qui connaît la ville. Plan : 3 éléments.',
    recycle='Le même script peut être refait en version client (« comment te faire livrer ») et en version vendeur (« comment demander l’adresse »).',
    valider=[])

add(id='MA-2', d=1, pil='hum', et='Confiance', cible='Tous', el='Les collaborateurs · La vision et les valeurs',
    qui='mix', tendance='Série récurrente « Paroles de livreur »',
    titre='Paroles de livreur',
    hook='La vraie phrase d’un vrai livreur, avec son prénom.',
    idee='Ton idée de citation, transformée en série : chaque semaine, un portrait réel d’un livreur et une phrase qu’il a vraiment dite, sur son métier, la ville ou les clients. La photo est dans un cadre, la phrase dans un bloc à côté (jamais écrite sur la photo), avec son prénom et le quartier qu’il connaît le mieux. Ça humanise, ça inspire les futurs livreurs, et ça montre aux vendeurs qui transporte leurs colis.',
    decl=[('ig', 'Mar 12 h 30', 'Post 1080 × 1350 (portrait + citation)'),
          ('fb', 'Mar 18 h 30', 'Même visuel, légende qui raconte le livreur en 4 ou 5 lignes')],
    brief=['Portrait du livreur en polo FS, à côté de sa moto, regard caméra puis regard ailleurs (2 versions)',
           'Interview de 2 minutes au téléphone ou en vocal, pour récupérer la vraie phrase. Questions : « Qu’est-ce qui fait une livraison réussie pour toi ? » · « Le repère le plus bizarre qu’on t’ait donné ? » · « Pourquoi tu fais ce métier ? »'],
    texte_ecran='La citation exacte · Prénom · « Livreur FS Express · son quartier »',
    legende='Il s’appelle [prénom]. Il connaît [quartier] mieux que personne.\n\n« [sa phrase] »\n\nDerrière chaque colis, il y a quelqu’un qui le porte. Cette semaine, on vous présente ceux qui livrent vos Noëls.',
    leg_plat='Facebook : ajouter 2 ou 3 lignes sur son parcours, et « Laissez-lui un mot en commentaire, il les lira. »',
    cta='Laisser un mot au livreur', kpi='Commentaires, réactions, partages',
    sb='Guide (empathie) : des gens qui connaissent la ville et prennent soin des colis. Valeurs rendues visibles.',
    recycle='Une citation par semaine ; au bout d’un mois, carrousel « Ce que nos livreurs nous ont appris ».',
    valider=['La phrase doit être la sienne, mot pour mot (aucune citation inventée)', 'Accord du livreur pour son prénom et sa photo'])

add(id='MA-3', d=1, pil='pre', et='Confiance', cible='E-commerçants', el='Les témoignages clients',
    qui='toi', tendance='',
    titre='Une vendeuse raconte : avant / maintenant',
    hook='« Avant, je fermais ma boutique pour aller livrer. »  (sa phrase réelle)',
    idee='Un témoignage vidéo de 30 à 45 secondes d’une vraie cliente, filmé chez elle ou dans sa boutique, au téléphone vertical. Trois questions, ses mots à elle. C’est le contenu qui convertit le mieux sur Facebook : un pair qui parle à un pair.',
    decl=[('fb', 'Mar 12 h 30', 'Vidéo native avec sous-titres'),
          ('ig', 'Mar, stories', 'Extrait de 15 s en story + lien WhatsApp')],
    brief=['Cliente dans sa boutique, cadrage poitrine, produits derrière elle',
           'Questions : « Comment tu faisais tes livraisons avant ? » · « Qu’est-ce qui a changé ? » · « Que dirais-tu à une vendeuse qui hésite ? »',
           'Plans de coupe : elle emballe, elle remet le colis au livreur'],
    texte_ecran='Son prénom, ce qu’elle vend, son quartier · ses phrases en sous-titres',
    legende='[Prénom] vend [produit] à [quartier]. On lui a demandé ce qui avait changé depuis qu’elle nous confie ses livraisons.\n\nSa réponse, avec ses mots.\n\nTu es dans la même situation ? Écris-nous : ' + WA + '.',
    leg_plat='Si pas de vidéo possible : capture de son message WhatsApp (avec accord, numéro masqué) dans le gabarit « Message client ».',
    cta='WhatsApp ' + WA, kpi='Messages WhatsApp, commentaires, partages',
    sb='Réussite racontée par un autre héros. Preuve sociale : « une vendeuse comme moi l’a fait ».',
    recycle='La meilleure phrase devient une citation client (gabarit) ; l’extrait revient en publicité locale si elle accepte.',
    valider=['Accord écrit de la cliente (image et nom)', 'Aucun chiffre ajouté qu’elle n’ait pas dit'])

# ============================================================ MERCREDI 23 · LE JOUR LE PLUS CHARGÉ
add(id='ME-1', d=2, pil='exp', et='Découverte', cible='Large', el='Les réalisations · Les méthodes de travail',
    qui='toi', tendance='Time-lapse « une journée en 30 secondes »',
    titre='Le 23 décembre en 30 secondes',
    hook='« Le jour le plus chargé de l’année, en 30 secondes. »',
    idee='Une journée réelle de livraison, du matin au soir, montée en rythme rapide. Le départ, le chargement, les bouchons, les appels, les remises, le sac vide le soir. Aucune promesse, juste la réalité du terrain : c’est ce qui fait « vivre » la page. Si l’équipe a le vrai nombre de colis du jour, on le met à la fin ; sinon, on n’en met pas.',
    decl=[('tt', 'Mer 19 h 00', 'Montage rapide 30 s sur un son tendance, heures affichées à l’écran'),
          ('ig', 'Mer 20 h 00', 'Reel'),
          ('fb', 'Jeu 7 h 30', 'Vidéo native')],
    brief=['Plans courts de 2 à 3 s, chacun avec l’heure : 7 h départ de la base · chargement · circulation · appel au client · remise d’un colis (client d’accord) · encaissement (francs CFA, mains seulement) · pause rapide · nuit tombée · sac vide',
           'Filmer à la verticale, téléphone stable (ou fixé sur la moto à l’arrêt)'],
    texte_ecran='Les heures (7 h 02, 9 h 15…) · à la fin : « Demain, c’est le 24. » (+ le vrai nombre de colis du jour, s’il est connu)',
    legende='Le 23 décembre, en 30 secondes.\n\nDu premier colis chargé au sac vide le soir. Demain, c’est le 24 : on remet ça.\n\nMerci à tous ceux qui nous ont confié leurs colis aujourd’hui.',
    leg_plat='',
    cta='S’abonner · Commenter', kpi='Vues, visionnage complet, abonnés',
    sb='Guide (autorité) : on le montre au lieu de le dire. Transformation : le spectateur voit que c’est sérieux.',
    recycle='Les meilleurs plans servent au bilan de samedi (SA-1) et à la vidéo de fin d’année.',
    valider=['Le nombre de colis affiché doit être le vrai, ou rien'])

add(id='ME-2', d=2, pil='edu', et='Intérêt', cible='Restaurateurs', el='Les bénéfices pour les clients · Les méthodes de travail',
    qui='mix', tendance='',
    titre='Restaurateurs : 4 règles pour que le plat arrive comme il est sorti de la cuisine',
    hook='Un plat bon en cuisine, raté à la porte : c’est le client que tu perds.',
    idee='Le contenu qui parle directement à une de nos cibles, les restaurateurs, au moment des commandes de fêtes. Carrousel avec de vraies photos d’un restaurant partenaire (emballage, sac, remise au livreur) et une règle par slide. On montre qu’on connaît leurs contraintes avant de leur proposer quoi que ce soit.',
    decl=[('ig', 'Mer 12 h 30', 'Carrousel 6 slides (photos réelles en cadre + texte à côté)'),
          ('fb', 'Mer 12 h 30', 'Même carrousel, légende qui interpelle les restaurants de Yaoundé')],
    slides=['Titre : Restaurateurs, 4 règles pour que le plat arrive comme il est sorti de la cuisine',
            '1. Un emballage fermé et étanche, les sauces à part',
            '2. Prépare au moment où le livreur est annoncé, pas une heure avant',
            '3. Écris sur le sac : le contenu, le montant, le numéro du client',
            '4. Un repère précis et un client joignable, sinon le plat attend dehors',
            'Tu as un restaurant ? Tes livraisons des fêtes : WhatsApp ' + WA],
    brief=['Photos dans un restaurant partenaire : barquettes fermées, sauces en pots séparés, sac étiqueté, remise du sac au livreur en polo FS',
           'Si pas de restaurant disponible : je retouche des photos libres de droits aux couleurs FS (à valider ensemble)'],
    texte_ecran='',
    legende='Restaurateurs de Yaoundé : un plat réussi en cuisine peut être raté à la porte.\n\n4 règles pour qu’il arrive comme il est sorti :\n1. Emballage fermé, sauces à part\n2. Préparé quand le livreur est annoncé\n3. Contenu, montant et numéro écrits sur le sac\n4. Un repère précis et un client joignable\n\nTes livraisons des fêtes, on en parle ? WhatsApp : ' + WA + '.',
    leg_plat='Facebook : « Tu as un restaurant ? Dis-nous en commentaire ton plat le plus commandé pendant les fêtes. »',
    cta='Enregistrer · WhatsApp', kpi='Enregistrements, partages, messages de restaurateurs',
    sb='Héros : le restaurateur. Problème : le plat qui arrive froid ou renversé. Guide : on connaît la route. Plan : 4 règles.',
    recycle='Chaque règle devient une story ; la règle 2 peut devenir un tutoriel vidéo avec le restaurant partenaire.',
    valider=['Règle 2 et 4 conformes à la façon dont FS travaille avec les restaurants', 'Matériel réel des livreurs (sac isotherme ou non)'])

add(id='ME-3', d=2, pil='exp', et='Confiance', cible='E-commerçants et boutiques', el='Les méthodes de travail · Les éléments différenciants',
    qui='toi', tendance='Comparatif « bien / mal »',
    titre='Bien emballé / mal emballé : ce qu’on voit passer',
    hook='« Lequel de ces deux colis arrive intact ? »',
    idee='Un livreur pose deux colis côte à côte : un sachet ouvert sans nom, un carton fermé et étiqueté. En 20 secondes il explique la différence pour le client et pour le vendeur. Format simple, très partageable, qui montre notre expertise et éduque sans faire la leçon.',
    decl=[('fb', 'Mer 18 h 30', 'Vidéo native 20 s'),
          ('ig', 'Jeu, stories', 'Quiz « Lequel arrive intact ? » puis la réponse en vidéo')],
    brief=['Table ou capot de moto, deux colis côte à côte, livreur derrière',
           'Gros plan sur l’étiquette du bon colis (nom, quartier, montant)'],
    texte_ecran='« Lequel arrive intact ? » · Gauche : pas de nom, ouvert, fragile · Droite : fermé, étiqueté, montant écrit',
    legende='Lequel de ces deux colis arrive intact chez ton client ?\n\nRéponse en vidéo. Un colis bien préparé, c’est un client content et une livraison sans discussion.\n\nDis-nous en commentaire : tu emballes comment, toi ?',
    leg_plat='',
    cta='Commenter', kpi='Commentaires, partages, réponses au quiz',
    sb='Guide (autorité) : on sait ce qui casse et ce qui arrive. Plan : bien préparer son colis.',
    recycle='Série « Bien / mal » : l’étiquette, l’adresse, le message au client.',
    valider=[])

add(id='ME-4', d=2, pil='hum', et='Intérêt', cible='Futurs livreurs', el='Les collaborateurs · Les engagements · Les projets',
    qui='mix', tendance='',
    titre='Devenir livreur FS Express : ce qu’on attend vraiment',
    hook='Ce n’est pas juste rouler. C’est être attendu.',
    idee='Notre quatrième cible, les futurs livreurs, a besoin de son propre contenu. Un post sincère : ce qu’on demande (sérieux, politesse, connaissance de la ville, papiers en règle) et ce que le métier apporte. Photo réelle d’un livreur au travail, mise en page FS. À publier seulement si un recrutement est réellement ouvert ou prévu en janvier.',
    decl=[('fb', 'Mer 7 h 30', 'Carrousel 4 slides : photo réelle + « ce qu’on attend » + « ce que tu y gagnes » + comment postuler'),
          ('ig', 'Mer, stories', '2 stories avec sticker question « Tu veux nous rejoindre ? »')],
    slides=['Photo d’un livreur au travail + titre « Devenir livreur FS Express »',
            'Ce qu’on attend : [critères réels : permis, moto en règle, téléphone, ponctualité, politesse]',
            'Ce que tu y gagnes : [ce que FS offre réellement]',
            'Comment postuler : écris RECRUTEMENT sur WhatsApp ' + WA],
    brief=['Photo d’un livreur en action (remise d’un colis, sourire du client), polo et casquette FS'],
    texte_ecran='',
    legende='Livrer, ce n’est pas juste rouler. C’est être attendu par quelqu’un, tous les jours.\n\nOn cherche des livreurs sérieux, polis, qui connaissent Yaoundé et qui prennent soin de ce qu’on leur confie.\n\nTu te reconnais ? Écris RECRUTEMENT sur WhatsApp : ' + WA + '.',
    leg_plat='',
    cta='Écrire RECRUTEMENT', kpi='Messages « RECRUTEMENT », partages',
    sb='Héros : le futur livreur qui veut un métier sérieux. Guide : l’équipe. Plan : postuler sur WhatsApp.',
    recycle='Devient la publication fixe « On recrute » à épingler pendant les périodes de recrutement.',
    valider=['Recrutement réellement ouvert ? Sinon on décale la publication', 'Critères et avantages réels', 'Mot-clé RECRUTEMENT d’accord ?'])

# ============================================================ JEUDI 24 · LA DERNIÈRE TOURNÉE
add(id='JE-1', d=3, pil='hum', et='Découverte', cible='Large', el='Les collaborateurs · L’histoire de l’entreprise',
    qui='toi', tendance='Storytelling émotion de Noël',
    titre='La dernière course du 24',
    hook='« Toute la journée, il a livré le Noël des autres. »',
    idee='Le contenu émotion de la semaine. On suit un livreur sur sa dernière livraison du 24 : le colis cadeau, le sourire du client, puis il range son casque et rentre chez lui (sa famille s’il est d’accord, sinon la porte de chez lui). Voix off courte. Pas de vente : c’est l’âme de la marque, ce que les gens partagent la veille de Noël.',
    decl=[('tt', 'Jeu 19 h 00', 'Vidéo 30 à 45 s, musique douce, voix off ou texte'),
          ('ig', 'Jeu 20 h 00', 'Reel'),
          ('fb', 'Ven 9 h 00', 'Vidéo native, le matin de Noël')],
    brief=['Dernière remise de colis de la journée (paquet cadeau si possible), client d’accord',
           'Le livreur range son casque, regarde son téléphone (« dernière course »), démarre',
           'Arrivée chez lui : porte, enfants ou famille s’il accepte ; sinon ses mains qui ferment le sac vide',
           'Fin sur le logo FS sur fond bleu nuit'],
    texte_ecran='« Toute la journée, il a livré le Noël des autres. » · « Ce soir, c’est le sien. » · « Joyeux Noël, de la part de toute l’équipe FS Express. »',
    legende='Toute la journée, il a livré le Noël des autres. Ce soir, c’est le sien.\n\nMerci à nos livreurs, et à vous tous qui nous avez fait confiance cette année.\n\nJoyeux Noël 🎄',
    leg_plat='',
    cta='Partager', kpi='Partages, vues, commentaires',
    sb='Transformation : la marque n’est pas un service, ce sont des gens. Émotion (doc branding, point 5) : sécurité et fierté.',
    recycle='Devient la vidéo de marque de fin d’année ; extraits pour la vidéo « Qui sommes-nous ».',
    valider=['Accord du livreur et de sa famille pour être filmés'])

add(id='JE-2', d=3, pil='edu', et='Intérêt', cible='E-commerçants', el='Les bénéfices pour les clients',
    qui='moi', tendance='',
    titre='Ton client veut être livré le 24 au soir ? 3 questions à poser avant de dire oui',
    hook='Le 24, ton client n’est pas chez lui. Et ton colis ?',
    idee='Le dernier conseil avant Noël, très concret : le 24, les clients sont chez la famille, au marché, à l’église. Trois questions à poser avant d’accepter une livraison ce jour-là. Généré par moi dans la charte, c’est l’affiche éducative du jour.',
    decl=[('fb', 'Jeu 7 h 30', 'Carrousel 5 slides'),
          ('ig', 'Jeu 12 h 30', 'Carrousel 5 slides')],
    slides=['Titre : Ton client veut être livré le 24 au soir ? 3 questions à poser avant de dire oui',
            '1. « Où seras-tu exactement ce soir ? » Le 24, l’adresse change souvent',
            '2. « Qui récupère si tu n’es pas là ? » Un nom et un numéro',
            '3. « Tu paies comment, et combien exactement ? » Tout est clair avant le départ',
            'Enregistre et envoie à ton client · WhatsApp ' + WA],
    texte_ecran='',
    legende='Le 24, ton client n’est pas chez lui : il est chez la famille, au marché, à l’église.\n\nAvant de dire oui à une livraison ce jour-là, pose-lui 3 questions :\n1. Où seras-tu exactement ?\n2. Qui récupère si tu n’es pas là ?\n3. Tu paies comment, et combien ?\n\nTrois réponses, et ton colis arrive. Enregistre ce post.',
    leg_plat='Facebook : « Tu as déjà eu un client introuvable le 24 ? Raconte. »',
    cta='Enregistrer · Commenter', kpi='Enregistrements, partages, commentaires',
    sb='Problème : le client introuvable le jour J. Guide : on connaît le 24 à Yaoundé. Plan : 3 questions.',
    recycle='Version 31 décembre la semaine suivante (mêmes questions, nouveau titre).',
    valider=[])

add(id='JE-3', d=3, pil='pro', et='Conversion', cible='Vendeurs', el='Les produits et services · Les engagements',
    qui='mix', tendance='Sticker compte à rebours (Instagram)',
    titre='Dernières livraisons avant Noël',
    hook='Il reste quelques heures. Tes colis peuvent encore partir.',
    idee='Le dernier appel commercial de l’année, honnête et précis : jusqu’à quelle heure on prend les colis le 24. Stories avec le sticker compte à rebours d’Instagram, et un post Facebook avec une vraie photo de la base ou d’un départ de tournée.',
    decl=[('ig', 'Jeu, dès 8 h', '3 stories : photo départ de tournée · compte à rebours jusqu’à l’heure limite · lien WhatsApp'),
          ('fb', 'Jeu 12 h 30', 'Photo réelle dans le gabarit promotion')],
    brief=['Photo ou vidéo de 5 s : livreurs qui partent en tournée le matin du 24'],
    texte_ecran='« Dernières prises en charge avant Noël : [heure] » · compte à rebours · « Écris-nous : ' + WA + ' »',
    legende='Dernières livraisons avant Noël : on prend tes colis jusqu’à [heure] aujourd’hui.\n\nÉcris-nous maintenant sur WhatsApp : ' + WA + '. On passe chercher, on livre, on encaisse pour toi.',
    leg_plat='',
    cta='WhatsApp ' + WA, kpi='Messages WhatsApp, clics sur le lien',
    sb='Appel direct, avec un enjeu réel (l’heure limite).',
    recycle='Même mécanique le 31 décembre.',
    valider=['Heure limite réelle du 24', 'Est-ce qu’on livre le 25 ? (à dire clairement)'])

# ============================================================ VENDREDI 25 · MERCI
add(id='VE-1', d=4, pil='hum', et='Fidélisation', cible='Tous', el='Les collaborateurs · La vision et les valeurs',
    qui='mix', tendance='Vœux en vidéo, chacun son tour',
    titre='Joyeux Noël, de la part de ceux qui ont livré le vôtre',
    hook='Ils ont livré vos Noëls. Aujourd’hui, ils vous disent merci.',
    idee='Le jour de Noël, on ne vend rien. Une photo d’équipe réelle (polos FS, et pourquoi pas un bonnet de Noël) devient une carte de vœux dans la charte, et sur TikTok chaque livreur dit « Joyeux Noël » à sa façon en une phrase, plans enchaînés.',
    decl=[('ig', 'Ven 10 h 00', 'Carte de vœux : photo d’équipe en cadre + message'),
          ('fb', 'Ven 10 h 00', 'Même carte, légende longue de remerciement'),
          ('tt', 'Ven 19 h 00', 'Vidéo 20 s : chaque livreur dit « Joyeux Noël » face caméra, un plan chacun')],
    brief=['Photo de groupe de toute l’équipe devant la base ou avec les motos, polos FS',
           'Un plan de 2 à 3 s par livreur, face caméra, « Joyeux Noël » + une phrase libre'],
    texte_ecran='« Joyeux Noël, de la part de ceux qui ont livré le vôtre. » · L’équipe FS Express',
    legende='Cette semaine, vous nous avez confié vos colis, vos cadeaux, vos clients.\n\nAujourd’hui, c’est nous qui vous disons merci. Joyeux Noël à vous et à vos familles.\n\nL’équipe FS Express',
    leg_plat='TikTok : « Ils ont livré vos Noëls. Joyeux Noël de toute l’équipe ! » #noel #yaounde #livreur',
    cta='Aucun (on ne vend rien aujourd’hui)', kpi='Réactions, commentaires, partages',
    sb='Fidélisation : la relation avant la transaction.',
    recycle='La photo d’équipe sert pour la page « Qui sommes-nous » et les vœux du 1er janvier.',
    valider=['Accord de chaque membre de l’équipe pour apparaître'])

add(id='VE-2', d=4, pil='pre', et='Recommandation', cible='Clients et prospects', el='Les témoignages clients',
    qui='mix', tendance='',
    titre='Ce que vous nous avez écrit cette semaine',
    hook='On garde ces messages. Aujourd’hui, on vous les montre.',
    idee='Un carrousel des vrais messages de remerciement reçus pendant la semaine (WhatsApp, commentaires), avec accord et numéros masqués, mis en page dans la charte. La preuve sociale la plus forte, le jour où les gens sont le plus réceptifs. On termine par une demande de recommandation simple.',
    decl=[('fb', 'Ven 18 h 30', 'Carrousel 5 à 7 slides, une capture par slide'),
          ('ig', 'Ven 20 h 00', 'Carrousel')],
    brief=['Captures d’écran des messages reçus (accord de chaque client, nom et numéro masqués)'],
    texte_ecran='Une capture par slide · dernière slide : « Tu connais un vendeur qui galère avec ses livraisons ? Identifie-le. »',
    legende='Cette semaine, vous avez été nombreux à nous écrire après vos livraisons. On garde ces messages : ils nous font tenir pendant le rush.\n\nMerci. Et si tu connais un vendeur qui galère avec ses livraisons, identifie-le en commentaire.',
    leg_plat='',
    cta='Identifier un vendeur', kpi='Identifications en commentaire, partages',
    sb='Recommandation : le client satisfait devient notre meilleur commercial.',
    recycle='Les captures alimentent un « mur des messages » en story à la une.',
    valider=['Accord de chaque client pour la capture', 'Ne garder que des messages réels, non modifiés'])

# ============================================================ SAMEDI 26 · CE QUE CETTE SEMAINE NOUS A APPRIS
add(id='SA-1', d=5, pil='edu', et='Découverte', cible='Large, puis vendeurs', el='Les méthodes de travail · Les réalisations',
    qui='toi', tendance='Face caméra « 3 erreurs »',
    titre='3 erreurs de livraison qu’on a vues cette semaine (et comment les éviter)',
    hook='« Cette semaine, on a vu 3 erreurs qui coûtent des ventes. »',
    idee='Le fondateur ou le responsable des opérations, face caméra, raconte 3 vraies situations de la semaine (sans nommer personne) et donne la solution de chacune. Format très regardé sur TikTok, qui pose FS comme l’expert du terrain.',
    decl=[('tt', 'Sam 19 h 00', 'Face caméra 40 à 50 s, 3 chiffres à l’écran'),
          ('ig', 'Sam 20 h 00', 'Reel'),
          ('fb', 'Dim 7 h 30', 'Vidéo native')],
    brief=['Face caméra, lieu calme (bureau, base), lumière de fenêtre',
           'Plans de coupe tirés des vidéos de la semaine (adresse, colis mal emballé, client injoignable)'],
    texte_ecran='Erreur 1 · Erreur 2 · Erreur 3 · la solution sous chacune',
    legende='Cette semaine, on a vu 3 erreurs qui coûtent des ventes. Aucune n’est grave, toutes s’évitent.\n\nLaquelle t’est déjà arrivée ? Dis-le en commentaire.',
    leg_plat='',
    cta='Commenter', kpi='Vues, visionnage complet, commentaires',
    sb='Guide (autorité) : on a vu le terrain toute la semaine. Échec évité : les ventes perdues.',
    recycle='Chaque erreur devient une vidéo courte séparée en janvier.',
    valider=['Les 3 erreurs doivent être réelles (à me donner par l’équipe)'])

add(id='SA-2', d=5, pil='exp', et='Confiance', cible='Tous', el='Les réalisations · Les actualités et projets',
    qui='moi', tendance='Récap de fin d’année façon « Wrapped »',
    titre='Notre semaine de Noël, en vrai',
    hook='Une semaine de rush, en chiffres et en images.',
    idee='Le bilan de la semaine en carrousel, inspiré des récaps de fin d’année : quelques chiffres réels (colis livrés, quartiers servis, vendeurs accompagnés) et les meilleures photos de la semaine. Si on n’a pas de chiffres fiables, la version « moments forts » fonctionne sans aucun chiffre.',
    decl=[('ig', 'Sam 12 h 30', 'Carrousel 6 slides'),
          ('fb', 'Sam 12 h 30', 'Carrousel 6 slides')],
    slides=['Titre : Notre semaine de Noël, en vrai',
            'Chiffre réel 1 (ex. colis livrés du 21 au 24) ou photo du départ du 21',
            'Chiffre réel 2 (ex. quartiers servis) ou photo d’une remise',
            'Chiffre réel 3 (ex. vendeurs accompagnés) ou photo de l’équipe',
            'Le moment de la semaine (une photo, une phrase)',
            'Merci · Rendez-vous en janvier · WhatsApp ' + WA],
    brief=['Les 4 meilleures photos de la semaine (je les sélectionne avec toi)', 'Les chiffres réels du 21 au 24'],
    texte_ecran='',
    legende='Notre semaine de Noël, en vrai.\n\nMerci à chaque vendeur qui nous a confié ses colis, et à chaque client qui a décroché quand le livreur a appelé.\n\nOn se retrouve en janvier.',
    leg_plat='',
    cta='Partager', kpi='Partages, enregistrements, portée',
    sb='Preuve par les résultats (doc branding, point 4 : « une entreprise qui a beaucoup de clients est perçue comme solide »).',
    recycle='Devient le récap mensuel ; version annuelle fin décembre.',
    valider=['Chiffres réels uniquement (aucun chiffre inventé)'])

add(id='SA-3', d=5, pil='pre', et='Recommandation', cible='E-commerçants et boutiques', el='Les témoignages clients · Les réalisations',
    qui='mix', tendance='',
    titre='Commerçant de la semaine',
    hook='Il vend, on livre. Présentation.',
    idee='Un portrait réel d’un client commerçant dans sa boutique, mis en page dans la charte, avec trois réponses : ce qu’il vend, où le trouver, ce qui a changé depuis qu’il nous confie ses livraisons. On identifie sa page : il partage, sa communauté nous découvre. C’est de la visibilité croisée et un vrai cadeau pour le client.',
    decl=[('fb', 'Sam 18 h 30', 'Post photo + légende (sa page identifiée)'),
          ('ig', 'Sam 20 h 00', 'Post + partage en story par le commerçant')],
    brief=['Portrait du commerçant dans sa boutique, produits visibles, lumière naturelle',
           'Ses 3 réponses (vocal ou écrit)'],
    texte_ecran='Nom de la boutique · ce qu’il vend · son quartier · sa phrase',
    legende='Commerçant de la semaine : [nom], [boutique], à [quartier].\n\nIl vend [produits]. Nous, on livre ses clients partout à Yaoundé.\n\n« [sa phrase] »\n\nAllez découvrir sa page : [@page]. Et toi, tu veux être le prochain commerçant de la semaine ? Écris-nous.',
    leg_plat='',
    cta='Découvrir sa page · Écrire pour être le prochain', kpi='Partages, nouveaux abonnés venus de sa page, messages',
    sb='Le client est le héros, littéralement. Recommandation et visibilité croisée.',
    recycle='Rendez-vous chaque samedi : la série devient un annuaire des commerçants FS.',
    valider=['Accord du commerçant', 'Sa phrase exacte'])

# ============================================================ DIMANCHE 27 · PRÉPARER JANVIER
add(id='DI-1', d=6, pil='edu', et='Fidélisation', cible='E-commerçants', el='Les bénéfices pour les clients',
    qui='moi', tendance='',
    titre='Après Noël : 5 choses à faire avant le 31 pour vendre en janvier',
    hook='Tes clients de décembre peuvent devenir tes clients de janvier.',
    idee='On accompagne les vendeurs après le pic : cinq actions simples pour garder les clients gagnés à Noël. C’est de la fidélisation (ils restent avec nous parce qu’on les aide à vendre) et le pont vers le contenu de janvier.',
    decl=[('ig', 'Dim 12 h 00', 'Carrousel 7 slides'),
          ('fb', 'Dim 12 h 00', 'Carrousel 7 slides')],
    slides=['Titre : Après Noël, 5 choses à faire avant le 31 pour vendre en janvier',
            '1. Remercie tes clients de décembre, un message personnel à chacun',
            '2. Demande-leur un avis ou une photo du produit reçu',
            '3. Fais l’inventaire de ce qui reste',
            '4. Prépare une offre pour la rentrée de janvier',
            '5. Note ce qui a coincé en décembre (livraisons, paiements) pour ne pas le revivre',
            'Enregistre ce post · On reste là en janvier : WhatsApp ' + WA],
    texte_ecran='',
    legende='Noël est passé. Tes clients de décembre, eux, sont toujours là.\n\n5 choses à faire avant le 31 pour qu’ils reviennent en janvier :\n1. Les remercier, un par un\n2. Leur demander un avis\n3. Faire l’inventaire\n4. Préparer ton offre de rentrée\n5. Noter ce qui a coincé\n\nEnregistre ce post. On reste là en janvier.',
    leg_plat='Facebook : « Quel a été ton produit star de décembre ? »',
    cta='Enregistrer · Commenter', kpi='Enregistrements, partages, commentaires',
    sb='Le héros passe de « survivre à Noël » à « construire janvier ». Le guide reste à ses côtés.',
    recycle='Le point 2 annonce le prochain contenu (comment demander un avis client).',
    valider=[])

add(id='DI-2', d=6, pil='exp', et='Découverte', cible='Large', el='Les méthodes de travail · Les collaborateurs',
    qui='toi', tendance='« What’s in my bag » (Qu’y a-t-il dans mon sac)',
    titre='Qu’y a-t-il dans le sac d’un livreur FS Express ?',
    hook='« Ce qu’il y a dans mon sac, et pourquoi. »',
    idee='Une tendance légère pour finir la semaine : le livreur vide son sac et explique chaque objet en une phrase (téléphone et batterie, étiquettes, monnaie, protection pluie, etc.). Divertissant, humain, et chaque objet raconte un soin qu’on prend des colis.',
    decl=[('tt', 'Dim 19 h 00', 'Vidéo 25 à 35 s, objets posés un par un, vue du dessus'),
          ('ig', 'Dim 20 h 00', 'Reel')],
    brief=['Vue du dessus : le sac vidé objet par objet sur une table ou une natte',
           'Le livreur nomme chaque objet face caméra ou en voix off',
           'Uniquement le contenu réel de son sac'],
    texte_ecran='Le nom de chaque objet + sa raison en 5 mots',
    legende='Ce qu’il y a dans le sac d’un livreur FS Express, et pourquoi.\n\nL’objet le plus important ? Le téléphone : il appelle ton client avant d’arriver.\n\nTu aurais deviné quoi d’autre ?',
    leg_plat='',
    cta='Commenter · S’abonner', kpi='Vues, visionnage complet, commentaires',
    sb='Guide (empathie et autorité) par les détails.',
    recycle='Chaque objet peut devenir une story « Pourquoi ? ».',
    valider=['Le contenu réel du sac'])

# ============================================================ CONTENUS LARGE PUBLIC (ajoutés pour se faire connaître)
# Storytime « La livraison qui a chauffé » : un livreur raconte UNE vraie livraison en 3 épisodes (tournée en une seule prise, coupée en 3).
STORY_REGLES = ['L’histoire est vraie et racontée par le livreur lui-même, avec ses mots ; on ne l’écrit pas à sa place, on l’aide seulement à la structurer.',
                'Le client n’est jamais reconnaissable : pas de nom, pas d’adresse exacte, pas de moquerie. On rit de la situation, jamais de la personne.',
                'FS ne sort pas fautif : le livreur se retrouve dans une situation chaude, et la fin montre comment il l’a gérée (calme, appel, solution).',
                'La direction valide l’histoire avant le tournage.']

add(id='LU-5', d=0, pil='hum', et='Découverte', cible='Large', el='Les collaborateurs · L’histoire de l’entreprise',
    qui='toi', tendance='Storytime en épisodes (Partie 1/3)', serie='La livraison qui a chauffé',
    titre='Storytime : la livraison qui a chauffé, partie 1',
    hook='« La livraison la plus chaude de ma vie, c’était un… » (sa vraie phrase d’ouverture)',
    idee='Ton idée de série : un livreur raconte face caméra une vraie livraison qui a mal tourné (ou failli), découpée en 3 épisodes avec une fin à suspense à chaque fois. L’épisode 1 pose le décor : le jour, le colis, le quartier (sans détail qui identifie le client), et le premier signe que ça va chauffer. Il s’arrête au pire moment : « Et là, le client me dit… Partie 2 demain, 21 h. » C’est le format qui fait s’abonner : les gens reviennent pour la suite.',
    decl=[('tt', 'Lun 21 h 00', 'Face caméra 45 à 60 s, gros « PARTIE 1/3 » à l’écran, sous-titres, fin à suspense'),
          ('ig', 'Lun 21 h 00', 'Reel, couverture « Storytime · 1/3 » (les 3 couvertures se suivent dans le feed)')],
    brief=['Une seule prise de 3 à 4 minutes : le livreur raconte toute l’histoire d’un coup, assis sur sa moto ou devant un mur neutre, cadré poitrine, en polo FS',
           'On l’aide avec 4 questions : « C’était quand et où ? » · « Qu’est-ce qui a commencé à mal tourner ? » · « Le pire moment ? » · « Comment tu t’en es sorti ? »',
           'Plans de coupe : la route, le quartier (sans la maison du client), le casque posé, le téléphone qui sonne',
           'Micro-cravate ou téléphone proche : le son de sa voix est le contenu'],
    texte_ecran='« STORYTIME · La livraison qui a chauffé · Partie 1/3 » · sous-titres · à la fin : « Partie 2 demain, 21 h »',
    legende='La livraison la plus chaude de [prénom]. Partie 1/3.\n\nAbonne-toi pour ne pas rater la suite demain à 21 h.',
    leg_plat='Commentaire épinglé : « Partie 2 demain 21 h. Et vous, votre pire livraison ? » TikTok : #storytime #livreur #yaounde #camer.',
    cta='S’abonner pour la suite', kpi='Visionnage complet, abonnés, commentaires « la suite ! »',
    sb='Le livreur raconte, le spectateur vit la tension. Le guide se révèle par sa façon de gérer, pas par un slogan.',
    recycle='Si la partie 1 fait plus de 1,3 fois la moyenne TikTok : saison 2 dès samedi avec un autre livreur. Chaque livreur nous donne ses 3 meilleures histoires : c’est la banque de la série.',
    valider=STORY_REGLES)

add(id='MA-5', d=1, pil='hum', et='Découverte', cible='Large', el='Les collaborateurs',
    qui='toi', tendance='Storytime en épisodes (Partie 2/3)', serie='La livraison qui a chauffé',
    titre='Storytime : la livraison qui a chauffé, partie 2',
    hook='« Hier je vous ai laissés au moment où le client me dit… »',
    idee='L’épisode 2 reprend en 3 secondes la fin du 1 (pour ceux qui arrivent), puis fait monter la tension : la complication, ce que le livreur a pensé sur le moment, les appels, l’attente. Il s’arrête juste avant le dénouement.',
    decl=[('tt', 'Mar 21 h 00', 'Face caméra 45 à 60 s, « PARTIE 2/3 », rappel de 3 s de la partie 1'),
          ('ig', 'Mar 21 h 00', 'Reel, couverture « Storytime · 2/3 »')],
    brief=['Tiré de la même prise que la partie 1 (pas de nouveau tournage)', 'Ajouter 2 ou 3 plans de coupe (route, téléphone, attente devant un portail)'],
    texte_ecran='« Partie 2/3 » · « Partie 1 sur notre profil » · à la fin : « Le dénouement demain, 21 h »',
    legende='Partie 2/3. Ça chauffe vraiment.\n\nLa partie 1 est sur notre profil. Le dénouement demain, 21 h.',
    leg_plat='Répondre aux commentaires de la partie 1 avec une vidéo « réponse » si l’un d’eux est drôle.',
    cta='S’abonner · commenter', kpi='Visionnage complet, abonnés, vues venues du profil',
    sb='Montée de la tension (le problème).', recycle='Les réactions en commentaire deviennent des vidéos réponses.', valider=STORY_REGLES[:2])

add(id='ME-6', d=2, pil='hum', et='Intérêt', cible='Large, puis vendeurs', el='Les collaborateurs · Les méthodes de travail',
    qui='toi', tendance='Storytime en épisodes (Partie 3/3)', serie='La livraison qui a chauffé',
    titre='Storytime : la livraison qui a chauffé, partie 3 (le dénouement)',
    hook='« Alors, comment ça s’est fini ? »',
    idee='Le dénouement, et la morale. Le livreur raconte comment il s’en est sorti, puis tire la leçon en une phrase (« depuis, j’appelle toujours avant d’arriver », « depuis, on écrit le montant sur le colis »). C’est le pont du large vers le précis : le spectateur venu pour l’histoire repart en sachant comment FS travaille.',
    decl=[('tt', 'Mer 21 h 00', 'Face caméra 45 à 60 s, « PARTIE 3/3 », la leçon écrite à l’écran à la fin'),
          ('ig', 'Mer 21 h 00', 'Reel, couverture « Storytime · 3/3 »'),
          ('fb', 'Sam 21 h 00', 'Les 3 parties montées en une seule vidéo de 2 à 3 minutes (Facebook aime les vidéos plus longues)')],
    brief=['Tiré de la même prise', 'Dernier plan : le livreur sourit, remet son casque, repart'],
    texte_ecran='« Partie 3/3 » · la leçon en une phrase · « Une autre histoire ? Dites-le en commentaire »',
    legende='Partie 3/3 : le dénouement.\n\nEt la leçon que [prénom] applique à chaque livraison depuis.\n\nVous voulez une autre histoire ? Dites-le en commentaire.',
    leg_plat='Facebook (vidéo complète) : « L’histoire complète de la livraison la plus chaude de [prénom]. Et vous, votre pire souvenir de livraison ? »',
    cta='Commenter « une autre »', kpi='Commentaires qui demandent une suite, abonnés, partages',
    sb='Dénouement et transformation : le guide montre sa méthode à travers l’histoire.',
    recycle='Si la série prend : une saison par semaine, un livreur par saison. La leçon de chaque saison devient un carrousel éducatif.', valider=STORY_REGLES[:2])

add(id='LU-4', d=0, pil='edu', et='Découverte', cible='Large (acheteurs et vendeurs)', el='Les méthodes de travail',
    qui='toi', tendance='Sketch de situation vécue', serie='Les clients de Yaoundé',
    titre='Sketch : le client qui négocie à la porte',
    hook='« Le colis est à 15 000 ? Ah non, on avait dit 10 000 ! »',
    idee='Un sketch de 20 à 30 secondes joué par l’équipe : le livreur arrive, le client tente de renégocier le prix devant la porte. Tout le monde a vécu cette scène, côté vendeur ou côté acheteur : c’est drôle, ça se partage. La chute donne la solution sans faire la leçon : « Le montant est écrit sur le colis, madame. » Pont vers le carrousel de midi (réflexe 4 : le montant exact).',
    decl=[('tt', 'Lun 12 h 00', 'Sketch 20 à 30 s, deux personnages, sous-titres'),
          ('ig', 'Lun 12 h 00', 'Reel')],
    brief=['Deux personnes de l’équipe : le livreur (polo FS) et le client (tenue de tous les jours)', 'Décor : un portail ou une entrée de maison', 'Gros plan final sur l’étiquette du colis avec le montant'],
    texte_ecran='Le dialogue en sous-titres · chute : « Le montant est écrit sur le colis. »',
    legende='Celui-là, on l’a tous rencontré 😂\n\nVendeurs : écrivez le montant exact sur le colis, et la discussion s’arrête là.',
    leg_plat='Ton camfranglais naturel bienvenu dans le dialogue. Commentaire épinglé : « Identifie le négociateur de ta famille. »',
    cta='Identifier quelqu’un', kpi='Partages, identifications, vues',
    sb='Le méchant (la discussion à la porte) mis en scène avec humour ; le plan arrive en une phrase.',
    recycle='Série « Les clients de Yaoundé » : un personnage par semaine (celui qui ne décroche pas, celui qui est « vers le carrefour », celui qui paie en petite monnaie).',
    valider=['Les deux acteurs sont d’accord pour être filmés'])

add(id='MA-4', d=1, pil='edu', et='Découverte', cible='Large', el='Les méthodes de travail',
    qui='toi', tendance='Sketch de situation vécue', serie='Les clients de Yaoundé',
    titre='Sketch : « Je suis vers le carrefour »',
    hook='« Allô ? Oui, je suis vers le carrefour. » (le livreur regarde autour de lui : il y en a quatre)',
    idee='Deuxième sketch de la série « Les clients de Yaoundé » : le client au téléphone donne des repères de plus en plus flous (« le carrefour », « à côté de la boutique », « là où il y a l’arbre »), le livreur tourne en rond. À midi on fait rire ; à 19 h, le tutoriel « l’adresse parfaite en 3 éléments » (MA-1) donne la solution.',
    decl=[('tt', 'Mar 12 h 00', 'Sketch 20 à 30 s, écran partagé client / livreur ou montage alterné'),
          ('ig', 'Mar 12 h 00', 'Reel')],
    brief=['Le client chez lui au téléphone, détendu', 'Le livreur sur sa moto à un vrai carrefour, qui regarde dans toutes les directions', 'Plan final : le livreur fixe la caméra, blasé'],
    texte_ecran='Les repères flous du client, un par un · chute : « La solution, ce soir 19 h. »',
    legende='« Je suis vers le carrefour. » Lequel ? 😩\n\nCe soir à 19 h : comment donner une adresse que le livreur trouve du premier coup.',
    leg_plat='Commentaire épinglé : « Le repère le plus flou qu’on vous ait donné ? »',
    cta='Commenter · s’abonner', kpi='Partages, commentaires, vues',
    sb='Le problème vécu, rendu drôle ; le tutoriel du soir apporte le plan.',
    recycle='Les meilleurs repères donnés en commentaire deviennent un « top 5 des repères les plus flous ».', valider=[])

add(id='ME-5', d=2, pil='pro', et='Intérêt', cible='Large, puis vendeurs', el='Les produits et services',
    qui='toi', tendance='Sketch avant / après',
    titre='Sketch : la vendeuse qui ferme sa boutique pour livrer',
    hook='« Je reviens dans 5 minutes. » (elle ferme sa boutique… pour 2 heures)',
    idee='La seule publicité de la semaine en format large : un sketch avant / après. Avant : la vendeuse ferme sa boutique, part livrer, revient trempée, un client est parti. Après : elle écrit sur WhatsApp, le livreur FS passe, elle continue de servir. Drôle, rapide, et l’offre est comprise sans un mot de vente.',
    decl=[('tt', 'Mer 12 h 00', 'Sketch 25 à 35 s, « AVANT / APRÈS » à l’écran'),
          ('ig', 'Mer 12 h 00', 'Reel'),
          ('fb', 'Jeu 18 h 30', 'Vidéo native + offre et WhatsApp dans la légende')],
    brief=['Une vendeuse (équipe ou cliente qui accepte) dans une vraie boutique', 'Avant : pancarte « je reviens », course à pied ou en moto-taxi, retour épuisée', 'Après : message WhatsApp, livreur FS qui récupère le colis, elle sert un client'],
    texte_ecran='« AVANT » · « APRÈS » · fin : « Tu vends. On livre. WhatsApp ' + WA + ' »',
    legende='Avant / après 😅\n\nTu vends, on livre : on passe chercher tes colis, on livre partout à Yaoundé, on encaisse pour toi.\n\nWhatsApp : ' + WA + '.',
    leg_plat='',
    cta='WhatsApp ' + WA, kpi='Vues, partages, messages WhatsApp',
    sb='Héros : la vendeuse. Méchant : la boutique fermée. Guide : FS. Réussite : elle reste à sa boutique.',
    recycle='Version restaurant (le cuisinier qui livre lui-même) la semaine suivante.', valider=['Accord de la vendeuse et du lieu'])

add(id='JE-4', d=3, pil='exp', et='Découverte', cible='Large', el='Les méthodes de travail · Les collaborateurs',
    qui='toi', tendance='POV (point de vue)',
    titre='POV : tu es livreur à Yaoundé le 24 décembre',
    hook='« POV : tu es livreur à Yaoundé le 24 décembre. »',
    idee='Format « POV » filmé à la première personne : la caméra est le livreur. Les bouchons, le téléphone qui sonne sans arrêt, le client qui « arrive dans 5 minutes », le marché bondé, puis un client qui dit merci. Drôle et vrai à la fois, très partageable la veille de Noël.',
    decl=[('tt', 'Jeu 12 h 00', 'Vidéo 20 à 30 s en vue subjective, texte à l’écran'),
          ('ig', 'Jeu 12 h 00', 'Reel')],
    brief=['Téléphone tenu à hauteur des yeux ou fixé sur le casque (moto à l’arrêt pour la sécurité)', 'Plans : bouchon, téléphone qui vibre, portail fermé, marché, sourire d’un client'],
    texte_ecran='« POV : tu es livreur à Yaoundé le 24 décembre » · une ligne par situation',
    legende='POV : tu es livreur à Yaoundé le 24 décembre 🎄\n\nSoyez gentils avec vos livreurs aujourd’hui.',
    leg_plat='', cta='Partager', kpi='Vues, partages',
    sb='On fait vivre le métier de l’intérieur : empathie pour le guide.',
    recycle='POV du 31 décembre, POV de la rentrée.', valider=['Aucune prise de vue en roulant (sécurité)'])

add(id='VE-3', d=4, pil='exp', et='Découverte', cible='Large', el='Les éléments différenciants · Les méthodes de travail',
    qui='toi', tendance='Jeu « Devine »',
    titre='Devine le quartier avec ce repère',
    hook='« Si tu trouves ce quartier, tu es un vrai Yaoundéen. »',
    idee='Un jeu qui joue sur la fierté locale : le livreur montre 3 repères réels (un portail, un carrefour, une enseigne connue) et demande de deviner le quartier en commentaire avant la réponse. Ça fait commenter en masse, et ça montre sans le dire que nos livreurs connaissent la ville par cœur.',
    decl=[('tt', 'Ven 12 h 00', 'Vidéo 20 s, compte à rebours de 3 s avant chaque réponse'),
          ('ig', 'Ven 12 h 00', 'Reel'),
          ('fb', 'Sam 12 h 00', 'Version photo : un repère, « Quel quartier ? Réponse demain »')],
    brief=['3 repères connus mais pas évidents, filmés de jour', 'Le livreur face caméra qui pose la question, puis la réponse'],
    texte_ecran='« Repère 1 : … » · « Quel quartier ? » · 3, 2, 1 · la réponse',
    legende='Si tu trouves les 3, tu es un vrai Yaoundéen. Réponds en commentaire AVANT la fin 👀',
    leg_plat='Répondre à chaque bonne réponse ; un épisode par semaine si ça prend.',
    cta='Commenter', kpi='Commentaires, vues, partages', sb='Le guide montre sa connaissance du terrain, sous forme de jeu.',
    recycle='Série hebdomadaire « Devine le quartier » ; un épisode dans chaque grand quartier livré.', valider=[])

add(id='SA-4', d=5, pil='pre', et='Découverte', cible='Large, puis vendeurs', el='Les témoignages clients',
    qui='toi', tendance='Micro-trottoir',
    titre='Micro-trottoir au marché : « Comment vous livrez vos clients ? »',
    hook='« Vous vendez au marché. Vos clients en ligne, vous les livrez comment ? »',
    idee='Un micro-trottoir chez les commerçants d’un marché de Yaoundé : on leur demande comment ils livrent, leur pire souvenir, ce qu’ils voudraient. Les vraies réponses, drôles ou sincères, intéressent tout le monde. Si des clients FS sont parmi eux, ils parlent de leur expérience : c’est de la preuve sociale spontanée.',
    decl=[('tt', 'Sam 12 h 00', 'Montage 30 à 45 s des meilleures réponses'),
          ('ig', 'Sam 12 h 00', 'Reel'),
          ('fb', 'Dim 18 h 30', 'Version longue 1 à 2 min')],
    brief=['À tourner dès mardi ou mercredi (les marchés sont pleins avant Noël)', 'Micro à main avec bonnette ou micro-cravate, le journaliste en polo FS', '3 questions : « Vous livrez comment ? » · « Votre pire souvenir de livraison ? » · « Ce qui vous aiderait ? »', 'Accord oral filmé de chaque personne'],
    texte_ecran='La question en haut de l’écran · prénom et ce qu’il vend sous chaque personne',
    legende='On est allés demander aux commerçants du marché comment ils livrent leurs clients. Les réponses 😂👇',
    leg_plat='', cta='Commenter · partager', kpi='Vues, partages, commentaires',
    sb='Les héros parlent de leur problème avec leurs mots.', recycle='Série mensuelle, un marché différent à chaque fois.', valider=['Accord de chaque personne filmée'])

add(id='DI-3', d=6, pil='exp', et='Découverte', cible='Large', el='Les méthodes de travail',
    qui='toi', tendance='Vidéo « satisfaisante » sans parole',
    titre='Préparer les colis du matin, en vidéo apaisante',
    hook='(aucun mot : le son des scotchs, des étiquettes, des sacs qu’on ferme)',
    idee='Une vidéo sans parole, très regardée jusqu’au bout : la préparation des colis du matin filmée de près, au son. Étiquettes, scotch, sacs rangés, motos qui démarrent. Elle plaît à tout le monde et montre le soin apporté à chaque colis.',
    decl=[('tt', 'Dim 12 h 00', 'Vidéo 15 à 25 s, son naturel, plans serrés'),
          ('ig', 'Dim 12 h 00', 'Reel')],
    brief=['Plans très serrés et stables : étiquette qu’on colle, scotch, colis rangé dans le sac, fermeture éclair, clé de moto', 'Pas de musique : le son naturel, bien net'],
    texte_ecran='Aucun, ou une seule ligne : « Chaque colis, chaque matin. »',
    legende='Chaque colis, chaque matin. 🔊 Mets le son.',
    leg_plat='', cta='S’abonner', kpi='Visionnage complet, vues',
    sb='Le soin rendu visible.', recycle='Version hebdomadaire courte ; plans réutilisés dans toutes les vidéos de marque.', valider=[])

# ============================================================ NOUVEAU CONTENU (v3)
add(id='3P', d=4, pil='edu', et='Découverte', cible='Large (tous ceux qui se font livrer)', el='Les méthodes de travail · Les bénéfices pour les clients',
    qui='toi', tendance='Face caméra humoristique « 3 phrases à ne jamais dire »', serie='Les clients de Yaoundé',
    titre='3 phrases à ne jamais dire à ton livreur (et quoi dire à la place)',
    hook='« Il y a 3 phrases qu’un livreur ne veut plus jamais entendre. »',
    idee='Un livreur, face caméra, avec humour et sans méchanceté : trois phrases que tout le monde a déjà dites, ce qu’elles provoquent vraiment, et la bonne version. Ça parle à tous ceux qui se font livrer (le plus large public possible), ça fait rire, et chacun repart avec un bon réflexe. Parfait pour le jour de Noël, où l’on scrolle beaucoup.',
    decl=[('tt', 'Ven 12 h 00', 'Face caméra 30 à 40 s, chaque phrase en gros à l’écran, puis la bonne version'),
          ('ig', 'Ven 12 h 00', 'Reel'),
          ('fb', 'Sam 7 h 30', 'Vidéo native')],
    brief=['Livreur face caméra, assis sur sa moto, ton complice', 'Pour chaque phrase : une mimique ou un plan de coupe (il attend, il regarde sa montre, il appelle dans le vide)'],
    texte_ecran='1. « J’arrive dans 5 minutes » → « Je suis disponible à partir de 15 h » · 2. « Laisse ça au gardien » → « J’ai prévenu le gardien, voici son numéro » · 3. « Appelle-moi quand tu es devant » (et le téléphone reste dans le sac) → « Mon téléphone est à côté de moi »',
    legende='3 phrases qu’un livreur ne veut plus jamais entendre 😅\n\nEt la bonne version, pour être livré du premier coup.\n\nLaquelle tu as déjà dite ? Sois honnête 👇',
    leg_plat='Commentaire épinglé : « Identifie celui qui "arrive dans 5 minutes" depuis 2019. »',
    cta='Commenter · identifier quelqu’un', kpi='Partages, commentaires, vues',
    sb='Le problème (le client injoignable) mis en scène avec humour ; la bonne version est le plan.',
    recycle='Chaque phrase devient un mini-sketch séparé en janvier ; version « 3 phrases à ne jamais dire à ton client » pour les vendeurs.',
    valider=['Les 3 phrases à confirmer avec les livreurs (celles qu’ils entendent vraiment)'])

# ============================================================ LA SEMAINE (v3) : 21 contenus, 3 par jour, humain / expertise / éducation en alternance
# Surtout du large public (16), quelques contenus précis (5). Le storytime occupe le créneau de 21 h du lundi au mercredi.
# (ancien id, nouvel id, jour, pilier, portée, étape, déclinaisons ; None = garder celles de la fiche)
SEMAINE = [
    ('LU-4', 'LU-1', 0, 'edu', 'Large', 'Découverte', [('tt', 'Lun 12 h 00', 'Sketch 20 à 30 s, deux personnages, sous-titres'), ('ig', 'Lun 12 h 00', 'Reel'), ('fb', 'Lun 18 h 30', 'Vidéo native')]),
    ('LU-1', 'LU-2', 0, 'exp', 'Large', 'Découverte', None),
    ('LU-5', 'LU-3', 0, 'hum', 'Large', 'Découverte', None),
    ('VE-3', 'MA-1', 1, 'exp', 'Large', 'Découverte', [('tt', 'Mar 12 h 00', 'Vidéo 20 s, compte à rebours de 3 s avant chaque réponse'), ('ig', 'Mar 12 h 00', 'Reel'), ('fb', 'Mer 9 h 00', 'Version photo : un repère, « Quel quartier ? Réponse ce soir »')]),
    ('LU-2', 'MA-2', 1, 'edu', 'Précis', 'Intérêt', [('ig', 'Mar 18 h 30', 'Carrousel 7 slides 1080 × 1350'), ('fb', 'Mar 18 h 30', 'Même carrousel, légende plus locale + question en fin de texte')]),
    ('MA-5', 'MA-3', 1, 'hum', 'Large', 'Découverte', None),
    ('MA-4', 'ME-1', 2, 'edu', 'Large', 'Découverte', [('tt', 'Mer 12 h 00', 'Sketch 30 à 40 s, la solution en 3 éléments à la fin'), ('ig', 'Mer 12 h 00', 'Reel'), ('fb', 'Jeu 18 h 30', 'Vidéo native')]),
    ('ME-1', 'ME-2', 2, 'exp', 'Large', 'Découverte', [('tt', 'Mer 19 h 00', 'Montage rapide 30 s sur un son tendance, heures affichées à l’écran'), ('ig', 'Mer 19 h 30', 'Reel'), ('fb', 'Jeu 7 h 30', 'Vidéo native')]),
    ('ME-6', 'ME-3', 2, 'hum', 'Large', 'Intérêt', None),
    ('JE-4', 'JE-1', 3, 'exp', 'Large', 'Découverte', [('tt', 'Jeu 9 h 00', 'Vidéo 20 à 30 s en vue subjective, texte à l’écran'), ('ig', 'Jeu 9 h 00', 'Reel')]),
    ('JE-2', 'JE-2', 3, 'edu', 'Précis', 'Intérêt', [('fb', 'Jeu 12 h 30', 'Carrousel 5 slides'), ('ig', 'Jeu 12 h 30', 'Carrousel 5 slides')]),
    ('JE-1', 'JE-3', 3, 'hum', 'Large', 'Découverte', None),
    ('VE-1', 'VE-1', 4, 'hum', 'Large', 'Fidélisation', [('tt', 'Ven 10 h 00', 'Vidéo 20 s : chaque livreur dit « Joyeux Noël » face caméra, un plan chacun'), ('ig', 'Ven 10 h 00', 'Carte de vœux : photo d’équipe en cadre + message, et la vidéo en Reel'), ('fb', 'Ven 10 h 00', 'Carte de vœux + vidéo, légende longue de remerciement')]),
    ('3P', 'VE-2', 4, 'edu', 'Large', 'Découverte', None),
    ('DI-2', 'VE-3', 4, 'exp', 'Large', 'Découverte', [('tt', 'Ven 19 h 00', 'Vidéo 25 à 35 s, objets posés un par un, vue du dessus'), ('ig', 'Ven 19 h 30', 'Reel'), ('fb', 'Sam 18 h 30', 'Vidéo native')]),
    ('SA-2', 'SA-1', 5, 'exp', 'Précis', 'Confiance', [('ig', 'Sam 9 h 00', 'Carrousel 6 slides'), ('fb', 'Sam 9 h 00', 'Carrousel 6 slides')]),
    ('SA-1', 'SA-2', 5, 'edu', 'Large', 'Découverte', [('tt', 'Sam 12 h 00', 'Face caméra 40 à 50 s, 3 chiffres à l’écran'), ('ig', 'Sam 12 h 00', 'Reel'), ('fb', 'Dim 7 h 30', 'Vidéo native')]),
    ('SA-4', 'SA-3', 5, 'hum', 'Large', 'Découverte', [('tt', 'Sam 19 h 00', 'Montage 30 à 45 s des meilleures réponses'), ('ig', 'Sam 19 h 30', 'Reel'), ('fb', 'Dim 18 h 30', 'Version longue 1 à 2 min')]),
    ('DI-1', 'DI-1', 6, 'edu', 'Précis', 'Fidélisation', None),
    ('MA-2', 'DI-2', 6, 'hum', 'Précis', 'Confiance', [('ig', 'Dim 17 h 00', 'Post 1080 × 1350 (portrait + citation)'), ('fb', 'Dim 17 h 00', 'Même visuel, légende qui raconte le livreur en 4 ou 5 lignes')]),
    ('DI-3', 'DI-3', 6, 'exp', 'Large', 'Découverte', [('tt', 'Dim 19 h 00', 'Vidéo 15 à 25 s, son naturel, plans serrés'), ('ig', 'Dim 19 h 30', 'Reel')]),
]

# Retouches de texte liées au nouvel ordre de la semaine
PATCH = {
    'LU-4': dict(idee='Un sketch de 20 à 30 secondes joué par l’équipe : le livreur arrive, le client tente de renégocier le prix devant la porte. Tout le monde a vécu cette scène, côté vendeur ou côté acheteur : c’est drôle, ça se partage. La chute donne la solution sans faire la leçon : « Le montant est écrit sur le colis, madame. » C’est le premier épisode de la série de sketchs « Les clients de Yaoundé ».'),
    'LU-2': dict(recycle='Chaque réflexe devient une story « Le réflexe du jour » ; le réflexe 2 est mis en scène dans le sketch de mercredi.'),
    'MA-4': dict(idee='Deuxième sketch de la série « Les clients de Yaoundé » : le client au téléphone donne des repères de plus en plus flous (« le carrefour », « à côté de la boutique », « là où il y a l’arbre »), le livreur tourne en rond. Chute : le livreur se tourne vers la caméra et donne la solution en 3 éléments (un repère qu’on voit, un numéro qui répond, une localisation WhatsApp). On rit, puis on apprend, dans la même vidéo.',
                 texte_ecran='Les repères flous du client, un par un · chute : « 1. un repère qu’on voit · 2. un numéro qui répond · 3. une localisation »',
                 legende='« Je suis vers le carrefour. » Lequel ? 😩\n\nPour être livré du premier coup : un repère qu’on voit, un numéro qui répond, une localisation.\n\nEnvoie ça à celui qui est toujours « vers le carrefour ».',
                 recycle='Les meilleurs repères donnés en commentaire deviennent un « top 5 des repères les plus flous ».'),
    'VE-3': dict(legende='Si tu trouves les 3, tu es un vrai Yaoundéen. Réponds en commentaire AVANT la fin 👀', titre='Devine le quartier avec ce repère'),
    'SA-4': dict(sb='Les gens parlent de livraison avec leurs mots : l’humain d’abord, FS au micro.', titre='Micro-trottoir au marché : « Ton pire souvenir de livraison ? »',
                 hook='« Vous vendez au marché. Votre pire souvenir de livraison ? »'),
    'MA-2': dict(legende='Il s’appelle [prénom]. Il connaît [quartier] mieux que personne.\n\n« [sa phrase] »\n\nDerrière chaque colis, il y a quelqu’un qui le porte. Cette semaine, vous les avez vus sur la route ; aujourd’hui, on vous présente l’un d’eux.'),
}

LIB = {c['id']: c for c in C}
C = []
for old, new, d, pil, portee, et, decl in SEMAINE:
    c = dict(LIB[old], **PATCH.get(old, {}))
    c.update(id=new, d=d, pil=pil, portee=portee, et=et)
    if decl:
        c['decl'] = decl
    c.setdefault('serie', '')
    C.append(c)
for p in ('pre', 'pro'):
    PILIERS.pop(p)
for k in PILIERS:
    PILIERS[k]['part'] = 33

# ============================================================ STORIES (couche conversion, tous les jours)
STORIES = [
    dict(d=0, matin='Photo du livreur qui se prépare (LU-2, plan 2)', midi='Sondage « Tu as déjà vécu ça ? » sous le sketch (LU-1)', soir='« Partie 1 ce soir 21 h » + rappel (LU-3), lien WhatsApp en dernière story'),
    dict(d=1, matin='Un repère en photo : « Quel quartier ? » (MA-1)', midi='Le réflexe du jour (MA-2, réflexe 1) + sticker « Enregistrer »', soir='« Partie 2 ce soir 21 h » (MA-3)'),
    dict(d=2, matin='« Le jour le plus chargé » : 3 photos de la matinée', midi='Quiz « Lequel de ces repères est le plus clair ? » (ME-1)', soir='« Le dénouement ce soir 21 h » (ME-3)'),
    dict(d=3, matin='Départ des tournées du 24', midi='Les 3 questions à poser au client (JE-2), une par story', soir='Dernier colis de l’année, photo + « merci », lien WhatsApp'),
    dict(d=4, matin='Carte de vœux (VE-1)', midi='Sondage « Tu l’as déjà dite, cette phrase ? » (VE-2)', soir='Sticker « Ton plus beau cadeau livré cette année ? »'),
    dict(d=5, matin='Une slide du bilan par story (SA-1)', midi='Question « Laquelle de ces erreurs t’est déjà arrivée ? » (SA-2)', soir='Coulisses : la base rangée après la semaine'),
    dict(d=6, matin='Une action de DI-1 par story', midi='Sticker question « Qu’est-ce qui a coincé en décembre ? »', soir='« On reste là en janvier » + lien WhatsApp'),
]

C.sort(key=lambda c: (c['d'], c['id']))

json.dump(dict(piliers=PILIERS, etapes=ETAPES, plateformes=PLATEFORMES, qui=QUI, jours=JOURS, contenus=C, stories=STORIES, wa=WA),
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'planning.json'), 'w'), ensure_ascii=False, indent=1)

# Contrôle de la répartition demandée
from collections import Counter
n = Counter(c['pil'] for c in C)
print(len(C), 'contenus :', ', '.join(f"{PILIERS[k]['nom']} {n[k]}" for k in PILIERS))
print('Alternance :', ' | '.join(''.join(PILIERS[c['pil']]['nom'][0] for c in C if c['d'] == d) for d in range(7)))
print('Portée :', dict(Counter(c['portee'] for c in C)))
print('Qui :', dict(Counter(c['qui'] for c in C)))
print('Publications :', dict(Counter(p for c in C for p, *_ in c['decl'])))
