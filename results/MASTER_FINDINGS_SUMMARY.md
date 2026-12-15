# BU7154 Group 8 — Master findings summary (full datasets)
Generated 2026-12-13 09:13 by notebook G8-final-2026-12-04. Every number below is read from the saved output tables in this package. Outcome = number of reviews, a proxy for bookings; all results are cross-sectional associations, not causal effects or booking forecasts. IRR = incidence rate ratio (1.20 = 20% more reviews); _z variables are per 1 standard deviation within the city.

## Chicago
- Data: 8,695 listings, 566,844 reviews (snapshot 2026-09-19); after aggregation and join 8,695 listings; review count matches number_of_reviews for 100.0%; review ids on more than one listing: 2,079.
- Outcome: 16.5% of listings have no review; mean 65.2, variance/mean 175.1 (strong overdispersion).
- Count model choice: NB AIC 81,028 vs Poisson 745,866; alpha = 2.16 (LR test of alpha = 0: p <0.001); predicted zero share Poisson 0.000, NB 0.135, observed 0.165. The NB is preferred.
- Model A (NB, n = 8,695) significant at 5%: price_missing 0.30 (-70%, 95% CI 0.20-0.47, p <0.001); log_host_listings_z 0.49 (-51%, 95% CI 0.35-0.69, p <0.001); n_amenities_z 1.25 (+25%, 95% CI 1.10-1.42, p <0.001); superhost 1.47 (+47%, 95% CI 1.20-1.80, p <0.001); host_years_z 1.55 (+55%, 95% CI 1.40-1.72, p <0.001). Not significant: accommodates_z, entire_home, log_price_z.
- Model A+ (text variables added, same listings): delta AIC -370.1, delta BIC -306.4, joint cluster-robust Wald p <0.001. Significant text variables: log_desc_words_z 1.28 (+28%, 95% CI 1.18-1.39, p <0.001); profile_pic 3.64 (+264%, 95% CI 1.82-7.28, p <0.001).
  - Beyond description length, the other text variables: delta AIC -126.6, Wald p 0.003.
- Model B (reviewed listings, n = 7,260) significant: price_missing 0.63 (-37%, 95% CI 0.56-0.71, p <0.001); avg_words_z 0.82 (-18%, 95% CI 0.76-0.88, p <0.001); review_scores_rating_z 0.90 (-10%, 95% CI 0.81-0.99, p 0.030); share_non_en_z 0.90 (-10%, 95% CI 0.83-0.96, p 0.003); host_years_z 0.94 (-6%, 95% CI 0.89-0.99, p 0.030); accommodates_z 0.96 (-4%, 95% CI 0.92-0.99, p 0.026); review_neg_z 1.08 (+8%, 95% CI 1.03-1.13, p 0.002); review_scores_cleanliness_z 1.17 (+17%, 95% CI 1.09-1.25, p <0.001); superhost 1.19 (+19%, 95% CI 1.09-1.29, p <0.001); log_spread_z 4.48 (+348%, 95% CI 4.05-4.97, p <0.001); sentiment_missing 4.99 (+399%, 95% CI 2.38-10.49, p <0.001). Guest-side variables are measured after reviews accumulate (outcome-adjacent; review spread approximates exposure).
  - Host tenure IRR in Model B: 0.94 with review spread, 1.55 without (tenure partly proxies how long the listing has collected reviews).
- Robustness (priced only; without 21+ hosts; without shared review ids; last-12-month outcome; OLS signs): direction consistent across all count specifications for superhost, log_host_listings_z, accommodates_z, n_amenities_z, entire_home, price_missing; significance counts: superhost 5/5 specs; host_years_z 5/5 specs; log_host_listings_z 5/5 specs; accommodates_z 1/5 specs; n_amenities_z 5/5 specs; entire_home 0/5 specs; log_price_z 0/5 specs; price_missing 4/4 specs.
- Hurdle: both parts: superhost, host_years_z, log_host_listings_z, n_amenities_z, price_missing; first review only: none; count only: accommodates_z; neither: entire_home, log_price_z.
- In-sample fit (AIC): Poisson 745,866, Negative Binomial 81,028, Hurdle (logit + zero-truncated NB) 80,146 -> lowest: Hurdle (logit + zero-truncated NB).
- GenAI description variables (Human validation completed: read with the agreement statistics in Cell 14d): depth_z OR 1.52 (p 0.066, Holm 0.131); host_on_site OR 2.91 (p 0.089, Holm 0.131); operator OR 0.15 (p <0.001, Holm <0.001); long_stay OR 0.30 (p 0.007, Holm 0.035); caveat OR 0.72 (p 0.530, Holm 1.000); template OR 1.09 (p 0.850, Holm 1.000); template_only OR 0.27 (p 0.324, Holm 0.973); breadth_z OR 0.66 (p 0.017, Holm 0.069).
- Hidden complaints: AI coding finds a concrete problem in 53 of 300 reviews; VADER flags 2 as negative; both: 2.
- Human validation (desc): template: agreement 47%, kappa 0.09; template_only: agreement 80%, kappa 0.00; caveat: agreement 80%, kappa 0.29; host_on_site: agreement 100%, kappa 1.00; operator: agreement 90%, kappa 0.75; long_stay: agreement 80%, kappa 0.30; depth (1-5, quadratic-weighted kappa): agreement 40%, kappa 0.66; topic G: agreement 83%, kappa 0.53
- Human validation (review): complaint severity (0-2, linear-weighted kappa): agreement 100%, kappa 1.00; any concrete problem (0 vs 1-2): agreement 100%, kappa 1.00
- Open items: none

