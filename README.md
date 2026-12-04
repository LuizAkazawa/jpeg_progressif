## Membres du groupe :
- **Chaima Bouti**
- **Mame Khady Mbacke LEYE**
- **Luiz Eduardo Akazawa Nora**

# Visualisation Multirésolution — JPEG Progressif

Projet universitaire de Visualisation de Données réalisé dans le cadre du TD de visualisation multirésolution : décomposition et reconstruction progressive d'images (ondelettes de Haar 1D) par seuillage des coefficients de détail, évaluation de l'erreur (RMSE) et analyse de l'histogramme des détails.

---

## Correspondance avec les étapes du TD

| Étape | Consigne du TD | Implémentation |
| :---: |---|---|
| **1** | Une étape de décomposition | `decomposition_step` (`utils.py`) |
| **2** | Une étape de reconstruction + vérification `1 → 2` | `composition_step`, `test_decomp_comp` (`utils.py`, appelé dans `main.py`) |
| **3** | Toutes les étapes de décomposition | `decomposition_complete` (`utils.py`) |
| **4** | Toutes les étapes de reconstruction + vérification `3 → 4` | `composition_complete`, `test_full_decomp_comp` (`utils.py`, appelé dans `main.py`) |
| **5** | Seuillage : remplacer les détails `\|d\| <= ε` par `0` | `appliquer_seuil` (`utils.py`) |
| **6** | Reconstruction de `S` à partir des détails seuillés et calcul de la RMSE entre `S` et `T` | `composition_complete`, `calculer_erreur_rmse` (`utils.py`, affiché dans `main.py`) |
| **6 bis** | Dessiner `T` (départ) et `S` (sortie) sur le même schéma | `plot_vector` (`chart.py`) |
| **7** | Dessiner la fonction d'erreur (RMSE en fonction du seuil) | `func_erreur_threshold` (`utils.py`), `plot_erreur_threshold` (`chart.py`) |
| **8** | Dessiner l'histogramme des valeurs absolues des coefficients de détail | `calculer_histogramme` (`utils.py`), `plot_histogramme` (`chart.py`) |
| **9** | Choix des données en entrée pour illustrer les propriétés de l'algorithme | `donnees_entree` dans `main.py` (`images/image_building.jpeg` et `images/seagull.jpg`) |

---

## Structure du projet

| Fichier / Dossier | Rôle |
|---|---|
| `main.py` | Script principal exécutant les étapes 1 à 9 du TD |
| `utils.py` | Fonctions de décomposition, reconstruction, seuillage, calcul RMSE, histogramme et tests de vérification |
| `chart.py` | Fonctions d'affichage (`matplotlib`) des images, courbes d'erreur et histogrammes |
| `tableaus.py` | Tableaux de test générés pour les premiers tests lors de l'implémentation |
| `images/` | Images d'entrée en niveaux de gris (`image_building.jpeg` en `512 × 512`, `seagull.jpg` en `256 × 256`) |
| `results/` | Figures exportées illustrant les résultats du TD |

### `main.py`

Point d'entrée exécutant l'ensemble des étapes du TD :
- Vérification de la reconstruction sans perte sur une étape (`test_decomp_comp`) et sur la décomposition/reconstruction complète (`test_full_decomp_comp`) sur les deux images.
- Exécution du pipeline (`executer_experience`) pour chaque image : décomposition complète, seuillage (`appliquer_seuil`), reconstruction, affichage de la RMSE, comparaison visuelle `T` / `S`, courbe d'erreur et histogramme des détails.

### `utils.py`

Contient les fonctions de calcul et de validation :
- **Décomposition :** `decomposition_step`, `decomposition_complete`.
- **Reconstruction :** `composition_step`, `composition_complete`.
- **Seuillage :** `appliquer_seuil`.
- **Pipeline complet :** `full_decomp_comp`.
- **Erreur (RMSE) :** `calculer_erreur_rmse` et `func_erreur_threshold`.
- **Conversion d'image :** `change_2d_to_1d` (convertit une image 2D en vecteur 1D).
- **Histogramme :** `calculer_histogramme` (distribution de `|d|` pour les coefficients de détail).
- **Vérification :** `test_decomp_comp`, `test_full_decomp_comp`.

