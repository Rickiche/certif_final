# -*- coding: utf-8 -*-
"""Test de l'inventaire avec export CSV."""

from inventaire import Inventaire, Article
from export import exportCSV, ArticlesEnAlerte, export_alertes
import os


file_path = 'articles.csv'
if os.path.exists(file_path):
   print("The file exists.")
else:
   print("The file does not exist.")


# Créer un inventaire
inv = Inventaire()

# Ajouter des articles
inv.ajouter_article(Article("REF001", "Laptop", "Informatique", 1200.50, 10))
inv.ajouter_article(Article("REF002", "Souris", "Informatique", 25.99, 3))
inv.ajouter_article(Article("REF003", "Clavier", "Informatique", 45.90, 2))
inv.ajouter_article(Article("REF004", "Écran", "Informatique", 350.00, 8))
inv.ajouter_article(Article("REF005", "Cahier", "Bureau", 2.50, 20))

# Exporter en CSV
nb_lignes = exportCSV(inv, "articles.csv", ";")
print(f"Fichier articles.csv créé avec {nb_lignes} lignes")

# Voir les articles en alerte
alertes = ArticlesEnAlerte(inv)
print(f"Articles en alerte (stock < 5) : {alertes}")

# Exporter les alertes
nb_alertes = export_alertes(inv, "alertes.txt")
print(f"Fichier alertes.txt créé avec {nb_alertes} alertes")