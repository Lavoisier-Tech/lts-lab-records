# Proposer un record ou un jalon

1. Écrire d'abord le protocole, à partir de `gabarits/protocole.md`, avant toute
   mesure.
2. Mesurer sur un banc admis : bâtiment simulé du Digital Test Campus, jeu de
   données public à vérité connue, ou banc matériel.
3. Copier `gabarits/record/` dans `records/LR-AAAA-NN/` (ou `gabarits/jalon/`
   dans `jalons/J-AAAA-NN/` pour un jalon sans valeur chiffrée) et remplir tous
   les champs. Aucun champ ne reste vide : un champ sans objet porte « sans
   objet » et la raison.
4. Ajouter la ligne au `REGISTRE.md` avec le statut « mesuré ». Aucun chiffre
   n'entre au registre avant d'avoir été mesuré.
5. Lancer `python outils/verifie_public.py` : il doit sortir propre.

## Seconde exécution et statut « publiable »

La seconde exécution indépendante est faite par l'assurance qualité, ou par la
session que désigne le protocole, toujours avec un autre auteur que celui de
la mesure. Elle refait le record de son côté. Si elle retrouve la même valeur,
le statut passe à « vérifié ».

**Le statut « publiable » n'est donné qu'après que la seconde exécution
indépendante a refait le record et signé dans son dossier**
(`SIGNATURE_QA.md`). Aucune signature, aucun statut « publiable ». Un record
« publiable » part au relevé mensuel avec son kit de recalcul.

## Record raté

Un record raté ne se publie pas : il se corrige. Si la seconde exécution ne
retrouve pas la valeur, ou si un défaut apparaît après coup, on corrige le
protocole, la mesure ou le kit, puis on refait la seconde exécution. Une ligne
déjà « publiable » qui ne tient plus passe à « retiré », avec la raison dans
son dossier ; elle n'est jamais effacée.

## Règles du dépôt public

Un record ne décrit jamais un résultat sur un bâtiment réel.

Jamais de code produit, de secret, de donnée client, d'adresse électronique,
de montant, ni de nom de fournisseur. KARA est le seul nom d'IA employé.
