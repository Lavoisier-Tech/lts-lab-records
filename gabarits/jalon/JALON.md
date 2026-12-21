# J-AAAA-NN : <titre court>

> Gabarit. Copier ce dossier dans `jalons/J-AAAA-NN/`, remplacer chaque
> `<...>`, ne laisser aucun champ vide. Un champ sans objet porte « sans objet »
> et la raison.

Un jalon vérifié suit les mêmes règles qu'un record, **sans valeur chiffrée** :
il atteste qu'une chose a été faite et prouvée au banc (par exemple, un
protocole exécuté de bout en bout). Au registre, ses colonnes valeur et unité
portent `sans objet`.

**Nature : `<banc d'essai | simulation>`**. Ce jalon n'est pas un résultat
sur un bâtiment réel.

**Banc : `<bâtiment simulé du Digital Test Campus | jeu de données public à
vérité connue | banc matériel>`**

## Énoncé

| Champ | Contenu |
|---|---|
| Énoncé FR | `<une phrase, ce qui a été fait et prouvé>` |
| Énoncé EN | `<the same sentence in English>` |
| Critère de réussite | `<ce qui doit être observé pour que le jalon soit atteint>` |

## Conditions

| Champ | Contenu |
|---|---|
| Protocole | `<lien vers protocoles/P-AAAA-NN.md>` |
| Jeu de données | `<nom, ou « sans objet » et pourquoi>` |
| Version du jeu de données | `<version ou empreinte>` |
| Licence du jeu de données | `<licence>` |
| Matériel | `<processeur, mémoire, système ; ou banc d'essai décrit>` |
| Graine | `<graine aléatoire, ou « sans objet » et pourquoi>` |
| Date | `<AAAA-MM-JJ>` |
| Empreinte du commit LTS_BUILDING_MVP | `<empreinte complète>` |
| Commande qui reproduit la preuve | voir ci-dessous |

```
<commande exacte, depuis la racine de ce dossier>
```

## Limites

- LTS_BUILDING_MVP est un dépôt privé : l'empreinte de son commit sert à la
  traçabilité interne. C'est le kit qui permet à un tiers de recalculer.
- `<ce que ce jalon ne prouve pas>`
- `<écart attendu entre ce banc ou cette simulation et un bâtiment réel>`

## Kit de preuve

Le dossier `kit/` permet à un tiers de constater le critère de réussite sans
le logiciel mesuré :

| Élément | Emplacement |
|---|---|
| Sorties de KARA ou traces du banc | `kit/sorties_kara/` |
| Référence attendue | `kit/verite_terrain/` |
| Script de constat | `kit/constat.py` (écrit `atteint` ou `non atteint`) |

## Seconde exécution indépendante

Faite par l'assurance qualité, ou par la session que désigne le protocole,
avec un autre auteur que celui du jalon, à
partir de ce seul dossier. Détail et signature dans `SIGNATURE_QA.md`.

| Champ | Contenu |
|---|---|
| Auteur du jalon | `<session ou équipe>` |
| Auteur de la seconde exécution | `<assurance qualité ou session désignée par le protocole, distincte de l'auteur du jalon>` |
| Date de la seconde exécution | `<AAAA-MM-JJ>` |
| Critère de réussite retrouvé | `<oui | non>` |

Si le critère n'est pas retrouvé, le jalon ne se publie pas : il se corrige,
puis repasse par une nouvelle seconde exécution.

## Statut

| Statut | Date | Par | Preuve |
|---|---|---|---|
| mesuré | `<AAAA-MM-JJ>` | `<auteur du jalon>` | ce dossier |
| vérifié | `<AAAA-MM-JJ>` | seconde exécution indépendante | seconde exécution ci-dessus |
| publiable | `<AAAA-MM-JJ>` | LTS Lab Records | `SIGNATURE_QA.md` signé |

## Historique

- `<AAAA-MM-JJ>` : création du dossier.
