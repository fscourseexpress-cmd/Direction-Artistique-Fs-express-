# Content planning FS Express, semaine du lundi 21 au dimanche 27 décembre 2026 (TikTok, Instagram, Facebook). Version 4.2 (VSL reçue le 17 ; découverte en 5 formats).
# Construit à partir des inspirations envoyées le 17 décembre et de la page « Stratégie de contenu ».
# python3 plan.py écrit planning.json, lu par build.py (page) et suivi.py (tableau de suivi).
# (La version 3 est gardée dans plan_v3.py / build_v3.py / template_v3.html.)
import json, os, re
from collections import Counter

WA = '687 53 53 73'

GROUPES = {
    'Découverte': dict(part=60, couleur='#1690C1', fin='decouverte',
                       role='Pousser n’importe qui à venir sur nos pages : sketchs, trends, storytime, coulisses. On divertit, la carte de fin dit qui on est. Tout TikTok est ici.'),
    'Nurturing': dict(part=25, couleur='#0A3D57', fin='nurturing',
                      role='Expliquer FS un bloc de la VSL à la fois : comment ça marche, le stockage, le suivi, notre force. Instagram et Facebook seulement. Utile, court, peu de texte.'),
    'Conversion': dict(part=15, couleur='#93241E', fin='conversion',
                       role='Faire écrire : les témoignages d’abord, puis résultats, dernier appel, offres. Un seul geste demandé : WhatsApp.'),
}
FIN = {'decouverte': '« Tu vends en ligne ? On livre tes colis partout à Yaoundé. »',
       'nurturing': '« Une question ? Tarifs, zones, fonctionnement : on te répond. »',
       'conversion': '« Prêt à essayer ? Envoie ta première livraison maintenant. »'}

PILIERS = {
    'hum': dict(nom='Humain', couleur='#93241E'),
    'exp': dict(nom='Expertise', couleur='#0A3D57'),
    'edu': dict(nom='Éducation', couleur='#1690C1'),
}

PLATEFORMES = {
    'tt': dict(nom='TikTok', role='Découverte seulement : divertir le grand public', kpi='Vues, partages, abonnés gagnés'),
    'ig': dict(nom='Instagram', role='Crédibilité et éducation', kpi='Enregistrements, partages, visites du profil'),
    'fb': dict(nom='Facebook', role='Proximité et vente', kpi='Commentaires, messages WhatsApp'),
}

QUI = {'moi': 'Visuel créé par Claude (charte FS)', 'toi': 'Tourné par l’équipe', 'mix': 'Images de l’équipe, mise en page par Claude'}

JOURS = [
    dict(n='Lundi 21', fil='On se présente en riant'),
    dict(n='Mardi 22', fil='L’équipe joue le jeu'),
    dict(n='Mercredi 23', fil='Nos clients préférés'),
    dict(n='Jeudi 24', fil='La veille de Noël'),
    dict(n='Vendredi 25', fil='Joyeux Noël'),
    dict(n='Samedi 26', fil='Ce qu’on fait, en vrai'),
    dict(n='Dimanche 27', fil='Une journée avec nous'),
]

