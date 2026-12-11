# Guide 1 - Variables, types et opérateurs

# --- Application 1.1 ---
print("APPLICATION 1.1 :")
## 1. Créez les variables produit (« Miel de montagne »), quantite (3) et prix_unitaire (9.90).
produit = "Miel de montagne"
quantite = 3
prix_unitaire = 9.90
## 2. Affichez-les avec trois print().
print(produit, quantite, prix_unitaire)
## 3. Le magasin reçoit une livraison de 12 pots : créez stock à 5, puis augmentez-le de 12 en réutilisant stock. Affichez le résultat.
stock = 5
stock = stock + 12
print ("Les stocks sont de", stock)

## Pourquoi prix_unitaire = 9.90 s'affiche-t-il 9.9 ? La valeur a-t-elle changé ?
### Le type de prix_unitaire fait qu'il ignore les 0 'inutiles'
## Dans stock = stock + 12, que fait Python en premier : le calcul à droite ou le rangement à gauche ?
### Python calcule d'abord stock + 12 puis met ce résultat dans stock


# --- Application 1.2 ---
print("APPLICATION 1.2 :")
ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"

print("Le type de ville est", type(ville))
print("Le type de nb_clients est", type(nb_clients))
print("Le type de panier_moyen est", type(panier_moyen))
print("Le type de objectif_atteint est", type(objectif_atteint))
print("Le type de code_postal est", type(code_postal))

## Pourquoi est-il préférable de ranger un code postal dans une chaîne plutôt que dans un entier ? (Pensez au code postal de l'Ain : 01000.)
### Le placer dans un entier transformerait le '01000' en '1000'
## Quel type choisiriez-vous pour un numéro de téléphone ? Pour un âge ? Pour une note sur 20 ?
### numéro de téléphone : str 
### âge : int
### note sur 20 : float


