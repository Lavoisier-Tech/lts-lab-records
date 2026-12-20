# Proposer un record

1. Écrire d'abord le protocole, à partir de `gabarits/protocole.md`, avant toute
   mesure.
2. Mesurer, puis copier `gabarits/record/` dans `records/LR-AAAA-NN/` et
   remplir tous les champs. Aucun champ ne reste vide : un champ sans objet
   porte « sans objet » et la raison.
3. Ajouter la ligne au `REGISTRE.md` avec le statut « mesuré ». Aucun chiffre
   n'entre au registre avant d'avoir été mesuré.
4. Lancer `python outils/verifie_public.py` : il doit sortir propre.

**Le statut « publiable » n'est donné qu'après que l'équipe d'assurance qualité
a refait le record de son côté et signé dans son dossier**
(`records/LR-AAAA-NN/SIGNATURE_QA.md`). Personne d'autre ne le donne.

Un record ne décrit jamais un résultat sur un bâtiment réel.

Ce dépôt est public : jamais de code produit, de secret, de donnée client,
d'adresse électronique, de montant, ni de nom de fournisseur. KARA est le seul
nom d'IA employé.
