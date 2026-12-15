"""Report Figure 5: human-LLM agreement (Cohen's kappa) by GenAI variable and city.

The kappa values and bootstrap CIs below are transcribed from validation/agreement_recomputation/
(<City>_desc_agreement_recomputed.csv and <City>_review_agreement_recomputed.csv), which match the
notebook's genai_validation tables. Writes fig_reliability.png in the working folder.
Written with AI assistance (Claude) for the report."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

COL = {'Chicago': '#257de0', 'Florence': '#f47230'}
# label, band, Chicago (k, lo, hi, status), Florence (k, lo, hi, status); status: ok | zero (0 by construction) | undef | single
rows = [
    ('Complaint present (unweighted)', 'S', (1.00, 1.00, 1.00, 'ok'), (0.89, 0.54, 1.00, 'ok')),
    ('Complaint severity (linear-weighted)', 'S', (1.00, 1.00, 1.00, 'ok'), (0.91, 0.62, 1.00, 'ok')),
    ('Operator style (unweighted)', 'S', (0.75, 0.43, 1.00, 'ok'), (0.41, 0.00, 0.76, 'ok')),
    ('Breadth, topic count (quadratic)', 'S', (0.73, 0.55, 0.86, 'ok'), (0.85, 0.77, 0.90, 'ok')),
    ('Depth 1–5 (quadratic-weighted)', 'E', (0.66, 0.45, 0.82, 'ok'), (0.39, 0.23, 0.52, 'ok')),
    ('Long-stay orientation', 'I', (0.30, -0.10, 0.71, 'ok'), (0.00, 0, 0, 'zero')),
    ('Caveat', 'I', (0.29, -0.12, 0.68, 'ok'), (0.24, 0.00, 0.65, 'ok')),
    ('Template sentence', 'I', (0.09, 0.00, 0.25, 'ok'), (0.00, 0, 0, 'zero')),
    ('Template only', 'I', (0.00, 0, 0, 'zero'), (0.00, 0, 0, 'zero')),
    ('Host on site', 'I', (1.00, 1.00, 1.00, 'single'), (np.nan, 0, 0, 'undef')),
]
band_col = {'S': '#eaf4ea', 'E': '#fdf3e1', 'I': '#fbe9e7'}
band_lab = {'S': 'Supported for cautious use*', 'E': 'Exploratory', 'I': 'Insufficiently reliable or not assessable'}

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
fig, ax = plt.subplots(figsize=(9.6, 5.6))
n = len(rows); y = np.arange(n)[::-1]
for i, r in enumerate(rows):
    ax.axhspan(y[i] - 0.5, y[i] + 0.5, color=band_col[r[1]], zorder=0, lw=0)
for (lab, band, ch, fl), yy in zip(rows, y):
    for k, (city, v) in enumerate([('Chicago', ch), ('Florence', fl)]):
        off = 0.16 if k == 0 else -0.16
        kap, lo, hi, st = v
        c = COL[city]
        if st == 'ok':
            ax.errorbar(kap, yy + off, xerr=[[kap - lo], [hi - kap]], fmt='o', color=c, ms=6.5, elinewidth=1.8, capsize=2.5, zorder=3)
        elif st == 'zero':
            ax.plot(kap, yy + off, marker='X', color=c, ms=8, zorder=3, ls='none')
            ax.text(kap + 0.03, yy + off, '0 by construction (one coder never positive)', va='center', fontsize=8.6, color='#444444')
        elif st == 'undef':
            ax.plot(0.0, yy + off, marker='o', mfc='white', mec=c, ms=7, mew=1.8, zorder=3, ls='none')
            ax.text(0.03, yy + off, 'undefined: no positive case for either coder', va='center', fontsize=8.6, color='#444444')
        elif st == 'single':
            ax.plot(kap, yy + off, marker='D', mfc='white', mec=c, ms=6.5, mew=1.8, zorder=3, ls='none')
            ax.text(kap - 0.03, yy + off, 'only 1 positive case', va='center', ha='right', fontsize=8.6, color='#444444')
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows])
ax.set_xlim(-0.2, 1.08); ax.axvline(0, color='#888888', lw=0.8)
ax.set_xlabel("Cohen's kappa, human coder vs LLM (bootstrap 95% CI; 30 items per city and task)")
ax.grid(axis='x', color='#e6e6e6'); ax.set_axisbelow(True)
for s in ['top', 'right']: ax.spines[s].set_visible(False)
ax.set_ylim(-0.5, n - 0.5)
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
h = [Line2D([], [], marker='o', color=COL['Chicago'], ls='none', label='Chicago'), Line2D([], [], marker='o', color=COL['Florence'], ls='none', label='Florence')]
h += [Patch(color=band_col[b], label=band_lab[b]) for b in ['S', 'E', 'I']]
ax.legend(handles=h, loc='upper center', bbox_to_anchor=(0.35, -0.13), ncol=3, frameon=False, fontsize=9.5)
fig.tight_layout()
fig.savefig('fig_reliability.png', dpi=200)
print('saved')
