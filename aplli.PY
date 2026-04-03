from flask import Flask, render_template, request, redirect
import csv, os
app = Flask(_name_)
FICHIER = "livres.csv"
# Initialiser fichier si n'existe pas
def initialiser_fichier():
    if not os.path.exists(FICHIER):
        with open(FICHIER, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Titre", "Auteur", "Prix", "Stock"])
# Lire livres
def lire_livres():
    livres = []
    with open(FICHIER, 'r') as f:
        reader = csv.DictReader(f)
        for ligne in reader:
            livres.append(ligne)
    return livres
# Ajouter livre
def ajouter_livre_csv(data):
    with open(FICHIER, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([data['id'], data['titre'], data['auteur'], data['prix'], data['stock']])
# Routes
@app.route("/")
def index():
    livres = lire_livres()
    return render_template("index.html", livres=livres)
@app.route("/ajouter", methods=["POST"])
def ajouter():
    data = {
        'id': request.form['id'],
        'titre': request.form['titre'],
        'auteur': request.form['auteur'],
        'prix': request.form['prix'],
        'stock': request.form['stock']
    }
    ajouter_livre_csv(data)
    return redirect("/")
@app.route("/rechercher", methods=["POST"])
def rechercher():
    titre_recherche = request.form['titre_recherche'].lower()
    livres = [l for l in lire_livres() if titre_recherche in l['Titre'].lower()]
    return render_template("index.html", livres=l
