
def calculer_montant(quantite, prix):
    """ Multiplie deux variables et arrondi à 2 décimales """
    return round(quantite * prix, 2)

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

def top(dictionnaire, n=3, cle_affichage="produit", cle_tri="montant"):
    """A partir d'un 'dictionnaire', donne le top 'n' 'cle_affichage' en fonction de 'cle_tri' """
    temp = {}
    sort = {}
    for d in dictionnaire:
        temp[d[cle_affichage]] = round(temp.get(d[cle_affichage], 0) + d[cle_tri], 2)
    sort = sorted(temp.items(), key=lambda x: x[1], reverse=True) 
    return sort[0:n]

def nettoyer_texte(texte):
    return texte.strip().capitalize()
print("'  riom ' nettoyé vaut :", nettoyer_texte("  riom "))
print("'MIEL DE MONTAGNE' nettoyé vaut :", nettoyer_texte("MIEL DE MONTAGNE"))


