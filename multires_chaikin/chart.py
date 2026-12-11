from math import isqrt

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize

def plot_erreur_threshold(values, title=None):
    errors, thresholds = zip(*values)

    _, ax = plt.subplots()
    ax.plot(thresholds, errors, marker="o")
    ax.set(xlabel="Threshold", ylabel="RMSE")
    if title is not None:
        ax.set_title(title)
    ax.grid(alpha=0.3)
    #plt.show()


def plot_histogramme(counts, edges, title=None):
    _, ax = plt.subplots()
    ax.bar(edges[:-1], counts, width=np.diff(edges), align="edge", edgecolor="black")
    ax.set(xlabel="Detail coefficient", ylabel="Count")
    if title is not None:
        ax.set_title(title)
    #plt.show()
