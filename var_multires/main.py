from chart import plot_erreur_threshold, plot_vector, plot_histogramme
from utils import (
    appliquer_seuil,
    calculer_erreur_rmse,
    calculer_histogramme,
    change_2d_to_1d,
    composition_complete,
    decomposition_complete,
    func_erreur_threshold,
    test_decomp_comp,
    test_full_decomp_comp,
)
import matplotlib.pyplot as plt


def executer_experience(nom, tableau, threshold, max_threshold, n_bins):
    # Etapes 3 & 5 : decomposition complete puis seuillage des coefficients de detail
    tableau_decomp = decomposition_complete(tableau=tableau)
    tableau_seuil = appliquer_seuil(tableau_decompose=tableau_decomp, seuil=threshold)

    # Etape 6 : reconstruction avec les nouveaux coefficients et calcul de l'erreur (RMSE)
    tableau_remade = composition_complete(tableau=tableau_seuil)
    erreur = calculer_erreur_rmse(tableau_in=tableau, tableau_out=tableau_remade)
    print(f"[{nom}] seuil = {threshold} -> RMSE = {erreur:.4f}")

    # Etape 6 bis : dessiner sur le meme schema T (original) et S (reconstruit)
    plot_vector(tableau, tableau_remade, title=f"{nom} (seuil = {threshold}, RMSE = {erreur:.2f})")

    # Etape 7 : dessiner la fonction erreur en fonction du seuil
    values_error = func_erreur_threshold(tableau_in=tableau, max_threshold=max_threshold, num_samples=20)
    plot_erreur_threshold(values_error, title=f"Erreur RMSE / Seuil - {nom}")

    # Etape 8 : dessiner l'histogramme des valeurs absolues des coefficients de detail
    counts, edges = calculer_histogramme(tableau_details=tableau_seuil, n_bins=n_bins)
    plot_histogramme(counts, edges, title=f"Histogramme des details - {nom} (seuil = {threshold})")


def main():
    THRESHOLD = 5
    MAX_THRESHOLD = THRESHOLD
    N_BINS = 20
    IMAGE_BUILDING_PATH = "images/image_building.jpeg"
    IMAGE_SEAGULL_PATH = "images/seagull.jpg"

    image_building_flat = change_2d_to_1d(IMAGE_BUILDING_PATH).astype(float)
    image_seagull_flat = change_2d_to_1d(IMAGE_SEAGULL_PATH).astype(float)

    # Etapes 1 & 2 : verifier qu'une etape de decomposition puis reconstruction redonne l'entree
    print("Test etapes 1-2 (image_building) :", test_decomp_comp(image_building_flat))
    print("Test etapes 1-2 (seagull) :", test_decomp_comp(image_seagull_flat))

    # Etapes 3 & 4 : verifier que toutes les etapes de decomposition puis reconstruction redonnent l'entree
    print("Test etapes 3-4 (image_building) :", test_full_decomp_comp(image_building_flat))
    print("Test etapes 3-4 (seagull) :", test_full_decomp_comp(image_seagull_flat))

    # Etape 9 : choix des donnees en entree pour illustrer les proprietes de l'algorithme
    donnees_entree = [
        ("image_building", image_building_flat, THRESHOLD, MAX_THRESHOLD),
        ("seagull", image_seagull_flat, THRESHOLD, MAX_THRESHOLD),
    ]

    for nom, tableau, seuil, max_seuil in donnees_entree:
        executer_experience(nom, tableau, seuil, max_seuil, N_BINS)

    plt.show()


if __name__ == "__main__":
    main()
