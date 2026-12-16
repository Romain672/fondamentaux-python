# Application 8.1 - Vos premières fonctions
print("APPLICATION 8.1 :")
# print(chiffre_affaires)
# int ('deux')
# "Total : " + 12
# ["Riom", "Issoire"][5]
# {"Riom": 279.1}["Clermont"]
# open("donnees/inexistant.csv")
## pour chacune, la cause vient-elle du code ou des données ? Qu'est-ce que cela change dans la façon de la corriger ?
### La cause vient du code, on fait appel à des choses qui n'existent pas.
### 4 & 5 semblent être une écrite que je n'utilise pas, et viendraient donc de données manquantes
### 6 vient d'un fichier inexistant
### Pour les corriger, il faut soit réfléchir au code, puis le changer, soit trouver les données manquantes si elles existent.





# Application 8.2 - Saisie robuste
print("APPLICATION 8.2 :")

## 1. accepte 5.80 et 5,80 (pensez à replace())
## 2. en cas de ValueError, affiche Ce n'est pas un prix valide, recommencez et redemande
## 3. sort de la boucle (break) dès qu'un prix valide est saisi, puis l'affiche avec 2 décimales
while (True):
    # input_prix = input("Entrez un prix : ")
    input_prix = "43"
    # print((input_prix).isdigit())
    try:
        input_prix = input_prix.replace(",",".")
        input_prix = float(input_prix)
        break
    except ValueError:
        print("Ce n'est pas un prix valide, recommencez")
print("Input :", round(input_prix, 2))

## comparez avec l'application 6.7 du guide 6 qui utilisait isdigit(). Quelle solution accepte le plus de saisies correctes ? Laquelle est la plus simple à lire ?
### isdigit() n'accepte pas les nombres à virgules. Elle est plus simple à lire mais accepte moins de choses.





print("ACTIVITE DE FIN DE GUIDE :")
# --- Activité de fin de guide ---
lignes = [
    {"id": "V010", "quantite": "5", "prix": "0.90", "montant":"4.50"},
    {"id": "V012", "quantite": "", "prix": "3.50 $"},
    {"id": "V027", "quantite": "deux", "prix": "1.50 €"},
    {"id": "V036", "quantite": "6", "prix": "5,80"},
    {"id": "V040", "quantite": "3", "prix": ""},
    {"id": "V053", "quantite": "-5", "prix": "2.10"},
    {"id": "V058", "quantite": "5", "prix": "5.80"},
]

## 1. Écrivez valider_prix(texte) sur le modèle de valider_quantite : prix vide refusé, virgule remplacée par un point, prix inférieur ou égal à 0 refusé.
def valider_prix(texte):
    try:
        texte = texte.strip().replace(",", ".")
        texte = float(texte)
        if texte < 0:
            jksdfhnkjfdnhgjnfdjlnhkj
    except NameError:
        return False
    except TypeError:
        return False
    except ValueError:
        return False
    return True
    
#prix = input("Entrez un prix : ")
prix = "88"
if valider_prix(prix):
    print("Prix accepté")
else:
    print("Prix refusé")


## 2. Écrivez nettoyer_ligne(ligne) qui renvoie un dictionnaire propre avec id, quantite (int), prix (float) et montant, en utilisant les deux fonctions de validation.
def nettoyer_ligne(ligne):
    """ Nettoie la ligne en renvoyant un dictionnaire. Renvoie None pour les mauvais type et 'Erreur' pour les saisis incorrectes qui semblent correctes """
    dictionnaire_propre = {}
    ## id (str)
    if ligne.get("id") == None:
        return "Erreur : Id non défini"
    else:
        text = str(ligne.get("id")).strip()
        if text == "":
            return "Erreur : Id sans valeur"
        else:
            dictionnaire_propre["id"] = text        
    ## quantite (int)
    try:
        nbr = ligne.get("quantite").replace(",",".").strip()
        if nbr == "":
            return "Erreur : Quantité sans valeur"
        elif float(int(float(nbr))) != float(nbr):
            return "Erreur : Quantité non entière"
        else:
            dictionnaire_propre["quantite"] = int(float(nbr))
    except ValueError:
       return "Erreur : Quantité n'est pas un nombre"
    except AttributeError:
        return "Erreur : Quantité non défini"
    ## prix (float)
    try:
        nbr = ligne.get("prix", None).strip().replace("€","").replace(",",".")
        if nbr == "":
            return "Erreur : Prix sans valeur"
        if nbr[-1] == "$":
            return "Erreur : Prix avec $ détecté"        
        if float(nbr) < 0:
            return "Erreur : Prix négatif"
        else:
            dictionnaire_propre["prix"] = float(nbr)
    except ValueError:
        return "Erreur : Prix n'est pas un nombre"
    except AttributeError:
        return "Erreur : Prix non défini"
    ## montant (float)
    try:
        if "montant" in ligne:
            #print("montant est dans la ligne")
            nbr = ligne.get("montant").strip().replace(",",".")
            if float(nbr) == "":
                return "Erreur : Montant sans valeur"
            elif round(float(nbr),2)==float(nbr):
                dictionnaire_propre["montant"] = float(nbr)
            else:
                return "Erreur : Montant possède plus de 2 décimales"
        else:
            dictionnaire_propre["montant"] = dictionnaire_propre["quantite"] * dictionnaire_propre["prix"]
    except ValueError:
        return "Erreur : Montant n'est pas un nombre"
    except AttributeError:
        return "Erreur : Montant non défini"
    return dictionnaire_propre

