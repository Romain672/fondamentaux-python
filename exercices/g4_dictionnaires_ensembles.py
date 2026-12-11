# Application 4.1
print("APPLICATION 4.1 :")
## Créez le dictionnaire prix avec : Pommes 3.20, Carottes 2.10, Lentilles vertes 4.20, Miel de montagne 9.90. Affichez-le, puis affichez son nombre de produits.
prix = {"Pommes": 3.20, "Carottes": 2.10, "Lentilles vertes": 4.20, "Miel de montagne": 9.90}
print ("Voici l'affichage de prix : ", prix, ". Son nombre de produits est", len(prix))
## comparez avec deux listes produits et prix séparées (guide 3). Quel avantage voyez-vous au dictionnaire ?
### le dictionnaire permet de lier un produit avec un prix. Si on en enlève un, son liage est également enlevé, donc il y a plus de souci de décalage.





# Application 4.2
print("APPLICATION 4.2 :")

## 1. Affichez le prix du miel.
print("Prix du miel de montagne :", prix.get("Miel de montagne"))
## 2. Essayez prix["Kiwi"]. Notez l'erreur en commentaire, puis mettez la ligne en commentaire.
### print(prix["Kiwi"])
### KeyError: 'Kiwi'
## 3. Affichez le prix du kiwi avec get() et la valeur par défaut "prix inconnu".
print("Prix du Kiwi : ", prix.get("Kiwi"))
### La valeur par défaut est 'None'
## 4. Calculez le montant d'une vente de 4 kg de pommes en lisant le prix dans le dictionnaire.
print("4 kg de pommes coûtent : ", 4* prix.get("Pommes"))

## dans un script qui traite des milliers de ventes, quand préférer get() avec une valeur par défaut ? Quand préférer que le script s'arrête avec une erreur ?
### get() permet d'être sûr que le programme va au bout, ce qui peut être bien pour des utilisateurs du moment que ça concerne pas l'achat. Ca peut permettre d'afficher des graphiques si dans la création on ignore la valeur par défaut (0 ou -1). A l'inverse, pour gérer des données ou faire des visualisations, on préfère avoir aucune erreur, surtout pour l'analyse.




# Application 4.3 - Mettre le stock à jour
print("APPLICATION 4.3 :")
stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}

## 1. Une livraison arrive : ajoutez « Jus de pomme » avec 30 bouteilles.
stock["Jus de pomme"] = 30
## 2. 6 kg de pommes sont vendus : diminuez le stock de pommes à partir de sa valeur actuelle.
stock["Jus de pomme"] = stock["Jus de pomme"] - 6
## 3. Le miel est retiré de la vente : supprimez-le avec pop() et affichez la quantité qu'il restait.
stock.pop("Miel de montagne")
## 4. Affichez le stock final.
print("Voici le stock final :", stock)

## que se passe-t-il si vous écrivez stock["Jus de pomme"] = 30 deux fois ? Le dictionnaire contient-il deux « Jus de pomme » ?
### La deuxième fois, il remplacerait Jus de pomme par 30, ce qui ne changerait rien. On perdrait alors le stock initial de 'Jus de pomme'.




# Application 4.4 - Explorer les chiffres d'affaires par catégorie
print("APPLICATION 4.4 :")
ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}

## 1. Affichez la liste des catégories et la liste des montants.
print("Liste des catégories :", list(ca_categories.keys()))
print("Liste des montants :", list(ca_categories.values()))
## 2. Affichez le total, la catégorie la plus vendue et la moins vendue.
print("Total :", sum(ca_categories.values()), "€")
print("Maximum :", max(ca_categories.values()), "€")
print("Minimum :", min(ca_categories.values()), "€")

## 3. Calculez la part de la Crèmerie dans le total, affichée avec :.1%.
print(f"Part de la Crèmerie : {ca_categories.get("Crèmerie") / sum(ca_categories.values()):.1%}")



# Application 4.5 - Manipuler une liste de dictionnaires
print("APPLICATION 4.5 :")
ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]

## 1. Ajoutez une quatrième vente avec append() : V013, Clermont, Miel de montagne, quantité 7, prix 9.90.
ventes.append({"id": "V013", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90})
## 2. Affichez le produit de la dernière vente avec un index négatif.
print("Produit de la dernière vente", ventes[-1].get("produit"))
## 3. Ajoutez une clé "montant" à la première vente, égale à quantité multipliée par prix.
ventes[0]["montant"] = ventes[0].get("quantite") * ventes[0].get("prix")
## 4. Affichez la première vente entière.
print(ventes[0])

## pour calculer le montant de toutes les ventes, vous avez dû (ou vous devriez) répéter la même ligne pour chaque vente. Qu'est-ce qui vous manque pour l'automatiser ? Notez votre idée : vous la verrez dans le guide 6.
### Il faudrait que le calcul se fasse automatiquement. Dès lors qu'on crée une ligne, le montant s'ajoute automatiquement. Alternativement, on pourrait créer un script ou similaire pour faire le calcul de chaque entrée d'un coup.
### Mais pour l'effectuer une fois maintenant, des boucles aideraient.




# Application 4.6 - Compter les valeurs distinctes
print("APPLICATION 4.6 :")
clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]

