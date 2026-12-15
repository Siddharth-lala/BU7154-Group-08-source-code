# Scripts
Run every script from the repository root. None of them changes any input file.

| Script | Purpose | Needs |
|---|---|---|
| `verify_notebook_equivalence.py` | Static check that the documented notebook's code, outputs and execution counts are unchanged from the executed notebook | `nbformat`, `IPython` |
| `validate_recompute.py` | Independent recomputation of every human–AI agreement statistic, plus integrity checks of the human sheets and translation checks | `pandas`, `numpy`, `scikit-learn`; files in `validation/coded_samples/` |
| `group8_supplementary_checks.py` | Supplementary checks: translation-omission heuristic, Model A+ decomposition, reweighted GenAI prevalences | The full results package including the excluded datasets: `python scripts/group8_supplementary_checks.py /path/to/Group8_results_20261213_0913` |
| `report_figures/fig_hurdle_combined.py` | Report Figure 4 (two-city hurdle estimates) from `results/` | `pandas`, `matplotlib` |
| `report_figures/fig_reliability.py` | Report Figure 5 (human–AI kappa by variable) | `matplotlib` |

These scripts were written with AI assistance (Claude) during the group's verification work and reviewed by the group. They only re-read or redraw saved results; the analysis itself is in the notebook.
