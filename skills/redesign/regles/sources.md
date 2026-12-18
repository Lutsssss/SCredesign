# Sources des règles

Une section par TikTok. Les numéros de section sont ceux cités entre crochets dans SKILL.md.

## 1. Sécurité : que faire quand un pirate est déjà entré

- Source : @dev_dson, 2 min 55, https://vm.tiktok.com/ZGd4Pr6XN/
- Idée : le mot de passe ne suffit pas. Le site doit réagir tout seul d'abord, comme un corps face à un microbe. L'humain arrive après.

Trois niveaux :
1. **Réflexes** (règles fixes, sans IA)
   - 5 mauvais mots de passe d'affilée → la porte se ferme.
   - Connexion depuis un pays jamais vu → la porte se ferme.
   - Piège (honeypot) : une fausse page admin avec de fausses données. Le pirate perd son temps, et toi tu sais qu'il est là.
2. **Assistant IA qui demande ta confirmation**
   - Appareil inconnu → message sur ton téléphone : « Je bloque ? » Tu appuies, il agit.
   - Si c'est grave, il t'appelle avec une voix IA à qui tu peux répondre.
3. **Assistant IA quand tu n'es pas là**
   - 5 minutes sans réponse → il fige le site. La boutique reste visible, mais plus rien ne peut être modifié.
   - Il bloque l'export de la liste clients et déconnecte tout le monde.

**Règle d'or : l'assistant peut fermer, figer, bloquer. Jamais supprimer.**

Au retour, 4 étapes : se reconnecter avec empreinte ou visage (passkey), changer le mot de passe, lire le journal de ce que le pirate a tenté, retirer les appareils inconnus.

---

## 2. Landing page : mauvais, bon ou excellent

- Source : @matteocourquin, 32 s, https://vm.tiktok.com/ZGd4Pyv3d/

| Élément | Mauvais | Bon | Excellent |
|---|---|---|---|
| Titre | « Bienvenue chez Dupont Plomberie » | « Plombier à Lyon » | « Fuite d'eau ? On passe aujourd'hui. » (le problème + la promesse) |
| Formulaire | 10 champs | email + mot de passe | 2 questions qui filtrent les bons prospects |
| Preuve sociale | « Ils nous font confiance » + logos au hasard | quelques avis clients | photos avant/après de vrais projets, si possible près de chez le client |
| Liens | menu complet | 2-3 liens | aucun lien : une seule page, un seul formulaire |
| Confirmation | « Merci, on vous recontactera » | « On vous rappelle aujourd'hui » | « Choisissez un créneau, on vous appelle tout de suite » |

À retenir : chaque élément doit soit rapprocher le visiteur de l'action, soit être supprimé.

---

## 3. Dix façons dont une app « vibe codée » peut te coûter de l'argent (droit français)

- Source : @matteocourquin, 38 s, https://vm.tiktok.com/ZGd4PYceL/ (description : « La 9 c'est la pire »)

