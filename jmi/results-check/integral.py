#!/usr/bin/env python3
"""integral.py -- check the integration re-analysis of the rebound fraction
(issue #134, round 8, commit bf42428) and draw Supplementary Figure
"si-integral-fronts". Run from the repository root:

    python3 jmi/results-check/integral.py > jmi/results-check/integral.txt

Needs numpy, scipy, pandas and matplotlib. Every input is read with
`git show` from the commits named below, so nothing here depends on the
working tree. The Pareto mask and hypervolume are the campaign's own
(copied from scripts/figures/campaign_data.py). The checks:

 1. the per-specimen means equal the per-drop values (drops 3 to 20), and
    I = 1000 m e^2;
 2. the campaign's front and hypervolumes are reproduced from its
    ballistic e (as round 8 does before anything else);
 3. the fronts, hypervolume gains, ranks and Pareto layers with the
    integrated e, with each filmed specimen's own video arrival speed v0
    and with one v0 (4.62 m/s) for every specimen;
 4. the weak points: the arrival speed (its spread, the base accelerometer,
    a Monte Carlo over v0), the comparison with the video with and without
    the four 80-degree designs, the first-peak rule, the 1 G baseline, the
    corny7/corny9 tie, and the hypervolume reference point;
 5. print-to-print repeatability on the three prints of batch 3.
"""
import io
import subprocess
import sys

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

R8 = "bf42428"          # round 8: integral e for every specimen
DIR = "analysis/issue-134-video-velocity/"
V0_ALL = 4.6204         # mean video arrival speed of the 27 filmed specimens
SOFT = ["corny6", "corny7", "corny8", "corny9"]   # the four 80-degree designs
BATCH = {"seed": 1, "r2d2c": 2, "drran": 3, "corny": 4}


def show(commit, path):
    return subprocess.run(["git", "show", f"{commit}:{path}"], check=True,
                          capture_output=True, text=True).stdout


def csv(commit, path):
    return pd.read_csv(io.StringIO(show(commit, path)))


# The campaign's own functions (scripts/figures/campaign_data.py).
def pareto_mask(t, e):
    keep = []
    for i in range(len(t)):
        dominated = any(
            t[j] <= t[i] and e[j] <= e[i] and (t[j] < t[i] or e[j] < e[i])
            for j in range(len(t)))
        keep.append(not dominated)
    return keep


def hypervolume(t, e, ref):
    keep = pareto_mask(t, e)
    pts = sorted((ti, ei) for ti, ei, k in zip(t, e, keep) if k)
    hv = 0.0
    for i, (ti, ei) in enumerate(pts):
        if ti >= ref[0] or ei >= ref[1]:
            continue
        nxt = min(ref[0], pts[i + 1][0]) if i + 1 < len(pts) else ref[0]
        hv += max(0.0, nxt - ti) * (ref[1] - ei)
    return hv


def layers(t, e):
    lay, rem, n = [0] * len(t), set(range(len(t))), 1
    while rem:
        idx = sorted(rem)
        mask = pareto_mask([t[i] for i in idx], [e[i] for i in idx])
        for i, k in zip(idx, mask):
            if k:
                lay[i] = n
        rem -= {i for i, k in zip(idx, mask) if k}
        n += 1
    return lay


S = csv(R8, DIR + "results/round8_specimen_summary.csv")
D = csv(R8, DIR + "results/round8_integral_per_drop.csv")
V6 = csv(R8, DIR + "results/round6_specimen_summary.csv").set_index("specimen")
A = S[(S.in_front_set == True) & S.mass_g.notna()].copy().set_index("specimen")
A["b"] = A.batch.map(BATCH)
T = A.T180.values
filmed = ~A.v0_source.str.contains("mean")


