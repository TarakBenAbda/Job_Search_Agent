# Job Search Agent for Claude

**English** · [Français](#français)

A ready-to-use **job search agent** for [Claude](https://claude.ai). It gets to know your profile, sets up your LinkedIn alerts, sorts and scores the offers you receive, writes a tailored CV and cover letter for each good one, and keeps everything on a private tracking site. **Nothing is ever sent without your approval.**

Created by Tarak Ben Abda.

### [Download the latest version](https://github.com/TarakBenAbda/Job_Search_Agent/releases/latest/download/agent-recherche-emploi.skill)

One file to add to Claude. No coding, no server, nothing to install on your computer except the Claude extension for Chrome.

<p align="center"><img src="docs/images/cards-en.png" width="820" alt="Tracking site: one coloured tile per stage, and job offers with their score, summary and links"></p>

<p align="center"><em>Screenshots use fictional data.</em></p>

## How it works

You talk to Claude; the agent guides you through five steps. You can stop and resume later, skip a step, change the order or ask for something else at any time.

| Step | What the agent does | What you do |
| --- | --- | --- |
| 1. Access | Checks that Gmail, Google Drive and Chrome are connected | Accept the missing connections |
| 2. Profile | Reads your CV and LinkedIn page, then asks what they don't say | Answer, then approve your profile |
| 3. Alerts | Proposes LinkedIn searches, then creates the alerts in Chrome | Approve the list |
| 4. Tracking | Creates your private site and handles your first real offers | Approve the style of the first CV and letter |
| 5. Routine | Offers a refresh every weekday morning | Choose the time, or say no |

Then, day to day:

1. The agent reads your alert emails, removes duplicates and offers that hit your deal-breakers, and reads the rest in full.
2. It scores each offer, explains the score and prepares a Word CV and cover letter for the best ones.
3. You open your site, read the offers and click **Ask Claude to apply** on those you like.
4. You tell Claude "apply to the requested offers". It shows you the applications, fills in the forms, and submits only what you approve.

## What you get

- **A scoring you can question**: five criteria, your own weights, one reason per mark. A missing mandatory requirement or a deal-breaker is never hidden by a good average.
- **Tailored documents**: a CV of two pages at most and a one-page letter, in Word, stored in your Google Drive. The agent never invents a skill, a figure or a language level.
- **A private site**: detailed cards or table, five stages, notes, history, light and dark themes, phone-friendly, Excel export.
- **Your choices come first**: a refresh never overwrites a status or a note you entered.
- **Any language**: the agent answers in yours. The site ships in English and French, and Claude can add another language.

<p align="center"><img src="docs/images/details-en.png" width="720" alt="An open offer: role, requirements, strengths, gaps and how the score is calculated"></p>

## What you need

| | Why |
| --- | --- |
| A paid Claude plan (Pro or higher) | [Scheduled tasks](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) and Claude in Chrome are not on the free plan |
| A Gmail address that receives your LinkedIn alerts | The agent finds offers in these emails |
| Google Drive | Stores your profile, CVs, letters and progress |
| Google Chrome with the Claude extension | Creates the alerts and fills in applications |
| A LinkedIn account | Main source of offers; other job sites with email alerts also work |

## Installation

1. **Download** [`agent-recherche-emploi.skill`](https://github.com/TarakBenAbda/Job_Search_Agent/releases/latest/download/agent-recherche-emploi.skill). Do not unzip it.
2. In Claude, on a computer, open **Plugins** in the left menu, then **Add** › **Upload plugin**, and choose the file.
   *(If your menu says **Customize**: Customize › Skills › Upload skill.)*
3. In **Settings** › **Capabilities**, check that **Code execution and file creation** is on.
4. In **Plugins**, connect **Gmail** and **Google Drive**.
5. Install [Claude in Chrome](https://claude.ai/chrome) and sign in with the same account.
6. Open a **new conversation**, attach your CV and write:

   > Start my job search agent

The welcome message and the five steps appear. If they don't, write "Use the agent-recherche-emploi skill".

## Things you can say

| You want to… | Say |
| --- | --- |
| Continue the setup | "Resume my job search agent" |
| Check for new offers now | "Refresh my offers" |
| Apply | "Apply to the requested offers" |
| Change your criteria | "I now want hybrid jobs only, at least 3 days at home" |
| Prepare an interview | "Help me prepare my interview with [company]" |
| Change the site | "Make my site green" or "Hide expired offers" |
| Pause everything | "Stop the daily refresh" |

The [user guide](docs/USER-GUIDE.md) covers each step, the scoring, privacy, updates and common problems.

## Privacy and limits

- **Your data stays in your accounts**: your Claude, your Google Drive, your Gmail. This repository contains no personal data, and the author receives nothing.
- **Keep your site private.** Your salary and standard answers are kept in Drive, not on the site.
- **You type your own passwords and codes.** The agent never asks for them in the conversation.
- **LinkedIn restricts automation.** The agent relies on alert emails and browses as little as possible, but the risk of a restriction on your account is not zero.
- **Read before you approve.** Claude can make mistakes: check each CV, letter and form.
- **Current state**: version 1.0 was tested with a fictional candidate and real job postings, up to the tailored documents and the site. Creating alerts and submitting an application have not been tested yet; the agent asks for your approval before both.

Report a problem: open an [issue](https://github.com/TarakBenAbda/Job_Search_Agent/issues). Issues are public, so remove personal details first.

[Changelog](CHANGELOG.md) · License: [MIT](LICENSE). Independent project, not affiliated with or endorsed by Anthropic, LinkedIn or Google.

---

## Français

Un **agent de recherche d'emploi** clé en main pour [Claude](https://claude.ai). Il apprend à connaître ton profil, prépare tes alertes LinkedIn, trie et note les offres reçues, rédige un CV et une lettre adaptés à chaque bonne offre, et range le tout sur un site de suivi privé. **Rien n'est jamais envoyé sans ton accord.**

Créé par Tarak Ben Abda.

### [Télécharger la dernière version](https://github.com/TarakBenAbda/Job_Search_Agent/releases/latest/download/agent-recherche-emploi.skill)

Un seul fichier à ajouter à Claude. Aucun code, aucun serveur, rien à installer sur ton ordinateur à part l'extension Claude pour Chrome.

<p align="center"><img src="docs/images/cards-fr.png" width="820" alt="Site de suivi : une case de couleur par étape, et les offres avec leur score, leur résumé et leurs liens"></p>

<p align="center"><em>Les captures montrent des données fictives.</em></p>

## Comment ça marche

Tu parles à Claude, et l'agent te guide en cinq étapes. Tu peux t'arrêter et reprendre plus tard, sauter une étape, changer l'ordre ou demander autre chose à tout moment.

| Étape | Ce que fait l'agent | Ce que tu fais |
| --- | --- | --- |
| 1. Accès | Vérifie que Gmail, Google Drive et Chrome sont connectés | Accepter les connexions qui manquent |
| 2. Profil | Lit ton CV et ta page LinkedIn, puis demande ce qu'ils ne disent pas | Répondre, puis valider ta fiche |
| 3. Alertes | Propose des recherches LinkedIn, puis crée les alertes dans Chrome | Valider la liste |
| 4. Suivi | Crée ton site privé et traite tes premières vraies offres | Valider le style du premier CV et de la première lettre |
| 5. Routine | Propose une actualisation chaque matin en semaine | Choisir l'heure, ou refuser |

Ensuite, au quotidien :

1. L'agent lit tes courriels d'alerte, retire les doublons et les offres qui touchent tes refus catégoriques, puis lit les autres en entier.
2. Il note chaque offre, explique la note et prépare un CV et une lettre Word pour les meilleures.
3. Tu ouvres ton site, tu lis les offres et tu cliques sur **Demander à Claude de postuler** pour celles qui te plaisent.
4. Tu dis à Claude « postule aux offres demandées ». Il te montre les candidatures, remplit les formulaires et soumet seulement ce que tu approuves.

## Ce que tu obtiens

- **Une note que tu peux discuter** : cinq critères, tes propres poids, une raison par note. Une exigence obligatoire manquante ou un refus catégorique n'est jamais caché par une bonne moyenne.
- **Des documents adaptés** : un CV de deux pages au plus et une lettre d'une page, en Word, rangés dans ton Google Drive. L'agent n'invente jamais une compétence, un chiffre ou un niveau de langue.
- **Un site privé** : cartes détaillées ou tableau, cinq étapes, notes, historique, thèmes clair et sombre, adapté au téléphone, export Excel.
- **Tes choix passent en premier** : une actualisation n'écrase jamais un statut ou une note que tu as saisi.
- **Toutes les langues** : l'agent répond dans la tienne. Le site est en français et en anglais, et Claude peut ajouter une autre langue.

<p align="center"><img src="docs/images/details-fr.png" width="720" alt="Une offre dépliée : poste, exigences, points forts, points à couvrir et calcul du score"></p>

## Ce qu'il te faut

| | Pourquoi |
| --- | --- |
| Un forfait Claude payant (Pro ou plus) | Les [tâches planifiées](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) et Claude dans Chrome n'existent pas dans le forfait gratuit |
| Une adresse Gmail qui reçoit tes alertes LinkedIn | L'agent trouve les offres dans ces courriels |
| Google Drive | Garde ta fiche, tes CV, tes lettres et l'avancement |
| Google Chrome avec l'extension Claude | Crée les alertes et remplit les candidatures |
| Un compte LinkedIn | Source principale des offres ; d'autres sites avec alertes par courriel conviennent aussi |

## Installation

1. **Télécharge** [`agent-recherche-emploi.skill`](https://github.com/TarakBenAbda/Job_Search_Agent/releases/latest/download/agent-recherche-emploi.skill). Ne le décompresse pas.
2. Dans Claude, sur un ordinateur, ouvre **Plug-ins** dans le menu de gauche, puis **Ajouter** › **Importer un plug-in** (*Add › Upload plugin*), et choisis le fichier.
   *(Si ton menu affiche **Customize** ou **Personnaliser** : ouvre la section des skills, puis importe le fichier.)*
3. Dans **Paramètres** › **Capacités** (*Settings › Capabilities*), vérifie que l'exécution de code et la création de fichiers sont activées.
4. Dans **Plug-ins**, connecte **Gmail** et **Google Drive**.
5. Installe [Claude dans Chrome](https://claude.ai/chrome) et connecte-toi avec le même compte.
6. Ouvre une **nouvelle conversation**, joins ton CV et écris :

   > Lance mon agent de recherche d'emploi

Le message d'accueil et les cinq étapes apparaissent. Sinon, écris « Utilise le skill agent-recherche-emploi ». Les noms des menus peuvent varier légèrement.

## Ce que tu peux lui dire

| Tu veux… | Dis |
| --- | --- |
| Continuer l'installation | « Reprends mon agent de recherche d'emploi » |
| Chercher de nouvelles offres maintenant | « Actualise mes offres » |
| Postuler | « Postule aux offres demandées » |
| Changer tes critères | « Je veux seulement des postes hybrides, au moins 3 jours à la maison » |
| Préparer un entretien | « Aide-moi à préparer mon entretien chez [entreprise] » |
| Changer le site | « Mets mon site en vert » ou « Cache les offres expirées » |
| Tout mettre en pause | « Arrête l'actualisation quotidienne » |

Le [guide d'utilisation](docs/GUIDE-UTILISATEUR.md) détaille chaque étape, la notation, la confidentialité, les mises à jour et les problèmes courants.

## Confidentialité et limites

- **Tes données restent dans tes comptes** : ton Claude, ton Google Drive, ton Gmail. Ce dépôt ne contient aucune donnée personnelle, et l'auteur ne reçoit rien.
- **Garde ton site privé.** Ton salaire et tes réponses types sont dans Drive, pas sur le site.
- **Tu saisis toi-même tes mots de passe et tes codes.** L'agent ne les demande jamais dans la conversation.
- **LinkedIn restreint l'automatisation.** L'agent s'appuie sur les courriels d'alerte et navigue le moins possible, mais le risque d'une restriction de ton compte n'est pas nul.
- **Relis avant d'approuver.** Claude peut se tromper : vérifie chaque CV, lettre et formulaire.
- **État actuel** : la version 1.0 a été testée avec une candidate fictive et de vraies annonces, jusqu'aux documents adaptés et au site. La création des alertes et l'envoi d'une candidature n'ont pas encore été testés ; l'agent demande ton accord avant les deux.

Signaler un problème : ouvre un [ticket](https://github.com/TarakBenAbda/Job_Search_Agent/issues). Les tickets sont publics : retire d'abord tes informations personnelles.

[Journal des modifications](CHANGELOG.md) · Licence : [MIT](LICENSE). Projet indépendant, ni affilié à Anthropic, LinkedIn ou Google, ni approuvé par eux.
