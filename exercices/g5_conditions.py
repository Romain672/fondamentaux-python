# Application 5.1
print("APPLICATION 5.1 :")

stock = 12
seuil_alerte = 5

if (stock < seuil_alerte):
    print("Alerte : réapprovisionner")  
print("Stock actuel : ", stock)





# Application 5.2
print("APPLICATION 5.2 :")
input_nbr_produits = float(input("Entrez un nombre de produits : "))
if (input_nbr_produits % 2 == 0):
    print("Le nombre de produits est pair")
else:
    print("Le nombre de produits est impair")





# Application 5.3
print("APPLICATION 5.3 :")

### 1. Écrivez le code qui classe une vente dont le montant est demandé avec input().
input_montant_vente = float(input("Entrez un montant de vente : "))
if input_montant_vente < 10:
    print("La vente est petite :-(")
elif input_montant_vente < 30:
    print("La vente est moyenne :-|")
elif input_montant_vente < 60:
    print("La vente est grosse :-)")
else:
    print("La vente est exceptionnelle :D")

## 2. Testez avec les montants limites : 9.99, 10, 29.99, 30, 60. Notez les résultats en commentaire.
### 9.99 : petite
### 10 : moyenne
### 29.99 : moyenne
### 30 : grosse
### 60 : exceptionnelle

## Questions de réflexion :
## 1. Inversez l'ordre de vos conditions (testez d'abord >= 10, puis >= 30, puis >= 60). Que devient le classement d'une vente de 75 € ? Pourquoi ?
### 75 deviendrait petite parce que la première condition >=10 deviendrait vrai
## 2. Pourquoi est-il indispensable de tester les valeurs limites ? Qu'est-ce que cela vous apprend sur la façon de lire un barème métier ?
## Ca permet déjà de vérifier que le code marche. Ensuite, ça réduit les chances de bugger, si les achats de pile 60€ sont mis dans deux catégories différentes, sur des graphiques on pourrait voir les deux ou pire, l'un pourrait être ignoré.





# Application 5.4
print("APPLICATION 5.4 :")

## 1. Demandez le montant et la ville avec input().
input_montant_vente = float(input("Entrez un montant : "))
input_ville = input("Entrez une ville : ")

## 2. Nettoyez la ville (guide 2) pour que "clermont-ferrand " soit reconnu.
nettoye_input_ville = input_ville.capitalize()
if nettoye_input_ville == "Clermont" or nettoye_input_ville == "Clermont ferrand":
    nettoye_input_ville = "Clermont-ferrand"
print(nettoye_input_ville)

## 3. Affichez le prix de la livraison et le total à payer.
if input_montant_vente > 60:
    livraison = 0
elif nettoye_input_ville == "Clermont-ferrand":
    livraison = 3
else:
    livraison = 6.5
print(f"Le coût de la livraison est de {livraison} €.")
print(f"Le total à payer est de {livraison+input_montant_vente} €.")

## 4. Testez les trois cas du guide 0 : 75 € à Riom, 40 € à Clermont-Ferrand, 40 € à Issoire.

## comparez votre code à votre pseudo-code du guide 0. Qu'avez-vous dû ajouter ou préciser pour que Python le comprenne ?
### J'ai rajouté les sinon, et j'ai dû rajouter le type float à l'input. J'ai également rajouté la variable livraison vu qu'elle était demandé ici.





# Application 5.5
print("APPLICATION 5.5 :")


## 1. Créez prix_saisi = "   " (trois espaces). Testez if prix_saisi:. Le champ est-il considéré comme rempli ?
input_prix_saisi = "   "
if input_prix_saisi:
    print("Les trois espaces sont vrai, youpi :)")
### Oui, les trois espaces sont considérés comme rempli.

## 2. Corrigez le test pour qu'un champ composé uniquement d'espaces soit considéré comme vide (indice : guide 2).
nettoye_input_prix_saisi = input_prix_saisi.replace(" ", "")
print("Correction du triple espace : >", nettoye_input_prix_saisi, "<")
if nettoye_input_prix_saisi:
    print("Le rien est vrai, bizarre :(")
