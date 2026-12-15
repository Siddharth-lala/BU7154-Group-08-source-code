> **Archived document.** These are the instructions issued to the human coder on 4 December 2026, before coding began. They are kept unchanged as evidence of the blind-coding protocol. The coding has since been completed (see `validation/`); references to PROVISIONAL outputs describe the state before completion.

# Human validation of the GenAI coding — instructions for Group 8

**Why:** the professor requires at least 30 descriptions and 30 reviews to be hand-coded, with agreement with the AI coding reported. Until this is done, every GenAI result in the notebook is labelled PROVISIONAL.

**Time:** about 45 minutes per sheet. There are 4 sheets (2 per city), so two people could share them.

## Rules
1. **Code blind.** Never open any `*_coded.csv` file before you have finished. Use only the text in your sheet.
2. Do **not** edit, sort, delete or add rows. Do **not** change `code_id`, `title`, `description` or `text`.
3. Fill every label cell. A blank is treated as "not coded", never as 0.
4. Put your name in `coder`. Use `notes` for doubts, and for anything the codebook does not cover (especially Florence: Italian text, topics missing from the list).
5. Open the CSV in Google Sheets, fill it in, then File → Download → CSV. Keep **exactly the same file name** and replace the file in `MyDrive/airbnb_project/<City>/genai_archive/`.

## Sheet 1: `<City>_genai_hand_desc.csv` (title + description of a listing)
| Column | What to enter |
|---|---|
| `topics` | Codes of every topic mentioned, separated by `;` (e.g. `L;T;S`), or `NONE`. **L** location/neighbourhood · **T** transport/access · **S** space, rooms, beds · **K** kitchen/food · **W** work/Wi-Fi/TV · **P** parking/car · **O** outdoor space/views · **H** host household/pets · **R** rules/restrictions · **G** guest type ("perfect for couples") |
| `template` | 1 if it contains a generic, Airbnb-suggested sentence such as "Keep it simple at this peaceful and centrally-located place" (including reworded versions); else 0 |
| `template_only` | 1 if that template sentence is the whole description; else 0 |
| `caveat` | 1 if it honestly states a limitation ("no lift", "street noise", "no window"); else 0 |
| `host_on_site` | 1 if the host or their household lives in the property; else 0 |
| `operator` | 1 if written as a company, brand or managed block ("our units", "our collection"); else 0 |
| `long_stay` | 1 if aimed at long stays or rentals ("monthly", "1 year", "flexible rental"); else 0 |
| `depth` | 1–5. **1** = generic or promotional, nothing a guest could check · **3** = one or two concrete details (rooms, a named area) · **5** = several concrete details (named places, routes and times, beds, facilities). Use 2 and 4 for in-between. |

Use only what is in the text; do not guess.

## Sheet 2: `<City>_genai_hand_review.csv` (one guest review)
| Column | What to enter |
|---|---|
| `complaint` | **0** = no concrete problem · **1** = a minor problem inside an otherwise positive review · **2** = a serious problem (guest left early, or the review is mainly negative). Count only problems stated in the text, not general hedges. |
| `topic` | If complaint is 1 or 2, one of: noise · broken or missing amenities · location or access · space · cleanliness · temperature · price · misleading listing · host · other. Leave blank if 0. |

## Optional: a second coder
Copy the blank sheet before anyone fills it in, name it `<City>_genai_hand_desc_coder2.csv` (and `..._review_coder2.csv`), and have a different person code it. The notebook then also reports human–human agreement.

## After coding
Rerun the notebook for that city (Settings, then Run all). Cell 14d saves agreement, Cohen's kappa with a bootstrap 95% CI, and how many cases the human and the AI each flagged (`<City>_genai_validation_desc.csv`, `_review.csv`). The GenAI outputs then switch from PROVISIONAL to "human validation completed".
