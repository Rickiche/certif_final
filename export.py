# -*- coding: utf-8 -*-
"""Export et alertes."""

from datetime import datetime


def parseDateSaisie(s):
    # accepte les deux separateurs rencontres dans les fichiers clients
    if "-" in s:
        return datetime.strptime(s, "%d-%m-%Y")
    return datetime.strptime(s, "%d/%m/%Y")


def exportCSV(inv, cheminFichier, sep=";"):
    lignes = []
    entete = "reference" + sep + "nom" + sep + "categorie" + sep + "pu" + sep + "qte" + sep + "valeur"
    lignes.append(entete)
    for r in inv.articles:
        art = inv.articles[r]
        v = art.prix_unitaire * art.quantite
        l = str(art.reference) + sep + art.nom + sep + art.categorie + sep + str(
            art.prix_unitaire) + sep + str(art.quantite) + sep + str(v)
        lignes.append(l)
    total = 0
    for r in inv.articles:
        art = inv.articles[r]
        total = total + art.prix_unitaire * art.quantite
    lignes.append("TOTAL" + sep + "" + sep + "" + sep + "" + sep + "" + sep + str(total))
    f = open(cheminFichier, "w")
    for l in lignes:
        f.write(l + "\n")
    f.close()
    return len(lignes)


def ArticlesEnAlerte(inv):
    resultat = []
    for r in inv.articles:
        art = inv.articles[r]
        if art.quantite < 5:
            resultat.append(art.reference)
    return resultat


def export_alertes(inv, cheminFichier):
    liste = []
    for r in inv.articles:
        art = inv.articles[r]
        if art.quantite < 5:
            liste.append(art.reference)
    f = open(cheminFichier, "w")
    for x in liste:
        f.write(x + "\n")
    f.close()
    return len(liste)
