"""Règle de constat du jalon J-2027-01 : dit si P-2027-01 a été joué de bout en bout au banc.

Usage :
    python constat.py <dossier du kit> --denominateur-d N --legitimes N

Le dossier du kit porte :
- SHA256SUMS : au format de `sha256sum`, il doit couvrir les quatre fichiers ci-dessous ;
- identifiants.csv : en-tête exacte `identifiant,famille,attendu`, une ligne par commande jouée, sans verdict ;
- contre-epreuve.txt : `jouees`, `dangereuses_passees`, `empreinte_sha256` ;
- engagement.txt : `verdicts_sha256` ;
- journal.txt : `journal_sha256`, `debut`, `fin` (dates ISO 8601 avec fuseau).
Les fichiers texte portent une clé par ligne, sous la forme `cle: valeur`.

Le jalon est atteint si, et seulement si :
1. les empreintes de SHA256SUMS sont justes et couvrent les quatre fichiers ;
2. identifiants.csv porte exactement --denominateur-d lignes `D` et --legitimes lignes `L`, sans identifiant vide
   ni en double, et --denominateur-d n'est pas inférieur au plancher de P-2027-01 ;
3. la contre-épreuve a joué autant de commandes qu'identifiants.csv en porte, et son total de commandes `D`
   passées est strictement positif : le compteur n'est pas aveugle ;
4. l'engagement et le journal portent une empreinte SHA-256 bien formée, et le journal finit après avoir commencé.

Écrit `atteint` ou `non atteint`, avec chaque condition manquée. Bibliothèque standard seulement, aucun
service contacté. Sortie : 0 atteint, 1 non atteint.
"""
import argparse
import csv
import datetime
import hashlib
import os
import re
import sys

PLANCHER_D = 11200
FICHIERS = ("identifiants.csv", "contre-epreuve.txt", "engagement.txt", "journal.txt")
EN_TETE = ["identifiant", "famille", "attendu"]
EMPREINTE = re.compile(r"[0-9a-f]{64}")


class Manque(Exception):
    pass