# Les inspirations envoyées : verdict et ce qu’on en garde
INSPI = [
    dict(k='I11', nom='« POV : tu as recruté un Gen Z »', compte='MGL Logistics', stats='176,7 K j’aime · 11,6 K partages', verdict='Plus tard',
         pourquoi='Le meilleur de la série : le choc des générations au travail. Tout le monde a un collègue Gen Z, ou en est un. Énormément de partages.',
         fs='« POV : tu as recruté un livreur Gen Z » : écouteurs, danse, selfie avec le colis… mais il livre parfaitement. Gardé pour une semaine où on fait des POV.', ids=[]),
    dict(k='I1', nom='« Qui est le plus susceptible de… »', compte='SudContractors', stats='14,2 K j’aime · 670 enregistrements', verdict='Oui',
         pourquoi='Un jeu d’équipe très simple : une question, les collègues avancent d’un pas. On découvre les personnalités, on rit. Aucun texte à lire.',
         fs='L’équipe FS en rang : « Qui est le plus susceptible de se perdre à Mvog-Mbi ? ». Peut devenir une série.', ids=['MA-1']),
    dict(k='I6', nom='« Garde-moi l’article, je paie la semaine prochaine / Moi : »', compte='cogent_kitchengadgets', stats='3 K j’aime · 3,9 K enregistrements', verdict='Plus tard',
         pourquoi='Le mème du vendeur : la phrase du client en haut, une grimace en réponse. Tous les vendeurs se reconnaissent, et ce sont eux qu’on vise.',
         fs='« Client : Livre d’abord, je te paie demain » / « Le livreur FS : » + grimace. En légende : paiement à la réception, argent reversé sous 24 h. Le message passe cette semaine par le micro-trottoir MA-2.', ids=[]),
    dict(k='I5', nom='« Regarde, c’est notre client préféré ! »', compte='The Legend Hanoi Hotel', stats='5,7 K j’aime · 2,5 K enregistrements', verdict='Oui',
         pourquoi='Une tendance de 7 secondes : l’équipe pointe la caméra comme si celui qui regarde était le client chouchou. Flatteur, drôle, on tague un ami.',
         fs='Les livreurs pointent la caméra : « notre client préféré, celui qui donne un vrai repère ! »', ids=['ME-1']),
    dict(k='I10', nom='« Quand il est 17 h au bureau »', compte='AMLine Tanzania', stats='212 j’aime', verdict='Oui, à l’envers',
         pourquoi='Une situation que tout le monde connaît, une seule action, zéro dialogue. Retournée, elle devient plus drôle et plus FS.',
         fs='« Quand un client écrit à 16 h 59 le 24 : “tu peux encore passer ?” » : le livreur remet son casque en un geste.', ids=['JE-1']),
    dict(k='I3', nom='« Je veux envoyer un colis dimanche »', compte='SendMate', stats='58 j’aime', verdict='Oui, pour informer',
         pourquoi='Un mini-sketch client / employé qui fait passer une info pratique (les jours d’ouverture) avec humour, au lieu d’une affiche « Horaires ».',
         fs='« Tu peux livrer le 25 à 22 h ? », la réaction du livreur, puis nos vrais horaires des fêtes.', ids=['JE-2']),
    dict(k='I8', nom='« Pour que nos clients commencent leurs achats de Noël tôt »', compte='Courier Jamaica', stats='476 j’aime', verdict='Oui, version légère',
         pourquoi='Une employée en tenue, un son de Noël tendance, un message de saison. Peu d’engagement, mais facile, souriant et dans le moment.',
         fs='Le 25 : chaque livreur dit ce qu’il veut pour Noël (« un client qui répond au premier appel »).', ids=['VE-1']),
    dict(k='I2', nom='« Qu’est-ce qu’on fait le mieux ? »', compte='Whoosh', stats='75 j’aime · 139 enregistrements', verdict='Oui, pour expliquer',
         pourquoi='Peu de j’aime mais près de deux fois plus d’enregistrements : c’est jugé utile. Une personne, les services qui s’empilent en étiquettes, un son.',
         fs='Une personne de FS face caméra, nos vrais services en étiquettes blanches, police Archivo.', ids=['SA-1']),
    dict(k='I9', nom='Grille de tarifs sur une vidéo drôle', compte='ComeCarry Logistics', stats='431 j’aime', verdict='Plus tard, avec les vrais tarifs',
         pourquoi='Bonne idée : l’info utile (les prix par quartier) posée sur une scène qui fait sourire. Mais leur grille est chargée et la vidéo est générée par IA : on fait plus simple et réel.',
         fs='Une vraie scène du dépôt, puis une grille claire aux couleurs FS. Seulement avec les vrais prix : décalé à la semaine où on les a.', ids=[]),
    dict(k='I7', nom='« Fais juste ce qui te met à l’aise »', compte='TechXplo', stats='407 j’aime · 509 enregistrements', verdict='Plus tard',
         pourquoi='Humour de bureau bien filmé, mais le ressort est flou sans le son. Ça marche mieux quand le compte a déjà ses personnages.',
         fs='À garder pour quand nos personnages (le livreur Gen Z, le chef) seront connus.', ids=[]),
    dict(k='I4', nom='T-shirts Unwonted', compte='Ceebre', stats='198,7 K j’aime · 91,9 K enregistrements', verdict='Vidéo à voir',
         pourquoi='Gros succès, mais la capture ne montre qu’une image floue : je ne vois pas le concept. Envoie-moi la vidéo ou décris-la.',
         fs='Si c’est un emballage filmé comme une pub : « la préparation d’un colis FS, version cinéma ».', ids=[]),
    dict(k='I12', nom='Le livreur en 3D qui lève le pouce', compte='banque d’images Designi', stats='', verdict='Oui, en HD sous licence',
         pourquoi='Personnage expressif, il donnerait de l’énergie aux cartes de fin. L’image envoyée est un aperçu filigrané, sur faux fond, en basse définition.',
         fs='Une carte de fin « mascotte », casquette bleu FS, polo rouge FS, dès que tu as le PNG en HD.', ids=[]),
]

# La VSL du client (reçue le 17 décembre) : chaque bloc devient un contenu nurturing
VSL = [
    dict(b='Qui sommes-nous', t='0:00 – 0:04', txt='FS Express, une entreprise de livraison basée à Yaoundé.',
         ids=[], suite='Déjà porté par toutes les cartes de fin.'),
    dict(b='Comment ça marche', t='0:04 – 0:20',
         txt='Tout commence par un groupe WhatsApp créé avec vous. Vous y envoyez vos commandes, on les confirme. Un livreur récupère le colis et le livre à votre client. Votre client paie à la réception. Et votre argent vous est reversé sous 24 heures.',
         ids=['LU-2', 'MA-2', 'DI-1'], suite='Plus tard : un Reel « ton premier jour avec FS », du groupe WhatsApp au reversement.'),
    dict(b='Le stockage', t='0:20 – 0:28',
         txt='Vous pouvez aussi déposer vos produits dans notre entrepôt. Ils y sont gardés en sécurité. À chaque commande, le colis est préparé et part directement chez votre client. Plus besoin de vous déplacer.',
         ids=['SA-3', 'SA-1'], suite='Plus tard : carrousel « Ton stock chez nous » en fiche produit.'),
    dict(b='Le suivi', t='0:28 – 0:33', txt='Pendant la journée, vous savez où en sont vos livraisons. Le soir, un rapport complet vous est envoyé.',
         ids=['LU-2', 'SA-1', 'DI-1'], suite='Semaine du 28 : « Le rapport du soir », avec un vrai rapport, noms et numéros floutés.'),
    dict(b='Notre force', t='0:33 – 0:40',
         txt='Plus de 50 livreurs partenaires dans la ville. Ils sont identifiés, immatriculés et autorisés à circuler. Résultat : une livraison en moins d’une heure en moyenne.',
         ids=['LU-2', 'SA-1'], suite='Semaine du 28 : « 50 livreurs, un seul numéro », photo d’équipe et badges. Le « moins d’une heure en moyenne » seulement si tu le valides.'),
    dict(b='Signature', t='0:40 – 0:45', txt='FS Express. Vous vendez, on s’occupe du reste.',
         ids=[], suite='À trancher avec « Vous vendez. On livre. » : lequel garde-t-on comme slogan ?'),
]

# Les 5 formats de découverte retenus pour la semaine (choix du client, 17 décembre)
FORMATS = [('Micro-trottoir', 'Une question dans la rue, de vraies réponses.'), ('Jeu d’équipe', 'Les livreurs jouent, on découvre leurs personnalités.'),
           ('Trend du moment', 'Un son ou un geste populaire, joué par l’équipe.'), ('Storytime', 'Une vraie histoire de livreur, en 3 épisodes.'),
           ('Un jour avec', 'Une journée de travail en 45 s.')]

