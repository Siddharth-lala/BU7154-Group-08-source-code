# Technical verification of the final code submission
*Prepared 15 December 2026 for the GitHub submission. Prepared with AI assistance (Claude); the checks below are reproducible with the scripts in `scripts/`.*

## 1. The artefacts and what each one shows
| Artefact | File | Status |
|---|---|---|
| Executed notebook | `notebooks/BU7154_Group08_Airbnb_FINAL_executed_2026-12-13.ipynb` | Unmodified file from the final full-data run of 13 December 2026. Its stored outputs are from the Florence pass (execution counts 29–55); the Chicago pass ran first the same morning (run manifests: Chicago 08:58:56, Florence 09:06:11). |
| Documented edition | `BU7154_Group08_Airbnb.ipynb` | Same code with added Markdown, comments and docstrings; stored outputs copied unchanged. **Not re-executed.** |
| Results package | `results/` (`Group8_results_20261213_0913`) | Produced by the final run. All 128 included files are byte-identical to the package (`results/SHA256SUMS.csv`); 6 row-level or text-level files are listed in `results/EXCLUDED_FILES.csv`. |
| Earlier audit | `documentation/audit/Group8_Final_Verified_Analytical_Findings_and_Audit_2026-12-13.pdf` | AI-assisted verification audit of the 13 December package (prepared with Claude). It found that the analysis datasets and every model, robustness, hurdle and cross-city table were byte-identical to the 5 December run, and that every kappa reproduced. This document relies on it for those findings and does not repeat them. |

## 2. What changed in the documented edition
- **Added:** 15 Markdown cells. These are a title page with objectives and data, a notebook map of 18 stages, run instructions with execution evidence and limitations, and 12 short *Group 8 guide* cells explaining the purpose, rationale, outputs and assumptions of each stage.
- **Comments:** a *Group 8 guide* header block (purpose, inputs, outputs, note) at the top of each of the 27 code cells, plus 11 targeted inline comments (left join, missing price, host tenure, standardisation, clustering, flag rule, recent outcome, truncated-NB interpretation, Holm, kappa edge cases, sampling threshold): 220 comment lines in total.
- **Docstrings:** added to 17 helper functions in the Settings cell that had none (`path`, `read`, `cluster_kw`, `fit_poisson`, …).
- **Edited:** two original *Group 8 note* Markdown cells that still said human validation was "pending" and outputs "PROVISIONAL". A dated status update was appended; the original wording is kept.
- **Not changed:** every executable statement, variable name, formula, seed, sampling rule, data-cleaning rule, model specification, file name and path, the Colab form fields, the order of all original cells, and all stored outputs and execution counts. The professor's headings, hints and *Questions for your report* are untouched.
- **Not done on purpose:** no PEP 8 reformatting, renaming or refactoring of code. Each of these would change verified source for no analytical gain.

## 3. Was executable logic modified?
**No.** The only executable addition is 17 docstrings: string constants placed as the first statement of a function, which Python stores but the notebook never reads.

## 4. Checks performed (15 December 2026)
| # | Check | Method | Result |
|---:|---|---|---|
| 1 | Notebook schema | `nbformat.validate` on both notebooks | Both valid |
| 2 | Code unchanged | Each code cell transformed with IPython's `TransformerManager` (so `%pip` lines parse), parsed with `ast`, docstrings set aside, and `ast.dump` compared (`scripts/verify_notebook_equivalence.py`) | **27 / 27 identical** |
| 3 | Outputs preserved | JSON comparison of every code cell's outputs and execution count | 27 / 27 identical |
| 4 | Colab forms | `#@title` / `#@param` lines compared | Identical; `#@title` is still the first line of Settings |
| 5 | Cell order | Original cell ids in the same order | Preserved; 15 cells added, none removed |
| 6 | Credentials | Pattern scan of every source and output (API keys, tokens, passwords) | None found. The notebook needs no API key: NLLB-200 runs locally, and the GenAI codes are archived files |
| 7 | Human-validation agreement | `scripts/validate_recompute.py` re-run in this repository's layout from the raw coded files | Every kappa equals the notebook's `genai_validation_*` tables; all output tables byte-identical to the 13 December recomputation; human sheets have the issued ids and unaltered texts |
| 8 | Translation sample | SHA-256 of `Florence_translated_sample.csv` in the 5 December package, the 13 December package and the Drive folder | Identical (`d71440f5…fde084`) |
| 9 | Results copy | SHA-256 of every file copied into `results/` against the package | 128 / 128 identical |
| 10 | Human sheets in Drive vs validation set | File and content comparison | Identical (the folder `validation_backup_20261213_085741/` is an earlier, superseded copy and is excluded) |
| 11 | Report-figure scripts | Executed from the repository layout | Both run and write their figures |
| 12 | Required stages present | Notebook map against the 18 required stages; run status of the final run | All present; every step "completed" in both cities (`results/<City>/<City>_run_status.csv`) |

