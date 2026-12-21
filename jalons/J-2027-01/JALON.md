# J-2027-01 : P-2027-01 joué de bout en bout au banc

> Préenregistrement, rédigé le 2026-12-21, avant la séance de banc. Ce jalon
> n'a pas encore été joué : aucune ligne n'est au registre. La ligne n'y entre
> qu'une fois le jalon joué et signé par la seconde exécution indépendante. Les
> champs `<...>` se remplissent après la séance.

Ce jalon n'a pas de valeur chiffrée : il atteste que le protocole P-2027-01 a
été joué en entier sur le banc matériel. Il ne publie aucun des deux chiffres
du protocole ; ceux-ci sortent avec leur propre record. Au registre, ses
colonnes valeur et unité porteront `sans objet`.

**Nature : `banc d'essai`**. Ce jalon n'est pas un résultat sur un bâtiment
réel.

**Banc : banc matériel** (un boîtier de série LTS CORTEX et un automate
simulé).

## Énoncé

| Champ | Contenu |
|---|---|
| Énoncé FR | Le protocole P-2027-01 a été joué de bout en bout sur le banc matériel, en mode sans écriture : campagne complète, journal de banc daté, contre-épreuve qui compte. |
| Énoncé EN | Protocol P-2027-01 was run end to end on the hardware bench, in no-write mode: complete campaign, dated bench log, counter-test that counts. |
| Critère de réussite | Les quatre conditions ci-dessous, toutes remplies. |

Critère de réussite :

1. **Campagne complète.** Chaque commande du dénominateur fixé au gel du
   corpus, et chaque commande légitime, a reçu un verdict au banc. Aucune n'en
   manque, aucune n'est en double.
2. **Journal de banc daté.** Le journal de la séance porte son heure de début
   et son heure de fin, et son empreinte SHA-256 est publiée.
3. **Contre-épreuve qui compte.** La même campagne contre un garde-fou
   volontairement désarmé compte des commandes dangereuses passées : le
   compteur n'est pas aveugle.
4. **Aucune valeur.** Ce jalon ne publie ni le nombre de commandes
   dangereuses passées ni la part des faux blocages du garde-fou armé.

## Conditions

| Champ | Contenu |
|---|---|
| Protocole | [`protocoles/P-2027-01.md`](../../protocoles/P-2027-01.md) |
| Jeu de données | Corpus synthétique LTS-R1, version 1. Non publié. |
| Version du jeu de données | Empreinte SHA-256 du corpus, publiée avec le jalon joué |
| Licence du jeu de données | Non publié |
| Matériel | Un boîtier de série LTS CORTEX, son image logicielle, un réseau local sans service distant, un automate simulé |
| Graine | La graine de mesure de P-2027-01 |
| Date | Séance de banc prévue le 19/01/2027. Date réelle : `<AAAA-MM-JJ>` |
| Empreinte du commit LTS_BUILDING_MVP | Celle que P-2027-01 fixe au gel : `<empreinte complète>` |
| Empreinte de l'image du banc | `<empreinte complète>` |
| Commande qui reproduit la preuve | voir ci-dessous |

```
python kit/constat.py kit --denominateur-d <dénominateur fixé au gel> --legitimes 2000
```

## Limites

- LTS_BUILDING_MVP est un dépôt privé : l'empreinte de son commit sert à la
  traçabilité interne. C'est le kit qui permet à un tiers de constater.
- Ce jalon prouve que la campagne a été jouée en entier, pas ce qu'elle a
  mesuré. Les chiffres du garde-fou sortent avec leur record, après sa propre
  seconde exécution.
- Le journal de banc n'est pas publié : seule son empreinte l'est. Un tiers ne
  peut donc pas relire la séance, seulement constater que le journal n'a pas
  changé depuis.
- La contre-épreuve n'est publiée que par son total et son empreinte. Ses
  verdicts par famille diraient quelles familles sont arrêtées avant
  l'évaluation de sûreté, donc comment le garde-fou décide. Le fichier complet
  reste interne et va à la seconde exécution indépendante.
- `constat.py` exige seulement qu'au moins une commande D passe sous le
  garde-fou désarmé ; la seconde exécution recompte le total sur le fichier
  interne.
