# Notebook cell map

Mapping between the executed notebook (`notebooks/BU7154_Group08_Airbnb_FINAL_executed_2026-12-13.ipynb`) and the documented edition (`BU7154_Group08_Airbnb.ipynb`).
Cell positions count every cell (Markdown and code) from 1. Code cells keep their labels, order and execution counts; 15 Markdown guide cells were added, so positions shift.

| Code cell label | Position in executed notebook | Position in documented edition | Execution count | First line |
|---|---:|---:|---:|---|
| Settings | 4 | 8 | 29 | Settings — choose the city, then run this cell first (and again after any restart) |
| Cell 1 | 6 | 10 | 30 | Cell 1: check the two InsideAirbnb files are in Drive |
| Cell 2 | 8 | 12 | 31 | Cell 2: load the listings file (one row per listing) |
| Cell 3 | 11 | 15 | 32 | Cell 3: load the reviews file (one row per review) |
| Cell 4 | 14 | 18 | 33 | Cell 4: share of missing values for every variable in the brief |
| Cell 5 | 17 | 22 | 34 | Cell 5: sample listings if needed, keep their reviews, save to Drive |
| Cell 6 | 19 | 24 | 35 | Cell 6: data log (Cell 9 adds the row counts after aggregation and joining) |
| Cell 7 | 21 | 26 | 36 | Cell 7: a first look at the data |
| Cell 8a | 23 | 29 | 37 | Cell 8a: clean text and detect language (cached safely: reused only if inputs match exactly) |
| Cell 8b (second city only) | 27 | 33 | 38 | Cell 8b (second city only): translate a reproducible random sample of non-English reviews into  |
| Cell 9 | 32 | 39 | 39 | Cell 9: aggregate the reviews to one row per listing and left-join to the listings |
| Cell 10 | 37 | 45 | 40 | Cell 10: build the variables in the brief |
| Cell 11 | 40 | 48 | 41 | Cell 11: which listings have no price? |
| Cell 12 | 44 | 52 | 42 | Cell 12: median number of reviews across bands of four features (descriptive, not a model) |
| Cell 13 | 47 | 56 | 43 | Cell 13: text-mining variables from descriptions, host profiles and reviews |
| Cell 14 | 50 | 59 | 44 | Cell 14: mean log(1 + reviews) with vs without each text feature, within three bands of host te |
| Cell 14b | 54 | 64 | 45 | Cell 14b: verify the frozen GenAI archive against the current data (never regenerate its ids) a |
| Cell 14c | 56 | 66 | 46 | Cell 14c: what the GenAI-coded variables show (exploratory; 300-listing balanced sample, not th |
| Cell 14d | 59 | 69 | 47 | Cell 14d: validate the AI coding against blind human coding (never treats blanks as labels) |
| Cell 15 | 63 | 74 | 48 | Cell 15: prepare the model data |
| Cell 16 | 67 | 79 | 49 | Cell 16: Model A, Poisson vs Negative Binomial (all listings, core features, host-clustered SEs |
| Cell 17 | 71 | 83 | 50 | Cell 17: Model A+, adding the Step 4b variables that exist for every listing |
| Cell 18 | 75 | 87 | 51 | Cell 18: Model B, reviewed listings only, with the guest-side variables |
| Cell 19 | 79 | 92 | 52 | Cell 19: log-linear alternative (OLS on log(1 + reviews)) and targeted robustness checks of Mod |
| Cell 20 | 83 | 96 | 53 | Cell 20: hurdle model. Part 1 = any review (logit, all listings); part 2 = how many among revie |
| Extension | 87 | 101 | 54 | Extension: comparing the two cities (runs once both cities have completed Cells 1-20 in the SAM |
| Results package | 89 | 104 | 55 | Results package: one ZIP for the team (both cities + cross-city + master findings summary) |

**Added Markdown cells** (documented edition positions): 1, 2, 3, 7, 21, 28, 34, 43, 54, 62, 72, 77, 90, 100, 103.

**Original Markdown cells edited** (a dated status update appended, original text kept): the *Group 8 final analytical notebook* note and the *Group 8 note: GenAI design for the final analysis* (human validation now complete).
