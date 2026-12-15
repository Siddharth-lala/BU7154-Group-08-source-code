# What Predicts Successful Airbnb Bookings?
### Initial traction, review accumulation and the selective value of text: evidence from Chicago and Florence

**BU7154 Foundations of Business Analytics · Group 8**
MSc Business Analytics and AI for Management · Trinity Business School

This repository holds the code, executed-notebook evidence, verified outputs and validation records for Group 8's Airbnb project. The academic report, video and slides are submitted separately.

---

## Contents
1. [Research question](#1-research-question)
2. [Data](#2-data)
3. [Methodology](#3-methodology)
4. [Repository structure](#4-repository-structure)
5. [Software requirements](#5-software-requirements)
6. [How to reproduce the analysis](#6-how-to-reproduce-the-analysis)
7. [Translation and cached outputs](#7-translation-and-cached-outputs)
8. [GenAI coding and human validation](#8-genai-coding-and-human-validation)
9. [Key findings](#9-key-findings)
10. [Where to find the outputs](#10-where-to-find-the-outputs)
11. [Reproducibility, verification and limitations](#11-reproducibility-verification-and-limitations)
12. [Use of AI assistance](#12-use-of-ai-assistance)
13. [Data licence and privacy](#13-data-licence-and-privacy)
14. [References](#14-references)

---

## 1. Research question
Which host and listing characteristics are associated with successful Airbnb bookings, and do predictors published for many cities still hold in current data?

Airbnb does not publish bookings, so the outcome is the **number of guest reviews**, an observable but imperfect proxy (Biswas et al., 2020; Sengupta et al., 2021). A review can only follow a stay, but many guests never write one. Every result is therefore an association with reviews, never a statement about bookings, occupancy or revenue, and never a causal effect.

| Goal | Question |
|---|---|
| G1 | Which host, property and price characteristics are associated with review counts, and do published predictors replicate? |
| G2 | Does listing and review text add explanatory value, including translated reviews and LLM-coded features, and are these measures reliable enough to use? |
| G3 | Which predictors matter for receiving a first review, and which for accumulating reviews afterwards? |
| G4 | How do an English-speaking market (Chicago) and a non-English-speaking market (Florence) compare? |

## 2. Data
Inside Airbnb detailed files `listings.csv.gz` and `reviews.csv.gz`, snapshot of **19 September 2026**, analysed in full (no subsampling).

| | Chicago | Florence | Total |
|---|---:|---:|---:|
| Listings | 8,695 | 13,571 | 22,266 |
| Reviews | 566,844 | 1,159,216 | 1,726,060 |
| Listings never reviewed | 16.5% | 9.4% | |
| Review comments not in English | 4.6% | 34.9% | |

The raw files are **not** in this repository; [`data/README.md`](data/README.md) explains how to obtain them and where to put them. The recorded download date is 23 October 2026 for both cities (the Florence date is still being confirmed by the group).

## 3. Methodology
The notebook follows the professor's Guided notebook (Settings, Cells 1–20, Extension). The main stages are:

| Stage | What is done | Why |
|---|---|---|
| Preparation | Reviews aggregated to one row per listing and **left-joined**; zero-review listings kept | Unreviewed listings are the "no first review yet" outcome; an inner join would drop them |
| Missing prices | City median plus a `price_missing` flag (14.3% / 10.5% missing) | Missing prices sit mainly on inactive listings; deleting them would bias the sample |
| Language | `py3langid` labels every comment; NLLB-200 translates a random sample of 500 Florence reviews | VADER reads English only; translation quality is checked by machine rules and a person |
| Text analytics | VADER sentiment and dictionary text measures (length, LIX readability, promotional wording) | Transparent baseline for what text adds |
| GenAI | An LLM coded 300 descriptions and 300 reviews per city; 120 blind human annotations and 21 translation checks validate the codes | AI codes become measurements, so their reliability must be shown |
| Model choice | Poisson vs Negative Binomial (NB2), host-clustered SEs, LR test of α = 0, Cameron–Trivedi test | Review counts are severely over-dispersed (variance ≈ 175–186 × mean) |
| Models | **A** structured predictors · **A+** + conventional text · **B** reviewed listings + guest-side variables | B's variables exist only after reviews accrue (outcome-adjacent), so B describes accumulation |
| Robustness | Priced listings only; no 21+ hosts; no shared review ids; last-12-month outcome; OLS log(1 + y) | Results should not hinge on one choice; robustness does not establish causality |
| Hurdle | Logit for any review (odds ratios) + zero-truncated NB for the count (IRRs) | First traction and accumulation can differ; ORs and IRRs are never compared as magnitudes |
| Cross-city | Natural-unit coefficients, z-tests of differences, Holm adjustment over 8 predictors, pooled interaction model | One SD differs between cities; significance in one city is not a test of difference |

Continuous predictors are standardised **within each city** (`_z` = per 1 SD), so IRRs are comparable across predictors within a city.

## 4. Repository structure
```
BU7154-Group-08-code/
├── README.md                          this file
├── BU7154_Group08_Airbnb.ipynb        the notebook, documented edition (stored outputs from the 13 Dec 2026 run)
├── requirements.txt                   package versions recorded by the final run
├── .gitignore
├── notebooks/
│   └── BU7154_Group08_Airbnb_FINAL_executed_2026-12-13.ipynb   untouched executed notebook (evidence)
├── results/                           definitive results package Group8_results_20261213_0913
│   ├── MASTER_FINDINGS_SUMMARY.md     every headline number, read from the saved tables
│   ├── Chicago/  Florence/            tables by topic, figures, run_status.csv, outputs_manifest.csv
│   ├── cross_city/                    natural-unit comparison, Holm tests, pooled model, forest plot
│   └── EXCLUDED_FILES.csv             files left out (listing/review-level data), with SHA-256 checksums
├── validation/
│   ├── coded_samples/                 AI-coded samples, completed blind human coding, translation checks (contain review texts)
│   ├── agreement_recomputation/       independent recomputation of every kappa
│   └── supplementary_checks/          translation-omission flags, Model A+ decomposition, reweighted prevalences
├── scripts/                           verification, recomputation and report-figure scripts
├── documentation/                     technical verification, translation provenance, cell map, audit, coding protocol
└── data/README.md                     how to obtain the raw data and the expected folder layout
```

## 5. Software requirements
The analysis ran in **Google Colab** (Python 3.13.18). Versions recorded by the final run are in [`requirements.txt`](requirements.txt) and `results/<City>/<City>_package_versions.json`:

| Package | Version | Used for |
|---|---|---|
| pandas / numpy / scipy | 2.2.3 / 2.4.6 / 1.16.3 | data handling, tests |
| statsmodels | 0.15.0 | Poisson, NB2, logit, zero-truncated NB, OLS, VIF, Holm |
| matplotlib | 3.10.0 | figures |
| py3langid | 0.4.0 | language detection (installed by the Settings cell if missing) |
| vaderSentiment | 3.3.2 | sentiment (installed by the Settings cell if missing) |
| scikit-learn | not recorded (Colab default) | Cohen's kappa |
| transformers / torch | 5.24.0 / 2.14.1+cu130 | NLLB-200 translation, Florence only, GPU |

**CPU vs GPU.** Every step runs on CPU except new NLLB-200 translations, which need a GPU (Colab T4) and a one-off model download of about 2.5 GB. If the cached translations are supplied (see section 7), Florence also runs on CPU.

## 6. How to reproduce the analysis
1. **Get the data** and lay out Google Drive exactly as in [`data/README.md`](data/README.md): `MyDrive/airbnb_project/<City>/listings.csv.gz`, `reviews.csv.gz` and `genai_archive/` (copy the eight files per city from `validation/coded_samples/<City>/genai_archive/`).
2. Open `BU7154_Group08_Airbnb.ipynb` in Colab (File → Upload notebook). Runtime → Change runtime type → **T4 GPU**.
3. **Chicago:** in the Settings cell set `CITY = "Chicago"`, `DATA_MODE = "full"`, then Runtime → **Run all** and authorise Google Drive (about 10–15 minutes).
4. **Florence:** set `CITY = "Florence"` and **Run all** again (about 15–25 minutes; longer if translations are not cached).
5. **Cross-city results:** the Extension cell and the Results package run automatically at the end of the Florence pass, once both cities have completed in the same data mode. The ZIP `Group8_results_<date>.zip` is saved to `MyDrive/airbnb_project/`.
6. **Check the run:** `<City>/group8_final/<City>_run_status.csv` lists every step as completed, skipped, pending or failed; `<City>_outputs_manifest.csv` describes every file.

Outside Colab, set `G8_ROOT_FULL` to the folder containing `Chicago/` and `Florence/`, and install the packages in `requirements.txt`. Raw files are only read; all outputs go to `<City>/group8_final/`. The seed `BU7154G08` fixes every random draw, so a rerun on the same snapshot reproduces the samples.

## 7. Translation and cached outputs
- A simple random sample (seed `BU7154G08`) of **500** distinct non-English Florence reviews of 3+ words, from a pool of 357,237, was translated with `facebook/nllb-200-distilled-600M` on **5 December 2026**. Outcome: **498 complete and unflagged, 1 flagged as defective (T0202), 1 in an unsupported language.**
- To make a rerun reuse these translations instead of re-translating, place `validation/coded_samples/Florence/translation/Florence_translated_sample.csv` in `MyDrive/airbnb_project/Florence/group8_final/`. Rows are reused only if row key, review id and original text all match.
- The final run (13 December 2026) reused the cached translations. Because the code writes model metadata only when it translates, the 13 December log lacks the tool fields. The corrected log `results/Florence/translation/Florence_translation_log_CORRECTED.json` restores them, and the original run log is in `documentation/translation_provenance/`. See [`documentation/TRANSLATION_PROVENANCE.md`](documentation/TRANSLATION_PROVENANCE.md).
- Other expensive steps (language detection, VADER scoring) are cached in Drive and reused only when their inputs are byte-identical.

## 8. GenAI coding and human validation
- **AI coding (archived, never regenerated):** a teammate used Claude (`claude-opus-5-5`, 20 November 2026) with the module handout's codebook to code 300 listing descriptions (150 reviewed, 150 never reviewed) and 300 reviews per city: 1,200 AI-coded items. The notebook (Cell 14b) uses an item only after its id and text match the current data exactly.
- **Human validation:** one group member coded 30 descriptions and 30 reviews per city **blind** to the AI codes (120 annotations; protocol in [`documentation/GENAI_HUMAN_CODING_INSTRUCTIONS_2026-12-04.md`](documentation/GENAI_HUMAN_CODING_INSTRUCTIONS_2026-12-04.md)) and rated 21 translations. That makes **141 manual validation observations**. Human labels were not generated or edited by AI.
- **Files:** `validation/coded_samples/<City>/genai_archive/` holds the blind samples, AI codes, keys and completed human sheets; `blank_hand_sheets/` holds the sheets as issued, so you can check that no text was altered.
- **Agreement:** computed in the notebook (Cell 14d) and recomputed independently by `scripts/validate_recompute.py`. Every kappa matches; see `validation/agreement_recomputation/`.

## 9. Key findings
All figures are from `results/` (13 December 2026 run).

- **Model choice:** Negative Binomial beats Poisson by a wide margin (AIC 81,028 vs 745,866 in Chicago; 137,274 vs 1,282,476 in Florence). The hurdle model fits best on AIC and BIC (in-sample).
- **Model A (IRR, Chicago / Florence):** Superhost 1.47 / 1.97; host tenure (per SD) 1.55 / 1.74; amenities 1.25 / 1.37; host portfolio size 0.49 / 0.80; missing price 0.30 / 0.53; log price 1.08 (n.s.) / 0.82.
- **Two stages (hurdle):** Superhost status (OR 2.05 / 3.99) and amenities (OR 1.98 / 2.13) are most strongly associated with receiving a first review; both stay significant, but smaller, for accumulation (IRR 1.37 / 1.85 and 1.11 / 1.26). Host portfolio size matters at both stages in Chicago but only for accumulation in Florence.
- **Lifetime vs recent:** host tenure is positive for lifetime reviews but negative for reviews in the last 12 months (0.82 / 0.91). Tenure is a host-level measure, not listing age.
- **Cities:** only the price elasticity differs significantly (Florence −0.35 vs Chicago +0.11, n.s.; Holm p = 0.0005).
- **Conventional text:** adds fit in Chicago (ΔAIC −370, ΔBIC −306) but not by BIC in Florence (ΔAIC −57, ΔBIC +18).
- **GenAI:** complaint detection agreed almost perfectly with the human coder (κ 1.00 / 0.89; 59 of 60 reviews). Of the 16 reviews in which the human coder found a concrete problem, the LLM flagged 15; VADER scored only one of them as negative. Complaint topics matched in only 9 of 15. Long-stay, caveat and template codes agreed poorly, so they are not interpreted even where significant.
- **Translation:** the 20 randomly selected translations averaged 4.65/5 for adequacy (human checker). A separate AI-assisted audit, not part of the human ratings, found that 4 of those 20 dropped a short positive sentence.

## 10. Where to find the outputs
| Looking for | File |
|---|---|
| All headline numbers in one place | [`results/MASTER_FINDINGS_SUMMARY.md`](results/MASTER_FINDINGS_SUMMARY.md) |
| Did every step run? | `results/<City>/<City>_run_status.csv` |
| What is every file? | `results/<City>/<City>_outputs_manifest.csv` |
| Model A, A+, B, hurdle tables | `results/<City>/model_tables/` |
| Robustness | `results/<City>/robustness/`, `results/cross_city/cross_city_robustness.csv` |
| City comparison (Holm) | `results/cross_city/cross_city_model_A_natural_units.csv`, `cross_city_model_A_forest.png` |
| GenAI analysis and validation | `results/<City>/genai_analysis/`, `validation/agreement_recomputation/` |
| Translation | `results/Florence/translation/`, `validation/coded_samples/Florence/translation/` |
| Figures | `results/<City>/figures/` |
| Variable definitions | `results/<City>/datasets/<City>_variable_definitions.csv` |

## 11. Reproducibility, verification and limitations
**What was verified** (details in [`documentation/TECHNICAL_VERIFICATION.md`](documentation/TECHNICAL_VERIFICATION.md)):
- The documented notebook passes Jupyter schema validation. All 27 code cells have **identical abstract syntax trees** to the executed notebook (only comments and 17 helper docstrings were added), and every stored output and execution count is unchanged. It was not re-executed, because no executable statement changed.
- The stored notebook outputs are from the Florence pass of the final run; Chicago's outputs are in `results/Chicago/`.
- The human-validation agreement was recomputed from the raw coded files in this repository and matches the notebook exactly.
- The Florence translations are byte-identical in the 5 December and 13 December results packages.

**Limitations**
- Reviews proxy bookings imperfectly; all results are cross-sectional associations, and Superhost status and price partly reflect past demand.
- Host tenure is not a direct measure of listing exposure.
- Fit statistics are in-sample; no out-of-sample prediction was tested.
- GenAI validation rests on one human coder and 30 items per task and city; complaint validation used English-original reviews.
- Translation covers a 500-review sample, and machine translation can silently omit sentences.
- Exact reproduction needs the 19 September 2026 snapshot; Inside Airbnb replaces files with each new snapshot, so later downloads will differ.

## 12. Use of AI assistance
Generative AI was used in two distinct ways.
1. **As a research instrument:** Claude coded the GenAI samples (section 8), and NLLB-200, a machine-translation model, translated the Florence sample. Both were validated against human judgement before use.
2. **As an assistant:** ChatGPT and Claude helped the group plan the analysis, develop and debug the notebook code, audit the outputs, draft documentation (including this README, the code comments and the verification scripts) and assisted in preparing the report and slides.

All numerical results come from running the notebook on the actual data. Human validation labels were produced by a group member, not by AI. The group reviewed the AI-assisted material and takes responsibility for it. The report's generative-AI statement gives the full account.

## 13. Data licence and privacy
Inside Airbnb data are published under the **Creative Commons Attribution 4.0** licence, and Inside Airbnb asks users not to republish the data. This repository therefore excludes the raw files and all listing- and review-level datasets (`results/EXCLUDED_FILES.csv`). `validation/coded_samples/` and three tables in `validation/agreement_recomputation/` (`*_disagreements.csv`, `*_review_topic_comparison.csv`, `translation_checks.csv`) still contain review and description texts. Some also contain listing ids or the coder's name. They are kept because they are the evidence of human validation. 

Data source: Inside Airbnb (2026) Chicago, Illinois, United States and Florence, Toscana, Italy: listings and reviews, compiled 19 September 2026 [Data set]. https://insideairbnb.com/get-the-data/

## 14. References
- Biswas, B., Sengupta, P. and Chatterjee, D. (2020) 'Examining the determinants of the count of customer reviews in peer-to-peer home-sharing platforms using clustering and count regression techniques', *Decision Support Systems*, 135, 113324.
- Cameron, A.C. and Trivedi, P.K. (2013) *Regression Analysis of Count Data*. 2nd edn. Cambridge: Cambridge University Press.
- Hutto, C.J. and Gilbert, E. (2014) 'VADER: a parsimonious rule-based model for sentiment analysis of social media text', *Proceedings of the International AAAI Conference on Web and Social Media*, 8(1), pp. 216–225.
- NLLB Team (2024) 'Scaling neural machine translation to 200 languages', *Nature*, 630(8018), pp. 841–846.
- Sengupta, P., Biswas, B., Kumar, A., Shankar, R. and Gupta, S. (2021) 'Examining the predictors of successful Airbnb bookings with hurdle models: evidence from Europe, Australia, USA and Asia-Pacific cities', *Journal of Business Research*, 137, pp. 538–554.
