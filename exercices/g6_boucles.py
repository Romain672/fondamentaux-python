# Application 6.1
print("APPLICATION 6.1 :")
            
## 1. Avec produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"], affichez chaque produit en majuscules.
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme", "Jabuticaba"]
print("Liste des produits en majuscules : ")
for p in produits:
    print(p.upper())

## 2. Parcourez la chaîne "VOLCANS" avec une boucle et affichez chaque lettre sur une ligne.
for l in "VOLCANS":
    print(l)

## 3. Avec prix = [3.20, 2.10, 9.90, 3.50], affichez le prix TTC de chaque produit (TVA 5,5 %) avec 2 décimales.
prix = [3.20, 2.10, 9.90, 3.50, 6.72]
nbr = []
for n in produits:
    nbr.append(len(nbr))
for n in nbr:
    print(f"Produit {produits[n]} : prix TTC : {prix[n]*1.055:.2f}")
## ajoutez un cinquième prix à la liste. Combien de lignes de code avez-vous dû modifier ? Comparez avec la méthode « une ligne par produit ».
### Aucune à part le fait d'ajouter un autre produit également.
### range() juste en dessous m'aurait aidé :D





## Application 6.2 - Numéroter et projeter
print("APPLICATION 6.2 :")
## 1. Affichez la table de multiplication du prix d'un pot de miel (9.90 €) pour 1 à 10 pots : 3 pots : 29.70 €.
for n in range(1, 10):
    print(f"{n} pots : {round(9.90 * n, 2):.2f} €")
## 2. Avec la liste top_produits, affichez le classement en commençant à 1.
top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
print("Classement du top des produits :")
for rang, c in enumerate(top_produits):
    print(f"{rang+1}. {c}")





## Application 6.3 - Accumuler
print("APPLICATION 6.3 :")
quantites = [6, 2, 8, 3, 8, 1]
prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]

## 1. Calculez la quantité totale avec une boucle, sans sum(). Vérifiez avec sum().
sum_actual = 0
for n in quantites:
    sum_actual += n
quantite_totale = sum_actual
print("Quantité totale :", quantite_totale)
print("Quantité totale avec sum() :", sum(quantites))

## 2. Calculez le chiffre d'affaires total : pour chaque position i de range(len(quantites)), ajoutez quantites[i] * prix[i].
sum_actual = 0
for i in range(len(quantites)):
    sum_actual += quantites[i] * prix[i]
ca_total = sum_actual
print("Ca total :", ca_total)

## 3. Trouvez la plus petite quantité sans min().
min_quantite=quantites[0]
for q in quantites:
    if min_quantite > q:
        min_quantite = q
print("La quantité minimale est", min_quantite)

## dans la question 2, que se passerait-il si la liste prix avait un élément de moins que quantites ? Testez et notez l'erreur.
### IndexError: list index out of range





# Application 6.4 - Compter et filtrer
print("APPLICATION 6.4 :")
quantites = ["6", "", "8", "deux", "3", "-5", "4"]

## 1. Comptez les quantités vides (après strip()).
cpt = 0
for q in quantites:
    if (q.strip() == ""):
        cpt += 1
print(f"Il y a {cpt} quantités vides.")

## 2. Construisez la liste quantites_valides qui ne contient que les quantités numériques et positives, converties en int. Indice : texte.isdigit() renvoie True si le texte ne contient que des chiffres ("-5".isdigit() vaut False).
quantites_valides = []
for q in quantites:
    if(q.strip().isdigit()):
        quantites_valides.append(int(q.strip()))
print("Quantites_valides :", quantites_valides)

## 3. Affichez le nombre de valeurs rejetées et le taux de rejet en pourcentage.
print("Nombre de valeurs rejetées :", len(quantites) - len(quantites_valides))
print(f"Taux de rejet : {(1-(len(quantites_valides) / len(quantites))):.2%}")

## 1. Le taux de rejet est élevé. Que feriez-vous en entreprise avant de supprimer ces lignes de l'analyse ?
### une option serait de garder ces valeurs. Remplacer tout les rejets par -1 pour les afficher dans les statistiques. Ou alors bien préciser sur chaque graphique le taux de rejet.
## 2. isdigit() refuse "-5" mais aussi "3.0". Est-ce un problème ? Notez votre avis : le guide 8 propose une solution plus souple.
### Tout dépend ce que signifie ce -5. 3.0 si c'est un rejet rare ce n'est pas un problème vu que ça peut venir d'une faute de frappe (30). Si par contre c'est une grosse quantité de données (>~5%), là il faudrait les ajouter.




