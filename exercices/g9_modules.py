# Application 9.1 - Utiliser la bibliothèque standard
print("APPLICATION 9.1 :")
## 1. Avec ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6], affichez la moyenne, la médiane et l'écart-type avec statistics.
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
import statistics
print("Moyenne : ", round(statistics.mean(ca_journalier), 2))
print("Médiane : ", round(statistics.median(ca_journalier), 2))
print("Ecart type : ", round(round(statistics.stdev(ca_journalier), 2), 2))

## 2. Combien de cartons de 12 pots faut-il pour livrer 70 pots de miel ? (math.ceil)
import math
print("Nombre de cartons de 12 pots pour livrer 70 pots de miel :", math.ceil(70/12))

## 3. Convertissez "2026-02-07" en date, affichez-la au format 07/02/2026, puis affichez le nom du jour en français à l'aide de la liste jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"].
text = "2026-02-07"
from datetime import date, datetime
ma_date = datetime.strptime(text, "%Y-%m-%d")
print("Ma date :", ma_date.strftime("%d/%m/%Y"))
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
print("Ce fut un", jours[ma_date.weekday()])

## 4. Tirez au sort un magasin à auditer cette semaine, avec random.seed(6) avant le tirage. Relancez plusieurs fois : le résultat change-t-il ?
import random
magasins = ["Clermont", "Riom", "Issoire"]
random.seed(6)
print("Magasins 'aléatoires' :")
print(random.choice(magasins))
print(random.choice(magasins))
print(random.choice(magasins))
print(random.choice(magasins))
print(random.choice(magasins))
print(random.choice(magasins))
### Les choix restent tout le temps les mêmes, sauf que la seed 'avance', quand on fait appel plusieurs fois à elle, elle donne un résultat différent, mais qui sera le même à chaque mise en route

## dans le guide 3, vous avez calculé une médiane « à la main ». Quels sont les avantages d'utiliser statistics.median() ? Et l'intérêt d'avoir su le faire vous-même ?
### C'est plus rapide en code et pour les choses plus complexe plus rapide en temps d'exécution.
### L'intérêt de le faire nous même est de comprendre comment ça marche






# Application 9.2 - Lire le catalogue
print("APPLICATION 9.2 :")
## 1. Lisez donnees/catalogue_produits.csv avec csv.DictReader.
import csv
with open("donnees/catalogue_produits.csv", encoding="utf-8", newline="") as fichier:
    lecteur = csv.DictReader(fichier)
    produits = list(lecteur)

## 2. Affichez le nombre de produits et le nom de chaque produit avec son prix converti en float.
print("Nombre de produits :", len(produits))
print("\n--> Liste produits : ")
for p in produits:
    print(f"{p["produit"]} : {float(p["prix_unitaire"])} €")

## 3. Calculez le prix moyen du catalogue.
liste_prix_unitaires = []
for p in produits:
    liste_prix_unitaires.append(float(p["prix_unitaire"]))
average_prix_unitaire = round(statistics.mean(liste_prix_unitaires), 2)
print("Moyenne des prix :", average_prix_unitaire, " €")

## 4. Affichez l'ensemble des origines différentes.
liste_origines = set()
for p in produits:
    liste_origines.add(p["origine"])
print("Liste des origines :", liste_origines)

## dans quel dossier devez-vous être quand vous lancez le script pour que le chemin "donnees/catalogue_produits.csv" fonctionne ? Que se passe-t-il si vous lancez le script depuis le dossier exercices ?
### Ca dépend d'où se situe le terminal. Là il faut être sur le global: fondamentaux-python



# Application 9.3 - Votre module
print("APPLICATION 9.3 :")

## 1. Créez outils.py comme ci-dessus et importez-le dans g9_modules.py.
#import outils
from outils import calculer_montant, ca_par

ventes = [
    {"magasin": "Riom", "montant": calculer_montant(5, 1.50)},
    {"magasin": "Issoire", "montant": calculer_montant(4, 5.80)},
    {"magasin": "Riom", "montant": calculer_montant(8, 3.50)},
]
print(ca_par(ventes, "magasin"))


## 2. Ajoutez à outils.py votre fonction nettoyer_texte du guide 7, importez-la et testez-la.
from outils import nettoyer_texte

