"""Round 6 of issue #134 (2026-12-15): the final velocity is the largest upward
velocity after impact, for every specimen.

Justin's model has the block leave the structure after the collision and travel
upward ballistically, so the structure does no negative work on it. On the real
specimen, the closest equivalent is the moment the tip's upward velocity peaks:
before it the structure pushes the tip up, after it the structure pulls it
back. So the final velocity is now the peak upward (vertical) velocity after
impact, for all 27 specimens, and the carriage's final velocity is its own
peak, found the same way.

Video, per clip:
  * frame-to-frame vertical velocity of the tracked point (velocity_analysis.py:
    v = displacement x true height / (frame interval x perceived height)),
    blanked where the template match is poor (NCC < 0.45), with single-frame
    tracking glitches after impact removed (velocity_analysis.hampel);
  * averaged over N_FRAMES = 3 consecutive frames (3.1 ms), which is the
    displacement over 3 frames divided by 3 frame intervals;
  * the peak is the largest of those 3-frame means from t50 to t50 + 50 ms
    (t50: the impact time of velocity_analysis.py). The 3-frame mean sits at
    the centre of its 3 frames.
  * carriage: the same from its track (track_carriage.py), with its pixels
    divided by k (rebound_window.py), because the carriage face is nearer the
    camera than the tip.
  * sensitivity: the peak with 1, 5, 7 and 10 frames instead of 3.

Accelerometer, per drop (drops 1 to 20), CH4 integrated from the video initial
velocity (velocity_analysis.accel_drop), with the same 3.1 ms moving mean:
  a. whole record: the largest value from t50 to t50 + 50 ms, the same search
     as the video;
  b. pulse only: the value where the pulse ends (CH4, smoothed over 0.5 ms,
     below 10 % of its peak; ballistic_and_short_window.pulse_end), unchanged
     from rounds 2 to 5;
  c. first peak: the first local maximum after t50 (upward, at least 0.02 m/s
     more than the dips on either side; scipy find_peaks prominence), from the
     accelerometer alone. Check: the largest value within 3 ms of the
     specimen's mean video peak time gives the same numbers to within
     0.02 m/s.
  Sensitivity of a: the largest value from 0 to 30 ms instead of 0 to 50 ms.

Ratios: peak / video initial velocity, both vertical. The ballistic ratio of
issue #94 (inputs/ballistic/) is compared with the video ratio, with the base
Δv and with the video initial velocity as its denominator.

Outputs: figures 20 to 25, results/round6_*.csv, results/round6_table.md,
results/round6_stats.json.

Usage: python round6_peak_velocity.py   (after the round 5 pipeline; needs the
accelerometer CSVs in _cache/waveforms, see fetch_waveforms.py)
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
from scipy.ndimage import uniform_filter1d  # noqa: E402
from scipy.signal import find_peaks  # noqa: E402

import velocity_analysis as VA  # noqa: E402
from ballistic_and_short_window import carriage_height, load_ballistic, pulse_end, tip_height  # noqa: E402
from make_figures import BATCH_COLOR, BATCH_LABEL, GRID, INK, INK2, MUTED, ORDER, SOFT  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
TRACKS = RES / "tracks"
FIG = HERE / "figures"
G = 9.81
DT_MS = 1000.0 / 959.04
FS_KHZ = 50.0
N_FRAMES = 3                       # frames averaged for the peak (3.1 ms)
N_SENS = (1, 3, 5, 7, 10)
SEARCH = (0.0, 50.0)               # ms after t50 in which the peak is searched
NEAR_MS = 3.0                      # check: integral within this of the video peak time
PROMINENCE = 0.02                  # m/s; integral c: first local peak at least this prominent
MARK = {"corny": "o", "drran": "s", "2dran": "^"}
RING = "deform significantly (80° designs, corny6 to corny9)"
SPECS = [s for b in ["corny", "drran", "2dran"] for s in ORDER[b]]
PEAK_C = "#7b3fbf"                 # colour of the "from the video peak" ballistic path


# ----------------------------------------------------------------- video ----
def frame_mean(v: np.ndarray, n: int) -> np.ndarray:
    """Mean of n consecutive frame-to-frame velocities, at the centre of the
    n frames (at most one missing frame for n >= 3)."""
    if n == 1:
        return v.copy()
    return pd.Series(v).rolling(n, center=True, min_periods=n - 1).mean().to_numpy()


def deglitch(t: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Blank single-frame glitches after t50 (velocity_analysis.hampel). The
    impact itself is a monotonic change and is not touched."""
    out = v.copy()
    post = t >= 0
    out[post] = VA.hampel(np.where(post, v, np.nan))[post]
    return out


def tip_velocity(c: pd.Series) -> tuple[np.ndarray, np.ndarray]:
    stem = c["clip"].replace(".MP4", "")
    tr = pd.read_csv(TRACKS / f"{stem}_track.csv")
    x, ncc = tr.x_px.to_numpy(float), tr.ncc.to_numpy(float)
    t = (tr.frame.to_numpy()[:-1] + 0.5 - c.t50_frame) * DT_MS
    vz = -np.diff(x) * c.mm_per_px / DT_MS            # mm/ms = m/s, + up
    vz[(ncc[:-1] < 0.45) | (ncc[1:] < 0.45)] = np.nan
    return t, deglitch(t, vz)


def carriage_velocity(c: pd.Series, k: float) -> tuple[np.ndarray, np.ndarray]:
    stem = c["clip"].replace(".MP4", "")
    ca = pd.read_csv(TRACKS / f"{stem}_carriage.csv")
    x = ca.xc_px.to_numpy(float).copy()
    x[ca.ncc_c.to_numpy() < 0.6] = np.nan
    t = (ca.frame.to_numpy()[:-1] + 0.5 - c.t50_frame) * DT_MS
    vz = -np.diff(x) * c.mm_per_px / k / DT_MS
    return t, deglitch(t, vz)


def peak(t: np.ndarray, v: np.ndarray, lo=SEARCH[0], hi=SEARCH[1]) -> tuple[float, float]:
    m = (t >= lo) & (t <= hi) & np.isfinite(v)
    if not m.any():
        return np.nan, np.nan
    i = int(np.flatnonzero(m)[np.argmax(v[m])])
    return float(v[i]), float(t[i])


def window_mean(t, v, lo, hi):
    m = (t >= lo) & (t <= hi) & np.isfinite(v)
    return float(np.mean(v[m])) if m.sum() else np.nan


