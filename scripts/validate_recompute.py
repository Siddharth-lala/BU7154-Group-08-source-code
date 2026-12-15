"""Independent recomputation of Group 8 human-vs-AI agreement and translation-check integrity.

Run from the repository root:   python scripts/validate_recompute.py
Inputs (all in validation/coded_samples/):
  <City>/genai_archive/<City>_genai_hand_{desc,review}.csv   completed blind human coding (one group member)
  <City>/blank_hand_sheets/<City>_genai_hand_{desc,review}.csv the sheets as issued, before coding
  <City>/genai_archive/<City>_genai_{desc,review}_coded.csv    the frozen AI codes
  Florence/translation/Florence_translation_manual_check.csv and Florence_translated_sample.csv
Outputs: validation/agreement_recomputation/ (agreement tables, disagreement listings, checks.json).
No annotation is modified. First written for the 13 December 2026 verification (AI-assisted, Claude);
only the file paths were changed for the repository layout.
"""
import json
import os

import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CS = os.path.join(ROOT, "validation", "coded_samples")
HUMAN = lambda city, kind: f"{CS}/{city}/genai_archive/{city}_genai_hand_{kind}.csv"
BLANKS = lambda city, kind: f"{CS}/{city}/blank_hand_sheets/{city}_genai_hand_{kind}.csv"
AI = lambda city, kind: f"{CS}/{city}/genai_archive/{city}_genai_{kind}_coded.csv"
TRANS = os.path.join(CS, "Florence", "translation")
OMISSIONS = os.path.join(ROOT, "validation", "supplementary_checks", "florence_translation_omission_flags.csv")
OUT = os.path.join(ROOT, "validation", "agreement_recomputation"); os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(20261213)
B = 2000
TOPIC_NAMES = {'L': 'location', 'T': 'transport', 'S': 'space', 'K': 'kitchen', 'W': 'work', 'P': 'parking',
               'O': 'outdoor', 'H': 'host household', 'R': 'rules', 'G': 'guest type'}

def kappa(a, b, weights=None, labels=None):
    a, b = np.asarray(a), np.asarray(b)
    if len(set(a) | set(b)) < 2:
        return np.nan  # both raters use one identical constant label: undefined
    return cohen_kappa_score(a, b, weights=weights, labels=labels)

def boot_ci(a, b, weights=None, labels=None):
    a, b = np.asarray(a), np.asarray(b); n = len(a); vals = []
    for _ in range(B):
        i = rng.integers(0, n, n)
        k = kappa(a[i], b[i], weights, labels)
        if not np.isnan(k): vals.append(k)
    if len(vals) < B * 0.5:
        return (np.nan, np.nan, len(vals))
    return (np.percentile(vals, 2.5), np.percentile(vals, 97.5), len(vals))

def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h

def binary_row(var, h, a):
    h, a = h.astype(int).values, a.astype(int).values
    n = len(h); agree = (h == a).mean(); k = kappa(h, a, labels=[0, 1])
    lo, hi, nb = boot_ci(h, a, labels=[0, 1])
    both = int(((h == 1) & (a == 1)).sum()); hp, ap = int(h.sum()), int(a.sum())
    pos_agree = 2 * both / (hp + ap) if hp + ap else np.nan
    wl, wh = wilson(int((h == a).sum()), n)
    note = ''
    if hp == 0 and ap == 0: note = 'Both coders assign 0 to every case: kappa undefined'
    elif hp == 0 or ap == 0: note = f"{'AI' if ap == 0 else 'Human'} never codes a positive: kappa = 0 by construction"
    return dict(variable=var, n=n, exact_agreement=agree, agreement_CI_low=wl, agreement_CI_high=wh, kappa=k,
                weighting='unweighted', kappa_CI_low=lo, kappa_CI_high=hi, human_positive=hp, AI_positive=ap,
                both_positive=both, positive_agreement=pos_agree, PABAK=2 * agree - 1, note=note)