def fronts(I, ref):
    out = []
    for b in [1, 2, 3, 4]:
        m = (A.b <= b).values
        sub = A[m]
        mask = pareto_mask(sub.T180.tolist(), list(I[m]))
        out.append((sub[mask].sort_values("T180").index.tolist(),
                    hypervolume(sub.T180.tolist(), list(I[m]), ref)))
    gains = [100 * (out[i][1] / out[i - 1][1] - 1) for i in range(1, 4)]
    return out, gains, 100 * (out[3][1] / out[0][1] - 1)


def p(*a):
    print(*a)


p(f"# Integration re-analysis of the rebound fraction: checks of {R8}")
p("")
p("## 1. Aggregation")
d3 = D[(D["drop"] >= 3) & (D["drop"] <= 20)]
agg = d3.groupby("specimen").agg(e=("e", "mean"), e1=("e_v0all", "mean"),
                                 eg=("e_nog", "mean"))
J = S.set_index("specimen").join(agg)
p("largest |e_int - mean of the per-drop e, drops 3 to 20|: %.5f" % (J.e_int - J.e).abs().max())
p("largest |e_int_v0all - mean|: %.5f; |e_int_nog - mean|: %.5f" % (
    (J.e_int_v0all - J.e1).abs().max(), (J.e_int_nog - J.eg).abs().max()))
p("largest |I_reb_int - 1000 m e_int^2|: %.2f mg (e is stored to 4 decimals)" % (
    J.I_reb_int - 1000 * J.mass_g * J.e_int ** 2).abs().max())
p("articles: %d (%s)" % (len(A), A.groupby("b").size().to_dict()))
p("e_int %.3f to %.3f; e_reb %.4f to %.4f; median ratio %.1f" % (
    A.e_int.min(), A.e_int.max(), A.e_ball.min(), A.e_ball.max(), (A.e_int / A.e_ball).median()))
p("I_int %.0f to %.0f mg; I_reb %.1f to %.1f mg" % (
    A.I_reb_int.min(), A.I_reb_int.max(), A.I_reb_ball.min(), A.I_reb_ball.max()))

p("")
p("## 2. Fronts and hypervolume (campaign code)")
VARIANTS = [("campaign e_reb (as run)", "I_reb_ball", (1.35, 50.0)),
            ("integral, own video v0", "I_reb_int", (1.35, 3500.0)),
            ("integral, one v0 (4.62 m/s)", "I_reb_int_v0all", (1.35, 3500.0)),
            ("integral, no 1 G subtraction", "I_reb_int_nog", (1.35, 3500.0))]
pub = csv(R8, DIR + "inputs/campaign/t3-prism-bo-front-evolution-me2.csv")
for label, col, ref in VARIANTS:
    out, g, tot = fronts(A[col].values, ref)
    p(f"- {label}, reference {ref}:")
    for b, (fr, hv) in enumerate(out, 1):
        p(f"    after batch {b}: HV {hv:.3f}; front {' '.join(fr)}")
    p("    gains: %s %%; total %.1f %%" % (", ".join(f"{x:+.1f}" for x in g), tot))
    if col == "I_reb_ball":
        ok = all(abs(hv - h) < 0.01 for (fr, hv), h in zip(out, pub.hv_ref_1_35_50mg if "hv_ref_1_35_50mg" in pub else pub.iloc[:, 2]))
        p("    matches the published front table (t3-prism-bo-front-evolution-me2.csv): %s" % ok)
for label, col in [("own v0", "I_reb_int"), ("one v0", "I_reb_int_v0all")]:
    worst2 = A[A.b <= 2][col].max()
    for ref in [(1.35, worst2 + 1), (1.35, 4000.0), (1.35, 5000.0), (1.20, 3500.0), (1.10, 3500.0)]:
        out, g, tot = fronts(A[col].values, ref)
        p(f"  reference sensitivity, {label}, ({ref[0]:.2f}, {ref[1]:.0f} mg): "
          + ", ".join(f"{x:+.1f}" for x in g) + f"; total {tot:.1f} %")