def video_peaks(clips: pd.DataFrame, shape: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    sh = shape.set_index("clip")
    rows, traces = [], {}
    for _, c in clips.iterrows():
        t, v = tip_velocity(c)
        k = float(sh.loc[c["clip"], "k"])
        tc, vc = carriage_velocity(c, k)
        r = dict(specimen=c.specimen, clip=c["clip"], v_initial_z=c.v_initial_z,
                 v_final_z_round5=c.v_final_z, t_restored_ms=sh.loc[c["clip"], "t_restored_ms"],
                 t_passes_part_ms=sh.loc[c["clip"], "t_passes_part_ms"], k=k)
        for n in N_SENS:
            r[f"v_peak_n{n}"], r[f"t_peak_n{n}"] = peak(t, frame_mean(v, n))
            r[f"carr_peak_n{n}"], r[f"carr_t_peak_n{n}"] = peak(tc, frame_mean(vc, n))
        r["v_peak"], r["t_peak_ms"] = r[f"v_peak_n{N_FRAMES}"], r[f"t_peak_n{N_FRAMES}"]
        r["carr_peak"], r["carr_t_peak_ms"] = r[f"carr_peak_n{N_FRAMES}"], r[f"carr_t_peak_n{N_FRAMES}"]
        r["carr_v_initial_z"] = window_mean(tc, vc, -25.0, -5.0)
        r["ratio_peak"] = r["v_peak"] / -c.v_initial_z
        # noise of the 3-frame mean: scatter about a straight line over free fall
        ff = (t >= -25) & (t <= -5)
        s3 = frame_mean(v, N_FRAMES)
        okf = ff & np.isfinite(s3)
        if okf.sum() > 5:
            fit = np.polyval(np.polyfit(t[okf], s3[okf], 1), t[okf])
            r["noise_3frame_ms"] = float(np.std(s3[okf] - fit, ddof=2))
        # how far the tip still rises after its peak, against free flight from the peak
        th, up = tip_height(c)
        okh = np.isfinite(up)
        z0 = float(np.interp(r["t_peak_ms"], th[okh], up[okh]))
        after = okh & (th >= r["t_peak_ms"])
        r["rise_after_peak_mm"] = float(np.max(up[after]) - z0)
        r["t_top_ms"] = float(th[after][np.argmax(up[after])])
        r["free_flight_rise_mm"] = float(r["v_peak"] ** 2 / (2 * G) * 1e3)
        r["track_end_ms"] = float(th[okh].max())
        rows.append(r)
        traces[c["clip"]] = dict(t=t, v=frame_mean(v, N_FRAMES), tc=tc, vc=frame_mean(vc, N_FRAMES))
    return pd.DataFrame(rows), traces


# --------------------------------------------------------- accelerometer ----
def first_peak(t: np.ndarray, v: np.ndarray) -> tuple[float, float]:
    """First local maximum of v after t50 (within the search window) that is
    upward and stands at least PROMINENCE above the dips on either side."""
    m = (t >= SEARCH[0]) & (t <= SEARCH[1])
    pk, _ = find_peaks(v[m], prominence=PROMINENCE)
    pk = [int(np.flatnonzero(m)[j]) for j in pk if v[m][j] > 0]
    return (float(v[pk[0]]), float(t[pk[0]])) if pk else (np.nan, np.nan)


def accel_peaks(spec: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    ns = int(round(N_FRAMES * DT_MS * FS_KHZ))
    grid = np.arange(-2.0, 60.0, 0.1)
    rows, med = [], {}
    for _, s in spec.iterrows():
        wf = VA.load_waveforms(s.specimen)
        v0 = s.v_initial_down
        vv = []
        for drop, g in wf.groupby("drop_number"):
            t = g.time_ms.to_numpy()
            a3 = g[["ch2_g", "ch3_g", "ch4_g"]].to_numpy(float)
            r = VA.accel_drop(t, a3.copy(), v0, -(VA.GAP_MS + VA.WIN_MS / 2))
            if r is None:
                continue
            tr, v = r["trace"]
            vz = v[:, 2]
            vs = uniform_filter1d(vz, ns)
            a_pk, a_t = peak(tr, vs)
            c_pk, c_t = peak(tr, vs, s.t_peak_mean - NEAR_MS, s.t_peak_mean + NEAR_MS)
            f_pk, f_t = first_peak(tr, vs)
            a30, _ = peak(tr, vs, SEARCH[0], 30.0)
            sens = {}
            for n in N_SENS:                      # the same averaging as the video's n frames
                vn = uniform_filter1d(vz, int(round(n * DT_MS * FS_KHZ)))
                sens[f"int_first_peak_n{n}"] = first_peak(tr, vn)[0]
                sens[f"int_peak_whole_n{n}"] = peak(tr, vn)[0]
            k4 = pulse_end(t, a3[:, 2])
            rows.append(dict(specimen=s.specimen, drop=int(drop), v0_video=v0, t50_ms=r["t50_ms"],
                             int_peak_whole=a_pk, int_t_peak_whole_ms=a_t,
                             int_pulse=float(vz[k4]), pulse_end_ms=float(tr[k4]),
                             int_first_peak=f_pk, int_t_first_peak_ms=f_t, int_peak_0_30=a30,
                             int_at_video_peak=c_pk, int_t_at_video_peak_ms=c_t,
                             int_at_search_end=float(np.interp(SEARCH[1], tr, vs)), **sens))
            vv.append(np.interp(grid, tr, vs, left=np.nan, right=np.nan))
        med[s.specimen] = (grid, np.nanmedian(np.array(vv), axis=0))
    return pd.DataFrame(rows), med


# ------------------------------------------------------------ aggregate ----
def per_specimen(vp: pd.DataFrame, summ: pd.DataFrame, specs: dict, sig: set) -> pd.DataFrame:
    a = vp.groupby("specimen").agg(
        n_clips=("clip", "count"),
        v_initial_down=("v_initial_z", lambda x: -x.mean()), v_initial_sd=("v_initial_z", "std"),
        v_peak_mean=("v_peak", "mean"), v_peak_sd=("v_peak", "std"),
        t_peak_mean=("t_peak_ms", "mean"), t_peak_sd=("t_peak_ms", "std"),
        ratio_mean=("ratio_peak", "mean"), ratio_sd=("ratio_peak", "std"),
        carr_peak_mean=("carr_peak", "mean"), carr_peak_sd=("carr_peak", "std"),
        carr_t_peak_mean=("carr_t_peak_ms", "mean"), carr_t_peak_sd=("carr_t_peak_ms", "std"),
        carr_v_initial_down=("carr_v_initial_z", lambda x: -x.mean()),
        v_final_round5=("v_final_z_round5", "mean"),
        **{f"v_peak_n{n}_mean": (f"v_peak_n{n}", "mean") for n in N_SENS},
        **{f"carr_peak_n{n}_mean": (f"carr_peak_n{n}", "mean") for n in N_SENS},
    ).reset_index()
    a["batch"] = a.specimen.map(lambda k: specs[k]["batch"])
    a["T180_mean"] = a.specimen.map(lambda k: specs[k]["T180_mean"])
    a["T180_sd"] = a.specimen.map(lambda k: specs[k]["T180_sd"])
    a["mass_g"] = a.specimen.map(lambda k: specs[k]["mass_g"])
    vp = vp.assign(m_ratio2=vp.specimen.map(lambda k: specs[k]["mass_g"]) * vp.ratio_peak ** 2)
    e = vp.groupby("specimen").m_ratio2.agg(["mean", "std"]).rename(columns={"mean": "m_ratio2_mean",
                                                                         "std": "m_ratio2_sd"})
    a = a.merge(e, left_on="specimen", right_index=True)
    a["ratio_round5"] = a.specimen.map(summ.set_index("specimen").ratio_z_mean)
    a["significant_deformation"] = a.specimen.isin(sig)
    a["carr_change"] = a.carr_v_initial_down + a.carr_peak_mean
    return a


def corr(x, y) -> dict:
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    r, p = stats.pearsonr(x[ok], y[ok])
    rho, prho = stats.spearmanr(x[ok], y[ok])
    return dict(r=float(r), r_p=float(p), rho=float(rho), rho_p=float(prho), n=int(ok.sum()))


def diff_stats(a, b) -> dict:
    d = np.asarray(a, float) - np.asarray(b, float)
    d = d[np.isfinite(d)]
    return dict(mean=float(d.mean()), sd=float(d.std(ddof=1)), min=float(d.min()), max=float(d.max()),
                rms=float(np.sqrt(np.mean(d ** 2))))


# ---------------------------------------------------------------- plots ----
def _scatter(ax, d, x, xs, y, ys, label=True, ring=True):
    for b in ["corny", "drran", "2dran"]:
        e = d[d.batch == b]
        ax.errorbar(e[x], e[y], xerr=None if xs is None else e[xs], yerr=None if ys is None else e[ys],
                    fmt=MARK[b], ms=7, color=BATCH_COLOR[b], mec="white", mew=1.2, capsize=2.5,
                    elinewidth=1.1, label=BATCH_LABEL[b] if label else None, zorder=3)
    if ring:
        e = d[d.significant_deformation]
        ax.scatter(e[x], e[y], s=190, facecolors="none", edgecolors=INK, lw=1.1, zorder=4,
                   label=RING if label else None)


def _equal(ax, lim, note="equal"):
    ax.plot(lim, lim, color=MUTED, lw=1.2, ls="--", zorder=0)
    span = lim[1] - lim[0]
    ax.text(lim[1] - 0.02 * span, lim[1] - 0.07 * span, note, color=MUTED, ha="right", fontsize=8)
    ax.set_xlim(lim); ax.set_ylim(lim)
    ax.set_aspect("equal")
    ax.grid(color=GRID, lw=0.8)


def fig_traces(d: pd.DataFrame, vp: pd.DataFrame, traces: dict, med: dict, acc_spec: pd.DataFrame):
    """Figure 20: every clip's 3-frame velocity, tip and carriage, with the
    peaks that were picked, and the median accelerometer integral."""
    fig, axes = plt.subplots(3, 9, figsize=(25, 9.6), sharex=True, sharey=True)
    shades = ["#2a78d6", "#5f9be3", "#93bdee"]
    ac = acc_spec.set_index("specimen")
    for ax, sp in zip(axes.ravel(), SPECS):
        ax.axvspan(*SEARCH, color="#f4f3f0", zorder=0)
        ax.axhline(0, color=MUTED, lw=0.8)
        for k, (_, c) in enumerate(vp[vp.specimen == sp].iterrows()):
            tr = traces[c["clip"]]
            ax.plot(tr["tc"], tr["vc"], "--", lw=0.9, color=INK2, alpha=0.75)
            ax.plot(tr["t"], tr["v"], "-", lw=1.3, color=shades[k % 3])
            ax.plot(c.t_peak_ms, c.v_peak, "o", ms=6.5, color="#d62728", mec="white", mew=0.8, zorder=6)
            ax.plot(c.carr_t_peak_ms, c.carr_peak, "s", ms=5, color=INK, mec="white", mew=0.7, zorder=6)
            if np.isfinite(c.t_passes_part_ms):
                ax.plot([c.t_passes_part_ms], [-0.75], "|", color=INK2, ms=8, mew=1.4)
        if sp in med:
            g, m = med[sp]
            ax.plot(g, m, color="#eb6834", lw=1.6, alpha=0.9)
            ax.plot(ac.loc[sp, "int_t_first_peak_ms_median"], ac.loc[sp, "int_first_peak_mean"], "D", ms=5.5,
                    color="#eb6834", mec="white", mew=0.7, zorder=5)
            ax.plot(ac.loc[sp, "int_t_peak_whole_ms_median"], ac.loc[sp, "int_peak_whole_mean"], "D", ms=5.5,
                    mfc="white", mec="#eb6834", mew=1.2, zorder=5)
        r = d.set_index("specimen").loc[sp]
        ax.set_title(f"{sp}{' (deforms)' if r.significant_deformation else ''}: peak {r.v_peak_mean:.2f} m/s",
                     loc="left", fontsize=9.5, color=INK, fontweight="bold" if r.significant_deformation else "normal")
        ax.set_xlim(-10, 60)
        ax.set_ylim(-1.0, 2.6)
        ax.grid(color=GRID, lw=0.7)
    for ax in axes[-1]:
        ax.set_xlabel("time from impact t50 (ms)")
    for ax in axes[:, 0]:
        ax.set_ylabel("vertical velocity (m/s, + up)\n3-frame (3.1 ms) mean")
    h = [plt.Line2D([], [], color=shades[0], lw=1.3),
         plt.Line2D([], [], color="#d62728", marker="o", ls="", ms=6.5, mec="white"),
         plt.Line2D([], [], color=INK2, lw=0.9, ls="--"),
         plt.Line2D([], [], color=INK, marker="s", ls="", ms=5, mec="white"),
         plt.Line2D([], [], color="#eb6834", lw=1.6),
         plt.Line2D([], [], color="#eb6834", marker="D", ls="", ms=5.5, mec="white"),
         plt.Line2D([], [], marker="D", ls="", ms=5.5, mfc="white", mec="#eb6834", mew=1.2),
         plt.Rectangle((0, 0), 1, 1, color="#f4f3f0"),
         plt.Line2D([], [], color=INK2, marker="|", ls="", ms=8, mew=1.4)]
    lab = ["wired tip, video, each filmed drop (one shade per drop)", "peak picked for the tip (the final velocity)",
           "carriage, video, each filmed drop", "peak picked for the carriage",
           "accelerometer integral, CH4 (median of drops 1 to 20)",
           "first peak of the integral after impact (mean of drops 1 to 20)",
           "largest value of the integral from 0 to 50 ms (mean of drops 1 to 20)",
           f"search window, {SEARCH[0]:.0f} to {SEARCH[1]:.0f} ms after impact",
           "80° designs: the two top housings separate (end of the overlap)"]
    fig.legend(h, lab, loc="lower left", ncol=3, frameon=False, fontsize=9, bbox_to_anchor=(0.01, 0.0))
    fig.suptitle("Round 6: the largest upward velocity after impact in every filmed drop, for the wired tip and the "
                 "carriage, and the same peak of the integrated accelerometer", x=0.01, ha="left", color=INK,
                 fontsize=12)
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    fig.savefig(FIG / "20_peak_velocity_traces.png", dpi=120)
    plt.close(fig)


def fig_t180(d: pd.DataFrame, st: dict):
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.6))
    for ax, (y, ys, lab, key) in zip(axes, [("ratio_mean", "ratio_sd", "peak / initial vertical velocity", "ratio"),
                                            ("m_ratio2_mean", "m_ratio2_sd", "m·(v_peak / v_i)² (g)", "energy")]):
        _scatter(ax, d, "T180_mean", "T180_sd", y, ys, label=key == "ratio")
        ax.grid(color=GRID, lw=0.8)
        ax.set_xlabel("T180 (issue #114, drops 3 to 20)")
        ax.set_ylabel(lab)
        c = st[f"t180_{key}"]
        ax.text(0.97, 0.97, f"Spearman ρ = {c['rho']:.2f} (p = {c['rho_p']:.2g})\n"
                            f"Pearson r = {c['r']:.2f} (p = {c['r_p']:.2g}), n = {c['n']}\n"
                            f"40° designs only: ρ = {st[f't180_{key}_40']['rho']:.2f} "
                            f"(p = {st[f't180_{key}_40']['rho_p']:.2g})",
                transform=ax.transAxes, va="top", ha="right", fontsize=8.5, color=INK2)
    axes[0].legend(frameon=False, fontsize=8.5, loc="upper right", bbox_to_anchor=(1.0, 0.84))
    axes[0].set_title("a. Ratio of the peak upward velocity to the initial velocity", loc="left", color=INK,
                      fontsize=10)
    axes[1].set_title("b. Mass times the ratio squared", loc="left", color=INK, fontsize=10)
    fig.suptitle("Round 6: final velocity = peak upward velocity after impact (each point: one specimen, mean ± SD "
                 "over its 3 filmed drops)", x=0.01, ha="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "21_peak_ratio_vs_T180.png", dpi=160)
    plt.close(fig)


def fig_integral(d: pd.DataFrame, st: dict):
    fig, axes = plt.subplots(2, 3, figsize=(17, 11.2))
    panels = [("int_peak_whole", "a. Whole record: largest value\nfrom 0 to 50 ms after impact (same search as video)"),
              ("int_pulse", "b. Pulse only: value where the pulse ends\n(CH4 < 10 % of its peak, about 2 ms after impact)"),
              ("int_first_peak", "c. First peak of the integral after impact\n(from the accelerometer alone)")]
    for j, (key, title) in enumerate(panels):
        for i, kind in enumerate(["v", "ratio"]):
            ax = axes[i, j]
            if kind == "v":
                x, xs, y, ys = "v_peak_mean", "v_peak_sd", f"{key}_mean", f"{key}_sd"
                lim = (-0.3, 2.9)
                ax.set_xlabel("video: peak upward velocity of the wired tip (m/s)")
                ax.set_ylabel("accelerometer integral, CH4 (m/s, + up)")
            else:
                x, xs, y, ys = "ratio_mean", "ratio_sd", f"{key}_ratio_mean", f"{key}_ratio_sd"
                lim = (-0.06, 0.68)
                ax.set_xlabel("video: peak / initial vertical velocity")
                ax.set_ylabel("integral / video initial vertical velocity")
            _scatter(ax, d, x, xs, y, ys, label=(i == 0 and j == 0))
            ax.axhline(0, color=MUTED, lw=0.7)
            _equal(ax, lim)
            s = st[f"integral_{key}_{kind}"]
            unit = " m/s" if kind == "v" else ""
            ax.text(0.03, 0.97, f"Pearson r = {s['r']:.2f} (p = {s['r_p']:.2g}), "
                                f"Spearman ρ = {s['rho']:.2f}\n"
                                f"integral − video: mean {s['mean']:+.2f}{unit}, SD {s['sd']:.2f}\n"
                                f"range {s['min']:+.2f} to {s['max']:+.2f}, RMS {s['rms']:.2f}{unit}\n"
                                f"80° designs: mean {s['mean_80']:+.2f}{unit}\n"
                                f"40° designs: mean {s['mean_40']:+.2f}{unit}, SD {s['sd_40']:.2f}, "
                                f"r = {s['r_40']:.2f}",
                    transform=ax.transAxes, va="top", fontsize=8.3, color=INK2)
            if i == 0:
                ax.set_title(title, loc="left", color=INK, fontsize=10)
    axes[0, 0].legend(frameon=False, fontsize=8, loc="lower right")
    fig.suptitle("Round 6: peak upward velocity after impact, accelerometer integral (initial value from the video) vs "
                 "video. Top: velocities; bottom: the same divided by the video initial velocity. Each point: one "
                 "specimen, mean ± SD (integral: drops 1 to 20; video: 3 filmed drops)", x=0.01, ha="left",
                 color=INK, fontsize=10.5, wrap=True)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(FIG / "22_peak_integral_vs_video.png", dpi=150)
    plt.close(fig)


def fig_ballistic(d: pd.DataFrame, st: dict):
    fig, axes = plt.subplots(1, 3, figsize=(17, 6.0))
    ax = axes[0]
    for _, r in d.iterrows():
        ax.plot([r.ratio_mean, r.ratio_mean], [r.e_dv, r.e_v0], color=MUTED, lw=0.8, zorder=1)
    ax.scatter(d.ratio_mean, d.e_dv, s=26, facecolor="white", edgecolor=MUTED, lw=1.0, zorder=2,
               label="campaign e_rebound = (g t_second / 2) / Δv")
    _scatter(ax, d, "ratio_mean", "ratio_sd", "e_v0", "e_v0_sd")
    _equal(ax, (0, 0.5))
    ax.set_xlabel("video: peak upward / initial vertical velocity of the wired tip")
    ax.set_ylabel("ballistic: (g t_second / 2) / video initial velocity\n(open: / Δv, the campaign's e_rebound)")
    ax.set_title("a. Ratio of final to initial velocity", loc="left", color=INK, fontsize=10)
    s1, s2 = st["ballistic_ratio_v0"], st["ballistic_ratio_dv"]
    ax.text(0.03, 0.97, f"with the video initial velocity (filled): ballistic / video\n"
                        f"  median {s1['ratio_median']:.2f} (range {s1['ratio_min']:.2f} to {s1['ratio_max']:.2f}); "
                        f"Pearson r = {s1['r']:.2f},\n  Spearman ρ = {s1['rho']:.2f} (p = {s1['rho_p']:.2g})\n"
                        f"with Δv (open): median {s2['ratio_median']:.2f}; r = {s2['r']:.2f}, ρ = {s2['rho']:.2f}",
            transform=ax.transAxes, va="top", fontsize=8.3, color=INK2)
    ax.legend(frameon=False, fontsize=7.8, loc="upper left", bbox_to_anchor=(0.0, 0.78))

    ax = axes[1]
    _scatter(ax, d, "v_peak_mean", "v_peak_sd", "v_sep_mean", "v_sep_sd", label=False)
    _equal(ax, (0, 2.0))
    ax.set_xlabel("video: peak upward velocity of the wired tip (m/s)")
    ax.set_ylabel("ballistic: v_sep = g t_second / 2 (m/s)")
    ax.set_title("b. Numerator: final velocity", loc="left", color=INK, fontsize=10)
    s = st["ballistic_numerator"]
    ax.text(0.03, 0.97, f"ballistic − video: mean {s['mean']:+.2f} m/s (range {s['min']:+.2f} to {s['max']:+.2f})\n"
                        f"video / ballistic: median {s['video_over_ballistic_median']:.1f}\n"
                        f"Pearson r = {s['r']:.2f}, Spearman ρ = {s['rho']:.2f} (p = {s['rho_p']:.2g})",
            transform=ax.transAxes, va="top", fontsize=8.3, color=INK2)

    ax = axes[2]
    ax.errorbar(d.v_initial_down, d.in_dv_ms_mean, xerr=d.v_initial_sd, yerr=d.in_dv_ms_sd, fmt="o", ms=6.5,
                mfc="white", mec=INK2, ecolor=MUTED, mew=1.2, elinewidth=0.9, capsize=2, zorder=2,
                label="wired tip: initial velocity only")
    _scatter(ax, d, "carr_change", None, "in_dv_ms_mean", "in_dv_ms_sd", label=False)
    _equal(ax, (4.3, 5.8))
    ax.set_xlabel("video velocity (m/s)\nfilled: carriage, initial + peak upward velocity; open: tip initial")
    ax.set_ylabel("Δv of the base sensor, CH5 (m/s)")
    ax.set_title("c. Denominator: Δv against the carriage's whole change", loc="left", color=INK, fontsize=10)
    s = st["dv_vs_carriage_change"]
    ax.text(0.97, 0.03, f"Δv − carriage (initial + peak): mean {s['mean']:+.2f} m/s, SD {s['sd']:.2f}\n"
                        f"  ({s['mean_pct']:+.1f} %); Pearson r = {s['r']:.2f}\n"
                        f"Δv − tip initial: mean {st['dv_minus_v0']['mean']:+.2f} m/s",
            transform=ax.transAxes, va="bottom", ha="right", fontsize=8.3, color=INK2)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    fig.suptitle("Round 6: ballistic method (issue #94) vs video, with the video final velocity taken as the peak "
                 "upward velocity after impact (each point: one specimen; bars: ±1 SD over drops)",
                 x=0.01, ha="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "23_peak_ratio_ballistic_vs_video.png", dpi=160, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig_height(d: pd.DataFrame, clips: pd.DataFrame, vp: pd.DataFrame, examples):
    fig, axes = plt.subplots(2, 4, figsize=(21, 9.2), sharex=True, sharey=True)
    b = d.set_index("specimen")
    shades = ["#2a78d6", "#5f9be3", "#93bdee"]
    vpi = vp.set_index("clip")
    for ax, sp in zip(axes.ravel(), examples):
        cs = clips[clips.specimen == sp]
        ax.axhline(0, color=MUTED, lw=0.9)
        for k, (_, c) in enumerate(cs.iterrows()):
            t, up = tip_height(c)
            ax.plot(t, up, "-", lw=1.6, color=shades[k % 3],
                    label="video, wired tip, each filmed drop" if k == 0 else None)
            tc, uc = carriage_height(c)
            ax.plot(tc, uc, "--", lw=1.0, color=INK2, alpha=0.8,
                    label="video, carriage, each filmed drop" if k == 0 else None)
            p = vpi.loc[c["clip"]]
            ok = np.isfinite(up)
            z0 = float(np.interp(p.t_peak_ms, t[ok], up[ok]))
            tt = np.linspace(p.t_peak_ms, 100, 300)
            zz = z0 + p.v_peak * (tt - p.t_peak_ms) - 0.5 * G * ((tt - p.t_peak_ms) * 1e-3) ** 2 * 1e3
            ax.plot(tt, zz, ":", lw=1.8, color=PEAK_C,
                    label="free flight from the video peak (Justin's model): leaves at the peak velocity" if k == 0
                    else None)
            ax.plot(p.t_peak_ms, z0, "o", ms=6, color=PEAK_C, mec="white", mew=0.8, zorder=5)
        ts, vs = b.loc[sp, "t_second_ms_mean"], b.loc[sp, "v_sep_mean"]
        tt = np.linspace(0, ts, 200)
        ax.plot(tt, vs * tt - 0.5 * G * (tt * 1e-3) ** 2 * 1e3, color="#eb6834", lw=2.2,
                label="ballistic model of issue #94: leaves at impact with g t_second / 2, lands at t_second")
        ax.axvline(ts, color="#eb6834", lw=1.0, ls="--")
        ax.set_xlim(-5, 100)
        ax.set_ylim(-6, 60)
        ax.grid(color=GRID, lw=0.8)
        ax.set_title(f"{sp}{' (deforms)' if b.loc[sp, 'significant_deformation'] else ''}: video peak "
                     f"{b.loc[sp, 'v_peak_mean']:.2f} m/s at {b.loc[sp, 't_peak_mean']:.0f} ms;\n"
                     f"ballistic v_sep {vs:.2f} m/s, t_second {ts:.0f} ms", loc="left", color=INK, fontsize=9.5)
    for ax in axes[-1]:
        ax.set_xlabel("time after impact t50 (ms)")
    for ax in axes[:, 0]:
        ax.set_ylabel("height above the position at impact (mm)")
    h, lab = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower left", ncol=2, frameon=False, fontsize=9, bbox_to_anchor=(0.01, 0.0))
    fig.suptitle("Round 6: where the wired tip goes after impact (video), where it would go if it flew freely from its "
                 "peak upward velocity, and the hop the ballistic method assumes", x=0.01, ha="left", color=INK,
                 fontsize=11)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(FIG / "24_tip_height_peak_vs_ballistic.png", dpi=140)
    plt.close(fig)


def fig_carriage(d: pd.DataFrame, st: dict):
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 6.2))
    ax = axes[0]
    _scatter(ax, d, "carr_peak_mean", "carr_peak_sd", "v_peak_mean", "v_peak_sd")
    _equal(ax, (0, 2.0))
    ax.set_xlabel("carriage: peak upward velocity after impact (m/s)")
    ax.set_ylabel("wired tip: peak upward velocity after impact (m/s)")
    s = st["tip_minus_carriage"]
    ax.text(0.03, 0.97, f"tip − carriage, 40° designs: mean {s['mean_40']:+.2f} m/s "
                        f"(range {s['min_40']:+.2f} to {s['max_40']:+.2f})\n"
                        f"tip − carriage, 80° designs: mean {s['mean_80']:+.2f} m/s "
                        f"(range {s['min_80']:+.2f} to {s['max_80']:+.2f})\n"
                        f"drran2 (carriage {d.set_index('specimen').loc['drran2', 'carr_peak_mean']:.2f} m/s): "
                        f"its carriage track oscillates, see figure 20",
            transform=ax.transAxes, va="top", fontsize=8.3, color=INK2)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.set_title("a. Peak upward velocity, each body's own peak", loc="left", color=INK, fontsize=10)
    ax = axes[1]
    _scatter(ax, d, "carr_t_peak_mean", "carr_t_peak_sd", "t_peak_mean", "t_peak_sd", label=False)
    _equal(ax, (0, 45))
    ax.set_xlabel("carriage: time of its peak (ms after impact t50)")
    ax.set_ylabel("wired tip: time of its peak (ms after impact t50)")
    ax.set_title("b. When each peak comes", loc="left", color=INK, fontsize=10)
    ax.text(0.03, 0.97, f"40° designs: tip {st['t_peak_40_min']:.1f} to {st['t_peak_40_max']:.1f} ms, "
                        f"carriage {st['carr_t_peak_min']:.1f} to {st['carr_t_peak_max']:.1f} ms\n"
                        f"80° designs: tip {st['t_peak_80_min']:.1f} to {st['t_peak_80_max']:.1f} ms",
            transform=ax.transAxes, va="top", fontsize=8.3, color=INK2)
    fig.suptitle("Round 6: peak upward velocity of the wired tip against that of the carriage (each point: one "
                 "specimen, mean ± SD over its 3 filmed drops)", x=0.01, ha="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "25_tip_vs_carriage_peak_velocity.png", dpi=160)
    plt.close(fig)


# ----------------------------------------------------------------- table ----
def table_md(d: pd.DataFrame) -> str:
    def pm(m, sd, f="{:.3f}"):
        if not np.isfinite(m):
            return ""
        return f.format(m) + ("" if not np.isfinite(sd) else " ± " + f.format(sd))
    s = d.set_index("specimen")
    lines = ["| specimen | initial velocity, down (m/s) | peak upward velocity (m/s) | peak time (ms) "
             "| ratio peak/initial | round 5 ratio | T180 | m·ratio² (g) | carriage peak (m/s) | carriage peak time (ms) "
             "| integral, largest 0 to 50 ms (m/s) | integral, pulse only (m/s) | integral, first peak (m/s) "
             "| ballistic ratio (Δv) | ballistic ratio (video v_i) | g t_second / 2 (m/s) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for sp in SPECS:
        r = s.loc[sp]
        star = " *" if r.significant_deformation else ""
        lines.append(
            f"| {sp}{star} | {pm(r.v_initial_down, r.v_initial_sd, '{:.2f}')} | {pm(r.v_peak_mean, r.v_peak_sd)} | "
            f"{pm(r.t_peak_mean, r.t_peak_sd, '{:.1f}')} | {pm(r.ratio_mean, r.ratio_sd)} | {r.ratio_round5:.3f} | "
            f"{pm(r.T180_mean, r.T180_sd)} | {pm(r.m_ratio2_mean, r.m_ratio2_sd)} | "
            f"{pm(r.carr_peak_mean, r.carr_peak_sd)} | {pm(r.carr_t_peak_mean, r.carr_t_peak_sd, '{:.1f}')} | "
            f"{pm(r.int_peak_whole_mean, r.int_peak_whole_sd)} | {pm(r.int_pulse_mean, r.int_pulse_sd)} | "
            f"{pm(r.int_first_peak_mean, r.int_first_peak_sd)} | {pm(r.e_dv, r.e_dv_sd)} | "
            f"{pm(r.e_v0, r.e_v0_sd)} | {pm(r.v_sep_mean, r.v_sep_sd)} |")
    return "\n".join(lines) + "\n"


def main():
    specs = json.loads((HERE / "inputs" / "specimens.json").read_text())
    clips = pd.read_csv(RES / "video_per_clip.csv")
    clips = clips[clips.status == "ok"]
    shape = pd.read_csv(RES / "shape_per_clip.csv")
    sig = set(pd.read_csv(RES / "shape_per_specimen.csv").query("significant_deformation").specimen)
    summ = pd.read_csv(RES / "specimen_summary.csv")

    vp, traces = video_peaks(clips, shape)
    d = per_specimen(vp, summ, specs, sig)

    acc, med = accel_peaks(d)
    agg = {"int_t_peak_whole_ms": ["median"], "int_t_first_peak_ms": ["median"], "pulse_end_ms": ["median"]}
    for k in ["int_peak_whole", "int_pulse", "int_first_peak", "int_at_video_peak", "int_peak_0_30",
              "int_at_search_end"]:
        agg[k] = ["mean", "std"]
    a = acc.groupby("specimen").agg(agg)
    a.columns = [f"{c}_{s if s != 'std' else 'sd'}" for c, s in a.columns]
    d = d.merge(a.reset_index(), on="specimen")
    for k in ["int_peak_whole", "int_pulse", "int_first_peak", "int_at_video_peak", "int_peak_0_30"]:
        d[f"{k}_ratio_mean"] = d[f"{k}_mean"] / d.v_initial_down
        d[f"{k}_ratio_sd"] = d[f"{k}_sd"] / d.v_initial_down

    bal = load_ballistic()
    d = d.merge(bal[["specimen", "in_dv_ms_mean", "in_dv_ms_sd", "t_second_ms_mean", "t_second_ms_sd",
                     "e_rebound_mean", "e_rebound_sd", "v_sep_mean", "v_sep_sd"]], on="specimen", how="left")
    d["e_dv"], d["e_dv_sd"] = d.e_rebound_mean, d.e_rebound_sd
    d["e_v0"], d["e_v0_sd"] = d.v_sep_mean / d.v_initial_down, d.v_sep_sd / d.v_initial_down

    soft = d.significant_deformation
    st: dict = dict(n_frames=N_FRAMES, frame_ms=DT_MS, search_ms=list(SEARCH),
                    noise_3frame_ms_median=float(vp.noise_3frame_ms.median()),
                    noise_3frame_ms_max=float(vp.noise_3frame_ms.max()))
    st["t180_ratio"] = corr(d.T180_mean, d.ratio_mean)
    st["t180_energy"] = corr(d.T180_mean, d.m_ratio2_mean)
    st["t180_ratio_40"] = corr(d.T180_mean[~soft], d.ratio_mean[~soft])
    st["t180_energy_40"] = corr(d.T180_mean[~soft], d.m_ratio2_mean[~soft])
    for k in ["int_peak_whole", "int_pulse", "int_first_peak", "int_at_video_peak", "int_peak_0_30"]:
        for kind, x, y in [("v", "v_peak_mean", f"{k}_mean"), ("ratio", "ratio_mean", f"{k}_ratio_mean")]:
            s = {**corr(d[x], d[y]), **diff_stats(d[y], d[x])}
            s["mean_80"] = float((d[y] - d[x])[soft].mean())
            s["mean_40"] = float((d[y] - d[x])[~soft].mean())
            s["sd_40"] = float((d[y] - d[x])[~soft].std(ddof=1))
            s["r_40"] = corr(d[x][~soft], d[y][~soft])["r"]
            s["r_40_p"] = corr(d[x][~soft], d[y][~soft])["r_p"]
            s["mean_80_pct"] = float((100 * (d[y] - d[x]) / d[x])[soft].mean())
            s["mean_40_pct"] = float((100 * (d[y] - d[x]) / d[x])[~soft].mean())
            s["median_ratio_integral_over_video"] = float((d[y] / d[x]).median())
            st[f"integral_{k}_{kind}"] = s
    st["int_first_peak_t_minus_video_t"] = diff_stats(d.int_t_first_peak_ms_median, d.t_peak_mean)
    st["int_first_vs_at_video_peak_max_abs"] = float((d.int_first_peak_mean - d.int_at_video_peak_mean).abs().max())
    st["int_first_peak_missing_drops"] = int(acc.int_first_peak.isna().sum())
    st["pulse_end_ms_range"] = [float(acc.pulse_end_ms.quantile(0.25)), float(acc.pulse_end_ms.quantile(0.75))]
    st["integral_t_peak_whole_40_min"] = float(d.int_t_peak_whole_ms_median[~soft].min())
    st["integral_peak_at_search_end_n_specimens"] = int(
        (acc.groupby("specimen").int_t_peak_whole_ms.median() > SEARCH[1] - 1).sum())
    st["integral_t_peak_whole_80"] = {sp: float(v) for sp, v in
                                      acc[acc.specimen.isin(sig)].groupby("specimen").int_t_peak_whole_ms.median().items()}
    for key, col in [("ballistic_ratio_v0", "e_v0"), ("ballistic_ratio_dv", "e_dv")]:
        q = d[col] / d.ratio_mean
        st[key] = {**corr(d.ratio_mean, d[col]), "ratio_median": float(q.median()), "ratio_min": float(q.min()),
                   "ratio_max": float(q.max())}
    st["ballistic_numerator"] = {**corr(d.v_peak_mean, d.v_sep_mean), **diff_stats(d.v_sep_mean, d.v_peak_mean),
                                 "video_over_ballistic_median": float((d.v_peak_mean / d.v_sep_mean).median())}
    s = {**corr(d.carr_change, d.in_dv_ms_mean), **diff_stats(d.in_dv_ms_mean, d.carr_change)}
    s["mean_pct"] = float((100 * (d.in_dv_ms_mean - d.carr_change) / d.carr_change).mean())
    st["dv_vs_carriage_change"] = s
    st["dv_minus_v0"] = diff_stats(d.in_dv_ms_mean, d.v_initial_down)
    dd = d.v_peak_mean - d.carr_peak_mean
    st["tip_minus_carriage"] = dict(mean_40=float(dd[~soft].mean()), min_40=float(dd[~soft].min()),
                                    max_40=float(dd[~soft].max()), mean_80=float(dd[soft].mean()),
                                    min_80=float(dd[soft].min()), max_80=float(dd[soft].max()),
                                    **{k: v for k, v in corr(d.carr_peak_mean, d.v_peak_mean).items()})
    st["t_peak_40_min"], st["t_peak_40_max"] = float(vp[~vp.specimen.isin(sig)].t_peak_ms.min()), \
        float(vp[~vp.specimen.isin(sig)].t_peak_ms.max())
    st["t_peak_80_min"], st["t_peak_80_max"] = float(vp[vp.specimen.isin(sig)].t_peak_ms.min()), \
        float(vp[vp.specimen.isin(sig)].t_peak_ms.max())
    st["carr_t_peak_min"], st["carr_t_peak_max"] = float(vp.carr_t_peak_ms.min()), float(vp.carr_t_peak_ms.max())
    v80 = vp[vp.specimen.isin(sig)]
    st["t_restored_minus_t_peak_80"] = diff_stats(v80.t_restored_ms, v80.t_peak_ms)
    st["t_peak_minus_passes_part_80_min"] = float((v80.t_peak_ms - v80.t_passes_part_ms).min())
    for grp, m in [("40", ~vp.specimen.isin(sig)), ("80", vp.specimen.isin(sig))]:
        st[f"rise_after_peak_{grp}_mm"] = [float(vp.rise_after_peak_mm[m].min()), float(vp.rise_after_peak_mm[m].max())]
        st[f"free_flight_rise_{grp}_mm"] = [float(vp.free_flight_rise_mm[m].min()),
                                           float(vp.free_flight_rise_mm[m].max())]
        st[f"t_top_{grp}_ms"] = [float(vp.t_top_ms[m].min()), float(vp.t_top_ms[m].max())]
    st["v_sep_range"] = [float(d.v_sep_mean.min()), float(d.v_sep_mean.max())]
    st["carr_peak_range"] = [float(d.carr_peak_mean.min()), float(d.carr_peak_mean.max())]
    st["tip_minus_carriage_per_specimen"] = {r.specimen: float(r.v_peak_mean - r.carr_peak_mean)
                                             for _, r in d.iterrows()}
    st["v_peak_40_range"] = [float(d.v_peak_mean[~soft].min()), float(d.v_peak_mean[~soft].max())]
    st["v_peak_80_range"] = [float(d.v_peak_mean[soft].min()), float(d.v_peak_mean[soft].max())]
    st["ratio_40_range"] = [float(d.ratio_mean[~soft].min()), float(d.ratio_mean[~soft].max())]
    st["ratio_80_range"] = [float(d.ratio_mean[soft].min()), float(d.ratio_mean[soft].max())]
    st["ratio_sd_max"] = float(d.ratio_sd.max())
    st["peak_over_round5_40_median"] = float((d.v_peak_mean / d.v_final_round5)[~soft].median())
    st["peak_over_round5_80_median"] = float((d.v_peak_mean / d.v_final_round5)[soft].median())
    # sensitivity to the number of frames averaged
    sens = []
    iw = {n: acc.groupby("specimen")[f"int_peak_whole_n{n}"].mean().reindex(d.specimen).to_numpy() for n in N_SENS}
    ifp = {n: acc.groupby("specimen")[f"int_first_peak_n{n}"].mean().reindex(d.specimen).to_numpy() for n in N_SENS}
    for n in N_SENS:
        vp_n = vp.assign(r=vp[f"v_peak_n{n}"] / -vp.v_initial_z)
        rn = vp_n.groupby("specimen").r.mean().reindex(d.specimen).to_numpy()
        vn = vp.groupby("specimen")[f"v_peak_n{n}"].mean().reindex(d.specimen).to_numpy()
        cn = vp.groupby("specimen")[f"carr_peak_n{n}"].mean().reindex(d.specimen).to_numpy()
        c = corr(d.T180_mean, rn)
        sens.append(dict(n_frames=n, window_ms=round(n * DT_MS, 2),
                         v_peak_40_mean=float(np.mean(vn[~soft.to_numpy()])),
                         v_peak_80_mean=float(np.mean(vn[soft.to_numpy()])),
                         carr_peak_mean=float(np.mean(cn)),
                         tip_minus_carr_40_mean=float(np.mean((vn - cn)[~soft.to_numpy()])),
                         spearman_ratio_T180=c["rho"], spearman_p=c["rho_p"],
                         int_whole_minus_video_mean=float(np.mean(iw[n] - vn)),
                         int_first_peak_minus_video_mean=float(np.nanmean(ifp[n] - vn)),
                         int_first_peak_n_specimens_without=int(np.isnan(ifp[n]).sum()),
                         int_first_peak_r=corr(vn, ifp[n])["r"]))
    sens = pd.DataFrame(sens)
    st["sensitivity"] = sens.to_dict(orient="records")

    vp.to_csv(RES / "round6_peak_per_clip.csv", index=False, float_format="%.4f")
    acc.to_csv(RES / "round6_integral_peak_per_drop.csv", index=False, float_format="%.4f")
    d.to_csv(RES / "round6_specimen_summary.csv", index=False, float_format="%.4f")
    sens.to_csv(RES / "round6_sensitivity_n_frames.csv", index=False, float_format="%.4f")
    (RES / "round6_table.md").write_text(table_md(d))
    (RES / "round6_stats.json").write_text(json.dumps(st, indent=1))

    fig_traces(d, vp, traces, med, d)
    fig_t180(d, st)
    fig_integral(d, st)
    fig_ballistic(d, st)
    fig_height(d, clips, vp, ["corny3", "drran1", "drran8", "2dran5", "corny6", "corny7", "corny8", "corny9"])
    fig_carriage(d, st)
    pd.set_option("display.width", 250)
    print(d[["specimen", "v_initial_down", "v_peak_mean", "t_peak_mean", "ratio_mean", "carr_peak_mean",
             "carr_t_peak_mean", "int_peak_whole_mean", "int_pulse_mean", "int_at_video_peak_mean", "e_v0"]]
          .round(3).to_string())
    print(sens.round(3).to_string())
    print(json.dumps({k: v for k, v in st.items() if k != "sensitivity"}, indent=1))


if __name__ == "__main__":
    main()
