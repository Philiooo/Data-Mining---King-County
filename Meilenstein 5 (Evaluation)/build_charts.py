# Erzeugt exakt die Diagramme der Abschlusspraesentation (21.07.2026),
# benannt nach Folie:
#   images/folie08_kdiag.png       Wie viele Cluster? (Silhouette / Davies-Bouldin)
#   images/folie09_eval.png        Evaluation aller Verfahren (k=3 vs k=5)
#   images/folie10_methoden.png    K-Means / GMM / HDBSCAN als Aehnlichkeitskarte
#   images/folie11_k3_vs_k5.png    Warum 5 statt 3 Segmente?
#   images/folie13_h2.png          Hypothesen-Check Flaeche vs. Preis
# (Folie 12 nutzt segmente_3d.html aus build_3d_html.py)
#
# Datenherkunft:
#   ../M3/kingcounty/kc_house_data_prepared.csv  aufbereiteter Datensatz (M3)
#   ../M5/m5_results.json, ../M5/labels.npy      Kennzahlen + finale K-Means-
#                                                Labels aus ../M5/build_data.py
#   ../M4_v2/validation_cache.npz                UMAP-Koordinaten (optional,
#                                                sonst Neuberechnung)
# Ausfuehren: python3 build_charts.py   (Seed 42, reproduzierbar)
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import HDBSCAN, AgglomerativeClustering, KMeans
from sklearn.metrics import davies_bouldin_score, silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")
SEED = 42
K_FINAL = 5
BASE = Path(__file__).resolve().parent
M5 = BASE.parent / "M5"
OUT = BASE / "images"
FEATURES = ["log_sqft_living_z", "grade_z", "price_per_sqft_z",
            "house_age_z", "bathrooms_z", "condition_z", "view_z"]

# TH-Koeln-Spektrum fuer die Segmentfarben (wie im Foliensatz)
SEG = ["#9D167A", "#F07D00", "#0072CE", "#C00009", "#006233"]  # Segmente 0-4
ROT = "#C00009"
NEUTRAL = "#BFBFBF"
INK = "#262626"

plt.rcParams.update({
    "figure.dpi": 200, "savefig.dpi": 200, "savefig.facecolor": "white",
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "text.color": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK,
    "axes.edgecolor": "#B0B0B0", "axes.linewidth": 0.8,
    "axes.grid": True, "grid.color": "#E6E6E6", "grid.linewidth": 0.7,
    "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "figure.titlesize": 13,
})


def sub_idx(nn, size):
    return np.random.default_rng(SEED).choice(nn, size=min(size, nn), replace=False)


def load_data():
    df = pd.read_csv(BASE.parent / "M3" / "kingcounty" / "kc_house_data_prepared.csv")
    df = df.drop(columns=["price_segment"])  # Leitplanke: Hypothesen-Spalte nie nutzen
    df["price_per_sqft_z"] = StandardScaler().fit_transform(df[["price_per_sqft"]])
    for col in ["house_age", "bathrooms", "condition", "view"]:
        df[col + "_z"] = StandardScaler().fit_transform(df[[col]])
    return df, df[FEATURES].to_numpy()


def umap_coords(X):
    cache = BASE.parent / "M4_v2" / "validation_cache.npz"
    if cache.exists():
        z = np.load(cache)
        if "A_plus" in z.files:
            return z["A_plus"]
    import umap
    return umap.UMAP(random_state=SEED).fit_transform(X)


def match_to_reference(ref, lab):
    # Cluster-Nummern eines Verfahrens per Ueberlappung auf die K-Means-Nummern
    # mappen, damit gleiche Segmente ueberall die gleiche Farbe tragen
    ref_ids, lab_ids = np.unique(ref), np.unique(lab[lab != -1])
    cost = np.zeros((len(lab_ids), len(ref_ids)))
    for i, a in enumerate(lab_ids):
        for j, b in enumerate(ref_ids):
            cost[i, j] = -np.sum((lab == a) & (ref == b))
    rows, cols = linear_sum_assignment(cost)
    mapping = {lab_ids[i]: ref_ids[j] for i, j in zip(rows, cols)}
    return np.array([mapping.get(v, -1) for v in lab])


