# -*- coding: utf-8 -*-
"""Export et alertes."""

from datetime import datetime
import csv
import os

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
    # Créer le dossier parent si nécessaire
    dossier = os.path.dirname(cheminFichier)
    if dossier:
        os.makedirs(dossier, exist_ok=True)
    
    # Déterminer si le fichier existe déjà
    fichier_existe = os.path.exists(cheminFichier)
    
    # Ouvrir en mode 'a' (append) si existe, sinon 'w' (write)
    mode = 'a' if fichier_existe else 'w'
    
    with open(cheminFichier, mode, newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=sep)
        
        # Écrire l'en-tête uniquement si le fichier est nouveau
        if not fichier_existe:
            writer.writerow(["reference", "nom", "categorie", "pu", "qte", "valeur"])
        
        # Écrire les données des articles
        for r in inv.articles:
            art = inv.articles[r]
            v = art.prix_unitaire * art.quantite
            writer.writerow([
                str(art.reference),
                art.nom,
                art.categorie,
                str(art.prix_unitaire),
                str(art.quantite),
                str(v)
            ])
    
    # Retourne le nombre de lignes écrites (hors en-tête)
    return len(inv.articles)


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