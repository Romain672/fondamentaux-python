# Application 3.1
print("APPLICATION 3.1 :")

## 1. Créez la liste produits avec : Pommes, Carottes, Miel de montagne, Jus de pomme.
produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
## 2. Créez la liste quantites avec les quantités vendues correspondantes : 6, 2, 3, 8.
quantites = [6, 2, 3, 8]
## 3. Affichez les deux listes et leur longueur.
print("Produits : ", produits, "(longueur : ", len(produits), ")\nQuantités : ", quantites, "(longueur : ", len(quantites), ")")

## le premier produit correspond à la première quantité, le deuxième à la deuxième... Que se passerait-il si on supprimait un élément d'une seule des deux listes ? (Vous découvrirez une meilleure solution dans le guide 4.)
### Si on supprime un élément d'une des listes, ça décalerait toutes les autres





# Application 3.2
print("APPLICATION 3.2 :")
jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]

## 1. Affichez le chiffre d'affaires du mercredi.
print("CA du mercredi : ", ca_journalier[2])
## 2. Affichez les chiffres d'affaires des trois derniers jours.
print("CA des trois derniers jours : ", ca_journalier[-3:])
## 3. Affichez une phrase : Samedi : 59.6 €, en n'utilisant que des index négatifs.
print(f"{jours[-1].capitalize()} : {ca_journalier[-1]}€")

## Question de réflexion : pourquoi jours[2] et ca_journalier[2] concernent-ils le même jour ? Qu'est-ce que cela suppose sur la façon dont les deux listes ont été construites ?
### La création des liste suppose que les mêmes index correspondent au même jour. Si une donnée manque, ou qu'un jour veut être ajouté, il faut faire attention d'ajouter des valeurs au même endroit des deux listes.





# Application 3.3
print("APPLICATION 3.3 :")
rayon = ["Pommes", "Carottes", "Lentilles vertes"]

## 1. Ajoutez « Miel de montagne » à la fin.
rayon.append("Miel de montagne")
## 2. Insérez « Fromage de chèvre » en deuxième position.
rayon.insert(1, "Fromage de chèvre")
## 3. Remplacez « Carottes » par « Carottes bio » (utilisez l'index).
rayon[rayon.index("Carottes")] = "Carottes bio"
## 4. Supprimez « Lentilles vertes » par sa valeur.
rayon.remove("Lentilles vertes")
## 5. Supprimez le dernier produit avec pop() et affichez le produit retiré.
print("Dernier produit qui est retiré:", rayon.pop(-1))


print ("Valeur de rayon : ", rayon)
## 1. À l'étape 3, comment avez-vous trouvé l'index de « Carottes » ? Testez rayon.index("Carottes").
### J'ai trouvé l'index via la fonction index.
## 2. Essayez rayon.remove("Kiwi"). Que se passe-t-il ? Comment pourriez-vous l'éviter ?
### Python renvoie une erreur quand on essaye d'enlever une valeur qui n'existe pas. On pourrait tester du code avec quelque chose de similaire à try catch. Index à le même problème :(



# Application 3.4 - Classer les ventes
print ("APPLICATION 3.4 :")
montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]

## 1. Affichez une copie triée du plus petit au plus grand sans modifier montants, puis vérifiez que montants n'a pas changé.
montants.sort()
print ("Liste triée :", montants)
## 2. Triez montants du plus grand au plus petit et affichez les trois plus grosses ventes (slicing).
montants.sort(reverse="True")
print ("3 plus grosses valeurs :", montants[0:3])
## 3. La valeur 23.2 est-elle présente ? À quelle position se trouve-t-elle après le tri ?
print("La valeur 23.2 se situe en position d'index :", montants.index(23.2))

