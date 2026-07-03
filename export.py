# -*- coding: utf-8 -*-
"""Export et alertes."""

from datetime import datetime
import csv

with open('articles.csv', 'r') as file:
    reader = csv.reader(file, delimiter=';')
    for row in reader:
        print(row)

def parseDateSaisie(s):
    # accepte les deux separateurs rencontres dans les fichiers clients
    if "-" in s:
        return datetime.strptime(s, "%d-%m-%Y")
    return datetime.strptime(s, "%d/%m/%Y")


def exportCSV(inv, cheminFichier, sep=";"):
    # Utilisation du module csv pour un meilleur formatage
    with open(cheminFichier, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=sep)
        
        # Écrire l'en-tête
        writer.writerow(["reference", "nom", "categorie", "pu", "qte", "valeur"])
        
        # Écrire les articles
        total = 0
        for r in inv.articles:
            art = inv.articles[r]
            v = art.prix_unitaire * art.quantite
            total += v
            writer.writerow([
                str(art.reference), 
                art.nom, 
                art.categorie, 
                str(art.prix_unitaire), 
                str(art.quantite), 
                str(v)
            ])
        
        # Écrire la ligne TOTAL
        writer.writerow(["TOTAL", "", "", "", "", str(total)])
    
    return len(inv.articles) + 2  # +2 pour l'en-tête et la ligne TOTAL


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
    
    with open(cheminFichier, "w", encoding='utf-8') as f:
        for x in liste:
            f.write(x + "\n")
    
    return len(liste)