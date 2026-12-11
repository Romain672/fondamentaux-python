# Application 2.1
print("APPLICATION 2.1 :")
produit = "Fromage de chèvre"
## Affichez le premier caractère.
print(produit[0])
## Affichez le dernier caractère avec un index négatif.
print(produit[-1])
## Affichez le caractère à l'index 8. Est-ce celui que vous attendiez ?
print(produit[8])
### Oui c'était celui que j'attendais: l'espace compte. le 'd' de 'de' possède l'index 8





# Application 2.2
print("APPLICATION 2.2 :")
cle_vente_example = "CLE-2026-02-04-V021"
## Extrayez le code magasin (CLE).
print (cle_vente_example[0:3])
## Extrayez la date complète (2026-02-04).
print (cle_vente_example[4:14])
## Extrayez le numéro de vente (V021) avec un index négatif.
print (cle_vente_example[-3:])
## Extrayez uniquement le mois (02).
print (cle_vente_example[9:11])
## Pourquoi la règle « début inclus, fin exclu » est-elle pratique ? (Indice : que vaut fin - debut ?)
### Ca permet de savoir d'avoir le bon nombre de caractères quand on effectue la soustraction des deux valeurs.
## Cette méthode fonctionnerait-elle si un magasin avait un code de 4 lettres ? Quel est le risque du slicing par position sur des données réelles ?
### Non la méthode ne marcherait pas vu que tout serait décalé d'un rang. Le risque du slicing c'est que si une donnée n'est pas de la bonne taille ou est par exemple non renseigné donc vide ou nulle, le slicing par position serait décalé et ne fonctionnerait pas.





# Application 2.3
print("APPLICATION 2.3 :")
libelle = "Jus de pomme bio 1L"
## Affichez la longueur du libellé.
print ("La longueur du libellé est", len(libelle))
## Le libellé contient-il "bio" ? et "Bio" ?
print ("Est ce que libellé contient 'bio'?", "bio" in libelle)
print ("Est ce que libellé contient 'Bio'?", "Bio" in libelle)
## Le libellé se termine-t-il par "1L" ? Testez avec libelle.endswith("1L"), puis trouvez la méthode qui teste le début.
print ("Est ce que libellé se termine par '1L'?", "1L" in libelle[-2:])
print ("Est ce que libellé se termine par '1L'?", libelle.endswith("1L"))
print ("Est ce que libellé commence par '1L'?", libelle.startswith("1L"))





# Application 2.4
print("APPLICATION 2.4 :")
m1 = "ISSOIRE"
m2 = " issoire"
m3 = "Issoire  "
print("m1 == m2 est", m1 == m2)
### m1 == m2 vaut False
m1 = m1.strip().capitalize() ; m2 = m2.strip().capitalize() ; m3 = m3.strip().capitalize()
print("une fois nettoyé, m1 == m2 == m3 est", m1 == m2 == m3)

## Dans quel ordre faut-il appeler strip() et capitalize() ? Testez " issoire".capitalize().strip() : le résultat est-il le même ? Pourquoi ?
print("' issoire'.capitalize().strip() vaut ", " issoire".capitalize().strip())
### Utiliser captilize d'abord va mettre en majuscule l'espace, puis faire strip va l'enlever, du coup le texte sera en minuscule.
## Pourquoi utiliser capitalize() plutôt que title() pour "lentilles vertes" ?
### title() va transformer le texte en 'Lentilles Vertes' ce qui est rarement utile, on préfère avoir une majuscule en début de donnée uniquement.





# Application 2.5
print("APPLICATION 2.5 :")
prix_brut = "9,90"
### float(prix_brut)
print("prix_brut.replace(',', '.') vaut", prix_brut.replace(",", "."))
print("float(prix_brut.replace(',', '.')) vaut", float(prix_brut.replace(",", ".")))
print("3 pots de miel valent", float(prix_brut.replace(",", ".")) * 3)
print("3 pots de miel avec l'arrondi valent", round(float(prix_brut.replace(",", ".")) * 3, 2))

## d'où viennent les virgules dans les fichiers de données en France ? Citez un logiciel qui en produit.
### Je suppose que la plupart des entreprises auront des virgules dans les prix. En classe il y a les notes. En météo les degrés. En physique pour divers calculs...
### Google indique que les virgules viennent de données du format historique CSV où la , servait à séparer les données aux US, alors que l'europe utilisait les ; (vu que les virgules servaient aux calculs)





# Application 2.6
print("APPLICATION 2.6 :")
date_vente = "2026-02-04"
## Avec date_vente = "2026-02-04", utilisez split("-") pour obtenir l'année, le mois et le jour.
morceaux = date_vente.split("-")
mois = morceaux[1]
annee = morceaux[0]
jour = morceaux[2]
## Affichez la date au format français 04/02/2026 avec une f-string.
print("date 2026-02-04 au format français :", f"{jour}/{mois}/{annee}")
## comparez avec l'application 2.2. Quelle méthode (slicing ou split) est la plus robuste si le format change un peu, et pourquoi ?
### slicing est plus robuste vu qu'on peut écrire quasiment n'importe quoi entre les splits, et ça ne va compromettre que la donnée entre ces splits. Quel que soit la longueur des données, ça marche également. Si des données sont nulles mais que le séparateur est correct ça marche aussi.





# Activité de fin
print("ACTIVITE DE FIN :")
ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"

## Découpez la ligne (attention : le séparateur est le point-virgule).
ligne_decoupe = ligne.split(";")
## Rangez chaque morceau dans une variable au nom explicite : id_vente, magasin, produit, quantite, prix_unitaire.
id_vente = ligne_decoupe[0]
magasin = ligne_decoupe[1]
produit = ligne_decoupe[2]
quantite = ligne_decoupe[3]
prix_unitaire = ligne_decoupe[4]
## Nettoyez : supprimez les espaces, mettez le magasin et le produit au format « Majuscule au début », convertissez la quantité en int et le prix en float (attention à la virgule).
id_vente = id_vente.strip()
magasin = magasin.strip().capitalize()
produit = produit.strip().capitalize()
quantite = int(quantite.strip())
prix_unitaire = float(prix_unitaire.strip().replace(",","."))
### print("ligne_decoupe :", ligne_decoupe)

## Calculez le montant de la vente.
montant_vente = quantite * prix_unitaire
## Vérifiez que l'identifiant commence bien par "V" et affichez le résultat de ce contrôle.
identifiant_valide = (id_vente[0] == "V")



## Affichez un résumé :
print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} * {prix_unitaire:.2f} € = {montant_vente:.2f} €")
print("Identifiant_valide : ", identifiant_valide)


# Questions de réflexion :
## Combien de transformations avez-vous appliquées pour passer de la ligne brute au résumé ? Lesquelles étaient invisibles à l'oeil nu ?
### 7 types différentes: float, int, :.2f, strip, capitalize, replace, split
### float, int, et replace étaient invisibles à l'oeil nu.

## Si vous deviez traiter 10 000 lignes comme celle-ci, que faudrait-il que Python sache faire en plus ? (Vous le verrez dans le guide 6.)
### Il faudrait pouvoir parcourir les 10 000 lignes en une seule boucle.