## pourquoi print(ventes.sort()) affiche-t-il None ? Quelle erreur un·e débutant·e pourrait-il ou elle faire en écrivant ventes = ventes.sort() ?
### Justement, je m'étais posé cette question vu qu'en javascript il renvoie la liste. Le '.sort' ne renvoie rien, donc la liste est bien triée mais l'affichage donne rien. Du coup si on attribue cette valeur à ventes, ventes va avoir une valeur 'None'.



# Application 3.5 - Analyser les quantités
print ("APPLICATION 3.5 :")
quantites = [4, 2, 5, 2, 6, 2, 8, 1]

## 1. Affichez le nombre de ventes, la quantité totale, la quantité moyenne (2 décimales), la plus petite et la plus grande quantité.
print("Le nombre de ventes est de", len(quantites))
print("La quantité totale est de", sum(quantites))
print("La quantité moyenne est de", round(sum(quantites) / len(quantites), 2))
print("La plus petite quantité est de", max(quantites))
print("La plus grande quantité est de", min(quantites))
## 2. Combien de ventes portent sur exactement 2 articles ?
print("Le nombre de ventes sur exactement 2 articles est de", quantites.count(2))

## 3. Calculez la médiane : triez la liste, puis faites la moyenne des deux valeurs du milieu (la liste a 8 éléments).
quantites.sort()
index_mediane_inf = round((len(quantites) - 1.01) / 2, 0) ### round(3.5) renvoyant 4, il faut enlever légèrement plus de 1
index_mediane_sup = round(len(quantites) / 2, 0)
mediane = (index_mediane_inf + index_mediane_sup) / 2
print("La médiane est de :", mediane)

## 1. La moyenne et la médiane sont-elles proches ? Ajoutez une vente exceptionnelle de 60 articles et recalculez les deux. Laquelle a le plus bougé ?
### Oui la moyenne et médiane sont proches. En ajoutant une valeur extrême, la médiane bouge peu, mais la moyenne augmente énormément
## 2. Pour décrire « une vente typique » au responsable, laquelle des deux utiliseriez-vous, et pourquoi ?
### Une vente typique devrait avoir la médiane plus représentative car la médiane ignore quasiment toutes ventes atypiques/extremes





# Application 3.6 - Fusionner deux arrivages
print ("APPLICATION 3.6 :")

## 1. Créez arrivage_lundi = ["Pommes", "Carottes"] et arrivage_mardi = ["Miel de montagne", "Pommes"].
arrivage_lundi = ["Pommes", "Carottes"]
arrivage_mardi = ["Miel de montagne", "Pommes"]
## 2. Créez arrivages qui contient les deux listes réunies avec +.
arrivages = arrivage_lundi + arrivage_mardi
## 3. Affichez les produits séparés par des virgules avec join().
print("Liste des arrivages : " + ", ".join(arrivages))
## 4. Combien de fois « Pommes » apparaît-il ?
### Pommes apparait deux fois étant dans chaque arrivage.






# Application 3.7 - Manipuler des tuples
print ("APPLICATION 3.6 :")

## 1. Créez le tuple magasin = ("Issoire", "63500", 2019) (nom, code postal, année d'ouverture). Déballez-le en trois variables et affichez une phrase avec une f-string.
magasin = ("Issoire", "63500", 2019)
nom, code_postal, annee_douverture = magasin
print(f"Le magasin s'appelle {nom}, son code postal est {code_postal}, et son année d'ouverture le {annee_douverture}")

## 2. Essayez de modifier l'année d'ouverture. Copiez le message d'erreur en commentaire.
### magasin[2] = 2026
###TypeError: 'tuple' object does not support item assignment

## 3. Avec scores_satisfaction = (4, 5, 3, 4, 5, 4, 2), affichez combien de fois la note 4 apparaît, l'index du premier 5, et la note moyenne.
scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print(f"La note 4 apparait {scores_satisfaction.count(4)} fois, l'index du premier 5 est {scores_satisfaction.index(5)}, et la moyenne est {sum(scores_satisfaction) / len (scores_satisfaction):.2f} !")

