"""Generate feature_distributions.png, umap_preissegmente.png, tsne_preissegmente.png."""

import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from scipy.stats import skew
import umap
from sklearn.manifold import TSNE

# ── color palette (Bauplan) ───────────────────────────────────────────────────
NAVY = "#0d2235"
CARD = "#1c3f5b"
PANEL = "#16344c"
INK  = "#eef3f2"
SOFT = "#93b2c4"
LINE = "#2a4a60"
CYAN = "#6fd6d9"
WARM = "#e0875a"

SEG_COLORS = {
    "budget":  "#6fd6d9",
    "mid":     "#5ba8ab",
    "premium": "#e0875a",
    "luxury":  "#f0c4a0",
}

HERE = __import__("pathlib").Path(__file__).resolve().parent
df   = pd.read_csv(HERE / "kingcounty" / "kc_house_data_prepared.csv")
df["price_segment"] = pd.Categorical(
    df["price_segment"], categories=["budget", "mid", "premium", "luxury"], ordered=True
)

# ─────────────────────────────────────────────────────────────────────────────
# PLOT 1 — All 7 new feature distributions (4 rows × 2 cols)
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(4, 2, figsize=(7.2, 9.0), facecolor=NAVY)
fig.subplots_adjust(hspace=0.62, wspace=0.38, left=0.09, right=0.97, top=0.95, bottom=0.05)

def style_ax(ax, title, xlabel="", note=None, note_color=None):
    ax.set_facecolor(CARD)
    for spine in ax.spines.values():
        spine.set_edgecolor(LINE); spine.set_linewidth(0.7)
    ax.tick_params(colors=SOFT, labelsize=7)
    ax.set_title(title, color=INK, fontsize=8.5, fontweight="bold", pad=4)
    if xlabel: ax.set_xlabel(xlabel, color=SOFT, fontsize=7)
    ax.set_ylabel("n", color=SOFT, fontsize=7)
    ax.grid(axis="y", color=LINE, linewidth=0.4, alpha=0.5)
    if note:
        col = note_color or WARM
        ax.text(0.97, 0.93, note, transform=ax.transAxes,
                ha="right", va="top", color=col, fontsize=8, fontweight="bold")

# ── Row 0: numeric histograms ─────────────────────────────────────────────────
ax = axes[0, 0]
sk = skew(df["house_age"].dropna())
ax.hist(df["house_age"].dropna(), bins=30, color=CYAN, edgecolor=NAVY, lw=0.3, alpha=0.9)
style_ax(ax, "house_age", "Jahre", f"Skew {sk:.2f}")

ax = axes[0, 1]
sk = skew(df["price_per_sqft"].dropna())
ax.hist(df["price_per_sqft"].dropna(), bins=35, color=WARM, edgecolor=NAVY, lw=0.3, alpha=0.9)
style_ax(ax, "price_per_sqft", "$/sqft", f"Skew {sk:.2f}")

# ── Row 1: binary + sale_year ─────────────────────────────────────────────────
ax = axes[1, 0]
vc = df["was_renovated"].value_counts().reindex([0, 1])
bars = ax.bar(["Nein", "Ja"], vc.values, color=[SOFT, CYAN], edgecolor=NAVY, lw=0.4, width=0.5)
style_ax(ax, "was_renovated")
for bar, v in zip(bars, vc.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
            f"{v:,}", ha="center", va="bottom", color=INK, fontsize=7)

ax = axes[1, 1]
vc2 = df["sale_year"].value_counts().sort_index()
ax.bar(vc2.index.astype(str), vc2.values, color=CYAN, edgecolor=NAVY, lw=0.4, width=0.5)
style_ax(ax, "sale_year")
for i, (yr, v) in enumerate(vc2.items()):
    ax.text(i, v + 150, f"{v:,}", ha="center", va="bottom", color=INK, fontsize=7)