p("  (2797 mg is just beyond the worst specimen through batch 2, the campaign's rule for 50 mg)")
fb = set(fronts(A.I_reb_ball.values, (1.35, 50))[0][3][0])
fi = set(fronts(A.I_reb_int.values, (1.35, 3500))[0][3][0])
fc = set(fronts(A.I_reb_int_v0all.values, (1.35, 3500))[0][3][0])
p("on all three final fronts: %s" % " ".join(sorted(fb & fi & fc)))

p("")
p("## 3. Ranks and layers (35 articles)")
r = spearmanr(A.I_reb_int, A.I_reb_ball)
B = A.drop(SOFT)
r2 = spearmanr(B.I_reb_int, B.I_reb_ball)
p("I_int vs I_reb: rho %.2f (p %.3f); without the four 80-degree designs rho %.2f (p %.3f)" % (r[0], r[1], r2[0], r2[1]))
p("I_int (one v0) vs I_reb: rho %.2f" % spearmanr(A.I_reb_int_v0all, A.I_reb_ball)[0])
lb = layers(list(T), list(A.I_reb_ball))
p("Pareto layer changes: own v0 %d of 35, one v0 %d of 35" % (
    sum(x != y for x, y in zip(lb, layers(list(T), list(A.I_reb_int)))),
    sum(x != y for x, y in zip(lb, layers(list(T), list(A.I_reb_int_v0all))))))
for col in ["e_int", "e_int_v0all", "e_ball"]:
    a, b2 = spearmanr(A[col], A.T180), spearmanr(B[col], B.T180)
    p(f"{col} vs t180: rho {a[0]:.2f} (p {a[1]:.2g}); without 80-degree designs {b2[0]:.2f} (p {b2[1]:.2g})")

p("")
p("## 4. Against the video (18 filmed first prints of batches 3 and 4)")
F = [s for s in A.index if s.startswith(("drran", "corny"))]
X = A.loc[F].copy()
X["ratio"] = V6.loc[F, "ratio_mean"]
X["I_vid"] = 1000 * X.mass_g * X.ratio ** 2
Xn = X.drop(SOFT)
for col, lab in [("I_reb_int", "integral, own v0"), ("I_reb_int_v0all", "integral, one v0"), ("I_reb_ball", "campaign I_reb")]:
    a, b2 = spearmanr(X[col], X.I_vid), spearmanr(Xn[col], Xn.I_vid)
    p(f"{lab} vs video m*(v_peak/v0)^2: rho {a[0]:.2f} (p {a[1]:.2g}, n {len(X)}); without the 80-degree designs {b2[0]:.2f} (p {b2[1]:.2g}, n {len(Xn)})")
X["vpeak"] = V6.loc[F, "v_peak_mean"]
Xn = X.drop(SOFT)
p("integral first peak minus video peak: %.2f +- %.2f m/s; e_int - video e: %.3f +- %.3f" % (
    (X.v_f_mean - X.vpeak).mean(), (X.v_f_mean - X.vpeak).std(), (X.e_int - X.ratio).mean(), (X.e_int - X.ratio).std()))
p("integral / video peak: 80-degree %.2f, 40-degree %.2f" % (
    (X.loc[SOFT].v_f_mean / X.loc[SOFT].vpeak).mean(), (Xn.v_f_mean / Xn.vpeak).mean()))

p("")
p("## 5. Weak points")
p("### Arrival speed")
p("filmed: %d own v0 (%.2f to %.2f m/s); unfilmed: %d at %.2f m/s" % (
    filmed.sum(), A[filmed].v0.min(), A[filmed].v0.max(), (~filmed).sum(), V0_ALL))
p("27 filmed specimens: v0 sd between specimens %.3f m/s; median sd between a specimen's clips %.4f m/s" % (
    V6.v_initial_down.std(), V6.v_initial_sd.median()))
a = spearmanr(V6.v_initial_down, V6.in_dv_ms_mean)
p("video v0 vs base-accelerometer dv: Spearman %.2f (p %.2f)" % a)
p("de/dv0 = -(1 + e)/v0: median %.3f per m/s, so 0.1 m/s moves e by %.3f" % (
    (-(1 + A.e_int) / A.v0).median(), 0.1 * ((1 + A.e_int) / A.v0).median()))