# Application 6.5 - Alerte de stock pour tous les produits
print("APPLICATION 6.5 :")

stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}


## 1. Affichez chaque produit avec sa quantité.
for a, b in stock.items():
    print(f"Produit {a}, quantité {b}")

## 2. Pour chaque produit, affichez RUPTURE si la quantité vaut 0, À COMMANDER si elle est inférieure à 5, rien sinon.
for p, q in stock.items():
    if q<0:
        temp_text="ERROR: QUANTITE NEGATIVE"
    elif q==0:
        temp_text="RUPTURE"
    elif q<5:
        temp_text="À COMMANDER"
    else:
        temp_text=""
    print(f"Produit {p} : {temp_text}")

## 3. Construisez la liste a_commander des produits en rupture ou sous le seuil, et affichez-la avec join().
a_commander = []
for p, q in stock.items():
    if q<0:
        print("ERROR: QUANTITE NEGATIVE")
    elif q<5:
        a_commander.append(p)
print("Produits à commander :", " | ".join(a_commander))







# Application 6.6 - Regrouper
print("APPLICATION 6.6 :")
ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]
## 1. Calculez le nombre de ventes par catégorie.
ventes_per_category = {}
for p in ventes:
    if p["categorie"] not in ventes_per_category:
        ventes_per_category[p["categorie"]] = 1
    else:
        ventes_per_category[p["categorie"]] += 1
print("Ventes par catégories :", ventes_per_category)

## 2. Calculez la quantité vendue par produit.
quantite_per_produit = {}
for p in ventes:
    if p["produit"] not in quantite_per_produit:
        quantite_per_produit[p["produit"]] = p["quantite"]
    else:
        quantite_per_produit[p["produit"]] += p["quantite"]
print("Quantités par produit : ", quantite_per_produit)

## 3. Calculez le chiffre d'affaires par catégorie, arrondi à 2 décimales à l'affichage.
ca_per_category = {}
for p in ventes:
    if p["categorie"] not in ca_per_category:
        ca_per_category[p["categorie"]] = round(p["quantite"] * p["prix"], 2)
    else:
        ca_per_category[p["categorie"]] += round(p["quantite"] * p["prix"], 2)
print("Chiffre d'affaire par catégorie:", ca_per_category)

## 4. Affichez la catégorie qui rapporte le plus (recette du guide 4).
value_max = max(list(ca_per_category.values()))
index_category_max= list(ca_per_category.values()).index(value_max)
name_category_max = list(ca_per_category.keys())[index_category_max]
print("Catégorie qui rapporte le plus :", name_category_max)

## 1. Écrivez en une phrase la différence entre ce que vous avez fait en 1, 2 et 3. Qu'est-ce qui change d'un regroupement à l'autre ? Qu'est-ce qui reste identique ?
### La seule différence est la valeur inscrite dans l'output. Le reste estidentique.

## 2. Si vous connaissez Excel ou SQL : à quoi correspond ce motif ?
### La copie de cellules dans excel?





# Application 6.7 - Regrouper
print("APPLICATION 6.7 :")
## Application 6.7 - Objectif d'épargne

## 1. Avec une boucle while, calculez le nombre de semaines nécessaires et affichez le montant épargné semaine après semaine.
argent_economise = 0
semaines_necessaires = 0
while (argent_economise <= 480):
    argent_economise = argent_economise+35
    semaines_necessaires += 1
    print("Semaine", semaines_necessaires, ": argent économisé :", argent_economise)
print(f"Youpi, il y a assez pour la vitrine 😺 On est semaine {semaines_necessaires}.")

## 2. Écrivez une boucle qui demande une quantité avec input() jusqu'à ce que l'utilisateur ou l'utilisatrice tape un nombre entier positif (indice : isdigit()).
input_entier_positif = str(input("Entre un entier positif : "))
while input_entier_positif.isdigit() == False :
    input_entier_positif = input("Non, j'ai dis un entier positif : ")
print("Merci, c'était bien un entier positif 😺")

## pourquoi un for ne convient-il pas bien à la question 1 ?
### Parce qu'on ne sais pas combien de fois on doit parcourir la boucle.





# Application 6.8 - Chercher la première grosse vente
print("APPLICATION 6.8 :")

montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]

