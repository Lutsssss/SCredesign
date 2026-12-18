
# Règles pour les sites web

Règles tirées des TikToks envoyés par l'utilisateur, qui veut qu'elles soient appliquées sur tous ses sites. Le numéro entre crochets renvoie à la vidéo source dans [sources.md](sources.md).

## Comment s'en servir

- Quand tu construis un site, applique dès le départ chaque règle qui le concerne.
- Avant de dire qu'un site est fini, vérifie toutes les règles et rends un tableau : OK / À faire / Sans objet. Exemple : L3 est sans objet s'il n'y a pas d'abonnement.
- Si une règle contredit une demande explicite de l'utilisateur, suis l'utilisateur et signale la règle concernée.

## Design et conversion

- **D1** Le titre dit le problème du client et la promesse, pas le nom de l'entreprise. « Fuite d'eau ? On passe aujourd'hui. » [2]
- **D2** Le formulaire a le minimum de champs. Idéalement 2 questions qui trient les bons prospects. [2] S'il faut plus de champs : les regrouper par thème ou en étapes avec une barre de progression (D6), chaque libellé collé à son champ. Le site remplit ce qu'il peut deviner (attributs `autocomplete`, ville déduite du code postal). [28][35]
- **D3** Preuve sociale : photos avant/après de vrais projets proches du client, plutôt que des avis seuls, et jamais des logos au hasard. [2]
- **D4** Une landing page = une page, un formulaire, aucun menu. [2]
- **D5** Après l'envoi, une action immédiate (choisir un créneau) au lieu de « on vous recontactera ». [2] La page de confirmation dit ce qui se passe et quand (« Demande reçue : on vous rappelle demain avant midi »), pas un simple numéro de dossier : c'est la fin du parcours qu'on retient. [28]
- **D6** Barre de progression ou de chargement : lente au début, rapide à la fin. Jamais figée à 99 %. [6][30]
- **D7** Look premium : une seule offre mise en avant, jamais « pas cher », de l'espace vide, le texte parle du client plus que de l'entreprise, un prix affiché plutôt que « ça dépend ». [7] Page de prix : voir D20.
- **D8** Promo e-commerce : offrir plus de produit (« +50 % offert ») plutôt qu'une baisse de prix (« -35 % »). [9]
- **D9** Pour sortir du look « site fait par IA » : d'abord enlever les tics de Claude (bannières, effets de verre partout, pastilles à fond coloré) [25]. Ensuite, sur un site React/Next.js : piocher 1 ou 2 composants animés dans React Bits (gratuit), Skiper UI (composants gratuits + premium payants) ou Vengeance UI (open source), au lieu d'animer toute la page. Respecter `prefers-reduced-motion`. Sans objet pour un site HTML/CSS simple : ces librairies sont React uniquement. [19][39] Autres librairies, une ou deux par site au plus : Glisse (Liquid Glass d'Apple pour le web : boutons, interrupteurs, menus qui déforment ce qu'il y a derrière), ShaderGradient (dégradés granuleux animés, code à coller), Paper Shaders et Liquid Logo (logo en chrome liquide pour une intro), React Three Fiber (base de la plupart des sites 3D), Pretext (texte qui contourne les images, pour une page éditoriale), Pokémon Cards CSS (carte holographique qui brille quand on bouge, pour une carte de prix ou de bienvenue). [64] dqnamo Lab (dqnamo.com/lab) : composants React très soignés, code complet à copier sur chaque page (bouton « maintenir pour supprimer », reçu qui s'imprime après le paiement, zone de dépôt de fichier aimantée, bouton qui s'adapte à son texte, ticket, timbre). Aucune licence affichée : demander à l'auteur avant de l'utiliser sur un site client (L9). [71]
- **D10** Look « studio éditorial » qui fait récent : fond blanc cassé, texte presque noir, une seule police sans-serif sobre, le nom de la marque en très grand à l'ouverture, beaucoup d'espace, petites étiquettes discrètes (année, numéros 01 à 04), photos en noir et blanc ou peu saturées. [20]
- **D11** Fluidité au scroll : le texte d'intro apparaît avec un léger flou, les images glissent doucement, une section sombre casse le rythme, un titre reste collé à gauche pendant que la liste défile à droite (services, FAQ). En CSS natif d'abord (`animation-timeline: view()`, `position: sticky`), une librairie seulement si ça ne suffit pas. Respecter `prefers-reduced-motion`. [20]
- **D12** Texte des boutons : dire ce que le client obtient en cliquant, avec un verbe et si possible « mon/ma » : « Recevoir mon devis », « Voir comment ça marche », « Trouver ma taille », « Réserver mon créneau ». Jamais « Valider », « Envoyer », « En savoir plus », « Découvrir », « Cliquez ici ». Un seul bouton principal par écran. L'urgence (« avant minuit », « avant rupture ») seulement si elle est vraie : une fausse urgence est une pratique commerciale trompeuse. [22][24][25][29][35]
- **D13** Site à plusieurs pages : menu de 4 liens maximum + 1 bouton, pas de lien « Accueil » (le logo y mène), pas de sélecteur de langue si le site n'existe qu'en une langue, une seule police. Les landing pages gardent D4 (aucun menu). [25]
- **D14** La grande photo du haut montre ce que le client vient chercher (le paysage où il va rouler, la voiture qui brille), pas les coulisses (l'atelier, les outils). « Le boulanger parle de ses baguettes, pas de son four. » [25]
- **D15** Arrondis selon la cible : boutons peu arrondis pour une clientèle haut de gamme, plus ronds pour un public large et convivial. [25]
- **D16** Animations à demander par leur nom exact. Utiles partout : hover feedback (couleur ou fond qui change au survol, sans gros mouvement), sticky nav (menu qui reste en haut et peut rétrécir au scroll), dropdown menu (utilisable au clavier), back-to-top button (pages longues seulement). Un seul effet « wow » par site, sur ordinateur uniquement (`@media (hover: hover) and (pointer: fine)`) : magnetic button (le bouton principal suit la souris de quelques pixels), cursor spotlight (halo qui suit la souris, sur fond sombre) ou tilt card (carte qui s'incline de quelques degrés). Effets plus forts, pour un portfolio ou un site créatif seulement, toujours un seul par site : hover index (liste de projets dont la ligne se remplit au survol pendant que la photo suit la souris : le plus utile, car il sert à naviguer), video text mask (une vidéo différente dans chaque lettre du titre au survol), elastic text (les lettres proches de la souris s'étirent puis reviennent), x-ray hover (la souris devient une loupe qui montre l'intérieur de la photo), image stack intro (les photos s'empilent au centre puis s'envolent, en moins de 1,5 s, sans bloquer la page), particle dispersion (le logo se forme en particules qui fuient la souris), 3D scroll character (un personnage 3D tourne au scroll), 3D object trail (des objets 3D suivent la souris puis rétrécissent), rolodex carousel (projets en 3D qui tournent avec la souris), pixel storm (une boule de pixels éclate au scroll puis se reforme). Les effets 3D, vidéo ou en particules pèsent lourd : chargés après le reste de la page (T8), remplacés par une image fixe sur téléphone. [81] Scroll reveal sur quelques éléments seulement, pas sur chaque section (D11). À éviter : custom cursor (cache le vrai curseur, gêne l'accessibilité) et smooth scrolling en JavaScript (détourne le scroll : `scroll-behavior: smooth` en CSS suffit pour les ancres). Tout est coupé sous `prefers-reduced-motion`. [27]
- **D17** Le bouton principal est grand et facile à atteindre. Sur mobile, chaque cible tactile fait au moins 44 × 44 px et reste espacée des autres (WCAG 2.2 exige 24 px minimum). Les conventions sont respectées : logo en haut à gauche qui ramène à l'accueil, icônes à leur sens habituel (☰ = menu, loupe = recherche, cœur = favori). [28][31] Sur une landing page, le bouton principal est plus gros que ce qui paraît normal (texte vers 22 px). [29]
- **D18** Finitions qui font « pro » : [29]
  - Texte : paragraphes alignés à gauche, jamais centrés au-delà de 2 lignes. Texte courant en regular (400), gras rare, sinon plus rien ne ressort. Libellés en casse de phrase (« Nos services », pas « Nos Services »). Titres avec un interligne serré (1,1 à 1,2) et plus d'espace au-dessus qu'en dessous. Textes de tailles différentes sur une même ligne alignés sur la ligne de base (`align-items: baseline`). Chiffres des tableaux alignés à droite (`font-variant-numeric: tabular-nums`). Avantages et fonctionnalités en points courts (une icône simple, un titre, une ligne) plutôt qu'en paragraphe. [35]
  - Couleur : jamais de gris pur, le teinter légèrement (bleu ou couleur de marque). Une seule teinte pour toutes les nuances d'une couleur. Sur un fond coloré, texte teinté de ce fond plutôt que noir pur. En dark mode, couleur de marque adoucie.
  - Composants : texte du bouton vers la moitié de sa hauteur. Padding plus grand sur les côtés qu'en haut (`12px 22px`). Plusieurs petites ombres superposées plutôt qu'une grosse. Label au-dessus du champ (le placeholder disparaît quand on tape). « Supprimer » loin de « Enregistrer ». Action destructive : bouton rouge, fenêtre de confirmation, et un libellé qui dit l'action (« Oui, supprimer mon compte »), pas « OK ». [35] Autre solution, sans fenêtre : un bouton « Maintenir pour supprimer » qui se remplit pendant qu'on appuie (environ 1 s, et aussi en maintenant Espace ou Entrée au clavier), puis un bouton « Annuler » pendant quelques secondes. La suppression ne part vraiment qu'à la fin du délai. Garder la fenêtre de confirmation pour ce qui ne se rattrape pas (compte, paiement). [71] Un bouton d'action dans chaque état vide (« Aucun projet » + « Nouveau projet »).
  - Arrondis imbriqués : arrondi extérieur = arrondi intérieur + espace entre les deux (24 + 16 = 40 px). Dans l'autre sens, l'intérieur = extérieur − espace, jamais moins de 4 px. [34][37] S'il y a une bordure, on la retire aussi : bouton dans une carte arrondie à 12 px, bordure 1 px, padding 4 px → 12 − 1 − 4 = 7 px. Avec beaucoup de padding, ne pas descendre sous la moitié de l'arrondi de la carte. [64]
  - Liens d'un menu ou onglets séparés par un espace : l'espace appartient à un lien (padding au lieu de `gap`), sinon le survol clignote quand la souris passe entre deux liens. [64]
- **D19** Micro-interactions qui font « fini » : [31]
  - Succès confirmé par une coche et une petite pulsation, pas un texte qui change d'un coup. Paiement réussi : un moment qui marque (un reçu qui s'imprime à l'écran), c'est la fin du parcours qu'on retient (D5). [71]
  - Un élément qui s'ouvre grandit depuis sa place au lieu d'être remplacé par un autre (API View Transitions, sans animation si le navigateur ne la gère pas) : l'œil ne le perd pas.
  - Changement d'icône en fondu avec un léger flou (copier → coche), jamais un remplacement sec qui ressemble à un bug.
  - Au bout d'un carrousel qu'on fait glisser, un léger effet élastique plutôt qu'un arrêt sec. Jamais sur le scroll de la page (D16).
  - Entrée principale révélée par un masque qui balaie (`clip-path`) plutôt qu'un simple fondu. Une seule par page (D16).
  - Une fenêtre ouverte estompe le reste de la page : un seul point focal à la fois.
  - Plus une action est fréquente, moins elle est animée : une animation vue 100 fois par jour finit par agacer.
  - Tout est coupé sous `prefers-reduced-motion`.
- **D20** Page de prix : [28][31][32]
  - 3 formules maximum. Pour chacune, les 3 fonctionnalités qui comptent, le reste dans un tableau comparatif à part.
  - Prix en grand et lisible, TTC pour les particuliers. La formule recommandée est le choix évident : bordure de couleur, bouton plein (les autres en contour), badge « Le plus choisi » seulement si c'est vrai.
  - Bascule Mensuel / Annuel bien visible, avec l'économie en euros (« Économise 48 €/an ») et le montant vraiment facturé (« 192 € facturés par an »).
  - Boutons qui disent ce qui se passe : « Créer mon compte », « Essayer 14 jours », « Parler à l'équipe » (D12). Un essai gratuit déclenche le rappel de L4.
  - Réassurance sous les prix : paiement sécurisé, sans engagement, remboursement, note des clients. Seulement les garanties et la note qui sont réelles (L2).
  - Paywall ou page d'abonnement, du pire au meilleur : une liste de fonctions et un petit bouton (0/10) → parler du résultat pour le client, pas des fonctions → comparer le prix à une dépense connue (« le prix d'un café par mois ») → preuve sociale (des avis réels) → répondre aux objections (« Ça vaut le coup ? », « Je peux être remboursé ? », « Et si j'oublie d'annuler ? » : rappel promis avant la fin de l'essai, L4) → un gros bouton dans la couleur d'accent après chaque section (10/10). [64]
  - Prix à l'usage (emails, tokens, nombre de comptes) : un curseur dont le prix se met à jour en direct. Offre à la carte : des cases à cocher et un total qui s'actualise. Trimestriel possible en plus du mensuel et de l'annuel. [69]
- **D21** Couleurs en 60-30-10 : 60 % de fond (blanc pour un rendu net, presque noir pour un rendu tech), 30 % de surfaces (cartes, panneaux) qui sont une simple nuance plus claire ou plus foncée du fond, 10 % de couleur de marque, réservée à ce que l'utilisateur doit toucher (bouton principal, liens, sélection). Chaque couleur a un rôle, jamais « parce que ça fait stylé ». Test des yeux plissés : en plissant les yeux devant l'écran, une seule chose doit ressortir. Sinon, la couleur de marque est trop présente. [33] Les 10 % sont une couleur qui tranche : deux couleurs proches posent l'ambiance (noir profond et gris glacier, bleu ciel et bleu océan), la troisième se voit tout de suite (rouge, vert acide, vert fluo) et c'est celle dont on se souvient. [56] Comment choisir l'accent : [64][67]
  - Page chaude (sable, terracotta, crème), accent froid (cobalt, turquoise). Page froide (marine, bleu glacier), accent chaud (ambre, orange, jaune). Le plus simple : la couleur en face sur le cercle chromatique.
  - L'accent est la couleur la plus vive de la page, et il va sur ce que tu vends (bouton d'achat, produit, prix).
  - Le chercher d'abord dans le produit ou la marque (la couleur du produit, du logo, d'une photo) plutôt que de prendre la couleur qu'on aime.
  - Moins que ce qu'on croit : un bouton, un trait, un mot.
