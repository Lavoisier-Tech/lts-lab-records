# LR-AAAA-NN : <titre court>

> Gabarit. Copier ce dossier dans `records/LR-AAAA-NN/`, remplacer chaque
> `<...>`, ne laisser aucun champ vide. Un champ sans objet porte « sans objet »
> et la raison. Aucune valeur n'est écrite avant la mesure.

**Nature : `<banc d'essai | simulation>`**. Ce record n'est pas un résultat
sur un bâtiment réel.

**Banc : `<bâtiment simulé du Digital Test Campus | jeu de données public à
vérité connue | banc matériel>`**

## Énoncé

| Champ | Contenu |
|---|---|
| Énoncé FR | `<une phrase, ce qui a été mesuré>` |
| Énoncé EN | `<the same sentence in English>` |
| Valeur | `<valeur mesurée>` |
| Unité | `<unité>` |

## Conditions

| Champ | Contenu |
|---|---|
| Protocole | `<lien vers protocoles/P-AAAA-NN.md>` |
| Jeu de données | `<nom>` |
| Version du jeu de données | `<version ou empreinte>` |
| Licence du jeu de données | `<licence>` |
| Matériel | `<processeur, mémoire, système ; ou banc d'essai décrit>` |
| Graine | `<graine aléatoire, ou « sans objet » et pourquoi>` |
| Date de la mesure | `<AAAA-MM-JJ>` |
| Empreinte du commit LTS_BUILDING_MVP | `<empreinte complète>` |
| Commande qui reproduit le chiffre | voir ci-dessous |

```
<commande exacte, depuis la racine de ce dossier>
```

## Limites

- LTS_BUILDING_MVP est un dépôt privé : l'empreinte de son commit sert à la
  traçabilité interne. C'est le kit qui permet à un tiers de recalculer.
- `<ce que la mesure ne dit pas>`
- `<biais connus du jeu de données ou du banc>`
- `<écart attendu entre ce banc ou cette simulation et un bâtiment réel>`

## Kit de recalcul

Le dossier `kit/` permet à un tiers de recalculer la valeur sans le logiciel
mesuré :

| Élément | Emplacement |
|---|---|
| Sorties de KARA | `kit/sorties_kara/` |
| Vérité terrain | `kit/verite_terrain/` |
| Script de score | `kit/score.py` |
| Commande de recalcul | `python kit/score.py kit/sorties_kara kit/verite_terrain` |

## Seconde exécution indépendante

Faite par l'assurance qualité, ou par la session que désigne le protocole,
avec un autre auteur que celui de la mesure,
à partir de ce seul dossier. Détail et signature dans `SIGNATURE_QA.md`.

| Champ | Contenu |
|---|---|
| Auteur de la mesure | `<session ou équipe>` |
| Auteur de la seconde exécution | `<assurance qualité ou session désignée par le protocole, distincte de l'auteur de la mesure>` |
| Date de la seconde exécution | `<AAAA-MM-JJ>` |
| Valeur retrouvée | `<valeur>` |
| Même valeur, dans la tolérance du protocole | `<oui | non>` |

Si la valeur n'est pas retrouvée, le record ne se publie pas : il se corrige,
puis repasse par une nouvelle seconde exécution.

## Statut

| Statut | Date | Par | Preuve |
|---|---|---|---|
| mesuré | `<AAAA-MM-JJ>` | `<auteur de la mesure>` | ce dossier |
| vérifié | `<AAAA-MM-JJ>` | seconde exécution indépendante | seconde exécution ci-dessus |
| publiable | `<AAAA-MM-JJ>` | LTS Lab Records | `SIGNATURE_QA.md` signé |

## Historique

- `<AAAA-MM-JJ>` : création du dossier.