results = {}
for city in ['Chicago', 'Florence']:
    # ---------- descriptions ----------
    hd = pd.read_csv(HUMAN(city, 'desc'), dtype=str, keep_default_na=False)
    blank = pd.read_csv(BLANKS(city, 'desc'), dtype=str, keep_default_na=False)
    ai = pd.read_csv(AI(city, 'desc'), dtype=str, keep_default_na=False)
    checks = {
        'desc_rows': len(hd), 'desc_ids_match_blank_sheet': list(hd.code_id) == list(blank.code_id),
        'desc_text_unchanged': bool((hd[['title', 'description']].values == blank[['title', 'description']].values).all()),
        'desc_ids_in_AI_archive': bool(hd.code_id.isin(ai.code_id).all()), 'desc_duplicate_ids': int(hd.code_id.duplicated().sum()),
        'desc_coders': sorted(hd.coder.unique().tolist()), 'desc_notes_nonblank': int(hd.notes.str.strip().ne('').sum()),
    }
    m = hd.merge(ai, on='code_id', suffixes=('_h', '_a'))
    allowed_ok = True; rows = []
    for v in ['template', 'template_only', 'caveat', 'host_on_site', 'operator', 'long_stay']:
        allowed_ok &= set(m[v + '_h']) <= {'0', '1'} and set(m[v + '_a']) <= {'0', '1'}
        rows.append(binary_row(v, m[v + '_h'], m[v + '_a']))
    dh, da = m.depth_h.astype(int).values, m.depth_a.astype(int).values
    allowed_ok &= set(dh) <= set(range(1, 6)) and set(da) <= set(range(1, 6))
    for w, lab in [('quadratic', 'depth (1-5)'), ('linear', 'depth (1-5)'), (None, 'depth (1-5)')]:
        k = kappa(dh, da, w, labels=[1, 2, 3, 4, 5]); lo, hi, _ = boot_ci(dh, da, w, labels=[1, 2, 3, 4, 5])
        wl, wh = wilson(int((dh == da).sum()), 30)
        rows.append(dict(variable=lab, n=30, exact_agreement=(dh == da).mean(), agreement_CI_low=wl, agreement_CI_high=wh,
                         kappa=k, weighting=w or 'unweighted', kappa_CI_low=lo, kappa_CI_high=hi,
                         within_one=(np.abs(dh - da) <= 1).mean(), mean_AI_minus_human=(da - dh).mean(),
                         human_mean=dh.mean(), AI_mean=da.mean(), spearman=pd.Series(dh).corr(pd.Series(da), method='spearman')))
    # topics
    norm = lambda s: set(t.strip().upper() for t in s.split(';') if t.strip() and t.strip().upper() != 'NONE')
    checks['desc_NONE_topic_human'] = int(m.topics_h.str.upper().str.contains('NONE').sum()); checks['desc_NONE_topic_AI'] = int(m.topics_a.str.upper().str.contains('NONE').sum())
    th = m.topics_h.apply(norm); ta = m.topics_a.apply(norm)
    codes = sorted(set().union(*th) | set().union(*ta))
    allowed_ok &= set(codes) <= set(TOPIC_NAMES)
    for c in codes:
        r = binary_row(f'topic {c} ({TOPIC_NAMES[c]})', th.apply(lambda s: int(c in s)), ta.apply(lambda s: int(c in s)))
        rows.append(r)
    bh, ba = th.apply(len).values, ta.apply(len).values
    rows.append(dict(variable='breadth (number of topics, 0-10)', n=30, exact_agreement=(bh == ba).mean(), within_one=(np.abs(bh - ba) <= 1).mean(),
                     human_mean=bh.mean(), AI_mean=ba.mean(), mean_AI_minus_human=(ba - bh).mean(),
                     spearman=pd.Series(bh).corr(pd.Series(ba), method='spearman'),
                     kappa=kappa(bh, ba, 'quadratic', labels=list(range(11))), weighting='quadratic',
                     kappa_CI_low=boot_ci(bh, ba, 'quadratic', list(range(11)))[0], kappa_CI_high=boot_ci(bh, ba, 'quadratic', list(range(11)))[1]))
    checks['desc_labels_permissible'] = bool(allowed_ok)
    desc = pd.DataFrame(rows)
    # depth cross-tab and disagreement listing
    depth_xt = pd.crosstab(pd.Series(dh, name='human'), pd.Series(da, name='AI'))
    dis = []
    for v in ['template', 'template_only', 'caveat', 'operator', 'long_stay', 'host_on_site']:
        d = m[m[v + '_h'] != m[v + '_a']]
        for r in d.itertuples():
            dis.append(dict(variable=v, code_id=r.code_id, human=getattr(r, v + '_h'), AI=getattr(r, v + '_a'),
                            title=r.title[:80], description=r.description[:400]))
    # ---------- reviews ----------
    hr = pd.read_csv(HUMAN(city, 'review'), dtype=str, keep_default_na=False)
    rblank = pd.read_csv(BLANKS(city, 'review'), dtype=str, keep_default_na=False)
    rai = pd.read_csv(AI(city, 'review'), dtype=str, keep_default_na=False)
    checks.update({'review_rows': len(hr), 'review_ids_match_blank_sheet': list(hr.code_id) == list(rblank.code_id),
                   'review_text_unchanged': bool((hr.text.values == rblank.text.values).all()),
                   'review_ids_in_AI_archive': bool(hr.code_id.isin(rai.code_id).all()),
                   'review_coders': sorted(hr.coder.unique().tolist()), 'review_notes_nonblank': int(hr.notes.str.strip().ne('').sum())})
    mr = hr.merge(rai, on='code_id', suffixes=('_h', '_a'))
    ch, ca = mr.complaint_h.astype(int).values, mr.complaint_a.astype(int).values
    checks['review_labels_permissible'] = bool(set(ch) <= {0, 1, 2} and set(ca) <= {0, 1, 2})
    rrows = []
    k = kappa(ch, ca, 'linear', [0, 1, 2]); lo, hi, _ = boot_ci(ch, ca, 'linear', [0, 1, 2]); wl, wh = wilson(int((ch == ca).sum()), 30)
    rrows.append(dict(variable='complaint severity (0/1/2)', n=30, exact_agreement=(ch == ca).mean(), agreement_CI_low=wl, agreement_CI_high=wh,
                      kappa=k, weighting='linear', kappa_CI_low=lo, kappa_CI_high=hi,
                      human_counts=f"{(ch==0).sum()}/{(ch==1).sum()}/{(ch==2).sum()}", AI_counts=f"{(ca==0).sum()}/{(ca==1).sum()}/{(ca==2).sum()}"))
    rrows.append(binary_row('any concrete problem (0 vs 1-2)', pd.Series((ch > 0).astype(int)), pd.Series((ca > 0).astype(int))))
    rev = pd.DataFrame(rrows)
    both = mr[(ch > 0) & (ca > 0)].copy()
    both['topic_match'] = both.topic_h.str.strip().str.lower() == both.topic_a.str.strip().str.lower()
    rdis = mr[(ch != ca) | ((ch > 0) & (ca > 0) & (mr.topic_h.str.strip().str.lower() != mr.topic_a.str.strip().str.lower()))][['code_id', 'complaint_h', 'complaint_a', 'topic_h', 'topic_a', 'text']]
    results[city] = dict(checks=checks, desc=desc, depth_xt=depth_xt, desc_dis=pd.DataFrame(dis), rev=rev,
                         topic_both=both[['code_id', 'complaint_h', 'complaint_a', 'topic_h', 'topic_a', 'topic_match', 'text']], rev_dis=rdis)
    desc.to_csv(f'{OUT}/{city}_desc_agreement_recomputed.csv', index=False)
    rev.to_csv(f'{OUT}/{city}_review_agreement_recomputed.csv', index=False)
    pd.DataFrame(dis).to_csv(f'{OUT}/{city}_desc_disagreements.csv', index=False)
    both.to_csv(f'{OUT}/{city}_review_topic_comparison.csv', index=False)
    depth_xt.to_csv(f'{OUT}/{city}_depth_crosstab.csv')