## 1. Dans quelle situation l'erreur de l'étape 2 est-elle utile plutôt que gênante ?
### Elle permet de s'assurer que des variables restent 'liés' ensembles.
## 2. Le déballage de l'étape 1 fonctionnerait-il avec deux variables seulement ? Testez et notez ce que vous observez.
test = (1, 2)
a, b = test
print(f"test renvoie {a} et {b}?")
### Oui le déballage marche.




print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---
semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")

## 1. Affichez le chiffre d'affaires total de chaque semaine et l'évolution en pourcentage entre la semaine 1 et la semaine 2 : (total2 - total1) / total1, affiché avec :.1%.
ca_total = (sum(semaine_1), sum(semaine_2))
evolution = (ca_total[1]-ca_total[0]) / ca_total[0]
print(f"L'evolution est de {evolution:.1%}%")
## 2. Trouvez le meilleur chiffre d'affaires de la semaine 2 et le jour correspondant (utilisez index() puis le tuple jours).
index_max_semaine_2 = semaine_2.index(max(semaine_2))
print(f"Le meilleur ca de la semaine 2 est {semaine_2[index_max_semaine_2]}. Son jour est {jours[index_max_semaine_2]}")
## 3. Convertissez semaine_2 en liste nommée analyse. On vous signale une erreur de saisie : le jeudi valait 66.0 et non 61.0. Corrigez dans analyse (pas dans le tuple).
analyse = [semaine_2[0],semaine_2[1],semaine_2[2],semaine_2[3],semaine_2[4],semaine_2[5]]
analyse[jours.index("jeudi")] = 66.0
## 4. Ajoutez à analyse le chiffre d'affaires du dimanche (ouverture exceptionnelle) : 35.5.
analyse.append(35.5)
## 5. Supprimez de analyse la plus petite valeur (trouvez-la avec min()), puis affichez la moyenne des valeurs restantes.
analyse.pop(analyse.index(min(analyse)))
print(f"La moyenne des valeurs restantes est de : {(sum(analyse) / len(analyse)):.2f}")
## 6. Affichez les trois meilleurs chiffres d'affaires de analyse, triés du plus grand au plus petit.
### Cette méthode rend analyse inutilisable, mais je ne savais pas comment faire
max1 = max(analyse)
analyse.remove(max1)
max2 = max(analyse)
analyse.remove(max2)
max3 = max(analyse)
print("Les 3 meilleurs chiffres d'affaires sont :", max1, max2, max3)
## 7. Affichez en une ligne la liste des jours séparés par des tirets, avec join().
print("Voici la liste des jours : ", "-".join(jours))

## 1. Pourquoi a-t-on fait la correction de l'étape 3 dans une copie et non dans le tuple d'origine ? Quel est l'intérêt de garder la donnée brute ?
### Parce qu'on ne pouvait pas modifier le tuple d'origine. Garder la donnée brute peut être utile pour avoir l'historique, pour savoir qu'il y avait une erreur à cet endroit si elle a été utilisé ailleurs, ou pour garder la trâce de ce qu'a fait l'utilisateur si ça vient de sa saisie.
## 2. À l'étape 5, supprimer la plus petite valeur avant de calculer une moyenne : dans quel cas réel est-ce justifié ? Dans quel cas est-ce une manipulation trompeuse ?
### Enlever la plus petite valeur permet d'enlever une valeur extrême, mais si c'était le but, il aurait mieux value enlever la valeur la plus haute également. Si le magasin n'est ouvert que le dimanche matin, alors enlever la plus petite valeur sera probablement celle de dimanche et donc gardera la moyenne du magasin sur une journée complète. Et si il y a une énorme vente le dimanche, un autre jour pourra être enlevé exceptionnellement, et on gardera la valeur extrême.
### Par contre, si cette moyenne est utilisé à des fins publicitaires, elle ne sera pas justifié.