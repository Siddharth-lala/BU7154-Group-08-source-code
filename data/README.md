# Data: how to obtain it and where to put it

The raw Inside Airbnb files are **not** included in this repository: they are large (the group's Drive project folder, raw files included, is about 1.28 GB), and Inside Airbnb asks users not to republish its data. This page explains how to recreate the folder layout the notebook expects.

## 1. Source files
| City | Files | Snapshot |
|---|---|---|
| Chicago, Illinois, United States | `listings.csv.gz`, `reviews.csv.gz` | compiled 19 September 2026 |
| Florence, Toscana, Italy | `listings.csv.gz`, `reviews.csv.gz` | compiled 19 September 2026 |

Download the **detailed** files from the *data* links on https://insideairbnb.com/get-the-data/ (not the plain `listings.csv` / `reviews.csv` summary files). Do not unzip them. Field definitions: Inside Airbnb Data Dictionary, listings v4.7 and reviews v1.

**Exact reproduction needs the 19 September 2026 snapshot.** Inside Airbnb replaces each city's files with every new snapshot. If that snapshot is no longer on the main page, request it through Inside Airbnb's archived-data request form, or ask the group for its copy, which can be shared privately with the marker. A different snapshot runs without errors but gives different numbers.

Expected sizes of the group's copies: Chicago `listings.csv.gz` 5,537,162 bytes; Florence `listings.csv.gz` 7,989,275 bytes. Expected row counts after loading: 8,695 / 13,571 listings and 566,844 / 1,159,216 reviews.

## 2. Folder layout in Google Drive
```
MyDrive/
└── airbnb_project/
    ├── Chicago/
    │   ├── listings.csv.gz
    │   ├── reviews.csv.gz
    │   └── genai_archive/                ← copy from validation/coded_samples/Chicago/genai_archive/
    │       ├── Chicago_genai_desc_blind.csv     Chicago_genai_desc_coded.csv     Chicago_genai_desc_key.csv
    │       ├── Chicago_genai_review_blind.csv   Chicago_genai_review_coded.csv   Chicago_genai_review_key.csv
    │       └── Chicago_genai_hand_desc.csv      Chicago_genai_hand_review.csv    (completed human coding)
    └── Florence/
        ├── listings.csv.gz
        ├── reviews.csv.gz
        ├── genai_archive/                ← copy from validation/coded_samples/Florence/genai_archive/
        └── group8_final/                 (optional, to reuse the 5 Dec 2026 translations)
            └── Florence_translated_sample.csv   ← from validation/coded_samples/Florence/translation/
```
The notebook creates `<City>/group8_final/` and `cross_city_group8_final/` itself, and writes every output there. Raw files are only read.

To also reuse the human translation ratings, copy `validation/coded_samples/Florence/translation/Florence_translation_manual_check.csv` into `Florence/group8_final/`. Without it, the notebook writes a fresh blank check sheet.

## 3. Outside Google Colab
Create the same `airbnb_project/` layout anywhere and set the environment variable `G8_ROOT_FULL` to its path before running the Settings cell.

## 4. Files not uploaded from the project's Drive folder
The Drive project folder (about 1.28 GB) also holds intermediate files that the notebook regenerates: `*_listings_step1.csv.gz`, `*_reviews_step1.csv.gz`, `*_reviews_clean.csv.gz`, `*_listing_level.csv.gz`, `*_features*.csv.gz`, `*_model_data.csv.gz`, `*_analysis_dataset.csv.gz`, `*_review_scores.csv.gz`. It also holds four historical results ZIPs (5 and 13 December 2026) and a pre-final backup of the human sheets (`validation_backup_20261213_085741/`). Only the definitive package `Group8_results_20261213_0913` is in `results/`, without its row-level datasets; their SHA-256 checksums are in `results/EXCLUDED_FILES.csv`.