## Florence
- Data: 13,571 listings, 1,159,216 reviews (snapshot 2026-09-19); after aggregation and join 13,571 listings; review count matches number_of_reviews for 100.0%; review ids on more than one listing: 5,313.
- Outcome: 9.4% of listings have no review; mean 85.4, variance/mean 185.6 (strong overdispersion).
- Count model choice: NB AIC 137,274 vs Poisson 1,282,476; alpha = 1.71 (LR test of alpha = 0: p <0.001); predicted zero share Poisson 0.000, NB 0.073, observed 0.094. The NB is preferred.
- Model A (NB, n = 13,571) significant at 5%: price_missing 0.53 (-47%, 95% CI 0.46-0.61, p <0.001); log_host_listings_z 0.80 (-20%, 95% CI 0.73-0.88, p <0.001); log_price_z 0.82 (-18%, 95% CI 0.78-0.87, p <0.001); n_amenities_z 1.37 (+37%, 95% CI 1.30-1.44, p <0.001); host_years_z 1.74 (+74%, 95% CI 1.65-1.84, p <0.001); superhost 1.97 (+97%, 95% CI 1.80-2.16, p <0.001). Not significant: accommodates_z, entire_home.
- Model A+ (text variables added, same listings): delta AIC -56.9, delta BIC +18.3, joint cluster-robust Wald p <0.001. Significant text variables: profile_pic 1.78 (+78%, 95% CI 1.38-2.29, p <0.001).
  - Beyond description length, the other text variables: delta AIC -51.4, Wald p <0.001.
- Model B (reviewed listings, n = 12,295) significant: price_missing 0.73 (-27%, 95% CI 0.65-0.80, p <0.001); avg_words_z 0.76 (-24%, 95% CI 0.73-0.79, p <0.001); share_non_en_z 0.84 (-16%, 95% CI 0.81-0.86, p <0.001); log_price_z 0.88 (-12%, 95% CI 0.86-0.91, p <0.001); review_scores_rating_z 0.93 (-7%, 95% CI 0.87-1.00, p 0.044); log_host_listings_z 0.95 (-5%, 95% CI 0.90-1.00, p 0.043); review_scores_cleanliness_z 1.09 (+9%, 95% CI 1.03-1.14, p 0.001); n_amenities_z 1.10 (+10%, 95% CI 1.07-1.13, p <0.001); superhost 1.49 (+49%, 95% CI 1.40-1.59, p <0.001); log_spread_z 3.94 (+294%, 95% CI 3.79-4.10, p <0.001). Guest-side variables are measured after reviews accumulate (outcome-adjacent; review spread approximates exposure).
  - Host tenure IRR in Model B: 0.98 with review spread, 1.58 without (tenure partly proxies how long the listing has collected reviews).
- Robustness (priced only; without 21+ hosts; without shared review ids; last-12-month outcome; OLS signs): direction consistent across all count specifications for superhost, n_amenities_z, log_price_z, price_missing; significance counts: superhost 5/5 specs; host_years_z 5/5 specs; log_host_listings_z 5/5 specs; accommodates_z 1/5 specs; n_amenities_z 5/5 specs; entire_home 1/5 specs; log_price_z 5/5 specs; price_missing 4/4 specs.
- Hurdle: both parts: superhost, host_years_z, n_amenities_z, log_price_z, price_missing; first review only: entire_home; count only: log_host_listings_z; neither: accommodates_z.
- In-sample fit (AIC): Poisson 1,282,476, Negative Binomial 137,274, Hurdle (logit + zero-truncated NB) 136,466 -> lowest: Hurdle (logit + zero-truncated NB).
- Translation: 499 of 500 sampled non-English reviews translated (huggingface, , 2026-12-13); flagged by automatic QA: 1.
  - VADER share positive: English 0.981 vs translated non-English 0.924; VADER on untranslated originals gives 56% exactly-neutral scores (why English-only VADER must not be applied to other languages).
