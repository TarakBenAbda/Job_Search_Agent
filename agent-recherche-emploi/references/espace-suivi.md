# Espace de suivi : Drive et site

## Drive

Crée à la racine le dossier `Recherche d'emploi - Claude`, puis :

- `00 - Profil` (document Google) : fiche de profil.
- `01 - État courant` (document Google) : mémoire de l'agent.
- `02 - CV de base` (dossier).
- Un dossier par offre retenue : `N - Entreprise - Poste`, avec un numéro stable à partir de 001.

Si un document existant ne peut pas être modifié avec les outils présents, crée une nouvelle version datée dans le même dossier (`01 - État courant - 2026-12-22 1830`). La plus récente fait foi.

Pour déposer un fichier Word, utilise la création de fichier du connecteur Drive avec le contenu du fichier (référence de fichier si l'outil l'accepte, sinon base64), le type MIME `application/vnd.openxmlformats-officedocument.wordprocessingml.document` et la conversion au format Google désactivée. Relis ensuite le nom et la taille du fichier. Si le dépôt échoue, envoie les fichiers dans la conversation et dis que les liens manquent sur le site.

### Modèle de `01 - État courant`

```
INSTALLATION : accès [ ] profil [ ] alertes [ ] espace [ ] style validé [ ] routine [ ]   (x = fait, ignorée = sautée par la personne)
SITE : adresse et identifiant (slug)
DOSSIER DRIVE : identifiant
ALERTES : nom | mots-clés | lieu | fréquence | état
POINT DE CONTRÔLE GMAIL : date et heure avec fuseau
DERNIER NUMÉRO : 000
STYLE : corrections demandées par la personne sur les CV et lettres
À FAIRE : actions ouvertes
JOURNAL (le plus récent en haut) : date | lu | ajouté | écarté | non vérifié
```

Garde les 20 dernières entrées du journal.

## Site

Le site est `assets/site.html`, prêt à publier et vide de données. Publie-le tel quel la première fois : il est testé. Si la personne demande ensuite un autre style ou une autre disposition, modifie sa page publiée en gardant ses données, les règles d'accès et les liens vers l'annonce, le CV et la lettre.

1. Copie le fichier dans le dossier de travail sous le nom `index.html`. Si la personne utilise une autre langue que le français ou l'anglais, ajoute cette langue dans `TX` avec toutes les clés.
2. Lis le guide de publication de l'outil d'artifacts, puis publie un nouvel artifact privé. Titre : « Ma recherche d'emploi ». Capacités :

```json
{"downloads": {}, "db": {"rules": [
  {"path": "offers", "read": "interact", "write": "interact"},
  {"path": "meta", "read": "interact", "write": "admin"}
]}}
```

Ces règles empêchent un simple visiteur de lire les offres si le lien circule. Le site reste privé malgré tout : conseille à la personne de ne jamais le rendre public.

3. Écris `meta/app`, puis relis-le :

```json
{"lang": "fr", "title": "Ma recherche d'emploi", "updatedAt": "2026-12-22T18:30:00-05:00",
 "weights": {"fit": 30, "career": 30, "screening": 15, "learning": 15, "variety": 10}}
```

`weights` reprend les pondérations validées dans la fiche de profil. Le site affiche le calcul du score à partir de ces poids.

4. Note l'adresse et le slug dans `01 - État courant` tout de suite.
5. Demande à la personne d'ouvrir le site et de confirmer qu'il s'affiche, au besoin sur son téléphone.

Si la base de données n'est pas disponible sur son compte, dis-le et propose un tableau Claude Sheets avec les mêmes colonnes. Ne publie jamais les offres en dur dans la page.

### Une offre : `offers/NNN`

| Champ | Contenu | Écrit par |
|---|---|---|
| `title`, `company`, `location`, `url` | Texte ; `url` en https | Claude |
| `score` | 0 à 100, égal au calcul pondéré | Claude |
| `verdict` | `priority`, `apply` ou `stretch` | Claude |
| `criteria` | `{"fit":90,"career":85,"screening":80,"learning":75,"variety":70}` | Claude |
| `criteriaWhy` | Mêmes clés : une phrase par note, avec le fait tiré de l'annonce et du parcours | Claude |
| `weights` | Poids utilisés pour cette offre, copiés de `meta/app` | Claude |
| `status` | `to_apply`, `submitted`, `next_step`, `rejected`, `expired`, `dismissed` | Les deux |
| `statusBy`, `statusAt` | `claude` ou `user` ; date ISO | Celui qui change le statut |
| `suggestedStatus`, `suggestedReason` | Proposition de Claude, `null` sinon | Claude |
| `wantApply` | Elle a cliqué sur « Demander à Claude de postuler » | La personne |
| `notes` | Notes personnelles | La personne seulement |
| `summary` | Description du poste en 3 à 5 phrases : rôle, équipe, contexte, enjeu, dans tes mots | Claude |
| `missions`, `requirements` | 3 à 6 missions ; exigences, en distinguant obligatoire et souhaité | Claude |
| `track` | Famille de recherche ou trajectoire | Claude |
| `contract`, `workMode` | Contrat ; sur place, hybride ou à distance | Claude |
| `publishedAt`, `appliedAt`, `appliedBy` | Dates ; prénom de la personne ou Claude | Claude |
| `strengths`, `gaps` | Listes courtes et factuelles | Claude |
| `salary`, `deadline` | Salaire annoncé dans l'offre ; date AAAA-MM-JJ | Claude |
| `cvUrl`, `letterUrl` | Liens Drive en https, obligatoires dès que les documents existent | Claude |
| `openCheck`, `openCheckedAt` | `ok` ou `to_confirm` ; date ISO | Claude |
| `nextStep`, `nextDate` | Action attendue ; date ISO | Claude |
| `foundAt`, `source`, `jobId` | Date ISO ; origine ; identifiant de l'annonce | Claude |
| `history` | Liste de `{"at","by","text"}`, 60 au plus | Les deux |

Le site a deux vues : des cartes détaillées et un tableau. Les cartes ne valent que si les champs sont remplis. Chaque offre doit avoir son lien `url` vers l'annonce, puis `cvUrl` et `letterUrl` dès le dépôt des documents : le site affiche « à venir » tant qu'un lien manque. Ouvre ou relis chaque lien après l'avoir écrit. Pour chaque offre ajoutée, remplis aussi au minimum `summary`, `missions`, `requirements`, `strengths`, `gaps`, `verdict`, les cinq notes et leurs cinq explications. Si l'annonce ne donne pas une information, laisse le champ vide plutôt que de la deviner.

### Écrire sans rien écraser

- Lis l'offre juste avant d'écrire et transmets sa version. En cas de conflit, relis et recommence.
- Pour une offre existante, fusionne seulement les champs que tu changes. N'envoie jamais `notes` ni `wantApply` : ils appartiennent à la personne. Exception : après une soumission confirmée, mets `wantApply` à `false`.
- Si `statusBy` vaut `user`, ne touche pas à `status`. Remplis `suggestedStatus` et `suggestedReason` : le site lui propose d'accepter ou d'ignorer. Ne repropose pas ce qu'elle a déjà ignoré sans fait nouveau. Exception : une soumission que tu viens de faire avec son accord.
- Ajoute une ligne à `history` pour chaque changement de statut.
- `history` est remplacée en entier par une fusion : repars toujours de la liste que tu viens de lire.