### `chart.py`

Contient les fonctions d'affichage pour le TD :
- `plot_vector` : affiche côte à côte `T` (Original) et `S` (Reconstructed) avec la même échelle de niveaux de gris.
- `plot_erreur_threshold` : trace la courbe RMSE en fonction du seuil.
- `plot_histogramme` : trace l'histogramme des coefficients de détail.

### `tableaus.py`

Fichier généré à l'aide d'une IA pour effectuer les premiers tests lors de l'implémentation de la décomposition et de la reconstruction :
- Vecteurs de test de tailles puissances de 2 (`TABLEAU_TEST_1` à `TABLEAU_TEST_256`).
- Résultats attendus de référence (`TABLEAU_DECOMP`, `TABLEAU_FULL_DECOMP`, etc.).
- Motifs synthétiques `16 × 16` (`TABLEAU_IMAGE_GRADIENT_256`, `TABLEAU_IMAGE_CHECKERBOARD_256`).

---

## Installation et exécution

### Dépendances

- Python 3
- `numpy`
- `matplotlib`
- `Pillow`

### Lancer le script

```bash
python main.py
```

Les paramètres principaux sont configurables dans `main.py` : `THRESHOLD`, `MAX_THRESHOLD`, `N_BINS`, `IMAGE_BUILDING_PATH`, `IMAGE_SEAGULL_PATH` et la liste `donnees_entree`.

---

## Résultats du TD

### Protocole expérimental

Les tests comparent **2 images réelles en niveaux de gris** aux caractéristiques différentes en gardant **`N_BINS = 20` fixe** et en faisant varier le **seuil (`THRESHOLD`)** entre `5` et `15` afin d'observer l'évolution de la reconstruction, de la RMSE et de la distribution des détails.

| Paramètre | Valeur(s) |
|---|---|
| Donnée 1 | `images/image_building.jpeg` (`512 × 512`, niveaux de gris — architecture riche en textures fines et contours) |
| Donnée 2 | `images/seagull.jpg` (`256 × 256`, niveaux de gris — sujets contrastés sur arrière-plan flou/homogène) |
| `N_BINS` (fixe) | `20` |
| Seuils testés (`ε`) | `5` (faible), `15` (élevé) |

---

### Étapes 1 à 4 — Vérification sans perte

Exécution de `test_decomp_comp` (étapes `1 → 2`) et `test_full_decomp_comp` (étapes `3 → 4`) :

| Jeu de données | Taille | Étapes `1 → 2` (`test_decomp_comp`) | Étapes `3 → 4` (`test_full_decomp_comp`) |
|---| :---: | :---: | :---: |
| `image_building.jpeg` | `512 × 512` | `True` | `True` |
| `seagull.jpg` | `256 × 256` | `True` | `True` |

---

### Étapes 5 et 6 (bis) — Seuillage, reconstruction (`T` vs `S`) et RMSE

#### Donnée 1 — `image_building.jpeg` (`512 × 512`)

**Seuil faible (`ε = 5`) — RMSE : `7.64` · Détails mis à zéro : `68.41 %` (`82 812 / 262 143` conservés)**

![Comparaison image_building — ε = 5](results/Figure_1_t5.png)

**Seuil élevé (`ε = 15`) — RMSE : `20.06` · Détails mis à zéro : `90.43 %` (`25 074 / 262 143` conservés)**

![Comparaison image_building — ε = 15](results/Figure_1.png)

#### Donnée 2 — `seagull.jpg` (`256 × 256`)

**Seuil faible (`ε = 5`) — RMSE : `6.09` · Détails mis à zéro : `83.41 %` (`10 871 / 65 535` conservés)**

![Comparaison seagull — ε = 5](results/Figure_4_t5.png)

**Seuil élevé (`ε = 15`) — RMSE : `20.65` · Détails mis à zéro : `94.90 %` (`3 345 / 65 535` conservés)**

![Comparaison seagull — ε = 15](results/Figure_4.png)

