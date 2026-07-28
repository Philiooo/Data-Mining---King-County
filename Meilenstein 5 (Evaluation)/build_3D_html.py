# Interaktive 3D-Ansicht fuer die Abschlusspraesentation: finale Loesung
# (Set A+, K-Means k=5) in den Segmentfarben der Folien, daneben k=3 als
# Vergleich (rechnerisches Optimum) — ersetzt den Folien-Link auf
# M4_v2/validation_3d.html (dort: alte 6-Panel-Validierung).
# Ausfuehren: python3 build_3d_html.py  ->  segmente_3d.html
import json

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

from build_charts import BASE, M5, SEED, SEG, load_data, sub_idx

N_PUNKTE = 10_000


def main():
    res = json.loads((M5 / "m5_results.json").read_text())
    df, X = load_data()
    labels5 = np.load(M5 / "labels.npy")
    labels3 = KMeans(n_clusters=3, n_init=10, random_state=SEED).fit_predict(X)
    pca = PCA(n_components=3, random_state=SEED).fit(X)
    P = pca.transform(X)
    var = pca.explained_variance_ratio_ * 100
    idx = sub_idx(len(X), N_PUNKTE)
    price = df["price"].to_numpy()
    sqft = df["sqft_living"].to_numpy()

    fig = make_subplots(
        rows=1, cols=2, specs=[[{"type": "scene"}, {"type": "scene"}]],
        subplot_titles=("k=3 — rechnerisches Optimum (zum Vergleich)",
                        "k=5 — unsere Wahl fürs Marketing"),
        horizontal_spacing=0.01)

    def add_traces(labels, cluster_infos, col, prefix):
        for c, name, n in cluster_infos:
            m = idx[labels[idx] == c]
            n_de = f"{n:,}".replace(",", ".")
            fig.add_trace(go.Scatter3d(
                x=P[m, 0], y=P[m, 1], z=P[m, 2], mode="markers",
                name=f"{prefix} · {name}  ({n_de} Häuser)",
                legendgroup=f"{prefix}-{c}",
                marker=dict(size=2.2, color=SEG[c % len(SEG)], opacity=0.6),
                text=[f"{name}<br>${p:,.0f} · {q:.0f} sqft"
                      for p, q in zip(price[m], sqft[m])],
                hoverinfo="text"), row=1, col=col)

    infos3 = [(c, f"Segment {c + 1}", int((labels3 == c).sum()))
              for c in sorted(np.unique(labels3))]
    infos5 = [(r["cluster"], r["name"], r["n"]) for r in res["profile"]]
    add_traces(labels3, infos3, col=1, prefix="k=3")
    add_traces(labels5, infos5, col=2, prefix="k=5")

    achsen = dict(xaxis_title=f"Hauptachse 1 ({var[0]:.0f} %)",
                  yaxis_title=f"Hauptachse 2 ({var[1]:.0f} %)",
                  zaxis_title=f"Hauptachse 3 ({var[2]:.0f} %)")
    fig.update_scenes(achsen)
    fig.update_layout(
        title=dict(text="Marktsegmente in 3D (K-Means, Set A+) — beide "
                        "Ansichten rotierbar · Segmente per Klick auf die "
                        "Legende ein-/ausblenden", font=dict(size=15)),
        legend=dict(itemsizing="constant", font=dict(size=12)),
        margin=dict(l=0, r=0, t=70, b=0), height=780,
        paper_bgcolor="white")
    out = BASE / "segmente_3d.html"
    fig.write_html(out, include_plotlyjs=True)
    print(f"Geschrieben: {out} ({N_PUNKTE:,} von {len(X):,} Punkten)")


if __name__ == "__main__":
    main()