## 1. Combien de passages en caisse ? Combien de clients et clientes différents ?
print("Il y a eu", len(clients) , "passages en caisse")
## 2. Ajoutez le client "C50" à l'ensemble, puis ajoutez "C12" à nouveau. Combien d'éléments contient l'ensemble ?
clients.append("C50")
clients.append("C12")
print("La liste contient ", len(clients) , "valeurs") ## 11 éléments
## 3. Retirez "C99" avec discard(), puis avec remove(). Que se passe-t-il dans chaque cas ?
### clients.remove("C99")
print("La liste est", clients)
### discard : AttributeError: 'list' object has no attribute 'discard'
### remove : ValueError: list.remove(x): x not in list
### discard ne peut pas marcher avec les listes, donc renvoie toujours une erreur ici. Et remove renvoie une erreur qui dit que x n'est pas dans la liste.

## « nombre de lignes » et « nombre de valeurs distinctes » : pourquoi ces deux indicateurs sont-ils si souvent confondus dans les rapports ? Donnez un exemple où cette confusion conduirait à une mauvaise décision.
### parce qu'il est facile de ne pas voir/pas tester les doublons éventuelles. Si on a une vente de citrouilles à 1000, suivit d'une vente de citrouilles à 2, il est possible que cette première valeur ne soit pas pris en compte, et donc le nombre de citrouilles seraient sous évalués.





# Application 4.7 - Comparer deux fichiers clients
print("APPLICATION 4.7 :")

clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

## Quels clients et clientes sont venus en janvier et en février (clientèle fidèle) ?
clients_fidele = sorted(clients_janvier & clients_fevrier)
print("Clients fidèles : ", clients_fidele)
## Quels clients et clientes sont venus en janvier mais pas en février (clientèle perdue) ?
clients_perdus = sorted(clients_janvier & clients_fevrier)
print("Clients perdus : ", clients_perdus)
## Quels sont les nouveaux clients et nouvelles clientes de février ?
nouveaux_clients = sorted(clients_fevrier - clients_janvier)
print("Nouveaux clients : ", nouveaux_clients)
## Combien de clients et clientes différents sur les deux mois ?
nbr_clients_totaux = len(sorted(clients_janvier | clients_fevrier))
print("Nombre clients : ", nbr_clients_totaux)
## Calculez le taux de fidélisation : nombre de fidèles divisé par le nombre de clients de janvier, affiché en pourcentage.
taux_fidelisation = (len(clients_fidele) / len(clients_janvier))
print(f"Taux fidélisation : {taux_fidelisation:.1%}")

## clients_janvier - clients_fevrier et clients_fevrier - clients_janvier donnent-ils le même résultat ? Expliquez avec vos mots.
print("Calcul mystère : ", clients_janvier - clients_fevrier)
print("Calcul mystère 2 : ", clients_fevrier - clients_janvier)
### Non, parce que dans le premier cas, on récupère les clients de janvier qui ne sont pas là en février, et dans le second cas ceux de février pas là en janvier. Si 100 personnes s'ajoutent en janvier, le premier cas aurait énormément de monde, et le deuxième cas en aurait aucun de plus.





print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---
stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature",
                        "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]

## 1. Nouveau produit : ajoutez « Miel de montagne » au stock avec 10 pots.
stock_riom["Miel de montagne"] = 10
## 2. Ventes : le magasin a vendu 5 yaourts et 8 jus de pomme. Mettez le stock à jour à partir des valeurs actuelles.
stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"] - 5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"] - 8
produits_vendus_riom.append("Yaourt nature")
produits_vendus_riom.append("Yaourt nature")
produits_vendus_riom.append("Yaourt nature")
produits_vendus_riom.append("Yaourt nature")
produits_vendus_riom.append("Yaourt nature")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
produits_vendus_riom.append("Jus de pomme")
## 3. Valeur du stock : calculez la valeur du stock de pommes et celle du stock de miel (quantité multipliée par le prix lu dans prix).
valeur_stock_pommes = stock_riom.get("Pommes") * prix.get("Pommes")
valeur_stock_miel = stock_riom.get("Miel de montagne") * prix.get("Miel de montagne")
## 4. Produits distincts : à partir de produits_vendus_riom, affichez le nombre de ventes et le nombre de produits différents vendus.
nombre_ventes = len(produits_vendus_riom)
produits_vendus_riom = set(produits_vendus_riom)
print("Le nombre de ventes est ", nombre_ventes, "et le nombre de produits différents venedus est", len(produits_vendus_riom))
## 5. Comparaison : affichez les produits du catalogue (prix) qui n'ont jamais été vendus à Riom, puis ceux qui sont en stock et vendus. Indice : set(prix.keys()).
produits_catalogue = set(prix.keys())
print("Produits du catalogue qui n'ont jamais été vendus à Riom :", produits_catalogue - produits_vendus_riom)
print("Produits du catalogue qui sont en stock et vendus :", produits_catalogue & produits_vendus_riom)

## 6. Résumé : affichez le stock final, puis le produit le plus stocké avec la recette max(d, key=d.get).
print("Stock final :", stock_riom)
print("Produit le plus stocké :", max(stock_riom, key=stock_riom.get))

## 1. À l'étape 3, vous avez écrit presque la même ligne deux fois. Combien de lignes faudrait-il pour 200 produits ? (Gardez cette frustration en tête : elle sera résolue dans le guide 6.)
### Il faudrait alors 200 lignes. Je suis frustré.
## 2. Quelle structure de données avez-vous utilisée pour chaque étape, et pourquoi était-ce la bonne ?
### J'ai converti en set pour supprimer les doublons automatiquement. Le set semble avoir pas mal de fonction pour comparer aux autres données. Les listes permettent d'ajouter des données au fur et à mesure et de compter plus tard le nombre de données de chaque sorte.


