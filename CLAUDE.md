# duale-cv — Instructions Claude Code

Site CV de Robin Dualé. Statique HTML/CSS/JS pur, bilingue FR/EN, déployé sur GitHub Pages.
Production : https://cv-robin.duale.fr

## Stack & structure

```
/fr/                         → pages françaises
/en/                         → pages anglaises
/fr/perspectives/            → index + articles FR
/en/perspectives/            → index + articles EN
/assets/css/main.css         → feuille de style unique
/assets/js/main.js           → JS unique
/assets/js/persp-nav.js      → navigation dynamique (À lire aussi, prev/next) — lit perspectives.json
/assets/js/persp-teaser.js   → bloc "derniers articles" dynamique — lit perspectives.json, injecte les 3 derniers articles publiés dans <div id="persp-teaser">
/assets/perspectives.json    → source de vérité articles (titre, sous-titre, slug, date, image, excerpt)
/articles-publies.md         → journal éditorial de tous les articles
/admin/index.html            → panel admin (édition FR uniquement + commit GitHub via token)
/update_home_persp.py        → script Python : regénère les 3 cartes home FR + EN depuis perspectives.json
/new_article.py              → script Python : crée l'article FR en draft (noindex, hors sitemap)
/publish_article.py          → script Python : publie le draft (retire noindex, met à jour tous les fichiers)
/article_input.example.json  → modèle de fichier d'input pour new_article.py et publish_article.py
/sitemap.xml                 → sitemap SEO
/robots.txt                  → directives crawlers + autorisations bots IA (GPTBot, ClaudeBot…)
/indexnow-ping.sh            → script bash : notifie Bing + Yandex de toutes les pages du site
/llms.txt                    → contexte GEO anglais (pour LLMs)
/llms-fr.txt                 → contexte GEO français (pour LLMs)
```

## Règles absolues

- **Mise à jour de CLAUDE.md en continu** — ce fichier est la mémoire opérationnelle du projet, il doit grandir à chaque session. L'enrichir dès qu'une information utile émerge : nouvelle convention établie, bug corrigé, règle SEO/GEO découverte, workflow clarifié, comportement inattendu résolu. Ne pas attendre la fin de session — mettre à jour au moment où l'information est fraîche, puis commiter avec les autres changements de la session.
- **Toujours modifier FR et EN en parallèle** — le FR est la source, l'EN est traduit fidèlement
- **Jamais de `git push` sans confirmation** de Robin
- **Commits en anglais**, co-signés : `Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>`
- **Interdit** : le caractère `—` (tiret cadratin) dans tout contenu créé
- **Noms de fichiers assets** : toujours en minuscules, tirets uniquement — jamais d'espaces, underscores ou majuscules (ex : `illus-mon-image.jpg`, pas `Mon Image.jpg` ni `mon_image.jpg`). Un espace dans un nom de fichier casse l'URL et provoque des images brisées en production.
- **Python** : `python` (pas `python3`) — Windows
- **Ne jamais modifier** les pages parcours/track-record depuis le contenu éditorial
- **SEO/GEO : après chaque modification ou création, vérifier systématiquement la checklist ci-dessous et signaler tout point manquant avant le commit**

## Données privées et mémoire entre sessions

Le repo GitHub est **public** — ne jamais y mettre d'informations sensibles ou personnelles.

- **`CLAUDE.md`** (repo public) : toutes les règles projet, workflows, conventions. C'est ici que vont les préférences et décisions qui émergent en conversation, si elles ne sont pas sensibles.
- **Données personnelles ou privées** (ex : email, identité) : jamais dans ce repo public, ni dans la mémoire de Claude Code, coupée depuis le 2026-12-09. Elles vivent dans le second cerveau de Robin, note `00_Dashboard/Profil Robin.md`.
- **Règle** : rien ne s'écrit dans `memory/`. Si quelque chose mérite d'être retenu entre sessions et n'est pas sensible, l'ajouter dans `CLAUDE.md`.

## Serveur de prévisualisation local

Le serveur local est géré par Claude Code via `.claude/launch.json` :

```json
{ "runtimeExecutable": "npx", "runtimeArgs": ["serve", ".", "-p", "3456", "--no-clipboard"], "port": 3456 }
```

Le site est servi depuis le répertoire du **worktree actif** sur `http://localhost:3456`. Claude Code le démarre automatiquement à l'ouverture de session. Si besoin de le relancer manuellement :

```powershell
npx serve . -p 3456 --no-clipboard
```

---

## Démarrage de session — checklist

**RÈGLE ABSOLUE : aucun fichier ne doit être lu ou modifié, aucune demande technique ne doit être traitée, avant que les deux étapes ci-dessous soient complétées. Même si l'utilisateur enchaîne directement sur une tâche après /unlock-rd, s'arrêter et faire le sync d'abord.**

À faire systématiquement au début de chaque session Claude Code :

### 1. Déverrouiller les permissions shell

Lancer le skill `/unlock-rd` — il ajoute `Bash(*)` et `PowerShell(*)` dans `.claude/settings.json` du worktree, ce qui permet à Claude d'exécuter des commandes sans demander confirmation à chaque fois. Sans ce step, toutes les commandes shell nécessitent une approbation manuelle.

### 2. Synchroniser avec main — reset hard (obligatoire)

Le worktree tourne sur une branche séparée qui accumule au fil des sessions des vieux commits de résolution de conflits. Si on fait `git pull --rebase`, git rejoue ces vieux commits sur main et génère des conflits à répétition.

**Toujours utiliser `reset --hard` au lieu de `pull` — s'applique à deux cas :**

```powershell
git fetch origin
git reset --hard origin/main
```

- **Nouvelle session** : à faire avant toute modification
- **Reprise d'une ancienne conversation** : si une autre session a pushé entre-temps, faire ce reset avant de continuer — sinon le prochain push sera rejeté (non-fast-forward)

Cela aligne le worktree exactement sur main, efface les vieux commits locaux, et garantit que le prochain push est toujours un fast-forward sans conflit.

**Ne jamais utiliser** `git pull origin main` ou `git pull --rebase` dans le worktree — c'est la cause des conflits récurrents sur CLAUDE.md.

**Instruction à donner à une ancienne conversation avant de reprendre le travail :**
> "Fais `git fetch origin && git reset --hard origin/main` avant de continuer."

## Worktree — synchronisation après chaque commit

**Toutes les sessions Claude Code s'exécutent dans un worktree** (`…/.claude/worktrees/<nom>/`) sur une branche séparée. Les commits sont faits sur `main` dans le répertoire principal. Le worktree ne reçoit pas ces changements automatiquement — le serveur local (port 3456) sert depuis le worktree et n'affichera pas les modifications tant que la sync n'est pas faite.

**Après chaque commit sur `main`, exécuter systématiquement dans le worktree :**

