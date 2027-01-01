#!/usr/bin/env python3
"""Design-level check of the video numbers (issue #134 tables at dff8299 and
bf42428). From the repository root:
  python3 jmi/results-check/video_design.py > jmi/results-check/video_design.txt
Needs git, numpy, scipy and pandas, and the two issue-134 branches fetched
(claude/issue-134-20261228-2039 and claude/issue-134-20261231-0246).
Written for the independent video check of 2026-12-31 (PR #151, comment
8263770085); Supplementary Notes 8 and 17 quote its numbers."""
import io, json, subprocess
import numpy as np, pandas as pd
from scipy.stats import spearmanr, pearsonr
A = 'analysis/issue-134-video-velocity/'
def show(c, f):
    return subprocess.run(['git', 'show', f'{c}:{A}{f}'], check=True, capture_output=True, text=True).stdout
C6, C8 = 'dff8299d44ae8dd2e7ddbbacfb39cf4857d3a23c', 'bf4242895431df8c964019767347c3d37b919acb'
S = pd.read_csv(io.StringIO(show(C6, 'results/round6_specimen_summary.csv')))
sp = json.loads(show(C6, 'inputs/specimens.json'))
S = S.merge(pd.read_csv(io.StringIO(show(C6, 'results/shape_per_specimen.csv')))[['specimen', 'c_peak_mm_median']], on='specimen')
S['design'] = S.specimen.map(lambda s: sp[s]['design']); S['twist'] = S.specimen.map(lambda s: sp[s]['twist_deg'])
S['grp'] = np.where(S.twist > 75, '80', np.where(S.twist > 50, '61.5', '40'))
def rho(d, x='ratio_mean', y='T180_mean'):
    r, p = spearmanr(d[x], d[y]); return '%+.2f (p = %.3g, n = %d)' % (r, p, len(d))
def by_design(d):
    return d.groupby('design').agg(ratio_mean=('ratio_mean', 'mean'), T180_mean=('T180_mean', 'mean'), e_rebound_mean=('e_rebound_mean', 'mean')).reset_index()
print('# Video check by design (tables at dff8299; arrival-speed sweep at bf42428)\n')
print('specimens %d, designs %d (filmed as two prints: %d)' % (len(S), S.design.nunique(), (S.groupby('design').size() == 2).sum()))
for g in ('40', '61.5', '80'):
    d = S[S.grp == g]
    print('twist %4s deg: %2d specimens, %2d designs | video ratio %.2f to %.2f | tip peak - carriage peak %+.2f to %+.2f m/s | peak compression of the tip toward the carriage %.1f to %.1f mm'
          % (g, len(d), d.design.nunique(), d.ratio_mean.min(), d.ratio_mean.max(), (d.v_peak_mean - d.carr_peak_mean).min(), (d.v_peak_mean - d.carr_peak_mean).max(), d.c_peak_mm_median.min(), d.c_peak_mm_median.max()))
print('\n## Video ratio against t180')
N80 = S[S.grp != '80']; X = S[S.specimen != 'drran7']
print('specimens, all:', rho(S), '| without the four at 80 deg:', rho(N80), '| at 40 deg only:', rho(S[S.grp == '40']))
print('designs, all:', rho(by_design(S)), '| without the four at 80 deg:', rho(by_design(N80)), '| at 40 deg only:', rho(by_design(S[S.grp == '40'])))
print('designs, leaving out the session of drran7 (t180 = 1.251, failed the seat gauge): all', rho(by_design(X)), '| without 80 deg:', rho(by_design(X[X.grp != '80'])), '| at 40 deg only:', rho(by_design(X[X.grp == '40'])))
print('\n## Campaign rebound fraction')
print('against the video ratio: specimens', rho(S, 'e_rebound_mean', 'ratio_mean'), '| designs', rho(by_design(S), 'e_rebound_mean', 'ratio_mean'))
print('against t180: specimens', rho(S, 'e_rebound_mean'), '| designs', rho(by_design(S), 'e_rebound_mean'))
print('against the peak compression: specimens', rho(S, 'e_rebound_mean', 'c_peak_mm_median'))
print('ranks of the four 80 deg specimens among the 27 (27 = highest):', sorted(S.e_rebound_mean.rank()[S.grp == '80'].astype(int).tolist()))
print('\n## Two filmed prints of the nine batch-3 designs (Pearson r between print 1 and print 2)')
P = S[S.specimen.str.startswith('drran')].merge(S[S.specimen.str.startswith('2dran')], on='design', suffixes=('_1', '_2'))
for c, n in (('ratio_mean', 'video ratio'), ('e_rebound_mean', 'campaign rebound fraction'), ('T180_mean', 't180')):
    print('%-26s r = %+.2f' % (n, pearsonr(P[c + '_1'], P[c + '_2'])[0]))
print('\n## Arrival speed')
v_ff = (2 * 9.80665 * 1.524) ** 0.5
print('free fall from 1.524 m: %.2f m/s; video vertex arrival %.2f to %.2f (mean %.2f), %.0f to %.0f%% of it' % (v_ff, S.v_initial_down.min(), S.v_initial_down.max(), S.v_initial_down.mean(), 100 * S.v_initial_down.min() / v_ff, 100 * S.v_initial_down.max() / v_ff))
print('base delta v %.2f to %.2f (mean %.2f); less the filmed carriage rebound: mean %.2f m/s' % (S.in_dv_ms_mean.min(), S.in_dv_ms_mean.max(), S.in_dv_ms_mean.mean(), (S.in_dv_ms_mean - S.carr_peak_mean).mean()))
G = (S.int_first_peak_mean + S.v_initial_down) / (S.v_peak_mean + S.v_initial_down)
print('top-channel integral to its first peak over the filmed change of velocity (arrival + peak): mean %.3f, sd %.3f' % (G.mean(), G.std()))
print('\n## Supplementary Note 17: total hypervolume gain against one arrival speed for every specimen, reference (1.35, 3500 mg)')
F = pd.read_csv(io.StringIO(show(C8, 'results/round8_specimen_summary.csv'))); F = F[F.in_front_set == True]
def hv(P, ref):
    h, best = 0.0, ref[1]
    for x, y in sorted(P):
        if x < ref[0] and y < best: h += (ref[0] - x) * (best - y); best = y
    return h
for v0 in (4.40, 4.62, 4.86, 5.25, v_ff):
    I = 1000 * F.mass_g * ((F.e_int_v0all * 4.6204 + 4.6204 - v0) / v0) ** 2
    h = [hv(list(zip(F.T180[F.campaign_batch <= b], I[F.campaign_batch <= b])), (1.35, 3500.0)) for b in (1, 4)]
    d = pd.DataFrame({'s': F.specimen, 'T': F.T180, 'I': I}).sort_values(['T', 'I']); fr, best = [], np.inf
    for _, r_ in d.iterrows():
        if r_.I < best: fr.append(r_.s); best = r_.I
    print('v0 = %.2f m/s: gain %.1f%%; final front %s' % (v0, 100 * (h[1] / h[0] - 1), ' '.join(fr)))
print('\n## Center of mass (round 7): e_com against t180')
R = pd.read_csv(io.StringIO(show(C6, 'results/round7_specimen_summary.csv')))[['specimen', 'e_com_mean', 'T180_mean']].copy()
R['twist'] = R.specimen.map(lambda s: sp[s]['twist_deg'])
print('all:', rho(R, 'e_com_mean'), '| without the four at 80 deg:', rho(R[R.twist < 75], 'e_com_mean'), '| at 40 deg only (without the two prints at 61.5 deg):', rho(R[R.twist < 50], 'e_com_mean'))
