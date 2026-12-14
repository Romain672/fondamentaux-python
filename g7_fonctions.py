# Application 7.1 - Vos premières fonctions
print("APPLICATION 7.1 :")

## 1. Écrivez appliquer_remise(montant, taux=10) qui renvoie le montant après remise, arrondi à 2 décimales. Testez avec 59.40 (taux par défaut) et avec 59.40 et un taux de 25.
def appliquer_remise(montant, taux=10):
    return round(montant * (1 - taux / 100), 2)
print("Remise de 59.4 :", appliquer_remise(59.4))
print("Remise de 59.4 avec un taux de 25% :", appliquer_remise(59.4, 25))


## 2. Écrivez nettoyer_texte(texte) qui renvoie le texte sans espaces autour et avec une majuscule au début (guide 2). Testez avec "  riom " et "MIEL DE MONTAGNE".
def nettoyer_texte(texte):
    return texte.strip().capitalize()
print("'  riom ' nettoyé vaut :", nettoyer_texte("  riom "))
print("'MIEL DE MONTAGNE' nettoyé vaut :", nettoyer_texte("MIEL DE MONTAGNE"))

## 3. Écrivez evolution(avant, apres) qui renvoie l'évolution en pourcentage entre deux valeurs. Testez avec 377.5 et 412.0.
def evolution(avant, apres):
    return (apres - avant) / avant
print(evolution(377.5, 412.0))

## reprenez votre code de l'activité du guide 2 ou du guide 5. Quelles lignes auriez-vous pu remplacer par l'appel d'une de ces fonctions ?
### Lors de l'activité 5, il y a eu pas mal de nettoyages, on aurait pu l'automatiser.





# Application 7.2 - return ou print
print("APPLICATION 7.2 :")

## 1. Écrivez statut_objectif(ca, objectif) qui renvoie "atteint", "presque atteint" (au moins 90 %) ou "non atteint" (guide 5).
def statut_objectif(ca, objectif):
    percent = ca / objectif
    if percent > 1:
        return "Objectif atteint"
    elif percent > 0.9:
        return "Objectif presque atteint"
    elif percent > 0:
        return "Objectif non atteint"
    else:
        return "Evolution négative, pensez à vérifier l'ordre des variables"

## 2. Appelez-la pour les trois magasins : Clermont (377.50 ; objectif 350), Riom (279.10 ; 300), Issoire (276.50 ; 320), et affichez une phrase pour chacun.
print("Clermont : ", statut_objectif(377.5, 350))
print("Riom : ", statut_objectif(279.1, 300))
print("Clermont : ", statut_objectif(276.50 , 320))


## 3. Comptez combien de magasins ont le statut "atteint" en réutilisant le résultat de la fonction.



## 1. Remplacez return par print dans statut_objectif. La question 3 fonctionne-t-elle encore ? Expliquez pourquoi avec vos mots.


## 2. Une fonction qui « renvoie » et une fonction qui « affiche » : laquelle est la plus réutilisable ? Pourquoi ?