B3 = S[S.batch.isin(["drran", "2dran", "dran3"])].copy()
B3["design"] = B3.specimen.str[-1]
pred = (A.v_f_mean + (A.v0 - V0_ALL)) / V0_ALL
p("check of the linear v0 shift against the one-v0 column: largest |error| %.4f" % (pred - A.e_int_v0all).abs().max())
e_c2 = (A.loc["corny2", "v_f_mean"] + A.loc["corny2", "v0"] - V0_ALL) / V0_ALL
p("corny2 at 4.62 m/s: e %.3f, I %.0f mg" % (e_c2, 1000 * A.loc["corny2", "mass_g"] * e_c2 ** 2))
rng = np.random.default_rng(20261231)
N, counts, tot, g4 = 2000, {}, [], []
for _ in range(N):
    v0 = A.v0.values + rng.normal(0, 0.10, len(A))
    e = (A.v_f_mean.values - (v0 - A.v0.values)) / v0
    I = 1000 * A.mass_g.values * e ** 2
    for s in A.index[pareto_mask(list(T), list(I))]:
        counts[s] = counts.get(s, 0) + 1
    out, g, t_ = fronts(I, (1.35, max(3500.0, I.max() + 25)))
    tot.append(t_)
    g4.append(g[2])
p("Monte Carlo, every v0 uncertain by 0.10 m/s (sd), %d draws: share of draws on the final front:" % N)
p("  " + ", ".join(f"{k} {100 * v / N:.0f}%" for k, v in sorted(counts.items(), key=lambda kv: -kv[1]) if v / N >= 0.05))
p("  total HV gain: median %.1f %%, 90%% interval %.1f to %.1f %%; batch-4 gain median %.1f %%" % (
    np.median(tot), np.percentile(tot, 5), np.percentile(tot, 95), np.median(g4)))

p("### First-peak rule and drift")
dA = d3[d3.specimen.isin(A.index)].copy()
dA["gap"] = dA.v_max50 - dA.v_f
p("drops (35 articles, drops 3 to 20): %d; first peak more than 0.02 m/s below the largest velocity within 50 ms: %d" % (
    len(dA), (dA.gap > 0.02).sum()))
g = dA[dA.gap > 0.02].groupby("specimen").gap.mean()
p("  mean gap on those specimens: %.2f to %.2f m/s" % (g[g.index.isin(A.index)].min(), g.max()))
A["e_max50"] = dA.assign(x=dA.v_max50 / dA.v0).groupby("specimen").x.mean()
Im = (1000 * A.mass_g * A.e_max50 ** 2).values
p("  with the largest velocity within 50 ms instead: front %s; rho with the first-peak I %.2f" % (
    " ".join(A.index[pareto_mask(list(T), list(Im))]), spearmanr(Im, A.I_reb_int)[0]))
p("  e drop-to-drop sd (35 articles): %.3f to %.3f, median %.3f" % (A.e_int_sd.min(), A.e_int_sd.max(), A.e_int_sd.median()))
p("  first-peak time: %.1f to %.1f ms; 80-degree designs and 6lhxfy %.1f to %.1f ms" % (
    A.t_f_median.min(), A.t_f_median.max(), A.loc[SOFT + ["6lhxfy"]].t_f_median.min(), A.loc[SOFT + ["6lhxfy"]].t_f_median.max()))
p("  round 7 (dff8299, README_round7_center_of_mass.md): 80 to 100 ms after impact the CH4 integral reads +2.50 +- 0.42 m/s (average +2.9 G)")

p("### corny7 and corny9")
for s in ["corny7", "corny9"]:
    se = 2 * 1000 * A.loc[s, "mass_g"] * A.loc[s, "e_int"] * A.loc[s, "e_int_sd"] / np.sqrt(A.loc[s, "n_drops"])
    p("%s: I_int %.0f +- %.0f mg (standard error over %d drops)" % (s, A.loc[s, "I_reb_int"], se, A.loc[s, "n_drops"]))

