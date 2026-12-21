# P-AAAA-NN : <titre du protocole>

> Gabarit. Copier dans `protocoles/P-AAAA-NN.md` et remplir **avant** toute
> mesure. Le protocole fixe à l'avance ce qui sera mesuré et comment ; il ne
> contient aucune valeur attendue. Aucun champ ne reste vide.

**Nature : `<banc d'essai | simulation>`**. Ce protocole ne décrit pas une
mesure sur un bâtiment réel.

**Banc : `<bâtiment simulé du Digital Test Campus | jeu de données public à
vérité connue | banc matériel>`**

**Produit : `<record LR (avec valeur) | jalon vérifié J (sans valeur)>`**

## Énoncé visé

| Champ | Contenu |
|---|---|
| Énoncé FR | `<ce que le record affirmera, sans valeur>` |
| Énoncé EN | `<the same sentence in English, without a value>` |
| Grandeur mesurée | `<grandeur>` |
| Unité | `<unité>` |
| Définition exacte du score | `<formule ou règle de calcul>` |

## Données

| Champ | Contenu |
|---|---|
| Jeu de données | `<nom et source publique>` |
| Version du jeu de données | `<version ou empreinte>` |
| Licence du jeu de données | `<licence>` |
| Vérité terrain | `<origine, et comment elle a été établie>` |
| Découpage | `<parties utilisées, parties écartées et pourquoi>` |

## Exécution

| Champ | Contenu |
|---|---|
| Matériel | `<matériel ou banc d'essai>` |
| Graine | `<graine, ou règle de choix des graines>` |
| Empreinte du commit LTS_BUILDING_MVP | `<empreinte, fixée avant la mesure>` |
| Commande | `<commande exacte>` |
| Nombre de répétitions | `<règle>` |

## Kit de recalcul

| Élément | Contenu |
|---|---|
| Sorties de KARA conservées | `<format et emplacement>` |
| Vérité terrain fournie | `<format et emplacement>` |
| Script de score | `<nom du script>` |

## Limites connues à l'avance

- LTS_BUILDING_MVP est un dépôt privé : l'empreinte de son commit sert à la
  traçabilité interne. C'est le kit qui permet à un tiers de recalculer.
- `<ce que ce protocole ne permettra pas de dire>`
- `<écart attendu entre ce banc ou cette simulation et un bâtiment réel>`

## Seconde exécution indépendante

Faite par l'assurance qualité, ou par la session que désigne ce protocole, avec
un autre auteur que celui de la mesure.

| Champ | Contenu |
|---|---|
| Qui fait la seconde exécution | `<assurance qualité, ou session désignée>` |
| Ce que la seconde exécution refait | `<étapes>` |
| Tolérance acceptée entre les deux mesures | `<règle>` |
| Critère de rejet | `<règle>` |

## Historique

- `<AAAA-MM-JJ>` : rédaction du protocole.