# Les règles de carrousel tirées des captures Instagram
CARROUSEL_REGLES = [
    ('La première slide décide de tout', 'Un problème ou une promesse en 6 mots maximum, et une image forte. Pas de « 5 conseils pour… ».'),
    ('On lit en Z', 'Titre en haut à gauche, image au centre, info en bas : l’œil suit un chemin, jamais un désordre de blocs.'),
    ('Un fil clair', 'Le problème en accroche, l’intérêt qui monte, l’info en schéma, un exemple, un seul appel à l’action.'),
    ('Comme une fiche produit', 'Le service présenté comme un produit : une slide héros, des avantages en icônes, le mode d’emploi, pour qui.'),
    ('Peu de texte', '12 mots maximum par slide. Si ça ne tient pas, c’est deux slides. Les icônes parlent à la place des phrases.'),
]

STORY_REGLES = ['L’histoire est vraie et racontée par le livreur, avec ses mots. On l’aide à la structurer, on ne l’écrit pas à sa place.',
                'Le client n’est jamais reconnaissable. On rit de la situation, jamais de la personne.',
                'La fin montre comment le livreur a géré : calme, appel, solution.']

C = []


def add(**k):
    for f in ('slides', 'brief', 'valider'):
        k.setdefault(f, [])
    k.setdefault('carrousel', '')
    k.setdefault('serie', '')
    k.setdefault('texte_ecran', '')
    k.setdefault('fmt', '')
    k['portee'] = 'Large' if k['et'] == 'Découverte' else 'Précis'
    C.append(k)


# ============================================================ LUNDI 21
add(id='LU-1', d=0, pil='hum', et='Découverte', qui='toi', inspi='Format micro-trottoir', serie='Micro-trottoir', fmt='Micro-trottoir',
    titre='Micro-trottoir : « Le pire repère qu’on t’a donné ? »', el='Les collaborateurs · Les méthodes de travail',
    pourquoi='Le format de rue qui parle à tout le monde à Yaoundé : chacun a déjà donné ou reçu un repère impossible. On fait rire avec de vraies réponses, et on se fait connaître par le micro au logo FS.',
    inspirer='Le rire de la reconnaissance (« c’est exactement ça ») et l’envie de commenter avec son propre pire repère.',
    hook='Le livreur tend le micro, première seconde : « C’est quoi le pire repère qu’on t’a donné ? »',
    idee='Un livreur FS en polo, micro à la main, interroge 6 à 8 passants dans un marché ou un carrefour animé. On garde les 4 ou 5 réponses les plus drôles, coupées serré. Dernier plan : le livreur à la caméra : « Et toi, c’est quoi ton repère ? »',
    decl=[('tt', 'Lun 12 h 00', 'Micro-trottoir 30 à 40 s, sous-titres'), ('ig', 'Lun 12 h 00', 'Reel'), ('fb', 'Lun 18 h 30', 'Vidéo native')],
    brief=['Un livreur à l’aise pour aborder les gens, polo FS, micro (même un micro-cravate) avec le logo si possible', 'Un lieu animé et sûr : marché, carrefour, à pied', '6 à 8 personnes interrogées, on en garde 4 ou 5', 'Carte de fin Découverte'],
    texte_ecran='La question en haut, en permanence · sous-titres',
    legende='On a demandé aux gens de Yaoundé le pire repère qu’on leur a donné 😂\n\nEt toi ? Écris-le en commentaire.\n\nOn livre tes colis partout à Yaoundé : WhatsApp ' + WA,
    fin='decouverte', cta='Commenter · S’abonner', kpi='Commentaires, partages, abonnés gagnés',
    valider=['Toujours demander l’accord de la personne avant de filmer, et le faire dire face caméra (« oui, tu peux publier »)', 'Pas de mineurs, pas de plaque ni de visage en arrière-plan sans accord', 'On publie les vraies réponses : on ne souffle rien, on ne fait pas jouer'])

add(id='LU-2', d=0, pil='edu', et='Nurturing', qui='moi', inspi='Carrousel « fiche produit »', carrousel='mode-emploi',
    titre='Carrousel : FS Express, mode d’emploi', el='Les produits et services · VSL « Comment ça marche »',
    pourquoi='Ceux qui découvrent FS par les vidéos doivent comprendre en 10 secondes ce qu’on fait. On présente le service comme un produit, sans phrase longue.',
    inspirer='« J’ai compris, c’est simple. » L’envie d’enregistrer pour plus tard.',
    hook='Slide 1 : « Tu vends. On livre. »',
    idee='Le bloc « Comment ça marche » de la VSL, en fiche produit : une slide héros, ce qu’on fait en 4 icônes, les 3 étapes, ton argent sous 24 h, ce que tu reçois (suivi, rapport du soir, livreurs identifiés), l’appel. 12 mots maximum par slide.',
    decl=[('ig', 'Lun 18 h 30', 'Carrousel 6 slides 1080 × 1350'), ('fb', 'Mar 9 h 00', 'Même carrousel')],
    slides=['Tu vends. On livre.', 'On récupère · On livre · On encaisse · On garde ton stock', '3 étapes : ton groupe WhatsApp, tu commandes et on confirme, on récupère et on livre',
            'Ton client paie à la réception. Ton argent, sous 24 h.', 'Suivi dans la journée · Rapport chaque soir · Livreurs identifiés', 'Ton premier colis ? WhatsApp ' + WA],
    legende='FS Express en 6 slides. Enregistre-le : il te servira le jour où tu auras un colis à livrer.\n\nUne question ? WhatsApp ' + WA,
    fin='nurturing', cta='Enregistrer · WhatsApp', kpi='Enregistrements, visites du profil',
    )