# --- Application 1.3 ---
print("APPLICATION 1.3 :")
## Le montant d'une vente de 4 fromages de chèvre à 5.80 € pièce.
print("Le montant d'une vente de 4 fromages de chèvre est de",  5.8 * 4)
## Le prix TTC d'un produit à 12 € HT avec une TVA de 5,5 %.
print("Le prix TTC d'un produit à 12 € HT est de", 12*1.055)
## Le nombre de cartons complets pour 50 bouteilles de jus, sachant qu'un carton contient 6 bouteilles (//), et le nombre de bouteilles restantes (%).
print("Le nombre de cartons complets pour 50 bouteilles de jus est de", 50//6, "et il reste", 50-50//6*6, "bouteilles. Ou ", 50 % 6)
## Le chiffre d'affaires moyen par magasin, si les trois magasins ont fait 377.50 €, 279.10 € et 276.50 €. Arrondissez à 2 décimales.
print("Le ca moyen par magasin est", round((337.5+279.1+276.5)/3, 2))

## À quoi sert concrètement % dans le calcul des cartons ? Comment l'utiliseriez-vous pour savoir si un nombre est pair ?
### Le % permet d'écrire plus rapidement le calcul en trouvant direcetement le reste de la division. Avec var==var%2*2 on peut directement savoir si le chiffre est pair (true) ou impair (false).
## Votre moyenne : avez-vous mis des parenthèses ? Que donne le calcul sans parenthèses, et pourquoi ?
### Oui. Sans parenthèses on donnerait compterait trop les deux premières valeurs, ou alors il faudrait faire a/3+b/3+c/3 ce qui est juste plus long.





# --- Application 1.4 ---
print("APPLICATION 1.4 :")
ca_riom = 279.10
objectif_riom = 300

## 1. Le chiffre d'affaires de Riom est-il supérieur ou égal à son objectif ?
print ("Le ca de Riom est-il supérieur ou égal à son objectif?", ca_riom >= objectif_riom)

## 2. Le chiffre d'affaires de Riom est-il différent de 0 ?
print("Le ca de Riom est-il différent de 0?", ca_riom!= 0)

## 3. Est-ce que 12 bouteilles tiennent dans exactement 2 cartons de 6 ? (Utilisez % et ==.)
print("Est ce que 12 bouteilles tiennent exactement 2 cartons de 6?", 12%6==0)





# --- Application 1.5 ---
print("APPLICATION 1.5 :")
quantite = 8
prix_unitaire = 5.80
categorie = "Crèmerie"

### 1. La vente est-elle une « grosse vente » (montant supérieur à 40 €) et de catégorie Crèmerie ?
print("La vente est-elle une 'grosse vente'?", quantite * prix_unitaire > 40 and categorie == "Crèmerie")
### 2. La quantité est-elle anormale (inférieure ou égale à 0 ou supérieure à 100) ?
print("La quantité est-elle anormale?", quantite <0 or quantite > 100)
### 3. La vente n'est-elle pas de catégorie Boissons ?
print("La vente n'est-elle pas de catégorie Boissons?", categorie != "Boissons")

## dans la question 2, pourquoi utilise-t-on or et pas and ? Une quantité peut-elle être à la fois inférieure à 0 et supérieure à 100 ?
### parce qu'on teste si la quantité est inférieur à zéro ou trop grande, la quantité ne peut pas avoir ces deux conditions là à la fois.


## Exercice ⚡ - Dix questions, dix lignes de code
## 1. 8 est-il un nombre pair ?
### True
## 2. Quel est le reste de la division de 45 par 7 ?
### 3
## 3. Combien vaut 3 à la puissance 5 ?
### 243
## 4. La somme de 12, 15 et 7 est-elle supérieure à 30 ?
### True
## 5. 25 divisé par 5 est-il supérieur ou égal à 6 ?
### False
## 6. 4 multiplié par 5 est-il égal à 20 ?
### True
## 7. La somme de 6 et 9 est-elle inférieure à la différence entre 20 et 10 ?
### False
## 8. 10 est-il supérieur à 5 et 2 est-il inférieur à 3 ?
### False
## 9. 2 fois 3 est-il supérieur à 5 ou 20 divisé par 4 est-il inférieur à 6 ?
### True
## 10. Le carré de 4 est-il différent du double de 8 ?
### False





# --- Application 1.6 ---
print("APPLICATION 1.6 :")
magasin = "Issoire"
ca = 276.5
nb_ventes = 16

## Affichage
print (f"Magasin : {magasin}\nChiffre d'affaires : {ca:.2f} €\nMontant moyen par vente : {ca / nb_ventes:.2f} €")

## Question de réflexion : pourquoi un rapport destiné à un ou une responsable de magasin doit-il afficher 276.50 € plutôt que 276.5 ?
### Les gens n'ont pas l'habitude de travailler avec des 10.5€ ou 10.5 minutes. Le convertir en langue courante est mieux et réduit les confusions.





# --- Application 1.7 ---
print("APPLICATION 1.7 :")
## Demandez un prix hors taxe avec input(), convertissez-le en float, puis affichez le prix TTC (TVA 5,5 %) avec 2 décimales.
#prix_ht = float(input ("Entrez un prix ht (en €) ? "))
#print(f"Le prix ttc est de {prix_ht * 1.055:.2f} €")
## Demandez une quantité, oubliez volontairement la conversion et essayez de la multiplier par 2. Observez le résultat, puis corrigez.
#quantite = float(input ("Entrez une quantité ? "))
#print("quantite * 2 vaut", quantite * 2)

## Qu'avez-vous obtenu à la question 2 avant la correction ? Pourquoi Python n'a-t-il pas signalé d'erreur ?
### J'ai obtenu 55, le texte rentré écrit deux fois.
## Essayez int("3.5"). Que se passe-t-il ? Comment obtenir 3 à partir du texte "3.5" ?
### int("3.5") essaye de transformer du texte en entier. Il me semble qu'Excel l'accepte, mais Python renvoie une erreur. Il faut enlever les guillemets.
## Pourquoi, selon vous, input() renvoie-t-il toujours du texte ?
### Ca permet d'éviter des attaques d'injections vu que c'est au développeur de faire attention à ce qu'il fait avec cet input




print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---

## 1. Demande le nom du produit, la quantité et le prix unitaire.
nom_produit = input("Entrez le nom du produit : ")
quantite = int(input("Entrez la quantité : "))
prix_unitaire = float(input("Entrez le prix_unitaire : "))
## 2. Calcule le montant hors remise.
montant_hors_remise = round(quantite * prix_unitaire, 2)
print ("Montant hors remise : ", montant_hors_remise)
## 3. Calcule une variable booléenne remise qui vaut True si le montant est supérieur ou égal à 50 €.
remise = (montant_hors_remise >= 50)
print("La variable remise vaut", remise)
## 4. Calcule le montant final : montant * 0.9 si remise, sinon montant. Astuce sans condition : montant_final = montant - montant * 0.1 * remise (Python considère True comme 1 et False comme 0).
montant_final = round(montant_hors_remise - montant_hors_remise * 0.1 * remise, 2)
print("Le montant_final est de", montant_final)
## 5. Demande le chiffre d'affaires déjà réalisé dans la journée, puis calcule le nouveau total de la journée.
ca_actuel_journee = float(input("Entrez le ca déjà réalisé ce jour : "))
ca_actuel_journee = round(ca_actuel_journee + montant_final, 2)
print ("Le nouveau ca_actuel_journee est de ", ca_actuel_journee)
## 6. Affiche un ticket comme celui-ci :
print(f"{"="*20}\nProduit : {nom_produit}\nQuantité : {quantite}\nPrix unitaire : {prix_unitaire:.2f} €\nMontant : {montant_hors_remise:.2f} €\nRemise appliquée : {remise}\nÀ payer : {montant_final:.2f} €\nCA de la journée : {ca_actuel_journee:.2f} €\n{"="*20}")

## Testez votre programme avec deux cas : un montant sous 50 € et un montant au-dessus.


## Quelles sont les entrées, le traitement et les sorties de votre programme ?
### Les entrées sont tout ce qu'on doit taper: nom_produit, quantité, prix_unitaire, montant_hors_remise, montant_final, ca_actuel_journee. Le traitement c'est tout les calculs. Et la sortie est l'affichage du ticket
## Quelle est la ligne qui vous a demandé le plus de réflexion ? Pourquoi ?
### La ligne de l'affichage parce que certains montants ne marchaient pas en fonction du type utilisé. Il aurait fallut dans un projet plus important bien réfléchir à tout les cas et les variables afin de réfléchir à tout les types à utiliser.
## Que se passe-t-il si on tape une quantité négative ? Le programme devrait-il l'accepter ?
### Mon programme l'acepte. Je pense que si l'input vient d'employés, il pourrait demander confirmation puis l'accepter, mais si ça vient de clients, il devrait le refuser.







