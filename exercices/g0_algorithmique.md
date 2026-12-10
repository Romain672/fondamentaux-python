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
Entrées / Traitement / Sorties
produit, prix_unitaire / prix_TTC=prix_unitaire * 1,055 / produit, prix_TTC

### 2. Trouver le produit le plus vendu de la semaine dans une liste de ventes.
Entrées / Traitement / Sorties
produit, quantite / pour chaque produit: quantite_vendu_par_produit = SUM(quantite) / produit, quantite_vendu_par_produit

### 3. Dire si un magasin a atteint son objectif de chiffre d'affaires du mois.
Entrées / Traitement / Sorties
magasin, produit, quantite_vendu_par_produit, benefice_produit, objectif_ca / pour un magasin X: SUM(quantite_vendu_par_produit * benefice_produit) et comparer ça à objectif_ca : si la somme est supérieure ou égale l'objectif est atteint (objectif_atteint = "oui"), sinon il n'est pas atteint (objectif_atteint = "non") / magasin, objectif_atteint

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
        SI élément > 20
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
        SI élément > temp_max
            temp_max ← élément
        FIN SI
    FIN POUR
    montant_maximum ← temp_max
    AFFICHER montant_maximum
FIN






    
    La vente la plus élevée : à partir d'une liste de montants, trouver le montant maximum sans utiliser de fonction toute faite. Indice : gardez dans une variable « le plus grand vu jusqu'ici ».

Questions de réflexion :

    Dans l'algorithme n° 3, par quelle valeur avez-vous initialisé votre variable « maximum » ? Que se passerait-il si toutes les ventes étaient négatives (des remboursements) et que vous l'aviez initialisée à 0 ?
    Quelle brique (séquence, variable, condition, répétition) avez-vous utilisée dans chaque algorithme ?






