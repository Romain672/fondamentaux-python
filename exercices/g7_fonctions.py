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
    return round((apres - avant) / avant, 2)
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
print("Issoire : ", statut_objectif(276.50 , 320))

## 3. Comptez combien de magasins ont le statut "atteint" en réutilisant le résultat de la fonction.
liste_magasins = [
    {"magasin": "Clermont", "ca": 377.5, "objectif": 350},
    {"magasin": "Riom", "ca": 279.1, "objectif": 300},
    {"magasin": "Clermont", "ca": 276.5, "objectif": 320},
]

cpt = 0
for l in liste_magasins:
    if statut_objectif(l["ca"], l["objectif"]) == "Objectif atteint":
        cpt += 1
print("Nombre de magasins avec le statut 'atteint' :", cpt)


## 1. Remplacez return par print dans statut_objectif. La question 3 fonctionne-t-elle encore ? Expliquez pourquoi avec vos mots.
### Non. Parce que la condition if juste au dessus n'est plus vrai, donc le compteur n'augmente plus

## 2. Une fonction qui « renvoie » et une fonction qui « affiche » : laquelle est la plus réutilisable ? Pourquoi ?
### L'affichage est plus universelle vu qu'elle ne dépend pas des versions, elle se contente d'afficher. Celle qui renvoie dépend des fonctions et variables utilisés




# Application 7.3 - Observer la portée
print("APPLICATION 7.3 :")

## 1. Copiez l'exemple ci-dessus, puis ajoutez print(montant_tva) à la fin. Lisez l'erreur et notez-la en commentaire.
TVA = 5.5

def prix_ttc(prix_ht):
    montant_tva = prix_ht * TVA / 100
    return prix_ht + montant_tva

print(prix_ttc(20))
print(TVA)
### print(montant_tva)
### NameError: name 'montant_tva' is not defined

## 2. Créez une variable total = 0 en dehors d'une fonction, puis une fonction qui fait total = 100 à l'intérieur. Appelez-la puis affichez total. Que vaut-il ?
total = 0
def total_non_defini():
    total = 100
total_non_defini()
print("Total (hors de la fonction) vaut :", total)    

## en quoi le fait qu'une fonction ne puisse pas modifier « par accident » les variables du reste du programme est-il une protection ?
### Si deux variables de développeurs différents travaillent avec le même code et sont identiques, la valeur hors fonction va rester correcte.




# Application 7.4 - Fonctions de regroupement
print("APPLICATION 7.4 :")

## 1. Écrivez compter_par(ventes, cle) qui renvoie le nombre de ventes par groupe.
def compter_par(ventes, cle):
    resultat = {}

    for v in ventes:
        current_cle = v.get(cle)
        if v.get(cle) not in resultat:
            resultat[current_cle] = v.get("montant")
        else:
            resultat[current_cle] = resultat.get(current_cle) + v.get("montant")
    return resultat
mes_ventes_test = [
    {"magasin": "Clermont", "categorie": "Épicerie", "montant": 29.7},
    {"magasin": "Riom", "categorie": "Crèmerie", "montant": 7.5},
    {"magasin": "Clermont", "categorie": "Crèmerie", "montant": 23.2},
]
print("Nombre de ventes par groupe : ", compter_par(mes_ventes_test, "categorie"))


## 2. Écrivez valeurs_distinctes(ventes, cle) qui renvoie l'ensemble des valeurs distinctes d'une colonne.
# def valeurs_distinctes (ventes, cle):
#     resultats = []
#     for v in ventes:
#         resultats.append(v.get(cle))
#     return set(resultats)

def valeurs_distinctes (ventes, cle):
    resultats = set()
    for v in ventes:
        resultats.add(v.get(cle))
    return resultats

print("Ensemble des valeurs distinctes de catégories:", valeurs_distinctes(mes_ventes_test, "categorie"))

## 3. Testez-les sur la liste ventes de l'activité du guide 6 (copiez-la) avec les clés "magasin", "jour" et "produit".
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

print("Ensemble des valeurs distinctes de magasin:", valeurs_distinctes(ventes, "magasin"))
print("Ensemble des valeurs distinctes de jour:", valeurs_distinctes(ventes, "jour"))
print("Ensemble des valeurs distinctes de produit:", valeurs_distinctes(ventes, "produit"))

## Question de réflexion : combien de lignes vous a coûté le calcul « par jour » une fois la fonction écrite ? Comparez avec le guide 6.
### 1 ligne au lieu de 8