## affichez la position et le montant de la première vente supérieure à 50 €, puis arrêtez la recherche avec break. Affichez « Aucune grosse vente » si aucune n'est trouvée (essayez avec une liste sans grosse vente).
flag = 0
for r, m in enumerate(montants, rang):
    if m > 50:
        print(f"Vente supérieur à 50 détecté : montant {m}")
        flag = 1
        break
if flag == 0:
    print("Aucune grosse vente")

## pourquoi arrêter la boucle dès qu'on a trouvé ? Sur un fichier d'un million de lignes, qu'est-ce que cela change ?
### Ca permet d'éviter que le programme tourne plus rien. Il y a une histoire qui tournait ce week end sur un coût de tokens trop élevé sur une entreprise pendant un week end, et qui était dû à deux IA qui se remerciaient sans cesse parce qu'aucune des deux ne pouvait arrêter la conversation.




print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---
ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
]

## 1. Ajoutez à chaque vente une clé "montant" (arrondie à 2 décimales).
for v in ventes:
    v["montant"] = round(v["quantite"] * v["prix"], 2)

## 2. Calculez le chiffre d'affaires total et le montant moyen par vente.
result = list(map (lambda x: x.get("montant"), ventes))
print ("CA total :", sum(result))
print("Montant moyen par vente :", sum(result) / len(ventes))

## 3. Calculez le chiffre d'affaires par magasin et par jour.
ca_per_magasin = {}
for v in ventes:
    if v["magasin"] not in ca_per_magasin:
        ca_per_magasin[v["magasin"]] = v["montant"]
    else:
        ca_per_magasin[v["magasin"]] += v["montant"]
print("CA par magasin :", ca_per_magasin)

ca_per_jour = {}
for v in ventes:
    if v["jour"] not in ca_per_jour:
        ca_per_jour[v["jour"]] = v["montant"]
    else:
        ca_per_jour[v["jour"]] += v["montant"]
    ca_per_jour[v["jour"]] = round(ca_per_jour[v["jour"]], 2)
print("CA par jour :", ca_per_jour)


## 4. Construisez l'ensemble des produits vendus à Clermont et celui des produits vendus à Issoire, puis affichez les produits vendus dans les deux.
produits_vendus_clermont = []
produits_vendus_issoire = []
for v in ventes:
    if v["magasin"] == "Clermont":
        produits_vendus_clermont.append(v["produit"])
    elif v["magasin"] == "Issoire":
        produits_vendus_issoire.append(v["produit"])
produits_vendus_commun_clermont_issoire = list(set(produits_vendus_clermont) & set(produits_vendus_issoire))
print("Les produits vendus à Clermont et Issoire sont :", produits_vendus_commun_clermont_issoire)

## 5. Trouvez la vente au plus gros montant (avec une boucle) et affichez son identifiant.
max = ventes[0]["montant"]
max_id = ventes[0]["id"]
for v in ventes:
    if (v["montant"] > max):
        max = v["montant"]
        max_id = v["id"]
print("L'identifiant du plus gros montant est :", max_id)


## 6. Affichez un classement des magasins par chiffre d'affaires avec enumerate(). Pour trier les couples (magasin, CA) par CA décroissant, utilisez cette recette :
dict_magasins_ca = {}
for r, m in enumerate(ventes, rang):
    dict_magasins_ca[m["magasin"]] = dict_magasins_ca.get(m["magasin"], 0) + m.get("montant", 0)
print(dict_magasins_ca)
classement = sorted(dict_magasins_ca.items(), key=lambda couple: couple[1], reverse=True)
print("Classement des meilleurs magasins par ca :", classement)



## 1. Quels motifs (accumuler, compter, filtrer, regrouper) avez-vous utilisés à chaque étape ?
### 1. Aucune
### 2. Compter
### 3. Regrouper
### 4. Filtrer
### 5. Filtrer
### 6. Filtrer

## 2. Votre programme fonctionnerait-il sans modification avec 10 000 ventes ? Qu'est-ce qui le rend « général » (guide 0) ?
### En faisant un bon nettoyage oui. Je n'ai jamais utilisé de chiffre brut, et je suis resté le plus global possible.

## 3. Quelle partie de votre code avez-vous écrite plusieurs fois avec de petites variations ? Notez-la : le guide 7 vous apprendra à l'écrire une seule fois.
### J'ai tendance à beaucoup afficher ce que je fais, surtout quand je bloque. Je vais alors afficher les changements un par un, et j'arrive en général au bon résultat avec de la réflexion.
