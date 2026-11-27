from jpeg_progressif.chart import plot_erreur_threshold, plot_vector, plot_histogramme
from jpeg_progressif.tableaus import TABLEAU_TEST_256
from jpeg_progressif.utils import (full_decomp_comp, func_erreur_threshold, calculer_histogramme, 
                    change_2d_to_1d, test_full_decomp_comp, decomposition_complete)
import matplotlib.pyplot as plt


def main():

    THRESHOLD = 1
    N_BINS = 20

    image_flat = change_2d_to_1d("images/image_building.jpeg").astype(float)
    tableau_remade = full_decomp_comp(tableau=image_flat, threshold= THRESHOLD)
    plot_vector(image_flat, tableau_remade)
    #print(image_flat)
    #print(tableau_remade)

    values_error = func_erreur_threshold(tableau_in=image_flat, max_threshold=10, num_samples=20)
    plot_erreur_threshold(values_error)

    tableau_decomp = decomposition_complete(tableau=image_flat, threshold=THRESHOLD)
    counts, edges = calculer_histogramme(tableau_details=tableau_decomp, n_bins=N_BINS)
    plot_histogramme(counts, edges)



    plt.show()


if __name__ == "__main__":
    main()