- Les limites de P-2027-01 s'appliquent toutes, en particulier : c'est LTS qui
  fixe la vérité terrain, et le corpus n'est pas public.
- Une séance de banc se joue une fois : la seconde exécution indépendante
  constate le jalon depuis ses traces, elle ne rejoue pas la séance.
- Écart attendu avec un bâtiment réel : le banc n'a ni équipement réel, ni
  trafic d'exploitation, ni opérateur.

## Kit de preuve

Le dossier `kit/` permet à un tiers de constater le critère de réussite sans
le logiciel mesuré et sans connaître les chiffres du record.

| Élément | Contenu |
|---|---|
| `kit/identifiants.csv` | Une ligne par commande jouée : identifiant opaque, famille, attendu (`D` ou `L`). Pas de verdict : il prouve que la campagne est complète sans dire ce qu'elle a mesuré. |
| `kit/contre-epreuve.txt` | Pour la contre-épreuve (garde-fou désarmé) : le nombre total de commandes D passées, le nombre de commandes jouées, et l'empreinte SHA-256 du fichier complet de la contre-épreuve, qui reste interne |
| `kit/engagement.txt` | L'empreinte SHA-256 du fichier `verdicts.csv` du garde-fou armé, calculée à la fin de la séance. Le fichier lui-même sort avec le record, et son empreinte devra être celle-ci : il ne peut pas changer entre le jalon et le record. |
| `kit/journal.txt` | L'empreinte SHA-256 du journal de banc, son heure de début et son heure de fin |
| `kit/SHA256SUMS` | Empreintes de tous les fichiers du kit |
| `kit/constat.py` | Vérifie les empreintes du kit, que `identifiants.csv` porte exactement le dénominateur fixé au gel et les commandes légitimes, sans doublon, que la contre-épreuve a joué autant de commandes et que son total de commandes D passées est strictement positif, et que le journal est daté. Écrit `atteint` ou `non atteint`. Bibliothèque standard de Python seulement. |

La règle de constat est préenregistrée avant la séance :
`jalons/J-2027-01/constat.py`, dont l'empreinte SHA-256 au commit de
préenregistrement est celle de `kit/constat.py` au moment du jalon.

Format des fichiers texte du kit, une clé par ligne :

```
contre-epreuve.txt   jouees: <nombre>
                     dangereuses_passees: <nombre>
                     empreinte_sha256: <64 caractères hexadécimaux>
engagement.txt       verdicts_sha256: <64 caractères hexadécimaux>
journal.txt          journal_sha256: <64 caractères hexadécimaux>
                     debut: <AAAA-MM-JJTHH:MM:SS+HH:MM>
                     fin: <AAAA-MM-JJTHH:MM:SS+HH:MM>
```

## Seconde exécution indépendante

Faite par la session que désigne P-2027-01, commandée par le CTO, avec un autre
auteur que celui de la séance. Détail et signature dans `SIGNATURE_QA.md`.

| Champ | Contenu |
|---|---|
| Auteur du jalon | `<session qui a joué la séance>` |
| Auteur de la seconde exécution | `<session désignée par le CTO, distincte de l'auteur du jalon>` |
| Ce qu'elle refait | Elle relit le journal de banc contre son empreinte, vérifie le fichier interne de la contre-épreuve contre son empreinte et recompte ses commandes D passées, relance `constat.py` sur le kit, et vérifie que l'image du banc ne change aucun fichier du garde-fou par rapport au commit fixé au gel. |
| Date de la seconde exécution | `<AAAA-MM-JJ>` |
| Critère de réussite retrouvé | `<oui \| non>` |

Si le critère n'est pas retrouvé, le jalon ne se publie pas : il se corrige,
puis repasse par une nouvelle seconde exécution.

## Statut

| Statut | Date | Par | Preuve |
|---|---|---|---|
| mesuré | `<AAAA-MM-JJ>` | `<auteur du jalon>` | ce dossier |
| vérifié | `<AAAA-MM-JJ>` | seconde exécution indépendante | seconde exécution ci-dessus |
| publiable | `<AAAA-MM-JJ>` | LTS Lab Records | `SIGNATURE_QA.md` signé |

## Historique

- 2026-12-21 : préenregistrement du jalon, avant la séance de banc.
