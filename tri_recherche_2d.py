"""
Projet : Tri et recherche dans un tableau 2D
Groupe : 
Emilie Karol Seck
Ndeye Felicite Diop
Thialal Mbaye
Seynabou Dia
Ndeye Amy Biteye

Description :
Ce module permet d'effectuer différents algorithmes de tri
et de recherche sur un tableau à deux dimensions.
"""
import random

# Fonction pour générer un tableau 2D aléatoire
def generer_tableau(lignes, colonnes):
    """
    Cette fonction crée un tableau à deux dimensions (liste de listes)
    avec des valeurs aléatoires entre 0 et 100.
    """
    tableau = []
    
    for i in range(lignes):
        ligne = []
        for j in range(colonnes):
            valeur = random.randint(0, 100)
            ligne.append(valeur)
        tableau.append(ligne)
    
    return tableau


# Fonction pour afficher le tableau
def afficher_tableau(tab):
    """
    Cette fonction affiche le tableau 2D ligne par ligne.
    """
    for ligne in tab:
        print(ligne)


#Fonction de tri par insertion
def tri_insertion_tableau(tab):
    """
    TRI PAR INSERTION SUR TABLEAU 2D

    Principe :
    Le tri par insertion consiste à prendre un élément
    et à le placer à la bonne position dans la partie déjà triée.

    Avec un tableau 2D :
    - On transforme le tableau en liste 1D
    - On applique le tri
    - On reconstruit le tableau 2D

    Exemple :

    Tableau :
    [
      [5, 2],
      [9, 1]
    ]

    Liste obtenue :
    [5, 2, 9, 1]

    Étapes :
    - On prend 2 → on le place avant 5 → [2, 5, 9, 1]
    - On prend 9 → déjà bien placé
    - On prend 1 → on le place au début → [1, 2, 5, 9]

    Résultat final :
    [
      [1, 2],
      [5, 9]
    ]
    """

    # Étape 1 : Transformation du tableau 2D en liste 1D
    liste = [element for ligne in tab for element in ligne]

    # Étape 2 : Tri par insertion
    for i in range(1, len(liste)):
        cle = liste[i]  # élément à insérer
        j = i - 1

        # Décaler les éléments plus grands vers la droite
        while j >= 0 and liste[j] > cle:
            liste[j + 1] = liste[j]
            j -= 1

        # Insérer l'élément à sa position correcte
        liste[j + 1] = cle

    # Étape 3 : Reconstruction du tableau 2D
    index = 0
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            tab[i][j] = liste[index]
            index += 1

    return tab

#Fonction de tri par sélection
def tri_selection_tableau(tab):
    """
    TRI PAR SÉLECTION SUR TABLEAU 2D

    Principe :
    Le tri par sélection consiste à chercher le plus petit élément
    et à le placer au début, puis recommencer avec le reste.

    Avec un tableau 2D :
    - Transformation en liste
    - Tri
    - Reconstruction

    Exemple :

    Tableau :
    [
      [4, 7],
      [2, 5]
    ]

    Liste :
    [4, 7, 2, 5]

    Étapes :
    - Plus petit = 2 → on échange avec 4 → [2, 7, 4, 5]
    - Plus petit suivant = 4 → [2, 4, 7, 5]
    - Puis 5 → [2, 4, 5, 7]

    Résultat :
    [
      [2, 4],
      [5, 7]
    ]
    """

    # Étape 1 : Transformation en liste 1D
    liste = [element for ligne in tab for element in ligne]

    n = len(liste)

    # Étape 2 : Tri par sélection
    for i in range(n):
        min_index = i

        # Chercher le plus petit élément
        for j in range(i + 1, n):
            if liste[j] < liste[min_index]:
                min_index = j

        # Échanger les éléments
        liste[i], liste[min_index] = liste[min_index], liste[i]

    # Étape 3 : Reconstruction du tableau 2D
    index = 0
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            tab[i][j] = liste[index]
            index += 1

    return tab

#Fonction de tri à bulles
def tri_bulle_tableau(tab):
    """
    TRI À BULLE SUR TABLEAU 2D

    Principe :
    Le tri à bulle compare les éléments deux à deux
    et échange ceux qui ne sont pas dans le bon ordre.

    Avec un tableau 2D :
    - On transforme le tableau en liste 1D
    - On applique le tri à bulle
    - On reconstruit le tableau 2D

    Exemple :

    Tableau :
    [
      [5, 2],
      [9, 1]
    ]

    Liste :
    [5, 2, 9, 1]

    Étapes :
    - 5 > 2 → échange → [2, 5, 9, 1]
    - 9 > 1 → échange → [2, 5, 1, 9]
    - puis encore → [1, 2, 5, 9]

    Résultat :
    [
      [1, 2],
      [5, 9]
    ]
    """

    # Étape 1 : transformation en liste
    liste = [element for ligne in tab for element in ligne]

    n = len(liste)

    # Étape 2 : tri à bulle
    for i in range(n):
        for j in range(0, n - i - 1):

            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]

    # Étape 3 : reconstruction
    index = 0
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            tab[i][j] = liste[index]
            index += 1

    return tab

