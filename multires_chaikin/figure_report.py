import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

from utils import (
    open_file,
    decomposition_complete,
    composition_complete,
    appliquer_seuil,
    calculer_erreur_rmse,
    func_erreur_threshold,
    change_points,
)

# --- Parameters ---
FIGURE_PATH = "figures/crocodile512.d"  # e.g. "figures/sh512.d", "figures/herisson512.d"
NB_POINTS_TOTAL = 4
NB_POINTS_DEFORM = 16
LEVELS = [512, 128, 32, 16, 8, 4]
SEUILS = [0.0, 0.01, 0.05, 0.2, 0.5, 1.0]
MAX_SEUIL = 2.0
SAVE_IMAGES = False
OUTPUT_DIR = "results"


def draw_polygon_on_ax(ax, points, color="C0", linewidth=1.3, linestyle="-", alpha=1.0):
    pts = np.asarray(points)
    ax.add_patch(
        Polygon(pts, fill=False, closed=True, edgecolor=color, linewidth=linewidth, linestyle=linestyle, alpha=alpha)
    )
    ax.set_aspect("equal", adjustable="datalim")
    ax.autoscale_view()
    ax.margins(0.1)


def plot_decomp_recomp(name, points, nb_points):
    decomp = decomposition_complete(points, nb_points=nb_points)
    recomp = composition_complete(decomp, size_tableau=nb_points)
    rmse = calculer_erreur_rmse(points, recomp)
    identical = np.allclose(points, recomp)

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))

    draw_polygon_on_ax(axes[0], points, color="C0")
    axes[0].set_title(f"{name} - Original ({len(points)} pts)")

    draw_polygon_on_ax(axes[1], decomp[:nb_points], color="C1")
    axes[1].scatter(decomp[:nb_points, 0], decomp[:nb_points, 1], color="C1", s=25, zorder=3)
    axes[1].set_title(f"Décomposition totale ({nb_points} pts)")

    draw_polygon_on_ax(axes[2], recomp, color="C2")
    axes[2].set_title(f"Reconstruction totale\nallclose={identical}, RMSE={rmse:.2e}")

    for ax in axes:
        ax.grid(alpha=0.25)

    fig.tight_layout()
    return fig


