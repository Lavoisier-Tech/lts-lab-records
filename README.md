# LTS Lab Records

[Français](#français) · [English](#english)

## Français

### Ce que sont ces records

Ce dépôt publie les **records de laboratoire** de LTS : des mesures faites sur
un **banc d'essai** ou en **simulation**, avec tout ce qu'il faut pour qu'un
tiers refasse le calcul lui-même.

Bancs admis : bâtiments simulés du Digital Test Campus, jeux de données publics
à vérité connue, banc matériel.

Chaque record porte :

- un énoncé, une valeur et son unité ;
- le protocole suivi ;
- le jeu de données utilisé, avec sa version et sa licence ;
- le matériel, la graine aléatoire et la date de la mesure ;
- la commande qui reproduit le chiffre ;
- l'empreinte du commit de LTS_BUILDING_MVP, le dépôt privé du logiciel
  mesuré : elle sert à la traçabilité interne, et c'est le kit qui permet au
  tiers de recalculer ;
- les limites de la mesure ;
- la mention « banc d'essai » ou « simulation » ;
- un kit de recalcul : les sorties de KARA, la vérité terrain et le script de
  score ;
- une seconde exécution indépendante, qui retrouve la même valeur : faite par
  l'assurance qualité ou par la session que désigne le protocole, toujours
  avec un autre auteur que celui de la mesure.

Un **jalon vérifié** suit les mêmes règles sans valeur chiffrée : il atteste
qu'une chose a été faite et prouvée au banc.

Le fichier [`REGISTRE.md`](REGISTRE.md) liste les records (`LR-AAAA-NN`) et les
jalons vérifiés (`J-AAAA-NN`), une ligne chacun. Chaque ligne renvoie au
dossier complet du record.

### Ce qu'ils ne sont pas

- **Jamais un résultat sur un bâtiment réel.** Un record décrit ce qui a été
  mesuré sur un banc d'essai ou en simulation, dans les conditions écrites
  dans son dossier, et rien d'autre.
- Pas une promesse de performance chez un client.
- Pas un chiffre annoncé avant d'avoir été mesuré : tant qu'une mesure n'existe
  pas, le registre reste vide à son sujet.
- Pas un chiffre publié sur parole : un record ne devient « publiable » qu'après
  que la seconde exécution indépendante l'a refait de son côté et a signé dans
  son dossier.
- Pas un échec maquillé : un record raté ne se publie pas, il se corrige.

### Statuts

| Statut | Sens |
|---|---|
| mesuré | La mesure a été faite et son dossier est complet. |
| vérifié | La seconde exécution indépendante, avec un autre auteur, a refait la mesure et retrouvé la même valeur. |
| publiable | La seconde exécution indépendante a signé dans le dossier ; le record peut être cité et part au relevé mensuel avec son kit. |
| retiré | Le record n'est plus valable ; la raison est écrite dans son dossier. |

### Organisation du dépôt

```
REGISTRE.md                     le registre, une ligne par record ou jalon
gabarits/record/                gabarit d'un dossier de record (LR)
gabarits/jalon/                 gabarit d'un dossier de jalon vérifié (J)
gabarits/protocole.md           gabarit d'un protocole de mesure
outils/verifie_public.py        contrôle avant toute publication
```

### Licence

Apache 2.0, voir [`LICENSE`](LICENSE).

## English

### What these records are

This repository publishes LTS **lab records**: measurements taken on a
**test bench** or in **simulation**, with everything a third party needs to
recompute the figure on their own.

Accepted benches: simulated buildings of the Digital Test Campus, public
datasets with known ground truth, hardware bench.

Each record states:

- a claim, a value and its unit;
- the protocol followed;
- the dataset used, with its version and licence;
- the hardware, the random seed and the date of measurement;
- the command that reproduces the figure;
- the commit hash of LTS_BUILDING_MVP, the private repository of the
  measured software: it serves internal traceability, and the kit is what
  lets a third party recompute;
- the limits of the measurement;
- the label "test bench" or "simulation";
- a recomputation kit: KARA outputs, ground truth and the scoring script;
- an independent second run that finds the same value: done by quality
  assurance or by the session the protocol names, always by a different
  author than the measurement's.

A **verified milestone** follows the same rules without a numeric value: it
attests that something was done and proven on the bench.

[`REGISTRE.md`](REGISTRE.md) lists records (`LR-YYYY-NN`) and verified
milestones (`J-YYYY-NN`), one line each. Every line links to the full record
folder.

### What they are not

- **Never a result on a real building.** A record describes what was measured
  on a test bench or in simulation, under the conditions written in its
  folder, and nothing more.
- Not a performance promise for any customer.
- Not a figure announced before it was measured: until a measurement exists,
  the register says nothing about it.
- Not a figure published on trust: a record becomes "publishable" only after
  the independent second run has redone it on its side and signed in its
  folder.
- Not a failure dressed up: a failed record is not published, it is fixed.

### Statuses

| Status (FR) | Meaning |
|---|---|
| mesuré | Measured; the record folder is complete. |
| vérifié | The independent second run, by a different author, redid the measurement and found the same value. |
| publiable | The independent second run signed in the folder; the record may be cited and goes to the monthly report with its kit. |
| retiré | Withdrawn; the reason is written in its folder. |

### Licence

Apache 2.0, see [`LICENSE`](LICENSE).