else:
    print("Le rien est faux.")

## Question de réflexion : pourquoi un champ « rempli d'espaces » est-il un piège classique dans les fichiers de données ?
### Déjà les input laissent passer n'importe quoi. Et aussi parce qu'en plaçant des données nulles à la suite, l'espace par défaut pourrait s'accumuler. Il y a les changements de lignes qui peuvent poser problème en fonction de l'écriture du code. Je connais un bug où les 0 de fin de ligne ont été ignorés, ce qui pose problème avec 'task 20' par exemple.





print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---
vente = {"id": "V053", "magasin": "cleRmOnt fErrAnD", "produit": "Carottes", "quantite": "deux", "prix": "13000"}

## Nettoyage
vente["magasin"] = vente["magasin"].capitalize()
if vente["magasin"] == "Clermont-ferrand" or vente["magasin"] == "Clermont ferrand":
    vente["magasin"] = "Clermont"
vente["quantite"] = vente["quantite"].replace(" ", "")
if vente["quantite"] != "":
    vente["quantite"] = int(vente["quantite"])
vente["prix"] = vente["prix"].replace(" ", "")
if vente["prix"] != "":
    vente["prix"] = vente["prix"].replace(",", ".")
    vente["prix"] = float(vente["prix"])

## 1. L'identifiant commence par "V" et fait 4 caractères.
if vente["id"][0] != "V" or len(vente["id"]) != 4:
    print("Vente", vente["id"], "rejetée : Identifiant invalide")
## 2. Le magasin fait partie de ["Clermont", "Riom", "Issoire"] (après nettoyage).
elif vente["magasin"] != "Clermont" and vente["magasin"] != "Riom" and vente["magasin"] != "Issoire":
    print("Vente", vente["id"], "rejetée : Magasin invalide")
## 3. La quantité n'est pas vide ; si elle est remplie, convertissez-la en entier et vérifiez qu'elle est strictement positive.
elif vente["quantite"] == "":
    print("Vente", vente["id"], "rejetée : Quantité vide")
elif vente["quantite"] < 0:
    print("Vente", vente["id"], "rejetée : Quantité négative")
## 4. ## Le prix n'est pas vide ; s'il est rempli, remplacez la virgule éventuelle, convertissez-le et vérifiez qu'il est compris entre 0.10 et 100.
elif vente["prix"] == "":
    print("Vente", vente["id"], "rejetée : Prix vide")
elif vente["prix"] < 0.10:
    print("Vente", vente["id"], "rejetée : Prix trop bas")
elif vente["prix"] > 100:
    print("Vente", vente["id"], "rejetée : Prix trop élevé")

## 5. Si tous les contrôles sont bons, affichez Vente V053 valide : montant X €. Sinon, affichez Vente V053 rejetée :  suivi de la première raison du rejet.
else:
    print("Tout les contrôles sont bons ☀️")
    print("Vente ", vente["id"], " valide : montant ", vente["quantite"] * vente["prix"], " €")

## 6. Testez votre programme en modifiant le dictionnaire pour passer par chaque cas : vente valide, magasin inconnu, quantité vide, quantité négative, prix au format "2,10", prix vide.


## 1. Combien de cas de test avez-vous écrits ? Comment savez-vous que vous avez testé tous les chemins de votre programme ?
### J'ai pu tester les différents cas en les écrivants. Il faudrait minimum 8 cas pour passer dans chaque chemin, mais si le programme est important, il faudrait en faire beaucoup plus pour tester chaque écriture et chaque cas limite.
## 2. Si la quantité vaut "deux", que se passe-t-il ? Notez le message : vous apprendrez à le gérer dans le guide 8.

## 3. Selon vous, qui doit décider des règles de qualité (seuils de prix, magasins valides) : la ou le Data Analyst seul·e, ou avec les métiers ? Pourquoi ?