# ── Row 2: sale_month + sale_season ──────────────────────────────────────────
ax = axes[2, 0]
vc3 = df["sale_month"].value_counts().sort_index()
colors_m = [CYAN if m in [3,4,5] else SOFT for m in vc3.index]
ax.bar(vc3.index.astype(str), vc3.values, color=colors_m, edgecolor=NAVY, lw=0.3, width=0.7)
style_ax(ax, "sale_month", "Monat")

ax = axes[2, 1]
season_order = ["Frühling", "Sommer", "Herbst", "Winter"]
vc4 = df["sale_season"].value_counts().reindex(season_order)
ax.bar(season_order, vc4.values, color=[CYAN, "#4db8bb", SOFT, "#6488a0"],
       edgecolor=NAVY, lw=0.4, width=0.6)
style_ax(ax, "sale_season")
ax.set_xticklabels(season_order, fontsize=6.5, color=SOFT)
for bar, v in zip(ax.patches, vc4.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 60,
            f"{v:,}", ha="center", va="bottom", color=INK, fontsize=6.5)

# ── Row 3: price_segment + standardization note ───────────────────────────────
ax = axes[3, 0]
vc5 = df["price_segment"].value_counts().reindex(["budget", "mid", "premium", "luxury"])
ax.bar(["budget", "mid", "premium", "luxury"], vc5.values,
       color=[SEG_COLORS[s] for s in ["budget", "mid", "premium", "luxury"]],
       edgecolor=NAVY, lw=0.4, width=0.6)
style_ax(ax, "price_segment", note="je ≈5.359", note_color=CYAN)
ax.set_xticklabels(["budget", "mid", "premium", "luxury"], fontsize=6.5, color=SOFT)
for bar, v in zip(ax.patches, vc5.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 30,
            f"{v:,}", ha="center", va="bottom", color=INK, fontsize=6.5)

# ── Info box: standardization note ───────────────────────────────────────────
ax = axes[3, 1]
ax.set_facecolor(PANEL)
for spine in ax.spines.values():
    spine.set_edgecolor(WARM); spine.set_linewidth(1.0)
ax.set_xticks([]); ax.set_yticks([])
ax.text(0.5, 0.72, "Standardisierung?", ha="center", va="center",
        color=WARM, fontsize=8.5, fontweight="bold", transform=ax.transAxes)
ax.text(0.5, 0.42,
        "house_age & price_per_sqft\nnicht standardisiert (M3).\nBei Modell-Input in M4\nZ-Transformation nötig.",
        ha="center", va="center", color=SOFT, fontsize=7.5,
        transform=ax.transAxes, linespacing=1.5)

fig.suptitle("Verteilungs-Check: alle 7 neuen Merkmale", color=INK, fontsize=10, y=0.98)
out1 = HERE / "images" / "feature_distributions.png"
fig.savefig(out1, dpi=150, facecolor=NAVY)
plt.close(fig)
print(f"Saved: {out1}")

# ─────────────────────────────────────────────────────────────────────────────
# PLOT 2 — UMAP (already generated — regenerate for consistency)
# ─────────────────────────────────────────────────────────────────────────────
features = ["log_price_z", "log_sqft_living_z", "grade_z"]
X = df[features].dropna()
segs = df.loc[X.index, "price_segment"].astype(str)

reducer = umap.UMAP(n_neighbors=30, min_dist=0.1, n_components=2, random_state=42, n_jobs=1)
embedding = reducer.fit_transform(X.values)

fig, ax = plt.subplots(figsize=(6.4, 5.2), facecolor=NAVY)
ax.set_facecolor(NAVY)
fig.subplots_adjust(left=0.07, right=0.88, top=0.91, bottom=0.08)
for seg in ["budget", "mid", "premium", "luxury"]:
    mask = segs == seg
    ax.scatter(embedding[mask, 0], embedding[mask, 1],
               c=SEG_COLORS[seg], s=3, alpha=0.45, linewidths=0, label=seg, rasterized=True)
