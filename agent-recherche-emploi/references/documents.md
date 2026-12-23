# CV et lettres

Un CV et une lettre par offre retenue.

**Langue :** celle de l'annonce, seulement si la personne la maîtrise assez pour travailler et passer un entretien (B2 ou plus). Sinon, prends une langue que l'annonce accepte et qu'elle maîtrise, puis signale-le dans `gaps`. Exemple : une annonce en néerlandais qui accepte le français donne un CV en français pour une personne de niveau A2 en néerlandais.

Seule source : le parcours vérifié de `00 - Profil`, plus les corrections de style notées dans `01 - État courant`.

## Adapter sans inventer

1. Relève dans l'annonce les cinq exigences principales et son vocabulaire.
2. Pour chacune, trouve la preuve dans le parcours. Pas de preuve : c'est un écart, à écrire dans `gaps`, jamais à masquer dans le CV.
3. Réordonne et reformule : expériences et puces les plus utiles d'abord, vocabulaire de l'annonce quand il décrit fidèlement ce qu'elle a fait.
4. Garde les titres de poste, dates, employeurs et chiffres tels qu'ils sont. Une participation reste une participation.

**CV** : deux pages au plus, une page si l'expérience est courte. Trois à cinq puces par poste récent : verbe d'action, objet, résultat. Pas de photo, d'âge ni de situation familiale, sauf demande de la personne.

**Lettre** : une page, 200 à 300 mots. Pourquoi cette entreprise, avec un fait vérifiable ; deux preuves tirées du parcours ; disponibilité et demande d'entretien. Évite les formules creuses. Parle d'un écart seulement s'il est éliminatoire et que tu peux y répondre honnêtement.

## Produire

Écris un fichier JSON au format décrit en tête de `scripts/make_docs.py`, puis :

```bash
python <skill>/scripts/make_docs.py dossier.json sortie
```

Le script crée les deux fichiers Word, compte les pages et enregistre une image de chaque page dans `sortie/controle`. S'il affiche `A CORRIGER`, coupe du texte plutôt que de réduire la police.

Regarde chaque image avant de livrer : coupures, dernière page presque vide, accents, coordonnées. Relis ensuite le texte ligne par ligne contre le parcours vérifié.

Noms : `CV - Prénom Nom - Entreprise` et `Lettre - Prénom Nom - Entreprise` (`Letter - …` en anglais).

Si la personne tient à la mise en page de son propre CV Word, modifie une copie de ce fichier au lieu d'utiliser le script.
