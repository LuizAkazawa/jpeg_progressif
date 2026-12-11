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
SEUIL = 0


def main():
    points = open_file("figures/crocodile512.d")
    #dessiner_polygone(points, title="Original")

    decomp = decomposition_complete(points, nb_points=NB_POINTS)
    decomp = appliquer_seuil(decomp, SEUIL, NB_POINTS)
    dessiner_polygone(decomp, nb_points=NB_POINTS, title=f"Decomposed ({NB_POINTS} points)")

    points_changed_decomp = change_points(decomp)
    dessiner_polygone(points_changed_decomp, nb_points=NB_POINTS, title=f"Decomposed + points moved ({NB_POINTS} points)")

    recomp = composition_complete(decomp, size_tableau=NB_POINTS)
    dessiner_polygone(recomp, title="Reconstructed")

    recomp_changed = composition_complete(points_changed_decomp, size_tableau=NB_POINTS)
    dessiner_polygone(recomp_changed, title="Reconstructed + points changed")

    print("Identical: ", np.allclose(points, recomp))
    print("Erreur RMSE (Original vs Recomp): ", calculer_erreur_rmse(points, recomp))

    erreur_values = func_erreur_threshold(points, SEUIL, 20, NB_POINTS)


    #plot_erreur_threshold(erreur_values)
    plt.show()

if __name__ == "__main__":
    main()