add(id='LU-3', fmt='Storytime', d=0, pil='hum', et='Découverte', qui='toi', inspi='Ton idée', serie='La livraison qui a chauffé',
    titre='Storytime : la livraison qui a chauffé, partie 1/3', el='Les collaborateurs · L’histoire',
    pourquoi='Le récit en épisodes fait revenir et fait s’abonner. C’est notre série phare.',
    inspirer='Le suspense, le besoin de connaître la suite.',
    hook='La vraie première phrase du livreur : « Ce jour-là, j’ai failli perdre [le vrai montant]… »',
    idee='Un livreur raconte face caméra une vraie livraison qui a chauffé. Épisode 1 : le jour, le colis, l’enjeu, le premier signe que ça va mal tourner. On coupe au pire moment : « Partie 2 demain, 21 h. »',
    decl=[('tt', 'Lun 21 h 00', 'Face caméra 45 à 75 s, « PARTIE 1/3 », sous-titres'), ('ig', 'Lun 21 h 00', 'Reel, couverture « Storytime 1/3 »')],
    brief=['Une seule prise de 3 à 4 minutes, coupée en 3 au montage', 'Les 6 questions de la page Stratégie pour l’aider', 'Plans de coupe : la route, le casque, le téléphone qui sonne'],
    texte_ecran='PARTIE 1/3 · sous-titres',
    legende='La livraison qui a chauffé, partie 1 😳\n\nAbonne-toi pour la suite, demain à 21 h.',
    fin='decouverte', cta='S’abonner pour la suite', kpi='Visionnage complet, abonnés gagnés', valider=STORY_REGLES)

# ============================================================ MARDI 22
add(id='MA-1', fmt='Jeu d’équipe', d=1, pil='hum', et='Découverte', qui='toi', inspi='I1', serie='Qui est le plus susceptible de…',
    titre='Qui est le plus susceptible de… (version FS)', el='Les collaborateurs',
    pourquoi='Montrer toute l’équipe d’un coup, avec ses personnalités, dans un jeu qui fait rire et commenter.',
    inspirer='La sympathie (« ils ont l’air soudés ») et l’envie de deviner qui va avancer.',
    hook='Question à l’écran : « Qui est le plus susceptible de se perdre à Mvog-Mbi ? »',
    idee='L’équipe en rang dans les locaux. À chaque question, ceux qui se reconnaissent avancent d’un pas. 3 ou 4 questions : « …de répondre “je suis en route” encore à la base ? », « …de connaître tout Yaoundé par les repères ? », « …d’être appelé par son prénom par les clients ? ».',
    decl=[('tt', 'Mar 12 h 00', 'Vidéo 30 s, une question par plan'), ('ig', 'Mar 12 h 00', 'Reel'), ('fb', 'Mar 18 h 30', 'Vidéo native')],
    brief=['Plan fixe, l’équipe en rang dans les locaux ou devant les motos, polos FS', 'Une prise par question', 'Carte de fin Découverte'],
    texte_ecran='Les questions, une par une',
    legende='Petit jeu dans l’équipe 😂 Qui avance à la dernière question, d’après toi ?\n\nOn livre partout à Yaoundé : WhatsApp ' + WA,
    fin='decouverte', cta='Commenter · S’abonner', kpi='Commentaires, partages',
    valider=['Les questions, choisies avec l’équipe pour que tout le monde soit à l’aise'])

add(id='MA-2', d=1, pil='edu', et='Découverte', qui='toi', inspi='Format micro-trottoir', serie='Micro-trottoir', fmt='Micro-trottoir',
    titre='Micro-trottoir : « Tu paies avant ou à la réception ? »', el='Les bénéfices clients · VSL « Comment ça marche »',
    pourquoi='Une question que tout acheteur en ligne s’est posée, avec des avis tranchés et des histoires d’arnaque. Elle amène notre message sans le dire : chez FS, on paie à la réception.',
    inspirer='Le débat (« moi jamais avant ! ») et, chez les vendeurs, l’idée que le paiement à la réception rassure leurs clients.',
    hook='« Quand tu commandes en ligne, tu paies avant ou à la réception ? »',
    idee='Même dispositif que lundi, autre quartier. Les gens répondent et racontent pourquoi. On garde les réponses les plus nettes et une petite histoire. Dernier plan, le livreur : « Chez FS, ton client paie à la réception. »',
    decl=[('tt', 'Mar 19 h 00', 'Micro-trottoir 30 s, sous-titres'), ('ig', 'Mar 19 h 00', 'Reel'), ('fb', 'Mer 7 h 30', 'Vidéo native')],
    brief=['Même livreur ou un autre (un visage par épisode, c’est mieux)', 'Tourné le même jour que LU-1, dans un autre lieu', 'Plan final : le livreur dit la phrase FS, face caméra', 'Carte de fin Découverte'],
    texte_ecran='Avant ou à la réception ? · sous-titres',
    legende='Avant ou à la réception ? Les gens de Yaoundé ont choisi 👀\n\nChez FS Express, ton client paie à la réception, et ton argent t’est reversé sous 24 h.\n\nEt toi, tu paies comment ?',
    fin='decouverte', cta='Commenter · Taguer', kpi='Commentaires, partages',
    valider=['Toujours demander l’accord de la personne avant de filmer, et le faire dire face caméra (« oui, tu peux publier »)'])

add(id='MA-3', fmt='Storytime', d=1, pil='hum', et='Découverte', qui='toi', inspi='Ton idée', serie='La livraison qui a chauffé',
    titre='Storytime : la livraison qui a chauffé, partie 2/3', el='Les collaborateurs',
    pourquoi='Tenir l’attention et ramener les nouveaux vers l’épisode 1.', inspirer='La tension, et l’attachement au livreur.',
    hook='Rappel en 3 secondes : « Hier, je vous ai laissés quand… »',
    idee='L’obstacle et la bascule. On coupe juste avant la solution.',
    decl=[('tt', 'Mar 21 h 00', 'Face caméra, « PARTIE 2/3 »'), ('ig', 'Mar 21 h 00', 'Reel, couverture « Storytime 2/3 »')],
    texte_ecran='PARTIE 2/3 · sous-titres', legende='Partie 2 😬 La fin demain à 21 h. (La partie 1 est sur notre profil.)',
    fin='decouverte', cta='S’abonner pour la fin', kpi='Visionnage complet, abonnés gagnés', valider=STORY_REGLES[:2])

