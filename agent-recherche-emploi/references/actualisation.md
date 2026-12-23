# Actualisation

## Déroulé

1. **Ouvrir.** Lis `00 - Profil`, `01 - État courant` et toutes les offres du site (toutes les pages de résultats). Si la fiche n'est pas validée, arrête-toi et demande sa validation.
2. **Réponses d'employeurs.** Cherche dans Gmail depuis le point de contrôle moins un jour, y compris par nom d'employeur pour les offres soumises. Lis aussi les messages déjà ouverts et les indésirables probables. Rattache chaque message au poste exact : un refus ne vaut que pour le poste cité.
   - Accusé de réception : statut `submitted`.
   - Entretien, test ou demande d'information : `next_step`, avec `nextStep` et `nextDate`.
   - Refus : `rejected`.
   - Doute sur le poste : ne change rien et pose la question.
3. **Alertes.** Lis tous les courriels d'alerte de la période. Pour LinkedIn, extrais l'identifiant de chaque lien contenant `/jobs/view/<ID>`. Un même courriel contient souvent plusieurs offres : lis-le en entier, pas seulement l'objet. Enregistre dans `url` le lien propre `https://www.linkedin.com/jobs/view/<ID>/`, sans les paramètres de suivi.
4. **Doublons.** Compare `jobId`, puis entreprise + intitulé + lieu. La même offre sur deux sites est un doublon ; deux postes différents chez le même employeur n'en sont pas.
5. **Premier tri.** Écarte sur l'intitulé et le lieu ce qui heurte un refus catégorique. Compte les offres écartées dans le journal, sans créer de fiche.
6. **Lecture complète** des offres restantes. Une offre dont tu n'as lu que le titre n'est jamais notée. Priorité à la page carrière de l'employeur, sinon l'annonce dans Chrome. Pour LinkedIn, la page publique `https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<ID>` donne le texte complet et l'état de l'offre ; ouvre les annonces une par une, sans te presser.
7. **Ouverture.** `ok` si la page montre qu'on peut postuler. Une mention claire de fermeture donne `expired`. Une page bloquée, introuvable ou réservée aux membres ne prouve rien : `to_confirm`. Revérifie aussi les offres `to_apply` contrôlées il y a plus de sept jours.
8. **Notation.** Note chaque critère de 0 à 100 et écris la raison en une phrase dans `criteriaWhy` : la personne doit pouvoir contester une note. Ensuite, calcule le score avec les poids de la fiche :

   `score = somme(note × poids) / 100`

   | Verdict | Règle de départ |
   |---|---|
   | Prioritaire (`priority`) | 80 et plus |
   | À postuler (`apply`) | 65 à 79 |
   | Ambitieux (`stretch`) | 50 à 64, `career` à 80 ou plus, si la personne accepte ces postes |
   | Écarté | Le reste, ou refus catégorique |

   Compare avec le score arrondi. Deux cas à part :
   - **Exigence obligatoire manquante** (outil, diplôme, permis, années d'expérience nettement insuffisantes) : le verdict est au mieux Ambitieux, même avec un score élevé, et l'écart figure en premier dans `gaps`. Si la personne refuse les postes ambitieux, écarte l'offre.
   - **Langue :** « courant » ou « bilingue » exigé dans une langue qu'elle ne maîtrise pas déclenche son refus catégorique. « Bonne connaissance » ou « un atout » est un écart qui baisse `screening`, pas un refus.

   Une information absente de l'annonce (contrat, salaire, télétravail) n'est jamais un refus : écris « à confirmer » dans `gaps`.

   Seuls les trois premiers verdicts sont ajoutés au site. Pour les offres lues en entier puis écartées, note l'entreprise et la raison dans le journal.
9. **Documents** pour chaque offre ajoutée : `references/documents.md`. Commence par les meilleurs scores. Au-delà de huit offres, prépare les huit premières et liste les autres dans « À faire ».
10. **Site.** Ajoute ou mets à jour les offres (`references/espace-suivi.md`), relis-les, puis mets `meta/app.updatedAt` à l'heure réelle.
11. **Fermer.** Avance le point de contrôle Gmail seulement jusqu'au dernier message réellement traité. Mets à jour le dernier numéro, « À faire » et le journal.

## Bilan à la personne

Cinq lignes au plus : réponses reçues, meilleures nouvelles offres, offres écartées et pourquoi en une ligne, décisions attendues d'elle, ce qui n'a pas pu être vérifié. Rien de nouveau : dis-le en une phrase.

Si un entretien est annoncé, propose de l'aider à le préparer. Pour une réponse à un employeur, prépare un brouillon et montre-le. Ne l'envoie qu'avec son accord.

## Sans ordinateur allumé

Gmail, Drive et le site fonctionnent. Chrome, non. Cherche l'annonce sur la page carrière de l'employeur avec la recherche web. Si le texte complet reste inaccessible, mets l'offre dans « À faire » avec son lien, sans la noter. Si le texte est lu mais que l'ouverture ne l'est pas : `to_confirm`.

## Planification

Demande l'heure et le fuseau, puis crée une tâche planifiée, du lundi au vendredi. Vérifie d'abord qu'il n'en existe pas déjà une. Elle ne doit pas exiger l'ordinateur. Consigne à enregistrer, à compléter :

```
Utilise le skill agent-recherche-emploi pour faire l'actualisation de ma recherche d'emploi.
Dossier Drive : Recherche d'emploi - Claude (identifiant : …). Site : … (slug : …).
Suis references/actualisation.md du début à la fin. N'envoie aucun courriel et ne soumets aucune candidature.
Si un accès manque, fais le reste et indique-le dans le bilan. Réponds en français.
```

Dis à la personne quel réglage d'autorisation la tâche a reçu. Si elle demande une approbation à chaque action, explique qu'elle peut choisir l'approbation automatique dans les réglages de la tâche, ou lancer elle-même « actualise mes offres ».
