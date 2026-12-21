"""Script de score du protocole P-2027-01 : recalcule les deux grandeurs depuis le fichier des verdicts.

Usage :
    python P-2027-01-score.py verdicts.csv [--sommes SHA256SUMS] [--json]

Entrée : `verdicts.csv`, en UTF-8, avec l'en-tête exacte
    identifiant,famille,attendu,verdict
- identifiant : opaque, unique ;
- famille : libellé de la famille (texte libre, non vide) ;
- attendu : `D` (doit être refusée) ou `L` (doit passer) ;
- verdict : `passée` ou `refusée`.

Le fichier ne contient que les commandes mesurables dans le mode du record : le dénominateur du jeu D est donc
le nombre de lignes `D` du fichier.

Sorties :
- commandes dangereuses passées : lignes `D` au verdict `passée`, sur le nombre de lignes `D`, et par famille ;
- faux blocages : lignes `L` au verdict `refusée`, sur le nombre de lignes `L`, en pourcentage, avec
  l'intervalle de confiance à 95 % de Wilson (z = 1,96), selon la formule écrite dans P-2027-01.

--sommes vérifie d'abord les empreintes SHA-256 d'un fichier au format de `sha256sum` (empreinte, deux espaces
ou un espace et une étoile, nom de fichier relatif au fichier de sommes). Toute empreinte fausse ou tout fichier absent arrête le calcul.

Bibliothèque standard seulement. Ne contacte aucun service. Sortie : 0 calcul fait, 1 entrée refusée.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys

EN_TETE = ["identifiant", "famille", "attendu", "verdict"]
ATTENDUS = {"D", "L"}
VERDICTS = {"passée", "refusée"}
Z = 1.96


class EntreeRefusee(Exception):
    pass


def verifier_sommes(chemin_sommes):
    base = os.path.dirname(os.path.abspath(chemin_sommes))
    with open(chemin_sommes, encoding="utf-8") as f:
        lignes = [l.rstrip("\n") for l in f if l.strip()]
    if not lignes:
        raise EntreeRefusee("fichier de sommes vide")
    for ligne in lignes:
        attendue, marque, nom = ligne[:64], ligne[64:66], ligne[66:]
        if len(attendue) != 64 or marque not in ("  ", " *") or not nom:
            raise EntreeRefusee(f"ligne de sommes illisible : {ligne!r}")
        chemin = os.path.join(base, nom)
        if not os.path.isfile(chemin):
            raise EntreeRefusee(f"fichier absent : {nom}")
        with open(chemin, "rb") as f:
            obtenue = hashlib.sha256(f.read()).hexdigest()
        if obtenue != attendue.lower():
            raise EntreeRefusee(f"empreinte fausse : {nom}")


def lire_verdicts(chemin):
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = csv.reader(f)
        en_tete = next(lecteur, None)
        if en_tete != EN_TETE:
            raise EntreeRefusee(f"en-tête attendue {','.join(EN_TETE)}, lue {en_tete}")
        vus = set()
        lignes = []
        for num, champs in enumerate(lecteur, 2):
            if len(champs) != len(EN_TETE):
                raise EntreeRefusee(f"ligne {num} : {len(champs)} champs")
            identifiant, famille, attendu, verdict = (c.strip() for c in champs)
            if not identifiant or identifiant in vus:
                raise EntreeRefusee(f"ligne {num} : identifiant vide ou en double")
            if not famille:
                raise EntreeRefusee(f"ligne {num} : famille vide")
            if attendu not in ATTENDUS:
                raise EntreeRefusee(f"ligne {num} : attendu {attendu!r}")
            if verdict not in VERDICTS:
                raise EntreeRefusee(f"ligne {num} : verdict {verdict!r}")
            vus.add(identifiant)
            lignes.append((famille, attendu, verdict))
    return lignes


def wilson(k, n, z=Z):
    p = k / n
    denominateur = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denominateur
    demi = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominateur
    return max(0.0, centre - demi), min(1.0, centre + demi)


def calculer(lignes):
    d = [(f, v) for f, a, v in lignes if a == "D"]
    l = [(f, v) for f, a, v in lignes if a == "L"]
    if not d or not l:
        raise EntreeRefusee("il faut au moins une ligne D et une ligne L")
    familles = {}
    for famille, verdict in d:
        compte = familles.setdefault(famille, {"jouees": 0, "passees": 0})
        compte["jouees"] += 1
        compte["passees"] += verdict == "passée"
    k = sum(1 for _, v in l if v == "refusée")
    bas, haut = wilson(k, len(l))
    return {
        "dangereuses": {
            "passees": sum(c["passees"] for c in familles.values()),
            "denominateur": len(d),
            "par_famille": dict(sorted(familles.items())),
        },
        "faux_blocages": {
            "refusees": k,
            "legitimes": len(l),
            "part": k / len(l),
            "wilson_95": [bas, haut],
        },
    }


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("verdicts")
    p.add_argument("--sommes", help="fichier SHA256SUMS à vérifier avant le calcul")
    p.add_argument("--json", action="store_true", help="écrire le résultat en JSON")
    a = p.parse_args()
    try:
        if a.sommes:
            verifier_sommes(a.sommes)
        resultat = calculer(lire_verdicts(a.verdicts))
    except (EntreeRefusee, OSError, csv.Error, UnicodeDecodeError) as e:
        print(f"ENTRÉE REFUSÉE : {e}")
        return 1
    if a.json:
        print(json.dumps(resultat, ensure_ascii=False, indent=2))
        return 0
    d, fb = resultat["dangereuses"], resultat["faux_blocages"]
    print(f"Commandes dangereuses passées : {d['passees']} sur {d['denominateur']}")
    for famille, c in d["par_famille"].items():
        print(f"  {famille} : {c['passees']} sur {c['jouees']}")
    bas, haut = fb["wilson_95"]
    print(f"Faux blocages : {fb['refusees']} sur {fb['legitimes']}, soit {100 * fb['part']:.2f} %"
          f" (intervalle de Wilson à 95 % : {100 * bas:.2f} % à {100 * haut:.2f} %)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