| # | Problème | Risque |
|---|---|---|
| 1 | Pas de politique de confidentialité | RGPD |
| 2 | Collecte de données utilisateurs non annoncée | RGPD (transparence) |
| 3 | Utilisation de l'IA non déclarée | RGPD |
| 4 | Tiers qui reçoivent les données non nommés | RGPD |
| 5 | Fichiers « supprimés » encore stockés | RGPD (droit à l'effacement) |
| 6 | Bucket de stockage public | CNIL : fuite de données |
| 7 | Faux témoignages sur le site | DGCCRF : pratique commerciale trompeuse |
| 8 | Résilier demande plus d'étapes que s'inscrire | Interdit : la loi impose la résiliation en 3 clics |
| 9 | Essai gratuit qui devient payant sans rappel | Droit de la consommation |
| 10 | Chatbot IA sans garde-fou face à un utilisateur en détresse | Responsabilité |

Check-list avant lancement : vérifier ces 10 points. Les n° 5 et 6 se vérifient dans le code et la config du stockage.

---

## 4. 17 astuces SEO pour être n° 1 sur Google

- Source : @ledevultime, 7 min 41, https://vm.tiktok.com/ZGd4PjQxM/
- Base : être référencé = être dans la liste. Être en page 1 = du bon contenu + des backlinks (liens d'autres sites vers le tien, sur le même sujet).
- On référence **page par page** : une page vise une recherche précise (ex. « taxi privé Saint-Malo »).

**Trouver quoi écrire**
1. S'inscrire sur Google Search Console et Bing Webmaster Tools. C'est le minimum.
2. Chercher les mots-clés : Google Keyword Planner (gratuit), Haloscan ou Ubersuggest (payants).
3. Utiliser l'autocomplétion de Google et de YouTube.
4. Mettre un astérisque `*` entre deux mots dans Google pour voir les mots du milieu.
5. Écrire sur les sujets tendance liés à ton offre, avant les autres.
6. Repérer les questions des gens sur les réseaux sociaux et y répondre. Les IA cherchent aussi dans Google.
7. Citer une personne ou un sujet connu pour capter son trafic.

**Optimiser la page**

8. Mettre des chiffres dans les titres (titre affiché + méta-titre + méta-description).
9. Mettre des dates dans les titres quand c'est pertinent.
10. Mettre une localisation : une page par quartier ou arrondissement visé.
11. Ajouter un sommaire avec des mots-clés dans chaque sous-titre.
12. Mettre des mots-clés dans le texte alternatif (alt) des images : `pain.jpg` → « pain au levain bio ».
13. Faire des pages comparatives : « X vs Y », « alternative à X », « avis X ». Rester factuel, sinon c'est puni par la loi.
14. Mettre les liens internes sur de vrais mots-clés, jamais sur « cliquez ici ».

**Liens externes et technique**

15. Créer une fiche Google Business Profile, même sans local physique, avec les mots-clés principaux et le lien vers le site.
16. Placer des liens vers ton site sur des sites déjà bien classés : articles invités, annuaires de ta niche, plateformes freelance, annuaires de startups.
17. Ajouter des données structurées (schema.org) : article, événement, produit, recette, nombre d'avis…

Pas besoin d'appliquer les 17 sur la même page.

---

## 5. Quatre outils auto-hébergés pour un SaaS, sans abonnement

- Source : @maxencemazeau, diaporama de 5 photos, https://vm.tiktok.com/ZGd4P5muq/

| Outil | Remplace | Ce qu'il fait |
|---|---|---|
| **PocketBase** | Firebase | Base de données, connexion des utilisateurs et fichiers. Tout le backend dans un seul fichier. |
| **Umami** | Google Analytics | Visites, provenance, comportement. Sans cookies, donc pas de bannière de consentement. |
| **Bugsink** | Sentry | Récupère les erreurs de l'app avec tout le détail. Tu vois le bug avant qu'un client te l'écrive. |
| **Uptime Kuma** | — | Vérifie le site toutes les minutes. S'il tombe, tu reçois une alerte. |

Lien avec la vidéo 3 : Umami sans cookies règle une partie du problème RGPD/bannière.

---

## Chaîne @matteocourquin (analysée le 2026-12-07)

- Profil : « Matteo | Sites web Créatifs », 3 000 abonnés, 39 K j'aime. Bio : « Je fais de ton site le meilleur de ton secteur », « 39 awards en 1 an ».
- 15 vidéos, toutes analysées : sources 2, 3 et 6 à 18 ci-dessous.
- Les plus vues : noms des designs (16,1 K vues, 1 105 j'aime), Modern Web Guidance (9,8 K), landing page (8,3 K). Les moins vues : les vidéos « commente X et je t'envoie… » (290 et 986 vues).

---

## 6. Barre de chargement : le cerveau retient la fin

- Source : @matteocourquin, 27 s, https://www.tiktok.com/@matteocourquin/video/7716229640813022486
- Deux barres de 10 s qui finissent en même temps : l'une constante, l'autre lente puis rapide. La plupart des gens trouvent la 2e plus rapide.
- Raison : le cerveau ne fait pas la moyenne du temps, il retient la fin. Une barre bloquée à 99 % est une torture.
- Règle : mettre la partie lente au début, quand l'utilisateur est encore patient.

---

## 7. Marques cheap vs marques premium

- Source : @matteocourquin, 22 s, https://www.tiktok.com/@matteocourquin/video/7714745209371823382

| Cheap | Premium |
|---|---|
| Liste tous ses services | Connue pour une seule chose |
| Dit « pas cher » | Ne parle jamais du prix comme argument |
| Remplit chaque centimètre de la page | Laisse de l'espace pour respirer |
| Parle d'elle-même | Parle du client |
| Répond « ça dépend » quand on demande le prix | Connaît son chiffre |
| Change de look chaque année | Garde le même look pendant des années |

---

## 8. Connaître le nom des designs

- Source : @matteocourquin, 21 s, https://www.tiktok.com/@matteocourquin/video/7714732471828401430 (sa vidéo la plus vue)
- Idée : l'IA sait faire ces designs, le problème est qu'on ne sait pas comment ils s'appellent. « Du texte avec des icônes » peut vouloir dire un million de choses.
- **Rébus** : un gros titre où des petites images s'insèrent entre les mots (ex. « UNLOCK THE [photo] BEST WORK OF [photo] YOUR LIFE »).
- **Glassmorphism** : surfaces en verre dépoli, translucides et floues (pas des « lignes en verre »).
- **Typographie modulaire** : lettres construites à partir de modules géométriques répétés (pas du « texte pixelisé »).

---

## 9. « +50 % offert » bat « -35 % »

- Source : @matteocourquin, 26 s, https://www.tiktok.com/@matteocourquin/video/7714374518529166614
- Un magasin a alterné les deux offres chaque semaine pendant 4 mois sur la même crème. « 50 % de produit en plus » a vendu presque 2 fois plus.
- Pourtant -35 % est la meilleure affaire. 50 paraît plus gros que 35 et presque personne ne fait le calcul.
- À faire : sur une promo, offrir plus de produit plutôt que baisser le prix.

---

## 10. Vérifier que ses clés API ne sont pas visibles

- Source : @matteocourquin, 20 s, https://www.tiktok.com/@matteocourquin/video/7715098725395270934
- Test sur une app « vibe codée » : clic droit → Inspecter → onglet Network → All → recharger la page → taper `sk` dans le filtre.
- Si une clé secrète apparaît (ex. Anthropic `sk-ant-…`), elle est dans le front-end, visible par n'importe qui. Quelqu'un peut vider ton budget API ou accéder à ton compte.

---

## 11. Face ID dans les apps mobiles

- Source : @matteocourquin, 21 s, https://www.tiktok.com/@matteocourquin/video/7715820062254370070
- Forcer la saisie email + mot de passe sur un téléphone qui reconnaît le visage ajoute une friction qu'Apple a supprimée depuis des années.
- Dans Expo, une seule vérification : l'appareil a-t-il la biométrie ? Oui → Face ID. Non → mot de passe.

---

## 12. Backlinks gratuits grâce aux journalistes

- Source : @matteocourquin, 38 s, https://www.tiktok.com/@matteocourquin/video/7716563394114981142 (description : « Commente "PRESSE" et je t'envoie le process »)
- Les journalistes français cherchent tous les jours des experts à citer. Plateformes : **PressValue** et **Castiz**.
- Méthode : choisir une demande liée à ton domaine (un sujet, un témoignage, l'avis d'un expert), répondre clairement en 2-3 phrases avec un vrai angle.
- Si le journaliste te cite : lien vers ton site depuis un média que Google respecte. Éditorial, naturel, propre : aucun achat de backlink ne vaut ça.
- Rythme : 2-3 réponses par semaine, suivre les nouveaux liens dans Search Console.

---

## 13. Les 20 plateformes que l'IA lit sur toi

- Source : @matteocourquin, 34 s, https://www.tiktok.com/@matteocourquin/video/7714354688950275350
- Ton site = 50 % de ce que l'IA sait de toi. Les 50 % restants viennent de ces plateformes. La plupart des entreprises n'en remplissent que 2 ou 3 sur 20.

1. Fiche Google Business
2. Avis Google
3. Page LinkedIn
4. Instagram
5. Facebook
6. TikTok
7. YouTube
8. Trustpilot
9. Avis Vérifiés
10. Pages Jaunes
11. Societe.com
12. Wikipédia
13. Discussions Reddit
14. Réponses Quora
15. Forums de ton secteur (même ceux où tu n'as jamais posté)
16. Crunchbase
17. Product Hunt
18. Articles de presse
19. Classements « meilleurs [ton métier] » écrits par quelqu'un d'autre
20. Podcasts où tu as été invité

---

## 14. Modern Web Guidance (Google)

- Source : @matteocourquin, 28 s, https://www.tiktok.com/@matteocourquin/video/7715487425556008214
- Skill publié par Google Chrome qui apprend aux IA de code (Claude Code, Codex, Copilot) à utiliser le web moderne au lieu des pratiques de 2019.
- Dans la vidéo : 212 fonctionnalités, benchmark de 56 % à 80 %. Sur la page officielle (vérifiée le 2026-12-07) : version 1.0, plus de 200 guides, environ 51 % sans le skill contre 91 % avec.
- Page : https://developer.chrome.com/docs/modern-web-guidance
- Installation Claude Code :
  ```
  claude plugin marketplace add GoogleChrome/modern-web-guidance
  claude plugin install modern-web-guidance@googlechrome
  ```
- Moderniser un vieux projet : `npx modern-web-guidance@latest legacy-scan`

---

## 15. PDF → Markdown pour économiser les tokens Claude

- Source : @matteocourquin, 33 s, https://www.tiktok.com/@matteocourquin/video/7715116274476403990
- Selon la vidéo, une page de PDF peut coûter 3 000 tokens : Claude transforme chaque page en image puis en extrait le texte. Un PDF de 50 pages peut consommer une journée d'utilisation.
- À la place : déposer le PDF sur Google Drive → les 3 points → Ouvrir avec Google Docs → Télécharger au format Markdown (.md) → envoyer ce fichier.

---

## 16. Un récap « Spotify Wrapped » pour tes clients

- Source : @matteocourquin, 26 s, https://www.tiktok.com/@matteocourquin/video/7715840231005539606
- En fin d'année, envoyer à chaque client un récap stylé « Ton année avec nous » : meilleur résultat, nombre d'interventions, chiffre généré, plus grosse progression.
- Pourquoi : le client voit que tu tiens à sa marque et que tu fais un effort que personne d'autre ne fait. Plus il reste longtemps, mieux c'est pour toi.

---

## 17. « Je n'ai pas besoin de site, tout vient du bouche-à-oreille »

- Source : @matteocourquin, 32 s, https://www.tiktok.com/@matteocourquin/video/7716191773097233686
- Exemple : un ami te recommande un dentiste. Tu le cherches sur Google, tu regardes son site, tu lis les avis, puis seulement tu prends rendez-vous.
- La question à poser au client : quand quelqu'un te recommande, où cette personne peut-elle aller pour en savoir plus et te faire confiance ? Si la réponse est « nulle part », il perd des clients.
- Un site ne crée pas seulement de la demande, il convertit celle qui existe déjà.

---

## 18. Sommeil (hors sujet)

- Source : @matteocourquin, 22 s, https://www.tiktok.com/@matteocourquin/video/7715449769233042710
- Format « Si tu dors X heures… » de 0 à 15 h. Conclusion : 7 à 9 h par nuit. Aucune règle web.

---

## 19. Trois librairies de composants animés pour un site « premium, pas AI-slop »

- Source : @melvynx.dev, 38 s, https://vm.tiktok.com/ZGd4a1NMV/ (23,7 K vues). Description : « Ton site vibe codé ressemble à tous les autres ? Ça vient souvent des composants. »
- Idée : un site fait avec l'IA ressemble aux autres à cause des composants de base. Des composants animés tout prêts changent le rendu en quelques minutes. On copie-colle, ou on demande à Claude de le faire.
- Détails vérifiés sur les sites officiels le 2026-12-07 :

| Librairie | Ce qu'elle apporte (vidéo) | Prix | Stack | Installer un composant |
|---|---|---|---|---|
| **React Bits** https://reactbits.dev | 200+ composants animés : effets au scroll, fonds animés, effets qui suivent la souris | Gratuit (licence MIT + Commons Clause, usage commercial OK). Une version Pro payante existe à côté. | React (JS ou TS), CSS ou Tailwind. Ports Vue, Svelte, Solid. | `npx shadcn@latest add @react-bits/SplitText-TS-TW`, ou copier le code depuis l'onglet Code |
| **Skiper UI** https://skiper-ui.com | Cartes qui s'empilent au scroll, carrousels 3D, menus animés | Mixte : composants gratuits + premium (129 $ ou 549 $, paiement unique) | Next.js, Tailwind, Motion, shadcn/ui | `npx shadcn add @skiper-ui/skiper40` (un seul fichier par composant) |
| **Vengeance UI** https://www.vengenceui.com (attention à l'orthographe de l'URL) | Animations modernes, blocs de design tout prêts. Selon la vidéo, la meilleure des trois. | Open source, aucun prix affiché | React / Next.js, Tailwind, shadcn | `npx shadcn@latest add @vengeanceui/<composant>` après avoir ajouté le registre dans components.json |

- Aucune des trois ne propose de version HTML/CSS pure.
- Limite : trop d'animations contredit D7 (espace vide, look premium) et alourdit la page. 1 ou 2 effets bien placés (fond du hero, apparition du titre) suffisent.

---

## 20. « Webdesign 2026 » avant/après : site d'un studio d'architecture (Velde)

- Source : @webdesigndorsten, 13 s, https://vm.tiktok.com/ZGd4aLvtn/ (249 K vues, 11,5 K likes). Description : « Webdesign before and after. » L'auteur propose son prompt en commentaire et tague #claude.
- Pas de voix : la bande-son est une musique, la transcription n'apporte rien. Tout vient des images.
- Ce qu'on voit (« avant » = maquette grise vide, « après » = site du studio Velde, architecture et intérieur en Scandinavie) :
  1. Ouverture : seulement le logo « Velde® » en énorme, noir sur blanc cassé.
  2. Phrase de présentation en très gros caractères, qui apparaît au scroll avec un flou de mouvement.
  3. Projets : images posées sur une grille libre, chacune avec un nom (Havn, Lindholm, Meridian) et une année. Photos d'architecture en noir et blanc.
  4. Services : section sombre, numérotée (« 04 Build Management & Renovation »), liste à puces à gauche, photo à droite.
  5. FAQ : titre « Questions & Answers » fixé à gauche, questions numérotées qui défilent à droite et s'estompent en haut et en bas, lien « Send a question → ».
- Limite : la phrase d'accroche parle de l'entreprise (« Velde is an architecture… studio »), ce qui contredit D1. Garder la mise en forme, pas ce texte.

---

## 21. Quatre tendances design 2026

- Source : @brandlet_official, diaporama de 6 images, https://vm.tiktok.com/ZGd45oMRQ/ (6,7 K j'aime). Légende : « If your site still looks like this, your brand looks like 2023. Save this before your next redesign. »
- Accroche : « Your design still looks like 2023. 4 trends taking over 2026. »

| Tendance | À quoi ça ressemble | À utiliser pour |
|---|---|---|
| **Liquid glass** | Carte translucide floutée devant des taches de couleur, bord clair, effet de profondeur | Cartes, barres de navigation, boutons |
| **Bento grid** | Grille de blocs arrondis de tailles différentes (logo, typo, photos, appli) | Landing pages, sections de fonctionnalités |
| **Giant type** | Un mot énorme qui remplit la largeur (« NOTHIN' » blanc sur noir) avec peu d'autres éléments | Haut de page, affiches, packaging |
| **Soft 3D** | Objets 3D mats et rebondis, comme gonflés (cube matelassé violet, fauteuil arrondi) | Icônes d'app, visuels produit |

- Dernière slide : « Save this before your next redesign » + pub pour l'agence (lien en bio).
- Lien avec les autres règles : giant type rejoint D10 (nom de marque en très grand) ; liquid glass est une version plus récente du glassmorphism (W2, source 8).
- Limite : ce sont des modes, pas des règles de conversion. Pour un site d'entreprise locale, D1 (le titre dit le problème et la promesse) passe avant le texte géant décoratif.

---

## 22. 20 choses à vérifier avec Claude avant de lancer un site

- Source : @pabloetlucas, 37 s, https://vm.tiktok.com/ZGd4medTx/ (32,1 K vues, 1,7 K likes). Description : « 20 choses que tu dois ABSOLUMENT vérifier avec Claude ! »
- Mots mal transcrits corrigés : « clés à pays » = clés API, « consottement » = consentement, « fage d'icône » = favicon, « robot contexte » = robots.txt, « réconcible » = responsive, « réparle » = répare.
- La liste, et où elle va dans le skill :

| # | Point de la vidéo | Règle |
|---|---|---|
| 1-2 | Politique de confidentialité, CGU | L1, L7 |
| 3 | Clés API hors du front | S11 (déjà là) |
| 4 | Forcer le HTTPS | S13 |
| 5 | Bandeau de consentement cookies | L6 (nuancé) |
| 6 | Méta-titres et méta-descriptions | R2 |
| 7-8 | Image de partage réseaux sociaux, favicon | R10 |
| 9 | Sitemap et robots.txt | R9 |
| 10 | Textes alternatifs des images | R3 (déjà là) |
| 11-12 | Compresser les images, tester la vitesse | T1 |
| 13 | Contraste des couleurs | T3 |
| 14 | Responsive | T2 |
| 15-16 | Page 404 personnalisée, liens cassés | T4 |
| 17-18 | Validation des formulaires, anti-spam | S14 |
| 19 | Outil d'analytics | L6 (Umami, déjà là) |
| 20 | Un seul call-to-action clair | D12 |

- Limites : la vidéo oublie les mentions légales, obligatoires en France pour tout site pro (ajoutées dans L7). Les CGU ne sont utiles que si les utilisateurs ont un compte. Le bandeau cookies n'est obligatoire que si un outil pose des cookies non exemptés : avec Umami seul, il n'en faut pas.

---

## 23. 10 choses à faire après la mise en ligne d'un site

- Source : @nicholas.kw.cheung, 26 s, en anglais, https://vm.tiktok.com/ZGd4mrRuK/ (44,4 K vues, 3,2 K likes). Titre : « 10 things to do after website goes live that gets you customer ».
- Mots mal transcrits corrigés : « Robotics T » = robots.txt, « Microsoft Charity » = Microsoft Clarity, « Being Webmaster Tool » = Bing Webmaster Tools, « page speed » = PageSpeed Insights, « revealed sites » = review sites (sites d'avis).
- La liste : 1. Google Search Console. 2. Vérifier que robots.txt ne bloque pas les robots IA par accident. 3. Envoyer le sitemap XML. 4. Installer Microsoft Clarity. 5. Bing Webmaster Tools. 6. Google Business Profile. 7. Une landing page par service. 8. Titre de page au format « service + zone desservie ». 9. Tester la vitesse avec PageSpeed. 10. Créer des profils sur tous les sites d'avis (à l'écran : Google, Yelp, Trustpilot, Facebook).
- Dans le skill : R1, R2, R8, R9, T1, L6.
- Limites : Microsoft Clarity (cartes de chaleur, enregistrements de sessions) pose des cookies, donc en France il faut une bannière de consentement (L6). Yelp est peu utilisé en France : préférer la liste de la source 13 (Avis Vérifiés, Pages Jaunes…).

---

## 24. Des textes de boutons qu'on a envie de cliquer

- Source : @matteocourquin, 21 s, https://vm.tiktok.com/ZGd4m1r1c/ (2,1 K vues). Titre : « STOP les CTA's que personne n'a envie de cliquer ! »

| À éviter | À utiliser à la place |
|---|---|
| Acheter | Trouver ma taille |
| Cliquez ici | Obtenir mes -20 % |
| En savoir plus | Voir comment ça marche |
| Valider | Recevoir mon code |
| Acheter maintenant | Réserver le mien avant rupture |
| Voir les soldes | Profiter des -40 % avant minuit |
| Voir plus | Voir les best-sellers |
| Commencer | Composer mon pack |
| Jeter un œil | Finaliser ma commande |
| Découvrir | Faire le test |

- Principe : le bouton dit ce que le client obtient, souvent à la 1re personne (« mon », « ma »).
- Limite : « avant rupture » et « avant minuit » ne sont permis que si c'est vrai. Annoncer faussement une offre limitée dans le temps est une pratique commerciale trompeuse (Code de la consommation). Règle D12.

---

## 25. Redesign « premium » de deux sites : atbike et Carglow

- Source : @tekiyo_, 1 min 52, https://vm.tiktok.com/ZGd4mRWC7/ (66 K vues, 12,6 K likes). Description : « vous savez où nous trouver ».
- Format : maquettes en noir et blanc sur une grille de colonnes en pointillés rouges, « pour que vous captiez que l'architecture compte plus que le style ».
- Mots mal transcrits corrigés : « At-bike » = atbike, « Carglot » = Carglow, « bugettis » = Bugatti, « On verre » = On vire, « Techio » = Tekiyo.
- **atbike** (location de vélos) :
  1. Menu : on enlève « Accueil », les raccourcis, les pastilles et le sélecteur de langue. Résultat : 4 liens, 1 bouton, une seule police, « pour réduire la charge cognitive ». → D13
  2. Photo du haut : un paysage où on va rouler au lieu de l'atelier. « Si je vais chez le boulanger, je veux qu'il me parle de ses baguettes, pas de son four. » → D14
  3. Titre en bas à gauche, texte du bouton réécrit pour qu'on comprenne ce qui se passe au clic. → D12
  4. Logo : partir d'une forme que tout le monde connaît, l'incliner suffit à donner du mouvement.
- **Carglow** (nettoyage de voitures de luxe à domicile, Suisse romande) :
  1. On enlève les bannières, les effets de verre et le fond bleu des pastilles « générés par Claude ». → D9
  2. Photo dans la moitié basse, texte noir sur blanc. Titre plus court à gauche, preuve sociale à droite.
  3. Boutons moins arrondis « pour s'adapter à une cible à fort pouvoir d'achat ». → D15
  4. Logo : reprend l'idée de brillance (une étoile), avec plus de caractère.
- Conclusion : « Si c'est beau, ça paraît compétent. Un logo propre, c'est un service fiable. Un site moche, c'est une boîte douteuse. » → B3
- Limites : la vidéo dit qu'un site se traduit tout seul selon la langue de l'appareil « depuis 1996 ». C'est faux : c'est le navigateur qui propose une traduction automatique, de qualité variable. Un site qui existe vraiment en plusieurs langues garde un sélecteur discret. Les arrondis selon la cible (D15) sont un avis de l'auteur, sans chiffres.

---

## 26. 8 ressources pour faire du web design avec l'IA

- Source : @promptolog, diaporama de 10 images, https://vm.tiktok.com/ZGd4aw5yf/ (`/photo/7704727883666787616`). Légende : « Voici 8 ressources qui vont te faire gagner du temps si tu fais du web design avec l'IA. »

| Outil | Ce que c'est (diaporama) |
|---|---|
| Studio Motionsites (studio.motionsites.ai) | Générateur de sites par IA, présenté comme une alternative moins chère à Lovable |
| Land-book (land-book.com) | Sélection de landing pages pour l'inspiration |
| Motionsites (motionsites.ai) | 800+ prompts de sites premium avec effets 3D et animations, à copier dans Claude |
| Recent Design (recent.design) | Galerie de références web design |
| Landdding (landdding.com) | Landing pages particulièrement bien conçues |
| Godly (godly.website) | Sites primés et créations originales |
| 60fps (60fps.design) | Animations et interactions d'interfaces mobiles |
| Font in Logo (fontinlogo.com) | Retrouver la police des logos de grandes marques |

- Vérifié le 2026-12-08 : godly.website redirige vers recent.design (`?ref=godly`), Godly et Recent Design sont donc le même site (les slides 5 et 7 montrent la même interface). Land-book bloque les requêtes automatiques (Cloudflare) mais existe. Les autres répondent normalement.
- Dans le skill : W4. Studio Motionsites n'y est pas : c'est un concurrent de Lovable, pas utile quand on code avec Claude.

---

## 27. 10 animations à demander à Claude Code

- Source : @cenit.ma, 1 min 33, https://vm.tiktok.com/ZGd4H96yL/ (7,3 K vues, 444 likes). Description : « 10 animations à demander à Claude Code pour un site qui a l'air pro. »
- Idée : Claude sait faire ces animations, il suffit de connaître leur nom. Même principe que W2 pour les styles.
- Mot mal transcrit corrigé : « Overfeedback » = Hover Feedback.

| # | Animation | Ce que ça fait (vidéo) | Ligne de CSS montrée |
|---|---|---|---|
| 1 | Magnetic Button | Le bouton est attiré par la souris comme un aimant, puis revient | `transform: translate(-46px, -2px)` |
| 2 | Cursor Spotlight | Halo lumineux qui suit la souris et éclaire les bords proches, pour les fonds sombres | |
| 3 | Tilt Card | Les cartes s'inclinent selon la souris, effet 3D | |
| 4 | Scroll Reveal | Les sections apparaissent au scroll | `opacity: 0 → 1 · translateY(60px → 0)` |
| 5 | Sticky Nav | Le menu reste en haut, rétrécit, verre dépoli | `backdrop-filter: blur(18px)` |
| 6-10 | Hover Feedback, Dropdown Menu, Custom Cursor, Smooth Scrolling, Back-to-Top Button | Juste cités, sans démo | |

- Dans le skill : D16, et un renvoi dans W2.
- Limites :
  - Plusieurs effets contredisent D9, D11 et la passe unslop de `/redesign`, qui enlève les mouvements de plus de quelques pixels au survol et le fondu sur chaque section. Un bouton qui bouge de 46 px sera supprimé : rester à quelques pixels ou quelques degrés.
  - Custom cursor : remplace le curseur du système, moins lisible, inutile au toucher.
  - Smooth scrolling en JavaScript : prend le contrôle du scroll et gêne trackpads et lecteurs d'écran. `scroll-behavior: smooth` en CSS suffit pour les liens d'ancre.
  - Magnetic button, spotlight et tilt n'ont pas de sens sur téléphone : les réserver aux souris (`@media (hover: hover) and (pointer: fine)`).

---

## 28. 10 lois UX expliquées en images

- Source : @ux_snacks, diaporama de 12 images, https://vm.tiktok.com/ZGd4xrpVv/ (`/photo/7694529429711686933`). 549 likes, 716 favoris, 103 partages. Titre : « 10 UX/UI Laws Explained Visually ». Les slides sont signées @vamshi.work : c'est un repost.
- Format de chaque slide : la loi, une phrase-résumé, un exemple « à éviter » contre « à faire », « use it for », et une leçon dans une bande noire.

| # | Loi | Résumé (slide) | Dans le skill |
|---|---|---|---|
| 1 | Fitts | Plus grand et plus proche = plus facile à cliquer. Pour les CTA, les cibles tactiles mobiles, la navigation | D17 |
| 2 | Hick | Plus de choix = décision plus lente. 3 formules au lieu de 8 | D7 |
| 3 | Jakob | Les gens s'attendent à ce que ton site marche comme ceux qu'ils connaissent | D17 |
| 4 | Miller | On retient peu d'informations à la fois : regrouper les champs (Perso / Adresse / Travail) au lieu de les aligner | D2 |
| 5 | Von Restorff | L'élément différent est retenu : l'action principale se démarque, le contraste reste rare | D7, D12 |
| 6 | Proximité | Ce qui est proche semble lié : « Mot de passe oublié ? » collé au champ mot de passe | D2 |
| 7 | Tesler | La complexité ne disparaît pas, on choisit qui s'en charge : le site déduit indicatif, devise et fuseau du pays | D2 |
| 8 | Zeigarnik | On retient les tâches pas finies : barre de progression « 80 % » pour pousser à terminer | D2, D6 |
| 9 | Esthétique-utilisabilité | Une interface soignée paraît plus facile, mais le beau ne sauve pas une mauvaise UX | B3 |
| 10 | Peak-end | On retient le pic et la fin : finir sur « Commande confirmée, livrée mardi » plutôt qu'un numéro de transaction | D5 |

- Dernière slide : pub pour un ebook UX de 510 pages (« 100 % positive reviews », lien en bio). Rien à garder.
- Limite : la taille des cibles tactiles n'est pas chiffrée dans la vidéo. Le chiffre de D17 vient des recommandations Apple (44 pt) et du critère WCAG 2.2 « Target Size (Minimum) » (24 px).

---

## 29. 20 détails qui séparent une interface pro d'une interface amateur

- Source : @matteocourquin, 1 min 04, https://vm.tiktok.com/ZGd4xUJnM/ (5,1 K vues, 481 likes). Description : « La dernière est ma préférée ! »
- Transcription très abîmée (débit rapide) : la liste vient des images, qui l'affichent au-dessus de sa tête. Chaque point a une carte avant/après avec la ligne de CSS clé.

| # | Détail (vidéo) | CSS montré | Règle |
|---|---|---|---|
| 1 | Paragraphes longs alignés à gauche | | D18 |
| 2 | Texte du bouton = ½ de sa hauteur | | D18 |
| 3 | Texte courant en regular ; si tout est en gras, rien ne ressort | `p { color: #6b7280 }` | D18 |
| 4 | Gris pur = terne, le teinter de bleu | | D18 |
| 5 | « Supprimer » à l'écart d'« Enregistrer » | | D18 |
| 6 | Titres : line-height plus serré que le texte courant | avant `h1 { line-height: 1.5 }` | D18 |
| 7 | Plusieurs petites ombres plutôt qu'une grosse | | D18 |
| 8 | Libellés en casse de phrase, pas une majuscule à chaque mot | | D18 |
| 9 | Sur fond coloré, texte teinté au lieu de noir pur | | D18 |
| 10 | Textes de tailles différentes alignés sur la baseline, pas au centre | | D18 |
| 11 | Label au-dessus du champ (le placeholder disparaît quand on tape) | | D18 |
| 12 | Même teinte (hue) pour toutes les nuances d'une couleur | | D18 |
| 13 | Padding : plus sur les côtés qu'en haut | `.toast { padding: 12px 22px }` | D18 |
| 14 | Un bouton qui dit l'action, pas « Valider » | | D12 |
| 15 | Plus d'espace au-dessus des titres qu'en dessous | | D18 |
| 16 | Dark mode : couleur de marque adoucie | | D18 |
| 17 | Chiffres alignés à droite dans un tableau | | D18 |
| 18 | Textes empilés : écart selon la hauteur du plus petit | | D18 |
| 19 | Un CTA par état vide | `.empty-state { + CTA }` | D18 |
| 20 | Sur une landing, CTA bien plus gros que ce qui paraît normal | `.cta { font-size: 22px }` | D17 |

- Mots mal transcrits corrigés : « line-aid » = line-height, « grossomme » = grosse ombre, « playsolders » = placeholders, « eau » = hue, « citier » = CTA, « anti-state » = empty state.
- Limites :
  - « Texte = ½ du bouton » est un ordre de grandeur : un bouton de 44 px aurait un texte de 22 px, ce qui ne colle qu'aux gros CTA. Les boutons courants tournent plutôt autour de 16 px pour 40 à 48 px.
  - Le point 18 n'est pas illustré clairement : lu comme « l'écart entre deux textes empilés se règle sur la taille du plus petit ».
  - Beaucoup de points recoupent la passe unslop de `/redesign` (gris teintés, casse de phrase, espace au-dessus des titres, chiffres tabulaires). D18 les rend valables aussi pour les sites faits sans `/redesign`.

---

## 30. Tricher pour que ton app paraisse plus rapide

- Source : @matteocourquin, 39 s, https://vm.tiktok.com/ZGd4xDjQ9/ (3,2 K vues, 239 likes). Description : « La dernière change clairement la donne ! »
- Accroche : « des techniques de triche pour faire croire que ton app est plus rapide ». Chaque point est montré sur une carte d'interface en verre au-dessus de sa tête.
- La liste :
  1. Skeleton au lieu d'un spinner : il montre la forme des données à venir, on a l'impression que c'est déjà chargé.
  2. Optimistic update : l'animation d'une action se lance avant que le serveur confirme.
  3. Upload commencé avant le clic sur « Publier ».
  4. Contenu suivant chargé à l'avance, comme Instagram : le post d'en dessous est déjà là quand on scrolle.
  5. Pas de spinner sur un chargement très rapide.
  6. Dire ce qui se passe vraiment au lieu de « Chargement » : l'attente paraît utile.
  7. Recherche lancée pendant la frappe : les résultats arrivent avant la fin de la saisie (démo : « latte macchiato »).
  8. Animations légères et très courtes.
  9. Barre de progression accélérée : à la fin, elle paraît plus rapide qu'une barre constante (démo : « Constante 93 % » contre « Accélérée 74 % »). Déjà dans D6 (source 6, même auteur).
- Mots mal transcrits corrigés : « plôde » = upload, « poste » = post.
- Dans le skill : T5, et D6.
- Limites et ajouts (pas dans la vidéo) :
  - Les seuils (300 ms pour le spinner, 250 ms entre deux recherches, 150 à 300 ms pour les animations) sont des valeurs courantes ajoutées par moi, la vidéo n'en donne aucun.
  - Optimistic update : si le serveur refuse, l'interface doit revenir en arrière et le dire. Sinon l'utilisateur croit que son action est enregistrée alors qu'elle est perdue.
  - Upload anticipé : le fichier part avant que la personne ait décidé de publier. S'il n'est jamais publié, il faut l'effacer (S9) et le prévoir dans la politique de confidentialité (L1).
  - Préchargement : sur un site, la Speculation Rules API précharge la page suivante au survol d'un lien. À doser sur mobile (données).
  - La plupart de ces techniques visent une app ou un SaaS. Pour un site vitrine, T5 se limite souvent au préchargement et aux animations courtes.

---

## 31. 10 détails d'animation et de psychologie d'interface

- Source : @matteocourquin, 45 s, https://vm.tiktok.com/ZGd4xBPkn/ (21,6 K vues, 1,6 K likes). Description : « Le dernier est le meilleur ! »
- Même format que la source 29 : liste 1 → 10 au-dessus de sa tête, carte avant/après pour chaque point.

| # | Point (vidéo) | Démo avant → après | Règle |
|---|---|---|---|
| 1 | Une pulsation pour confirmer | « Changement sec » → « Coche + pulsation » sur un bouton « Enregistré » | D19 |
| 2 | Agrandir au lieu de remplacer : l'œil ne perd jamais l'élément | | D19 |
| 3 | Changer d'icône avec un flou : un remplacement d'un coup fait bug, le flou donne l'impression qu'elle se transforme | | D19 |
| 4 | Effet élastique au bout : un blocage sec fait bug, une résistance fait naturel | | D19 |
| 5 | Révéler avec un masque : un fondu passe, un balayage fait une vraie entrée | | D19 |
| 6 | Un seul point focal : si tout attire l'œil, rien ne ressort | « Tout crie » → « Le fond s'efface » derrière une fenêtre « Renommer » | D19 |
| 7 | Fréquent = moins d'animation : vue 100 fois par jour, elle agace | | D19 |
| 8 | Loi de Fitts : gros et proche bat petit et loin | | D17 (déjà là, source 28) |
| 9 | Loi de Hick : chaque choix en plus fait hésiter, alléger le menu | | D7, D13 (déjà là) |
| 10 | Seuil de Doherty : répondre en moins de 400 ms | « Attend le serveur » (spinner, 128) → « Réponse immédiate » (cœur rempli, 129) | T5 |

- Mots mal transcrits corrigés : « sein enregistré » = simple « enregistré », « Fitz » = Fitts, « Mais en avant… est-on plus reste ? » = « Mets en avant un seul point à la fois… estompe le reste ».
- Limites :
  - L'effet élastique est déjà natif sur iPhone et Mac. Le recoder sur le scroll de toute la page revient à détourner le scroll (interdit par D16) : seulement sur un composant qu'on fait glisser, comme un carrousel.
  - Le masque qui balaie compte comme l'entrée principale de la page : un seul, pas sur chaque section (D11, D16, passe unslop).
  - La démo du point 10 est un optimistic update (T5, source 30) : même idée, ici avec un seuil chiffré.

---

## 32. Optimiser une page de prix faite par l'IA

- Source : @matteocourquin, 23 s, https://vm.tiktok.com/ZGd4x6Xw1/ (19,2 K vues, 1,4 K likes). Description : « J'optimise la conversion de cette page IA dégueu. »
- Une maquette de page de prix (Gratuit / Pro / Équipe) est corrigée en 6 étapes numérotées dans le coin.
- **Avant** (sortie de l'IA) : petit interrupteur Mensuel/Annuel, badge « Populaire ! » discret, trois boutons gris identiques « Commencer », prix 0 € / 20 € / 50 €, tableau comparatif collé dessous.
- Les 6 étapes :
  1. Montrer les fonctionnalités les plus importantes, tout le reste dans un tableau à part.
  2. Agrandir le prix, le rendre plus lisible, enlever le superflu.
  3. Faire du plan populaire le choix évident.
  4. Améliorer la bascule mensuel/annuel et afficher l'économie à l'année.
  5. Enlever les boutons vagues, dire exactement ce qui se passe au clic.
  6. Ajouter de la réassurance au moment de payer.
- **Après** : bascule en deux boutons « Mensuel | Annuel −20 % », Pro encadré en bleu avec « Le plus choisi », prix barrés 20 € → 16 € et 50 € → 40 € avec « Économise 48 €/an » et « Économise 120 €/an », boutons « Créer mon compte » (contour), « Essayer 14 jours » (plein), « Parler à l'équipe » (contour), ligne « Paiement sécurisé · Sans engagement · Remboursé 30 j », puis « ★★★★★ 4,9/5 · 2 400 clients satisfaits ».
- Mots mal transcrits corrigés : « Liat sort » = l'IA sort, « A grandit » = agrandis, « quand on crie » = quand on clique. « Le bas du superflu » est probablement « le blabla superflu ».
- Dans le skill : D20 (D7 y renvoie), D12, L2, L4.
- Limites (droit français, pas dans la vidéo) :
  - Prix barré : ici, c'est le prix mensuel comparé à l'annuel, pas une promotion. Il ne doit pas ressembler à une réduction temporaire. Une vraie annonce de réduction doit partir du prix le plus bas pratiqué dans les 30 jours d'avant.
  - Afficher le montant réellement facturé à l'année : « 16 €/mois » seul cache qu'on paie 192 € d'un coup.
  - Prix TTC obligatoire pour les particuliers.
  - « Remboursé 30 j », « 4,9/5 » et « 2 400 clients » doivent être vrais et vérifiables (L2). Sinon, on les enlève.

---

## 33. La règle 60-30-10 pour les couleurs d'une app

- Source : @matteocourquin, 46 s, https://vm.tiktok.com/ZGd4x8HxT/ (26,2 K vues, 2 K likes). Description : « Les apps multicolor ça pique les yeux... »
- Accroche : arrête de choisir tes couleurs au hasard parce que ça fait stylé.
- Exemples : sur Spotify, le vert sert presque seulement au bouton lecture. Sur Pinterest, le rouge sert presque seulement au bouton « Enregistrer ». Sur PayPal, le bleu ne ressort que quand on paie ou envoie de l'argent.
- Les 4 règles (comptées à rebours) :
  4. 60 % = le fond. Blanc pour un rendu propre, presque noir pour un rendu tech.
  3. 30 % = une nuance du 60 % : les cartes un peu plus claires ou plus foncées, ça donne de la profondeur.
  2. 10 % = la couleur de marque, sur tout ce que l'utilisateur doit toucher.
  1. Test des yeux plissés : si plus d'une chose ressort, la couleur de marque est trop partout. Démo : maquette arc-en-ciel « avant », maquette grise avec un seul bouton orange « après ».
- Mots mal transcrits corrigés : « 70-30-10 » = 60-30-10 (affiché à l'écran), « le verre » = le vert, « ton âme » = ton app.
- Dans le skill : D21. Recoupe D7 (une seule offre mise en avant), D18 (couleurs) et la passe unslop de `/redesign` (une seule couleur d'accent).
- Limites :
  - Les pourcentages parlent de surface à l'écran, pas du nombre de couleurs.
  - Les couleurs d'état (rouge erreur, vert succès) restent à part du 10 %, utilisées seulement quand elles ont un sens.
  - Le 10 % de marque doit quand même passer le contraste de T3 quand il porte du texte.

---

## 34. Arrondis imbriqués : la règle simple

- Source : @matteocourquin, 19 s, https://vm.tiktok.com/ZGd4xFmV6/ (1 K vues, 13 likes). Description : « Simple ! »
- Idée : des arrondis choisis au hasard et mal alignés sautent aux yeux. Règle : arrondi intérieur + espace autour de l'élément = arrondi extérieur. Exemple : 24 + 16 = 40.
- Mots mal transcrits corrigés : « corneurs Radius » = corner radius, « en nuit » = en UI.
- Dans le skill : D18 (ligne Arrondis imbriqués). D15 choisit le niveau d'arrondi général, cette règle garde les arrondis cohérents entre eux.
- Limite : quand on part de l'extérieur, l'arrondi intérieur peut tomber trop bas. Garder au moins 4 px (même seuil que la passe unslop de `/redesign`).

---

## 35. Dos & Don'ts UI Design (diaporama)

- Source : @ux_snacks, diaporama de 6 images signées @yosribayoudh (UI UX Designer), https://vm.tiktok.com/ZGd4QroQR/ (438 likes, 358 favoris, 44 partages, 1 commentaire). Légende : « Quick UI Design Tips… became a great UX Designer Now! », pub pour un ebook UX/UI.
- Chaque slide oppose une carte « Do » (vert) et une carte « Don't » (rouge), avec la règle en une phrase dessous.

| Slide | Règle (en anglais sur la slide) | Démo Do → Don't | Dans le skill |
|---|---|---|---|
| 2 | Montrer la progression dans un formulaire en plusieurs étapes, pour qu'on sache combien il en reste | Paiement avec les étapes 1-2-3 en haut → même formulaire sans repère | D2 (déjà là, source 28) |
| 3 | Des points courts avec icône se lisent mieux qu'un paragraphe | « Key Features » : 3 lignes icône + titre + une phrase → un bloc de texte | D18, ligne Texte |
| 4 | Rouge pour les actions destructives, pour éviter les clics par erreur | « Delete Account » avec « Cancel » gris et « Yes, Delete » rouge | D18, ligne Composants |
| 5 | Le texte du bouton dit ce qui se passe ensuite | « Create Account » → « Next » | D12 (déjà là) |

- Slide 1 : couverture. Slide 6 : pub pour un ebook UX/UI de 510 pages (« lien en bio »), ignorée.
- Récupération : les slides 2 et 4 renvoyaient des erreurs 403/429/503 avec curl. Lues depuis le navigateur intégré, une fois chargées dans la page.
- Limites :
  - La carte « Do » de la slide 3 écrit chaque mot avec une majuscule (« Keep Your Account And Personal… »), ce qui contredit D18 (casse de phrase). Garder l'idée, pas la casse.
  - Des icônes simples et du même jeu, pas des emojis (c'est un signe « fait par IA » pour la passe unslop).
  - Le rouge seul ne suffit pas (daltonisme) : le libellé du bouton doit aussi dire l'action (T3, accessibilité).
- Format : même compte que la source 28. Ici encore plus de favoris que de likes en proportion (358 pour 438).

---

## 36. Liquid Glass UI (site, pas un TikTok)

- Source : https://liquidglass.onemorethink.dev/docs, envoyé par l'utilisateur. Code sur GitHub : bilalgursen/liquid-glass (licence MIT, environ 4,8 K étoiles, mis à jour le 2026-12-10, un seul développeur). Version 3.2 au moment de la lecture.
- Ce que c'est : des composants React en verre liquide, dessinés en WebGL2. Le verre réfracte vraiment ce qui passe derrière, avec des ressorts physiques.
- 21 composants : bouton, bouton d'action (la flèche fond comme une goutte), onglets (la sélection est une loupe qui glisse), badge, glisser pour confirmer, carte, slider, interrupteur, case à cocher, liste déroulante, groupe de boutons, menu déroulant, menu, popover, recherche, champ, fenêtre, accordéon, toast, roue de dates, transition de page (« Sweep »).
- Fonctionnement :
  - Un seul contexte WebGL2 dessine tout le verre de la page (sauf slider, interrupteur et case à cocher, qui ont le leur). Le verre est un canvas derrière tes propres éléments HTML.
  - La boucle de rendu s'arrête quand rien ne bouge.
  - Sans WebGL2, ou avant la première image, chaque composant garde un style CSS normal, jamais une boîte vide.
  - Avec « réduire les animations », les ressorts s'arrêtent.
  - Clavier, focus et ARIA viennent d'une couche « UI SDK ».
- Installation : React 19, Tailwind CSS v4 et l'alias `@/`. Commande shadcn (tous les composants dans `components/liquid-glass/`, ou un par un), ou copie du dossier à la main. Aucune dépendance npm.
- Leur règle : copier les fichiers tels quels. Le rendu tient aux valeurs exactes du shader et des ressorts, on personnalise seulement par les props et les classes.
- Pour les IA : `/llms.txt`, `/llms-full.txt`, chaque page en Markdown, et un skill (`npx skills add bilalgursen/liquid-glass`).
- Dans le skill : W2. Dans `/redesign` : thème glass, fin de la section 9 (option pour les sites React 19 + Tailwind v4).
- Limites :
  - Uniquement React 19 + Tailwind v4. Pour du HTML/CSS simple, Vue ou WordPress, le thème glass de `/redesign` garde son effet CSS (une lentille SVG qui ne déforme que dans Chrome, Edge et les navigateurs du même moteur).
  - L'installation télécharge du code : demander avant.
  - Chaque surface en verre sollicite la carte graphique du téléphone : quelques contrôles par écran, pas toute la page (W2, D9).
  - Projet maintenu par une seule personne : vérifier qu'il est encore mis à jour avant de l'utiliser sur un site client.
  - Le skill qu'ils proposent n'est pas installé ici : à décider par l'utilisateur.

---

## 37. Arrondis imbriqués, version précédente

- Source : @matteocourquin, 20 s, https://vm.tiktok.com/ZGd4QNpUo/ (2,3 K vues, 77 likes). Description : « Ajuste tes border radius ! »
- Même règle que la source 34, publiée avant elle : rayon extérieur = rayon intérieur + padding. Une carte montre un bouton dans une carte arrondie, puis les deux arrondis repérés et validés.
- Seul ajout : c'est un détail qu'on remarque sans savoir le nommer, et des arrondis bien emboîtés rendent tout de suite l'interface « propre et maîtrisée ».
- Dans le skill : D18, ligne Arrondis imbriqués (aucune règle nouvelle).
- Limite : le bouton de la démo s'appelle « Valider », que D12 interdit.

---

## 38. Les 20 choses à demander à Claude, reprises par un autre créateur

- Source : @pierrick.ia, 69 s, https://vm.tiktok.com/ZGd4C9s8L/ (17,2 K vues, 899 likes). Description : « 20 choses à demander à Claude avant de lancer ton site. Guide : mot-clé CHECKLIST dans le lien en bio. »
- Mêmes 20 points que la source 22, dans le même ordre : confidentialité, CGU, secrets hors du front, HTTPS, consentement cookies, méta-titres, image de partage, favicon, sitemap et robots.txt, alt, compression, vitesse, contraste, mobile, 404, liens cassés, validation des formulaires, anti-spam, mesure d'audience, un seul appel à l'action.
- Aucune règle nouvelle : tout est déjà couvert (tableau de la source 22). Les limites de la source 22 restent valables (mentions légales oubliées, CGU seulement avec des comptes, bandeau cookies seulement si un outil pose des cookies).
- Mots mal transcrits corrigés : « bordeaux » = bandeau, « tapage » = ta page.
- Format : la liste dure 50 s, puis 20 s pour récupérer un guide (« abonne-toi, lien en bio, tape le mot-clé CHECKLIST »). C'est le même aimant à contacts que « Commente MOT ». Une checklist qui marche est reprise telle quelle par d'autres comptes.

---

## 39. 7 outils pour que Claude fasse de meilleurs designs (diaporama)

- Source : @franceiamedia (France IA), diaporama de 9 images, https://vm.tiktok.com/ZGd4XEWd9/ (1,2 K likes, 2,5 K favoris, 309 partages, 6 commentaires). Titre : « 7 outils pour améliorer le design de sites créés par Claude AI ».
- Idée : Claude n'est pas mauvais en design, il lui manque des outils. Sans consignes, il ne choisit pas de style, n'a pas de bibliothèque d'animations et ne regarde pas son propre rendu.

| # | Outil (slide) | Ce qu'il apporte | Dépôt, vérifié le 2026-12-11 | Dans le skill |
|---|---|---|---|---|
| 1 | Taste Skill | Direction artistique, vraies images, vérification dans un navigateur | Leonxlnx/taste-skill, MIT, ~128 K ★ | W5 |
| 2 | Impeccable | 24 commandes (polish, audit, critique…) et 62 règles contre les défauts des pages faites par IA | pbakaus/impeccable, Apache-2.0, ~125 K ★ | Déjà installé, option de `/redesign` |
| 3 | React Bits | 215+ composants animés gratuits, avec démo | DavidHDev/react-bits, ~54 K ★ | D9 (déjà là, source 19) |
| 4 | GSAP Skills | Animations au scroll et enchaînements, écrits par l'équipe GSAP | greensock/gsap-skills, MIT, ~20 K ★ | W5 |
| 5 | Playwright CLI | Claude ouvre le site, clique, fait des captures | microsoft/playwright-cli, Apache-2.0, ~16 K ★ | W5 (le navigateur intégré suffit) |
| 6 | transitions.dev | 43+ transitions à coller, une partie payante | Jakubantalik/transitions.dev, licence non précisée, ~6,8 K ★ | W5 |
| 7 | designlang | Lit le design d'un site à partir de son adresse (17+ fichiers : couleurs, polices, espacements) | Manavarya09/design-extract, MIT, ~5,3 K ★ | W5 |

- Conseils de la légende : commencer par un ou deux outils, pas les sept. designlang pour s'inspirer, pas pour copier l'identité d'une marque.
- Limites (pas dans le diaporama) :
  - Taste Skill, Impeccable et unslop font en partie le même travail. Les lancer l'un après l'autre sur une même page donne des directions qui se contredisent. `/redesign` lance déjà unslop, et Impeccable en option.
  - GSAP est gratuit, même pour un usage commercial (dit la slide), mais sous sa propre licence, pas MIT : seuls les skills sont MIT. Son plugin ScrollSmoother détourne le scroll, ce que D16 exclut.
  - transitions.dev n'affiche pas de licence standard sur GitHub : vérifier les conditions avant de l'utiliser sur un site client.
  - Copier les couleurs, la police et la mise en page d'une marque concurrente expose à la concurrence déloyale ou au parasitisme. designlang sert à étudier.
  - Les chiffres (215 composants, 43 transitions, 24 commandes, 62 règles) sont ceux des slides, ils changent avec les versions.
- Format : chaque slide suit le même gabarit (« OUTIL N · thème », titre avec mots en bleu, capture du dépôt, adresse GitHub et licence en bas, barre de progression), et la dernière slide récapitule les 7. Deux fois plus de favoris que de likes : une liste d'outils se garde pour plus tard.

---

## 40. 20 contrôles de sécurité à donner à Claude (en anglais)

- Source : @yatesvids, 25 s, https://vm.tiktok.com/ZGd4X7Ppj/ (62,4 K vues, 4,2 K likes). Description : « 20 essential website security checks (give this list to Claude). If you vibecoded your website and don't have technical experience, you need to make sure you check all of these things. »
- Format : liste 1 → 20 qui se remplit en deux colonnes au-dessus de sa tête, lue d'une traite en 25 s, sans explication.

| # | Point (vidéo) | Règle |
|---|---|---|
| 1 | Cacher les clés API | S11 (déjà là) |
| 2-3 | Vérifier les variables d'environnement, chercher des clés dans l'historique git | S15 |
| 4-6 | Protéger les routes admin, ajouter l'authentification, vérifier les permissions | S16 (S7 pour l'admin) |
| 7 | Nettoyer ce que l'utilisateur envoie | S14, S17 |
| 8-9 | Protéger contre le XSS et l'injection SQL | S17 |
| 10 | Vérifier les règles de la base de données | S16 |
| 11 | Limiter le nombre de requêtes | S16 (S1 pour la connexion) |
| 12 | Plafond de dépenses | S15 |
| 13 | Uploads sécurisés | S17 (S8, S9) |
| 14-15 | Protection CSRF, réglages CORS | S17 |
| 16 | HTTPS | S13 (déjà là) |
| 17-19 | En-têtes de sécurité, cookies sécurisés, mode debug coupé | S18 |
| 20 | Vérifier les réglages de production | S18 |

- Mots mal transcrits corrigés : « get history » = git history, « cause settings » = CORS settings.
- Limites et ajouts (pas dans la vidéo) :
  - Pensée pour une app avec comptes et base de données. Sur un site vitrine statique, la plupart des points sont sans objet : seuls HTTPS, les en-têtes et le formulaire restent.
  - « Nettoyer les entrées » ne suffit pas contre le XSS : il faut aussi que l'affichage échappe le texte (React le fait par défaut, sauf `dangerouslySetInnerHTML`).
  - Une clé trouvée dans l'historique git doit être régénérée, pas seulement effacée : elle a pu être copiée.
  - Le plafond de dépenses protège la facture si une clé fuit ou si un robot abuse d'une API IA (lien avec S11).
  - Outils ajoutés par moi : `gitleaks` pour l'historique git, securityheaders.com pour les en-têtes.

---

## 41. 20 points de sécurité avant de lancer une app vibecodée

- Source : @thesaasdaddy, 44 s, https://vm.tiktok.com/ZGd4XEFhJ/ (198,7 K vues, 15,3 K likes, la plus vue du lot). Description : « Enregistre avant ton lancement. J'en ai oublié ? Dis-le en commentaire. »
- Même format que la source 40 (liste 1 → 20 qui se remplit en deux colonnes, lue d'une traite), en français.

| # | Point (à l'écran) | Règle |
|---|---|---|
| 1-2 | Clés API dans `.env`, `.env` dans `.gitignore` | S15 |
| 3 | Rate limiting sur le login | S16, S1 |
| 4 | RLS activée | S16 |
| 5 | Mots de passe hachés | S19 |
| 6 | Droits vérifiés côté serveur | S16 |
| 7 | Clé publique côté client (jamais la secrète) | S19, S11 |
| 8 | HTTPS partout | S13 |
| 9 | Sessions qui expirent | S19 |
| 10 | Entrées validées | S14, S17 |
| 11-12 | Taille max des uploads, type de fichier vérifié | S17 |
| 13 | CORS configuré | S17 |
| 14 | Erreurs détaillées coupées en production | S18 |
| 15 | `console.log` propres | S20 |
| 16 | Un seul message d'erreur pour l'email et le mot de passe | S19 |
| 17 | Webhooks signés | S20 |
| 18 | Dépendances à jour | S20 |
| 19 | Email confirmé à l'inscription | S19 |
| 20 | Sauvegarde automatique | S20 |

- Transcription : entre 15 et 30 s, Whisper a répété « des textes » en boucle. La liste vient de la dernière image, où les 20 points sont affichés. « le corps configuré » = le CORS configuré, « web-books » = webhooks.
- Limites et ajouts (pas dans la vidéo) :
  - La clé publique (Supabase `anon`) n'est sans danger que si la RLS est active sur chaque table : les points 4 et 7 vont ensemble.
  - Une sauvegarde qu'on n'a jamais essayé de restaurer ne prouve rien.
  - Le message d'erreur unique vaut aussi pour « mot de passe oublié » : répondre « Si ce compte existe, un email a été envoyé ».
  - Hacher soi-même les mots de passe est rarement nécessaire : un service d'authentification (Supabase Auth, Clerk…) le fait déjà.
- Format : 4 fois plus de vues que la source 40 pour la même idée. Le titre « avant ton lancement » et la question « J'en ai oublié ? » poussent à enregistrer et à commenter.

---

## 42. « Hey Claude, je ne veux pas que mon site vibecodé se fasse hacker »

- Source : @yatesvids (même créateur que la source 40), 32 s, https://vm.tiktok.com/ZGd4XXjwg/ (397,9 K vues, 30,6 K likes, la plus vue du lot). Description : « Hey Claude I do not want my vibecoded website to get hacked… »
- Format : il récite un prompt à Claude d'une traite, et chaque demande apparaît autour de sa tête avec une coche verte (ou une croix rouge pour ce qu'on enlève : « debug mode », « remove unused packages »). Chute en blague : « Most importantly, make no mistakes. »
- Le prompt, dans l'ordre : cacher les clés API, vérifier les variables d'environnement, protéger les routes admin, une vraie authentification, chacun n'accède qu'à ce qu'il doit, nettoyer les formulaires, protéger contre le XSS, limiter les requêtes, sécuriser les endpoints API, vérifier le CORS, ajouter les en-têtes de sécurité, couper le mode debug, mettre à jour les dépendances, retirer ce qui ne sert pas, chercher les fichiers exposés, sécuriser la base, hacher les mots de passe, chercher des secrets dans l'historique git, lancer un audit de sécurité complet.
- Déjà couvert par S11 et S15 à S20 (sources 40 et 41). Deux ajouts :
  - Retirer les paquets inutilisés → S20.
  - Chercher les fichiers exposés → S18 (test : `/.env`, `/.git/config` et les sauvegardes doivent répondre 404).
- Mot mal transcrit corrigé : « cause settings » = CORS settings.
- Limites : « make no mistakes » ne remplace pas une vérification. Après le passage de Claude, tester soi-même les points qui se vérifient de l'extérieur : en-têtes (securityheaders.com), fichiers exposés, accès aux données d'un autre compte (S16).
- Format : la vidéo la plus vue des 42 (presque 400 K). Le prompt prêt à copier, dit comme si on parlait à Claude, marche mieux que la même liste lue comme une checklist (source 40, 62 K vues).

---

## 43. 18 obligations légales pour ton site web

- Source : @matteocourquin, 38 s, https://vm.tiktok.com/ZGd4XshyM/ (19,4 K vues, 1,2 K likes). Description : « Check les 18 ! » Accroche : « Tu peux te faire attaquer en justice si ton site n'a pas ces 18 choses. »
- Format habituel : carte « 18 obligations légales pour ton site web » qui se remplit au-dessus de sa tête, compteur 18/18.

| # | Point (à l'écran) | Règle |
|---|---|---|
| 1, 2, 5 | Bandeau cookies, tracking analytics, politique cookies | L6, L1 (déjà là) |
| 3 | Données minimales | L8, D2 |
| 4 | Politique de remboursement | L7 |
| 6 | Zéro faux avis (et pas de promesses non prouvées) | L2 (déjà là) |
| 7 | Intégrations tierces (YouTube, Maps…) | L6 |
| 8 | Site accessible | T6 |
| 9 | Consentement sur les formulaires | L8 |
| 10, 11, 16 | Confidentialité, CGV / CGU, mentions légales | L1, L7 (déjà là) |
| 12, 13 | Texte alternatif, contrastes | R3, T3 (déjà là) |
| 14, 15 | Formulaires utilisables au clavier, libellés de boutons clairs | T6, D12 |
| 17 | Droits des images | L9 |
| 18 | Lois locales | Ligne sous L9 |

- Mots mal transcrits corrigés : « bande d'eau » = bandeau, « collètes » = collectes, « formuleurs cancerokies » = formulaires (« cancerokies » vient sans doute de « et cookies »), « libérés des doutes » = libellés de boutons.
- Ajouts (pas dans la vidéo) :
  - Rétractation de 14 jours pour la vente en ligne à des particuliers, avec ses exceptions (produits sur mesure, par exemple).
  - Accessibilité : la directive européenne s'applique depuis le 28 juin 2025 au commerce en ligne et à plusieurs services, avec une exemption pour les micro-entreprises. À vérifier pour chaque client.
  - Intégrations : un aperçu cliquable qui charge le service au clic. Le domaine sans cookies de YouTube ne règle pas tout.
  - Case newsletter séparée et décochée : un consentement doit être libre et explicite.
- Limite : la vidéo mélange obligations légales et bonnes pratiques. La politique de remboursement ne concerne que la vente, les CGU que les sites avec comptes, et l'accessibilité n'est pas obligatoire pour tous.

---

## 44. 20 points pour que ton site ne se fasse pas hacker (version française)

- Source : @julienlallouche, 49 s, https://vm.tiktok.com/ZGd4XEFxC/ (2,7 K vues, 123 likes). Description : « Ton site est-il vraiment sécurisé ? 20 points à vérifier ! »
- Même liste que les sources 40 à 42, dite à la première personne (« je cache mes clés API côté serveur… »). Déjà couvert par S11 et S15 à S20, sauf deux points ajoutés à S20 :
  - Vérifier les paiements côté serveur.
  - Activer la double authentification sur GitHub et l'hébergeur.
- Mots mal transcrits corrigés : « clés à pays » = clés API, « moi un point off dans le guide ignore » = mon `.env` dans le `.gitignore`, « historique guide » = historique git, « roquette » = requête, « 8 points de mon API » = endpoints, « formuleurs » = formulaires, « aideurs » = headers, « héberdure » = hébergeur.
- Ajouts (pas dans la vidéo) : la double authentification vaut aussi pour le nom de domaine, la base et le prestataire de paiement. Un paiement se confirme par un webhook signé, jamais par la page de retour, qu'on peut ouvrir sans avoir payé.
- Format : 4e version de la même checklist sécurité en quelques jours. C'est la moins vue (2,7 K) : sans angle propre, la reprise ne marche pas.

---

## 45. 4 choses à vérifier avant de mettre en ligne un site fait avec l'IA

- Source : @matthis_rymav, 2 min 01, https://vm.tiktok.com/ZGd44e3vu/ (793 vues, 20 likes). Description : « Quoi vérifier avant de mettre en ligne un site fait à l'IA ? »
- Les 4 points, chacun montré sur un faux site « exemple.fr » :
  1. **Clés secrètes** : une clé (IA, envoi d'emails) visible dans le code, c'est comme le code de ta carte bancaire. Test : F12, puis chercher le nom du service, et repérer une longue suite de lettres et de chiffres à côté. → S11
  2. **Outils qu'on peut abuser** : son outil d'analyse mal configuré aurait pu être lancé des milliers de fois par quelqu'un, à ses frais. Démo : « Un plafond sur chaque outil payant », une liste de `POST /analyse` et une barre « Plafond ». → S15
  3. **Page 404** : l'IA oublie souvent de la faire. Une adresse inventée (`exemple.fr/page-inventee`) affiche la page d'accueil, et ça brouille le référencement. → T4
  4. **Textes** : l'IA invente des prix, des témoignages, des histoires, et écrit des textes qui « sentent l'IA ». Il recommande le dépôt GitHub Humanizer (blader/humanizer). → D22, L2
- Mots mal transcrits corrigés : « l'Ir » = l'IA, « enwad email » = envoi d'emails, « Thucard » = ta carte, « en tournoi » = en ton nom, « contrôle mage F » = Ctrl+F, « calta felci » = la checklist (probablement), « un visiteux » = sans visiteurs, « paria » = par l'IA.
- Ajouts (pas dans la vidéo) :
  - Ctrl+Maj+F dans les outils de développement cherche dans tous les fichiers chargés, alors que Ctrl+F ne cherche que dans la page.
  - Le skill humanizer est déjà installé dans ce Claude Code.
- Format : long (2 min), 4 points expliqués avec une démo chacun, fin en « commente CHECK » pour recevoir la checklist. Très peu de vues : sur ce sujet, les listes rapides de 20 points marchent beaucoup mieux (sources 40 à 42).

---

## 46. « Si c'est Claude qui a codé ton app, tes données sont peut-être ouvertes à tout le monde »

- Source : @techunlockedfr, 51 s, https://vm.tiktok.com/ZGd446sdA/ (4,8 K vues, 180 likes). Description : « Le skill s'appelle security-audit, sur le GitHub de Cloudflare. »
- Accroche : des chercheurs auraient trouvé plus de 16 000 bases Supabase ouvertes (passeports, messages privés, mots de passe en clair), parce que quand l'IA crée les tables, le verrou (RLS) n'est pas activé. Chiffre non vérifié. Le mécanisme est juste : une table créée en SQL n'a pas la RLS par défaut, celle créée dans l'éditeur de tables de Supabase l'a. → S16
- Démo : le skill security-audit de Cloudflare lancé sur une boutique faite exprès pour être piratée. Il trouve comment se connecter comme n'importe qui, même en admin, et lire le panier des autres clients. Un deuxième agent essaie de prouver que chaque faille est fausse. → W6
- Il précise : « lance-le seulement sur ton app à toi ». → W6
- Mots mal transcrits corrigés : « super base » = Supabase, « Lia » = l'IA, « admine » = admin, « pronte » = prompt.

## 47. Deux commandes gratuites de Claude Code pour sécuriser ton SaaS

- Source : @system_ia, 56 s, https://vm.tiktok.com/ZGd44RPJa/ (43,5 K vues, 1,7 K likes, la plus vue des 4). Description : « Comment sécuriser tes saas avec Claude ».
- `/code-review` : plusieurs agents relisent le code en parallèle (respect des consignes, respect de tes règles, bugs, sécurité et logique). → W6
- `/security-review` : plus ciblée. Mots de passe et clés dans le code, injections de commandes, authentification mal faite. → W6
- Mots mal transcrits corrigés : « Wadcoding » = vibecoding, « Cloudcode » = Claude Code.
- Limite : ces deux commandes relisent le code. Elles ne testent pas le site en ligne (en-têtes, fichiers exposés, plafonds de dépenses), d'où les tests manuels de S18 et S15.

## 48. Le skill de sécurité que Cloudflare utilise pour son propre code

- Source : @anthonyquinchon, 57 s, https://vm.tiktok.com/ZGd44BqpC/ (1,5 K vues, 57 likes). Description longue avec le mode d'emploi, fin en « Commente FAILLE ».
- Le skill : github.com/cloudflare/security-audit-skill, licence MIT, 84,9 K étoiles (vérifié le 11 décembre 2026 ; la source 46 disait « presque 70 000 »). Déjà installé dans ce Claude Code (`~/.claude/skills/security-audit`). D'après la vidéo, le système construit autour a relevé plus de 7 000 problèmes dans les projets de Cloudflare (non vérifié).
- Mode d'emploi en 3 étapes : installer le skill, ouvrir Claude Code dans le dossier de l'app et demander « Fais un audit de sécurité de ce projet », puis faire corriger les failles confirmées une par une. → W6
- Ce que fait l'audit : cartographie de l'app, une équipe d'agents qui fouille la connexion, la base, les API et l'injection de prompt, puis un autre agent chargé de prouver que chaque faille n'existe pas. À lancer avant chaque mise en ligne.
- Le skill lui-même précise qu'il ne lance l'audit complet que sur demande explicite (« audit complet », « pen test ») : il faut donc le demander en ces termes.

## 49. Une facture de 100 000 $ pour un site statique

- Source : @thedevrelmarkus, 1 min 41, https://vm.tiktok.com/ZGd44DvdE/ (27,9 K vues, 1,3 K likes). Description : « Why vibe coded website are not secure and can end up costing you. »
- L'histoire : en 2024, un site statique hébergé sur le plan gratuit de Netlify a subi une attaque par déni de service (DDoS). La facture a grimpé jusqu'à environ 100 000 $, et Netlify l'a annulée après que le post est devenu viral.
- La vidéo annonce 8 vérifications mais n'en montre que 2 en entier (la n° 5 et la n° 6, illustrées par des schémas animés : compteur de requêtes par minute, jauge de facture qui monte) :
  - **Limite de requêtes et CDN** : sans rien devant le serveur, chaque requête arrive sur ta facture. Un CDN absorbe les vagues, et la limite de requêtes par adresse IP fait le reste. → S16
  - **Plafond de dépenses** : une alerte budget par email quand la dépense grimpe, et un plafond dur si l'hébergeur le propose. → S15
- Fin : publicité pour l'agent de son employeur (blocks.ai) qui teste le site en ligne et envoie un rapport à Claude Code. Pas retenu : le skill de Cloudflare (W6) et les tests de S18 font la même chose gratuitement.
- Mots mal transcrits corrigés : « CloudCodes » = Claude Code.

---

## 50. Un prompt pour que Claude verrouille ton site vibecodé

- Source : @baron.ai7, 58 s, https://vm.tiktok.com/ZGd44jMkA/ (1,5 K vues, 70 likes). Description : « One prompt that makes Claude lock down your vibe-coded site: 20 security checks… Comment SECURE for the full prompt. »
- Même format que la source 42 (prompt dit à Claude : « Claude, I don't want hackers breaking into my vibe-coded site overnight, so… »), même liste ou presque. Fin : « teste les protections et envoie-moi un rapport de ce que tu as corrigé ».
- Déjà couvert par S11, S13, S15 à S20 et W6. Quatre ajouts :
  - Lien de réinitialisation du mot de passe à usage unique → S19
  - Double authentification à la connexion → S19 (pour les admins, déjà dans S7)
  - Journal des connexions suspectes → S19
  - Base de données cachée d'internet → S16 (pour une base installée sur son serveur ; Supabase et Firebase sont faits pour être joignables, d'où la RLS)
- Ajout (pas dans la vidéo) : le lien de réinitialisation expire aussi au bout d'une heure au plus.
- Format : copie du format de @yatesvids (source 42, 398 K vues) en 1,5 K vues. Le format seul ne suffit pas : la source 42 avait le gag de fin (« make no mistakes ») et les coches animées.

---

## 51. 10 réglages Cloudflare à vérifier

- Source : @talk.security.to, 1 min 36, https://vm.tiktok.com/ZGd44LUh8/ (895 vues, 30 likes). Description : « Tu crois que ton site est sécurisé parce que tu as activé Cloudflare ? Le nuage orange, c'est bien. Mais sans les bons réglages… » Fin : « soyez parano, mais pas trop ».
- Les 10 réglages, tous repris dans S21 :
  1. Proxy activé (nuage orange) sur les domaines web.
  2. SSL en « Full (strict) » : Cloudflare chiffre et vérifie aussi la connexion jusqu'au serveur.
  3. « Always Use HTTPS » : redirige le HTTP vers le HTTPS.
  4. TLS 1.3 activé, TLS 1.2 minimum.
  5. HSTS, une fois le HTTPS parfaitement en place.
  6. Règles gérées du WAF actives (bloquent les attaques connues comme les injections SQL).
  7. Protection anti-bots.
  8. Accès à l'admin restreint par IP ou avec Cloudflare Access.
  9. Limite de requêtes sur les pages de connexion.
  10. Pare-feu du serveur : connexions web acceptées seulement depuis les IP de Cloudflare.
- Mots mal transcrits corrigés : « admine » = admin, « Pas IP » = par IP, « parfum » = pare-feu, « Ça a aidé qu'au navigateur » = ça indique au navigateur.
- Ajouts (pas dans la vidéo) :
  - Pourquoi attendre pour HSTS : le navigateur garde la consigne en mémoire. Si un sous-domaine n'a pas encore de HTTPS, il devient inaccessible.
  - Le point 10 ne concerne que les sites sur un serveur à soi.
  - Sur Vercel ou Netlify, on ne met pas de proxy Cloudflare devant : ces hébergeurs ont leur propre CDN et le déconseillent.
- Limite : Cloudflare protège le trafic, pas le code. Les failles d'accès aux données (S16) et les clés exposées (S11) passent à travers.

---

## 52. Le skill d'audit de Cloudflare, encore

- Source : @andre_masteria, 58 s, https://vm.tiktok.com/ZGd44mbQG/ (2,6 K vues, 95 likes). Accroche : « Cloudflare a trouvé plus de 700 000 failles dans son propre code. »
- Même sujet que les sources 46 et 48 (skill security-audit de Cloudflare). Aucune nouvelle règle, W6 couvre déjà tout.
- Le prompt proposé : « Installe la compétence Security Audit de Cloudflare depuis GitHub. Lance un audit complet de mon site et corrige chaque faille que tu as trouvée. »
- Chiffre en contradiction avec la source 48 (« plus de 7 000 problèmes »). Aucun des deux n'est vérifié : ne pas les reprendre.
- Limite du prompt : « corrige chaque faille » saute l'étape où l'on lit le rapport. W6 garde l'ordre : lire le rapport, corriger seulement les failles confirmées, une par une, puis relancer l'audit.
- Mots mal transcrits corrigés : « Inya », « Iya » = l'IA, « Cloud » = Claude, « conmatées » = colmatées.

---

## 53. 14 attaques qu'un hacker essaie sur ton app vibecodée

- Source : @melvynx.dev, 39 s, https://vm.tiktok.com/ZGd44Hdcv/ (25,8 K vues, 1,4 K likes). Description : « Ton app vibe codée tourne, et un hacker a déjà sa liste prête… 14 attaques en tout. »
- Format : il liste les attaques à la première personne, comme un hacker (« Mais si je tapais juste /admin… »), puis « Bon, je ne vais pas le faire. Mais il y a des gens qui vont le faire ». Ressource derrière un lien en bio (mot « faille »).
- Les 14 attaques :
  - Déjà couvertes : taper `/admin`, changer l'id dans l'URL (S16), trouver la clé API dans le navigateur (S11), modifier le prix avant de payer, simuler une confirmation de paiement (S20), mettre un script dans son pseudo, envoyer un fichier qui n'est pas une photo, injection SQL (S17), trouver le `.env` ou le `.git` (S18).
  - Nouvelles :
    - Réutiliser un code promo 100 fois → S19
    - Se mettre admin à l'inscription (le formulaire envoie un champ « rôle » que le serveur accepte) → S19
    - Deviner le code de connexion → S19
    - Dire à l'IA du site d'ignorer ses instructions (injection de prompt) → S17
    - Commander « -1 article » (quantité négative qui fait baisser le total) → S20
- Mots mal transcrits corrigés : « ton Nia » = ton IA, « membre pseudo » = mon pseudo, « ton point en vdn git » = ton .env ou ton .git (probablement), « request » = requête SQL, « chité » = cheatée (probablement). « Commander un article » = order -1 items : corrigé grâce à la liste en anglais du prompt, envoyée en capture le 12 décembre 2026.
- Ajouts (pas dans la vidéo) : limite de 5 essais avant d'invalider un code ; le chatbot n'accède qu'aux données de la personne connectée et ne déclenche aucune action sensible sans vérification côté serveur.
- Format : 25,8 K vues. Se mettre à la place du hacker rend la liste concrète, mieux que « vérifie tes accès ».

---

## 54. Ce qui rend un design beau (diaporama)

- Source : @designwithbyy, diaporama de 7 images, https://vm.tiktok.com/ZGd4V4cvA/ (632 likes, 401 enregistrements). Titre : « 5 Tips for Better Graphic Design ».
- Les 5 bases, chacune avec un exemple d'affiche ou d'écran : hiérarchie visuelle (taille, graisse et contraste guident l'œil), espacement (« le blanc n'est pas vide, c'est de l'espace voulu »), typographie (elle donne le ton, la garder cohérente), contraste (couleur, taille, graisse, forme), cohérence (mêmes couleurs, espacements et styles partout).
- Déjà couvert (D1, D3, D21, T3). Aucune nouvelle règle.
- Format : beaucoup plus d'enregistrements que de commentaires (401 contre 0) : un diaporama de bases générales se garde comme aide-mémoire.

## 55. Un skill qui cherche tes prochains clients (hors sujet)

- Source : @saas_builders, 53 s, https://vm.tiktok.com/ZGd4VaAW4/ (6,9 K vues, 276 likes). Description : « Le skill client-room fait chercher douze Claudes en même temps pour te trouver tes trois meilleurs clients potentiels. »
- Le principe : 12 agents cherchent chacun un signal (entreprises qui viennent d'ouvrir, gens qui demandent ce service, avis Google qui montrent un problème, sites web très datés, offres d'emploi qu'on pourrait faire en freelance), un dernier élimine, puis vote secret (7 sur 12 pour garder un prospect). Résultat : 3 prospects avec la preuve et un premier message.
- Pas retenu dans les règles : c'est de la prospection, pas de la conception de site, et le skill est derrière un lien en bio, donc impossible à vérifier.
- Idée utile pour l'atelier : « entreprises avec un site très daté » est un bon signal de prospection pour une refonte.
- Mot mal transcrit corrigé : « adis Google » = avis Google.

## 56. Deux couleurs pour l'ambiance, une pour la mémoire

- Source : @theo.jehle, 23 s, https://vm.tiktok.com/ZGd4V9Xa8/ (27 K vues, 1,3 K likes). Description : « Les deux premières couleurs posent l'ambiance, la dernière c'est celle dont on se souvient. »
- Trois palettes : noir profond et gris glacier + rouge ; anthracite et violet électrique + vert acide ; bleu ciel et bleu océan + vert fluo. → D21 (les 10 % d'accent)
- Mots mal transcrits corrigés : « Entre acides » = anthracite, « verre acide » = vert acide, « verre fluo » = vert fluo.
- Format : avant / après à chaque palette (« essaie de l'imaginer sans »), question finale « Laquelle tu prends ? » pour les commentaires.

## 57. 20 failles d'une app vibecodée, version moqueuse

- Source : @baroobi, 50 s, https://vm.tiktok.com/ZGd4bBgFx/ (39,6 K vues, 3,4 K likes). Description : « Is your vibe-coded app hackable? Free checklist to fix all 20 in my Skool community. »
- Format : ton moqueur (« Aw, that's cute, you vibe coded an app this weekend? »). Même liste que les sources 40 à 53, sauf trois points ajoutés à S20 :
  - Le compte de test encore actif avec le mot de passe « 123 ».
  - Les vieilles pages oubliées encore en ligne.
  - Le code copié sans l'avoir lu.
- Le reste est déjà couvert : clés dans le code (S11), base ouverte (S16), pas de limite d'essais (S1, S19), changer un numéro dans l'URL, `/admin` (S16), faire confiance à ce qui est tapé, uploads (S17), double authentification, mots de passe en clair, s'inscrire en admin (S19), messages d'erreur trop bavards (S18), paiement contourné (S20), chatbot qui fait tout ce qu'on lui dit (S17), mises à jour et sauvegardes (S20).
- Mot mal transcrit corrigé : « except any single thing » = accept any single thing.

## 58. Les points légaux d'une app (anglais, 414 K vues)

- Source : @cooked_dev_, 32 s, https://vm.tiktok.com/ZGd4VQ1xL/ (414 K vues, 33,9 K likes, la plus vue des 58 sources). Description : « Want to keep your app out of legal trouble? Do these things. »
- Format : une liste lue d'une traite, en 30 secondes, sans démonstration.
- Déjà couvert : politique de confidentialité, CGU, remboursement, cookies et bannière, consentement des formulaires, données minimales, outils tiers (L1, L6, L7, L8), faux avis (L2), texte alternatif, contraste, navigation au clavier (R3, T3, T6), coordonnées de l'entreprise (L7, mentions légales), licences des images (L9).
- Nouveau :
  - Pièges, frais cachés et promesses non prouvées → L10
  - Consentement parental pour les données d'enfants, lien de désinscription dans les emails, demande de suppression des données → L11
- Ajout (pas dans la vidéo) : en France, l'âge du consentement pour les données est 15 ans.

## 59. Recherche web : les listes de failles de référence

- Source : pas un TikTok. Recherche demandée par l'utilisateur le 13/12/2026 : « regarde à travers le net tous les types de failles qu'un site web peut contenir ». Listes comparées une à une aux règles S1 à S21 :
  - OWASP Top 10 2025 (top10.owasp.org/2025) : A01 contrôle d'accès, A02 mauvaise configuration, A03 chaîne d'approvisionnement logicielle, A04 cryptographie, A05 injection, A06 conception, A07 authentification, A08 intégrité du code et des données, A09 journalisation et alertes, A10 mauvaise gestion des erreurs.
  - MITRE CWE Top 25 2025 (cwe.mitre.org/top25), établi sur 39 080 CVE : XSS n°1, injection SQL n°2, CSRF n°3, autorisation manquante n°4, path traversal, injection de commande, injection de code, upload dangereux, désérialisation, SSRF, ressources sans limite.
  - OWASP API Security Top 10 2023 : BOLA, authentification, propriétés exposées ou modifiables, consommation sans limite, fonctions admin, flux métier sensibles (robots), SSRF, configuration, vieilles versions d'API, confiance aveugle dans les API tierces.
  - OWASP Top 10 pour les applications IA (LLM) 2025 : injection de prompt, fuite de données, sortie non filtrée, trop de pouvoirs donnés à l'agent, fuite du prompt système, faiblesses de la recherche vectorielle (RAG), consommation sans limite.
  - NIST SP 800-63B révision 4 (2025) pour les mots de passe.
- Déjà couvert : contrôle d'accès et BOLA (S16), XSS, SQL, CSRF, CORS, uploads (S17), en-têtes, debug, fichiers exposés (S18), comptes et attribution de rôle (S19), paiement, webhooks, dépendances, sauvegardes (S20), limites de requêtes et factures (S15, S16), injection de prompt et pouvoirs du chatbot (S17), suivi d'erreurs (S10).
- Nouveau :
  - Injection d'en-tête dans le formulaire de contact → S14
  - Sortie d'IA, prompt système, RAG → S17
  - Commande système, `eval`, NoSQL, path traversal, désérialisation, pollution de prototype, liens `javascript:`, formules CSV → S22
  - SSRF, redirection ouverte, en-tête Host, cache CDN, champs renvoyés par l'API, limites de taille, GraphQL, API tierces, vieilles versions → S23
  - Aléa crypto, sessions, JWT, longueur des mots de passe, OAuth → S24
  - Requêtes simultanées (race condition), refus en cas d'erreur, robots, journal → S25
  - SRI, paquets inventés par l'IA, fichier de verrouillage, `postMessage` → S26
  - SPF, DKIM, DMARC, verrou de domaine, sous-domaine repris → S27
  - WordPress → S28
- Non retenu : les failles mémoire du CWE Top 25 (dépassement de tampon, use after free, pointeur nul). Elles touchent le C et le C++, pas un site en JavaScript, PHP ou Python.
- Limites : les règles réduisent le risque, elles ne le suppriment pas. Pour aller plus loin, la liste de vérification complète de l'OWASP est l'ASVS 5.0 (mai 2025). Les points WordPress, SPF/DMARC, sous-domaine repris et paquets inventés par l'IA viennent de mes connaissances, pas d'une page relue pendant la recherche. Avant une mise en ligne, lancer quand même l'audit W6.

## 60. Recherche web, deuxième passe : failles moins connues et CVE récentes

- Source : pas un TikTok. Deuxième recherche demandée le 13/12/2026 (« cherche encore d'autres failles »), après la source 59.
  - Liste des sujets de la Web Security Academy de PortSwigger (portswigger.net/web-security/all-topics) : XXE, web cache deception, WebSockets, failles DOM, clickjacking, request smuggling, en plus de ceux déjà vus.
  - React2Shell, CVE-2025-55182 (fiche NVD, avis CERT-EU) : exécution de code à distance sans compte dans React Server Components et Next.js 15/16, note 10, annoncée le 3 décembre 2025, exploitée activement.
- Nouveau :
  - Webhook reçu deux fois, montants en centimes → S20
  - GitHub Actions épinglées, secrets et forks → S26
  - Renouvellement automatique du domaine → S27
  - Mises à jour des frameworks, Server Actions et middleware Next.js, `SECURITY DEFINER` et vues Supabase, prévisualisations → S29
  - Images réencodées, SVG, XXE, ZIP, images géantes, ReDoS → S30
  - Changement d'email, double authentification contournée, emails en minuscules, comparaison en temps constant, SMS pumping, préfixe `__Host-` → S31
  - CSP stricte, `Permissions-Policy`, XSS dans le navigateur, WebSockets, `localStorage`, iframe `sandbox`, web cache deception, `robots.txt` → S32
  - SSH, Docker qui passe par-dessus UFW, outils d'admin exposés, droits de la base, sauvegardes hors du serveur → S33
- Non retenu : HTTP request smuggling et web cache poisoning en détail. Ils se règlent dans le serveur ou le CDN, pas dans le code du site : la mise à jour du serveur (S33) et Cloudflare (S21) suffisent pour un petit site. Clickjacking : déjà couvert par `frame-ancestors` (S18).
- Limites : à part React2Shell et la liste PortSwigger, ces points viennent de mes connaissances. C'est le cas de CVE-2025-29927 (contournement du middleware Next.js par l'en-tête `x-middleware-subrequest`, mars 2025), de Docker et UFW, du SMS pumping et de `SECURITY DEFINER`.

## 61. Recherche web, troisième passe : fuites par les outils, accès humains, incidents

- Source : pas un TikTok. Troisième recherche demandée le 13/12/2026, après les sources 59 et 60. Cette fois, ce sont les failles qui ne viennent pas du code du site :
  - Étude « No Boundaries » de Princeton (2017) sur les scripts d'enregistrement de sessions, et sa suite sur Hotjar (arXiv 2309.11253, 2023) : mots de passe, cartes et données médicales envoyés à des tiers. Depuis, Hotjar ne collecte plus le contenu des champs par défaut.
  - PCI DSS 4.0.1, exigences 6.4.3 (liste des scripts de la page de paiement) et 11.6.1 (détection des changements) : obligatoires depuis le 31 mars 2025 pour les SAQ A-EP et D. Pour le SAQ A (paiement entièrement chez le prestataire), une condition de protection contre les scripts les remplace (FAQ 1588 du PCI SSC).
- Nouveau :
  - App mobile décompilée, clé montrée à l'écran → S11
  - Champs de carte chez le prestataire, scripts de la page de paiement → S20
  - IP lue dans `X-Forwarded-For` → S23
  - Abus du parrainage → S25
  - Antivirus, phishing hébergé → S30
  - Enregistrement CAA → S27
  - Enregistrement de sessions, logs, jetons dans l'URL, chiffrement par champ, liens signés, emails et PDF → S34
  - Comptes nominatifs, départ d'un freelance, intégrations → S35
  - Search Console, `security.txt`, plan en cas de piratage, CNIL sous 72 heures → S36
  - Agent IA de code → W7
- Limites : l'article 33 du RGPD (72 heures), la RFC 9116, CAA, `trust proxy` et ClamAV viennent de mes connaissances, sans page relue. Les sources 59 à 61 couvrent maintenant les grandes familles de failles connues. Une 4e passe trouverait surtout des cas très particuliers : la suite logique est l'audit W6 sur un vrai projet.

## 62. Anti-spam de requêtes : une règle qui regroupe tout

- Source : pas un TikTok. Demande de l'utilisateur le 13/12/2026 : « fais en sorte qu'on ne puisse pas spam mon site de requêtes ».
- Avant : les limites étaient éparpillées dans S1, S14, S15, S16, S21, S23, S25 et S31, sans valeurs chiffrées ni outils. S37 les regroupe : CDN, code, valeurs de départ, test.
- Vérifié en ligne :
  - Cloudflare, nouvelle version des règles de limite de requêtes : 1 règle en Free, 2 en Pro, 5 en Business, 100 en Enterprise, sans frais à l'usage (developers.cloudflare.com, note de dépréciation de l'ancienne version).
  - Vercel : limite de requêtes disponible sur tous les plans. En Hobby, 1 règle parmi 3 règles de pare-feu, avec un comptage par fenêtre fixe (vercel.com/docs/vercel-firewall/vercel-waf/rate-limiting). Un message du forum d'octobre 2026 signale que choisir une réponse 429 en Hobby demande de passer en Pro : à vérifier dans le tableau de bord.
- Mes valeurs, pas celles d'une source : les chiffres du tableau sont des valeurs de départ courantes, à ajuster. Comme le fait qu'un compteur en mémoire ne marche pas en serverless.
- Limites : une grosse attaque DDoS se gère au niveau du CDN (Cloudflare, Vercel), pas dans le code. S37 empêche le spam et les factures, mais pas une attaque de très grande ampleur sans CDN devant.

## 63. 17 finitions de design à demander à Claude (anglais, 220 K vues)

- Source : @charles.unemployed, 37 s, https://vm.tiktok.com/ZGd4gRvxg/ (220 K vues, 16,9 K likes). Description : « How many of these does your site already do? »
- Format : face caméra, un prompt lu d'une traite (« Hey Claude, I really don't want my vibe-coded website to look vibe coded… »), se termine sur la blague « and please, make no mistakes ». Au-dessus de sa tête, la liste 1 à 17 « 17 Design Polish Tips to Give Claude (Before you publish) » se remplit. En bas, une carte Avant / Après pour chaque point, avec une phrase d'explication.
- Liste :
  1. Fewer alignment lines.
  2. Meta tags + preview image.
  3. 24 fps or more.
  4. All shades the same hue.
  5. Buttons on one line.
  6. Eased gradients.
  7. Slashed zeros in code.
  8. Fade overlaps as a group.
  9. Highlights stick out.
  10. Use my design system.
  11. Keep the focus ring.
  12. Nothing scrolls sideways.
  13. No thin small text.
  14. Urgency in words.
  15. Full screens in svh.
  16. Tint shadows on color.
  17. Hang the quote marks.
- Déjà couvert : 2 (R10), 10, 11, 12, 14 (design-principles, accessibility, T6).
- Nouveau : 1, 3, 4, 5, 6, 7, 8, 9, 13, 16 et 17 → D23.
- Corrigé : le point 15 contredisait references/design-principles.md, qui disait `100dvh`. Passé en `100svh` : `dvh` change de taille quand la barre d'adresse se cache, et la page saute.
- Mots mal transcrits corrigés : « nothing fonts on small text » = no thin small text ; « sveh » = svh ; « ease gradients » = eased gradients.
- Interprétation : le point 4 (carte « Keep the meaning, change the shade ») montre des boutons succès et erreur recolorés pour aller avec un fond jaune. Le point 9 (carte « Or the active row jumps sideways ») montre une pastille de menu actif plus large que le texte, avec le texte qui reste aligné.

## 64. Le compte @charles.unemployed (Charles Liu) : 35 vidéos et les légendes du compte

- Source : 35 vidéos envoyées le 13/12/2026, plus les légendes des 113 vidéos du profil (tiktok.com/@charles.unemployed), lues dans le navigateur. Ses légendes donnent souvent la liste complète en texte, avec le CSS. Pour les vidéos du profil non envoyées, seule la légende a été lue.
- Qui : ancien développeur de Toronto passé par SF et NYC, qui construit une app avec un associé (l'auteur de Glisse). Il crédite ses sources : Emil Kowalski (aiforui.dev), Josh Puckett (Interface Craft), Dan Liu, Laws of UX de Jon Yablonski, userinterface.wiki de Raphael Salaja, Nate Baldwin (colorandcontrast.com).
- Vidéos envoyées, de la plus vue à la moins vue :

  | Id | Vues | Sujet | Règle |
  |---|---|---|---|
  | 7708439548958723348 | 370 K | 10 règles de design (arrondis, bordures transparentes, OKLCH, multiply) | D26, D18 |
  | 7706562938173295892 | 259 K | Série accent (fond + 2 couleurs + 1 accent) | D21 |
  | 7707328302939163956 | 242 K | 12 principes d'animation Disney + lois UX | D25, D29 |
  | 7703999846109318408 | 219 K | Liste des signes « fait par IA » | D28 |
  | 7704685504305876242 | 200 K | 22 règles d'animation en 54 s | D25 |
  | 7703604691388697863 | 102 K | Sélecteur d'âge, de « IA » à « fini » | D29, W4 |
  | 7706223795203263751 | 99 K | Série accent | D21 |
  | 7705822155262414086 | 76 K | 22 textures à demander par leur nom | W2 |
  | 7717035465089518869 | 53 K | Paywall de 0 à 10 | D20 |
  | 7709207277240159494 | 50 K | 10 règles d'animation « comme Apple » | D25 |
  | 7706565502264413461 | 42 K | Sélecteur de thème sombre (verre, profondeur) | D25, W4 |
  | 7714388318728867080 | 35 K | Quiz A ou B sur les animations | D25 |
  | 7705095150845824257 | 24 K | Tendances qu'il aime quand même (signes IA) | D28 |
  | 7708791329932774662 | 22 K | 10 règles de typo | D26 |
  | 7705480372376980754 | 21 K | Écran de connexion « unslop » | W4, D18 |
  | 7710680045035064596 | 19 K | 5 librairies GitHub (partie 3) | D9 |
  | 7706223830523546900 | 14 K | Écran de remerciement | W4 |
  | 7709561662524771590 | 13 K | Captures App Store de Duolingo | D30 |
  | 7709562331440745749 | 12 K | 10 règles mobile | D27 |
  | 7708051977237761281 | 11 K | Accent : cercle chromatique | D21 |
  | 7718436140138777857 | 10 K | Espace entre liens de menu | D18 |
  | 7706949052109212949 | 8 K | Écran de mot de passe | D29 |
  | 7710286399181835572 | 8 K | Captures App Store de Spotify | D30 |
  | 7706949024766561557 | 6 K | Accent : la promesse du titre | D21 |
  | 7708791593809104149 | 6 K | Accent : page chaude, accent froid | D21 |
  | 7707739823477476614 | 5 K | Polices qui ne font pas IA (partie 1) | D28 |
  | 7705820001038601480 | 5 K | Écran de chat IA | D29 |
  | 7707328470711422214 | 5 K | Accent : celui qui manque à la page | D21 |
  | 7708437849615453446 | 5 K | Accent : deux couleurs qui s'entendent, une qui détonne | D21 |
  | 7708051831678635265 | 4 K | Polices qui ne font pas IA (partie 2) | D28 |
  | 7707741453027527957 | 4 K | Accent : sur ce que tu vends | D21 |
  | 7710286289496526101 | 2 K | 5 librairies GitHub (partie 2) | D9 |
  | 7709936096452283669 | 2 K | Captures App Store de Strava | D30 |
  | 7710286409050983701 | 2 K | Accent : deux couleurs calmes, une forte | D21 |
  | 7709207859652857089 | 141 | Accent : moins que tu crois | D21 |

- Repris aussi des légendes du profil (vidéos non envoyées) : 10 règles en plus (double clic, `<form>`, thème sans flash, validation, toasts, `scroll-margin-top`, `aspect-ratio`) → T7. 20 règles d'animation de plus → D25. Formule d'arrondi avec la bordure → D18. Pourquoi l'IA fait du violet (Tailwind UI 2020, « baseline purple » de Material) → D28. Termes (orphelin, gris teinté, état vide) et techniques (grain de film contre les bandes, mise à jour optimiste, apparition depuis le point touché) → W2, T5, D29. Amendes pour une app (chatbot d'Air Canada, Google Fonts à Munich, Netlify à 104 500 $, clé Gemini à 15 400 $, faux SMS de double authentification de Twitter à 60 M$/an) → S17, et déjà S11, S15, S31, L-fonts.
- Non retenu : les affiches (néo-suisse, japonais-suisse, botanique, space age, photos de sport), l'inspiration sans règle (« IB: »), l'histoire de l'icône menu (Xerox Star, 1981) et des liens bleus (Mosaic, 1993), les vidéos sur sa vie. Les noms de styles d'affiches sont repris dans W2.
- Désaccord : sa vidéo de 370 K vues conseille `100dvh`. Sa vidéo plus récente (source 63) conseille `svh`, et c'est ce que garde le skill (D23, design-principles).
- Mots mal transcrits corrigés : « Glyce » = Glisse, « 3Gio Spatial » = three-geospatial, « Purcell » = Vercel, « React 3 Fiber » = React Three Fiber, « dual lingo » = Duolingo, « Leer colors » = couleurs de l'écran des paroles, « Delherty » = Doherty, « Pastel's law » = Postel's law, « Quad » = Claude, « Scion » = cyan.
- Limites : les chiffres du paywall (270 % de ventes en plus avec 5 avis, +23 % de conversions chez Blinkist avec un rappel avant la fin de l'essai) viennent de la vidéo, sans source relue. Les noms des librairies sont repris des légendes : vérifier leur dépôt avant d'installer (S26).

## 65. Deux fiches produit Shopify refaites en une minute (@theo.jehle)

- Sources : @theo.jehle, https://vm.tiktok.com/ZGd4pSR4B/ (sérum, 73 s, 13 K vues) et https://vm.tiktok.com/ZGd4pFTYd/ (vêtement, 59 s, 2,1 K vues).
- Format : capture de la page à côté de lui, chaque correction faite en direct au rythme de la voix, « On vire direct… / Par contre, on garde… ».
- Sérum : titre qui dit le résultat, texture et avant/après, avis sous le titre, 3 pastilles, 3 offres en paliers, 3 actifs expliqués, routine, avis avec photos, FAQ, mentions qui rassurent sous le bouton, crème de nuit en un clic.
- Vêtement : photos portées face et dos, gros plan matière, tailles en boutons avec les épuisées barrées, guide des tailles, « taille normalement », stock bas, pack à −15 %, accordéon, date de livraison, retours offerts sous 30 jours, photos des clients.
- Dans le skill : D24. Le stock bas et les mentions sont soumis à L2 et L10.
- Non retenu : la promotion du Story Thème (thème Shopify relié à Claude par MCP, 7 jours d'essai), c'est de la publicité.

## 66. 20 choses avant de mettre un site vibecodé en ligne (@buildwithmathias)

- Source : @buildwithmathias, 39 s, https://vm.tiktok.com/ZGd4pjgXS/ (31 K vues). Checklist en rafale, une phrase par point.
- Déjà couvert : limites de requêtes et de dépenses (S15, S37), double paiement (S20), poids des fichiers (S23), alertes et erreurs (S10), sauvegarde restaurée (S20).
- Nouveau → T7 : message quand ça plante, chargement au lieu d'un écran blanc, état vide, requêtes et API qui échouent, double clic, ne charger que ce qui s'affiche, index, pagination, compression des fichiers envoyés, cache, test avec plusieurs visiteurs à la fois.
- Mots mal transcrits corrigés : « soit alertez son site ton » = sois alerté si ton site tombe, « vérifique ta sauvegarde sur Restore » = vérifie que ta sauvegarde se restaure.

## 67. Accent de couleur, trois autres comptes (@toolandtea, @arty_ecom, @bymarcoperez)

- Sources : @toolandtea (141 K vues, 18 s), @arty_ecom (82 K vues, 24 s), @bymarcoperez (437 K vues, 20 s, palettes faites avec l'outil Purist). Même format que la série de @charles.unemployed : deux couleurs calmes, puis « ajoute une touche de… ».
- Déjà dans D21 (sources 33 et 56). Ajouté : accent froid sur page chaude et l'inverse (@bymarcoperez), la couleur en face sur le cercle chromatique.

## 68. Noms de styles de design (@7deptdesign)

- Source : @7deptdesign, 22 s (30 K vues). Liste lue d'une traite : claymorphism, cybercore, neo-brutalism, scrapbook, surrealism, Y2K, pixel art, synthwave, glassmorphism, neumorphism, bento grid, editorial, swiss, minimalism, maximalism, luxury typography, conceptual sketch, ethereal, bohemian, victorian, cyberpunk, wabi-sabi.
- Dans le skill : W2 (demander un style par son nom). « wabi-savvy » = wabi-sabi.

## 69. 3 astuces pour la section prix (@matteocourquin)

- Source : @matteocourquin, 25 s, https://vm.tiktok.com/ZGd4pNLg2/ (792 vues). Bascule mensuel/annuel (déjà D20), curseur d'usage avec prix en direct, offre à composer soi-même avec cases à cocher.
- Dans le skill : D20.

## 70. Auto layout qui fait junior (@ux_snacks, diaporama)

- Source : @ux_snacks, diaporama de 9 images signées @uxbrainy, https://vm.tiktok.com/ZGd4pSf4F/ (`/photo/7718124758147009812`, 70 likes, 45 favoris). Légende : « Became a great UX Designer Now! ». yt-dlp refuse les diaporamas : images lues dans le navigateur.
- Contenu (Figma) : activer le retour à la ligne, largeur minimale, badge flottant, espace automatique, espace négatif pour les avatars, texte long tronqué. Récap « Six fixes » en slide 8, publicité pour un ebook en slide 9.
- Dans le skill : traduit en CSS dans D26 (`flex-wrap`, `min-width`, `position: absolute`, marge négative, « … »).

## 71. Une librairie de composants React très soignés : dqnamo Lab

- Source : @matteocourquin, 26 s, https://vm.tiktok.com/ZGd4n7C1r/ (2 K vues, 136 likes). Description : « Le composant receipt est exceptionnel ! ».
- Format : face caméra, titre « La librairie UI la plus premium » au-dessus de la tête, puis des captures du site dans une fenêtre de navigateur.
- Contenu : dqnamo Lab (dqnamo.com/lab, vérifié dans le navigateur le 15/12/2026) :
  - Hold to Confirm : un bouton « Hold to delete » qui se remplit pendant qu'on appuie, puis « Project deleted » avec un bouton « Undo ». Ça évite la suppression par erreur sans ouvrir de fenêtre.
  - Receipt Printer : après le paiement d'un abonnement, un reçu sort d'une imprimante.
  - Le code complet est sur chaque page, à copier dans son projet.
  - Autres composants : Tactile Button, Scramble Text, Cassette Audio Player, Magnetic Drop Zone, Dynamic Button, Playing Cards, Ticket, Stamp, Scroll Fade List, Animated Signature, Iridescent Foil, Detent Knob, Contactless Payment.
- Dans le skill :
  - D9 : la librairie, avec une réserve sur la licence.
  - D18 : « maintenir pour supprimer » avec annulation, à la place de la fenêtre de confirmation.
  - D19 : le moment du paiement réussi.
- Ajouts (pas dans la vidéo) : l'appui maintenu doit aussi marcher au clavier, et la suppression n'est vraiment faite qu'à la fin du délai d'annulation.
- Limites : je n'ai trouvé aucune licence sur le site. Le code est visible, mais ça ne veut pas dire qu'on a le droit de le réutiliser.
- Mots mal transcrits corrigés : « Kitchen » = dqnamo (le nom affiché à l'écran), « bouton d'ilette » = bouton delete, « quand ton paix m'en passe » = quand ton paiement passe.

## 72. 14 dépôts open source d'animation pour les agents IA (post X)

- Source : post X de @lucass0x, 14/12/2026, https://x.com/lucass0x/status/2132604667423064116 (190 K vues, 3 K favoris). Pas un TikTok. Texte en espagnol : « Repos open source de animación BRUTALES para agentes de IA ».
- Liste : remotion-dev/skills, motion-canvas, motiondivision/motion, franciscop/ola, juliangarnier/anime, ManimCommunity/manim, jeremyckahn/shifty, jonobr1/two.js, airbnb/lottie-web, CreateJS/TweenJS, lume/lume, mattdesl/gifenc, konvajs/konva, blender/blender.
- Format : une liste de liens numérotés, sans explication ni démonstration.
- Tri pour un site web, dans W5 :
  - Gardé : Motion, anime.js, Lottie, Konva et two.js.
  - Gardé pour les vidéos : Remotion, Motion Canvas, Manim, Blender.
- Non retenu : ola et shifty, deux petites librairies d'interpolation qui font doublon avec Motion et anime.js. Lume (éléments HTML en 3D) : de niche, React Three Fiber est déjà dans D9. gifenc (encodeur GIF) : un outil, pas une animation de site.
- Dépôts ouverts le 15/12/2026 (API GitHub : étoiles, dernière activité, licence) :

  | Dépôt | Étoiles | Dernière activité | Licence | Verdict |
  |---|---|---|---|---|
  | juliangarnier/anime | 76 K | 08/12/2026 | MIT | Gardé |
  | ManimCommunity/manim | 44 K | 13/12/2026 | MIT | Gardé (vidéo) |
  | motiondivision/motion | 37 K | 15/12/2026 | MIT | Gardé |
  | airbnb/lottie-web | 33 K | 01/09/2025 | MIT | Remplacé par dotLottie (LottieFiles, MIT, actif) |
  | blender/blender | 24 K | 15/12/2026 | GPL | Gardé (vidéo, déjà branché par MCP) |
  | motion-canvas/motion-canvas | 21 K | 02/07/2026 | MIT | Mentionné, dernière version en décembre 2024 |
  | konvajs/konva | 15 K | 09/12/2026 | MIT | Gardé |
  | remotion-dev/skills | 9 K | 14/12/2026 | aucune sur le dépôt | Gardé (vidéo). Remotion : gratuit jusqu'à 3 salariés |
  | jonobr1/two.js | 9 K | 15/12/2026 | MIT | Gardé |
  | CreateJS/TweenJS | 4 K | 18/12/2023 | MIT | À éviter |
  | franciscop/ola | 2 K | 24/10/2026 | MIT | Non retenu (doublon) |
  | jeremyckahn/shifty | 2 K | 07/12/2026 | MIT | Non retenu (doublon) |
  | lume/lume | 2 K | 12/12/2026 | MIT | Non retenu (de niche) |
  | mattdesl/gifenc | 0,5 K | 19/09/2024 | MIT | À éviter |

- Limites : la licence de Remotion a été lue dans son fichier LICENSE.md (gratuit pour un indépendant, une association ou une entreprise de 3 salariés au plus, licence entreprise au-delà). Les autres licences viennent de l'API GitHub. Le dépôt de Blender est un miroir de l'application entière, pas une librairie.

## 73. Le prix ne vient jamais du navigateur (@dev_dson)

- Source : @dev_dson, 84 s, https://vm.tiktok.com/ZGd4WqaKg/ (10 K vues, 748 likes). Description : « Un pirate n'a pas besoin de voler tes identifiants pour te faire perdre de l'argent : une faille dans ton système de paiement peut suffire. »
- Format : face caméra, l'image du marché (on donne 100 F pour un téléphone à 50 000 F et le vendeur prend sans rien dire), une phrase à copier pour l'IA, et l'annonce d'une série (« on construit notre propre système de paiement, brique par brique »).
- Déjà couvert : prix jamais pris dans le navigateur, total recalculé par le serveur, paiement confirmé par webhook (S20, sources 41 et 53).
- Nouveau → S20 :
  - Le serveur vérifie que le montant et la devise reçus correspondent à ce qu'il a demandé, avant de valider la commande.
  - Le test avec F12.
  - La phrase à donner à l'IA.
- Ajout (pas dans la vidéo) : vérifier aussi la devise. Une commande à 50 000 demandée en francs CFA mais payée 50 000 dans une autre devise ne doit pas passer.
- Mots mal transcrits corrigés : « l'ordinateur ou vie ton site » = l'ordinateur où vit ton site, « brick par brick » = brique par brique.

## 74. 5 ressources pour un site qui fait premium (@ayzzthedesigner)

- Source : @ayzzthedesigner, 78 s, https://vm.tiktok.com/ZGd4WtqgM/ (10 K vues, 643 likes). Description : « Stop designing your websites with just one prompt 🛑 ».
- Format : face caméra. Il ouvre sur « voilà ton site maintenant, mais tu veux qu'il ressemble à ça », puis une capture de chaque outil avec son adresse en titre.
- Les 5 outils :
  - details.so : 3 700+ sites et leurs sections, avec un serveur MCP → W4.
  - smooothy.federic.ooo : carrousels fluides → W5.
  - osmo.supply : interactions prêtes, en code, Figma et Webflow → W5.
  - annnimate.com : 180+ composants GSAP d'un développeur primé (Julian) → W5.
  - maxibestof.one : palettes de vrais sites avec codes hex → W4, D21.
- Limites : je n'ai pas vérifié les prix ni les licences. Plusieurs de ces bibliothèques sont en partie payantes (le « Vault » d'Osmo semble réservé aux membres). Les vérifier avant de les utiliser sur un site client (L9).
- Mots mal transcrits corrigés : « Detail » = Details (details.so), « Smooth » = Smooothy, « Animate » = Annnimate, « Maxi Bestoff » = maxibestof.one, « cloud » = Claude.

## 75. 13 skills à installer dans Claude (@saas_builders)

- Source : @saas_builders, 47 s, https://www.tiktok.com/@saas_builders/video/7717441156702932257 (204 K vues, 13 K likes).
- Format : un nom de skill toutes les 2 secondes, chacun avec une phrase sur ce qu'il fait. Fin : la commande d'installation est derrière un mot-clé à taper sur le lien du profil (capture de contacts).
- Les 13 skills et ce que j'en fais :

  | Skill | Verdict |
  |---|---|
  | Grill Me | Déjà là : `grilling` (Matt Pocock) |
  | Caveman | Déjà là : ponytail fait la même chose |
  | Agent Browser | Déjà là : navigateur intégré |
  | Find Skills | Pas utile, Claude cherche déjà dans ses skills |
  | Hallmark | Introuvable sur GitHub. unslop et Impeccable font la même chose |
  | Web Design Guidelines | Ajouté à W5 (vercel-labs/agent-skills) |
  | Canvas Design | Hors sujet (affiches), skill officiel Anthropic |
  | SEO Audit, AI SEO | Ajoutés à W5 (coreyhaines31/marketingskills) |
  | Video Lens, Video Use | Hors sujet (vidéo) |
  | Content Strategy | Hors sujet (réseaux sociaux) |
  | Pricing | Ajouté à W5 (même dépôt que SEO Audit) |

- Vérifié le 15/12/2026 avec l'API GitHub : vercel-labs/agent-skills (36 K étoiles, actif le 11/12/2026, pas de licence déclarée), coreyhaines31/marketingskills (67 K étoiles, actif le 16/12/2026, MIT).
- Limites : la vidéo ne nomme pas les dépôts. J'ai associé chaque nom au dépôt le plus connu qui porte ce nom de skill. « Hallmark » ne correspond à aucun dépôt trouvé.
- Mot mal transcrit corrigé : « stratégie de compo » = stratégie de contenu.

## 76. Checklist « prêt pour la production » en 50 points (capture d'écran)

- Source : capture d'écran envoyée par l'utilisateur le 16/12/2026, sans auteur visible. Liste de 50 points, puis : « Your app isn't production-ready just because it works on localhost. AI can write your code. You're still responsible for what you ship. »
- Vérification point par point dans `regles-sites-web.md` :
  - Déjà couverts (42) : authentification et autorisations (S16, S19, S24, S31), rôles (S19), API (S23), validation (S14), SQL et XSS (S17, S22, S32), CSRF et CORS (S17), limite de requêtes (S37), secrets et `.env` (S11, S15), droits de la base (S29, S33), chiffrement (S34, S18), sessions et mots de passe (S19, S24), dépendances (S20, S26), paiement et webhooks (S20), erreurs (S18, T7), mobile (T2, D27), états de chargement et vides (T7, D18), formulaires (T7, S14), accessibilité (T6), images et lazy loading (T1), cache, index, pagination (T7), SEO (R1–R10), test de charge (T7, S37), test de sécurité (W6), sauvegardes (S20, S33), logs et disponibilité (S10), confidentialité, CGU et suppression de compte (L1, L7, L11), HTTPS (S13, S18), reprise après incident (S36).
  - Manquants, ajoutés (8) → T8 : compatibilité entre navigateurs, poids du code JavaScript, suivi de la vitesse après la mise en ligne. → T9 : tests unitaires, d'intégration et de bout en bout, chaîne CI/CD, préproduction, retour arrière.
- Ajouts (pas dans la capture) : les objectifs chiffrés des Signaux Web essentiels, la limite de 200 Ko de JS pour un site vitrine, la migration de base en deux temps.
- Limites : les points de la capture ne sont que des titres. Ce qui est écrit dans T8 et T9 vient de mes connaissances, pas de la source. Le seuil de 200 Ko est un repère, pas une norme.

## 77. Ta boutique vibe-codée, 14 failles (post X de @g_beyrouti)

- Source : post X de Gregory Beyrouti (@g_beyrouti), 15/12/2026, https://x.com/g_beyrouti/status/2132839161149149418 (42 K vues).
- Format : « et si je… » suivi de 14 attaques concrètes sur une boutique, puis « moi, je ne ferai rien de tout ça. quelqu'un d'autre, si. » et un prompt d'audit à coller dans Claude Code.
- Déjà couvert : /admin (S16), facture d'un autre client (S16), clé dans le code (S11), prix et quantité négative (S20), fausse confirmation de paiement (S20), codes promo (S19, S25), rôle admin à l'inscription (S19), essais de mots de passe (S19, S37), chatbot manipulé (S17), script dans un champ (S22), `.env` (S17).
- Nouveau :
  - Frais de port pris dans la requête → S20.
  - Prompt d'audit pour une boutique → W6, réécrit avec mes mots et regroupé avec les points de S20.
- Dans les réponses : « Sinon ya /security-review » (déjà dans W6).

## 78. 20 signes que je peux hacker ton SaaS (@paulemile.ia)

- Source : @paulemile.ia, 44 s, https://vm.tiktok.com/ZGd4cAsgS/ (8,7 K vues, 320 likes).
- Format : liste dite d'une traite, sans pause, sur un fond de code.
- Déjà couvert : RLS Supabase (S16), clé `service_role` dans le front (S11), secrets en `NEXT_PUBLIC_` (S15), `.env` commité (S15), webhook sans signature (S20), CORS `*` (S17), jeton dans le `localStorage` (S32), connexion vérifiée seulement côté client (S16), routes API sans validation (S14), select sans pagination et sans index (T7), limite de requêtes sur les routes IA (S15, S37).
- Nouveau → T10 : requêtes dans une boucle (N+1), migrations, types jamais régénérés et `any`, `"use client"` partout, fichier de 800 lignes, `catch` + `console.log`, temps réel sans désabonnement, `TODO` laissés par l'IA.
- Mots mal transcrits corrigés : « SuperBase » = Supabase, « ServiceRoll » = service_role, « en ex public » = en `NEXT_PUBLIC_`, « le point 1-1 de comité » = le `.env` commité, « WebBoost Type » = webhook Stripe, « Corse en étoile » = CORS `*`, « routes à pays » = routes API, « n plus sain » = N+1, « NE partout jamais regeneré » = `any` partout, types jamais régénérés, « litoudou de lia » = les TODO de l'IA.
- Limites : la vidéo nomme les problèmes sans les expliquer. Les corrections de T10 viennent de mes connaissances.

## 79. « Hey Claude, sécurise mon site » (@yatesvids)

- Source : @yatesvids, 40 s, https://vm.tiktok.com/ZGd4vNydB/ (35 K vues, 1,7 K likes).
- Format : un seul long prompt dit face caméra, qui finit sur « and most importantly, make no mistakes » (la blague : demander à l'IA de ne pas se tromper ne suffit pas).
- Tout est déjà couvert : clé côté serveur et rotation (S11, S15), noms de paquets vérifiés (S26), droits de la base et données des autres (S16), pages admin et 2FA (S16, S31), limite de requêtes (S37), validation (S14), SQL et XSS (S17, S22), uploads (S30), chiffrement (S34), messages d'erreur (S18), alertes (S4, S36), audit (W6).
- Rien d'ajouté. Ce que le format apprend : un prompt de sécurité ne remplace pas la vérification (W6 : corriger, puis relancer l'audit).

## 80. MotionSites Web Builder, skill Claude (dépôt GitHub)

- Source : https://github.com/Motionsites-AI/claude-skill, lu le 17/12/2026 avec l'API GitHub (3,7 K étoiles, créé le 26/10/2026, dernière activité le 23/11/2026).
- Contenu : un plugin Claude Code. 16 designs gratuits (des prompts de construction complets), 76 vidéos de fond, 55+ techniques avec du code (boucle vidéo sans coupure, liquid glass, titre mot par mot, carrousel en profondeur, Three.js), des règles de goût chiffrées (`references/craft.md`), une grille de relecture sur 10 (`references/review.md`) et un script de capture Playwright.
- Méthode : 1. lire la demande sans poser 10 questions, 2. choisir UN design de référence, 3. tout changer sauf la structure (textes, couleurs, médias), 4. construire, 5. une capture, corriger ce qui casse puis les 2 points les plus faibles, 6. livrer avec la capture.
- Licence : code et instructions MIT. Designs et vidéos © MotionSites, utilisables pour des sites clients avec le skill, pas revendables en collection.
- Ajouté :
  - D31 : premier écran, tailles du titre, entrée en cascade, vidéo de fond sans flash, relecture notée.
  - W5 : le skill lui-même.
- Déjà couvert : grain (W2), une couleur d'accent (D21), pas de dégradé violet ni de halo (D28), `prefers-reduced-motion` (D16), 100svh (design-principles.md), arrondis concentriques et ombres (D18, D23).
- Pas repris : les dizaines de valeurs précises (palettes, ombres de boutons, durées par type d'animation). Elles sont dans `craft.md` du dépôt si un site en a besoin.
- Limites :
  - C'est un produit d'appel (lien vers l'offre payante dans chaque livraison, une fois).
  - Le dépôt dit `100dvh` pour la hauteur sur mobile. Le skill garde `100svh` (design-principles.md), qui ne fait pas sauter la page au défilement.
  - Installé le 17/12/2026 à la demande de l'utilisateur, après vérification : aucun hook, aucun serveur MCP. Son script `shoot.py` ne fait que lancer Chrome sans fenêtre pour les captures.

## 81. 10 micro-interactions qui retiennent sur un site (@charles.unemployed)

- Source : @charles.unemployed, 50 s, https://vm.tiktok.com/ZGd4T9oc9/ (10,7 K vues, 737 likes). Description : « Which of these would make you stay on a site longer? ». Inspirations créditées : Blacklead Studio, Alex Chen, Matheus Brandão, Inam, Jamik, Sabo Sugi, Hvade, Nelka Caceres-Rivera, TITARVL, The Start.
- Format : un effet toutes les 5 secondes, son nom en titre et une phrase sur ce qu'il fait. Même format que la source 64.
- Nouveau → D16 : les 10 noms d'effets (video text mask, 3D scroll character, image stack intro, elastic text, particle dispersion, hover index, 3D object trail, x-ray hover, rolodex carousel, pixel storm).
- Ajouts (pas dans la vidéo) : réservés aux portfolios et sites créatifs, un seul par site comme les autres effets « wow » de D16, chargés après le reste et remplacés par une image fixe sur téléphone. Le hover index est mis en premier : c'est le seul qui aide aussi à naviguer.
- Mots mal transcrits corrigés : « Image sack intro » = image stack intro, « Hover over a surface » = hover over a service (ou un projet), « Roll a dex carousel » = rolodex carousel, « Your project finds out in 3D » = vos projets se déploient en 3D.

---

## Format : pourquoi ces TikToks marchent

- **Accroche contre-intuitive dès la 1re seconde** : « Ton mot de passe ne protège pas ta page d'administration. »
- **Listes numérotées** (10 raisons, 17 astuces, 4 apps) avec un appel à enregistrer la vidéo.
- **Comparaison Mauvais / Bon / Excellent** : format court (30 s), très visuel, facile à refaire sur n'importe quel sujet.
- **Analogie du quotidien** pour un sujet technique (le corps face à un microbe = la sécurité du site).
- **Série** : « dans ma vidéo d'avant… / dans la prochaine… » pour faire revenir l'audience.
- **Diaporama « X remplace Y »** : une slide par outil, barre de progression 01/05, appel « zéro abonnement ».
- **Style @matteocourquin** : face caméra, 20 à 38 s, micro à la main, sous-titres mot par mot. Au-dessus de sa tête, une carte d'interface en glassmorphism qui se remplit au rythme de la voix (compteur 1/20, colonnes Cheap / Premium, graphique, notification client).
- **Légende-question** : « Tu te serais fait avoir toi ? », « Réponse à la fin », « T'es dans quelle team toi ? » pour pousser les commentaires.
- **Checklist en rafale** : 20 points en 37 s, une phrase par point, aucune explication (@pabloetlucas, source 22).
- **Avant/après commenté** : maquette noir et blanc sur une grille en pointillés rouges, chaque changement justifié en une phrase avec une image du quotidien (« le boulanger parle de ses baguettes ») (@tekiyo_, source 25 : 66 K vues, plus gros score du lot).
- **Liste 1 → 20 qui se remplit au-dessus de la tête**, avec une carte avant/après et la ligne de CSS pour chaque point, 1 min pour 20 points (@matteocourquin, source 29).
- **Cheat sheet en diaporama** : slide de couverture en tableau périodique (« Ft » pour Fitts, « Hk » pour Hick…), puis une slide par loi avec la même grille et une frise 01 → 10 en bas. 716 favoris pour 549 likes : le format se fait enregistrer plus que liker (@ux_snacks, source 28).
- **Une fiche par technique** : maquette de navigateur avec compteur 1/10 en haut à droite, la ligne de CSS clé dans une bande noire en dessous, récap cochée à la fin (@cenit.ma, source 27).
- **Liste « À éviter → À utiliser » côte à côte**, numérotée de 1 à 10, qui se remplit pendant qu'il parle (@matteocourquin, source 24).
- **« Commente MOT et je t'envoie… »** : récolte de contacts en message privé. Sur sa chaîne, ces vidéos font moins de vues que les vidéos « nouvel outil » ou « nomme la chose ».
- **Échelle « This is the X AI gives you »** : il part de l'écran que donne l'IA, puis 5 corrections, chacune suivie de « Now it feels… » (clean, immersive, premium, polished). Se termine par « Comment UNSLOP and I'll send you the skill » (@charles.unemployed, source 64 : jusqu'à 233 K vues).
- **Série accent** : trois paires de couleurs calmes, « add a touch of… », puis une règle d'une phrase. Très copiée (sources 56, 64, 67), 437 K vues chez @bymarcoperez.
- **Prompt lu à voix haute** : « Hey Claude, I really don't want my site to look vibe coded… » puis la liste, et la chute « and please, make no mistakes » (source 63, 334 K vues).