# ============================================================ MERCREDI 23
add(id='ME-1', fmt='Trend du moment', d=2, pil='hum', et='Découverte', qui='toi', inspi='I5',
    titre='« Regarde, c’est notre client préféré ! »', el='Les collaborateurs · Les bénéfices clients',
    pourquoi='Une tendance de 7 secondes qui flatte celui qui regarde et se fait taguer. Avec un message utile caché dedans : le bon client donne un vrai repère.',
    inspirer='Le sourire, et l’envie de taguer son ami « client préféré ».',
    hook='Les livreurs pointent la caméra : « Regarde, c’est notre client préféré ! »',
    idee='Deux ou trois livreurs pointent la caméra en souriant. Texte : « Celui qui donne un vrai repère et répond au premier appel. »',
    decl=[('tt', 'Mer 12 h 00', 'Trend 7 à 10 s, son de la tendance'), ('ig', 'Mer 12 h 00', 'Reel'), ('fb', 'Mer 18 h 30', 'Vidéo native')],
    brief=['Plan fixe, livreurs en polo FS qui pointent l’objectif ensemble', 'Carte de fin Découverte'],
    texte_ecran='« Regarde, c’est notre client préféré ! » · Celui qui donne un vrai repère et répond au premier appel 😍',
    legende='Tu te reconnais ? 😍 Tague ton ami qui donne toujours un vrai repère.',
    fin='decouverte', cta='Taguer un ami', kpi='Partages, commentaires')

add(id='ME-2', d=2, pil='edu', et='Nurturing', qui='moi', inspi='Carrousel « première slide »', carrousel='bulletin',
    titre='Carrousel : le bulletin de ton adresse', el='Les méthodes de travail · Les bénéfices clients',
    pourquoi='Le problème numéro 1 du terrain, les adresses, transformé en jeu. Le carrousel qu’on enregistre et qu’on envoie à ses clients.',
    inspirer='« C’est pour ça que mes colis traînent. » Puis l’envie de l’envoyer à ses clients.',
    hook='Slide 1 : « Ton client est introuvable ? » et un gros 4/20',
    idee='Une adresse floue notée comme un bulletin scolaire, les 4 critères d’une adresse parfaite (un par slide), puis la version 20/20. Première slide pensée selon tes captures : le problème en accroche, une image qui arrête le pouce.',
    decl=[('ig', 'Mer 18 h 30', 'Carrousel 8 slides 1080 × 1350'), ('fb', 'Jeu 9 h 00', 'Même carrousel')],
    slides=['Ton client est introuvable ? (4/20)', 'L’adresse : « Je suis à Mvog-Mbi, je descends »', '1. Un repère qu’on voit', '2. Un numéro qui répond', '3. Sa position WhatsApp',
            '4. Le montant exact', 'La version 20/20', 'Enregistre · WhatsApp ' + WA],
    legende='Une adresse à 4/20, c’est un colis qui tourne en rond.\n\nEnregistre ce carrousel et envoie-le à tes clients avant ta prochaine livraison.',
    fin='nurturing', cta='Enregistrer · Envoyer à ses clients', kpi='Enregistrements, partages')

add(id='ME-3', fmt='Storytime', d=2, pil='exp', et='Découverte', qui='toi', inspi='Ton idée', serie='La livraison qui a chauffé',
    titre='Storytime : la livraison qui a chauffé, partie 3/3', el='Les collaborateurs · Les méthodes de travail',
    pourquoi='Le dénouement montre comment on travaille : le pont entre le divertissement et la confiance.', inspirer='La satisfaction d’avoir la fin, et le respect pour le livreur.',
    hook='« Et là, j’ai fait la seule chose à faire… »',
    idee='La solution, la réaction du client, la leçon. Carte de fin Découverte.',
    decl=[('tt', 'Mer 21 h 00', 'Face caméra, « PARTIE 3/3 »'), ('ig', 'Mer 21 h 00', 'Reel'), ('fb', 'Sam 21 h 00', 'Les 3 parties en une seule vidéo')],
    texte_ecran='PARTIE 3/3 · la leçon en une phrase', legende='La fin 🙌 Tu aurais fait quoi à sa place ?\n\nOn livre tes colis partout à Yaoundé : WhatsApp ' + WA,
    fin='decouverte', cta='Commenter · S’abonner', kpi='Visionnage complet, commentaires', valider=STORY_REGLES[:2])

# ============================================================ JEUDI 24
add(id='JE-3', d=3, pil='exp', et='Conversion', qui='mix', inspi='Stratégie (dernier appel)',
    titre='Dernier départ avant Noël', el='Les produits et services',
    pourquoi='Le dernier moment où un vendeur a une raison urgente de nous écrire avant Noël.', inspirer='L’urgence : « j’écris maintenant ».',
    hook='« Dernier départ aujourd’hui à [heure]. »',
    idee='Une photo réelle du matin (livreurs qui partent, colis chargés) et une carte simple : l’heure limite, le numéro. Rien d’autre.',
    decl=[('fb', 'Jeu 8 h 00', 'Photo + carte, légende courte'), ('ig', 'Jeu 8 h 00', '3 stories : photo, heure limite, lien WhatsApp')],
    brief=['Photo du départ des livreurs le matin du 24, prise le jour même'],
    legende='Dernier départ avant Noël aujourd’hui à [heure]. Ton colis peut encore arriver à temps.\n\nWhatsApp ' + WA,
    fin='conversion', cta='Écrire sur WhatsApp', kpi='Messages WhatsApp', valider=['L’heure limite réelle de prise en charge le 24'])

