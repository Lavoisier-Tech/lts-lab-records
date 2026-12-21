"""Contrôle avant publication : refuse tout fichier qui ne doit pas entrer dans ce dépôt public.

Usage :
    python outils/verifie_public.py [chemins...] [--liste FICHIER] [--historique]

Sans chemin, lit tous les fichiers suivis par git (ou, hors git, tous les fichiers du dossier).

Règles intégrées, sans aucun nom propre :
    - adresse électronique ;
    - montant (chiffre accolé à un symbole ou à un nom de monnaie) ;
    - secret (bloc de clé privée, préfixes de jetons connus, affectation d'un mot de passe ou d'une clé) ;
    - tiret long (U+2014) ;
    - fichier binaire (non lisible par ce contrôle, donc refusé).

Règles par liste noire : noms de fournisseurs et d'hébergeurs, noms d'IA autres que KARA, mots interdits.
La liste ne vit PAS dans le dépôt (la publier reviendrait à publier les noms). Par défaut elle est lue dans
`.git/info/liste-noire.txt` du clone, ou dans le fichier donné par --liste. Format : une entrée par ligne,
sections `[fournisseur]`, `[ia]`, `[mot]`, commentaires après `#`.
La section `[chemin]` donne des préfixes de chemins internes, refusés où qu'ils commencent.
La section `[exception]` donne des textes exacts admis tels quels, retirés de la ligne avant tout contrôle.
La section `[auteur_admis]` donne les adresses admises, telles quelles, dans les seuls champs auteur et
committer des commits (--historique). Partout ailleurs, dans un message ou un fichier, elles restent refusées.
Sans liste noire, le contrôle est incomplet : il sort 2 et ne déclare rien propre.

--historique lit en plus les messages, auteurs et adresses de tous les commits de HEAD, et le contenu de
chaque fichier atteignable depuis HEAD, y compris dans les commits antérieurs.

Sortie : 0 propre, 1 trouvailles, 2 contrôle impossible.
"""
import argparse
import os
import re
import subprocess
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REGLES = {
    "adresse électronique": re.compile(r"[A-Za-z0-9._%+-]+[@\uFF20][A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+"),
    "montant": re.compile(
        r"\d[\d\s.,]*\s?(?:[€£¥]|\bk€|\bM€|\b(?:EUR|USD|GBP|CHF|euros?|dollars?|centimes?)\b)"
        r"|[€£¥$]\s?\d",
        re.I,
    ),
    "secret": re.compile(
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----"
        r"|\bAKIA[0-9A-Z]{16}\b"
        r"|\bgh[pousr]_[A-Za-z0-9]{30,}"
        r"|\bgithub_pat_[A-Za-z0-9_]{20,}"
        r"|\bsk-[A-Za-z0-9_-]{20,}"
        r"|\bxox[abprs]-[A-Za-z0-9-]{10,}"
        r"|\bAIza[0-9A-Za-z_-]{35}"
        r"|\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}"
        r"|(?i:\b(?:api[_-]?key|secret|token|password|passwd|mot[_ ]de[_ ]passe|mdp)\b\s*[:=]\s*[\"']?[^\s\"'<>`]{8,})"
    ),
    "tiret long": re.compile("\u2014"),
}

IGNORES = {".git"}
EXCEPTIONS = []