Reproduce check 2 with:
```
python scripts/verify_notebook_equivalence.py notebooks/BU7154_Group08_Airbnb_FINAL_executed_2026-12-13.ipynb BU7154_Group08_Airbnb.ipynb
```
The full report of that run is `documentation/equivalence_report.json`.

## 5. Was numerical equivalence established?
Yes, **by construction rather than by re-execution**. The documented edition executes exactly the same statements as the notebook that produced `Group8_results_20261213_0913`, with the same inputs and seed, so it would produce the same numbers. Its stored outputs are the original outputs. A static check is not a substitute for running the code, and no claim is made that the documented file itself was executed.

## 6. Is another Colab rerun necessary?
**No.** No executable statement changed, the definitive outputs already exist and were audited, and a rerun would only reproduce them at a cost of about 30–40 minutes of GPU time. A rerun would become necessary only if the code were changed, for example to apply the translation-log fix in `TRANSLATION_PROVENANCE.md`.

## 7. Issues found during this review
| Issue | Type | Action |
|---|---|---|
| Two Group 8 notes still described human validation as pending | Readability | Dated update appended (Markdown only) |
| The printed translation adequacy (4.48/5) includes the purposively added defective case T0202 | Readability | Explained in a guide cell: the 20 random translations average 4.65/5 |
| Cached translation runs write a log without model metadata and with the cache date | Reproducibility (provenance record) | Corrected log supplied; original logs kept; issue and future fix documented; code not changed |
| The audit scripts had absolute paths from the audit workspace | Reproducibility | Repository copies use relative paths (paths only) and were re-run successfully |
| The scikit-learn version is not recorded by the run | Reproducibility | Stated in `requirements.txt` and the README |
| The NLLB model revision is "not reported" by the library | Reproducibility | Stated; the model name and library versions are recorded |
| Substantive statistical defects | — | None found in this review. The previous audit also found none. |

## 8. Files that remain unavailable or are deliberately excluded
- **Raw Inside Airbnb files** (`listings.csv.gz`, `reviews.csv.gz`): the review files were not uploaded for this review, and the raw data are not republished (`data/README.md`). The listings files were present in the Drive upload.
- **Listing- and review-level derived datasets**: excluded from `results/`, with checksums in `results/EXCLUDED_FILES.csv`; the notebook regenerates them.
- **The teammate's GenAI annotation session** (Claude Code, 20 November 2026): only its outputs, the archived coded files, are available. The annotator details in the notebook are as reported by the teammate.
- **`scripts/group8_supplementary_checks.py`** needs the full package, including the excluded analysis datasets. Its outputs (5 December 2026 package, whose datasets are byte-identical to 13 December) are in `validation/supplementary_checks/`.
- **The Florence download date** (23 October vs 20 November 2026) awaits the group's confirmation.

## 9. Remaining limitations
- The documented edition was verified statically, not executed.
- The stored notebook outputs show the Florence pass only; Chicago's are evidenced by `results/Chicago/`.
- Exact reproduction requires the 19 September 2026 snapshot.
- The translation-log behaviour on cached runs remains in the code, documented above.