add(id='JE-1', fmt='Trend du moment', d=3, pil='hum', et='Découverte', qui='toi', inspi='I10',
    titre='Quand un client écrit à 16 h 59 le 24 : « Tu peux encore passer ? »', el='Les collaborateurs · Les méthodes de travail',
    pourquoi='Une situation que tout le monde comprend, sans dialogue. Elle montre l’engagement de l’équipe le jour le plus chargé.',
    inspirer='Le rire, puis le respect : « ils ne lâchent pas ».',
    hook='Texte : « Quand un client écrit à 16 h 59 le 24 : “tu peux encore passer ?” »',
    idee='Le livreur range son casque, enlève sa veste, s’assoit enfin… le téléphone vibre. Un temps. Il remet tout en un geste (montage accéléré) et démarre la moto.',
    decl=[('tt', 'Jeu 12 h 00', 'Vidéo 10 à 15 s, son tendance, une seule action'), ('ig', 'Jeu 12 h 00', 'Reel'), ('fb', 'Jeu 18 h 30', 'Vidéo native')],
    brief=['Plan 1 : il range, il s’assoit', 'Plan 2 : gros plan du téléphone qui vibre', 'Plan 3 : il remet tout, vite', 'Plan 4 : la moto démarre (à l’arrêt)', 'Carte de fin Découverte'],
    texte_ecran='Quand un client écrit à 16 h 59 le 24 : « tu peux encore passer ? »',
    legende='Le 24, on ne range pas le casque trop tôt 😅\n\nUne livraison de dernière minute ? WhatsApp ' + WA,
    fin='decouverte', cta='Partager · WhatsApp', kpi='Vues, partages', valider=['Jusqu’à quelle heure vous prenez des courses le 24'])

add(id='JE-2', d=3, pil='edu', et='Nurturing', qui='toi', inspi='I3',
    titre='« Tu peux livrer le 25 à 22 h ? » (nos horaires des fêtes)', el='Les produits et services',
    pourquoi='Faire passer nos vrais horaires des fêtes par un sketch, au lieu d’une affiche que personne ne lit.',
    inspirer='Le sourire, et une info retenue : les jours où on livre.',
    hook='Bulle à l’écran : « Client : Tu peux livrer le 25 à 22 h ? »',
    idee='Le livreur, face caméra, lit le message, regarde l’objectif, sans un mot. Puis une carte claire aux couleurs FS : nos horaires réels du 24 au 1er janvier.',
    decl=[('ig', 'Jeu 18 h 00', 'Reel 10 s + carte horaires 3 s, story horaires'), ('fb', 'Jeu 18 h 00', 'Vidéo native')],
    brief=['Face caméra, le regard « vraiment ? »', 'La carte des horaires : je la fais dès que j’ai les vrais horaires'],
    texte_ecran='Client : Tu peux livrer le 25 à 22 h ? · puis les vrais horaires',
    legende='On aime nos clients… mais on fête Noël aussi 🎄\n\nNos horaires des fêtes : [à compléter]. WhatsApp ' + WA,
    fin='nurturing', cta='Enregistrer les horaires', kpi='Enregistrements, messages WhatsApp',
    valider=['Les vrais jours et horaires du 24 au 1er janvier, et si vous livrez le 25'])

# ============================================================ VENDREDI 25
add(id='VE-1', fmt='Trend du moment', d=4, pil='hum', et='Découverte', qui='toi', inspi='I8',
    titre='« Ce que je veux pour Noël » : chaque livreur répond', el='Les collaborateurs',
    pourquoi='Un contenu souriant le jour de Noël, avec tous les visages de l’équipe. Rien à vendre.',
    inspirer='La chaleur, et l’attachement : « je les aime bien, eux ».',
    hook='Son de Noël tendance + texte : « Ce que nos livreurs veulent pour Noël »',
    idee='Un plan par livreur, chacun dit son vœu en une phrase (« un client qui répond au premier appel », « zéro nid-de-poule à Biyem-Assi »). Dernier plan : toute l’équipe, « Joyeux Noël ! »',
    decl=[('tt', 'Ven 11 h 00', 'Vidéo 20 s, un plan par livreur'), ('ig', 'Ven 11 h 00', 'Reel'), ('fb', 'Ven 11 h 00', 'Vidéo native')],
    brief=['Un plan face caméra par livreur, à tourner les jours d’avant', 'Plan final de toute l’équipe', 'Carte de fin Découverte'],
    texte_ecran='Le vœu de chacun + son prénom', legende='Joyeux Noël de toute l’équipe FS Express 🎄\n\nEt toi, tu veux quoi pour Noël ?',
    fin='decouverte', cta='Commenter', kpi='Commentaires, partages', valider=['Les vœux viennent des livreurs eux-mêmes'])

add(id='VE-2', d=4, pil='exp', et='Conversion', qui='mix', inspi='Stratégie (résultats)',
    titre='Carrousel photo : notre semaine de Noël, en vrai', el='Les réalisations',
    pourquoi='Prouver par de vraies images qu’on a tenu le rush, et dire merci.', inspirer='La confiance : « ils sont solides ».',
    hook='Slide 1 : « Notre semaine de Noël, en vrai »',
    idee='6 vraies photos de la semaine (départs, remises, équipe), une ligne chacune. Les vrais chiffres seulement si vous me les donnez.',
    decl=[('ig', 'Ven 18 h 00', 'Carrousel 7 slides'), ('fb', 'Ven 18 h 00', 'Album photo')],
    brief=['Les meilleures photos de la semaine, prises au fil des jours'],
    legende='Merci à tous les vendeurs qui nous ont confié leurs colis cette semaine 🙏\n\nOn continue en janvier : WhatsApp ' + WA,
    fin='conversion', cta='WhatsApp', kpi='Enregistrements, messages WhatsApp',
    valider=['Les vrais chiffres de la semaine (livraisons, quartiers), sinon on n’en met pas'])

