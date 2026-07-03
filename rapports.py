# -*- coding: utf-8 -*-
"""Rapports et statistiques sur l'inventaire."""

from datetime import datetime


def total_sorties_par_article(articles, mouvements):
    """Calcule le total des quantites sorties pour chaque article."""
    resultats = {}
    for ref in articles:
        total = 0
        for m in mouvements:
            if m["ref"] == ref and m["type"] == "sortie":
                total += m["qte"]
        resultats[ref] = total
    return resultats


def rapport_periode(mouvements, debut_str, fin_str):
    """Retourne les mouvements compris entre deux dates (incluses)."""
    debut = datetime.strptime(debut_str, "%d/%m/%Y")
    fin = datetime.strptime(fin_str, "%d/%m/%Y")
    selection = []
    for m in mouvements:
        if debut <= m["date"] <= fin:
            selection.append(m)
    return selection


def valeur_par_categorie(articles):
    """Valeur du stock regroupee par categorie."""
    valeurs = {}
    for ref in articles:
        a = articles[ref]
        if a.categorie not in valeurs:
            valeurs[a.categorie] = 0
        valeurs[a.categorie] += a.prix_unitaire * a.quantite
    return valeurs