# ligne_nettoye = nettoyer_ligne({"id":"rets  DdsSD", "quantite":" 34.46 6", "montant":"36,902", "prix":" 43.3"})
# print(ligne_nettoye)

## 3. Parcourez lignes : ajoutez chaque ligne propre dans ventes_valides ; en cas d'erreur, ajoutez dans rejets un tuple (id, raison).
ventes_valides = []
rejets = () #id, raison
rejets_list = list(rejets)
# rejets = tuple(rejets_list)

for l in lignes:
    retur = nettoyer_ligne(l)
    if type(retur) == str:
        if retur[0:9] == "Erreur : ":
            rejets_list.append([l.get("id"), retur])
            rejets = tuple(rejets_list)
        else:
            ventes_valides.append(retur)
    else:
        ventes_valides.append(retur)
print("--> Liste des ventes_valides :\n", ventes_valides)

## 4. Affichez le nombre de lignes valides, le CA total des lignes valides, puis la liste des rejets avec leur raison.
print("Nombre de lignes valides :", len(ventes_valides))
ca_total = 0
for v in ventes_valides:
    ca_total += float(v["montant"])
print("--> Liste des ventes_valides avec leur CA :\n", ventes_valides)
print("CA_total des lignes validées :", ca_total)
print("Liste des rejets\n", rejets)

## 5. Améliorez le message pour "deux" : au lieu du message technique de Python, affichez quantité non numérique (indice : un try / except dans valider_quantite, qui relance une ValueError avec votre propre message).
### déjà fait

## 1. La ligne V036 ("5,80") a été corrigée et non rejetée. Quelle est la différence entre corriger une donnée et la rejeter ? Qui devrait décider de la règle ?
### Rejeter c'est quand on est pas sur de la donnée. Une quantité de 3.2 pourrait correspondre à des litres, mais pourrait aussi être une erreur de saisi. Dans le doute il vaut mieux la rejeter.
### Corriger une données c'est quand on est confiant sur la nature de l'erreur. Un prix de 54,2 ou un id '   V036' à de très bonne chance d'être quelque chose de cohérent.
### En cas de doute, il faudrait regarder d'où vient l'erreur, et si ça vient d'une saisi ou si l'erreur reste ambigu, demander aux supérieurs qu'est ce qu'il faudrait faire de la donnée. Si ça semble correspondre, selon le cas on peut quand même remonter la modification pour avoir un deuxième ou troisième avis.

## 2. Pourquoi est-il important de compter et d'afficher les rejets plutôt que de les ignorer silencieusement ?
### Une quantité de "300 f" serait rejeté mais serait probablement une grosse vente. Une quantité de "2 k" serait probablement une vente de "2000" mais pourrait très bien être une vente de "2", et cette vente est très importante pour les statistiques car elle pourrait être élevé.

## 3. Racontez en trois phrases la dernière erreur qui vous a bloqué·e aujourd'hui, et comment vous l'avez résolue. Ajoutez-la dans l'onglet « Questions et blocages » du suivi.
### avoir la première ligne du dictionnaire de la boucle for passer deux fois par nettoyer_ligne. C'était dû à ventes_valides.append(nettoyer_ligne(l)) qui faisait appel une deuxième fois à la fonction, alors que ventes_valides.append(return) marchait.