print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---

## 1. calculer_montant(quantite, prix) : renvoie le montant arrondi à 2 décimales.
def calculer_montant(quantite, prix):
    """ Multiplie deux variables et arrondi à 2 décimales """
    return round(quantite * prix, 2)

## 2. ajouter_montants(ventes) : ajoute la clé "montant" à chaque vente (en utilisant calculer_montant) et renvoie la liste.
def ajouter_montants(ventes):
    """ Ajoute la clé 'montant' à un dictionnaire qui contient les clés 'quantite' et 'prix' """
    for v in ventes:
        v["montant"] = calculer_montant(v["quantite"], v["prix"])
    return ventes

## 3. ca_total(ventes) et ca_par(ventes, cle) : comme dans la section 7.
def ca_total(ventes):
    """ Additionne toutes les clés 'montant' d'un dictionnaire """
    resultat = 0
    for v in ventes:
        resultat += v.get("montant", 0)
    return round(resultat, 2)

def ca_par(ventes, cle):
    """ Retourne un dictionnaire qui contient la somme des clés 'montant' et les groupes par rapport à une clé donnée """
    resultat = {}
    for v in ventes:
        current_key = v.get(cle)
        resultat[current_key] = resultat.get(current_key, 0) + v["montant"]
    return resultat


## 4. top(dictionnaire, n=3) : renvoie la liste des n couples (clé, valeur) les plus élevés, triés par valeur décroissante (recette du guide 6).
def top(dictionnaire, n=3, cle_affichage="produit", cle_tri="montant"):
    """A partir d'un 'dictionnaire', donne le top 'n' 'cle_affichage' en fonction de 'cle_tri' """
    temp = {}
    sort = {}
    for d in dictionnaire:
        temp[d[cle_affichage]] = round(temp.get(d[cle_affichage], 0) + d[cle_tri], 2)
    sort = sorted(temp.items(), key=lambda x: x[1], reverse=True) 
    return sort[0:n]


## 5. statut_objectif(ca, objectif) : comme dans l'application 7.2.
def statut_objectif(ca, objectif):
    """A partir d'un ca et d'un objectif, retourne un message selon le statut de l'objectif"""
    percent = ca / objectif
    if percent > 1:
        return "Objectif atteint"
    elif percent > 0.9:
        return "Objectif presque atteint"
    elif percent > 0:
        return "Objectif non atteint"
    else:
        return "Evolution négative, pensez à vérifier l'ordre des variables"

## 6. afficher_rapport(ventes, objectifs) : affiche le CA total, le CA par magasin avec le statut de chaque magasin, et le top 3 des produits.
def afficher_rapport(ventes, objectifs):
    total = ca_total(ventes)
    print("Le ca total est de", total)
    liste_ca_per_magasin = ca_par(ventes, "magasin")
    for m in liste_ca_per_magasin:
        statut = statut_objectif(liste_ca_per_magasin[m], objectifs[m])
        print(f"{m} : ca : {liste_ca_per_magasin[m]} : {statut}")
    print("Top 3 des produits :", top(ventes))


## 7. main() : crée la liste des ventes et le dictionnaire objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}, appelle les fonctions dans l'ordre, puis appelez main() en bas du fichier.
def main ():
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
    ajouter_montants(ventes)

    objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}
    print("Top 3 des produits :", top (ventes, 3, "produit", "montant"))
    print("Top 2 des jours en fonction des quantités :", top (ventes, 2, "jour", "quantite"))

    afficher_rapport(ventes, objectifs)

main()



## 1. Dessinez (sur papier ou en commentaire) quelle fonction appelle quelle autre fonction. Ce schéma ressemble-t-il à un algorithme du guide 0 ?
###                  main
###        V                        V
### ajouter_montants         afficher_rapport
###        V                 V      V         V
### calculer_montant       top   ca_total    ca_par

## 2. Si demain la direction veut le chiffre d'affaires par catégorie, combien de lignes devez-vous ajouter ?
### On doit modifier ces deux là:
### liste_ca_per_magasin = ca_par(ventes, "magasin")
### objectifs = {"Clermont": 120, "Riom": 28, "Issoire": 80}

## 3. Quelle fonction de votre boîte à outils vous semble la plus utile pour un futur projet ? Pourquoi ?
### Le top est un très bon mix entre complexité et utilité. D'autres seraient utiles plus souvent, mais feraient gagner moins de temps si 