#Fonction de tri rapide
def tri_rapide_tableau(tab):
    """
    TRI RAPIDE SUR TABLEAU 2D

    Principe :
    Le tri rapide choisit un pivot et sépare les éléments
    en deux groupes (plus petits et plus grands).

    Avec un tableau 2D :
    - Transformation en liste
    - Tri rapide
    - Reconstruction

    Exemple :

    Tableau :
    [
      [4, 7],
      [2, 5]
    ]

    Liste :
    [4, 7, 2, 5]

    Étapes :
    pivot = 4
    gauche = [2]
    droite = [7, 5]

    Résultat trié :
    [2, 4, 5, 7]
    """

    # Fonction tri rapide (1D)
    def tri_rapide(liste):
        if len(liste) <= 1:
            return liste

        pivot = liste[0]
        gauche = [x for x in liste[1:] if x < pivot]
        droite = [x for x in liste[1:] if x >= pivot]

        return tri_rapide(gauche) + [pivot] + tri_rapide(droite)

    # Étape 1 : transformation
    liste = [element for ligne in tab for element in ligne]

    # Étape 2 : tri
    liste = tri_rapide(liste)

    # Étape 3 : reconstruction
    index = 0
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            tab[i][j] = liste[index]
            index += 1

    return tab

#Fonctions de tri par fusion
def _fusionner(gauche, droite):
    """
    FUSION DE DEUX LISTES TRIÉES

    Principe :
    On compare les éléments de deux listes déjà triées
    et on construit une nouvelle liste triée.

    Exemple :
    gauche = [2, 5]
    droite = [1, 4]

    Étapes :
    - comparer 2 et 1 → prendre 1
    - comparer 2 et 4 → prendre 2
    - comparer 5 et 4 → prendre 4
    - ajouter le reste → 5

    Résultat : [1, 2, 4, 5]
    """

    resultat = []
    i = 0
    j = 0

    # Comparaison des éléments des deux listes
    while i < len(gauche) and j < len(droite):
        if gauche[i] <= droite[j]:
            resultat.append(gauche[i])
            i += 1
        else:
            resultat.append(droite[j])
            j += 1

    # Ajouter les éléments restants
    resultat += gauche[i:]
    resultat += droite[j:]

    return resultat

def tri_fusion(liste):
    """
    TRI PAR FUSION (MERGE SORT)

    Principe : DIVISER POUR RÉGNER

    Étapes :
    1. Diviser la liste en deux parties
    2. Trier chaque partie récursivement
    3. Fusionner les deux parties triées

    Exemple :

    Liste initiale :
    [38, 27, 43, 3]

    Étapes :
    - Division → [38, 27] et [43, 3]
    - Division → [38] [27] [43] [3]
    - Fusion → [27, 38] et [3, 43]
    - Fusion finale → [3, 27, 38, 43]
    """

    if len(liste) <= 1:
        return liste

    milieu = len(liste) // 2
    gauche = liste[:milieu]
    droite = liste[milieu:]

    gauche = tri_fusion(gauche)
    droite = tri_fusion(droite)

    return _fusionner(gauche, droite)

def trier_tableau_fusion(tab):
    """
    TRI PAR FUSION SUR TABLEAU 2D

    Principe :
    Appliquer le tri fusion sur un tableau 2D
    en utilisant la méthode :
    2D → 1D → TRI → 2D

    Étapes :
    1. Transformer le tableau 2D en liste 1D
    2. Appliquer le tri par fusion
    3. Reconstruire le tableau 2D

    Exemple :

    Tableau initial :
    [
      [64, 25, 12],
      [22, 11, 90],
      [33, 1, 45]
    ]

    Liste :
    [64, 25, 12, 22, 11, 90, 33, 1, 45]

    Après tri :
    [1, 11, 12, 22, 25, 33, 45, 64, 90]

    Résultat final :
    [
      [1, 11, 12],
      [22, 25, 33],
      [45, 64, 90]
    ]
    """

    # Étape 1 : transformation 2D → 1D
    liste = [element for ligne in tab for element in ligne]

    # Étape 2 : tri fusion
    liste_triee = tri_fusion(liste)

    # Étape 3 : reconstruction 2D
    index = 0
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            tab[i][j] = liste_triee[index]
            index += 1

    return tab

