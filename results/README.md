# Results: `Group8_results_20261213_0913`

The definitive outputs of the final full-data run (13 December 2026), as packaged by the notebook's *Results package* cell. Start with [`MASTER_FINDINGS_SUMMARY.md`](MASTER_FINDINGS_SUMMARY.md), then each city's `run_status.csv` and `outputs_manifest.csv`. `README.txt` is the package's own readme.

| Folder | Contents |
|---|---|
| `<City>/model_tables/` | Model A (Poisson and NB), A+, B and hurdle estimates; fit comparisons |
| `<City>/robustness/` | OLS comparison, robustness re-fits, Model B sensitivities |
| `<City>/descriptives/`, `figures/` | Outcome summary, feature summaries, first-look, Model A and hurdle figures |
| `<City>/text_analysis/`, `genai_analysis/` | Conventional text variables; GenAI models, complaints vs VADER, validation agreement |
| `<City>/data_quality_and_validation/` | Data log, brief-variable check, imputation log, shared review ids |
| `<City>/datasets/` | Variable definitions (the analysis datasets themselves are excluded, see below) |
| `Florence/translation/` | Language summary, translation log (original and corrected), status and sentiment comparisons |
| `cross_city/` | Natural-unit comparison with Holm-adjusted tests, pooled interaction model, forest plot |

**Integrity.** All 128 files here are byte-identical to the package (`SHA256SUMS.csv`). Three files were added and are not part of the package: this README, `EXCLUDED_FILES.csv` and `Florence/translation/Florence_translation_log_CORRECTED.json` (see `documentation/TRANSLATION_PROVENANCE.md`).

**Excluded from the package copy** (`EXCLUDED_FILES.csv` gives sizes and SHA-256 checksums so the originals can be verified):
- the two listing-level analysis datasets and the two review-level sentiment files: Inside Airbnb asks users not to republish its data, and the notebook regenerates them;
- `Florence_translated_sample.csv` and `Florence_translation_manual_check.csv`, which contain review texts and are in `validation/coded_samples/Florence/translation/` instead.
