from math import isqrt

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize



def plot_vector(values, reconstructed_values):
    values = np.asarray(values)
    reconstructed_values = np.asarray(reconstructed_values)

    rows = isqrt(values.size)
    while values.size % rows:
        rows -= 1

    original_grid = values.reshape(rows, -1)
    reconstructed_grid = reconstructed_values.reshape(original_grid.shape)
    vmin = min(original_grid.min(), reconstructed_grid.min())
    vmax = max(original_grid.max(), reconstructed_grid.max())
    norm = Normalize(vmin=vmin, vmax=vmax)

    fig, axes = plt.subplots(1, 2, figsize=(10, 5), constrained_layout=True)
    for ax, grid, title in zip(
        axes, (original_grid, reconstructed_grid), ("Original", "Reconstructed")
    ):
        image = ax.imshow(grid, cmap="gray", interpolation="nearest", norm=norm)
        ax.set_title(f"{title} ({grid.shape[0]} × {grid.shape[1]})")

    fig.colorbar(image, ax=axes, label="Value")
    #plt.show()


def plot_erreur_threshold(values):
    errors, thresholds = zip(*values)

    _, ax = plt.subplots()
    ax.plot(thresholds, errors, marker="o")
    ax.set(xlabel="Threshold", ylabel="RMSE")
    ax.grid(alpha=0.3)
    #plt.show()


def plot_histogramme(counts, edges):
    _, ax = plt.subplots()
    ax.bar(edges[:-1], counts, width=np.diff(edges), align="edge", edgecolor="black")
    ax.set(xlabel="Detail coefficient", ylabel="Count")
    #plt.show()