def scatter_clusters(ax, emb, labels, idx, names=None):
    for c in sorted(np.unique(labels[idx])):
        m = idx[labels[idx] == c]
        color = NEUTRAL if c == -1 else SEG[int(c) % len(SEG)]
        label = "Rauschen" if c == -1 else (names[int(c)] if names else f"Segment {int(c) + 1}")
        ax.scatter(emb[m, 0], emb[m, 1], s=4, alpha=0.5, color=color,
                   label=f"{label}  ({len(m):,})".replace(",", "."), linewidths=0)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)


def legend_below(ax, ncol, fontsize=8):
    leg = ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=ncol,
                    fontsize=fontsize, markerscale=2.5, frameon=False)
    for h in leg.legend_handles:
        h.set_alpha(1)
    return leg


def plot_folie08_kdiag(res):
    # k-Diagnostik im Stil der Folie: gruen (Silhouette) / orange (Davies-
    # Bouldin), rote Linie am rechnerischen Optimum k=3
    kd = res["kdiag"]
    k_opt = kd["k"][int(np.argmax(kd["sil"]))]
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2))
    panels = ((axes[0], "sil", "seagreen", "Set A_plus: Silhouette (max)"),
              (axes[1], "db", "darkorange", "Set A_plus: Davies-Bouldin (min)"))
    for ax, key, color, title in panels:
        ax.plot(kd["k"], kd[key], "o-", color=color, lw=2, markersize=6)
        ax.axvline(k_opt, color="crimson", ls="--", lw=1.6)
        ax.set_xlabel("k")
        ax.set_title(title)
        ax.grid(True, axis="both")
        ax.spines[["top", "right"]].set_visible(True)
    plt.tight_layout()
    plt.savefig(OUT / "folie08_kdiag.png", bbox_inches="tight")
    plt.close(fig)


def plot_folie09_eval(res, X):
    # Evaluation aller Verfahren: k=3 und k=5 auf Set A+; vorhandene Zahlen aus
    # m5_results.json, nur GMM k=3 und Ward k=3 werden hier neu berechnet
    kd = res["kdiag"]
    i3 = kd["k"].index(3)
    ev = {r["Modell"].replace(" (5k)", ""): r for r in res["evaluation"]}

    gmm3 = GaussianMixture(n_components=3, covariance_type="full",
                           n_init=3, random_state=SEED).fit_predict(X)
    idx5k = sub_idx(len(X), 5_000)
    ward3 = AgglomerativeClustering(n_clusters=3, linkage="ward").fit_predict(X[idx5k])

    modelle = ["K-Means k=3", "GMM k=3", "Ward k=3",
               "K-Means k=5", "GMM k=5", "Ward k=5", "HDBSCAN (nativ)"]
    sil = [kd["sil"][i3], silhouette_score(X, gmm3),
           silhouette_score(X[idx5k], ward3),
           ev["K-Means k=5"]["Silhouette"], ev["GMM k=5"]["Silhouette"],
           ev["Ward k=5"]["Silhouette"], ev["HDBSCAN (nativ)"]["Silhouette"]]
    db = [kd["db"][i3], davies_bouldin_score(X, gmm3),
          davies_bouldin_score(X[idx5k], ward3),
          ev["K-Means k=5"]["Davies-Bouldin"], ev["GMM k=5"]["Davies-Bouldin"],
          ev["Ward k=5"]["Davies-Bouldin"], ev["HDBSCAN (nativ)"]["Davies-Bouldin"]]

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4))
    panels = ((axes[0], sil, "seagreen", "Silhouette (höher = besser)"),
              (axes[1], db, "darkorange", "Davies-Bouldin (niedriger = besser)"))
    for ax, vals, color, title in panels:
        ax.bar(modelle, vals, color=color, width=0.55)
        ax.set_title(title)
        ax.set_xlabel("Modell")
        ax.tick_params(axis="x", rotation=30)
        ax.grid(True, axis="both")
        ax.spines[["top", "right"]].set_visible(True)
    fig.suptitle("Evaluation aller Verfahren (Set A+)")
    plt.tight_layout()
    plt.savefig(OUT / "folie09_eval.png", bbox_inches="tight")
    plt.close(fig)


