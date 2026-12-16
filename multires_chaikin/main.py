import numpy as np
import matplotlib.pyplot as plt

from dessinPolygone import dessiner_polygone
from utils import ( open_file,
                    decomposition_complete,
                    composition_complete, 
                    appliquer_seuil, 
                    calculer_erreur_rmse, 
                    func_erreur_threshold, 
                    change_points)

from chart import plot_erreur_threshold

NB_POINTS = 64
SEUIL = 0.05
MAX_SEUIL = 0.4


def main():
    points = open_file("figures/sh512.d")
    dessiner_polygone(points, title="Original")

    # Decomposition without thresholding (preserves all details)
    decomp = decomposition_complete(points, nb_points=NB_POINTS)
    dessiner_polygone(decomp, nb_points=NB_POINTS, title=f"Decomposed ({NB_POINTS} points)")

    # Exact reconstruction check (no threshold)
    recomp_exact = composition_complete(decomp, size_tableau=NB_POINTS)
    print("Identical (no threshold): ", np.allclose(points, recomp_exact))
    print("Erreur RMSE (Original vs Exact Recomp): ", calculer_erreur_rmse(points, recomp_exact))

    # Compression with threshold (kept separate from decomp)
    decomp_seuil = appliquer_seuil(decomp, SEUIL, NB_POINTS)
    recomp_seuil = composition_complete(decomp_seuil, size_tableau=NB_POINTS)
    dessiner_polygone(recomp_seuil, title=f"Reconstructed (seuil = {SEUIL})")
    print(f"Erreur RMSE (Original vs Compressed, seuil={SEUIL}): ", calculer_erreur_rmse(points, recomp_seuil))

    # Low-resolution vertex deformation using full-detail decomp
    points_changed_decomp = change_points(decomp)
    dessiner_polygone(points_changed_decomp, nb_points=NB_POINTS, title=f"Decomposed + points moved ({NB_POINTS} points)")

    recomp_changed = composition_complete(points_changed_decomp, size_tableau=NB_POINTS)
    dessiner_polygone(recomp_changed, title="Reconstructed + points changed")

    erreur_values = func_erreur_threshold(points, MAX_SEUIL, 20, NB_POINTS)
    plot_erreur_threshold(erreur_values, title=f"RMSE vs Threshold (nb_points={NB_POINTS})")
    plt.show()

if __name__ == "__main__":
    main()