# Florence translation provenance

## Summary
| Item | Value |
|---|---|
| Translation generated | **5 December 2026**, once |
| Model | `facebook/nllb-200-distilled-600M` (Hugging Face; revision not reported by the library) |
| Software | transformers 5.24.0, torch 2.14.1+cu130, CUDA GPU in Google Colab |
| Decoding | beam search, 2 beams; long reviews split into sentence chunks of ≤ 180 tokens (never truncated) |
| Sample | simple random sample, seed `BU7154G08`, of 500 distinct non-English, non-empty Florence reviews of 3+ words (pool 357,237) |
| Outcome | 498 complete and automatically unflagged · 1 complete but flagged as defective (T0202) · 1 unsupported language |
| Final run | 13 December 2026: the saved translations were **reused from cache**; no review was re-translated |
| Human check | 21 rows rated by a group member: 20 random translations (mean adequacy 4.65/5; 19 of 20 rated 4 or 5; tone preserved in 20 of 20) and the purposively included defective T0202 (adequacy 1/5, reported separately) |

## The issue
Cell 8b writes the model metadata (tool, model, library versions, device, decoding, date) to `Florence_translation_log.json` only when it translates **new** rows: the metadata comes from the translation back-end. In the final run all 499 translations were reused, so the back-end never ran. The resulting log (`results/Florence/translation/Florence_translation_log.json`, kept unchanged as generated) therefore:
- shows `date_run: 2026-12-13`, the date of the cached run, not of the translation, and
- omits the tool, model and version fields.

Nothing else is affected. The translated text, the sample, the QA flags and every statistic are unchanged. Each row of `Florence_translated_sample.csv` records its own tool (`facebook/nllb-200-distilled-600M@not reported`) and date (`2026-12-05`); the unsupported-language row has neither.

## Evidence
| Check | Result |
|---|---|
| `Florence_translated_sample.csv` in the 5 Dec package, the 13 Dec package and the project's Drive folder | byte-identical (SHA-256 `d71440f5…fde084`), checked on 15 December 2026 |
| Notebook output of the final run (Cell 8b) | "Reused 499 earlier translations that match this sample exactly … Reviews still to translate: 0" |
| Original translation-run log, 5 December 2026 | `documentation/translation_provenance/Florence_translation_log_2026-12-05_original_run.json`: the full model metadata |
| Per-row provenance in the sample | 499 rows: tool `facebook/nllb-200-distilled-600M@not reported`, date `2026-12-05` |

## Correction
`results/Florence/translation/Florence_translation_log_CORRECTED.json` is the 13 December log with the original run's metadata restored, `date_run` set to 2026-12-05, and two added fields, `provenance_note` and `final_notebook_run_loading_cache: 2026-12-13`. Both the original 13 December log and the 5 December run log are kept unchanged beside it.

## Why the notebook code was not changed
The executed notebook is the evidence of the final run. To keep the documented edition's executable code identical to it (see `TECHNICAL_VERIFICATION.md`), this issue is documented rather than patched. For a future rerun, a minimal fix would be: when every row is reused, rebuild `meta` from the reused rows' `translation_tool` and `translation_date` columns, and record the cache-load date in a separate field. This change would affect the log file only.

## Notes
- The notebook's manual-import fallback (translating with a general-purpose chatbot) was **not** used. Every translation in the sample comes from NLLB-200.
- The "mean adequacy 4.48/5" printed in the notebook averages all 21 checked rows, including T0202. The 20 random translations average 4.65/5.
- A supplementary AI-assisted audit, separate from the human ratings, found that 4 of the 20 random translations silently dropped a short positive sentence. An automatic length rule flagged 85 of 499 translations as probable omissions (`validation/supplementary_checks/florence_translation_omission_flags.csv`). Neither result is a human rating.
