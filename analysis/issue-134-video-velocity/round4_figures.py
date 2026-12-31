"""Round 4 of issue #134 (2026-12-05): extra figures after re-tracking the tip
the white accelerometer cable enters.

Run after velocity_analysis.py and ballistic_and_short_window.py.

Figures:
  12  m * (v_f / v_i)^2 against T180 (m: specimen mass from the issue #114 table)
  13  the re-tracked tip against the tip tracked in rounds 1 to 3
  14  final/initial ratio from integrating the vertical accelerometer
      (whole record and pulse only, initial velocity from the video) against
      the video ratio
  15  the two tracking passes on the 80-degree designs, and where they join

Usage: python round4_figures.py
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

import track_tip as T  # noqa: E402
from make_figures import BATCH_COLOR, BATCH_LABEL, GRID, INK, INK2, MUTED, R4, SOFT_LABEL  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
OLD = RES / "upper_tip_rounds1-3"
FIG = HERE / "figures"
SOFT = ["corny6", "corny7", "corny8", "corny9"]       # 80-degree designs


def masses() -> pd.Series:
    d = pd.read_csv(HERE / "inputs" / "issue114_specimen_details.csv")
    return d.set_index("specimen_id")["mass_g"]


def _scatter(ax, d, x, xs, y, ys, label=True, soft_ring=False, ring_label=SOFT_LABEL):
    for b, c in BATCH_COLOR.items():
        e = d[d.batch == b]
        ax.errorbar(e[x], e[y], xerr=None if xs is None else e[xs], yerr=None if ys is None else e[ys],
                    fmt="o", ms=7, color=c, mec="white", mew=1.2, capsize=2.5, elinewidth=1.1,
                    label=BATCH_LABEL[b] if label else None, zorder=3)
    if soft_ring:
        e = d[d.specimen.isin(SOFT)]
        ax.scatter(e[x], e[y], s=170, facecolors="none", edgecolors=INK, lw=1.0, zorder=4,
                   label=ring_label if label else None)


def _equal(ax, lo, hi, note="equal"):
    ax.plot([lo, hi], [lo, hi], color=MUTED, lw=1.2, ls="--", zorder=0)
    ax.text(hi, hi, note + " ", color=MUTED, ha="right", va="bottom", fontsize=8)
    ax.set_xlim(lo, hi); ax.set_ylim(lo, hi); ax.set_aspect("equal")


def energy_table(summ: pd.DataFrame, clips: pd.DataFrame) -> pd.DataFrame:
    m = masses()
    c = clips[clips.status == "ok"].copy()
    c["mass_g"] = c.specimen.map(m)
    c["m_ratio2_g"] = c.mass_g * c.ratio ** 2
    c["m_ratio_z2_g"] = c.mass_g * c.ratio_z ** 2
    e = c.groupby("specimen").agg(mass_g=("mass_g", "first"),
                                  m_ratio2_mean=("m_ratio2_g", "mean"), m_ratio2_sd=("m_ratio2_g", "std"),
                                  m_ratio_z2_mean=("m_ratio_z2_g", "mean"),
                                  m_ratio_z2_sd=("m_ratio_z2_g", "std")).reset_index()
    return summ.merge(e, on="specimen")


def fig_energy(d: pd.DataFrame) -> dict:
    fig, ax = plt.subplots(figsize=(7.0, 5.0))
    _scatter(ax, d, "T180_mean", "T180_sd", "m_ratio2_mean", "m_ratio2_sd", soft_ring=True)
    for _, r in d.iterrows():
        if r.T180_mean < 0.96 or r.T180_mean > 1.15 or r.m_ratio2_mean > d.m_ratio2_mean.quantile(0.85):
            ax.annotate(r.specimen, (r.T180_mean, r.m_ratio2_mean), xytext=(6, 4), textcoords="offset points",
                        fontsize=8, color=INK2)
    rho, p = stats.spearmanr(d.T180_mean, d.m_ratio2_mean)
    r_p, p_p = stats.pearsonr(d.T180_mean, d.m_ratio2_mean)
    ax.set_xlabel("T180 (top peak / base peak, CFC 180), mean over drops 3 to 20")
    ax.set_ylabel("m · (v_f / v_i)²  (g)")
    ax.grid(color=GRID, lw=0.8)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    ax.set_title(f"Specimen mass times the squared rebound ratio, against T180 ({len(d)} specimens)\n"
                 f"Spearman ρ = {rho:.2f} (p = {p:.2g}), Pearson r = {r_p:.2f} (p = {p_p:.2g})\n"
                 f"bars: ±1 SD over the 3 filmed drops (m · ratio²) and over drops 3 to 20 (T180)",
                 loc="left", color=INK, fontsize=10)
    fig.tight_layout()
    fig.savefig(FIG / "12_mass_times_ratio_squared_vs_T180.png", dpi=160)
    plt.close(fig)
    return dict(spearman=rho, spearman_p=p, pearson=r_p, pearson_p=p_p, n=len(d))


def fig_old_new(new: pd.DataFrame, old: pd.DataFrame) -> dict:
    d = new.merge(old, on="specimen", suffixes=("", "_old"))
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.2))
    panels = [("ratio_mean", "ratio_sd", "a. Final / initial speed", 0.06, 0.22),
              ("v_initial_mean", "v_initial_sd", "b. Initial speed (m/s)", 4.1, 5.0),
              ("v_final_z_mean", "v_final_z_sd", "c. Final vertical velocity (m/s, + up)", 0.2, 0.85)]
    out = {}
    for k, (ax, (col, sd, title, lo, hi)) in enumerate(zip(axes, panels)):
        _scatter(ax, d, f"{col}_old", f"{sd}_old", col, sd, label=k == 0, soft_ring=True,
                 ring_label="80° designs (corny6 to corny9)")
        _equal(ax, lo, hi)
        ax.set_xlabel("upper tip (rounds 1 to 3, wrong tip)")
        ax.set_ylabel("tip the white cable enters (this round)")
        ax.grid(color=GRID, lw=0.8)
        ax.set_title(title, loc="left", color=INK, fontsize=10)
        diff = d[col] - d[f"{col}_old"]
        soft = d.specimen.isin(SOFT)
        ax.text(0.03, 0.97, f"new − old, 40° designs: mean {diff[~soft].mean():+.3f}, "
                            f"range {diff[~soft].min():+.3f} to {diff[~soft].max():+.3f}\n"
                            f"new − old, 80° designs: mean {diff[soft].mean():+.3f}, "
                            f"range {diff[soft].min():+.3f} to {diff[soft].max():+.3f}",
                transform=ax.transAxes, va="top", fontsize=7.8, color=INK2)
        out[col] = dict(mean_diff_40=float(diff[~soft].mean()), min_diff_40=float(diff[~soft].min()),
                        max_diff_40=float(diff[~soft].max()), mean_diff_80=float(diff[soft].mean()),
                        min_diff_80=float(diff[soft].min()), max_diff_80=float(diff[soft].max()),
                        rel_mean_diff_40=float((diff / d[f"{col}_old"])[~soft].mean()),
                        rel_mean_diff_80=float((diff / d[f"{col}_old"])[soft].mean()))
    axes[0].legend(frameon=False, fontsize=8, loc="lower right")
    fig.suptitle("Re-tracked tip (round 4) against the tip tracked in rounds 1 to 3, both with the 5 to 25 ms "
                 "final window\n(each point: one specimen, mean ± SD over its 3 filmed drops)", x=0.01, ha="left",
                 color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "13_new_tip_vs_old_tip.png", dpi=160)
    plt.close(fig)
    return out


def fig_ratio_integral(sw: pd.DataFrame) -> dict:
    """sw: ballistic_and_pulse_only_summary.csv (per specimen)."""
    d = sw.copy()
    v0 = -d.v_initial_z_mean                                   # downward speed, m/s
    d["video_ratio_z"] = d.ratio_z_mean
    d["video_ratio_z_sd"] = d.ratio_z_sd
    d["int_full_ratio"] = d.acc_vf_z_full_mean / v0
    d["int_full_ratio_sd"] = d.acc_vf_z_full_sd / v0
    d["int_pulse_ratio"] = d.acc_v_pulse_mean / v0
    d["int_pulse_ratio_sd"] = d.acc_v_pulse_sd / v0
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.4))
    panels = [("int_full_ratio", "int_full_ratio_sd", "a. Whole record: mean over the video's final window\n"
                                                        "(5 to 25 ms; 80° designs: 6 ms around the restored moment)"),
              ("int_pulse_ratio", "int_pulse_ratio_sd", "b. Pulse only: velocity where the pulse ends")]
    out = {}
    for k, (ax, (col, sd, title)) in enumerate(zip(axes, panels)):
        _scatter(ax, d, "video_ratio_z", "video_ratio_z_sd", col, sd, label=k == 0, soft_ring=True)
        _equal(ax, -0.28, 0.45)
        ax.axhline(0, color=MUTED, lw=0.7)
        ax.set_xlabel("video: final / initial vertical velocity")
        ax.set_ylabel("accelerometer integral (CH4) / video initial velocity")
        ax.grid(color=GRID, lw=0.8)
        ax.set_title(title, loc="left", color=INK, fontsize=10)
        err = d[col] - d.video_ratio_z
        r_p, p_p = stats.pearsonr(d.video_ratio_z, d[col])
        ax.text(0.03, 0.97, f"integral − video: mean {err.mean():+.3f}, SD {err.std():.3f},\n"
                            f"range {err.min():+.3f} to {err.max():+.3f}, RMS {np.sqrt((err ** 2).mean()):.3f}\n"
                            f"Pearson r = {r_p:.2f} (p = {p_p:.2g})",
                transform=ax.transAxes, va="top", fontsize=8, color=INK2)
        out[col] = dict(mean=float(err.mean()), sd=float(err.std()), min=float(err.min()), max=float(err.max()),
                        rms=float(np.sqrt((err ** 2).mean())), pearson=float(r_p), pearson_p=float(p_p),
                        median_ratio_of_ratios=float((d[col] / d.video_ratio_z).median()))
    axes[0].legend(frameon=False, fontsize=8, loc="lower right")
    fig.suptitle("Rebound ratio from integrating the vertical accelerometer (initial velocity from the video) "
                 "against the video ratio\neach point: one specimen; bars: ±1 SD over drops 1 to 20 "
                 "(integral) and the 3 filmed drops (video)", x=0.01, ha="left", color=INK, fontsize=10.5)
    fig.tight_layout()
    fig.savefig(FIG / "14_ratio_integral_vs_video.png", dpi=160)
    plt.close(fig)
    d[["specimen", "video_ratio_z", "video_ratio_z_sd", "int_full_ratio", "int_full_ratio_sd",
       "int_pulse_ratio", "int_pulse_ratio_sd"]].to_csv(RES / "ratio_integral_vs_video.csv", index=False,
                                                        float_format="%.4f")
    return out


def fig_passes(clips: pd.DataFrame) -> dict:
    """The two tracking passes on the 80-degree designs: distance between them
    and the vertical velocity of each, around impact."""
    rows = []
    soft_clips = sorted(c for c in clips["clip"] if any(c.startswith(s + "-") for s in SOFT))
    fig, axes = plt.subplots(2, 1, figsize=(10, 7.4), sharex=True)
    for c in soft_clips:
        stem = Path(c).stem
        tr = pd.read_csv(RES / "tracks" / f"{stem}_track.csv")
        meta = json.loads((RES / "tracks" / f"{stem}_meta.json").read_text())
        t50 = float(clips.set_index("clip").loc[c, "t50_frame"])
        t = (tr.frame.to_numpy() - t50) * T.DT_MS
        dist = np.hypot(tr.x_bwd - tr.x_fwd, tr.y_bwd - tr.y_fwd)
        axes[0].plot(t, dist, lw=1, color="#2a78d6", alpha=0.6)
        j = meta.get("join_frame_idx")
        if meta.get("joined") and j is not None:
            tj = (meta["window_start"] + j - t50) * T.DT_MS
            rows.append(dict(clip=c, join_ms_after_t50=round(tj, 2),
                             passes_agree_after_join=meta.get("passes_agree_after_join")))
            axes[0].plot([tj], [dist.iloc[j] if j < len(dist) else np.nan], "o", color=INK, ms=4)
        mm = 1e-3 * clips.set_index("clip").loc[c, "mm_per_px"]
        for col, lab, ls in (("x_bwd", "backward", "-"), ("x_fwd", "forward", "--")):
            v = -np.diff(tr[col].to_numpy()) * mm / (T.DT_MS * 1e-3)
            axes[1].plot(t[:-1] + T.DT_MS / 2, v, ls, lw=0.8, color="#eb6834" if col == "x_fwd" else "#2a78d6",
                         alpha=0.6)
    axes[0].set_ylabel("distance between the passes (px)")
    axes[0].set_yscale("symlog", linthresh=3)
    axes[0].axhline(3, color=MUTED, lw=0.8, ls=":")
    axes[0].text(-29, 3.3, "3 px: passes on the same housing", fontsize=8, color=MUTED)
    axes[0].set_title("80° designs (12 clips): backward pass (from rest) against forward pass (from free fall)\n"
                      "black dots: where the forward pass hands over to the backward pass",
                      loc="left", color=INK, fontsize=10)
    axes[1].set_ylabel("vertical velocity (m/s, + up)")
    axes[1].set_ylim(-5.5, 2.5)
    axes[1].plot([], [], "-", color="#2a78d6", label="backward pass")
    axes[1].plot([], [], "--", color="#eb6834", label="forward pass")
    axes[1].legend(frameon=False, fontsize=8, loc="lower right")
    for ax in axes:
        ax.axvspan(-25, -5, color="#f0efec", zorder=0)
        ax.axvspan(5, 25, color="#f0efec", zorder=0)
        ax.grid(color=GRID, lw=0.8)
    axes[1].set_xlim(-30, 60)
    axes[1].set_xlabel("time from impact t50 (ms); shaded: the initial and final windows")
    fig.tight_layout()
    fig.savefig(FIG / "15_tracking_passes_80deg.png", dpi=160)
    plt.close(fig)
    pd.DataFrame(rows).to_csv(RES / "join_80deg_per_clip.csv", index=False)
    return dict(join_ms=[r["join_ms_after_t50"] for r in rows])


def subset_stats(summ: pd.DataFrame, sw: pd.DataFrame, e: pd.DataFrame) -> dict:
    """The main numbers with and without the 80-degree designs, whose final
    window mostly falls where the wired tip and the middle tip overlap in the
    image."""
    out = {}
    for name, keep in (("all_27", lambda d: d), ("40deg_23", lambda d: d[~d.specimen.isin(SOFT)])):
        d = keep(summ)
        rho, p = stats.spearmanr(d.T180_mean, d.ratio_mean)
        r, pr = stats.pearsonr(d.T180_mean, d.ratio_mean)
        k = keep(e)
        rho2, p2 = stats.spearmanr(k.T180_mean, k.m_ratio2_mean)
        w = keep(sw)
        v0 = -w.v_initial_z_mean
        full = w.acc_vf_z_full_mean / v0 - w.ratio_z_mean
        pulse = w.acc_v_pulse_mean / v0 - w.ratio_z_mean
        fv = w.acc_vf_z_full_mean - w.v_final_z_mean
        pv = w.acc_v_pulse_mean - w.v_final_z_mean
        out[name] = dict(n=len(d), ratio_min=float(d.ratio_mean.min()), ratio_max=float(d.ratio_mean.max()),
                         ratio_vs_T180_spearman=float(rho), ratio_vs_T180_spearman_p=float(p),
                         ratio_vs_T180_pearson=float(r), ratio_vs_T180_pearson_p=float(pr),
                         m_ratio2_vs_T180_spearman=float(rho2), m_ratio2_vs_T180_spearman_p=float(p2),
                         int_full_ratio_err_mean=float(full.mean()), int_full_ratio_err_sd=float(full.std()),
                         int_pulse_ratio_err_mean=float(pulse.mean()), int_pulse_ratio_err_sd=float(pulse.std()),
                         int_full_vf_err_mean=float(fv.mean()), int_full_vf_err_sd=float(fv.std()),
                         int_full_vf_err_min=float(fv.min()), int_full_vf_err_max=float(fv.max()),
                         int_full_vf_rms=float(np.sqrt((fv ** 2).mean())),
                         int_pulse_vf_err_mean=float(pv.mean()), int_pulse_vf_err_sd=float(pv.std()),
                         int_pulse_vf_err_min=float(pv.min()), int_pulse_vf_err_max=float(pv.max()),
                         int_pulse_vf_rms=float(np.sqrt((pv ** 2).mean())),
                         int_full_median_ratio=float((w.acc_vf_z_full_mean / w.v_final_z_mean).median()),
                         vi_mean=float(d.v_initial_mean.mean()), vi_min=float(d.v_initial_mean.min()),
                         vi_max=float(d.v_initial_mean.max()), vi_sd=float(d.v_initial_mean.std()),
                         vf_min=float(d.v_final_mean.min()), vf_max=float(d.v_final_mean.max()),
                         max_within_specimen_ratio_sd=float(d.ratio_sd.max()))
    return out


def main():
    summ = pd.read_csv(RES / "specimen_summary.csv")
    clips = pd.read_csv(RES / "video_per_clip.csv")
    old = pd.read_csv(OLD / "specimen_summary.csv")
    # figure 13 compares the two tips over the same 5 to 25 ms window, so it
    # uses the round-4 summary (before the round-5 window of the 80-degree designs)
    summ_r4 = pd.read_csv(R4 / "specimen_summary.csv")
    sw = pd.read_csv(RES / "ballistic_and_pulse_only_summary.csv")
    e = energy_table(summ, clips)
    st = dict(energy=fig_energy(e), old_vs_new=fig_old_new(summ_r4, old), ratio_integral=fig_ratio_integral(sw),
              passes=fig_passes(clips), subsets=subset_stats(summ, sw, e))
    e[["specimen", "batch", "mass_g", "ratio_mean", "ratio_sd", "m_ratio2_mean", "m_ratio2_sd",
       "m_ratio_z2_mean", "m_ratio_z2_sd", "T180_mean", "T180_sd"]].to_csv(
        RES / "mass_times_ratio_squared.csv", index=False, float_format="%.4f")
    (RES / "round4_stats.json").write_text(json.dumps(st, indent=1))
    print(json.dumps(st, indent=1))


if __name__ == "__main__":
    main()