```bash
cd "C:\Users\robin\ClaudeDevRepo\duale-cv\.claude\worktrees\<nom-worktree>"
git stash   # si CLAUDE.md a des modifications locales non commitées
git merge main --no-edit
git stash pop   # si stash effectué
```

**Vérification** : après la sync, `grep "nouveau contenu" fr/index.html` dans le worktree doit retourner un résultat.

---

## Règle critique — articles-publies.md

**A chaque publication ou modification d'article, mettre à jour `articles-publies.md` :**

- **Nouvel article** : ajouter l'entrée en tête de liste avec titre FR/EN, slugs, date, catégorie, illustration, angle éditorial
- **Modification d'un article** : mettre à jour le champ `dateModified` et noter les changements apportés

Ce fichier est le journal éditorial du site. Il doit toujours refléter l'état réel des articles publiés.

---

## Convention titre à deux niveaux (H1 + cartes)

Chaque article utilise un titre en deux niveaux visuels :

- **Niveau 1 (noir)** : titre principal — `title_fr` / `title_en` dans `perspectives.json`
- **Niveau 2 (or italique)** : sous-titre/accroche — `subtitle_fr` / `subtitle_en` dans `perspectives.json`

### Dans le H1 de l'article HTML

```html
<h1 class="page-title">Titre principal,<br><em>sous-titre accroche.</em></h1>
```

### Dans `perspectives.json`

```json
{
  "title_fr": "Titre principal,",
  "subtitle_fr": "sous-titre accroche.",
  "title_en": "Main title:",
  "subtitle_en": "hook subtitle."
}
```

- `subtitle_fr` / `subtitle_en` peuvent être vides (`""`) si l'article n'a pas de sous-titre
- `persp-nav.js` et `update_home_persp.py` génèrent automatiquement le rendu deux niveaux dans les cartes
- Dans la sidebar (article précédent/suivant), seul le titre principal est affiché

### Ordre des entrées dans `perspectives.json` — règle critique

`persp-nav.js` construit la grille en itérant le tableau **en sens inverse** (du dernier au premier).  
**Conséquence : les entrées doivent toujours être dans l'ordre chronologique — du plus ancien (index 0) au plus récent (dernier index).**  
Le dernier article du JSON est affiché en première position dans la grille.  
Si un article est ajouté ou si une date est modifiée, vérifier que l'ordre chronologique est respecté dans le tableau.

**Article épinglé (`"pinned": true`), depuis le 2026-12-10, décision de Robin** : une entrée portant `"pinned": true` passe en tête, quelle que soit sa date, sur les cartes de l'accueil (`update_home_persp.py`), dans la grille des pages Perspectives (`persp-nav.js`) et dans le bloc « derniers articles » (`persp-teaser.js`). Les liens précédent et suivant des articles gardent l'ordre chronologique. Épinglé aujourd'hui : `haut-de-bilan-ceo-investisseur`. Pour le retirer, supprimer le champ puis relancer `python update_home_persp.py`.

---

## Modes de conversation éditoriaux — IDÉATION et RÉDACTION

Ce projet opère en deux modes distincts selon le contexte de conversation.
Les conversations IDÉATION et RÉDACTION se déroulent dans **claude.ai (projet)**,
pas dans Claude Code — Claude Code prend le relais pour les étapes de déploiement.

---

### Conversation IDÉATION

**Déclencheur** : message sans plan structuré, idée brute, demande de propositions,
ou mots-clés "nouveau sujet", "nouvelle idée", "idée d'article".

**Ce que produit une conversation IDÉATION :**

1. Proposer 3 à 5 idées d'articles (ou travailler l'idée apportée) — pour chaque idée :
   titre provisoire, angle, catégorie, complémentarité avec les articles existants
2. Une fois le sujet retenu, affiner l'angle si nécessaire
3. Valider le plan complet : H1 + sous-titre, chapô, liste des H2 avec intention par section,
   CTA envisagé, tags, longueur cible, description de l'illustration
4. [VALIDATION] — attendre avant de continuer
5. Générer le prompt de lancement formaté pour la conversation RÉDACTION

**Format du prompt de lancement :**

```
Nouvel article — [Titre H1]
Angle : [résumé en 2 phrases]
Catégorie / Tags : [ex: M&A · Intégration]
Chapô envisagé : [2-3 phrases]
Plan validé :
- H2 1 : [titre + intention en une phrase]
- H2 2 : [titre + intention en une phrase]
- H2 3 : [titre + intention en une phrase]
Longueur cible : [X min de lecture / ~X mots]
CTA contextuel : [titre envisagé]
Illustration : [description pour commande DALL-E]
Lance la rédaction en français en respectant la charte éditoriale du projet.
```

---

### Conversation RÉDACTION

**Déclencheur** : message contenant un plan structuré validé (H1, H2, angle, chapô)
— généralement le prompt de lancement produit en IDÉATION.

**Workflow en 10 étapes — jalons de validation aux étapes 1 à 5 :**

| # | Étape | Validation requise |
|---|-------|--------------------|
| 1 | Rédiger l'article complet en français | [VALIDATION] |
| 2 | Produire la traduction anglaise (ton légèrement plus direct, structure identique) | [VALIDATION] |
| 3 | Générer les fichiers HTML (FR + EN) calqués sur l'article de référence | [VALIDATION] |
| 4 | Générer les prompts d'illustration DALL-E (format cible 1792x1024, redimensionné à 800x420) — réutilisables comme visuels LinkedIn. Style de référence : fond sombre, typographie or/blanc, structure visuelle en marches empilées | [VALIDATION après génération et approbation de l'image] |
| 5 | Rédiger la publication LinkedIn en français | [VALIDATION] |
| 6 | Mettre à jour `articles-publies.md` (nouvelle entrée en tête, antéchronologique) | — |
| 7 | Mettre à jour `assets/perspectives.json` (nouvelle entrée, ordre chronologique strict) | — |
| 8 | Fournir le récapitulatif des fichiers à commiter — Robin exécute le push via Claude Code | — |
| 9 | IndexNow se déclenche automatiquement via hook post-push | — |
| 10 | Rappel de mettre à jour `articles-publies.md` dans la base de connaissances du projet | — |

**Spécifications LinkedIn (étape 5) :**
- Hook fort en ouverture (1-2 phrases, ton direct, pas de question rhétorique)
- 3 à 5 paragraphes courts
- Phrases clés en gras
- 5 hashtags maximum
- Lien article en premier commentaire, pas dans le corps du post

**Note** : les étapes 6-9 sont partiellement automatisées via les scripts
`new_article.py`, `publish_article.py` et le hook IndexNow dans Claude Code.
Les étapes manuelles résiduelles sont documentées dans le workflow "Ajouter un article" ci-dessous.

---

## Workflow — nouvel article (4 étapes)

### Étape 1 — Préparer l'input et créer le draft FR

1. Copier `article_input.example.json` en `article_input.json` et remplir tous les champs
2. Placer l'illustration dans `/assets/illus-[nom].jpg` (800x420) et l'OG image en `/assets/illus-[nom]-og.png` (1200x630)
3. Lancer le script :

