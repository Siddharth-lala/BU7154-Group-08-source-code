"""Report Figure 4: combined two-city hurdle figure, drawn from the verified hurdle tables.

Run from the repository root: python scripts/report_figures/fig_hurdle_combined.py
Reads results/<City>/model_tables/<City>_model_hurdle.csv; writes fig_hurdle_both.png in the working folder.
Written with AI assistance (Claude) for the report; it only redraws saved estimates."""
import os
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'results')
COL = {'Chicago': '#257de0', 'Florence': '#f47230'}
labels = {'superhost': 'Superhost (yes vs no)', 'host_years_z': 'Host tenure (+1 SD)', 'log_host_listings_z': 'Host listings, log (+1 SD)',
          'accommodates_z': 'Capacity (+1 SD)', 'n_amenities_z': 'Amenities (+1 SD)', 'entire_home': 'Entire home (yes vs no)',
          'log_price_z': 'Log price (+1 SD)', 'price_missing': 'Price missing (yes vs no)'}
order = list(labels)
data = {c: pd.read_csv(f'{R}/{c}/model_tables/{c}_model_hurdle.csv', index_col=0).loc[order] for c in COL}

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
fig, axes = plt.subplots(1, 2, figsize=(11, 5.0), sharey=True)
panels = [('Part 1 odds ratio', 'P1 CI low', 'P1 CI high', 'Part 1 p', 'Part 1: odds of a first review (odds ratio)'),
          ('Part 2 IRR', 'P2 CI low', 'P2 CI high', 'Part 2 p', 'Part 2: reviews once reviewed (IRR)')]
y = np.arange(len(order))[::-1]
for ax, (est, lo, hi, p, title) in zip(axes, panels):
    for k, (c, df) in enumerate(data.items()):
        off = 0.15 if k == 0 else -0.15
        e, l, h = df[est].values, df[lo].values, df[hi].values
        sig = np.array([str(v).startswith('<') or float(v) < 0.05 for v in df[p].values])
        ax.errorbar(e, y + off, xerr=[e - l, h - e], fmt='none', ecolor=COL[c], elinewidth=2, capsize=3)
        ax.scatter(e[sig], (y + off)[sig], s=55, color=COL[c], zorder=3, label=f'{c} (filled: p < 0.05)')
        ax.scatter(e[~sig], (y + off)[~sig], s=55, facecolor='white', edgecolor=COL[c], linewidth=2, zorder=3)
    ax.axvline(1, color='#191919', lw=1)
    ax.set_xscale('log')
    ticks = [0.2, 0.5, 1, 2, 5]
    ax.set_xticks(ticks); ax.set_xticklabels([str(t) for t in ticks]); ax.minorticks_off()
    ax.set_xlim(0.18, 7.5)
    ax.set_title(title, fontsize=11)
    ax.grid(axis='x', color='#eeeeee'); ax.set_axisbelow(True)
    for s in ['top', 'right']:
        ax.spines[s].set_visible(False)
    ax.set_xlabel('Ratio (log scale), 95% CI, host-clustered')
axes[0].set_yticks(y); axes[0].set_yticklabels([labels[v] for v in order])
axes[0].legend(loc='lower right', frameon=False, fontsize=9)
fig.suptitle('Hurdle model: what wins the first review vs what drives accumulation (Chicago n = 8,695; Florence n = 13,571)', fontsize=11.5)
fig.tight_layout()
fig.savefig('fig_hurdle_both.png', dpi=200)
print('saved')