ax.set_xticks([]); ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_edgecolor(LINE); spine.set_linewidth(0.8)
legend_handles = [mpatches.Patch(color=SEG_COLORS[s], label=s.capitalize())
                  for s in ["budget", "mid", "premium", "luxury"]]
ax.legend(handles=legend_handles, loc="upper right", framealpha=0.25,
          facecolor=CARD, edgecolor=LINE, labelcolor=INK, fontsize=8.5, markerscale=2)
ax.set_title("UMAP — log_price_z · log_sqft_living_z · grade_z",
             color=INK, fontsize=9.5, fontweight="bold", pad=7)
ax.set_xlabel("UMAP 1", color=SOFT, fontsize=7.5)
ax.set_ylabel("UMAP 2", color=SOFT, fontsize=7.5)

# overlap annotation
ax.text(0.03, 0.04,
        "Überlappung budget/mid = realer Befund\nfür M4: Clustering muss das berücksichtigen",
        transform=ax.transAxes, color=SOFT, fontsize=7.5,
        va="bottom", linespacing=1.4,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PANEL, edgecolor=ACCENT_WARM if False else LINE, alpha=0.85))

out2 = HERE / "images" / "umap_preissegmente.png"
fig.savefig(out2, dpi=150, facecolor=NAVY)
plt.close(fig)
print(f"Saved: {out2}")

# ─────────────────────────────────────────────────────────────────────────────
# PLOT 3 — t-SNE (same 3 features, subsample 6k for speed)
# ─────────────────────────────────────────────────────────────────────────────
print("Running t-SNE (this takes ~30s)...")
rng = np.random.default_rng(42)
sample_idx = rng.choice(len(X), size=6000, replace=False)
X_sample = X.values[sample_idx]
segs_sample = segs.iloc[sample_idx]

tsne = TSNE(n_components=2, perplexity=40, n_iter=1000, random_state=42,
            init="pca", learning_rate="auto")
tsne_emb = tsne.fit_transform(X_sample)

fig, ax = plt.subplots(figsize=(6.4, 5.2), facecolor=NAVY)
ax.set_facecolor(NAVY)
fig.subplots_adjust(left=0.07, right=0.88, top=0.91, bottom=0.08)
for seg in ["budget", "mid", "premium", "luxury"]:
    mask = (segs_sample == seg).values
    ax.scatter(tsne_emb[mask, 0], tsne_emb[mask, 1],
               c=SEG_COLORS[seg], s=6, alpha=0.55, linewidths=0, label=seg, rasterized=True)
ax.set_xticks([]); ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_edgecolor(LINE); spine.set_linewidth(0.8)
legend_handles = [mpatches.Patch(color=SEG_COLORS[s], label=s.capitalize())
                  for s in ["budget", "mid", "premium", "luxury"]]
ax.legend(handles=legend_handles, loc="upper right", framealpha=0.25,
          facecolor=CARD, edgecolor=LINE, labelcolor=INK, fontsize=8.5, markerscale=2)
ax.set_title("t-SNE — log_price_z · log_sqft_living_z · grade_z  (n=6.000)",
             color=INK, fontsize=9.5, fontweight="bold", pad=7)
ax.set_xlabel("t-SNE 1", color=SOFT, fontsize=7.5)
ax.set_ylabel("t-SNE 2", color=SOFT, fontsize=7.5)

ax.text(0.03, 0.04,
        "Lokale Cluster sichtbar — Überlappung\nbudget/mid bestätigt UMAP-Befund",
        transform=ax.transAxes, color=SOFT, fontsize=7.5,
        va="bottom", linespacing=1.4,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=PANEL, edgecolor=LINE, alpha=0.85))

out3 = HERE / "images" / "tsne_preissegmente.png"
fig.savefig(out3, dpi=150, facecolor=NAVY)
plt.close(fig)
print(f"Saved: {out3}")