p("")
p("## 6. Three prints of batch 3")
for col in ["e_int", "e_int_v0all", "e_ball"]:
    grp = B3.groupby("design")[col]
    msb, msw = 3 * grp.mean().var(ddof=1), grp.var(ddof=1).mean()
    p(f"{col}: sd within a design {np.sqrt(msw):.3f}; sd of the design means {grp.mean().std():.3f}; ICC(1) {(msb - msw) / (msb + 2 * msw):.2f}")

# ---- Supplementary Figure: the final front under each measure
if "--no-figure" not in sys.argv:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix",
                         "font.size": 8, "axes.labelsize": 8.5, "xtick.labelsize": 7.5,
                         "ytick.labelsize": 7.5, "legend.fontsize": 7, "axes.linewidth": 0.6,
                         "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.55), constrained_layout=True)
    panels = [("a", "Timing-based, as reported", "I_reb_ball", (1.35, 50.0)),
              ("b", "Integrated, own video $v_0$", "I_reb_int", (1.35, 3500.0)),
              ("c", "Integrated, one $v_0$ (4.62 m/s)", "I_reb_int_v0all", (1.35, 3500.0))]
    OFFSETS = {("a", "corny6"): (2, 4),
               ("b", "corny7"): (2, 4), ("b", "corny9"): (3, -9), ("b", "ajhby6"): (3, 4),
               ("b", "drran2"): (4, 1), ("b", "drran5"): (4, -3), ("b", "corny2"): (3, -6),
               ("c", "ajhby6"): (3, 4), ("c", "drran1"): (4, 1), ("c", "drran2"): (-3, -2),
               ("c", "drran5"): (4, -6)}
    GROUPED = {"a": (["drran5", "drran3", "r2d2c6"], "drran5, drran3,\nr2d2c6", (1.075, 9.0))}
    for ax, (tag, title, col, ref) in zip(axes, panels):
        I = A[col].values
        out, g, tot = fronts(I, ref)
        ax.scatter(T, I, s=12, facecolors="none", edgecolors="0.55", linewidths=0.6, zorder=2)
        for (fr, hv), b, c in [(out[0], 1, "#9ecae1"), (out[3], 4, "#2171b5")]:
            pts = A.loc[fr].sort_values("T180")
            ax.plot(pts.T180, pts[col], "-o", color=c, ms=3.2, lw=1.1, mec="k", mew=0.4, zorder=3,
                    label=("seed front" if b == 1 else "front after batch 4"))
        grouped = GROUPED.get(tag, ([], "", None))
        if grouped[2] is not None:
            ax.annotate(grouped[1], xy=(A.loc[grouped[0][0], "T180"], A.loc[grouped[0][0], col]),
                        xytext=grouped[2], textcoords="data", fontsize=6.3, ha="left", va="bottom",
                        arrowprops=dict(arrowstyle="-", lw=0.4, color="0.3"))
        for s in out[3][0]:
            if s in grouped[0]:
                continue
            dx, dy = OFFSETS.get((tag, s), (2.5, 2.5))
            ax.annotate(s, (A.loc[s, "T180"], A.loc[s, col]), xytext=(dx, dy),
                        textcoords="offset points", fontsize=6.3,
                        ha="right" if dx < 0 else "left")
        ax.set_title(f"({tag}) {title}\nHV gain {tot:.0f}% at ({ref[0]:.2f}, {ref[1]:.0f} mg)", fontsize=7.6, loc="left")
        ax.set_xlabel(r"$t_{180}$")
        ax.set_xlim(0.78, 1.36)
        ax.set_ylim(0, None)
    axes[0].set_ylabel(r"$I_{\mathrm{reb}}$ (mg)")
    axes[1].set_ylabel(r"$I_{\mathrm{int}}$ (mg)")
    axes[0].legend(loc="upper right", frameon=False, handlelength=1.6)
    fig.savefig("jmi/figures/si-integral-fronts.pdf")
