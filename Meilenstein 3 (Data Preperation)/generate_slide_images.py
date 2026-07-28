import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('kingcounty/kc_house_data_prepared.csv')

BG      = '#1c3f5b'
FG      = '#eef3f2'
SOFT    = '#93b2c4'
ACCENT  = '#6fd6d9'
WARM    = '#e0875a'

def base_ax(ax):
    ax.set_facecolor(BG)
    ax.tick_params(colors=FG, labelsize=9)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)
    for sp in ['bottom', 'left']:
        ax.spines[sp].set_color(SOFT)

def save(path):
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
    print(f'  saved {path}')

# ── 1. house_age ──────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG)
base_ax(ax)
ax.hist(df['house_age'], bins=40, color=ACCENT, alpha=0.85, edgecolor='none')
ax.set_title('house_age — Verteilung', color=FG, fontsize=12, pad=10)
ax.set_xlabel('Alter (Jahre)', color=SOFT, fontsize=9)
ax.set_ylabel('Häufigkeit', color=SOFT, fontsize=9)
skew = df['house_age'].skew()
ax.text(0.97, 0.95, f'Skew: {skew:.2f}', transform=ax.transAxes,
        ha='right', va='top', color=WARM, fontsize=9, fontfamily='monospace')
save('images/feat_house_age.png')

# ── 2. was_renovated ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG)
base_ax(ax)
counts = df['was_renovated'].value_counts().sort_index()
label_map = {0: 'Nicht renoviert (0)', 1: 'Renoviert (1)'}
labels = [label_map.get(k, str(k)) for k in counts.index]
bars = ax.bar(labels, counts.values, color=[SOFT, WARM][:len(counts)], alpha=0.9, edgecolor='none', width=0.5)
ax.set_title('was_renovated — Häufigkeit', color=FG, fontsize=12, pad=10)
ax.set_ylabel('Anzahl', color=SOFT, fontsize=9)
for bar, v in zip(bars, counts.values):
    ax.text(bar.get_x() + bar.get_width()/2, v + 80, f'{v:,}',
            ha='center', color=FG, fontsize=10, fontfamily='monospace')
save('images/feat_was_renovated.png')

# ── 3. price_per_sqft ────────────────────────────────────────
fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG)
base_ax(ax)
ax.hist(df['price_per_sqft'], bins=60, color=WARM, alpha=0.85, edgecolor='none')
ax.set_title('price_per_sqft — Verteilung', color=FG, fontsize=12, pad=10)
ax.set_xlabel('$/sqft', color=SOFT, fontsize=9)
ax.set_ylabel('Häufigkeit', color=SOFT, fontsize=9)
skew = df['price_per_sqft'].skew()
ax.text(0.97, 0.95, f'Skew: {skew:.2f}', transform=ax.transAxes,
        ha='right', va='top', color=WARM, fontsize=9, fontfamily='monospace')
save('images/feat_price_per_sqft.png')

# ── 4. sale time (3-Panel) ───────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(12, 4), facecolor=BG)
for ax in axes:
    base_ax(ax)

vc_year = df['sale_year'].value_counts().sort_index()
axes[0].bar(vc_year.index.astype(str), vc_year.values, color=ACCENT, alpha=0.85, edgecolor='none')
axes[0].set_title('sale_year', color=FG, fontsize=10, pad=6)
axes[0].set_ylabel('Anzahl', color=SOFT, fontsize=8)

vc_month = df['sale_month'].value_counts().sort_index()
axes[1].bar(vc_month.index.astype(str), vc_month.values, color=ACCENT, alpha=0.85, edgecolor='none')
axes[1].set_title('sale_month', color=FG, fontsize=10, pad=6)
axes[1].tick_params(axis='x', labelsize=7)

season_order = ['Frühling', 'Sommer', 'Herbst', 'Winter']
vc_season = df['sale_season'].value_counts().reindex(season_order).fillna(0)
axes[2].bar(vc_season.index, vc_season.values, color=WARM, alpha=0.85, edgecolor='none')
axes[2].set_title('sale_season', color=FG, fontsize=10, pad=6)
axes[2].tick_params(axis='x', labelrotation=15, labelsize=8)
for tick in axes[2].get_xticklabels():
    tick.set_color(FG)

save('images/feat_sale_time.png')

# ── 5. price_segment ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG)
base_ax(ax)
seg_order = ['budget', 'mid', 'premium', 'luxury']
vc_seg = df['price_segment'].value_counts().reindex(seg_order).fillna(0)
bars = ax.bar(vc_seg.index, vc_seg.values, color=WARM, alpha=0.85, edgecolor='none')
ax.set_title('price_segment — Quartile', color=FG, fontsize=12, pad=10)
ax.set_ylabel('Anzahl', color=SOFT, fontsize=9)
for bar, v in zip(bars, vc_seg.values):
    ax.text(bar.get_x() + bar.get_width()/2, v + 30, f'{int(v):,}',
            ha='center', color=FG, fontsize=9, fontfamily='monospace')
for tick in ax.get_xticklabels():
    tick.set_color(FG)
save('images/feat_price_segment.png')

# ── 6. house_age — log₁₀ ─────────────────────────────────────
fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG)
base_ax(ax)
log_age = np.log10(df['house_age'].clip(lower=1))
ax.hist(log_age, bins=40, color=ACCENT, alpha=0.85, edgecolor='none')
ax.set_title('log₁₀(house_age) — nach Transformation', color=FG, fontsize=12, pad=10)
ax.set_xlabel('log₁₀(Jahre)', color=SOFT, fontsize=9)
ax.set_ylabel('Häufigkeit', color=SOFT, fontsize=9)
skew = log_age.skew()
ax.text(0.97, 0.95, f'Skew: {skew:.2f}', transform=ax.transAxes,
        ha='right', va='top', color=WARM, fontsize=9, fontfamily='monospace')
save('images/transform_house_age_log.png')

# ── 7. price_per_sqft — log₁₀ ───────────────────────────────
fig, ax = plt.subplots(figsize=(7, 4), facecolor=BG)
base_ax(ax)
log_psf = np.log10(df['price_per_sqft'].clip(lower=0.01))
ax.hist(log_psf, bins=60, color=WARM, alpha=0.85, edgecolor='none')
ax.set_title('log₁₀(price_per_sqft) — nach Transformation', color=FG, fontsize=12, pad=10)
ax.set_xlabel('log₁₀($/sqft)', color=SOFT, fontsize=9)
ax.set_ylabel('Häufigkeit', color=SOFT, fontsize=9)
skew = log_psf.skew()
ax.text(0.97, 0.95, f'Skew: {skew:.2f}', transform=ax.transAxes,
        ha='right', va='top', color=WARM, fontsize=9, fontfamily='monospace')
save('images/transform_price_per_sqft_log.png')

print('\nAlle 7 Bilder erfolgreich generiert.')