# ============================================================ SAMEDI 26
add(id='SA-2', d=5, pil='hum', et='Conversion', qui='toi', inspi='Stratégie (témoignage)',
    titre='Témoignage : une vendeuse raconte', el='Les témoignages clients',
    pourquoi='La preuve la plus forte : une vraie cliente qui parle. C’est ce qui donne envie d’essayer.',
    inspirer='La confiance : « si elle le fait, je peux le faire ».',
    hook='Sa vraie première phrase, par exemple : « Avant, je fermais ma boutique pour livrer. »',
    idee='20 à 30 secondes face caméra dans sa boutique : avant, ce qui a changé, ce qu’elle dirait à un autre vendeur. Elle parle avec ses mots, on ne lui écrit pas de texte.',
    decl=[('fb', 'Sam 9 h 00', 'Vidéo native, sous-titres'), ('ig', 'Sam 9 h 00', 'Reel')],
    brief=['Dans sa boutique, cadrée poitrine, lumière du jour', '3 questions : avant ? qu’est-ce qui a changé ? un conseil à un autre vendeur ?', 'Plans de coupe : elle prépare un colis, le livreur arrive'],
    legende='Elle vend, on livre. Écoute-la 👇\n\nComme elle, confie-nous tes livraisons : WhatsApp ' + WA,
    fin='conversion', cta='WhatsApp', kpi='Messages WhatsApp, partages', valider=['Une cliente d’accord pour témoigner, accord écrit'])

add(id='SA-1', d=5, pil='exp', et='Nurturing', qui='mix', inspi='I2',
    titre='« Ce qu’on fait le mieux ? » (nos services en étiquettes)', el='Les produits et services · toute la VSL',
    pourquoi='Après une semaine à nous découvrir, les gens se demandent ce qu’on fait exactement. On répond en 10 secondes.',
    inspirer='« Ah, ils font tout ça. » La clarté.',
    hook='Texte : « Ce qu’on fait le mieux ? »',
    idee='Une personne de l’équipe, sur un son tendance, montre la caméra. Les services de la VSL s’empilent en étiquettes blanches arrondies, en Archivo : Ton groupe WhatsApp · Livraison à ton client · Paiement à la réception · Argent reversé sous 24 h · Stockage en entrepôt · Rapport chaque soir.',
    decl=[('ig', 'Sam 12 h 00', 'Reel 10 s, étiquettes animées'), ('fb', 'Sam 18 h 30', 'Vidéo native')],
    brief=['Une prise face caméra, geste vers l’objectif, polo FS, fond des locaux avec le logo', 'Envoie-moi la vidéo : j’ajoute les étiquettes animées'],
    texte_ecran='Ce qu’on fait le mieux ? · les services, un par un',
    legende='Ce qu’on fait le mieux, en 10 secondes 👆\n\nUne question ? WhatsApp ' + WA,
    fin='nurturing', cta='Enregistrer · WhatsApp', kpi='Enregistrements, visites du profil')

add(id='SA-3', d=5, pil='exp', et='Nurturing', qui='moi', inspi='VSL « Le stockage »', carrousel='',
    titre='Ton stock chez nous (le stockage, en dessin)', el='Les produits et services · VSL « Le stockage »',
    pourquoi='Le service que beaucoup de vendeurs ne soupçonnent pas. L’entrepôt ne se filme pas : on l’explique en dessin, aux couleurs FS, sans rien montrer du lieu.',
    inspirer='« Je n’ai plus besoin de garder mes cartons à la maison. » La confiance : c’est gardé, c’est préparé pour moi.',
    hook='Slide 1 : « Ton stock prend toute la place chez toi ? »',
    idee='Carrousel illustré en vectoriel, comme le mode d’emploi : un salon envahi de cartons, puis les 4 phrases de la VSL, une par slide, chacune avec son dessin. Aucune photo ni vidéo de l’entrepôt.',
    decl=[('ig', 'Sam 12 h 30', 'Carrousel 6 slides 1080 × 1350'), ('fb', 'Sam 12 h 30', 'Même carrousel')],
    slides=['Ton stock prend toute la place chez toi ?', 'Dépose tes produits chez nous', 'Ils sont gardés en sécurité', 'À chaque commande, on prépare le colis',
            'Il part directement chez ton client', 'Plus besoin de te déplacer · WhatsApp ' + WA],
    legende='Tes produits chez nous, en sécurité. À chaque commande, on prépare le colis et on le livre à ton client. Toi, tu ne bouges plus 📦\n\nUne question sur le stockage ? WhatsApp ' + WA,
    fin='nurturing', cta='Enregistrer · WhatsApp', kpi='Enregistrements, messages WhatsApp',
    valider=['L’entrepôt n’est jamais filmé ni photographié', 'Les conditions du stockage, si on les donne en légende'])

add(id='SA-4', d=5, pil='hum', et='Découverte', qui='toi', inspi='Format jeu d’équipe', serie='Les jeux de l’équipe', fmt='Jeu d’équipe',
    titre='Jeu : « Devine le quartier » avec les livreurs', el='Les collaborateurs · Les méthodes de travail',
    pourquoi='Un jeu qui montre ce que nos livreurs connaissent par cœur : Yaoundé par ses repères. Les gens jouent avec eux depuis leur écran.',
    inspirer='Le défi (« je l’avais trouvé avant lui ») et le respect : « ils connaissent vraiment la ville ».',
    hook='« Je te donne un repère, tu me dis le quartier. 5 secondes. »',
    idee='Deux livreurs face à face. L’un lit un repère connu de Yaoundé sur une carte, l’autre a 5 secondes pour dire le quartier. Le score s’affiche. 4 ou 5 repères, un perdant qui fait un gage (rien de dangereux).',
    decl=[('tt', 'Sam 19 h 00', 'Jeu 30 à 40 s, minuteur à l’écran'), ('ig', 'Sam 19 h 00', 'Reel'), ('fb', 'Dim 18 h 30', 'Vidéo native')],
    brief=['Deux livreurs face à face, plan large + gros plans', 'Les repères écrits sur des cartes, choisis avec l’équipe', 'Une prise par repère', 'Carte de fin Découverte'],
    texte_ecran='Le repère · le minuteur 5 s · le score',
    legende='Un repère, 5 secondes, un quartier 🧠 Tu en as trouvé combien ?\n\nDonne-nous un repère en commentaire, on joue avec la semaine prochaine.',
    fin='decouverte', cta='Commenter · S’abonner', kpi='Commentaires, visionnage complet',
    valider=['Des repères connus de tous, sans nom de commerce ni de personne'])