- **D22** Textes : chaque prix, chiffre, témoignage et histoire vient du client, jamais inventé par l'IA (L2). Ensuite, passer les textes dans le skill humanizer (github.com/blader/humanizer, déjà installé) pour enlever les tournures qui sentent l'IA (« pas X mais Y », listes de trois forcées, tirets partout, mots gonflés). [45]
- **D23** Finitions avant mise en ligne, ce qui sépare un site soigné d'un site « fait par l'IA » : [63]
  - Peu de lignes d'alignement : les blocs d'une section partagent les mêmes bords gauches, au lieu que chaque élément ait le sien.
  - Couleurs d'état (succès, erreur) gardées, mais ajustées au fond : sur un fond jaune, un vert et un rouge plus chauds, pas les couleurs par défaut. Les nuances d'une couleur (survol, bordure, fond clair) gardent la même teinte et changent seulement la clarté.
  - Texte d'un bouton jamais sur deux lignes (`white-space: nowrap`) : raccourcir le texte plutôt que de le laisser se couper sur petit écran.
  - Dégradés « adoucis » (plusieurs étapes, ou un outil d'easing gradient) au lieu d'un dégradé linéaire à deux couleurs, qui laisse une ligne visible au milieu.
  - Zéros barrés dans les codes, identifiants et clés (`font-variant-numeric: slashed-zero`, ou une police mono qui les barre) : personne ne confond 0 et O.
  - Plusieurs éléments qui se chevauchent et disparaissent ensemble : le fondu s'applique au groupe (`opacity` sur le parent), pas à chaque élément, sinon on voit les zones de chevauchement.
  - Surlignage d'un élément actif (menu, liste) qui déborde du texte, avec le texte qui ne bouge pas : la pastille a une marge négative ou un padding fixe, pour que la ligne active ne saute pas sur le côté.
  - Pas de texte fin en petite taille : en dessous d'environ 16 px, graisse 400 minimum.
  - Ombres teintées sur un fond coloré (ombre bordeaux sur fond rouge, pas grise ni noire).
  - Guillemets d'une citation sortis de la marge (`hanging-punctuation: first` sur Safari, sinon un `text-indent` négatif) : chaque ligne commence sur le même bord.
  - Animations fluides : rien en dessous de 24 images par seconde, sinon le mouvement saccade. Animer `transform` et `opacity` seulement, et tester sur un téléphone moyen.
  - Déjà dans d'autres règles : image de partage et balises meta (R10), contour de focus jamais supprimé (T6), aucun défilement horizontal, hauteur d'écran en `svh` qui ne saute pas quand la barre d'adresse se cache, et utilisation du design system (references/design-principles.md), urgence dite avec des mots et pas seulement en rouge (references/accessibility.md).
- **D24** Fiche produit e-commerce qui vend : [65]
  - Le titre dit ce que fait le produit (« Le sérum qui redonne de l'éclat en 14 jours »), pas sa référence en majuscules. Un bon nom de produit se garde, en plus gros.
  - Photos : le produit, un gros plan de la texture ou de la matière, un avant/après. Vêtement : porté de face, de dos, et la taille et le poids du mannequin.
  - Note et nombre d'avis juste sous le titre. Les avis avec photo en premier. Vêtement : « taille normalement » d'après les clients, et les photos des clients en bas.
  - 3 pastilles « pour qui » (peau terne, taches, peau fatiguée) : la cliente sait tout de suite si c'est pour elle.
  - Offres en paliers au lieu d'un prix seul : 1 produit, 2 à −15 %, 3 à −25 %. Ou un pack (sweat + jogging à −15 %).
  - Tailles en boutons, les épuisées barrées, jamais un menu déroulant. Guide des tailles juste en dessous.
  - Les ingrédients ou la composition expliqués : les 3 actifs principaux et à quoi sert chacun. Le reste (composition, entretien, livraison) en accordéon.
  - Mode d'emploi (routine matin et soir) et délai avant de voir un résultat.
  - Sous le bouton d'achat : date de livraison estimée, retours offerts, mentions qui rassurent (testé sous contrôle dermatologique, fabriqué en France), seulement si elles sont vraies (L2).
  - Stock bas affiché (« Plus que 4 en M ») seulement si c'est le vrai stock (L10).
  - FAQ des objections (peau sensible, grossesse, avant ou après la crème), et le produit souvent acheté avec, ajoutable en un clic.
- **D25** Animations précises (Emil Kowalski, Josh Puckett) : [64]
  - Ce qui entre ou sort de l'écran : `ease-out`. Ce qui se déplace à l'écran : `ease-in-out`. Jamais `ease-in`. Courbes personnalisées (`cubic-bezier(0.645, 0.045, 0.355, 1)`) plutôt que celles de base.
  - Durées : moins de 300 ms, menus déroulants entre 150 et 250 ms. Une sortie dure environ 20 % de moins que l'entrée.
  - Entrée depuis `scale(0.95)` à `0.97` et `opacity: 0`, jamais depuis `scale(0)`. Bouton pressé : `scale(0.97)`. Survol : 2 % d'agrandissement, pas 5 %.
  - Popover et menu : ils grandissent depuis le bouton qui les ouvre (`transform-origin`), pas depuis le centre, et y retournent en se fermant.
  - Listes : les lignes arrivent l'une après l'autre, 30 à 70 ms d'écart. Si le panneau glisse déjà, les liens dedans ne s'animent pas en plus.
  - Mauvais mot de passe : le champ tremble (`translateX` 0, −10, 10, −6, 6, −3, 0 px sur 360 ms) en plus de devenir rouge.
  - Étapes d'un formulaire : l'étape suivante glisse dans le sens où on avance, pas un fondu. Accordéon : `interpolate-size: allow-keywords` sur `:root` pour animer `height: auto`.
  - Changement de thème : transitions coupées pendant le changement, sinon tout s'anime en même temps.
  - Infobulles : seule la première attend, les suivantes s'affichent tout de suite.
  - Glisser-lâcher : au lâcher, un ressort qui garde la vitesse du geste, pas une durée fixe. Pas d'animation sur ce qu'on déplace au clavier.
  - Survol qui tremble : animer un enfant de l'élément survolé, pas l'élément lui-même. Effets de survol dans `@media (hover: hover) and (pointer: fine)`.
  - Fondu entre deux éléments qui gêne encore : 2 px de `filter: blur()`. Chiffres qui changent : ils défilent comme un compteur kilométrique. Animation qui saccade : `will-change: transform`.
  - Déjà dans D19 : icônes en fondu avec flou, effet élastique au bout d'un carrousel, moins d'animation sur ce qui sert souvent.
- **D26** Typo et CSS de finition : [64][70]
  - Onglets : la largeur du texte en gras est réservée (copie cachée en gras dans la même cellule de grille), pour que la ligne ne bouge pas quand on en sélectionne un.
  - Texte vraiment centré dans les boutons et étiquettes : `text-box-trim: trim-both; text-box-edge: cap alphabetic`.
  - Soulignement des liens : `text-underline-offset: 0.2em`, pour qu'il ne coupe pas les g et les y. Exposants : `sup { line-height: 0 }`, pour ne pas écarter les lignes.
  - Titres : `font-size: clamp(2rem, 1rem + 5vw, 4rem)` plutôt que des tailles qui sautent d'un écran à l'autre. Sigles en petites capitales (`font-variant-caps: all-small-caps`) plutôt qu'en majuscules.
  - Vrais guillemets et apostrophes : en français « » avec une espace insécable, et ’ (jamais " ni '). Le site a `lang="fr"` sur `<html>`, ce qui permet aussi `hyphens: auto` dans les colonnes étroites.
  - Titres de cartes coupés à 2 lignes (`-webkit-line-clamp: 2`). Nom de fichier coupé au milieu, pour garder l'extension visible.
  - Bordures en couleur transparente (`rgb(0 0 0 / 0.12)`) plutôt qu'en gris fixe : elles vont sur tous les fonds.
  - Palettes en OKLCH plutôt qu'en HSL : deux couleurs de même clarté y paraissent vraiment aussi claires. Dégradés `in oklch` (`linear-gradient(90deg in oklch, blue, orange)`) : ils ne deviennent pas gris au milieu.
  - Épaisseur du trait des icônes égale à la graisse du texte à côté. Bords d'un carrousel en fondu (`mask: linear-gradient(90deg, transparent, black 15% 85%, transparent)`). Photo produit sur fond blanc : `mix-blend-mode: multiply` fait disparaître le blanc.
  - Mise en page qui tient : rangées de boutons ou d'étiquettes qui passent à la ligne (`flex-wrap`), largeur minimale sur les boutons et champs, pastille de notification posée par-dessus (`position: absolute`) au lieu de pousser le reste, avatars qui se chevauchent (marge négative), texte trop long coupé avec « … ».
- **D27** Mobile qui se comporte comme une app : [64]
  - Champs en 16 px minimum (sinon l'iPhone zoome), `type="email"` (clavier en minuscules avec @), `inputmode="numeric"` (pavé numérique), `autocomplete="one-time-code"` (le code reçu par SMS se remplit tout seul), `enterkeyhint="send"` dans un chat.
  - Pas de flash gris au toucher (`-webkit-tap-highlight-color: transparent`), mais un vrai état `:active`. `touch-action: manipulation` sur les boutons, pour qu'un double toucher ne zoome pas.
  - Fenêtres et panneaux : `overscroll-behavior: contain`, pour que leur défilement n'entraîne pas la page derrière.
  - Carrousels : `scroll-snap-type: x mandatory` et `scroll-snap-align: start`, chaque glissement s'arrête sur une carte.
- **D28** Les signes « fait par l'IA », à éviter quand ils s'empilent (un seul passe, dix ensemble trahissent le site) : [64]
  - Violet ou indigo par défaut (Tailwind UI l'a mis sur chaque bouton en 2020), ou l'inverse actuel : fond crème, police à empattements et terracotta.
  - Étiquettes et pastilles partout, petits titres en majuscules espacées au-dessus des titres, sections numérotées, un mot en italique dans chaque titre, point final dans les titres.
  - Trois cartes avec une icône, conteneurs à bordure dans des conteneurs, séparateurs partout, schémas décoratifs, trop de nuances et d'opacités d'une même couleur.
  - Instrument Serif, polices mono partout, lettres resserrées, squircles, points « en direct » qui pulsent, icônes étincelle, dithering et ASCII, fonds en dégradé sombre.
  - Texte trop long ou qui répète la même idée (D22).
  - Polices qui font « IA » par défaut : Inter, Roboto, Arial, Geist, Space Grotesk, Bricolage Grotesque, Instrument Sans et Serif, Fraunces, Playfair Display, JetBrains Mono, Space Mono. À la place, selon le ton : suisse net (Switzer, ABC Diatype, TWK Lausanne), amical (PP Mori, Aeonik, GT Walsheim), avec du caractère (Familjen Grotesk, ABC Favorit, Apfel Grotezk), technique (IBM Plex Mono, Commit Mono, Departure Mono), serif moderne (Tiempos, Reckless, Canela), serif doux (EB Garamond, GT Alpina, Lyon Text), rétro (Editorial New, GT Super). Beaucoup sont payantes : licence web à acheter (L9). Gratuites : Switzer, Familjen Grotesk, EB Garamond, IBM Plex Mono, Commit Mono, Departure Mono.
- **D29** Psychologie qui aide le visiteur, sans le manipuler (L10) : [64]
  - Hick : moins de choix, décision plus rapide (deux boutons et quatre liens → un bouton et trois liens). Von Restorff : la seule chose différente est celle dont on se souvient (l'accent à un seul endroit, D21).
  - Reconnaissance plutôt que mémoire : des suggestions à toucher au lieu d'une boîte vide (chat, recherche). Choix par défaut : la plupart gardent ce qui est présélectionné, donc présélectionner ce qui est le mieux pour eux.
  - Progression : montrer l'avancement dès le début (une barre déjà entamée), et la fin du parcours compte autant que le meilleur moment (D5).
  - Mot de passe : progression affichée dès qu'on tape, erreurs seulement quand on a fini. Mot de passe solide proposé, en groupes de caractères faciles à lire.
  - Montrer le travail (étapes, sources citées) donne confiance dans un résultat d'IA. L'IA propose, mais demande avant de modifier les données de quelqu'un.
  - Prix ramené par jour, effet de leurre, rareté, compte à rebours : seulement avec de vrais chiffres et une vraie limite (L10).
- **D30** Captures pour l'App Store et le Play Store : [64]
  - Les 3 premières captures portent tout : l'accroche, la preuve, la meilleure fonction. La plupart des gens ne voient qu'elles.
  - Une seule phrase courte par capture, dans les couleurs et la police de la marque (jamais un violet générique).
  - Note avec son nombre d'avis (« 4,8 ★ · 43 M d'avis »), et un prix ou une récompense reconnue en haut.
  - Un fil qui court d'une capture à l'autre (un ciel, un trajet, une barre de lecture) donne envie de faire défiler. Des éléments qui sortent du cadre du téléphone ajoutent de la profondeur.
- **D31** Haut de page (hero) en valeurs, surtout avec une vidéo ou une grande image : [80]
  - Premier écran = une seule idée : logo, menu (3 à 5 liens), titre, sous-titre, 1 ou 2 boutons, un visuel, et au plus une bande discrète (logos ou chiffres). Pas de cartes ni de grille de chiffres au-dessus de la ligne de flottaison, sauf si c'est le concept.
  - Titre 5 à 6 fois plus grand que le texte courant : 72 à 96 px sur ordinateur, 36 à 48 px sur téléphone (`clamp()`), interlignage 0,9 à 1,05, approche −0,02 à −0,05 em, graisse 400 à 500 (pas de gras). Coupé à la main en 2 ou 3 lignes. Sous-titre de 28 à 42 rem de large au plus, dans une couleur atténuée.
  - Entrée en cascade : menu → surtitre → titre → sous-titre → bouton, 0,1 à 0,2 s d'écart, tout fini vers 1,5 s. Chaque élément : opacité 0 → 1 et montée de 20 à 30 px, 0,6 à 1,1 s, `cubic-bezier(0.22, 1, 0.36, 1)`. Si le JavaScript échoue, tout reste visible (jamais bloqué à opacité 0). Rien d'autre ne bouge en boucle : la vidéo suffit.
  - Vidéo de fond : la couleur de fond de la page est celle du bord de la vidéo (vidéo noire sur fond noir), et la vidéo apparaît en fondu en 0,5 s à l'événement `loadeddata`, donc pas de flash. Texte lisible par une ombre douce (`text-shadow: 0 2px 18px rgba(0,0,0,.42)`) ou un dégradé en bas de la vidéo, jamais un voile noir à 50 % sur toute l'image. Une boucle dont on ne voit pas la coupure. Une image fixe sous `prefers-reduced-motion` et en économie de données.
  - `overflow-x: clip` sur la page contre le défilement horizontal causé par un grand titre. Effets au survol ou qui suivent la souris coupés sur les écrans tactiles (`@media (hover: none)`). Couleur de sélection du texte aux couleurs de la marque (`::selection`).
  - Après la capture d'écran (ordinateur et téléphone) : noter sur 10 la première impression, l'élément mémorable, la typo, l'espace, la couleur, l'intégration du visuel, le mouvement, le mobile, le texte, les finitions. Corriger d'abord ce qui casse (texte illisible, défilement horizontal, police non chargée), puis les 2 notes les plus basses, avec des valeurs (« titre de 64 à 96 px ») et pas des adjectifs. Un seul tour, deux si quelque chose casse encore.

## Sécurité

- **S1** Compte bloqué après 5 mauvais mots de passe d'affilée. [1]
- **S2** Connexion depuis un pays ou un appareil inconnu : bloquée, ou alerte envoyée au propriétaire. [1]
- **S3** Fausse page admin piège avec de fausses données, qui déclenche une alerte quand on la visite. [1]
- **S4** Alerte en temps réel sur le téléphone avec un bouton « Bloquer ». [1]
- **S5** Sans réponse au bout de 5 minutes, le site se fige tout seul : lecture seule, export clients bloqué, toutes les sessions déconnectées. [1]
- **S6** Toute automatisation (script, IA) peut fermer, figer ou bloquer, **jamais supprimer**. [1]
- **S7** Admin : connexion par passkey (empreinte ou visage), journal des actions, liste des appareils qu'on peut révoquer. [1]
- **S8** Buckets de stockage privés. [3]
- **S9** « Supprimer » efface vraiment le fichier du stockage. [3]
- **S10** Erreurs suivies (Bugsink) et disponibilité surveillée à la minute (Uptime Kuma). [5]
- **S11** Aucune clé secrète dans le front. Test : DevTools → Network → All → recharger → filtrer `sk`. Si une clé apparaît (`sk-ant-…`, `sk-…`), on la passe côté serveur et on la régénère. [10] Autre test : F12, puis Ctrl+Maj+F (recherche dans tous les fichiers) avec le nom du service (openai, resend, stripe…). Une longue suite de lettres et de chiffres à côté = clé exposée. [45] Une app mobile se décompile en quelques minutes : même règle, aucune clé secrète dans l'app. Une clé apparue à l'écran (capture, vidéo, live, TikTok) est aussi une clé à régénérer. [61]
- **S12** App mobile : déverrouillage Face ID / empreinte si l'appareil le permet, mot de passe sinon (Expo : `expo-local-authentication`). [11]
- **S13** HTTPS partout : `http://` redirige vers `https://`, certificat valide. [22]
- **S14** Formulaires : validation côté serveur (celle du navigateur se contourne) et anti-spam invisible : champ piège caché (honeypot) ou Cloudflare Turnstile, pas de CAPTCHA à puzzle. [22] Formulaire de contact qui envoie un email : retours à la ligne refusés dans le nom, l'email et le sujet (sinon un robot ajoute des destinataires cachés et ton site devient un relais de spam). L'email du visiteur va en `Reply-To`, jamais en `From`. [59]

Pour un site avec comptes, base de données ou API (app, SaaS, site vibecodé). Sur un site vitrine statique, seuls S13, S14, les en-têtes de S18 et S32, les dépendances de S20, S21 (si le site passe par Cloudflare), les scripts tiers de S26, S27, S28 (si le site est sous WordPress), S33 (si le site tourne sur ton propre serveur), l'enregistrement de sessions de S34, S36, et dans S37 le CDN et la limite du formulaire s'appliquent. [40][41][51][59][60][61][62]

- **S15** Secrets et factures : `.env` dans `.gitignore`. Aucun secret dans une variable exposée au navigateur (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`). Historique git vérifié (`gitleaks detect`) : une clé commitée une fois y reste, il faut la régénérer. Plafond de dépenses sur chaque service payant (API IA, hébergement, base de données) : un plafond dur si le service le propose, sinon une alerte budget par email. Sans ça, une attaque sur un simple site statique a déjà coûté une facture de 100 000 $ (Netlify, 2024). Et une limite de requêtes sur chaque outil du site qui coûte à l'usage (analyse, génération par IA) : sinon un inconnu le lance des milliers de fois et c'est toi qui paies. [40][41][45][49]
- **S16** Accès : chaque route admin et chaque API vérifie côté serveur que la personne est connectée et qu'elle a le droit sur cette donnée précise (changer un id dans l'URL ne doit pas montrer le compte d'un autre). Règles de la base actives : RLS Supabase sur chaque table (une table créée en SQL, donc souvent par l'IA, ne l'a pas par défaut : vérifier dans le Security Advisor de Supabase), règles Firebase sorties du mode test. Limite de requêtes sur la connexion, les formulaires et l'API (S1, valeurs et outils dans S37), et le site derrière un CDN (Cloudflare, ou celui de l'hébergeur) qui absorbe les vagues de requêtes. Base installée sur son propre serveur (PostgreSQL, MySQL, MongoDB) : jamais ouverte sur internet, seul le serveur du site s'y connecte. [40][41][46][49][50]
- **S17** Injections : requêtes SQL paramétrées ou ORM, jamais de texte utilisateur collé dans une requête. Aucun HTML venu d'un utilisateur affiché sans nettoyage (`innerHTML`, `dangerouslySetInnerHTML`, `v-html`). Protection CSRF sur ce qui modifie des données (jeton ou cookies `SameSite`). CORS limité à ses propres domaines, jamais `*` avec des cookies. Uploads : type et taille vérifiés côté serveur, fichier renommé, stocké hors du dossier public (S8). [40][41] Chatbot IA : un message du type « ignore tes instructions » ne doit rien débloquer. Le chatbot n'a accès qu'aux données de la personne connectée et ne déclenche aucune action sensible (remboursement, suppression, envoi) sans vérification côté serveur. [53] L'entreprise est responsable de ce que dit son chatbot : Air Canada a dû payer après que le sien a inventé une politique de remboursement (2024). Le chatbot répond à partir des vrais textes du site, et renvoie vers un humain quand il ne sait pas. [64] Réponse d'une IA traitée comme un texte d'utilisateur : jamais affichée en HTML brut, jamais exécutée comme du code ou du SQL. Aucun secret dans le prompt système : il finit toujours par fuiter. Chatbot qui cherche dans des documents (RAG) : la recherche filtre sur l'utilisateur connecté, sinon il cite les documents des autres clients. [59]
- **S18** Réglages de production : en-têtes de sécurité (CSP, HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `frame-ancestors`), à tester sur securityheaders.com. Cookies de session `HttpOnly`, `Secure` et `SameSite=Lax`. Mode debug coupé : le visiteur voit une erreur simple, le détail part dans le suivi d'erreurs (S10). Aucun fichier exposé : `https://ton-site/.env`, `/.git/config` et les sauvegardes (`.sql`, `.zip`) répondent 404. [40][41][42]
- **S19** Comptes : mots de passe hachés (bcrypt ou argon2, jamais lisibles), ou connexion confiée à un service d'authentification. Sessions qui expirent. Email confirmé à l'inscription. Un seul message à la connexion et au mot de passe oublié (« Email ou mot de passe incorrect »), pour ne pas révéler quels emails ont un compte. La clé publique de la base (Supabase `anon`) peut aller côté client seulement si la RLS est active (S16). La clé secrète (`service_role`) jamais (S11). [41] Lien de mot de passe oublié valable une seule fois et pendant une heure au plus. Double authentification proposée aux utilisateurs, obligatoire pour les admins (S7). Connexions suspectes enregistrées (série d'échecs, nouveau pays), avec une alerte. [50] Le serveur ignore tout champ « rôle » ou « admin » envoyé à l'inscription ou dans un formulaire de profil. Code de connexion reçu par email ou SMS : 5 essais au plus, puis code invalidé. Code promo : nombre d'utilisations vérifié côté serveur (par compte et au total). [53]
- **S20** Exploitation : webhooks (paiement, formulaires) traités seulement après vérification de leur signature. Paiement confirmé côté serveur (webhook signé ou appel à l'API du prestataire), jamais d'après la page de retour ni d'après un prix envoyé par le navigateur. Le serveur recalcule le total du panier lui-même et refuse une quantité nulle, négative ou plus grande que le stock (commander « -1 article » ne doit pas faire baisser le total). [53] Le navigateur n'envoie que le produit, la quantité et le code promo : frais de port, remises et total sont tous calculés par le serveur [77]. Le serveur lit le prix dans la base, demande ce total au prestataire de paiement, puis vérifie que le montant et la devise reçus sont bien ceux demandés avant de valider la commande. Test : F12, changer le prix dans la page ou dans la requête, payer, et le paiement doit être refusé ou facturé au vrai prix. Phrase à donner à l'IA : « Calcule le prix uniquement sur le serveur, à partir de la base de données, et vérifie le montant payé avant de valider la commande. » [73] Double authentification sur GitHub, l'hébergeur, le nom de domaine, la base de données et le prestataire de paiement. [44] Rien de sensible dans les `console.log`, côté navigateur comme côté serveur (jetons, emails, données clients). Dépendances à jour (`npm audit`, Dependabot), et celles qui ne servent plus retirées : chaque paquet en trop est une faille possible de plus. Sauvegarde automatique de la base, avec un essai de restauration au moins une fois. [41][42] Avant la mise en ligne : supprimer les comptes de test (« test », « 123 »), les vieilles pages et les versions de démo encore en ligne, et relire le code copié d'ailleurs avant de le garder. [57] Un même webhook reçu deux fois ne paie ou ne livre pas deux fois : l'identifiant de l'événement est enregistré et un doublon est ignoré. Montants stockés en centimes, en nombres entiers, jamais en nombres à virgule. [60] Numéro de carte saisi dans le formulaire du prestataire (Stripe Checkout, ou ses champs en iframe), jamais dans un champ de ton site. Page de paiement avec le moins de scripts possible, chacun listé avec sa raison d'être : un script tiers piraté y lit les cartes (attaque Magecart, visée par les exigences 6.4.3 et 11.6.1 de PCI DSS 4.0.1). [61]
- **S21** Site derrière Cloudflare : [51]
  - Nuage orange (proxy) sur les enregistrements DNS du site. S'il est gris, le trafic passe à côté des protections de Cloudflare.
  - SSL/TLS en « Full (strict) », « Always Use HTTPS » activé, TLS 1.2 minimum, TLS 1.3 activé.
  - HSTS seulement une fois que tout le site et ses sous-domaines marchent en HTTPS : les navigateurs le gardent en mémoire, et revenir en arrière prend des mois.
  - Règles gérées du WAF et Bot Fight Mode activés. Une règle de limite de requêtes sur la page de connexion (S1).
  - Admin réservée à quelques adresses IP ou protégée par Cloudflare Access.
  - Sur ton propre serveur (VPS), le pare-feu n'accepte le trafic web que depuis les IP de Cloudflare (cloudflare.com/ips). Sinon, quelqu'un qui connaît l'IP du serveur contourne tout.
  - Site hébergé sur Vercel ou Netlify : nuage gris, sans proxy Cloudflare. Ces hébergeurs ont déjà leur propre CDN et déconseillent d'en mettre un devant.

Les failles classées par l'OWASP (Top 10 2025, Top 10 API, Top 10 IA) et par MITRE (CWE Top 25 2025) qui manquaient au-dessus. [59]

- **S22** Injections, suite de S17 : [59]
  - Aucune commande système construite avec un texte utilisateur (`exec`, `system`, `child_process`, `os.system`). Si c'est inévitable : liste d'arguments sans passer par le shell, et liste blanche des valeurs permises.
  - Jamais `eval`, `new Function` ni `setTimeout("du texte")`. Un gabarit côté serveur n'est jamais construit à partir d'un texte utilisateur (injection de gabarit).
  - Base MongoDB ou autre NoSQL : refuser un objet là où on attend un texte. Envoyer `{"$ne": null}` comme mot de passe ne doit pas ouvrir la session.
  - Chemins de fichiers jamais construits avec un nom envoyé par l'utilisateur (`../../.env`). Le serveur reçoit un identifiant et trouve le fichier lui-même.
  - Données reçues lues seulement en JSON, jamais avec `pickle`, `unserialize` (PHP) ou `node-serialize`. Une fusion d'objets venus du JSON ignore les clés `__proto__`, `constructor` et `prototype`.
  - Liens donnés par un utilisateur (site perso, profil) : seulement `https://`, pour bloquer `javascript:`. Le Markdown ou le texte riche des utilisateurs passe dans DOMPurify avant affichage.
  - Export CSV ou Excel : une cellule qui commence par `=`, `+`, `-` ou `@` est préfixée d'une apostrophe, sinon Excel l'exécute comme une formule.
- **S23** Requêtes et réponses du serveur : [59]
  - Le serveur va chercher une URL donnée par l'utilisateur (aperçu de lien, import d'image, adresse de webhook) : il refuse les adresses internes (`localhost`, `127.x`, `10.x`, `192.168.x`, et `169.254.169.254` qui donne les clés du cloud), revérifie après chaque redirection, et n'accepte si possible qu'une liste de domaines connus (SSRF).
  - Redirection après connexion (`?next=`, `?redirect=`) : seulement un chemin du site (`/compte`), jamais une URL complète vers un autre site.
  - Lien de mot de passe oublié construit avec le domaine écrit dans la config, jamais avec l'en-tête `Host` de la requête (sinon l'attaquant reçoit le lien sur son domaine).
  - Pages et réponses d'API avec des données personnelles : `Cache-Control: private, no-store`, pour que le CDN ne les montre pas au visiteur suivant.
  - Chaque réponse d'API ne renvoie que les champs affichés : jamais le hash du mot de passe, un jeton ou l'email des autres. En entrée, un schéma (Zod, Pydantic) refuse les champs inconnus.
  - Limites partout : taille du corps de requête et des uploads, pagination plafonnée (`?limit=100000` refusé), durée max d'une requête. GraphQL : introspection coupée en production et profondeur des requêtes limitée.
  - Données reçues d'une API tierce vérifiées comme une saisie d'utilisateur.
  - Anciennes versions d'API (`/v1`), préproduction et staging : supprimées, ou derrière un mot de passe (S20).
  - Limite de requêtes par IP : l'IP est lue dans l'en-tête posé par ton propre proxy ou hébergeur (réglage `trust proxy`), jamais dans un `X-Forwarded-For` écrit par le visiteur, sinon il change d'IP à chaque requête. En IPv6, limiter par bloc `/64`. [61]
- **S24** Sessions, jetons et mots de passe : [59]
  - Jetons, codes, liens magiques et noms de fichiers privés tirés avec un générateur crypto (`crypto.randomUUID()`, `crypto.getRandomValues`, `secrets` en Python), jamais `Math.random()` ni un numéro qui se suit.
  - Nouvel identifiant de session à la connexion. La déconnexion invalide la session côté serveur. Changer de mot de passe coupe toutes les autres sessions.
  - JWT : signature vérifiée avec un algorithme imposé (`alg: none` refusé), secret long et aléatoire, durée courte. Le jeton va dans un cookie `HttpOnly` plutôt que dans `localStorage`, que n'importe quel script injecté peut lire.
  - Mot de passe : 15 caractères minimum s'il est le seul facteur, 8 avec double authentification, 64 caractères acceptés, aucune obligation de caractère spécial (NIST SP 800-63B, 2025). Refus des mots de passe déjà fuités (API Have I Been Pwned, qui ne reçoit qu'un bout du hash).
  - Connexion avec Google ou GitHub : par une librairie ou le service d'authentification, avec le paramètre `state` vérifié et une URL de retour exacte.
  - Aucun chiffrement ou hachage fait maison : seulement des librairies connues.
- **S25** Logique, pannes et journal : [59]
  - Argent, stock, crédits, places et codes promo : chaque modification se fait en une seule opération atomique (transaction, ou mise à jour qui vérifie la valeur en même temps). Vingt requêtes envoyées à la même milliseconde ne doivent pas utiliser vingt fois le même code.
  - En cas d'erreur, l'accès est refusé. Si la vérification des droits plante ou si un service tiers ne répond pas, la réponse est « non », jamais « oui par défaut ». Une erreur au milieu d'une opération annule toute l'opération.
  - Achats en quantité limitée, inscriptions, votes, essais gratuits : limite par compte, par carte et par IP contre les robots.
  - Parrainage et bonus de bienvenue : une seule fois par carte bancaire et par appareil, et le parrain ne peut pas être son propre filleul. [61]
  - Journal des connexions, des échecs, des refus d'accès et des actions admin, avec la date, l'IP et le compte. Il est stocké hors de portée de l'app (service de logs), sinon l'intrus efface ses traces.
- **S26** Code des autres : [59]
  - Script chargé depuis un CDN : attribut `integrity` (SRI), ou fichier hébergé sur le site. Le moins de scripts tiers possible : chacun peut lire tout ce qui est tapé sur la page.
  - Paquet proposé par l'IA : vérifier sur npmjs.com ou pypi.org qu'il existe, depuis quand, avec combien de téléchargements, avant de l'installer. L'IA invente des noms de paquets, et des attaquants publient des paquets piégés sous ces noms.
  - Fichier de verrouillage (`package-lock.json`, `pnpm-lock.yaml`) commité, `npm ci` au déploiement.
  - `postMessage` : l'origine du message est vérifiée avant de s'en servir.
  - GitHub Actions : actions tierces épinglées par leur hash de commit, et aucun secret donné aux pull requests venues d'un fork (`pull_request_target`). [60]
- **S27** Domaine et email : [59]
  - SPF, DKIM et DMARC sur le domaine. S'il n'envoie aucun email : SPF `v=spf1 -all` et DMARC `p=reject`. Sans ça, n'importe qui envoie des emails en ton nom. Test sur mxtoolbox.com.
  - Verrou de transfert activé chez le registrar (S20 pour la double authentification).
  - Enregistrement DNS qui pointe vers un service supprimé (ancien projet Vercel, Netlify, Heroku, bucket S3) : supprimé, sinon quelqu'un recrée ce service et prend ton sous-domaine.
  - Nom de domaine en renouvellement automatique, avec une carte bancaire encore valide. Un domaine expiré se fait racheter, et l'acheteur reçoit les emails, donc les liens de mot de passe oublié de tous tes comptes. [60]
  - Enregistrement CAA dans le DNS : seule ton autorité de certification (Let's Encrypt, celle de Cloudflare) peut émettre un certificat pour ton domaine. [61]
- **S28** Site sous WordPress (ou autre CMS) : [59]
  - Cœur, thème et extensions à jour, mises à jour automatiques activées. Extensions et thèmes inutilisés supprimés.
  - Aucun compte nommé `admin`, double authentification sur tous les comptes admin, limite d'essais de connexion (S1).
  - Éditeur de fichiers coupé (`define('DISALLOW_FILE_EDIT', true);` dans `wp-config.php`), `xmlrpc.php` bloqué si rien ne s'en sert, liste des utilisateurs cachée (`/?author=1`, `/wp-json/wp/v2/users`).
  - Extensions installées seulement depuis wordpress.org ou l'éditeur officiel, jamais une version premium « gratuite » (souvent piégée).
- **S29** Pièges des frameworks : [60]
  - Faille critique annoncée dans le framework : mise à jour et redéploiement le jour même. React2Shell (CVE-2025-55182, décembre 2025, note 10/10) donnait le contrôle d'un serveur Next.js 15 ou 16 sans compte, et a été exploitée dans les jours qui ont suivi. Alertes de sécurité GitHub (Dependabot) activées sur chaque dépôt.
  - Next.js : chaque Server Action et chaque route d'API est une adresse publique, qui vérifie elle-même la connexion et les droits. Le middleware seul ne suffit pas : en 2025, un simple en-tête le contournait (CVE-2025-29927).
  - Supabase : une fonction SQL en `SECURITY DEFINER` passe par-dessus la RLS. L'éviter, ou vérifier `auth.uid()` dedans et la sortir du schéma `public`. Une vue SQL reçoit `security_invoker = true`. Le Storage a lui aussi ses règles d'accès (S8).
  - Versions de prévisualisation (Vercel, Netlify) : protégées par mot de passe, et jamais branchées sur la base de production.
- **S30** Fichiers envoyés par les visiteurs, suite de S17 : [60]
  - Images réencodées côté serveur : ça supprime le code caché dedans et les métadonnées (position GPS de la photo). SVG des utilisateurs refusés ou nettoyés : un SVG peut contenir du JavaScript.
  - Fichiers des utilisateurs servis depuis un autre domaine (bucket, CDN) ou avec `Content-Disposition: attachment`, jamais exécutés par le site.
  - XML, et les DOCX, XLSX ou SVG qui en contiennent : lus avec les entités externes désactivées (XXE). Sinon un fichier demande au serveur de lire ses propres fichiers secrets.
  - Archives ZIP : chemins vérifiés à l'extraction (`../`) et taille une fois décompressée plafonnée. Images : largeur et hauteur max, car une image de 50 000 × 50 000 pixels fait tomber le serveur.
  - Expressions régulières appliquées à un texte utilisateur : pas de motif imbriqué du genre `(a+)+`, et longueur du texte limitée. Sinon une seule requête bloque le serveur (ReDoS).
  - Fichiers qu'un utilisateur partage avec d'autres : passés à l'antivirus (ClamAV) avant d'être téléchargeables. Fichiers publics : ton domaine peut servir à héberger une page de phishing, et Google le bloque alors en entier (modération, et alertes de S36). [61]
- **S31** Comptes, suite de S19 et S24 : [60]
  - Changer d'email, de mot de passe ou de double authentification demande le mot de passe actuel, et une alerte part vers l'ancienne adresse.
  - Après le mot de passe, la session reste « à moitié connectée » tant que le code de double authentification n'est pas validé : aller directement sur `/dashboard` ne doit rien ouvrir. Codes de secours à usage unique.
  - Emails mis en minuscules et sans espaces avant toute comparaison, sinon `Jean@x.fr` crée un second compte à côté de `jean@x.fr`. Une connexion Google ne se rattache à un compte existant que si l'email est vérifié des deux côtés.
  - Jetons et signatures comparés en temps constant (`crypto.timingSafeEqual`, `hmac.compare_digest`), pas avec `===`.
  - Formulaires qui envoient un email ou un SMS (inscription, mot de passe oublié, code) : limite par adresse et par numéro, SMS bloqués vers les pays où tu n'as pas de clients. Sinon un robot fait envoyer des milliers de SMS surtaxés, payés par toi (SMS pumping).
  - Cookie de session nommé avec le préfixe `__Host-` : un sous-domaine ne peut pas l'écraser.
- **S32** Navigateur, suite de S18 : [60]
  - CSP sans `unsafe-inline` ni `unsafe-eval` pour les scripts (nonces ou hash à la place). `Permissions-Policy` coupe caméra, micro et géolocalisation si le site ne s'en sert pas. En-tête `X-Powered-By` et version du serveur retirés.
  - Jamais `location.hash`, `location.search` ou `document.referrer` injectés dans `innerHTML` ou `eval` : c'est une XSS qui se passe dans le navigateur, sans que le serveur la voie.
  - WebSockets : session et origine vérifiées à l'ouverture, puis chaque message validé comme une requête normale.
  - Rien de sensible dans `localStorage` (jetons, données clients) : tout script injecté peut le lire.
  - Contenu d'un utilisateur affiché dans une iframe : attribut `sandbox`.
  - CDN : il met en cache selon `Cache-Control`, jamais selon l'extension. Sinon `/compte/x.css` met la page du compte en cache, lisible par le visiteur suivant.
  - `robots.txt` ne liste aucun chemin secret : il est public.
- **S33** Site sur ton propre serveur (VPS) : [60]
  - SSH par clé uniquement, connexion root et mots de passe coupés, fail2ban, mises à jour de sécurité automatiques (`unattended-upgrades`). Serveur web et proxy à jour.
  - Pare-feu : seuls les ports 80, 443 et SSH ouverts. Docker passe par-dessus le pare-feu UFW : un port publié (`-p 5432:5432`) est ouvert sur internet même si UFW le bloque. Publier en `127.0.0.1:5432:5432`.
  - Outils d'admin (phpMyAdmin, Adminer, Supabase Studio, Redis, Elasticsearch, tableaux de bord) jamais ouverts sur internet : accès par IP ou par VPN, mots de passe par défaut changés.
  - L'app se connecte à la base avec un utilisateur qui n'a que les droits dont elle a besoin, jamais le superadmin.
  - Sauvegardes chiffrées, avec une copie hors du serveur et hors du compte principal : un rançongiciel ou un compte piraté ne doit pas pouvoir toucher aux deux (S20).
- **S34** Données qui fuient par les outils : [61]
  - Enregistrement de sessions (Hotjar, Microsoft Clarity…) : tous les champs de saisie masqués, et enregistrement coupé sur les pages de connexion, de paiement et de compte. Ces outils ont déjà envoyé des mots de passe et des numéros de carte à des tiers (étude de Princeton, 2017).
  - Suivi d'erreurs et logs (S10) : mots de passe, jetons, cookies et en-têtes `Authorization` filtrés avant l'envoi.
  - Jeton, code ou email jamais dans une URL : il finit dans les logs, l'historique du navigateur et l'en-tête `Referer`. Seule exception, le lien à usage unique reçu par email (S19).
  - Données très sensibles (santé, pièce d'identité, IBAN) : chiffrées champ par champ dans la base, ou mieux, pas stockées du tout.
  - Liens signés vers des fichiers privés : valables quelques minutes, pas des jours.
  - Nom ou texte d'un utilisateur repris dans un email automatique : échappé. Sinon un nom comme `<a href="…">Cliquez ici</a>` devient un lien de phishing envoyé depuis ton domaine. PDF générés depuis du HTML (Puppeteer, wkhtmltopdf) : texte utilisateur échappé, accès au réseau et aux fichiers locaux coupé.
- **S35** Accès des humains : [61]
  - Chaque personne a son propre compte, jamais de mot de passe partagé. Mots de passe rangés dans un gestionnaire (Bitwarden, 1Password).
  - Fin de mission d'un freelance, d'un stagiaire ou d'un client : ses accès retirés le jour même, partout (hébergeur, GitHub, CMS, base de données, DNS, outils d'emailing).
  - Intégrations (Zapier, Make, n8n) et clés d'API : droits minimum, une clé par usage, supprimées dès qu'elles ne servent plus.
- **S36** Surveillance et plan en cas de piratage : [61]
  - Site vérifié dans Google Search Console, avec les alertes « Problèmes de sécurité » activées : site piraté, pages de spam ajoutées, phishing hébergé. Alerte avant l'expiration du certificat et du domaine (Uptime Kuma sait le faire, S10).
  - Fichier `/.well-known/security.txt` (norme RFC 9116) avec un email de contact et une date d'expiration : un chercheur qui trouve une faille te prévient au lieu de la revendre.
  - Plan écrit avant d'en avoir besoin :
    1. Couper : mode lecture seule, sessions déconnectées (S5).
    2. Régénérer toutes les clés et tous les mots de passe.
    3. Trouver la faille dans le journal (S25) et la corriger.
    4. Restaurer une sauvegarde saine (S20).
    5. Si des données personnelles ont fuité : déclaration à la CNIL sous 72 heures (RGPD, article 33), et prévenir les personnes concernées si le risque pour elles est élevé (article 34).
- **S37** Anti-spam de requêtes : personne ne doit pouvoir bombarder le site, ni le faire tomber, ni te faire payer. Trois couches : [62]
  - **Devant le site** (le CDN bloque avant que la requête arrive au serveur) :
    - Cloudflare gratuit : 1 règle de limite de requêtes, à mettre sur ce qui coûte (connexion, formulaires, `/api/`). Plus Bot Fight Mode, et le mode « Under Attack » pendant une attaque (S21).
    - Vercel : 1 règle de limite de requêtes sur le plan gratuit (Hobby), 3 règles de pare-feu au total. Plus Attack Challenge Mode pendant une attaque.
    - Ton propre serveur : `limit_req` dans nginx, et fail2ban qui bannit les IP qui insistent (S33).
    - Pages publiques mises en cache par le CDN : une page servie depuis le cache ne touche ni le serveur ni la base.
  - **Dans le code** (le CDN ne connaît ni les comptes ni les emails) :
    - Limite par IP **et** par compte, et par adresse email ou numéro pour tout ce qui envoie un message. L'IP est lue comme dans S23 (`trust proxy`).
    - Compteurs rangés dans un stockage partagé : Redis ou Upstash (`@upstash/ratelimit`), ou la base. Jamais en mémoire sur Vercel, Netlify ou toute autre plateforme serverless : chaque instance a son propre compteur, donc la limite ne marche pas.
    - Librairies : `@upstash/ratelimit` (serverless), `express-rate-limit` avec un store Redis (Node), `slowapi` (FastAPI), `throttle` (Laravel). Supabase Auth a ses propres limites, à régler dans le tableau de bord.
    - Au-delà de la limite : réponse `429 Too Many Requests` avec un en-tête `Retry-After`, et un message clair pour le vrai visiteur (« Trop d'essais, réessaie dans 10 minutes »).
  - **Valeurs de départ**, à ajuster selon le trafic réel :

    | Action | Limite |
    |---|---|
    | Connexion | 5 essais / 15 min par compte, 20 / 15 min par IP (S1) |
    | Inscription, mot de passe oublié, envoi d'un code | 3 / heure par email ou numéro, 10 / heure par IP (S31) |
    | Formulaire de contact | 5 / heure par IP, plus honeypot ou Turnstile (S14) |
    | Recherche | 30 / minute par IP |
    | API en lecture | 60 / minute par IP, 120 / minute par compte connecté |
    | Outil qui coûte (IA, génération, analyse) | quota par compte et par jour, plus un plafond global par jour (S15) |

  - Requêtes lourdes : délai max, taille max, pagination plafonnée (S23). Tâche longue (export, génération) envoyée dans une file d'attente, une seule à la fois par compte.
  - Turnstile affiché seulement après quelques essais ratés, pour ne pas gêner les vrais visiteurs.
  - Alerte quand le trafic ou les erreurs 429 explosent (S10, S36), et plafond de dépenses sur chaque service (S15).
  - Test sur ton propre site, jamais sur celui d'un autre : envoyer 30 requêtes d'affilée sur le formulaire ou la connexion (`for i in $(seq 30); do curl -s -o /dev/null -w "%{http_code} " -X POST https://ton-site/api/contact; done`). Les dernières doivent répondre `429`.

## Légal (France)

- **L1** La politique de confidentialité liste les données collectées, l'usage de l'IA et chaque tiers qui reçoit des données. [3]
- **L2** Aucun faux témoignage. [3]
- **L3** Résilier en 3 clics maximum, pas plus d'étapes que pour s'inscrire. [3]
- **L4** Rappel envoyé avant qu'un essai gratuit devienne payant. [3]
- **L5** Chatbot IA : réponse prévue face à un utilisateur en détresse (renvoi vers une aide humaine). [3]
- **L6** Statistiques de visite sans cookies (Umami), donc pas de bannière à afficher. [5] Si on ajoute un outil qui pose des cookies (Microsoft Clarity, Google Analytics, pixel Meta), bannière obligatoire avec « Refuser » aussi visible qu'« Accepter » (règle CNIL), et l'outil ne se charge qu'après accord. [22][23] Pareil pour les intégrations (vidéo YouTube, Google Maps, Calendly, fil Instagram) : un aperçu cliquable (« Charger la vidéo ») qui ne charge le service qu'au clic. Le domaine `youtube-nocookie.com` seul ne suffit pas toujours. [43]
- **L7** Pages obligatoires, en lien dans le pied de page : mentions légales (tout site pro, loi LCEN), politique de confidentialité (L1), CGV si on vend en ligne, CGU si les utilisateurs ont un compte. [22] Vente en ligne à des particuliers : les CGV donnent le droit de rétractation de 14 jours et les conditions de remboursement, affichés avant le paiement. [43]
- **L8** Formulaires : seulement les champs utiles (D2). Sous chaque formulaire, une ligne qui dit à quoi servent les données et combien de temps on les garde, avec un lien vers la politique de confidentialité. Newsletter ou prospection : une case à part, jamais cochée d'avance. [43]
- **L9** Images, vidéos, polices et textes : seulement ce qu'on a le droit d'utiliser (photos du client, banque d'images avec licence, licence libre avec le crédit demandé). Jamais une image prise sur Google. Garder la preuve de licence. [43]
- **L10** Aucun piège (pratique commerciale trompeuse) : prix total affiché dès le début, sans frais ajoutés à la dernière étape. Pas de case cochée d'avance, pas de faux compte à rebours ni de faux « plus que 2 en stock », pas de promesse qu'on ne peut pas prouver (L2). Refuser ou se désinscrire est aussi simple qu'accepter (L3). [58]
- **L11** Données des utilisateurs : un lien de désinscription dans chaque email marketing, qui marche en un clic. Un bouton pour supprimer son compte et ses données (RGPD). Moins de 15 ans en France : accord d'un parent pour les données traitées sur la base du consentement. [58]
- Site visant un autre pays que la France : vérifier ses lois, ces règles sont françaises. [43]

## SEO

- **R1** Site inscrit sur Google Search Console et Bing Webmaster Tools, avec une fiche Google Business Profile qui pointe vers le site. [4][23]
- **R2** Une page = une recherche précise visée. Titre et méta-titre contiennent le mot-clé, et si pertinent un chiffre, une date ou un lieu. [4] Une page par service, titre au format « service + zone » (« Débouchage canalisation Lyon 3e »), et une méta-description propre à chaque page. [22][23]
- **R3** Chaque image a un texte alternatif (alt) avec un mot-clé. [4]
- **R4** Les pages longues ont un sommaire avec des mots-clés dans les sous-titres. [4]
- **R5** Les liens internes sont posés sur des mots-clés, jamais sur « cliquez ici ». [4]
- **R6** Données structurées schema.org (produit, avis, article, événement…). [4]
- **R7** Backlinks presse : répondre 2 à 3 fois par semaine aux demandes de journalistes sur PressValue ou Castiz, en 2-3 phrases avec un angle clair. Suivre les nouveaux liens dans Search Console. [12]
- **R8** Visibilité dans les IA : le site ne pèse que la moitié de ce que l'IA sait d'une entreprise. Remplir aussi les profils hors site (liste des 20 dans sources.md [13]). La plupart des entreprises n'en remplissent que 2 ou 3. [13][23]
- **R9** `sitemap.xml` généré et envoyé dans Search Console. `robots.txt` présent, qui ne bloque ni tout le site (`Disallow: /` oublié après la préprod) ni, par erreur, les robots IA (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended). [22][23]
- **R10** Image de partage (`og:image`, 1200 × 630) pour les réseaux sociaux, et un favicon (affiché aussi dans les résultats Google sur mobile). [22]

## Qualité technique

- **T1** Vitesse : images compressées (WebP ou AVIF, à la taille affichée, `loading="lazy"` sous le premier écran), test PageSpeed Insights en mobile avant livraison. [22][23]
- **T2** Responsive vérifié sur un écran de téléphone (375 px de large). [22]
- **T3** Contraste du texte suffisant : au moins 4,5:1 pour le texte normal (WCAG AA). [22]
- **T4** Page 404 personnalisée avec un lien vers l'accueil et vers le formulaire. Aucun lien cassé avant livraison. [22] Une adresse inconnue renvoie un vrai code 404, pas une redirection vers l'accueil : l'IA l'oublie souvent si on ne le demande pas, et ça brouille le référencement. [45]
- **T5** Vitesse perçue, surtout pour une app ou un SaaS : [30]
  - Toute action montre une réponse en moins de 400 ms (seuil de Doherty), sinon on a l'impression que ça rame. [31]
  - Attente : un skeleton (forme grise de ce qui arrive) au lieu d'un spinner. Aucun spinner si le chargement dure moins de 300 ms environ. Dire ce qui se passe vraiment (« Envoi de tes 3 photos… ») au lieu de « Chargement… ».
  - Prendre de l'avance : optimistic update (l'interface réagit avant la réponse du serveur, et revient en arrière avec un message si ça échoue). Upload lancé dès que le fichier est choisi, avant le clic sur « Publier » (et effacé du stockage s'il n'est jamais publié, S9). Page ou contenu suivant préchargé (Speculation Rules, ou `<link rel="prefetch">`). Recherche lancée pendant la frappe, avec environ 250 ms d'attente entre deux requêtes.
  - Animations d'interface courtes (150 à 300 ms). Barre de progression qui accélère à la fin (D6).
- **T6** Accessibilité, obligatoire pour beaucoup de sites marchands depuis le 28 juin 2025 (directive européenne sur l'accessibilité, sauf micro-entreprises : vérifier pour chaque client). Tout se fait au clavier (Tab, Entrée, Échap), avec un contour de focus visible. Chaque champ a un libellé, chaque bouton dit ce qu'il fait (D12), chaque image a son alt (R3), le contraste passe (T3). [43]
- **T7** Robustesse, ce que l'IA oublie de prévoir : [64][66]
  - Un état pour chaque écran : chargement (squelette, jamais un écran blanc), vide (un message et une action, D18), erreur (ce qui s'est passé et un bouton « Réessayer », jamais une roue qui tourne à l'infini).
  - Bouton d'envoi désactivé pendant la requête, avec un libellé qui change (« Envoi… »), pour qu'un double clic n'envoie pas deux fois ni ne paie deux fois (S20).
  - Champs dans une vraie balise `<form>` : Entrée envoie le formulaire. Vérification à la sortie du champ ou à l'envoi, pas à chaque lettre. Une fois qu'un champ a affiché une erreur, il se revérifie pendant la frappe.
  - API externe qui ne répond pas : délai max, puis message clair. Les notifications (toasts) mettent leur minuteur en pause au survol et quand l'onglet est caché.
  - Ne charger que les données affichées, pagination sur les longues listes, index sur les colonnes recherchées ou triées. Les données qui ne changent pas sont mises en cache.
  - Images envoyées compressées et poids limité (S23). Chaque image a ses dimensions ou un `aspect-ratio`, pour que la page ne saute pas au chargement.
  - Mode sombre choisi par un petit script dans le `<head>`, avant l'affichage : la page ne flashe jamais dans le mauvais thème.
  - Ancres sous un menu collant : `scroll-margin-top` de la hauteur du menu, pour que le titre ne finisse pas caché dessous.
  - Avant la mise en ligne : test avec beaucoup de visiteurs en même temps (k6, ou le test de S37), et essai de restauration de la sauvegarde (S20).
- **T8** Tous navigateurs, poids et vitesse réelle : [76]
  - Testé sur Safari iPhone, Chrome Android, Firefox et Chrome ordinateur, pas seulement dans le navigateur du développeur. Safari est celui qui casse le plus souvent (dates, `position: sticky`, vidéos en lecture auto). Une propriété CSS récente (D11, D16) a toujours un rendu correct sans elle, avec `@supports`.
  - JavaScript léger : aucune librairie pour ce que le navigateur sait déjà faire, un composant lourd (carte, éditeur, graphique) chargé seulement quand on en a besoin (`import()` dynamique), poids vérifié au build (moins de 200 Ko de JS compressé sur la page d'accueil pour un site vitrine).
  - Vitesse suivie après la mise en ligne, pas seulement le jour de la livraison (T1) : rapport « Signaux Web essentiels » de la Search Console (S36), ou Vercel Speed Insights. Objectifs : LCP sous 2,5 s, INP sous 200 ms, CLS sous 0,1.
- **T9** Livrer sans casser, pour une app, un SaaS ou un site avec code serveur (sans objet pour un site statique, sauf le retour arrière) : [76]
  - Tests sur ce qui coûte cher s'il casse : tests unitaires du calcul de prix, des droits d'accès (S16) et des règles métier (Vitest). Tests de bout en bout (Playwright) des parcours clés : inscription, connexion, paiement avec les clés de test de Stripe, suppression de compte (L11). Pas besoin de tout tester : ces parcours-là d'abord.
  - Chaque envoi sur GitHub lance automatiquement (GitHub Actions) : vérification du code (lint, types), tests, build. On ne met en ligne que si tout passe (S26 pour sécuriser ces actions).
  - Préproduction : une copie du site avec sa propre base et les clés de test, où l'on vérifie avant la vraie mise en ligne (les « previews » de Vercel ou Netlify suffisent). Jamais de test sur la vraie base. Protégée par mot de passe (S20).
  - Retour arrière en 1 clic : savoir revenir à la version d'avant (Vercel « Instant Rollback », Netlify « Publish deploy » sur un ancien déploiement, ou le tag Git précédent sur un VPS). Une migration de base qui supprime une colonne se fait en deux fois : d'abord le code qui ne l'utilise plus, puis la suppression, pour qu'un retour arrière ne casse pas.
- **T10** Code que l'IA laisse traîner, à vérifier avant de livrer une app ou un SaaS : [78]
  - Pas de requête à la base dans une boucle (une requête par ligne d'une liste de 100 = 100 requêtes) : une seule requête avec jointure ou `in (...)`.
  - Base modifiée seulement par des fichiers de migration commités, jamais à la main dans le tableau de bord de production. Types de la base régénérés après chaque changement (`supabase gen types`), pas de `any` pour faire taire les erreurs.
  - Next.js : `"use client"` seulement sur les composants qui en ont besoin (clic, état), pas en haut de chaque fichier, sinon tout le code part dans le navigateur. Un fichier de 800 lignes est découpé en composants.
  - Aucun `catch` qui se contente d'un `console.log` : l'erreur part dans le suivi d'erreurs (S10) et l'utilisateur voit un message (T7).
  - Abonnements temps réel (Supabase Realtime, WebSocket) fermés quand on quitte la page, sinon les connexions s'accumulent et se paient.
  - Aucun `TODO` laissé par l'IA : `grep -rn TODO` avant la mise en ligne, et chacun est fait ou supprimé.

## Travailler avec l'IA

Ces règles concernent la façon de construire, pas le site livré : elles ne vont pas dans le tableau de fin de site.

- **W1** Modern Web Guidance (Google Chrome) installé dans l'agent de code, pour du HTML/CSS/JS moderne au lieu de pratiques de 2019. Installé dans Claude Code le 2026-12-07 (plugin `modern-web-guidance@googlechrome`, portée utilisateur) : s'en servir pour tout site. Vieux code : `npx modern-web-guidance@latest legacy-scan`. [14]
- **W2** Demander un style par son nom exact : rébus (texte avec des images dans la ligne), glassmorphism, typographie modulaire. [8] Tendances 2026 et où les utiliser : liquid glass (flou, bords lumineux, profondeur) pour cartes, barre de navigation, boutons ; bento grid (blocs de tailles différentes) pour landing page et sections d'avantages ; giant type (texte géant) pour le haut de page ; soft 3D (objets 3D doux, comme gonflés) pour icônes et visuels produit. Une ou deux par site, pas les quatre. [21] Le verre sur 1 ou 2 éléments, pas partout (voir D9). [25] Pareil pour les animations : leurs noms sont dans D16. [27] Vrai liquid glass (le verre déforme ce qu'il y a derrière, pas un simple flou) sur un site React 19 + Tailwind v4 : composants Liquid Glass UI (liquidglass.onemorethink.dev, gratuits, licence MIT), installés avec leur commande shadcn, fichiers copiés sans les modifier. Donner à Claude leur `llms.txt`. Sur un autre site, le thème glass de `/redesign` fait l'effet en CSS. [36] Autres noms de styles à demander tels quels : claymorphism, neo-brutalism, scrapbook, Y2K, pixel art, synthwave, neumorphism, editorial, swiss design, néo-suisse (grand titre sans-serif, grille, photo noir et blanc, une couleur forte, dégradé granuleux), japonais-suisse, botanique, space age, maximalism, wabi-sabi. Textures : grain de film, papier, verre cannelé, demi-teinte (halftone), dithering, dégradé thermique, lignes de niveau, grille de plan. Le grain sur un dégradé enlève aussi les bandes visibles. [64][68]
- **W3** Ne pas envoyer de PDF à Claude (lu page par page en images, environ 3 000 tokens par page). Le convertir d'abord en Markdown : Google Drive → Ouvrir avec Google Docs → Télécharger en `.md`. [15]
- **W4** Avant de demander un design à Claude, lui montrer 2 ou 3 références trouvées sur : Land-book (land-book.com) et Landdding (landdding.com) pour les landing pages, Recent Design (recent.design, ex-Godly) pour une galerie large, 60fps (60fps.design) pour les animations d'apps mobiles, Font in Logo (fontinlogo.com) pour retrouver la police d'un logo connu. Motionsites (motionsites.ai) : 800+ prompts de sites animés à copier dans Claude. [26] Details (details.so) : 3 700+ sites primés découpés par section, pour étudier une interaction puis la refaire à sa façon. Il a un serveur MCP pour Claude. Palettes tirées de vrais sites avec leurs codes hex : maxibestof.one, à choisir avant de construire, pas après (D21). [74] Méthode pour un écran qui fait « IA » : 1. lui montrer une référence, 2. choisir soi-même les polices et les couleurs (demander quelques variantes, puis mélanger), 3. corriger dans l'ordre : hiérarchie (une seule chose la plus grosse), contexte (un fond qui parle du produit), détails (arrondis concentriques, ombres teintées), mouvement, puis un détail qui fait plaisir. Ne pas s'arrêter quand ça marche. [64]
- **W5** Outils à brancher sur Claude Code pour le design, 1 ou 2 à la fois, jamais tous d'un coup (chaque installation est un téléchargement : demander avant). Déjà là : Impeccable (vocabulaire et critique de design) et unslop, utilisés par `/redesign`. Les autres : [39]
  - Taste Skill (github.com/Leonxlnx/taste-skill) : choisit une direction artistique, cherche de vraies images de référence, vérifie la page dans un navigateur. Recoupe unslop et Impeccable : n'en faire tourner qu'un sur une même page.
  - GSAP Skills (github.com/greensock/gsap-skills, officiels) : animations au scroll et enchaînements, quand le CSS natif ne suffit pas (D11). Jamais ScrollSmoother : le smooth scrolling en JavaScript est exclu par D16.
  - Librairies d'animation, quand le CSS natif et GSAP ne suffisent pas, une seule par site : [72]
    - Motion (github.com/motiondivision/motion, ex-Framer Motion, 37 K étoiles) pour React. anime.js (github.com/juliangarnier/anime, 76 K étoiles) pour un site sans framework. Les deux sont MIT et mis à jour chaque semaine.
    - Lottie pour jouer une animation faite par un designer dans After Effects : avec le lecteur dotLottie de LottieFiles (github.com/LottieFiles/dotlottie-web, MIT, actif), car lottie-web d'Airbnb n'a plus bougé depuis septembre 2025. Prévoir une image fixe sous `prefers-reduced-motion`.
    - Konva (MIT, 15 K étoiles) ou two.js (MIT, 9 K étoiles) pour dessiner et animer dans un canvas (éditeur, schéma interactif).
    - Vidéos de présentation (promo, démo produit), pas pour le site lui-même : Remotion et ses skills officiels (github.com/remotion-dev/skills, `npx remotion skills add`). Remotion est gratuit pour un indépendant ou une entreprise de 3 salariés au plus, payant au-delà : vérifier pour chaque client. Manim (Python, MIT) pour les explications mathématiques. Blender pour la 3D (serveur MCP Blender déjà branché). Motion Canvas ralentit : dernière version en décembre 2024.
    - À éviter : TweenJS (CreateJS, aucune activité depuis décembre 2023) et gifenc (rien depuis 2024).
  - Composants d'interaction prêts : Osmo Supply (osmo.supply : menus géants, transitions de page et de section, en code, Figma et Webflow, faits par une équipe primée), Annnimate (annnimate.com : 180+ composants GSAP, aperçu en direct, code à copier), Smooothy (smooothy.federic.ooo : carrousels fluides, easing, boucle infinie et parallaxe réglables, marche aussi dans Webflow). Une ou deux interactions par site au plus (D16), et coupées sous `prefers-reduced-motion`. [74]
  - transitions.dev : 43+ transitions prêtes (fenêtres, menus, chiffres qui défilent, coches), une partie payante. Respecter D16 et D19.
  - designlang (github.com/Manavarya09/design-extract) : lit les couleurs, polices et espacements d'un site à partir de son adresse. Pour s'inspirer (W4), jamais pour copier l'identité d'une marque.
  - MotionSites Web Builder (github.com/Motionsites-AI/claude-skill, 3,7 K étoiles, plugin Claude Code) : part d'un des 16 designs gratuits de motionsites.ai, le refait aux couleurs et avec les textes du client, puis fait une capture et corrige. 76 vidéos de fond gratuites. Le code du skill est MIT, les designs et les vidéos sont utilisables pour des sites clients mais pas revendables. C'est aussi une vitrine de leur offre payante (500+ designs, serveur MCP). Recoupe unslop, Impeccable et Taste Skill : un seul sur une même page. Ses valeurs chiffrées sont reprises dans D31. Installé le 17/12/2026 (plugin `motionsites-web-builder@motionsites`, portée utilisateur). Il se déclenche tout seul dès qu'on demande un site ou une refonte : pendant `/redesign`, ne pas le lancer en plus, sauf avec `/redesign motionsite <contexte>`, qui part d'un design MotionSites pour le look et garde tout le reste de `/redesign` (sécurité, légal, SEO, toutes les pages). [80]
  - Playwright CLI (Microsoft) : Claude ouvre le site, clique et fait des captures. Inutile ici, le navigateur intégré le fait déjà.
  - Skills utiles pour un site, à installer seulement si `/redesign` ne couvre pas déjà le besoin : [75]
    - Web Design Guidelines de Vercel (github.com/vercel-labs/agent-skills, dossier `web-design-guidelines`, 36 K étoiles) : relit une page et liste ce qui fait amateur. Recoupe Impeccable : un seul des deux sur une même page.
    - Marketing Skills (github.com/coreyhaines31/marketingskills, MIT, 67 K étoiles) : `seo-audit` (Google), `ai-seo` (être cité par ChatGPT, Perplexity), `pricing` (fixer ses prix, voir D20), `cro` (taux de conversion), `schema` (données structurées). Installer seulement le skill dont on a besoin, pas le dépôt entier (plus de 50 skills).
    - Déjà là sous un autre nom : Grill Me = `grilling` (Matt Pocock), Caveman = ponytail, Agent Browser = navigateur intégré, Hallmark = unslop et Impeccable.
- **W6** Audit de sécurité avant chaque mise en ligne d'une app, d'un SaaS ou d'un site avec code serveur : [46][47][48][52]
  - `/security-review` (commande intégrée à Claude Code) sur les changements en cours : secrets dans le code, injections, authentification mal faite. `/code-review` pour les bugs.
  - Audit complet avec le skill security-audit de Cloudflare (github.com/cloudflare/security-audit-skill, MIT, déjà installé) : demander « Fais un audit de sécurité complet de ce projet ». Il cartographie l'app, cherche les failles (connexion, base, API, injection de prompt si l'app utilise l'IA), puis un autre agent essaie de prouver que chaque faille est fausse, pour écarter les fausses alertes.
  - Boutique en ligne, prompt à coller dans Claude Code avant la mise en ligne : « Vérifie ce code de boutique sur ces points : pages admin accessibles sans être admin, commande ou facture d'un autre client lisible en changeant le numéro dans l'adresse, clé secrète dans le code envoyé au navigateur, prix, remise ou frais de port pris dans la requête du navigateur, quantité négative ou nulle acceptée, commande validée sans confirmation du prestataire de paiement, codes promo cumulables ou réutilisables sans limite, rôle admin accepté à l'inscription, connexion sans limite d'essais, chatbot qui obéit à « ignore tes consignes », script accepté dans un champ client (adresse, nom), fichier `.env` accessible en ligne. Pour chaque point : où il est dans le code, et la correction. » [77]
  - App ou SaaS : vérifier aussi les défauts de code de T10. [78]
  - Corriger les failles confirmées une par une, puis relancer l'audit.
  - Seulement sur ses propres projets, ou avec l'accord écrit du client : attaquer le site de quelqu'un d'autre est un délit.
- **W7** Agent IA de code (Claude Code, Cursor) : [61]
  - Jamais de clé de production ni d'accès à la base de production donnés à l'agent. Il travaille sur une base de développement remplie de fausses données.
  - `.env` interdit en lecture à l'agent (Claude Code : `Read(./.env)` dans `permissions.deny` du fichier settings).
  - Serveurs MCP et skills installés seulement depuis des sources connues, et lus avant : un skill, un README ou une page web peut contenir des instructions cachées pour l'agent.
  - Commandes qui suppriment, poussent ou migrent : lues avant de les accepter.

## Business (clients)

- **B1** Fin d'année : envoyer à chaque client un récap façon Spotify Wrapped (meilleur résultat, nombre d'interventions, chiffre généré, plus grosse progression). [16]
- **B2** Argument de vente d'un site : il convertit la demande qui existe déjà. Un client recommandé par bouche-à-oreille vérifie sur Google avant d'appeler. [17]
- **B3** Argument de vente : à service égal, un site soigné fait paraître l'entreprise compétente, un site moche la fait paraître douteuse. [25] Limite : le beau ne sauve pas un parcours mal pensé. [28]

## Ajouter de nouveaux TikToks

1. Depuis un dossier de travail (pas ce dossier) : `uv run "<dossier du skill redesign>/regles/tiktok.py" URL1 URL2 ...` (le chemin du skill redesign s'affiche en haut quand il se charge). Sortie : `./tiktoks/<id>/` avec info.txt, transcript.txt et frame_1..6.jpg.
2. Lis info.txt et transcript.txt, puis regarde les images. Corrige les mots mal transcrits (noms d'outils surtout).
3. Si l'URL contient `/photo/` (diaporama), yt-dlp échoue. Ouvre la page dans le navigateur intégré, récupère les `img` uniques avec naturalWidth > 400, télécharge-les avec curl. Titre, légende et compteurs (likes, favoris, partages) : `get_page_text` du navigateur. Le sélecteur `[data-e2e="browse-video-desc"]` ne marche pas toujours.
4. Si un téléchargement s'arrête en cours (« bytes read, more expected »), relance la même URL.
5. Ajoute les nouvelles règles ci-dessus (numéro suivant dans la bonne catégorie, ou une nouvelle catégorie), puis le détail de la vidéo dans sources.md, avec le numéro de source suivant. Modifie la copie git du dépôt SCredesign (`~/.claude/plugins/marketplaces/scredesign/skills/redesign/regles/`), jamais celle du cache (`~/.claude/plugins/cache/…`), écrasée à chaque mise à jour.
6. Commit dans ce dépôt. Push seulement avec l'accord de l'utilisateur, puis monte la version (patch) dans `.claude-plugin/plugin.json` et `.claude-plugin/marketplace.json` et lance `claude plugin update redesign@scredesign`.

Le script tourne sous Python 3.12 via uv (le Python 3.15 du système n'a pas onnxruntime) et épingle `av<18` (av 19 casse faster-whisper 1.2.1).
