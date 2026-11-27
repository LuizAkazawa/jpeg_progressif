import numpy as np
from PIL import Image


TABLEAU_TEST_256 = [
    -2.0, 4.0, 4.0, -5.0, 9.0, -5.0, -7.0, -8.0,
    7.0, -3.0, -9.0, -6.0, 4.0, 0.0, -1.0, -5.0,
    3.0, 9.0, 7.0, -9.0, 6.0, 4.0, 0.0, 1.0,
    6.0, -6.0, 9.0, 7.0, 1.0, 5.0, -8.0, -5.0,
    -5.0, -3.0, 5.0, -2.0, -5.0, 7.0, -6.0, -2.0,
    2.0, 9.0, 3.0, -8.0, -8.0, 1.0, -4.0, -3.0,
    9.0, 4.0, 1.0, 6.0, 9.0, 9.0, 6.0, 6.0,
    7.0, -2.0, -3.0, -8.0, -6.0, 7.0, 0.0, 1.0,
    -9.0, -1.0, -6.0, -1.0, 0.0, -4.0, 4.0, -1.0,
    6.0, -5.0, 7.0, 8.0, 1.0, -9.0, 5.0, 1.0,
    -4.0, -8.0, 4.0, 4.0, -2.0, -8.0, 0.0, 8.0,
    9.0, -6.0, 0.0, 3.0, 6.0, 2.0, -1.0, -4.0,
    2.0, -2.0, -2.0, 0.0, 4.0, -7.0, -7.0, -1.0,
    -8.0, -8.0, -2.0, -8.0, -5.0, 5.0, 0.0, -7.0,
    6.0, 2.0, -9.0, 8.0, 1.0, 3.0, 9.0, 0.0,
    -7.0, -9.0, 6.0, 4.0, -4.0, 0.0, -6.0, -1.0,
    7.0, -3.0, -5.0, 4.0, 4.0, -4.0, 0.0, 4.0,
    -3.0, -4.0, 7.0, -7.0, -6.0, -8.0, -8.0, -2.0,
    6.0, -2.0, 4.0, 8.0, -8.0, 1.0, 5.0, -8.0,
    8.0, -3.0, 8.0, -7.0, 1.0, 5.0, -4.0, -8.0,
    3.0, 7.0, 1.0, 4.0, 5.0, -4.0, -8.0, 1.0,
    -3.0, 1.0, -5.0, 3.0, -1.0, -2.0, 7.0, 3.0,
    -6.0, -6.0, 6.0, -2.0, 7.0, -6.0, -8.0, -1.0,
    3.0, 0.0, -5.0, 3.0, 4.0, 7.0, -8.0, -4.0,
    5.0, 4.0, -1.0, -5.0, 9.0, -7.0, -8.0, -8.0,
    7.0, -4.0, 8.0, -5.0, 4.0, 2.0, -5.0, 7.0,
    8.0, 7.0, 9.0, 0.0, -7.0, 6.0, -8.0, 5.0,
    1.0, -6.0, 1.0, -9.0, 1.0, 2.0, 2.0, -7.0,
    2.0, -4.0, 9.0, 7.0, -3.0, 8.0, 1.0, -4.0,
    3.0, 4.0, 1.0, 2.0, 8.0, -9.0, -9.0, 8.0,
    -4.0, -4.0, 1.0, 4.0, -2.0, -9.0, -9.0, 0.0,
    2.0, -4.0, 2.0, 3.0, -6.0, -7.0, -1.0, -2.0,
]

def decomposition_step(tableau: list, threshold: float, size_tableau=None):
    next_tableau = tableau.copy()

    if size_tableau is None:
        size_tableau = len(tableau)

    step = 0

    for i in range(0, size_tableau // 2):
        new_value = (tableau[step] + tableau[step + 1]) / 2

        new_detail = (tableau[step] - tableau[step + 1]) / 2
        if abs(new_detail) <= threshold:
            new_detail = 0

        next_tableau[i] = new_value
        next_tableau[i + size_tableau // 2] = new_detail
        step += 2

    return next_tableau


def decomposition_complete(tableau: list, threshold: float):
    next_tableau = tableau.copy()

    size_tableau = len(tableau)
    n_iter = int(np.log2(size_tableau))

    for _ in range(n_iter):
        next_tableau = decomposition_step(next_tableau, threshold, size_tableau)
        size_tableau = size_tableau // 2
    return next_tableau


def composition_step(tableau: list, size_tableau=None):
    next_tableau = tableau.copy()

    if size_tableau is None:
        size_tableau = len(tableau)

    step = 0

    for i in range(0, size_tableau // 2):
        next_tableau[step] = tableau[i] + tableau[i + size_tableau // 2]
        next_tableau[step + 1] = tableau[i] - tableau[i + size_tableau // 2]
        step += 2

    return next_tableau


def composition_complete(tableau: list):
    next_tableau = tableau.copy()
    n_iter = int(np.log2(len(tableau)))

    size_tableau = 2

    for _ in range(n_iter):
        next_tableau = composition_step(next_tableau, size_tableau)
        size_tableau = size_tableau * 2
    return next_tableau


def calculer_erreur_rmse(tableau_in: list, tableau_out: list):
    size_tableau = len(tableau_in)
    total_sum = 0

    for i in range(size_tableau):
        total_sum += (tableau_in[i] - tableau_out[i]) ** 2

    return np.sqrt(total_sum / size_tableau)


def func_erreur_threshold(tableau_in: list, max_threshold: float, num_samples: int):
    step_threshold = max_threshold / num_samples
    threshold = 0

    values_erreur_threshold = []

    for _ in range(num_samples):
        tableau_out = full_decomp_comp(tableau_in, threshold)
        erreur = calculer_erreur_rmse(tableau_in, tableau_out)
        values_erreur_threshold.append((erreur, threshold))

        threshold += step_threshold

    return values_erreur_threshold


def change_2d_to_1d (image_path):
    image = Image.open(image_path)
    data = np.asarray(image)
    #print(data.flatten('C'))
    return data.flatten('C')

def calculer_histogramme(tableau_details: list, n_bins: int):
    details = np.abs(tableau_details[1:])
    counts, edges = np.histogram(details, bins=n_bins)
    return counts, edges


def full_decomp_comp(tableau: list, threshold: float):
    next_tableau = decomposition_complete(tableau, threshold)
    next_tableau = composition_complete(next_tableau)
    return next_tableau


def test_decomp_comp(tableau: list):
    next_tableau = decomposition_step(tableau, 0)
    next_tableau = composition_step(next_tableau)
    return np.allclose(next_tableau, tableau, rtol=1e-05, atol=1e-08)


def test_full_decomp_comp(tableau: list):
    next_tableau = decomposition_complete(tableau, 0)
    next_tableau = composition_complete(next_tableau)
    return np.allclose(next_tableau, tableau, rtol=1e-05, atol=1e-08)


#print(test_full_decomp_comp(TABLEAU_TEST_256, 0))