# ---------- translation ----------
tc = pd.read_csv(f'{TRANS}/Florence_translation_manual_check.csv', dtype=str, keep_default_na=False)
ts = pd.read_csv(f'{TRANS}/Florence_translated_sample.csv', dtype=str, keep_default_na=False)
mt = tc.merge(ts[['row_key', 'text', 'text_en', 'status', 'translation_tool', 'translation_date']], on='row_key', how='left')
tchk = {'rows': len(tc),
        'original_text_matches_sample': bool((mt.original_text == mt.text).all()),
        'translation_matches_sample': bool((mt.machine_translation == mt.text_en).all()),
        'checkers': sorted(tc.checker.unique().tolist()), 'notes_nonblank': int(tc.notes.str.strip().ne('').sum()),
        'translation_dates_in_sample': ts.translation_date.value_counts().to_dict(),
        'translation_tools_in_sample': ts.translation_tool.value_counts().to_dict()}
# reconstruct the notebook's random-20 draw is not possible without SEED_INT here; identify purposive rows by status
tc['adequacy'] = tc.adequacy_1to5.astype(int); tc['purposive'] = tc.status.eq('complete_flagged')
if os.path.isfile(OMISSIONS):                       # optional: heuristic omission flags (supplementary checks)
    omis = pd.read_csv(OMISSIONS, dtype=str, keep_default_na=False)
    tchk['probable_omissions_flagged_by_length_rule'] = int(omis['probable_omission'].eq('True').sum())
open(f'{OUT}/checks.json', 'w').write(json.dumps({c: results[c]['checks'] for c in results} | {'translation': tchk}, indent=2, default=str))
tc.to_csv(f'{OUT}/translation_checks.csv', index=False)
print(json.dumps({c: results[c]['checks'] for c in results} | {'translation': tchk}, indent=1, default=str))
for c in results:
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
    print('=====', c); print(results[c]['desc'].round(3).to_string()); print(results[c]['rev'].round(3).to_string())
    print(results[c]['depth_xt']); print(results[c]['topic_both'].drop(columns='text').to_string())
