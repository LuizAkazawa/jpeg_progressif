from matplotlib import pyplot as plt
from matplotlib.patches import Polygon
import numpy as np

def dessiner_polygone(points, nb_points=None, title=None, axis_limits=None):
    pts = np.asarray(points)
    if nb_points is not None:
        pts = pts[:nb_points, :]

    fig = plt.figure()
    ax = fig.add_subplot(1, 1, 1)
    ax.add_patch(Polygon(pts, fill=False, closed=True))

    if axis_limits is not None:
        plt.axis(axis_limits)
    else:
        ax.set_aspect("equal", adjustable="datalim")
        ax.autoscale_view()
        ax.margins(0.1)

    if title is not None:
        ax.set_title(title)

    #plt.show()
