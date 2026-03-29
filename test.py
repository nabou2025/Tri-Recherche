import tri_recherche_2d as tr

# =========================
# PROGRAMME PRINCIPAL
# =========================

def test():
    # Génération d'un tableau 2D aléatoire
    tableau = tr.generer_tableau(3, 3)

    print("=== TABLEAU INITIAL ===")
    tr.afficher_tableau(tableau)

    # =========================
    # TEST DES TRIS
    # =========================

    print("\n=== TRI PAR INSERTION ===")
    tab_insertion = tr.tri_insertion_tableau([ligne[:] for ligne in tableau])
    tr.afficher_tableau(tab_insertion)

    print("\n=== TRI PAR SÉLECTION ===")
    tab_selection = tr.tri_selection_tableau([ligne[:] for ligne in tableau])
    tr.afficher_tableau(tab_selection)

    print("\n=== TRI À BULLE ===")
    tab_bulle = tr.tri_bulle_tableau([ligne[:] for ligne in tableau])
    tr.afficher_tableau(tab_bulle)

    print("\n=== TRI RAPIDE ===")
    tab_rapide = tr.tri_rapide_tableau([ligne[:] for ligne in tableau])
    tr.afficher_tableau(tab_rapide)

    print("\n=== TRI PAR FUSION ===")
    tab_fusion = tr.trier_tableau_fusion([ligne[:] for ligne in tableau])
    tr.afficher_tableau(tab_fusion)

    # =========================
    # TEST DES RECHERCHES
    # =========================

    valeur = int(input("\nEntrez une valeur à rechercher : "))

    print("\n=== RECHERCHE LINÉAIRE ===")
    positions = tr.recherche_lineaire_multiple(tableau, valeur)
    print("Positions trouvées :", positions)

    print("\n=== RECHERCHE BINAIRE ===")
    # ⚠️ On utilise un tableau trié pour la recherche binaire
    resultat_binaire = tr.recherche_binaire(tab_fusion, valeur)
    print("Position :", resultat_binaire)

    print("\n=== RECHERCHE PAR DICHOTOMIE ===")
    resultat_dicho = tr.recherche_dichotomie(tab_fusion, valeur)
    print("Position :", resultat_dicho)


# Lancer le programme
if __name__ == "__main__":  
    test()