- GenAI description variables (Human validation completed: read with the agreement statistics in Cell 14d): depth_z OR 1.25 (p 0.229, Holm 0.688); host_on_site OR 0.28 (p 0.283, Holm 0.688); operator OR 1.53 (p 0.319, Holm 0.688); long_stay OR 0.20 (p 0.005, Holm 0.025); caveat OR 1.72 (p 0.160, Holm 0.642); template OR 1.94 (p 0.439, Holm 0.877); template_only OR 1.82 (p 0.697, Holm 0.877); breadth_z OR 1.20 (p 0.244, Holm 0.733).
- Hidden complaints: AI coding finds a concrete problem in 50 of 300 reviews; VADER flags 4 as negative; both: 3.
- Human validation (desc): template: agreement 40%, kappa 0.00; template_only: agreement 83%, kappa 0.00; caveat: agreement 83%, kappa 0.24; host_on_site: agreement 100%, kappa nan; operator: agreement 80%, kappa 0.41; long_stay: agreement 93%, kappa 0.00; depth (1-5, quadratic-weighted kappa): agreement 27%, kappa 0.39; topic G: agreement 87%, kappa 0.58
- Human validation (review): complaint severity (0-2, linear-weighted kappa): agreement 97%, kappa 0.91; any concrete problem (0 vs 1-2): agreement 97%, kappa 0.89
- Open items: none

## Chicago vs Florence
Like-for-like comparison in natural units (city-specific NB models; z-test of the coefficient difference, Holm-adjusted):
- superhost (yes vs no): Chicago IRR 1.467 (p <0.001), Florence 1.973 (p <0.001); ratio 1.35 (95% CI 1.08-1.68), difference p (Holm) 0.062.
- entire_home (yes vs no): Chicago IRR 0.801 (p 0.189), Florence 1.039 (p 0.554); ratio 1.30 (95% CI 0.91-1.85), difference p (Holm) 0.450.
- price_missing (yes vs no): Chicago IRR 0.302 (p <0.001), Florence 0.531 (p <0.001); ratio 1.76 (95% CI 1.11-2.79), difference p (Holm) 0.095.
- host_years (per year of tenure): Chicago IRR 1.122 (p <0.001), Florence 1.137 (p <0.001); ratio 1.01 (95% CI 0.98-1.04), difference p (Holm) 0.736.
- log_host_listings (per 1 unit of log(1+host listings)): Chicago IRR 0.699 (p <0.001), Florence 0.865 (p <0.001); ratio 1.24 (95% CI 1.03-1.48), difference p (Holm) 0.099.
- accommodates (per extra guest): Chicago IRR 0.984 (p 0.399), Florence 1.001 (p 0.921); ratio 1.02 (95% CI 0.97-1.07), difference p (Holm) 0.736.
- amenities_10 (per 10 extra amenities): Chicago IRR 1.162 (p <0.001), Florence 1.266 (p <0.001); ratio 1.09 (95% CI 0.99-1.19), difference p (Holm) 0.280.
- Price elasticity of reviews (log_price coefficient, unit-free): Chicago 0.108 (p 0.299), Florence -0.347 (p <0.001); difference p (Holm) <0.001 -> DIFFERS.

## Standing limitations (apply to every result)
- Reviews are a proxy for bookings: not every stay is reviewed, and reviews copied across sibling listings inflate some counts.
- Cross-sectional data: associations only; superhost status, ratings and review spread are partly consequences of past bookings (reverse causation).
- Host tenure is not listing age; no reliable exposure variable exists, so no offset is used.
- Missing prices are not missing at random (Cell 11); the median fill + flag is pragmatic, checked by the priced-only re-fit.
- VADER is English-only and rates ~97% of reviews positive; non-English sentiment is handled by a translated sample only.
- GenAI variables come from one AI annotator on 300 + 300 balanced samples; they are exploratory until human validation is complete.
- Model fit statistics are in-sample; they say nothing about out-of-sample prediction.
- Many coefficients are tested; isolated results with p between 0.01 and 0.05 deserve caution. Holm adjustment is applied to the cross-city differences and within each GenAI variable family.