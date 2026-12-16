import numpy as np

def open_file(figure_path):
    points = np.loadtxt(figure_path)
    return points

def decomposition_step(points : list, size_tableau=None):
    new_points = points.copy()

    if size_tableau is None:
        size_tableau = len(points)

    for i in range(size_tableau//2):
        x_x = (1/4) * (-points[(2*i - 2) % size_tableau][0] + 3*points[(2*i - 1) % size_tableau][0] + 3*points[(2*i)% size_tableau][0] - points[(2*i + 1) % size_tableau][0])
        x_y = (1/4) * (-points[(2*i - 2) % size_tableau][1] + 3*points[(2*i - 1) % size_tableau][1] + 3*points[(2*i)% size_tableau][1] - points[(2*i + 1) % size_tableau][1])

        y_x = (1/4) * (points[(2*i - 2) % size_tableau][0] - 3*points[(2*i - 1) % size_tableau][0] + 3*points[(2*i) % size_tableau][0] - points[(2*i + 1) % size_tableau][0])
        y_y = (1/4) * (points[(2*i - 2) % size_tableau][1] - 3*points[(2*i - 1) % size_tableau][1] + 3*points[(2*i)% size_tableau][1] - points[(2*i + 1) % size_tableau][1])

        new_points[i] = [x_x, x_y]
        new_points[(size_tableau // 2) + i] = [y_x, y_y]

    return new_points

def decomposition_complete(points : list, nb_points : int = 4):
    if nb_points < 4:
        nb_points = 4
    new_points = points.copy()

    size_tableau = len(points)

    while size_tableau > nb_points:
        new_points = decomposition_step(new_points, size_tableau)
        size_tableau = size_tableau // 2

    return new_points

def composition_step(points : list, size_tableau=None):
    new_points = points.copy()

    if size_tableau is None:
        size_tableau = len(points) // 2

    for i in range(size_tableau):
        x_x0 = (3/4) * (points[i][0] + points[size_tableau + i][0]) + (1/4) * (points[(i + 1) % size_tableau][0] - points[size_tableau + (i + 1) % size_tableau][0])
        x_y0 = (3/4) * (points[i][1] + points[size_tableau + i][1]) + (1/4) * (points[(i + 1) % size_tableau][1] - points[size_tableau + (i + 1) % size_tableau][1])

        x_x1 = (1/4) * (points[i][0] + points[size_tableau + i][0]) + (3/4) * (points[(i + 1) % size_tableau][0] - points[size_tableau + (i + 1) % size_tableau][0])
        x_y1 = (1/4) * (points[i][1] + points[size_tableau + i][1]) + (3/4) * (points[(i + 1) % size_tableau][1] - points[size_tableau + (i + 1) % size_tableau][1])

        new_points[2 * i] = [x_x0, x_y0]
        new_points[2 * i + 1] = [x_x1, x_y1]

    return new_points


def composition_complete(points: list, size_tableau=4):
    if size_tableau < 4:
        size_tableau = 4
    new_points = points.copy()

    while size_tableau < len(points):
        new_points = composition_step(new_points, size_tableau)
        size_tableau = size_tableau * 2
    return new_points


def appliquer_seuil(points_decompose: list, seuil: float, nb_points : int = 4):
    new_points = points_decompose.copy()

    for i in range(nb_points, len(new_points)):
        if np.linalg.norm(new_points[i]) <= seuil: #norm < threshold
            new_points[i] = [0, 0]

    return new_points


def calculer_erreur_rmse(points_in: list, points_out: list):
    size_tableau = len(points_in)
    total_sum = 0

    for i in range(size_tableau):
        new_x = points_out[i][0] - points_in[i][0]
        new_y = points_out[i][1] - points_in[i][1]
        total_sum += (np.linalg.norm([new_x, new_y]))**2

    return np.sqrt(total_sum / size_tableau)


def func_erreur_threshold(points_in: list, max_threshold: float, num_samples: int = 20, nb_points : int = 4):
    points_decomp = decomposition_complete(points_in, nb_points)
    values_erreur_threshold = []

    for threshold in np.linspace(0, max_threshold, num_samples):
        points_seuil = appliquer_seuil(points_decomp, threshold, nb_points)
        point_out = composition_complete(points_seuil, nb_points)
        erreur = calculer_erreur_rmse(points_in, point_out)
        values_erreur_threshold.append((erreur, threshold))

    return values_erreur_threshold

def change_points(points_decomp : list): #low res
    points = points_decomp.copy()
    points[0][0] -= 3
    points[0][1] -= 0

    points[1][0] -= 2
    points[1][1] -= 0

    points[2][0] -= 2
    points[2][1] -= 1

    return points



def calculer_histogramme(tableau_details: list, n_bins: int, nb_points: int = 4):
    details = np.linalg.norm(tableau_details[nb_points:], axis=1)
    counts, edges = np.histogram(details, bins=n_bins)
    return counts, edges


def full_decomp_comp(tableau: list, threshold: float, nb_points: int = 4):
    next_tableau = decomposition_complete(tableau, nb_points)
    next_tableau = appliquer_seuil(next_tableau, threshold, nb_points)
    next_tableau = composition_complete(next_tableau, nb_points)
    return next_tableau


def test_decomp_comp(tableau: list):
    next_tableau = decomposition_step(tableau)
    next_tableau = composition_step(next_tableau)
    return np.allclose(next_tableau, tableau, rtol=1e-05, atol=1e-08)


def test_full_decomp_comp(tableau: list, nb_points: int = 4):
    next_tableau = decomposition_complete(tableau, nb_points)
    next_tableau = composition_complete(next_tableau, nb_points)
    return np.allclose(next_tableau, tableau, rtol=1e-05, atol=1e-08)