def plot_folie10_methoden(emb, km_labels, gmm_labels, hdb_labels):
    # Drei Verfahren auf derselben Aehnlichkeitskarte, konsistente Farben
    idx = sub_idx(len(emb), 8_000)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    for ax, lab, title in ((axes[0], km_labels, f"K-Means (k={K_FINAL}) — unsere Wahl"),
                           (axes[1], gmm_labels, f"GMM (k={K_FINAL})"),
                           (axes[2], hdb_labels, "HDBSCAN (wählt selbst)")):
        scatter_clusters(ax, emb, lab, idx)
        ax.set_title(title)
        legend_below(ax, ncol=2, fontsize=7)
    for spine in axes[0].spines.values():
        spine.set_edgecolor(ROT)
        spine.set_linewidth(2)
    axes[0].spines[["top", "right"]].set_visible(True)
    fig.suptitle("Gleiche Daten, drei Verfahren — Ähnlichkeitskarte (nah = ähnliche Häuser)")
    plt.tight_layout()
    plt.savefig(OUT / "folie10_methoden.png", bbox_inches="tight")
    plt.close(fig)


def plot_folie11_k3_vs_k5(emb, labels3, labels5, names5):
    # Rechnerisches Optimum k=3 vs. fachliche Wahl k=5
    idx = sub_idx(len(emb), 8_000)
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5.6))
    scatter_clusters(axes[0], emb, labels3, idx)
    axes[0].set_title("k=3 — rechnerisches Optimum:\ngrobe Marktaufteilung")
    scatter_clusters(axes[1], emb, labels5, idx, names=names5)
    axes[1].set_title(f"k={K_FINAL} — unsere Wahl:\nfeinere Zielgruppen fürs Marketing")
    legend_below(axes[0], ncol=3)
    legend_below(axes[1], ncol=2, fontsize=7)
    fig.suptitle("Warum 5 statt 3 Segmente? Mehr Ansatzpunkte für gezielte Kampagnen")
    plt.tight_layout()
    plt.savefig(OUT / "folie11_k3_vs_k5.png", bbox_inches="tight")
    plt.close(fig)


def plot_folie13_h2(df, labels, res):
    # Hypothesen-Check: Flaeche vs. Preis in Segmentfarben, X = typisches Haus
    idx = sub_idx(len(df), 8_000)
    fig, ax = plt.subplots(figsize=(10.5, 6.6))
    for r in res["profile"]:
        c = r["cluster"]
        m = idx[labels[idx] == c]
        ax.scatter(df["sqft_living"].to_numpy()[m], df["price"].to_numpy()[m],
                   s=4, alpha=0.35, color=SEG[c], label=r["name"], linewidths=0)
        ax.scatter([r["sqft_living"]], [r["price"]], s=220, marker="X",
                   color=SEG[c], edgecolor="white", linewidth=1.2, zorder=5)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Wohnfläche (sqft, log)")
    ax.set_ylabel("Preis ($, log)")
    rho = str(res["h2"]["global_rho"]["sqft_price"]).replace(".", ",")
    ax.set_title(f"Mehr Fläche = höherer Preis? (Korrelation {rho}) "
                 f"— X = typisches Haus des Segments", fontsize=12)
    ax.legend(loc="upper left", fontsize=8, markerscale=3, framealpha=0.9)
    plt.tight_layout()
    plt.savefig(OUT / "folie13_h2.png", bbox_inches="tight")
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    res = json.loads((M5 / "m5_results.json").read_text())
    df, X = load_data()
    labels5 = np.load(M5 / "labels.npy")
    emb = umap_coords(X)

    labels3 = KMeans(n_clusters=3, n_init=10, random_state=SEED).fit_predict(X)
    gmm = GaussianMixture(n_components=K_FINAL, covariance_type="full",
                          n_init=3, random_state=SEED).fit(X)
    gmm_labels = match_to_reference(labels5, gmm.predict(X))
    hdb = HDBSCAN(min_cluster_size=max(2, int(0.02 * len(X)))).fit(X)
    hdb_labels = match_to_reference(labels5, hdb.labels_)
    names5 = {r["cluster"]: r["name"] for r in res["profile"]}

    plot_folie08_kdiag(res)
    plot_folie09_eval(res, X)
    plot_folie10_methoden(emb, labels5, gmm_labels, hdb_labels)
    plot_folie11_k3_vs_k5(emb, labels3, labels5, names5)
    plot_folie13_h2(df, labels5, res)
    print(f"5 Folien-Diagramme geschrieben nach {OUT}")


if __name__ == "__main__":
    main()
