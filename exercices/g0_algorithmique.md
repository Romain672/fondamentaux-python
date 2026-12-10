##### Application 0.1
### 1.
1/ Aller dans la cuisine
2/ Sortir le thé
3/ Sortir de l'eau
4/ Verser de l'eau et du thé dans une casserole
5/ Faire bouillir l'eau
6/ Attendre 3 minutes
7/ Sortir une tasse
8/ Verser le thé dans une tasse ou théière
9/ Eteindre la plaque de cuisson

### 2.
# Dans la majorité des cas, l'algorythme ne marcherait plus ou ne ferait plus sens.
#Dans certains cas, le résultat final ne serait pas celui attendu.

### 3.
# Non, il renverait une erreur. Je remplacerait l'étape 2/ par:

2/ Est ce qu'il reste du thé?
2oui/ Sortir le thé
2non/ Acheter du thé et revenir à l'étape 1/





##### Application 0.2
### 1. Calculer le prix TTC d'un produit à partir de son prix hors taxe (TVA à 5,5 %).
| Entrées | Traitement | Sorties |
| --- | --- | --- |
| produit, prix_unitaire | prix_TTC=prix_unitaire * 1,055 | produit, prix_TTC |

### 2. Trouver le produit le plus vendu de la semaine dans une liste de ventes.
| Entrées | Traitement | Sorties |
| --- | --- | --- |
| produit, quantite | pour chaque produit: quantite_vendu_par_produit = SUM(quantite) |  produit, quantite_vendu_par_produit |

### 3. Dire si un magasin a atteint son objectif de chiffre d'affaires du mois.
| Entrées | Traitement | Sorties |
| --- | --- | --- |
| magasin, produit, quantite_vendu_par_produit, benefice_produit, objectif_ca | pour un magasin X: SUM(quantite_vendu_par_produit * benefice_produit) et comparer ça à objectif_ca : si la somme est supérieure ou égale l'objectif est atteint (objectif_atteint = "oui"), sinon il n'est pas atteint (objectif_atteint = "non") | magasin, objectif_atteint |

# Les données réelles pourraient ne pas être écrites de la même façon, ou avoir d'autres informations à utiliser pour atteindre le résultat





##### Application 0.3
### 1. Le prix TTC : lire un prix hors taxe, calculer et afficher le prix TTC (TVA 5,5 %).
DÉBUT
    LIRE prix_hors_taxe
    prix_ttc ← prix_hors_taxe * 1,055
    AFFICHER prix_ttc
FIN

### 2. Le nombre de grosses ventes : à partir d'une liste de montants, compter combien de ventes dépassent 20 €.
DÉBUT
    LIRE montants
    nbr_grosses_ventes ← 0
    POUR chaque élément DE montants FAIRE 
        SI élément > 20 ALORS
            nbr_grosses_ventes ← nbr_grosses_ventes + 1
        FIN SI
    FIN POUR
    AFFICHER nbr_grosses_ventes
FIN

### 3. La vente la plus élevée : à partir d'une liste de montants, trouver le montant maximum sans utiliser de fonction toute faite. Indice : gardez dans une variable « le plus grand vu jusqu'ici ».
DÉBUT
    LIRE montants
    temp_max ← 0
    POUR chaque élément DE montants FAIRE 
        SI élément > temp_max ALORS
            temp_max ← élément
        FIN SI
    FIN POUR
    montant_maximum ← temp_max
    AFFICHER montant_maximum
FIN

# 1. J'ai iniitialisé le maximum à 0. Si toutes les valeurs négatives étaient négatives, il renverrait 0.
# On pourrait à la place l'initialiser par une valeur de montant au hasard, la première
# 2. Pour le premier algorythme, on a utilisé séquence et variable, et pour les deux autres on a utilisé séquence, variable, et condition.





##### Application 0.4
DÉBUT
    LIRE montants_commande
    LIRE ville
    SI montants_commande >= 60 ALORS 
        total = montants_commande
    SINON
        SI ville == "Clermont-Ferrand" ALORS
            total = montants_commande + 3
        SINON
            total = montants_commande + 6.5
        FIN SI
    FIN SI
    AFFICHER total
FIN

``` mermaid
flowchart TD
A([Début]) --> B
B[Lire montant_commande et ville] --> C{montant_commande >= 60?}
C --> |Yes| E[total = montant_commande]
C --> |No| D{ville = Clermont-Ferrand?}
D --> |Yes| F[total = montant_commande + 3]
D --> |No| G[total = montant_commande + 6,5]
E --> I
F --> I
G --> I
I[/Afficher total/] --> J([Fin])
```
# Un logigramme similaire est aussi disponible sur Logigramme.png
# 1. Le logigramme contient deux losanges parce qu'on a deux questions à poser. Il faut tester deux variables différentes qui mènent à trois options possible.
# 2. Tout marche :D
# 3. Lorsque j'ai créé l'algorythme, je me suis dis qu'il fallait faire attention à la syntaxe à cet endroit. On pourrait faire des OU en chaine dans l'algorythme qui régleraient certains cas, mais si quelqu'un écrit "clemront-FErrand", ça posera toujours problème. Il faudrait plutôt nettoyer les données de temps en temps ou changer le formulaire et éventuellement demander à l'utilisateur de retaper.





##### Application 0.5
### 1. Dressez le tableau de suivi (colonnes : tour, q, compteur, somme)

| Étape | quantites | compteur | somme |
| --- | --- | --- | --- |
| Initialisation | [5, 0, 12, 3, 0, 7] | 0 | 0 |
| Etape q[0]=5 | [5, 0, 12, 3, 0, 7] | 1 | 5 |
| Etape q[1]=0 | [5, 0, 12, 3, 0, 7] | 1 | 5 |
| Etape q[2]=12 | [5, 0, 12, 3, 0, 7] | 2 | 17 |
| Etape q[3]=3 | [5, 0, 12, 3, 0, 7] | 3 | 20 |
| Etape q[4]=0 | [5, 0, 12, 3, 0, 7] | 3 | 20 |
| Etape q[5]=7 | [5, 0, 12, 3, 0, 7] | 4 | 27 |
| Afficher somme / compteur | [5, 0, 12, 3, 0, 7] | 4 | 27 |

# L'algorythme affiche à la 6.75.
# Cet algorythme calcule la moyenne des quantites non nulles.
# Sans le q > 0, on ferait la moyenne de toutes les quantites, ce qui ferait baisser cette moyenne. Dans certains cas, on ne souhaite pas utiliser ces données, par exemple si un utilisateur n'a rien acheté.
# Si toutes les quantités valaient 0, on aurait une division par zéro ce qui ferait planter le programme.