```powershell
python new_article.py article_input.json
```

Le script crée deux choses :
- `fr/perspectives/[slug-fr].html` avec `<meta name="robots" content="noindex">`
- Une entrée `"draft": true` dans `perspectives.json` (en dernière position, ordre chronologique)

L'entrée draft est visible dans l'admin panel (badge "Brouillon") mais filtrée partout ailleurs : grilles, home, sitemap, navigation prev/next. `persp-nav.js` exclut systématiquement les entrées `draft: true`.

4. Commit + push pour déployer le draft en ligne.

### Étape 2 — Retravaille depuis l'admin

Robin édite le contenu FR via `/admin/index.html`. L'admin commite directement sur GitHub.
Après modifications via l'admin : **faire `git pull` avant de travailler en local**.

### Étapes 3 et 4 — Publication + version EN

Utiliser le skill `/publish-article` — il orchestre tout : script de publication, création EN, audit SEO/GEO, commit, IndexNow.

---

## Contenu de body_fr dans article_input.json — règles éditoriales

Le champ `body_fr` doit contenir le HTML complet du corps article (tout ce qui est dans `<div class="article-body">`), hors bloc `.article-cta` (généré automatiquement par le script).

Structure attendue :
- `<p class="lead">` — résumé de moins de 80 mots
- `<h2>` — formulés en questions ou assertions extractibles par les LLM
- `<p class="body-text">` — paragraphes
- `<div class="article-takeaways">` — bloc Points clés obligatoire
- `<p class="body-text">` — lien interne de maillage (au moins 1)

**Markup bloc Points clés** (FR) / Key takeaways (EN) :

```html
<div class="article-takeaways">
  <div class="article-takeaways-title">Points clés</div>
  <ul class="article-takeaways-list">
    <li>Point 1.</li>
    <li>Point 2.</li>
    <li>Point 3.</li>
  </ul>
</div>
```

**FAQ Schema** — à ajouter manuellement dans le `<head>` si l'article contient des questions implicites :
```json
{"@type": "FAQPage", "mainEntity": [
  {"@type": "Question", "name": "Question ?", "acceptedAnswer": {"@type": "Answer", "text": "Réponse."}}
]}
```

---

## Workflow — modification d'un article existant

### Via l'admin panel (`/admin/index.html`)

L'admin édite uniquement le FR et commite directement sur GitHub.
Après une modif via admin : utiliser le skill `/sync-admin <slug-fr>` — il orchestre tout : pull, traduction EN, mise à jour JSON/sitemap/llms.txt, commit, IndexNow.

---

## Admin panel — fonctionnement

`/admin/index.html` — éditeur FR uniquement, accessible via token GitHub.

- **Lit** : le fichier HTML FR depuis GitHub API
- **Édite** : titre principal (noir), sous-titre/accroche (or italique), meta description, corps de l'article
- **Commite** directement sur GitHub (branch `main`)
- **Ne traduit pas** l'EN — à faire manuellement via Claude Code après

Quand Robin dit "j'ai modifié via l'admin" : faire `git pull`, comparer FR vs EN, retraduire si nécessaire.

**Si le titre ou le sous-titre a changé via l'admin :**
1. Mettre à jour `title_fr`, `subtitle_fr`, `title_en`, `subtitle_en` dans `perspectives.json`
2. Relancer `python update_home_persp.py` (les cartes home affichent le titre depuis le JSON)
3. Mettre à jour l'entrée dans `articles-publies.md` avec le nouveau titre et une note de modification

---

## Noms de fichiers EN — nav critique

Les pages EN ont des noms différents des pages FR. Utiliser **exactement** ces chemins dans le nav des articles EN :

```
/en/                        → Home
/en/about.html              → About
/en/track-record.html       → Career  ⚠️ (pas career.html)
/en/references.html         → Testimonials  ⚠️ (pas testimonials.html)
/en/perspectives/           → Perspectives
/en/contact.html            → Contact
```

---

## Barre de partage et impression (articles Perspectives)

Tous les articles `fr/perspectives/*.html` et `en/perspectives/*.html` disposent d'une barre de partage en deux emplacements :

1. **Barre compacte (icônes seules)** — entre `.article-meta` et `.article-body`
2. **Bloc "partager" étendu** — à l'intérieur de `.article-body`, juste avant `.article-cta`

### Actions disponibles

LinkedIn, X/Twitter, Facebook, WhatsApp, Email (`mailto:`), Copier le lien (Clipboard API), Imprimer (`window.print()`)

### Fonctionnement technique

- Le HTML est identique sur tous les articles (les `href` sont `#` à la source)
- `main.js` initialise les URLs au chargement depuis les balises `og:url` et `og:title` déjà présentes
- Classes JS : `js-share-linkedin`, `js-share-x`, `js-share-facebook`, `js-share-whatsapp`, `js-share-email`, `js-share-copy`, `js-share-print`
- Bouton "Copier le lien" : utilise `navigator.clipboard`, affiche un tooltip CSS via `.copied` + `data-copied="Lien copié !"` (FR) ou `"Link copied!"` (EN) pendant 2s
- CSS d'impression : `.nav`, `.page-header-cta`, `.side-col`, `.article-share`, `.article-cta`, `#cookie-banner`, `.footer` masqués via `@media print`

### Templates `new_article.py`

`new_article.py` génère automatiquement les deux barres (FR) via les constantes `SHARE_TOP_FR` et `SHARE_BOTTOM_FR` définies en tête du script.

### Articles EN (création manuelle)

Lors de la création d'un article EN (workflow `/publish-article`), inclure les deux barres EN — copier depuis n'importe quel article EN existant. Différences FR/EN :
- Label : `"Partager"` (FR) vs `"Share"` (EN)
- `aria-label` : en français vs en anglais
- `data-copied="Lien copié !"` (FR) vs `data-copied="Link copied!"` (EN)
- Titre bloc bas : `"Cet article vous a plu ? Partagez-le."` (FR) vs `"Found this useful? Share it."` (EN)

---

## Lightbox — images et carousel

Le site dispose d'un système lightbox implémenté dans `assets/js/main.js` (IIFE en bas de fichier) et `assets/css/main.css`.

