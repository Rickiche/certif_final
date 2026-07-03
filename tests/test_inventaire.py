# -*- coding: utf-8 -*-
import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from inventaire import Article, Inventaire
import rapports


class TestInventaire(unittest.TestCase):

    def test_ajout_article(self):
        inv = Inventaire()
        inv.ajout_article(Article("A1", "Clavier", "Peripherique", 25.0, 10))
        self.assertEqual(len(inv.articles), 1)

    def test_entree_stock(self):
        inv = Inventaire()
        inv.ajouter_article(Article("A1", "Clavier", "Peripherique", 25.0, 10))
        inv.entree_stock("A1", 5, "01/02/2026")
        self.assertEqual(inv.articles["A1"].quantite, 15)

    def test_valeur_totale(self):
        inv = Inventaire()
        inv.ajouter_article(Article("A1", "Clavier", "Peripherique", 25.0, 10))
        inv.ajouter_article(Article("A2", "Souris", "Peripherique", 10.0, 4))
        self.assertEqual(inv.valeur_totale(), 300.0)

    def test_valeur_par_categorie(self):
        inv = Inventaire()
        inv.ajouter_article(Article("A1", "Clavier", "Peripherique", 25.0, 10))
        valeurs = rapports.valeur_par_categorie(inv.articles)
        self.assertEqual(valeurs["Peripherique"], 250.0)


if __name__ == "__main__":
    unittest.main()
