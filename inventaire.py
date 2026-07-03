# -*- coding: utf-8 -*-
"""Gestion d'inventaire - module principal."""

from datetime import datetime


class Article:
    def __init__(self, reference, nom, categorie, prix_unitaire, quantite=0):
        self.reference = reference
        self.nom = nom
        self.categorie = categorie
        self.prix_unitaire = prix_unitaire
        self.quantite = quantite


class Inventaire:
    def __init__(self):
        self.articles = {}
        self.mouvements = []

    def ajouter_article(self, article):
        self.articles[article.reference] = article

    def entree_stock(self, reference, quantite, date_str):
        article = self.articles[reference]
        article.quantite += quantite
        date = datetime.strptime(date_str, "%d/%m/%Y")
        self.mouvements.append(
            {"ref": reference, "type": "entree", "qte": quantite, "date": date}
        )

    def sortie_stock(self, reference, quantite, date_str):
        article = self.articles[reference]
        article.quantite -= quantite
        date = datetime.strptime(date_str, "%d/%m/%Y")
        self.mouvements.append(
            {"ref": reference, "type": "sortie", "qte": quantite, "date": date}
        )

    def valeur_totale(self):
        total = 0
        for ref in self.articles:
            a = self.articles[ref]
            total += a.prix_unitaire * a.quantite
        return total