def plot_multires_levels(name, points, levels):
    cols = 3
    rows = int(np.ceil(len(levels) / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(13, 4 * rows))

    for ax, nb in zip(axes.flat, levels):
        coarse = points if nb == len(points) else decomposition_complete(points, nb_points=nb)[:nb]
        draw_polygon_on_ax(ax, coarse, color="C0")
        if nb <= 32:
            ax.scatter(coarse[:, 0], coarse[:, 1], color="C3", s=16, zorder=3)
        ax.set_title(f"{nb} points")
        ax.grid(alpha=0.25)

    fig.suptitle(f"{name} - Niveaux de décomposition de Chaikin", fontsize=13)
    fig.tight_layout()
    return fig


def plot_compression_grid(name, points, nb_points, seuils):
    decomp = decomposition_complete(points, nb_points=nb_points)
    total_details = len(points) - nb_points

    cols = 3
    rows = int(np.ceil(len(seuils) / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(13, 4 * rows))

    for ax, eps in zip(axes.flat, seuils):
        decomp_seuil = appliquer_seuil(decomp, eps, nb_points=nb_points)
        zeroed = int(np.sum(np.all(decomp_seuil[nb_points:] == 0, axis=1)))
        pct = 100.0 * zeroed / total_details

        recomp = composition_complete(decomp_seuil, size_tableau=nb_points)
        rmse = calculer_erreur_rmse(points, recomp)

        draw_polygon_on_ax(ax, points, color="gray", linewidth=0.9, linestyle="--", alpha=0.45)
        draw_polygon_on_ax(ax, recomp, color="C0", linewidth=1.4)
        ax.set_title(f"ε = {eps} | {pct:.1f}% annulés\nRMSE = {rmse:.4f}")
        ax.grid(alpha=0.25)

    fig.suptitle(f"{name} - Compression par seuillage (décomposition totale)", fontsize=13)
    fig.tight_layout()
    return fig


def plot_low_res_deformation(name, points, nb_points_deform):
    decomp = decomposition_complete(points, nb_points=nb_points_deform)
    decomp_changed = change_points(decomp)
    recomp_changed = composition_complete(decomp_changed, size_tableau=nb_points_deform)

    coarse_orig = decomp[:nb_points_deform]
    coarse_mod = decomp_changed[:nb_points_deform]
    moved_mask = ~np.all(np.isclose(coarse_orig, coarse_mod), axis=1)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    # Left: Reference curve + low-res vertices
    draw_polygon_on_ax(axes[0], points, color="C0")
    axes[0].scatter(coarse_orig[~moved_mask, 0], coarse_orig[~moved_mask, 1], color="C0", s=20, zorder=3, label="Sommets basse rés.")
    axes[0].scatter(coarse_orig[moved_mask, 0], coarse_orig[moved_mask, 1], color="C3", s=35, zorder=4, label="Sommets déplacés")
    axes[0].set_title(f"Référence ({nb_points_deform} sommets basse rés.)")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)

    # Right: Deformed reconstruction + moved low-res vertices
    draw_polygon_on_ax(axes[1], points, color="gray", linewidth=0.9, linestyle="--", alpha=0.45)
    draw_polygon_on_ax(axes[1], recomp_changed, color="C0")
    axes[1].scatter(coarse_mod[~moved_mask, 0], coarse_mod[~moved_mask, 1], color="C0", s=20, zorder=3)
    axes[1].scatter(coarse_mod[moved_mask, 0], coarse_mod[moved_mask, 1], color="C3", s=35, zorder=4, label="Sommets déplacés")
    axes[1].set_title("Reconstruction après déformation basse rés.")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.25)

    # Share identical axis limits on both panels
    xlim = (min(axes[0].get_xlim()[0], axes[1].get_xlim()[0]), max(axes[0].get_xlim()[1], axes[1].get_xlim()[1]))
    ylim = (min(axes[0].get_ylim()[0], axes[1].get_ylim()[0]), max(axes[0].get_ylim()[1], axes[1].get_ylim()[1]))
    for ax in axes:
        ax.set_aspect("equal", adjustable="box")
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)

    fig.suptitle(f"{name} - Déformation à basse résolution ({nb_points_deform} pts)", fontsize=13)
    fig.tight_layout()
    return fig


def plot_rmse_curve(name, points, max_seuil, nb_points):
    values = func_erreur_threshold(points, max_threshold=max_seuil, num_samples=40, nb_points=nb_points)
    errors, thresholds = zip(*values)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(thresholds, errors, marker="o", markersize=4, linewidth=1.5)
    ax.set_xlabel("Seuil ε")
    ax.set_ylabel("Erreur RMSE")
    ax.set_title(f"{name} - Erreur RMSE en fonction du seuil ε")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def main():
    points = open_file(FIGURE_PATH)
    name = os.path.splitext(os.path.basename(FIGURE_PATH))[0]

    fig1 = plot_decomp_recomp(name, points, NB_POINTS_TOTAL)
    fig2 = plot_multires_levels(name, points, LEVELS)
    fig3 = plot_compression_grid(name, points, NB_POINTS_TOTAL, SEUILS)
    fig4 = plot_low_res_deformation(name, points, NB_POINTS_DEFORM)
    fig5 = plot_rmse_curve(name, points, MAX_SEUIL, NB_POINTS_TOTAL)

    if SAVE_IMAGES:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        fig1.savefig(os.path.join(OUTPUT_DIR, f"{name}_decomp_recomp.png"), dpi=150)
        fig2.savefig(os.path.join(OUTPUT_DIR, f"{name}_niveaux.png"), dpi=150)
        fig3.savefig(os.path.join(OUTPUT_DIR, f"{name}_compression_seuils.png"), dpi=150)
        fig4.savefig(os.path.join(OUTPUT_DIR, f"{name}_deformation.png"), dpi=150)
        fig5.savefig(os.path.join(OUTPUT_DIR, f"{name}_erreur_vs_seuil.png"), dpi=150)

    plt.show()


if __name__ == "__main__":
    main()