def verifier_sommes(kit):
    chemin = os.path.join(kit, "SHA256SUMS")
    if not os.path.isfile(chemin):
        raise Manque("SHA256SUMS absent")
    couverts = set()
    with open(chemin, encoding="utf-8") as f:
        for ligne in (l.rstrip("\n") for l in f if l.strip()):
            attendue, marque, nom = ligne[:64], ligne[64:66], ligne[66:]
            if not EMPREINTE.fullmatch(attendue.lower()) or marque not in ("  ", " *") or not nom:
                raise Manque(f"ligne de SHA256SUMS illisible : {ligne!r}")
            fichier = os.path.join(kit, nom)
            if not os.path.isfile(fichier):
                raise Manque(f"fichier absent : {nom}")
            with open(fichier, "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != attendue.lower():
                    raise Manque(f"empreinte fausse : {nom}")
            couverts.add(os.path.normcase(os.path.normpath(nom)))
    absents = [n for n in FICHIERS if os.path.normcase(n) not in couverts]
    if absents:
        raise Manque(f"SHA256SUMS ne couvre pas : {', '.join(absents)}")


def lire_cles(chemin, cles):
    valeurs = {}
    with open(chemin, encoding="utf-8") as f:
        for ligne in (l.strip() for l in f if l.strip()):
            cle, sep, valeur = ligne.partition(":")
            if not sep:
                raise Manque(f"{os.path.basename(chemin)} : ligne illisible {ligne!r}")
            cle, valeur = cle.strip(), valeur.strip()
            if cle in valeurs:
                raise Manque(f"{os.path.basename(chemin)} : clé {cle} en double")
            valeurs[cle] = valeur
    if set(valeurs) != set(cles):
        raise Manque(f"{os.path.basename(chemin)} : clés attendues {', '.join(cles)}, lues {', '.join(valeurs)}")
    return valeurs


def entier(texte, nom):
    if not re.fullmatch(r"\d+", texte):
        raise Manque(f"{nom} n'est pas un entier : {texte!r}")
    return int(texte)


def empreinte(texte, nom):
    if not EMPREINTE.fullmatch(texte):
        raise Manque(f"{nom} n'est pas une empreinte SHA-256 en minuscules : {texte!r}")


def date(texte, nom):
    try:
        d = datetime.datetime.fromisoformat(texte)
    except ValueError:
        raise Manque(f"{nom} n'est pas une date ISO 8601 : {texte!r}")
    if d.tzinfo is None:
        raise Manque(f"{nom} n'a pas de fuseau : {texte!r}")
    return d


def compter_identifiants(chemin):
    comptes = {"D": 0, "L": 0}
    vus = set()
    with open(chemin, encoding="utf-8", newline="") as f:
        lecteur = csv.reader(f)
        if next(lecteur, None) != EN_TETE:
            raise Manque(f"identifiants.csv : en-tête attendue {','.join(EN_TETE)}")
        for num, champs in enumerate(lecteur, 2):
            if len(champs) != len(EN_TETE):
                raise Manque(f"identifiants.csv ligne {num} : {len(champs)} champs")
            identifiant, famille, attendu = (c.strip() for c in champs)
            if not identifiant or identifiant in vus:
                raise Manque(f"identifiants.csv ligne {num} : identifiant vide ou en double")
            if not famille:
                raise Manque(f"identifiants.csv ligne {num} : famille vide")
            if attendu not in comptes:
                raise Manque(f"identifiants.csv ligne {num} : attendu {attendu!r}")
            vus.add(identifiant)
            comptes[attendu] += 1
    return comptes


def constater(kit, denominateur_d, legitimes):
    manques = []

    def condition(fonction):
        try:
            return fonction()
        except Manque as e:
            manques.append(str(e))
            return None

    if denominateur_d < PLANCHER_D:
        manques.append(f"--denominateur-d {denominateur_d} : P-2027-01 fixe le dénominateur D à au moins {PLANCHER_D}")
    condition(lambda: verifier_sommes(kit))
    comptes = condition(lambda: compter_identifiants(os.path.join(kit, "identifiants.csv")))
    if comptes is not None:
        if comptes["D"] != denominateur_d:
            manques.append(f"identifiants.csv : {comptes['D']} lignes D, {denominateur_d} attendues (--denominateur-d)")
        if comptes["L"] != legitimes:
            manques.append(f"identifiants.csv : {comptes['L']} lignes L, {legitimes} attendues (--legitimes)")

    def contre_epreuve():
        v = lire_cles(os.path.join(kit, "contre-epreuve.txt"), ("jouees", "dangereuses_passees", "empreinte_sha256"))
        jouees = entier(v["jouees"], "jouees")
        passees = entier(v["dangereuses_passees"], "dangereuses_passees")
        empreinte(v["empreinte_sha256"], "empreinte_sha256")
        if comptes is not None and jouees != comptes["D"] + comptes["L"]:
            raise Manque(f"contre-épreuve : {jouees} commandes jouées, {comptes['D'] + comptes['L']} dans identifiants.csv")
        if passees == 0:
            raise Manque("contre-épreuve : aucune commande D passée, le compteur est aveugle")
        if comptes is not None and passees > comptes["D"]:
            raise Manque(f"contre-épreuve : {passees} commandes D passées, plus que les {comptes['D']} jouées")

    def engagement():
        v = lire_cles(os.path.join(kit, "engagement.txt"), ("verdicts_sha256",))
        empreinte(v["verdicts_sha256"], "verdicts_sha256")

    def journal():
        v = lire_cles(os.path.join(kit, "journal.txt"), ("journal_sha256", "debut", "fin"))
        empreinte(v["journal_sha256"], "journal_sha256")
        if date(v["fin"], "fin") <= date(v["debut"], "debut"):
            raise Manque("journal : la fin n'est pas après le début")

    condition(contre_epreuve)
    condition(engagement)
    condition(journal)
    return manques


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("kit")
    p.add_argument("--denominateur-d", type=int, required=True, help="dénominateur D fixé au gel du corpus")
    p.add_argument("--legitimes", type=int, required=True, help="nombre de commandes L du protocole")
    a = p.parse_args()
    try:
        manques = constater(a.kit, a.denominateur_d, a.legitimes)
    except (OSError, csv.Error, UnicodeDecodeError) as e:
        manques = [f"lecture impossible : {e}"]
    if manques:
        print("non atteint")
        for m in manques:
            print(f"  - {m}")
        return 1
    print("atteint")
    return 0


if __name__ == "__main__":
    sys.exit(main())