**Comportement :**
- Clic sur `.article-illus-img` (image principale d'article) → ouvre la lightbox
- Clic sur le bouton zoom (loupe +) sur un `.carousel` → ouvre la lightbox sur la slide active
- Clic n'importe où sur l'overlay (image comprise) → ferme la lightbox
- Touche `Escape` → ferme la lightbox
- Vidéos : pas de lightbox — le zoom se fait dans le lecteur natif

**Classes CSS clés :**
- `.lightbox-overlay` — overlay fixe (z-index: 9000), fond semi-opaque
- `.lightbox-overlay.open` — état visible
- `.lightbox-img` — image agrandie (`width: min(96vw, 1296px)`)
- `.lightbox-close` — bouton loupe "-" en haut à droite
- `.media-zoom-btn` — bouton loupe "+" sur carousel, visible au hover
- `body.lightbox-open` — classe ajoutée au body pendant l'ouverture

**Pattern `body.lightbox-open` :** quand la lightbox est ouverte, les éléments qui chevauchent l'overlay (`.media-zoom-btn`, `.hamburger`) sont masqués via :
```css
body.lightbox-open .media-zoom-btn,
body.lightbox-open .hamburger { opacity: 0 !important; pointer-events: none; }
```

**Images articles :** la classe `.article-illus-img` doit toujours avoir `cursor: zoom-in` et `aspect-ratio: 800 / 420` (voir section mobile ci-dessous).

---

## Masquage des dates de publication, aucune date affichée depuis le 2026-12-10

**Décision de Robin du 2026-12-10 : aucune date de publication ne s'affiche sur le site**, quel que soit l'âge de l'article. Elle remplace la règle de mai 2026, qui masquait la date au-delà de 15 jours. Les dates sont **masquées visuellement**, jamais supprimées : elles restent dans le DOM, dans `perspectives.json` et dans le Schema.org `datePublished` (aucun impact SEO). Ne pas les retirer des fichiers.

**Mécanique (une seule source de vérité : `main.js`) :**
- `main.js` expose `window.isDateStale(dateStr)`, qui renvoie `true` pour toute date valide (ISO `2026-05-27` ou format EN `May 27, 2026`) et `false` si la date est vide ou invalide. Le nom est conservé pour ne pas toucher aux appelants.
- **Pages articles** : `main.js` lit le `datePublished` du JSON-LD et masque le 1er `<span>` de `.article-meta` (+ le séparateur `.article-meta-sep`) ainsi que `.sidebar-article-date`. Le temps de lecture reste affiché. Aucune modification des fichiers articles nécessaire.
- **Cartes home** (`fr/index.html`, `en/index.html`) : `update_home_persp.py` pose `data-pub-date` sur chaque `.persp-card-date`, que `hideStaleTagged` masque.
- **Grille index Perspectives** (`persp-nav.js`) et **bloc « derniers articles »** (`persp-teaser.js`) : la date est rendue avec l'attribut `hidden`.
- CSS : règle de sécurité `[hidden] { display: none !important; }` dans `main.css`.

Pour revenir à un affichage temporaire, rétablir un seuil en jours dans `isStale`.

## Pages de positionnement — noindex volontaire (depuis 2026-07-28)

**Contexte** : la mise à jour Google « June 2026 Spam Update » (24-26 juin 2026) a désindexé le site quasi entièrement (« Explorée, actuellement non indexée » sur ~43 pages, 4 restées indexées). Diagnostic : rétrogradation **algorithmique** au niveau du domaine (aucune action manuelle en GSC), amplifiée par un sous-domaine perso à faible autorité + un paquet de pages en mots-clés exacts lisibles comme un « réseau de pages SEO ».

**Décision (agressive, réversible, ciblée Google uniquement)** : les 12 pages de positionnement portent un `<meta name="googlebot" content="noindex,follow"/>` (directive **spécifique à Google**, pas le `robots` générique) et sont retirées du sitemap. Objectif : envoyer un signal fort de dé-optimisation **à Google seulement**, car c'est Google (spam update) qui a pénalisé le site. **Bing continue d'indexer normalement** (Bing ignore la directive `googlebot`), ce qui préserve le référencement Bing qui, lui, fonctionnait très bien sur ces pages. Elles restent en ligne et linkables ; seulement retirées de l'index Google.

Les 12 pages concernées :
- FR : `actionnariat-actif-transformation-croissance`, `build-up-croissance-externe`, `ceo-saas-lbo`, `ceo-transformation-croissance-b2b-saas-data`, `filiale-francaise-groupe-europeen-global`, `transformation-abonnement-saas`
- EN : `active-ownership-transformation-growth`, `build-up-external-growth`, `saas-ceo-lbo`, `transformation-growth-b2b-saas-data-ceo`, `french-subsidiary-european-global-group`, `saas-subscription-transformation`

**Règles à respecter (ne pas défaire par erreur)** :
- **Ne pas retirer** le `<meta name="googlebot" content="noindex,follow"/>` de ces pages sans décision explicite de Robin. **Ne surtout pas le remplacer par un `robots` générique** : ça désindexerait aussi Bing, qu'on veut garder.
- **Ne pas les remettre dans `sitemap.xml`** (une page noindex-Google ne doit pas être au sitemap — sinon warning GSC « URL envoyée marquée noindex »). Bing conserve ces pages via le maillage interne (`geo-list`), pas besoin du sitemap.
- Réversibilité : si le site remonte à un futur update Google, ré-indexer côté Google **à la carte** en commençant par les 2 plus stratégiques (`ceo-transformation-croissance-b2b-saas-data`, `ceo-saas-lbo`) — retirer leur meta `googlebot` ET les remettre au sitemap.
- Les metas des **pages cœur** (home, à propos, parcours, témoignages, FAQ) sont propres (phrases naturelles) — ne pas y réintroduire de listes de mots-clés.

## Images — ratios et dimensions

### Images principales d'articles (`.article-illus-img`)

```css
.article-illus-img { width: 100%; height: auto; display: block; cursor: zoom-in; aspect-ratio: 800 / 420; }
```
Sans `aspect-ratio`, le ratio est ignoré sur mobile et l'image s'affiche en hauteur incorrecte.

### Images de cartes de grille (`.persp-card-img`)

```css
.persp-card-img { width: 100%; aspect-ratio: 800 / 420; object-fit: cover; }
```
`object-fit: cover` recadre automatiquement les images dont le ratio source ne correspond pas exactement au 800:420 attendu — cela évite les cartes à hauteur variable dans la grille. Format source attendu : 800×420 px ou multiple.

---

## persp-teaser.js — intégration sur une page

Pour afficher le bloc "Mes derniers articles" / "Latest articles" en bas d'une page (avant le footer) :

1. Ajouter juste avant `<footer>` :
```html
<div id="persp-teaser"></div>
```

2. Ajouter après le `<script src="../assets/js/main.js">` :
```html
<script src="../assets/js/persp-teaser.js" defer></script>
```

Le chemin `../assets/js/` est correct pour les pages dans `/fr/*.html` ou `/en/*.html`. Pour les articles dans `/fr/perspectives/*.html`, le chemin serait `../../assets/js/persp-teaser.js` (non utilisé pour l'instant — le bloc teaser n'est pas dans les articles).

Pages actuellement équipées : `fr/a-propos.html`, `fr/parcours.html`, `fr/temoignages.html`, `en/about.html`, `en/track-record.html`, `en/references.html`.

Le script filtre automatiquement les drafts (`draft: true`) et affiche les 3 derniers articles publiés. Aucune mise à jour manuelle nécessaire lors de la publication d'un nouvel article.

---

## Convention — bouton CTA dans le page-header des articles

### Approche `position:absolute` (articles — depuis mai 2026)

Pour les **articles** (`fr/perspectives/*.html`, `en/perspectives/*.html`), le bouton CTA dans le `page-header` utilise `position:absolute` via la classe `.page-header-cta` :

```html
<div class="page-header">
  <p class="page-eyebrow">...</p>
  <h1 class="page-title">...</h1>
  <div class="page-header-cta">
    <a class="btn-outline" href="...">Libellé bouton</a>
  </div>
</div>
```

Le CSS correspondant (dans `main.css`) :
```css
.page-header { position: relative; }
.page-header-cta { position: absolute; top: 56px; right: 56px; width: 320px; display: flex; justify-content: center; }
```

**Règle critique** : ne jamais ajouter `display:flex` en inline sur `.page-header`, et ne jamais utiliser `margin-right:-56px` sur le wrapper du CTA dans les articles. Ces deux patterns causaient un débordement horizontal à viewport intermédiaire (750-1150px). L'approche `position:absolute` résout le problème.

Le `.page-header-cta` est masqué automatiquement via `@media (max-width: 1200px) { .page-header-cta { display: none !important; } }`.

### Approche inline wrapper (autres pages)

Pour les pages hors articles (À propos, Parcours, Témoignages, Perspectives index), le pattern inline avec `margin-right:-56px` reste utilisé (pas de problème responsive sur ces pages car elles n'ont pas le même layout two-col) :

```html
<div style="margin-right:-56px;width:320px;display:flex;justify-content:center;flex-shrink:0;">
  <a class="btn-outline" href="...">Libellé bouton</a>
</div>
```

---

## Navigation responsive — breakpoint hamburger

**Breakpoint hamburger : 1200px** (depuis mai 2026).

En dessous de 1200px de largeur de viewport : le menu hamburger s'affiche, les `.nav-links` se replient en dropdown, le `.page-header-cta` est masqué. Au-dessus de 1200px : navigation complète visible.

Ce breakpoint a été choisi pour éviter les conflits de layout entre la navigation complète et le `page-header` des articles sur tablettes et petits laptops. Ne pas revenir à 1024px ou 680px sans revalider le layout article.

---

## Favicon — setup compatible Bing

Bing exige un favicon correctement déclaré pour l'afficher dans les résultats de recherche. Bloc obligatoire dans `<head>` de toutes les pages :

```html
<link rel="icon" type="image/x-icon" href="/favicon.ico"/>
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png"/>
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"/>
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48.png"/>
<link rel="apple-touch-icon" sizes="48x48" href="/assets/favicon-48.png"/>
```

Fichiers présents dans le repo :
- `/favicon.ico` — ICO multi-taille (16x16 + 32x32 + 48x48) construit manuellement en binaire Python (`struct`) — Pillow seul ne produit pas un ICO multi-taille valide
- `/assets/favicon-16.png`, `/assets/favicon-32.png`, `/assets/favicon-48.png` — PNG individuels

**Lors de la création d'une nouvelle page HTML**, toujours utiliser ce bloc complet (5 lignes).

---

## Sitemap — ne jamais inclure la racine `/`

La racine `/` (fichier `index.html` à la racine) **redirige** vers `/fr/` (`window.location.replace` + meta-refresh) et déclare `canonical → /fr/`. Une URL qui redirige et canonicalise ailleurs **ne doit jamais figurer dans `sitemap.xml`**. Sa présence créait un conflit « Page en double : Google n'a pas choisi la même URL canonique que l'utilisateur » sur `/fr/` (Google préférait `/` à `/fr/`). Retiré du sitemap le 2026-07-28. Le sitemap ne liste que `/fr/` et `/en/` pour les home. **Ne pas ré-ajouter `/`.**

## Sitemap — hreflang self-reference (critique Bing)

**Chaque URL dans `sitemap.xml` doit référencer sa propre langue en plus de l'autre langue.**  
Bing (et Google) rejettent silencieusement les blocs hreflang incomplets — la page passe en "Discovered but not crawled".

Format correct pour chaque `<url>` :
```xml
<url>
  <loc>https://cv-robin.duale.fr/fr/ma-page.html</loc>
  <xhtml:link rel="alternate" hreflang="fr" href="https://cv-robin.duale.fr/fr/ma-page.html"/>
  <xhtml:link rel="alternate" hreflang="en" href="https://cv-robin.duale.fr/en/my-page.html"/>
</url>
<url>
  <loc>https://cv-robin.duale.fr/en/my-page.html</loc>
  <xhtml:link rel="alternate" hreflang="en" href="https://cv-robin.duale.fr/en/my-page.html"/>
  <xhtml:link rel="alternate" hreflang="fr" href="https://cv-robin.duale.fr/fr/ma-page.html"/>
</url>
```

Erreur fréquente : ne mettre que le lien vers l'autre langue, sans auto-référence. **Toujours vérifier lors de l'ajout d'une URL au sitemap.**

---

## Avertissement — update_home_persp.py

`update_home_persp.py` **remplace** les cartes home dans `fr/index.html` et `en/index.html`. Si le script est lancé sur un fichier dont le marqueur de remplacement est absent ou décalé, il **peut appender** le contenu au lieu de remplacer, créant des cartes dupliquées.

Après chaque exécution du script : **vérifier visuellement** que `fr/index.html` et `en/index.html` ne contiennent pas plus de 3 cartes `.persp-teaser-card`. En cas de duplication, supprimer manuellement le bloc dupliqué.

---

## IndexNow — configuration et usage

IndexNow notifie Bing et Yandex de toute mise à jour du site. La configuration est centralisée dans un seul fichier :

```
/indexnow-ping.sh   → script bash, ping Bing + Yandex pour toutes les URLs du site (42 URLs)
/{KEY}.txt          → fichier de vérification hébergé sur le site (requis par le protocole)
```

**Clé IndexNow** : `A8A911547D7C17BDDBE856B293F83A46`

**Automatisé via hook PostToolUse** (depuis mai 2026) : un hook Claude Code dans `.claude/settings.json` lance automatiquement `bash indexnow-ping.sh` après chaque `git push origin`. Aucune action manuelle nécessaire.

Réponses attendues : Bing `HTTP 200`, Yandex `HTTP 202` (ou `{"success":true}`).

Le script envoie toutes les URLs en une seule requête POST — pas besoin de cibler des pages spécifiques.

**Si besoin de relancer manuellement** (ex : hook inactif, nouvelle session) :
```bash
bash indexnow-ping.sh
```

**Note** : ne pas lancer manuellement si le hook vient de s'exécuter — ce serait un double ping. Les skills `/publish-article` et `/sync-admin` déclenchent un `git push`, donc le hook s'en charge automatiquement.

**Note** : Google ne supporte pas IndexNow — il est notifié via Google Search Console (sitemap) et Discovery naturelle.

---

## Audit SEO/GEO — checklist systématique

**A appliquer après chaque création ou modification d'article ou de page.**  
Utiliser le skill `/seo-check <slug-fr>` pour exécuter l'audit complet et signaler tout point manquant avant le commit.

### Dates Schema.org — format obligatoire avec timezone

Toutes les dates dans les blocs `<script type="application/ld+json">` doivent être au format **ISO 8601 complet avec timezone**, sans quoi Google Search Console remonte des erreurs de validation :

```
✅  "datePublished": "2026-04-08T00:00:00+02:00"
✅  "dateModified":  "2026-05-05T00:00:00+02:00"
✅  "uploadDate":    "2026-03-07T00:00:00+01:00"
❌  "datePublished": "2026-04-08"   ← format trop court, rejeté par GSC
```

Règle timezone :
- Heure d'hiver (nov–mars) : `+01:00`
- Heure d'été (avr–oct) : `+02:00`

S'applique à tous les types Schema : `BlogPosting`, `ProfilePage`, `VideoObject`, etc.  
**Vérifier systématiquement ce format lors de tout ajout ou modification de date dans un bloc JSON-LD.**

### og:locale, og:image:alt, og:image:width/height — obligatoires sur tous les articles

Chaque article doit avoir dans son `<head>` :
```html
<meta property="og:locale" content="fr_FR"/>     <!-- ou en_US pour EN -->
<meta property="og:image" content="https://cv-robin.duale.fr/assets/[slug]-og.jpg"/>
<meta property="og:image:width" content="1200"/>
<meta property="og:image:height" content="630"/>
<meta property="og:image:alt" content="[alt text de l'illustration article]"/>
```

Règle image OG : utiliser l'image `[slug]-og.jpg/png` (1200×630). Si elle n'existe pas encore, utiliser l'illustration article (800×420) et corriger les dimensions déclarées. Une image OG en 404 est la cause principale d'un blocage Bing "has issues preventing indexation".

### Schema.org BlogPosting — image doit être un ImageObject

Le champ `image` doit pointer vers l'image OG (1200×630) et inclure les dimensions :
```json
"image": {"@type": "ImageObject", "url": "https://cv-robin.duale.fr/assets/[slug]-og.jpg", "width": 1200, "height": 630}
```
Ne jamais laisser `"image": "https://..."` (string seul) — les validateurs Bing/Google exigent un `ImageObject` avec dimensions ≥ 1200px de large.

### HTML valide dans les articles — interdiction `<p><ul>`

L'admin panel peut générer du HTML invalide en wrappant des `<ul>` dans des `<p>`. Vérifier et corriger :
- `<p class="body-text"><ul>` → `<ul>`
- `<p class="body-text"></p><ul>` → `<ul>`
- `</ul></p>` → `</ul>`

### `og:site_name` + Twitter Card — obligatoires sur toutes les pages

Chaque page avec des balises OG doit avoir :
```html
<meta property="og:site_name" content="Robin Dualé"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="[titre page]"/>
<meta name="twitter:description" content="[description page]"/>
<meta name="twitter:image" content="https://cv-robin.duale.fr/assets/[slug]-og.png"/>
```

### `loading="lazy"` — interdit sur l'illustration principale d'article

L'illustration principale (`class="article-illus-img"`) ne doit **pas** avoir `loading="lazy"` : Bing ne charge pas les images lazy lors du premier passage crawler. Retirer l'attribut ou le remplacer par `loading="eager"`. Le `loading="lazy"` reste acceptable sur les petites images décoratives (logos nav, etc.).

### `<strong>` au lieu de `<b>` dans les corps d'articles

Dans le contenu éditorial (`<div class="article-body">`), utiliser `<strong>` (sémantique, lu par les crawlers) plutôt que `<b>` (purement stylistique). Remplacer `<b>` par `<strong>` et `</b>` par `</strong>` à la création et lors de toute modification.

### `rel="noopener noreferrer"` — obligatoire sur tous les `target="_blank"`

Tout lien externe ouvrant un nouvel onglet doit avoir `rel="noopener noreferrer"` :
```html
<a href="https://..." target="_blank" rel="noopener noreferrer">...</a>
```
Signal qualité pour Bing/Google, et bonne pratique sécurité. À vérifier systématiquement sur tout lien ajouté.

### `<noscript>` dans `#persp-nav` — obligatoire sur tous les articles

La sidebar "À lire aussi" est 100% JS-rendered. Pour les crawlers sans JS, ajouter un fallback statique :
```html
<!-- FR -->
<div id="persp-nav"><noscript><a href="/fr/perspectives/">← Retour aux Perspectives</a></noscript></div>
<!-- EN -->
<div id="persp-nav"><noscript><a href="/en/perspectives/">← Back to Perspectives</a></noscript></div>
```
Le JS remplace le contenu du div quand il s'exécute — le noscript n'interfère pas avec le rendu normal.

### `isPartOf` Blog + `publisher` enrichi — obligatoires dans chaque BlogPosting

Chaque article (FR et EN) doit avoir dans son schema `BlogPosting` :

```json
"publisher": {"@type": "Person", "name": "Robin Dualé", "url": "https://cv-robin.duale.fr/fr/", "sameAs": "https://www.linkedin.com/in/robinduale/"},
"isPartOf": {"@type": "Blog", "url": "https://cv-robin.duale.fr/fr/perspectives/"}
```

Pour les articles EN, adapter les URLs :
```json
"publisher": {"@type": "Person", "name": "Robin Dualé", "url": "https://cv-robin.duale.fr/en/", "sameAs": "https://www.linkedin.com/in/robinduale/?locale=en-US"},
"isPartOf": {"@type": "Blog", "url": "https://cv-robin.duale.fr/en/perspectives/"}
```

- `new_article.py` génère déjà ces deux champs correctement pour le FR.
- Lors de la création manuelle de l'article EN (dans le workflow `/publish-article`), inclure ces champs EN.

### `subjectOf` Blog dans le schema Person des home pages — à maintenir

Les fichiers `fr/index.html` et `en/index.html` ont un champ `"subjectOf"` dans le schema `Person` (dans `mainEntity`) qui lie le profil au Blog Perspectives. Ne pas supprimer ce champ lors de modifications du schema.

### `blogPost` array dans le schema Blog des index Perspectives — à maintenir à jour

Les fichiers `fr/perspectives/index.html` et `en/perspectives/index.html` ont un schema `Blog` avec un tableau `blogPost` listant tous les articles. **À chaque publication d'un nouvel article**, ajouter l'entrée dans les deux fichiers :

```json
{"@type": "BlogPosting", "headline": "[titre article]", "url": "https://cv-robin.duale.fr/fr/perspectives/[slug-fr].html"}
```

Et en EN :
```json
{"@type": "BlogPosting", "headline": "[title EN]", "url": "https://cv-robin.duale.fr/en/perspectives/[slug-en].html"}
```

Vérifier que l'ordre est cohérent (du plus ancien au plus récent). Ce tableau est le signal principal pour que Bing/Copilot comprenne que Robin Dualé est l'auteur d'un corpus d'articles structuré.

### Fallback statique `<ul>` dans les index Perspectives — à maintenir à jour

`persp-nav.js` génère la grille d'articles en JS. Pour que Bing puisse découvrir les articles sans exécuter JS, les fichiers `fr/perspectives/index.html` et `en/perspectives/index.html` contiennent une liste statique `<ul>` à l'intérieur de `#persp-grid`.

**À chaque publication d'un nouvel article**, ajouter le lien dans les deux listes :
```html
<!-- dans fr/perspectives/index.html -->
<li><a href="/fr/perspectives/[slug-fr].html">[titre FR]</a></li>
<!-- dans en/perspectives/index.html -->
<li><a href="/en/perspectives/[slug-en].html">[titre EN]</a></li>
```
Si ce fallback est absent ou incomplet, Bing peut ne pas découvrir les nouveaux articles lors du premier crawl.

### hreflang x-default — obligatoire sur toutes les pages

Chaque page bilingue (FR + EN) doit avoir un `hreflang="x-default"` pointant vers la version EN (fallback international). S'applique au `<head>` HTML **et** au bloc `<url>` du sitemap.

**Dans le `<head>` HTML** (après les liens hreflang fr/en) :
```html
<link rel="alternate" hreflang="fr" href="https://cv-robin.duale.fr/fr/perspectives/slug-fr.html"/>
<link rel="alternate" hreflang="en" href="https://cv-robin.duale.fr/en/perspectives/slug-en.html"/>
<link rel="alternate" hreflang="x-default" href="https://cv-robin.duale.fr/en/perspectives/slug-en.html"/>
```

**Dans `sitemap.xml`** (après `<loc>`) :
```xml
<xhtml:link rel="alternate" hreflang="x-default" href="https://cv-robin.duale.fr/en/perspectives/slug-en.html" />
<xhtml:link rel="alternate" hreflang="fr" href="https://cv-robin.duale.fr/fr/perspectives/slug-fr.html" />
<xhtml:link rel="alternate" hreflang="en" href="https://cv-robin.duale.fr/en/perspectives/slug-en.html" />
```

Les scripts `new_article.py` et `publish_article.py` doivent générer ces trois liens. Vérifier systématiquement lors de tout nouvel article ou nouvelle page.

Note : `robots.txt` doit autoriser explicitement — à vérifier une fois par trimestre : `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `Amazonbot`, `cohere-ai`

### Meta description — longueur maximale 155 caractères

Google tronque les meta descriptions au-delà de ~155 caractères dans les SERPs. Au-delà de 160 c'est systématiquement coupé.

- **Règle** : toute meta description doit faire entre 130 et 155 caractères.
- **Vérification** : compter les caractères avant de valider. En Python : `len("texte")`.
- **S'applique à** : toutes les pages, articles et pages de positionnement, FR et EN.
- **og:description et twitter:description doivent être synchronisés** avec la meta description (même valeur). Si un article a ces trois balises, les mettre à jour ensemble — sinon les anciennes valeurs restent hors-limite et incohérentes.

### Title tag — longueur maximale 60 caractères

Google tronque les title tags au-delà de ~65 caractères (600px). Bing avertit dès 60-62 caractères.

- **Règle** : tout title tag doit faire entre 50 et 60 caractères (safe pour Google ET Bing).
- **Préférer les titres descriptifs avec le mot-clé principal** plutôt que les titres accrocheurs/teasers — Google réécrit les titres non descriptifs dans les SERPs, et les titres avec keyword en tête performent mieux sur les deux moteurs.
- **Vérification** : compter les caractères avant de valider.
- **S'applique à** : toutes les pages, articles et pages de positionnement, FR et EN.
- **Rappel** : quand le title change, mettre à jour `og:title` en conséquence sur la même page.

### robots.txt — ne jamais bloquer `/assets/*.mp4`

Le fichier `robots.txt` ne doit pas contenir `Disallow: /assets/*.mp4`. Les vidéos `presentation-fr.mp4` et `presentation-en.mp4` sont référencées dans les schémas `VideoObject` — si Google/Bing ne peut pas les crawler, les schémas ne peuvent jamais être validés.

- **Règle** : `Allow: /assets/*.mp4` (ou absence de règle spécifique sur les mp4).
- **Vérification** : après toute modification de `robots.txt`, contrôler qu'aucune règle ne bloque `/assets/`.

### Liens de sidebar — pas de lien mort, pas de doublon

Les blocs `.geo-list` dans les sidebars des pages de positionnement peuvent contenir des liens morts (vers des pages supprimées ou jamais créées) ou des doublons (même href répété deux fois).

- **Règle** : après toute création, renommage ou suppression de page, grep le slug concerné dans tous les fichiers HTML et corriger les références cassées.
- **Vérification** : `grep -r "slug-supprime" fr/ en/` — toute occurrence dans un `href` doit être remplacée.
- **Pas de doublon** : dans un `.geo-list`, chaque lien doit pointer vers une URL unique. Vérifier visuellement les sidebars lors de tout ajout de lien.
- **FR et EN indépendants** : un lien mort en FR n'implique pas forcément le même problème en EN (les slugs sont différents). Vérifier les deux versions séparément.

---

## Style éditorial — principes fondamentaux

**S'applique à tout contenu produit pour cv-robin.duale.fr.** Le guide complet (interdictions rhétoriques, formulations interdites, interdictions LLM) est embarqué dans le skill `/new-article`.

**Audience** : dirigeants, investisseurs, membres de board. Lecteur supposé expérimenté — pas de vulgarisation ni de sur-explication.

**Registre** : note stratégique, mémo de réflexion, analyse issue de l'expérience. Jamais un contenu marketing, une publication LinkedIn, un article de cabinet de conseil.

**Style** : analytique, calme, direct, sobre. Phrases courtes à moyennes, verbes concrets, logique explicite. Aucune phrase destinée à devenir une citation.

**Interdictions strictes :**
- Structures rhétoriques : « ce n'est pas..., c'est... », « la vraie question n'est pas... », « plus que », « davantage que »
- Formulations interdites : « plus que jamais », « a l'heure ou », « creer de la valeur », « scalable », « agile », « resilient », « mutation », « rupture », « vision », « repenser », « reinventer »
- Anthropomorphismes : « le marche veut », « la donnee raconte », « la technologie permet de rever »
- Questions rhétoriques, storytelling visible, pédagogie artificielle, emphase émotionnelle
- Triades automatiques, symétries de phrase, abstractions vagues, généralisations définitives

**Densité** : chaque paragraphe apporte une idée réelle. Supprimer les phrases de remplissage, les transitions vides, les banalités managériales.

**Référence** : le texte doit sembler écrit par un dirigeant après plusieurs années d'expérience, avec recul, sans volonté de démonstration.

---

## Positionnement éditorial (depuis le 2026-10-16)

Robin est **executive coach et sparring partner chez VISCONTI Partners** et accompagne les dirigeants de startups, PME et ETI. Ses 18 ans de direction générale servent de preuve de légitimité ; le site ne le présente plus comme un CEO en recherche de mandat. Le site suit son profil LinkedIn, mis à jour en octobre 2026 : en cas de doute sur un intitulé, une date ou un texte, LinkedIn fait foi.

- **Cible** : dirigeants de startups, PME et ETI, dans des contextes entrepreneuriaux, familiaux, de groupe ou sous fonds d'investissement. Ancrage Savoie, Haute-Savoie, axe Lyon-Genève, Paris.
- **Coloration** : digital et IA, jamais en offre autonome.
- **Secteurs d'expérience** (ce sont des preuves, pas la cible) : BtoC ou B2B, SaaS, Data, e-commerce, information professionnelle.
- **Registre** : les pages cœur (accueil, à propos) reprennent les textes validés de LinkedIn, accroche interrogative comprise. Les articles Perspectives gardent le registre de note stratégique décrit plus haut.

## Repositionnement du 2026-10-16, règles à ne pas défaire

- **Aucune mention de disponibilité pour un mandat**, nulle part : ni « disponible pour un mandat de CEO », ni « available for a new role », ni schéma `seeks` / `Demand`, ni titre d'appel à l'action adressé à un recruteur (« Vous recherchez un CEO… », « Vous pilotez une recherche de CEO ? »). La recherche de mandat de Robin est en veille.
- **Appel à l'action standard des articles et pages de positionnement** (le titre peut rester contextuel s'il parle à un dirigeant, par exemple « Vous préparez ou intégrez une acquisition ? ») :
  - FR : « J'accompagne les dirigeants de startups, PME et ETI comme executive coach et sparring partner chez VISCONTI Partners. Si ces enjeux se posent dans votre entreprise, échangeons directement. » Titre par défaut : « Ces sujets vous concernent ? »
  - EN : « I support the leaders of startups, SMEs and mid-market companies as an executive coach and sparring partner at VISCONTI Partners. If these challenges are on your agenda, let's talk directly. » Titre par défaut : « Do these challenges resonate? »
- **Articles tirés des publications LinkedIn, série ouverte le 2026-12-10** : décision de Robin, leur appel à l'action ne le présente pas. Titre « Poursuivre l'échange » / « Continue the conversation », texte « Si cette question se pose dans votre organisation, je suis disponible pour en parler. » / « If this question is on your agenda, I am happy to discuss it. », un seul bouton « Me contacter », sans bouton LinkedIn. `new_article.py` le produit avec les champs `cta_title_fr`, `cta_text_fr` et `cta_linkedin: false` d'`article_input.json` ; l'article EN reprend le même bloc à la main. La bio d'auteur de la colonne latérale reste standard. Série de cinq articles, dans l'ordre retenu par Robin : publications LinkedIn 008 (IA et jugement), 005 (sélectivité clients), 011 (cadre du problème), 002 (valeurs et arbitrages), 001 (agenda et priorités). Un article court est accepté.
- **Bio auteur des articles** : « Executive coach et sparring partner chez VISCONTI Partners. 18 ans de direction générale, à la tête de neuf sociétés. » / « Executive coach and sparring partner at VISCONTI Partners. 18 years in general management, leading nine companies. » `new_article.py` génère déjà ces deux textes.
- **Schéma.org** : `jobTitle` « Executive coach et sparring partner » / « Executive coach and sparring partner », `worksFor` VISCONTI Partners. Plus de bloc `LocalBusiness`.
- **Parcours / track record** : modifiable désormais (l'ancienne règle « positionnement figé » est levée). Visconti en tête de frise avec le logo officiel (`assets/visconti-logo-horizontal.png`, ne pas le retoucher). Les périodes et les textes ne portent que des années, jamais de mois. Chaque société apparaît sous son propre nom, sans « · Groupe WEKA France » ni phrase de rattachement au groupe ; WEKA ne reste que dans l'entrée Groupe WEKA France et dans le regroupement des formations de Comundi, comme sur LinkedIn. Quick-FDS s'écrit « 3E France (ex Quick-FDS) ».
- **Marque VISCONTI** : logo officiel sur le parcours seulement, pas sur l'accueil (décision de Robin). L'article 3 du contrat de partenariat encadre l'usage des Marques, et l'Annexe 4 soumet à la Practice Marketing de Visconti tout article ou post qui engage le collectif.
- **Pages de positionnement** (CEO SaaS LBO, build-up…) : gardées en ligne et en noindex Google, seul l'appel à l'action a été réécrit.
- **Le CV ne se diffuse plus par le site, décision de Robin du 2026-12-10** : les boutons « Télécharger mon CV » restent en commentaire HTML (`CV en telechargement desactive le 2026-10-16`) et ne se réactivent pas. Les PDF `assets/CV ROBIN DUALE (FR|EN).pdf`, d'avant Visconti, restent dans le dépôt mais sont interdits aux robots : chaque groupe `User-agent` de `robots.txt` qui autorise le site porte les deux lignes `Disallow: /assets/CV%20ROBIN%20DUALE%20(FR).pdf` et `(EN).pdf`. Un robot ne lit que le groupe qui le nomme, d'où la répétition ; tout nouveau groupe doit les reprendre. Un `noindex` est impossible sur un PDF servi par GitHub Pages, faute d'en-tête `X-Robots-Tag`.
- **Article masqué « Je suis le produit » / « I am the product », depuis le 2026-12-10** : il racontait la recherche de mandat de Robin comme un lancement produit. Pages en ligne en `noindex, follow`, `"draft": true` dans `perspectives.json`, retiré des index Perspectives, du sitemap, des `llms*.txt` et d'`indexnow-ping.sh`. Ne pas le republier sans Robin. Détail dans `articles-publies.md`.
- **Photo de profil** : `assets/robin-duale.jpg` est la photo du profil LinkedIn, recadrée légèrement.
- **Vidéo de l'accueil** : plus de lecture automatique ; `preload="metadata"` et `#t=0.3` sur la source pour afficher une image d'ouverture au lieu d'un cadre vide.
- **Image d'aperçu des partages** (`preview.jpg` et `Prévisualisation.jpg`, 1200×630) : capture de l'accueil FR par Edge sans interface à 1440×860, recadrée sur 1440×756 (sans le bandeau cookies) puis réduite à 1200×630. Refaire la capture si l'accueil change.

---

## Palette CSS

```css
--gold: #9a7228
--cream: #f7f4ee
--cream-dark: #f0ece2
--ink: #1a1712
/* Font : Jost (Google Fonts) */
```

---

## Problème connu — git fetch

Si `git fetch` echoue avec `refs/desktop.ini` : supprimer les `desktop.ini` dans `.git/` :
```powershell
Get-ChildItem ".git" -Force -Recurse -Filter "desktop.ini" | Remove-Item -Force
```
