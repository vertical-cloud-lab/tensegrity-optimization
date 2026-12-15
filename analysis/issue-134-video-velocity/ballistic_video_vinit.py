"""Issue #134, round 3: the ballistic ratio with the video initial velocity in
place of the base-sensor Δv, compared with the video ratio.

The ballistic ratio of issue #94 (the BO campaign's e_rebound) is

    e_rebound = (g * t_second / 2) / Δv

where Δv is the integral of the base sensor (CH5) over the impact pulse. Here
Δv is replaced by the specimen's mean initial (downward) velocity of the wired
tip from the video, the mean over its 3 filmed drops:

    e_video_v0 = (g * t_second / 2) / v0_video

t_second, Δv and e_rebound are the campaign's own per-specimen means over drops
3 to 20 (inputs/ballistic/), already joined to the video results in
results/ballistic_and_pulse_only_summary.csv by ballistic_and_short_window.py.
Nothing from the accelerometers is recomputed here.

Outputs:
    figures/11_ratio_ballistic_video_v0_vs_video.png
    results/ballistic_video_v0_summary.csv, results/ballistic_video_v0_table.md,
    results/ballistic_video_v0_stats.json

Usage:
    python ballistic_video_vinit.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

from make_figures import BATCH_COLOR, BATCH_LABEL, GRID, INK, INK2, MUTED, SOFT, SOFT_LABEL  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
FIG = HERE / "figures"
G = 9.81
MARK = {"corny": "o", "drran": "s", "2dran": "^"}
BATCHES = ["corny", "drran", "2dran"]


def load() -> pd.DataFrame:
    d = pd.read_csv(RES / "ballistic_and_pulse_only_summary.csv")
    d = d[d.batch.isin(BATCHES)].copy()
    # campaign values at full precision (the summary CSV keeps 4 decimals)
    bal = pd.concat([pd.read_csv(HERE / "inputs" / "ballistic" / f"t3-prism-bo-{r}-drop-results.csv")
                     for r in ("round4", "round3", "round3-reprint")])
    cols = ["in_dv_ms_mean", "in_dv_ms_sd", "t_second_ms_mean", "t_second_ms_sd", "e_rebound_mean", "e_rebound_sd"]
    d = d.drop(columns=cols).merge(bal[["specimen"] + cols], on="specimen", how="left")
    assert d[cols].notna().all().all(), "a specimen is missing from the campaign tables"
    d["v0"] = -d.v_initial_z_mean                      # m/s, down, mean of the 3 filmed drops
    d["v0_sd"] = d.v_initial_z_sd
    d["vf"] = d.v_final_z_mean                         # m/s, up
    d["vf_sd"] = d.v_final_z_sd
    d["video_ratio"] = d.ratio_z_mean
    d["video_ratio_sd"] = d.ratio_z_sd
    d["t2"] = d.t_second_ms_mean * 1e-3
    d["t2_sd"] = d.t_second_ms_sd * 1e-3
    d["v_sep"] = G * d.t2 / 2
    d["v_sep_sd"] = G * d.t2_sd / 2
    d["dv"] = d.in_dv_ms_mean
    d["dv_sd"] = d.in_dv_ms_sd
    # the requested ratio: Δv replaced by the video initial velocity
    d["e_v0"] = d.v_sep / d.v0
    d["e_v0_sd"] = np.hypot(d.v_sep_sd / d.v0, d.v_sep * d.v0_sd / d.v0 ** 2)
    # variant: one initial velocity for all 27 (every drop is from 60 in)
    v0_all = float(d.v0.mean())
    d["e_v0_all"] = d.v_sep / v0_all
    d["e_v0_all_sd"] = d.v_sep_sd / v0_all
    # the campaign's own ratio, for reference
    d["e_dv"] = d.e_rebound_mean
    d["e_dv_sd"] = d.e_rebound_sd
    d["video_change"] = d.v0 + d.vf                    # whole velocity change of the tip
    d.attrs["v0_all"] = v0_all
    return d


def summary_stats(d: pd.DataFrame) -> dict:
    st = dict(n=int(len(d)), v0_all_mean=d.attrs["v0_all"])
    for key, col in [("dv", "e_dv"), ("v0", "e_v0"), ("v0_all", "e_v0_all")]:
        r = d[col] / d.video_ratio
        st[f"ratio_of_ratios_{key}_median"] = float(r.median())
        st[f"ratio_of_ratios_{key}_min"] = float(r.min())
        st[f"ratio_of_ratios_{key}_max"] = float(r.max())
        st[f"ballistic_{key}_min"] = float(d[col].min())
        st[f"ballistic_{key}_max"] = float(d[col].max())
        rho, p = stats.spearmanr(d.video_ratio, d[col])
        r_p, p_p = stats.pearsonr(d.video_ratio, d[col])
        st[f"spearman_{key}"], st[f"spearman_{key}_p"] = float(rho), float(p)
        st[f"pearson_{key}"], st[f"pearson_{key}_p"] = float(r_p), float(p_p)
    st["e_v0_over_e_dv_mean"] = float((d.e_v0 / d.e_dv).mean())
    st["e_v0_over_e_dv_min"] = float((d.e_v0 / d.e_dv).min())
    st["e_v0_over_e_dv_max"] = float((d.e_v0 / d.e_dv).max())
    st["dv_over_v0_mean"] = float((d.dv / d.v0).mean())
    st["video_ratio_min"], st["video_ratio_max"] = float(d.video_ratio.min()), float(d.video_ratio.max())
    st["max_abs_change_v0_all_vs_v0_pct"] = float((100 * (d.e_v0_all / d.e_v0 - 1)).abs().max())
    # denominators
    diff0 = d.dv - d.v0
    st["dv_minus_v0_mean"], st["dv_minus_v0_min"], st["dv_minus_v0_max"] = (
        float(diff0.mean()), float(diff0.min()), float(diff0.max()))
    st["dv_minus_v0_pct_mean"] = float((100 * diff0 / d.v0).mean())
    diffc = d.dv - d.video_change
    st["dv_minus_change_mean"], st["dv_minus_change_sd"] = float(diffc.mean()), float(diffc.std(ddof=1))
    st["dv_minus_change_pct_mean"] = float((100 * diffc / d.video_change).mean())
    st["dv_minus_change_min"], st["dv_minus_change_max"] = float(diffc.min()), float(diffc.max())
    # numerators
    st["vsep_over_vf_median"] = float((d.v_sep / d.vf).median())
    st["vsep_over_vf_min"], st["vsep_over_vf_max"] = float((d.v_sep / d.vf).min()), float((d.v_sep / d.vf).max())
    st["vsep_min"], st["vsep_max"] = float(d.v_sep.min()), float(d.v_sep.max())
    st["vf_min"], st["vf_max"] = float(d.vf.min()), float(d.vf.max())
    # factor the numerator would need for the ballistic ratio to match the video ratio
    st["numerator_factor_needed_median"] = float((d.video_ratio / d.e_v0).median())
    # base Δv minus video v0, read as a final velocity (impulse estimate, not the ballistic method)
    vf_imp = d.dv - d.v0
    st["impulse_vf_minus_video_mean"] = float((vf_imp - d.vf).mean())
    st["impulse_vf_minus_video_sd"] = float((vf_imp - d.vf).std(ddof=1))
    st["impulse_vf_pearson"], st["impulse_vf_pearson_p"] = [float(x) for x in stats.pearsonr(d.vf, vf_imp)]
    return st


def _scatter(ax, d, x, xs, y, ys, label=True, **kw):
    for b in BATCHES:
        e = d[d.batch == b]
        ax.errorbar(e[x], e[y], xerr=e[xs] if xs else None, yerr=e[ys] if ys else None,
                    fmt=MARK[b], ms=7, color=BATCH_COLOR[b], mec="white", mew=1.2, capsize=2.5,
                    elinewidth=1.1, label=BATCH_LABEL[b] if label else None, zorder=3, **kw)
    if x != "v_initial_down" and "specimen" in d:
        e = d[d.specimen.isin(SOFT)]
        ax.scatter(e[x], e[y], s=170, facecolors="none", edgecolors=INK, lw=1.0, zorder=4,
                   label=SOFT_LABEL if label else None)


def _equal(ax, lim, note="equal"):
    ax.plot(lim, lim, color=MUTED, lw=1.2, ls="--", zorder=0)
    span = lim[1] - lim[0]
    ax.text(lim[1] - 0.02 * span, lim[1] - 0.07 * span, note, color=MUTED, ha="right", fontsize=8)
    ax.set_xlim(lim); ax.set_ylim(lim)
    ax.set_aspect("equal")
    ax.grid(color=GRID, lw=0.8)


def figure(d: pd.DataFrame, st: dict):
    fig, axes = plt.subplots(1, 3, figsize=(16.5, 5.8))

    # a. the requested comparison
    ax = axes[0]
    for _, r in d.iterrows():
        ax.plot([r.video_ratio, r.video_ratio], [r.e_dv, r.e_v0], color=MUTED, lw=0.8, zorder=1)
    ax.scatter(d.video_ratio, d.e_dv, s=26, facecolor="white", edgecolor=MUTED, lw=1.0, zorder=2,
               label="campaign e_rebound (Δv of the base sensor)")
    _scatter(ax, d, "video_ratio", "video_ratio_sd", "e_v0", "e_v0_sd")
    _equal(ax, (0, 0.32))
    ax.set_xlabel("video: final / initial vertical velocity of the wired tip")
    ax.set_ylabel("ballistic: (g t_second / 2) / video initial velocity")
    ax.set_title("a. Ratio, with the video initial velocity in place of Δv", loc="left", color=INK,
                 fontsize=10)
    ax.text(0.03, 0.97,
            f"ballistic / video: median {st['ratio_of_ratios_v0_median']:.2f} "
            f"(range {st['ratio_of_ratios_v0_min']:.2f} to {st['ratio_of_ratios_v0_max']:.2f})\n"
            f"with Δv it was {st['ratio_of_ratios_dv_median']:.2f} "
            f"({st['ratio_of_ratios_dv_min']:.2f} to {st['ratio_of_ratios_dv_max']:.2f})\n"
            f"Spearman ρ = {st['spearman_v0']:.2f} (p = {st['spearman_v0_p']:.2g}), n = {st['n']}\n"
            f"same denominator in both, so ballistic / video\n= (g t_second / 2) / video final velocity",
            transform=ax.transAxes, va="top", fontsize=8.5, color=INK2)
    ax.legend(frameon=False, fontsize=8.2, loc="upper left", bbox_to_anchor=(0.0, 0.70))

    # b. the denominators: what the 1.4 % statement compared
    ax = axes[1]
    ax.errorbar(d.v0, d.dv, xerr=d.v0_sd, yerr=d.dv_sd, fmt="o", ms=7, mfc="white", mec=INK2,
                ecolor=MUTED, mew=1.3, elinewidth=0.9, capsize=2, zorder=2,
                label="video initial velocity only")
    ax.errorbar(d.video_change, d.dv, yerr=d.dv_sd, fmt="o", ms=7, color=INK2, mec="white",
                ecolor=MUTED, mew=1.0, elinewidth=0.9, capsize=2, zorder=3,
                label="video initial + final velocity\n(the tip's whole change through the impact)")
    _equal(ax, (4.3, 5.8))
    ax.set_xlabel("video velocity of the wired tip (m/s)")
    ax.set_ylabel("Δv of the base sensor, CH5 (m/s)")
    ax.set_title("b. Denominator: Δv is the initial plus the final velocity", loc="left", color=INK,
                 fontsize=10)
    ax.text(0.97, 0.03,
            f"Δv − video initial: mean {st['dv_minus_v0_mean']:+.2f} m/s "
            f"({st['dv_minus_v0_pct_mean']:+.0f} %)\n"
            f"Δv − video (initial + final): mean {st['dv_minus_change_mean']:+.2f} m/s "
            f"({st['dv_minus_change_pct_mean']:+.1f} %), SD {st['dv_minus_change_sd']:.2f}",
            transform=ax.transAxes, va="bottom", ha="right", fontsize=8.5, color=INK2)
    ax.legend(frameon=False, fontsize=8.2, loc="upper left")

    # c. the numerators: where the gap is, and what the 1.4 % agreement gives on this scale
    ax = axes[2]
    _scatter(ax, d, "vf", "vf_sd", "v_sep", "v_sep_sd", label=False)
    ax.errorbar(d.vf, d.dv - d.v0, xerr=d.vf_sd, fmt="D", ms=5.5, mfc="white", mec=INK2, ecolor=MUTED,
                mew=1.2, elinewidth=0.9, capsize=2, zorder=2,
                label="Δv − video initial velocity\n(base sensor; not the ballistic method)")
    _equal(ax, (0, 1.45))
    ax.set_xlabel("video: vertical velocity after impact (m/s, + up)")
    ax.set_ylabel("final velocity from the other method (m/s, + up)")
    ax.set_title("c. Numerator: final velocity (the swap does not touch it)", loc="left", color=INK,
                 fontsize=10)
    ax.text(0.03, 0.97,
            f"g t_second / 2 (filled, colored): median {st['vsep_over_vf_median']:.2f} × the video value\n"
            f"Δv − video initial (open): {st['impulse_vf_minus_video_mean']:+.2f} m/s on average, "
            f"SD {st['impulse_vf_minus_video_sd']:.2f},\n  Pearson r = {st['impulse_vf_pearson']:.2f} with the video",
            transform=ax.transAxes, va="top", fontsize=8.5, color=INK2)
    ax.legend(frameon=False, fontsize=8.2, loc="upper left", bbox_to_anchor=(0.0, 0.83))

    fig.suptitle("Ballistic method (issue #94) with the video initial velocity as its denominator, vs video "
                 "(each point: one specimen; bars: ±1 SD over drops)", x=0.01, ha="left", color=INK,
                 fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "11_ratio_ballistic_video_v0_vs_video.png", dpi=160, bbox_inches="tight",
                pad_inches=0.15)
    plt.close(fig)


def table_md(d: pd.DataFrame) -> str:
    h = ("| specimen | video ratio, vertical | ballistic, Δv (campaign) | ballistic, video initial velocity "
         "| ballistic, mean video initial velocity of all 27 | g t_second / 2 (m/s) | base Δv, CH5 (m/s) "
         "| video initial, down (m/s) | video final, up (m/s) |\n|---|---|---|---|---|---|---|---|---|\n")
    rows = []
    for _, r in d.iterrows():
        rows.append(f"| {r.specimen} | {r.video_ratio:.3f} ± {r.video_ratio_sd:.3f} | {r.e_dv:.3f} ± {r.e_dv_sd:.3f} "
                    f"| {r.e_v0:.3f} ± {r.e_v0_sd:.3f} | {r.e_v0_all:.3f} ± {r.e_v0_all_sd:.3f} "
                    f"| {r.v_sep:.3f} ± {r.v_sep_sd:.3f} | {r.dv:.2f} ± {r.dv_sd:.2f} "
                    f"| {r.v0:.2f} ± {r.v0_sd:.2f} | {r.vf:.3f} ± {r.vf_sd:.3f} |")
    return h + "\n".join(rows) + "\n"


def main():
    d = load()
    order = {b: i for i, b in enumerate(BATCHES)}
    d = d.sort_values(by=["batch", "specimen"], key=lambda s: s.map(order) if s.name == "batch" else s)
    st = summary_stats(d)
    figure(d, st)
    cols = ["specimen", "batch", "video_ratio", "video_ratio_sd", "e_dv", "e_dv_sd", "e_v0", "e_v0_sd",
            "e_v0_all", "e_v0_all_sd", "v_sep", "v_sep_sd", "t_second_ms_mean", "t_second_ms_sd",
            "dv", "dv_sd", "v0", "v0_sd", "vf", "vf_sd", "video_change"]
    d[cols].to_csv(RES / "ballistic_video_v0_summary.csv", index=False, float_format="%.4f")
    (RES / "ballistic_video_v0_table.md").write_text(table_md(d))
    (RES / "ballistic_video_v0_stats.json").write_text(json.dumps(st, indent=1))
    for k, v in st.items():
        print(f"{k}: {v:.4f}" if isinstance(v, float) else f"{k}: {v}")


if __name__ == "__main__":
    main()