def git(*a):
    r = subprocess.run(["git", "-C", RACINE, *a], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace")


def chemin_liste_par_defaut():
    code, sortie = git("rev-parse", "--git-path", "info/liste-noire.txt")
    if code != 0:
        return None
    p = sortie.strip()
    return p if os.path.isabs(p) else os.path.join(RACINE, p)


def lire_liste(chemin):
    regles = {}
    admis = set()
    chemins = []
    section = "mot"
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            ligne = ligne.split("#", 1)[0].strip()
            if not ligne:
                continue
            m = re.fullmatch(r"\[(\w+)\]", ligne)
            if m:
                section = m.group(1)
                continue
            if section == "auteur_admis":
                admis.add(ligne)
                continue
            if section == "exception":
                EXCEPTIONS.append(ligne)
                continue
            if section == "chemin":
                chemins.append(re.escape(ligne))
                continue
            nom = {"fournisseur": "nom de fournisseur", "ia": "nom d'IA autre que KARA"}.get(section, "mot interdit")
            regles.setdefault(nom, []).append(re.escape(ligne))
    regles = {nom: re.compile(r"(?<![\w])(?:" + "|".join(motifs) + r")(?![\w])", re.I) for nom, motifs in regles.items()}
    if chemins:
        regles["chemin interne"] = re.compile(r"(?<![\w])(?:" + "|".join(chemins) + ")", re.I)
    return regles, admis


def fichiers_a_lire(chemins):
    if chemins:
        for c in chemins:
            if os.path.isdir(c):
                for base, dossiers, noms in os.walk(c):
                    dossiers[:] = [d for d in dossiers if d not in IGNORES]
                    for n in noms:
                        yield os.path.join(base, n)
            else:
                yield c
        return
    code, sortie = git("ls-files", "-z")
    if code == 0 and sortie:
        for rel in sortie.split("\0"):
            if rel:
                yield os.path.join(RACINE, rel)
        return
    yield from fichiers_a_lire([RACINE])


def examiner(etiquette, texte, regles, trouvailles):
    for num, ligne in enumerate(texte.splitlines(), 1):
        for exception in EXCEPTIONS:
            ligne = ligne.replace(exception, "")
        for nom, motif in regles.items():
            m = motif.search(ligne)
            if m:
                extrait = ligne[max(0, m.start() - 40):m.end() + 40].strip()
                trouvailles.append((nom, f"{etiquette}:{num}", extrait))


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("chemins", nargs="*")
    p.add_argument("--liste", help="liste noire hors dépôt")
    p.add_argument("--historique", action="store_true", help="lire aussi les commits de HEAD")
    a = p.parse_args()

    chemin_liste = a.liste or chemin_liste_par_defaut()
    if not chemin_liste or not os.path.isfile(chemin_liste):
        print("CONTRÔLE IMPOSSIBLE : liste noire absente (voir l'aide). Rien n'est déclaré propre.")
        return 2
    regles = dict(REGLES)
    noires, admis = lire_liste(chemin_liste)
    regles.update(noires)

    trouvailles = []
    n = 0
    for chemin in fichiers_a_lire(a.chemins):
        rel = os.path.relpath(chemin, RACINE).replace(os.sep, "/")
        n += 1
        examiner(rel + " (nom)", rel, regles, trouvailles)
        with open(chemin, "rb") as f:
            brut = f.read()
        try:
            texte = brut.decode("utf-8")
        except UnicodeDecodeError:
            trouvailles.append(("fichier binaire", rel, "non lisible en UTF-8 : à vérifier à la main"))
            continue
        if "\0" in texte:
            trouvailles.append(("fichier binaire", rel, "octet nul : à vérifier à la main"))
            continue
        examiner(rel, texte, regles, trouvailles)

    if a.historique:
        code, sortie = git("log", "--format=%H%x1f%an%x1f%ae%x1f%cn%x1f%ce%x1f%B%x00")
        if code != 0:
            print("CONTRÔLE IMPOSSIBLE : historique git illisible.")
            return 2
        for bloc in sortie.split("\0"):
            bloc = bloc.strip()
            if not bloc:
                continue
            sha, auteur, adr_auteur, committer, adr_committer, message = bloc.split("\x1f", 5)
            ici = "commit " + sha[:9]
            examiner(ici + " (auteur)", auteur, regles, trouvailles)
            examiner(ici + " (committer)", committer, regles, trouvailles)
            for champ, adresse in (("adresse auteur", adr_auteur), ("adresse committer", adr_committer)):
                if adresse not in admis:
                    examiner(f"{ici} ({champ})", adresse, regles, trouvailles)
            examiner(ici, message, regles, trouvailles)
        # Chaque chemin que l'historique a jamais porté : rev-list --objects ne garde qu'un chemin par objet.
        code, sortie = git("-c", "core.quotepath=false", "log", "--format=", "--name-only", "--no-renames", "HEAD")
        for rel in sorted(set(l for l in sortie.splitlines() if l)):
            examiner(f"historique {rel} (nom)", rel, regles, trouvailles)
        code, sortie = git("rev-list", "--objects", "HEAD")
        vus = set()
        for ligne in sortie.splitlines():
            sha, _, rel = ligne.partition(" ")
            if not rel or sha in vus:
                continue
            vus.add(sha)
            code, genre = git("cat-file", "-t", sha)
            if genre.strip() != "blob":
                continue
            brut = subprocess.run(["git", "-C", RACINE, "cat-file", "blob", sha], capture_output=True).stdout
            try:
                texte = brut.decode("utf-8")
            except UnicodeDecodeError:
                trouvailles.append(("fichier binaire", f"objet {sha[:9]} {rel}", "dans l'historique"))
                continue
            examiner(f"objet {sha[:9]} {rel}", texte, regles, trouvailles)

    print(f"{n} fichier(s) lu(s), liste noire chargée ({', '.join(noires) or 'vide'})"
          + (", historique lu" if a.historique else ""))
    if trouvailles:
        for nom, ou, extrait in trouvailles:
            print(f"  [{nom}] {ou} : {extrait[:160]}")
        print(f"REFUS : {len(trouvailles)} trouvaille(s)")
        return 1
    print("PROPRE : aucune trouvaille")
    return 0


if __name__ == "__main__":
    sys.exit(main())
