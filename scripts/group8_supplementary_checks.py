"""BU7154 Group 8 - supplementary verification of the full-data results package.
Reproduces every number in the verified findings document that is not already in the results ZIP.
Usage (Colab or laptop):  python group8_supplementary_checks.py /path/to/Group8_results_20261205_1439
Needs: pandas, numpy, statsmodels, vaderSentiment.  Writes CSVs next to this script."""
import sys, os, re, json, warnings
import numpy as np, pandas as pd, statsmodels.formula.api as smf
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
warnings.simplefilter("ignore")
B = sys.argv[1]; OUTD = os.path.dirname(os.path.abspath(__file__))

# 1. Probable sentence omissions in the NLLB translations (heuristic, not human validation)
t = pd.read_csv(f"{B}/Florence/translation/Florence_translated_sample.csv", keep_default_na=False, dtype=str)
t = t[t.status.isin(["complete", "complete_flagged"])].copy()
nsent = lambda s: len([x for x in re.split(r"(?<=[.!?。！？])\s+", s.strip()) if len(x.split()) >= 2])
t["sentences_original"], t["sentences_translation"] = t.text.map(nsent), t.text_en.map(nsent)
t["length_ratio"] = t.text_en.str.len() / t.text.str.len()
t["probable_omission"] = ((t.sentences_translation < t.sentences_original) & (t.length_ratio < 0.75)) | (t.length_ratio < 0.5)
an = SentimentIntensityAnalyzer(); t["compound"] = [an.polarity_scores(x)["compound"] for x in t.text_en]
rows = []
for lab, d in [("all translated", t), ("no probable omission", t[~t.probable_omission]), ("probable omission", t[t.probable_omission])]:
    p = (d.compound >= 0.05).mean(); se = np.sqrt(p * (1 - p) / len(d))
    rows.append({"group": lab, "n": len(d), "share_positive": round(p, 4), "CI_low": round(p - 1.96 * se, 4), "CI_high": round(p + 1.96 * se, 4)})
t[["row_key", "lang", "sentences_original", "sentences_translation", "length_ratio", "probable_omission"]].to_csv(f"{OUTD}/florence_translation_omission_flags.csv", index=False)
pd.DataFrame(rows).to_csv(f"{OUTD}/florence_translation_sentiment_omission_adjusted.csv", index=False)
print("Probable omissions:", int(t.probable_omission.sum()), "of", len(t)); print(pd.DataFrame(rows).to_string(index=False))

# 2. Where does the Model A+ improvement come from? (profile_pic vs the other text variables)
out = []
for c in ["Chicago", "Florence"]:
    D = pd.read_csv(f"{B}/{c}/datasets/{c}_analysis_dataset.csv.gz", low_memory=False)
    s = json.load(open(f"{B}/{c}/{c}_model_spec.json")); CORE, TEXT = s["CORE"], s["TEXT"]
    g = pd.factorize(D.host_id)[0]
    def nb(f):
        st = np.append(smf.poisson(f, D).fit(disp=0, maxiter=300).params, 1.0)
        return smf.negativebinomial(f, D).fit(start_params=st, method="newton", maxiter=300, disp=0, cov_type="cluster", cov_kwds={"groups": g})
    fA = "number_of_reviews ~ " + " + ".join(CORE); a = nb(fA)
    for lab, extra in [("+ profile_pic only", ["profile_pic"]), ("+ all text except profile_pic", [x for x in TEXT if x != "profile_pic"]), ("+ all text (A+)", TEXT)]:
        m = nb(fA + " + " + " + ".join(extra))
        out.append({"city": c, "model": lab, "delta_AIC": round(m.aic - a.aic, 1), "delta_BIC": round(m.bic - a.bic, 1)})
    out.append({"city": c, "model": "listings without profile photo", "delta_AIC": int((D.profile_pic == 0).sum()),
                "delta_BIC": round((D.loc[D.profile_pic == 0, "number_of_reviews"] == 0).mean(), 3)})
pd.DataFrame(out).to_csv(f"{OUTD}/model_Aplus_decomposition.csv", index=False)
print(pd.DataFrame(out).to_string(index=False), "\n(last row per city: count of no-photo listings and their zero-review share)")

# 3. GenAI prevalences reweighted from the balanced 150/150 sample to the city population
rw = []
for c in ["Chicago", "Florence"]:
    D = pd.read_csv(f"{B}/{c}/datasets/{c}_analysis_dataset.csv.gz", low_memory=False)
    p = (D.loc[D.no_description == 0, "number_of_reviews"] > 0).mean()
    gdd = pd.read_csv(f"{B}/{c}/genai_analysis/{c}_genai_description_descriptives.csv").set_index("variable")
    for v, r in gdd.iterrows():
        rw.append({"city": c, "variable": v, "balanced_sample_mean": round(r.overall_mean, 3),
                   "population_reweighted": round(p * r.reviewed_mean + (1 - p) * r.never_reviewed_mean, 3), "share_reviewed_in_frame": round(p, 3)})
pd.DataFrame(rw).to_csv(f"{OUTD}/genai_reweighted_prevalence.csv", index=False)
print(pd.DataFrame(rw).to_string(index=False))
