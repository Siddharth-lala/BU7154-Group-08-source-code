# Validation evidence

| Folder | Contents |
|---|---|
| `coded_samples/<City>/genai_archive/` | The frozen GenAI samples used by the notebook: blind texts (`*_blind.csv`), AI codes (`*_coded.csv`), id keys (`*_key.csv`) and the **completed blind human coding** (`*_hand_desc.csv`, `*_hand_review.csv`, 30 rows each, one coder) |
| `coded_samples/<City>/blank_hand_sheets/` | The human sheets as issued before coding, to show that no id or text was changed |
| `coded_samples/Florence/translation/` | The 500-review NLLB-200 translation sample, and the human check sheet (21 rows: 20 random translations and the purposively included defective translation T0202) |
| `agreement_recomputation/` | Output of `scripts/validate_recompute.py`: agreement, Cohen's kappa with bootstrap CIs, disagreement listings, depth cross-tabs, integrity checks (`checks.json`) |
| `supplementary_checks/` | Output of `scripts/group8_supplementary_checks.py` (run on the 5 December 2026 package, whose datasets are byte-identical to 13 December): heuristic translation-omission flags, omission-adjusted sentiment, Model A+ decomposition, reweighted GenAI prevalences |

**Who did what.** The AI codes were produced by Claude (`claude-opus-5-5`), run by a teammate on 20 November 2026. The human codes and translation ratings were entered by one group member, blind to the AI codes, following `documentation/GENAI_HUMAN_CODING_INSTRUCTIONS_2026-12-04.md`. No human label was generated or edited by AI. Agreement statistics were computed by the notebook (Cell 14d) and recomputed by the script; the two match exactly.

**Counts.** 1,200 AI-coded items (300 descriptions + 300 reviews per city); 120 blind human annotations (30 + 30 per city); 21 translation checks; 141 manual validation observations in total.

**Privacy.** `coded_samples/` and the disagreement, topic-comparison and translation-check tables in `agreement_recomputation/` contain Airbnb listing descriptions and guest review texts; some also contain listing ids or the coder's name. Keep the repository private (see the main README, section 13).