print(nettoyer_texte("   j'ai 3 AMIS"))

## 3. Ajoutez print("outils chargé") tout en haut de outils.py, puis lancez g9_modules.py. Que remarquez-vous ? Retirez ensuite cette ligne.
### L'affichage ne se fait pas.





print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---
liste_lignes = []

## 1. Importez csv, statistics et date (de datetime) en haut du fichier.
import csv, statistics, datetime

## 2. Lisez donnees/catalogue_produits.csv et convertissez les prix en float.
try:
    with open("donnees/catalogue_produits.csv", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        produits = list(lecteur)
        for p in produits:
            p["prix_unitaire"] = round(float(p["prix_unitaire"]), 2)

        print(produits)

    ## 3. Calculez : le nombre de produits, le prix moyen, le prix médian, le produit le plus cher et le moins cher.

        print("Nombre de produits : ", len(produits))
        liste_lignes.append("Nombre de produits :" + str(len(produits)))
        list_prix = []
        for p in produits:
            list_prix.append(p["prix_unitaire"])
        print("Prix moyen : ", statistics.mean(list_prix))
        liste_lignes.append("Prix moyen : " + str(statistics.mean(list_prix)))
        print("Prix médian :", statistics.median(list_prix))
        liste_lignes.append("Prix médian : " + str(statistics.median(list_prix)))

        max = max(list_prix)
        min = min(list_prix)
        for p in produits:
            if p.get("prix_unitaire") == max:
                print("Produit :", p["produit"], "| Max : ", max)
                liste_lignes.append("Produit : " + p["produit"] + " | Max : " + str(max))
            if p.get("prix_unitaire") == min:
                print("Produit :", p["produit"], "| Min : ", min)
                liste_lignes.append("Produit : " + p["produit"] + " | Min : " + str(min))

    ## 4. Calculez le nombre de produits par catégorie (avec votre fonction de regroupement ou une boucle).
        nbr_produits_categories = {}
        for p in produits:
            category = p.get("categorie")
            nbr_produits_categories[category] = nbr_produits_categories.get(category, 0) + 1
        print("Nombre de produits par catégorie :", nbr_produits_categories)
        liste_lignes.append("Nombre de produits par catégorie : " + str(nbr_produits_categories))

    ## 5. Listez les produits d'origine Auvergne.
        produits_origine_auvergne = set ()
        for p in produits:
            if p.get("origine") == "Auvergne":
                produits_origine_auvergne.add(p.get("produit"))
        print("Liste produits d'origine Auvergne :", produits_origine_auvergne)
        liste_lignes.append("Liste produits d'origine Auvergne : " + str(produits_origine_auvergne))

        ## 6. Construisez une liste de lignes de texte, puis écrivez-la dans rapport_catalogue.txt, avec en première ligne Synthèse du catalogue au JJ/MM/AAAA (date du jour).
        date_du_jour = str(date.today().strftime("%d/%m/%Y"))
        new_text = "Synthèse du catalogue au "


        #Synthèse du catalogue au JJ/MM/AAAA (date du jour).
        with open("rapport_catalogue.txt", "w", encoding="utf-8") as fichier:
            fichier.write(new_text + date_du_jour + "\n" + "=" * 20 + "\n")
            for nl in liste_lignes:
                fichier.write(nl + "\n")


    ## 7. Protégez la lecture du fichier avec un try / except FileNotFoundError qui affiche un message clair (guide 8).
except FileNotFoundError:
    print("Erreur : lors du chargement du fichier")


## 1. Combien de modules avez-vous importés ? Pour chacun, quelle ligne de code vous a-t-il évité d'écrire ?
### 6 en tout. Principalement pour la gestion de fichier

## 2. Votre script fonctionnerait-il sur un catalogue de 5 000 produits ? Qu'est-ce qui le rend réutilisable ?
### Oui, il y a aucune limite brute

## 3. Faites le bilan des deux jours : listez les notions (guides 0 à 9) que vous avez utilisées dans cette seule activité.
### Les deux jours étaient long.
### On a pu utilisé les variables, chaines de caractères, tuples, dictionnaires, conditions, boucles, fonctions, et erreurs.