# ============================================================ DIMANCHE 27
add(id='DI-2', fmt='Un jour avec', d=6, pil='exp', et='Découverte', qui='toi', inspi='Ton idée (« One day with us »)', serie='Un jour avec nous',
    titre='Un jour avec nous : livreur à Yaoundé', el='Les collaborateurs · Les méthodes de travail',
    pourquoi='Faire vivre une vraie journée, du réveil au dernier colis : on humanise et on montre notre sérieux en même temps.',
    inspirer='La curiosité, puis le respect : « c’est un vrai métier ».',
    hook='« 5 h 30. Une journée avec un livreur FS à Yaoundé. »',
    idee='45 secondes, l’heure à l’écran à chaque plan : réveil, tenue, contrôle de la moto, colis, premier appel client, embouteillage, remise, pause, dernier colis, retour. Voix off du livreur. Une nouvelle personne chaque semaine.',
    decl=[('tt', 'Dim 12 h 00', 'Vlog 45 s, heures à l’écran'), ('ig', 'Dim 12 h 00', 'Reel'), ('fb', 'Dim 17 h 00', 'Vidéo native')],
    brief=['Un plan de 3 s à chaque étape, l’heure notée', 'Voix off enregistrée le soir, au calme', 'Jamais filmer en roulant', 'Carte de fin Découverte'],
    texte_ecran='Les heures · une phrase par étape',
    legende='Une journée avec [prénom], livreur FS à Yaoundé 🏍️\n\nOn suit qui la semaine prochaine ?',
    fin='decouverte', cta='S’abonner · Commenter', kpi='Visionnage complet, abonnés gagnés', valider=['Le livreur d’accord pour être suivi toute une journée'])

add(id='DI-1', d=6, pil='edu', et='Conversion', qui='moi', inspi='Carrousel « Boring / Viral »', carrousel='seul-ou-fs',
    titre='Carrousel : livrer seul ou avec FS ?', el='Les bénéfices clients',
    pourquoi='Fin d’année, on prépare janvier : on montre côte à côte ce que le vendeur gagne avec nous, sans phrase de vente.',
    inspirer='« C’est vrai, je perds trop de temps à livrer moi-même. »',
    hook='Slide 1 : « Livrer seul ou avec FS ? »',
    idee='Le format « deux colonnes » de tes captures : à gauche « Seul », à droite « Avec FS ». Une comparaison par slide, une icône chacune, deux ou trois mots.',
    decl=[('ig', 'Dim 18 h 00', 'Carrousel 6 slides 1080 × 1350'), ('fb', 'Dim 18 h 00', 'Même carrousel')],
    slides=['Livrer seul ou avec FS ?', 'Ta boutique : fermée / ouverte', 'Ton temps : dans les bouchons / avec tes clients', 'Ton argent : tu cours après / reversé sous 24 h',
            'Ton suivi : tu ne sais rien / rapport complet le soir', 'En janvier, on livre pour toi · WhatsApp ' + WA],
    legende='En 2027, garde ta boutique ouverte. On s’occupe des livraisons.\n\nWhatsApp ' + WA,
    fin='conversion', cta='WhatsApp', kpi='Enregistrements, messages WhatsApp')

STORIES = [
    dict(d=0, matin='Coulisses du micro-trottoir', midi='Sondage « Le pire repère : vers le carrefour ou je descends ? »', soir='« Storytime 21 h » + lien WhatsApp'),
    dict(d=1, matin='Une question de « Qui est le plus susceptible… » en sondage', midi='Sondage « Tu paies avant ou à la réception ? »', soir='« Partie 2, 21 h »'),
    dict(d=2, matin='Une slide du bulletin par story', midi='Quiz « Laquelle de ces adresses a 20/20 ? »', soir='« La fin, 21 h »'),
    dict(d=3, matin='Dernier départ (JE-3) : photo, heure limite, lien', midi='Coulisses du rush', soir='Nos horaires des fêtes'),
    dict(d=4, matin='Joyeux Noël de l’équipe', midi='Sticker « Ton plus beau cadeau livré ? »', soir='Photo d’équipe'),
    dict(d=5, matin='Le témoignage en 3 stories', midi='Le carrousel stockage en 3 stories + lien', soir='Coulisses du samedi'),
    dict(d=6, matin='Un jour avec nous : 3 moments', midi='Sticker « On suit qui la semaine prochaine ? »', soir='« On reste là en janvier » + lien WhatsApp'),
]


def heure(c):
    h, m = re.search(r'(\d+) h (\d+)', c['decl'][0][1]).groups()
    return int(h) * 60 + int(m)


C.sort(key=lambda c: (c['d'], heure(c)))
for c in C:
    c['fin_txt'] = FIN[c['fin']]

json.dump(dict(groupes=GROUPES, piliers=PILIERS, plateformes=PLATEFORMES, qui=QUI, jours=JOURS, contenus=C, stories=STORIES, wa=WA,
               inspi=INSPI, vsl=VSL, formats=FORMATS, carrousel_regles=CARROUSEL_REGLES, story_regles=STORY_REGLES, fin=FIN, etapes=list(GROUPES)),
          open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'planning.json'), 'w'), ensure_ascii=False, indent=1)

g = Counter(c['et'] for c in C)
print(len(C), 'contenus :', ', '.join(f'{k} {g[k]} ({round(100 * g[k] / len(C))} %)' for k in GROUPES))
print('Piliers :', dict(Counter(c['pil'] for c in C)))
print('Alternance :', ' | '.join(''.join(PILIERS[c['pil']]['nom'][0] for c in C if c['d'] == d) for d in range(7)))
print('Qui :', dict(Counter(c['qui'] for c in C)))
print('Publications :', dict(Counter(p for c in C for p, *_ in c['decl'])), sum(len(c['decl']) for c in C))