# =========================
# RECHERCHE LINEAIRE MULTIPLE
# =========================
def recherche_lineaire_multiple(tab, valeur):
    """
    RECHERCHE LINEAIRE MULTIPLE

    Principe :
    La recherche linéaire consiste à parcourir tous les éléments
    du tableau un par un jusqu'à trouver la valeur recherchée.

    Avec un tableau 2D :
    On parcourt chaque ligne puis chaque colonne.

    Exemple :

    Tableau :
    [
      [2, 5],
      [2, 7]
    ]

    On cherche la valeur 2 :

    Étapes :
    - (0,0) → 2 trouvé → on ajoute (0,0)
    - (0,1) → 5 ≠ 2
    - (1,0) → 2 trouvé → on ajoute (1,0)
    - (1,1) → 7 ≠ 2

    Résultat :
    [(0,0), (1,0)]
    """

    positions = []

    # Parcours du tableau 2D
    for i in range(len(tab)):
        for j in range(len(tab[i])):

            if tab[i][j] == valeur:
                positions.append((i, j))

    # Si aucune occurrence, retourne une liste vide
    return positions


# =========================
# RECHERCHE BINAIRE
# =========================
def recherche_binaire(tab, valeur):
    """
    RECHERCHE BINAIRE

    ⚠️ IMPORTANT :
    Le tableau doit être TRIÉ avant d'utiliser cet algorithme.

    Principe :
    La recherche binaire consiste à diviser la liste en deux
    à chaque étape pour trouver plus rapidement la valeur.

    Avec un tableau 2D :
    - On transforme le tableau 2D en liste 1D
    - On applique la recherche binaire
    - On retrouve la position dans le tableau 2D

    Exemple :

    Tableau 2D trié :
    [
      [1, 3],
      [5, 8]
    ]

    Liste obtenue :
    [1, 3, 5, 8]

    On cherche 5 :

    Étapes :
    - milieu = 3 → 3 < 5 → on cherche à droite
    - milieu = 5 → trouvé

    Résultat :
    position = (1, 0)
    """

    # Transformation du tableau 2D en liste 1D
    liste = [element for ligne in tab for element in ligne]

    gauche = 0
    droite = len(liste) - 1

    while gauche <= droite:
        milieu = (gauche + droite) // 2

        if liste[milieu] == valeur:

            # Rechercher la position dans le tableau 2D
            index = 0
            for i in range(len(tab)):
                for j in range(len(tab[i])):
                    if index == milieu:
                        return (i, j)
                    index += 1

        elif liste[milieu] < valeur:
            gauche = milieu + 1
        else:
            droite = milieu - 1

    return None


# =========================
# RECHERCHE PAR DICHOTOMIE
# =========================

def recherche_dichotomie_recursive(liste, valeur, gauche, droite):
    """
    Fonction récursive utilisée pour la dichotomie

    Principe :
    On divise la liste en deux parties à chaque appel récursif.

    Exemple :
    liste = [1, 3, 5, 8]
    """

    # Cas où la valeur n'est pas trouvée
    if gauche > droite:
        return -1

    milieu = (gauche + droite) // 2

    if liste[milieu] == valeur:
        return milieu

    elif liste[milieu] < valeur:
        return recherche_dichotomie_recursive(liste, valeur, milieu + 1, droite)

    else:
        return recherche_dichotomie_recursive(liste, valeur, gauche, milieu - 1)


def recherche_dichotomie(tab, valeur):
    """
    RECHERCHE PAR DICHOTOMIE

    ⚠️ IMPORTANT :
    Le tableau doit être TRIÉ avant l'utilisation.

    Principe :
    La dichotomie est une version récursive de la recherche binaire.

    Avec un tableau 2D :
    - Transformation en liste
    - Application de la recherche récursive
    - Conversion de l'index en position 2D

    Exemple :

    Tableau :
    [
      [1, 3],
      [5, 8]
    ]

    Liste :
    [1, 3, 5, 8]

    Recherche de 8 → position (1,1)
    """

    # Transformation en liste
    liste = [element for ligne in tab for element in ligne]

    index = recherche_dichotomie_recursive(liste, valeur, 0, len(liste) - 1)

    if index == -1:
        return None

    # Conversion index → position 2D
    compteur = 0
    for i in range(len(tab)):
        for j in range(len(tab[i])):
            if compteur == index:
                return (i, j)
            compteur += 1

    return None