**Observations :**
- À **`ε = 5`**, les deux images restent très fidèles à l'original tout en annulant déjà `68.41 %` des coefficients de détail sur `image_building.jpeg` et `83.41 %` sur `seagull.jpg`. Les premiers effets visibles sont de légères bandes horizontales dans les zones uniformes (ciel, arrière-plan flou).
- À **`ε = 15`**, plus de `90 %` des détails sont annulés : les nuances douces (nuages, arrière-plan, pelouse) s'aplatissent en larges bandes horizontales, mais la structure principale du bâtiment et la silhouette contrastée des mouettes restent identifiables.

---

### Étape 7 — Courbe de la fonction erreur (`RMSE(ε)`)

| Plage de seuil | Donnée 1 (`image_building.jpeg`) | Donnée 2 (`seagull.jpg`) |
| :---: | :---: | :---: |
| **`ε ∈ [0, 5)`** | ![Courbe RMSE image_building — max 5](results/Figure_2_t5.png) | ![Courbe RMSE seagull — max 5](results/Figure_5_t5.png) |
| **`ε ∈ [0, 15)`** | ![Courbe RMSE image_building — max 15](results/Figure_2.png) | ![Courbe RMSE seagull — max 15](results/Figure_5.png) |

**Observations :**
- Pour les deux images, la RMSE vaut `0` pour `ε = 0` et croît de manière monotone avec le seuil.
- Sur `[0, 5)`, `seagull.jpg` conserve une RMSE plus faible (`6.09` à `ε = 5`) que `image_building.jpeg` (`7.64`).
- Sur `[0, 15)`, `image_building.jpeg` présente une croissance régulière après une inflexion vers `ε = 4–6`, tandis que `seagull.jpg` montre des paliers et sauts plus nets (notamment vers `ε = 9–12`).

---

### Étape 8 — Histogramme des valeurs absolues des coefficients de détail (`N_BINS = 20`)

| Image | Seuil faible (`ε = 5`) | Seuil élevé (`ε = 15`) |
| :---: | :---: | :---: |
| **`image_building.jpeg`** | ![Histogramme image_building — ε = 5](results/Figure_3_t5.png) | ![Histogramme image_building — ε = 15](results/Figure_3.png) |
| **`seagull.jpg`** | ![Histogramme seagull — ε = 5](results/Figure_6_t5.png) | ![Histogramme seagull — ε = 15](results/Figure_6.png) |

**Observations :**
- Sur les deux images, la grande majorité des coefficients de détail est concentrée près de `0`, ce qui explique l'efficacité de la compression par seuillage.
- En passant de `ε = 5` à `ε = 15`, la première barre (regroupant les coefficients annulés) augmente fortement et un vide apparaît entre `0` et `15` puisque tous les coefficients tels que `|d| <= 15` ont été remplacés par `0`.

---

### Étape 9 — Choix des données d'entrée et synthèse des métriques

| Donnée d'entrée | Taille | Seuil (`ε`) | `N_BINS` | RMSE | Détails à 0 (%) | Détails conservés (`N - 1`) |
|---| :---: | :---: | :---: | :---: | :---: | :---: |
| `image_building.jpeg` | `512 × 512` | `5` | `20` | `7.64` | `68.41 %` | `82 812 / 262 143` |
| `image_building.jpeg` | `512 × 512` | `15` | `20` | `20.06` | `90.43 %` | `25 074 / 262 143` |
| `seagull.jpg` | `256 × 256` | `5` | `20` | `6.09` | `83.41 %` | `10 871 / 65 535` |
| `seagull.jpg` | `256 × 256` | `15` | `20` | `20.65` | `94.90 %` | `3 345 / 65 535` |

*Note : un tableau décomposé de taille $N$ contient `1` moyenne globale (indice `0`, jamais seuillée) et $N - 1$ coefficients de détail (`262 143` pour `512 × 512` et `65 535` pour `256 × 256`).*

---

## Limites

- **Taille puissance de 2 :** le nombre total d'éléments du tableau d'entrée doit être une puissance de 2 ($2^k$).
- **Traitement 1D en niveaux de gris :** `change_2d_to_1d` attend une image en niveaux de gris et l'aplatit ligne par ligne, ce qui explique l'apparition d'artefacts en bandes horizontales aux seuils élevés.
