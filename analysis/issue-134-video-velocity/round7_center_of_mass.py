"""Round 7 of issue #134 (2026-12-28): the specimen's center of mass, and its
motion relative to the carriage, for Marcus's questions on the m*e^2 index.

Marcus asked (#134, 2026-12-28) whether the final velocity of the center of
mass (COM), taken at half the specimen's height, would be closer to the
"final velocity immediately after impact" of an unconstrained body, and
whether the integrated accelerometer is good enough for the optimizer.

Center of mass, from the committed video tracks (no new tracking):
  * The T3 prism's mass is symmetric about mid-height: three joints at the
    top, three at the bottom, and three struts whose centers of mass are at
    their midpoints. For a rigid strut the midpoint moves at the mean of its
    two ends' velocities, whatever the strut does. So the vertical velocity of
    the COM is
        v_com(t) = W * v_top(t) + (1 - W) * v_bottom(t),   W = 0.5,
    where v_top is the tracked wired tip and v_bottom is the carriage, on
    which the bottom joints sit (round 5 tracks). Sensitivity: W = 0.4, 0.6.
  * v_com = v_top / 2 (Marcus's form) is the special case v_bottom = 0.
  * The specimen's own motion is the tip relative to its base:
        v_rel(t) = v_top(t) - v_bottom(t).
  * All velocities are 3-frame (3.1 ms) means, as in round 6, and each peak is
    the largest value from t50 to t50 + 50 ms.
  * Ratios: e_tip = v_top,peak / v_top,initial (round 6);
            e_com = v_com,peak / v_com,initial;
            e_rel = v_rel,peak / dv_carriage, where dv_carriage is the
            carriage's whole velocity change (initial + its own peak), the
            speed at which the base is pulled out from under the specimen.

Accelerometer, per drop (drops 1 to 20), with the same 3.1 ms moving mean:
  * CH4 (top) is integrated as in round 6, from the video initial velocity;
    CH5 (base) is integrated from the same start;
  * v_com,int = W * CH4 integral + (1 - W) * CH5 integral;
  * v_rel,int = integral of (CH4 - CH5): needs no initial velocity;
  * readings: the first local peak after t50 (round 6, reading c) and the
    largest value from t50 to t50 + 50 ms.

Outputs: figures 26 to 28, results/round7_*.csv, results/round7_table.md,
results/round7_stats.json.

Usage: python round7_center_of_mass.py   (needs the accelerometer CSVs in
_cache/waveforms, see fetch_waveforms.py)
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import integrate, stats  # noqa: E402
from scipy.ndimage import uniform_filter1d  # noqa: E402

import round6_peak_velocity as R6  # noqa: E402
import velocity_analysis as VA  # noqa: E402
from make_figures import BATCH_COLOR, BATCH_LABEL, GRID, INK, INK2, MUTED  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
FIG = HERE / "figures"
G = 9.81
W = 0.5                                   # share of the mass that moves with the top
W_SENS = (0.4, 0.5, 0.6)
N = R6.N_FRAMES
SEARCH = R6.SEARCH
END_MS = (80.0, 99.9)                     # record time (ms) treated as "back at rest" in the drift test
COM_C = "#7b3fbf"
REL_C = "#d62728"
SPECS = R6.SPECS


def peak(t, v, lo=SEARCH[0], hi=SEARCH[1]):
    return R6.peak(t, v, lo, hi)


# ----------------------------------------------------------------- video ----
def video(clips: pd.DataFrame, shape: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    sh = shape.set_index("clip")
    rows, traces = [], {}
    for _, c in clips.iterrows():
        t, v = R6.tip_velocity(c)
        tc, vc = R6.carriage_velocity(c, float(sh.loc[c["clip"], "k"]))
        a = pd.DataFrame({"f": np.round(t / R6.DT_MS, 3), "vt": R6.frame_mean(v, N)})
        b = pd.DataFrame({"f": np.round(tc / R6.DT_MS, 3), "vb": R6.frame_mean(vc, N)})
        m = a.merge(b, on="f", how="inner")
        tt = m.f.to_numpy() * R6.DT_MS
        vt, vb = m.vt.to_numpy(), m.vb.to_numpy()
        r = dict(specimen=c.specimen, clip=c["clip"])
        r["v_top_initial"] = -float(c.v_initial_z)
        r["v_bottom_initial"] = -R6.window_mean(tc, vc, -25.0, -5.0)
        r["v_top_peak"], r["t_top_peak"] = peak(tt, vt)
        r["v_bottom_peak"], r["t_bottom_peak"] = peak(tt, vb)
        for w in W_SENS:
            vcom = w * vt + (1 - w) * vb
            r[f"v_com_peak_w{w}"], r[f"t_com_peak_w{w}"] = peak(tt, vcom)
            r[f"v_com_initial_w{w}"] = w * r["v_top_initial"] + (1 - w) * r["v_bottom_initial"]
        r["v_com_peak"], r["t_com_peak"] = r[f"v_com_peak_w{W}"], r[f"t_com_peak_w{W}"]
        r["v_com_initial"] = r[f"v_com_initial_w{W}"]
        vrel = vt - vb
        r["v_rel_peak"], r["t_rel_peak"] = peak(tt, vrel)
        r["v_rel_min"] = float(np.nanmin(np.where((tt >= 0) & (tt <= SEARCH[1]), vrel, np.nan)))
        # where the carriage and the COM are when the tip peaks
        r["v_bottom_at_top_peak"] = float(np.interp(r["t_top_peak"], tt[np.isfinite(vb)], vb[np.isfinite(vb)]))
        r["dv_carriage"] = r["v_bottom_initial"] + r["v_bottom_peak"]
        r["e_tip"] = r["v_top_peak"] / r["v_top_initial"]
        r["e_tip_half"] = 0.5 * r["v_top_peak"] / r["v_top_initial"]
        r["e_com"] = r["v_com_peak"] / r["v_com_initial"]
        for w in W_SENS:
            r[f"e_com_w{w}"] = r[f"v_com_peak_w{w}"] / r[f"v_com_initial_w{w}"]
        r["e_rel"] = r["v_rel_peak"] / r["dv_carriage"]
        r["e_carriage"] = r["v_bottom_peak"] / r["v_bottom_initial"]
        # free-fall check: tip minus carriage before impact should be ~0
        ff = (tt >= -25) & (tt <= -5)
        r["v_rel_freefall"] = float(np.nanmean(vrel[ff]))
        # how fast the carriage slows after its own peak (straight-line fit over the next 20 ms):
        # if faster than g, a specimen held down only by contact would leave it at its peak
        okb = np.isfinite(vb) & (tt >= r["t_bottom_peak"]) & (tt <= r["t_bottom_peak"] + 20.0)
        r["carriage_decel_g"] = float(-np.polyfit(tt[okb] * 1e-3, vb[okb], 1)[0] / G) if okb.sum() > 5 else np.nan
        # the carriage's share of the COM peak: v_com = v_bottom + W * (v_top - v_bottom)
        r["v_bottom_at_com_peak"] = float(np.interp(r["t_com_peak"], tt[np.isfinite(vb)], vb[np.isfinite(vb)]))
        r["carriage_share_of_com_peak"] = r["v_bottom_at_com_peak"] / r["v_com_peak"]
        rows.append(r)
        traces[c["clip"]] = dict(t=tt, vt=vt, vb=vb, vcom=W * vt + (1 - W) * vb, vrel=vrel)
    return pd.DataFrame(rows), traces


# --------------------------------------------------------- accelerometer ----
def accel(spec: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    ns = int(round(N * R6.DT_MS * R6.FS_KHZ))
    grid = np.arange(-2.0, 60.0, 0.1)
    rows, med = [], {}
    for _, s in spec.iterrows():
        wf = VA.load_waveforms(s.specimen)
        v0 = s.v_top_initial_mean
        curves = {k: [] for k in ("vt", "vb", "vcom", "vrel")}
        for drop, g in wf.groupby("drop_number"):
            t = g.time_ms.to_numpy()
            a3 = g[["ch2_g", "ch3_g", "ch4_g"]].to_numpy(float)
            r = VA.accel_drop(t, a3.copy(), v0, -(VA.GAP_MS + VA.WIN_MS / 2))
            if r is None:
                continue
            tr = t - r["t50_ms"]
            ts = t * 1e-3
            vt = r["v_start_z"] + integrate.cumulative_trapezoid((g.ch4_g.to_numpy() - 1) * G, ts, initial=0)
            vb = r["v_start_z"] + integrate.cumulative_trapezoid((g.ch5_g.to_numpy() - 1) * G, ts, initial=0)
            vrel = integrate.cumulative_trapezoid((g.ch4_g.to_numpy() - g.ch5_g.to_numpy()) * G, ts, initial=0)
            sm = {k: uniform_filter1d(x, ns) for k, x in
                  dict(vt=vt, vb=vb, vcom=W * vt + (1 - W) * vb, vrel=vrel).items()}
            row = dict(specimen=s.specimen, drop=int(drop), t50_ms=r["t50_ms"])
            for k, x in sm.items():
                row[f"int_{k}_first_peak"], row[f"int_t_{k}_first_peak"] = R6.first_peak(tr, x)
                row[f"int_{k}_max"], row[f"int_t_{k}_max"] = peak(tr, x)
                curves[k].append(np.interp(grid, tr, x, left=np.nan, right=np.nan))
            row["int_vrel_min"] = float(np.min(sm["vrel"][(tr >= 0) & (tr <= SEARCH[1])]))
            row["int_vrel_at_t50_minus_1ms"] = float(np.interp(-1.0, tr, sm["vrel"]))
            # the base sensor's whole velocity change over the pulse, to compare with the video carriage
            row["int_vb_change"] = row["int_vb_max"] - r["v_start_z"]
            # drift: by 80 to 100 ms of the record everything is close to rest, so the
            # integrals should be close to zero there. Test: remove a constant offset
            # that starts at t50 and brings the late mean to zero, then read again.
            late = (t >= END_MS[0]) & (t <= END_MS[1])
            ramp = np.clip(tr, 0, None)
            for k, x in (("vt", vt), ("vb", vb), ("vrel", vrel)):
                end = float(x[late].mean())
                row[f"int_{k}_end"] = end
                row[f"int_{k}_offset_g"] = end / (ramp[late].mean() * 1e-3) / G
                xc = uniform_filter1d(x - end / ramp[late].mean() * ramp, ns)
                row[f"int_{k}_detrend_first_peak"] = R6.first_peak(tr, xc)[0]
            rows.append(row)
        med[s.specimen] = {k: (grid, np.nanmedian(np.array(v), axis=0)) for k, v in curves.items()}
    return pd.DataFrame(rows), med


# ------------------------------------------------------------ aggregate ----
def per_specimen(vp: pd.DataFrame, specs: dict, sig: set) -> pd.DataFrame:
    cols = [c for c in vp.columns if c not in ("specimen", "clip")]
    a = vp.groupby("specimen")[cols].agg(["mean", "std"])
    a.columns = [f"{c}_{s if s == 'mean' else 'sd'}" for c, s in a.columns]
    a = a.reset_index()
    a["batch"] = a.specimen.map(lambda k: specs[k]["batch"])
    a["T180_mean"] = a.specimen.map(lambda k: specs[k]["T180_mean"])
    a["T180_sd"] = a.specimen.map(lambda k: specs[k]["T180_sd"])
    a["mass_g"] = a.specimen.map(lambda k: specs[k]["mass_g"])
    a["significant_deformation"] = a.specimen.isin(sig)
    for e in ("e_tip", "e_com", "e_rel"):
        q = vp.assign(m=vp.specimen.map(lambda k: specs[k]["mass_g"]))
        q = (q.m * q[e] ** 2).groupby(q.specimen).agg(["mean", "std"])
        a[f"m_{e}2_mean"] = a.specimen.map(q["mean"])
        a[f"m_{e}2_sd"] = a.specimen.map(q["std"])
    return a


def corr(x, y):
    return R6.corr(x, y)


def rank_moves(x, y) -> dict:
    """How far specimens move in rank between two orderings (1 = lowest)."""
    rx, ry = pd.Series(np.asarray(x)).rank(), pd.Series(np.asarray(y)).rank()
    d = (rx - ry).abs()
    return dict(max_rank_move=float(d.max()), mean_rank_move=float(d.mean()),
                n_moved_3_or_more=int((d >= 3).sum()))


# ---------------------------------------------------------------- plots ----
def fig_traces(d: pd.DataFrame, vp: pd.DataFrame, traces: dict):
    """Figure 26: tip, carriage, COM and tip-minus-carriage for every clip."""
    fig, axes = plt.subplots(3, 9, figsize=(25, 9.6), sharex=True, sharey=True)
    for ax, sp in zip(axes.ravel(), SPECS):
        ax.axvspan(*SEARCH, color="#f4f3f0", zorder=0)
        ax.axhline(0, color=MUTED, lw=0.8)
        for _, c in vp[vp.specimen == sp].iterrows():
            tr = traces[c["clip"]]
            ax.plot(tr["t"], tr["vb"], "--", lw=0.9, color=INK2, alpha=0.7)
            ax.plot(tr["t"], tr["vt"], "-", lw=1.0, color="#2a78d6", alpha=0.6)
            ax.plot(tr["t"], tr["vcom"], "-", lw=1.5, color=COM_C)
            ax.plot(tr["t"], tr["vrel"], ":", lw=1.3, color=REL_C)
            ax.plot(c.t_com_peak, c.v_com_peak, "o", ms=6, color=COM_C, mec="white", mew=0.8, zorder=6)
        r = d.set_index("specimen").loc[sp]
        ax.set_title(f"{sp}{' *' if r.significant_deformation else ''}: COM peak {r.v_com_peak_mean:.2f} m/s",
                     loc="left", fontsize=9.5, color=INK,
                     fontweight="bold" if r.significant_deformation else "normal")
        ax.set_xlim(-10, 60)
        ax.set_ylim(-1.6, 2.4)
        ax.grid(color=GRID, lw=0.7)
    for ax in axes[-1]:
        ax.set_xlabel("time from impact t50 (ms)")
    for ax in axes[:, 0]:
        ax.set_ylabel("vertical velocity (m/s, + up)\n3-frame (3.1 ms) mean")
    h = [plt.Line2D([], [], color="#2a78d6", lw=1.0, alpha=0.6),
         plt.Line2D([], [], color=INK2, lw=0.9, ls="--"),
         plt.Line2D([], [], color=COM_C, lw=1.5),
         plt.Line2D([], [], color=COM_C, marker="o", ls="", ms=6, mec="white"),
         plt.Line2D([], [], color=REL_C, lw=1.3, ls=":")]
    fig.legend(h, ["wired tip (round 6)", "carriage, which the bottom joints sit on (round 5)",
                   "center of mass = (tip + carriage) / 2", "its peak, 0 to 50 ms after t50",
                   "tip minus carriage (the specimen's own motion)"],
               loc="lower center", ncol=5, frameon=False, fontsize=10)
    fig.suptitle("Round 7: center-of-mass velocity of every filmed drop (one line per drop; grey band: the "
                 "peak search, 0 to 50 ms; * = 80° design that deforms significantly)", x=0.01, ha="left",
                 color=INK, fontsize=12)
    fig.tight_layout(rect=(0, 0.04, 1, 0.97))
    fig.savefig(FIG / "26_com_velocity_traces.png", dpi=130)
    plt.close(fig)


def fig_t180(d: pd.DataFrame, st: dict):
    """Figure 27: the three ratios against T180."""
    fig, axes = plt.subplots(1, 3, figsize=(18.5, 5.7))
    panels = [("e_tip", "a. Wired tip (round 6): v_tip,peak / v_tip,initial"),
              ("e_com", "b. Center of mass: v_com,peak / v_com,initial"),
              ("e_rel", "c. Specimen alone: (tip − carriage)_peak / carriage Δv")]
    for ax, (k, title) in zip(axes, panels):
        R6._scatter(ax, d, "T180_mean", "T180_sd", f"{k}_mean", f"{k}_sd", label=k == "e_tip")
        ax.grid(color=GRID, lw=0.8)
        ax.set_xlabel("T180 (issue #114, drops 3 to 20)")
        ax.set_ylabel("ratio")
        ax.set_title(title, loc="left", color=INK, fontsize=10)
        c, c40 = st[f"t180_{k}"], st[f"t180_{k}_40"]
        ax.text(0.97, 0.97, f"Spearman ρ = {c['rho']:.2f} (p = {c['rho_p']:.2g}), n = {c['n']}\n"
                            f"40° designs only: ρ = {c40['rho']:.2f} (p = {c40['rho_p']:.2g})",
                transform=ax.transAxes, va="top", ha="right", fontsize=8.5, color=INK2)
        ax.set_ylim(0, 0.42)
    axes[0].legend(frameon=False, fontsize=8.5, loc="upper right", bbox_to_anchor=(1.0, 0.86))
    fig.suptitle("Round 7: three velocity ratios against T180 (each point: one specimen, mean ± SD over its 3 "
                 "filmed drops; same vertical scale)", x=0.01, ha="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "27_ratios_tip_com_relative_vs_T180.png", dpi=160)
    plt.close(fig)


def fig_integral(d: pd.DataFrame, st: dict):
    """Figure 28: accelerometer integrals against the video, tip / COM / relative."""
    fig, axes = plt.subplots(1, 3, figsize=(18.5, 6.4))
    panels = [("v_top_peak", "int_vt_first_peak", "a. Wired tip: CH4 integral, first peak\n(round 6, reading c)",
               "tip_first"),
              ("v_com_peak", "int_vcom_first_peak", "b. Center of mass: (CH4 + CH5) / 2 integral,\nfirst peak",
               "com_first"),
              ("v_rel_peak", "int_vrel_first_peak", "c. Specimen alone: (CH4 − CH5) integral,\nfirst peak "
                                                     "(no initial velocity needed)", "rel_first")]
    for ax, (x, y, title, key) in zip(axes, panels):
        R6._scatter(ax, d, f"{x}_mean", f"{x}_sd", f"{y}_mean", f"{y}_sd", label=key == "tip_first")
        R6._equal(ax, (-0.2, 2.2) if key != "rel_first" else (-0.2, 2.2))
        ax.set_xlabel("video peak (m/s, + up)")
        ax.set_ylabel("accelerometer integral (m/s, + up)")
        ax.set_title(title, loc="left", color=INK, fontsize=10)
        s = st[f"integral_{key}"]
        ax.text(0.03, 0.97, f"Pearson r = {s['r']:.2f}, Spearman ρ = {s['rho']:.2f}, n = {s['n']}\n"
                            f"40° designs: r = {s['r_40']:.2f}, ρ = {s['rho_40']:.2f}\n"
                            f"integral − video: {s['mean']:+.2f} ± {s['sd']:.2f} m/s (RMS {s['rms']:.2f})",
                transform=ax.transAxes, va="top", ha="left", fontsize=8.5, color=INK2)
    axes[0].legend(frameon=False, fontsize=8.5, loc="lower right")
    fig.suptitle("Round 7: the integrated accelerometers against the video (each point: one specimen; integral "
                 "over drops 1 to 20, video over the 3 filmed drops)", x=0.01, ha="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "28_integral_tip_com_relative_vs_video.png", dpi=160)
    plt.close(fig)


def table_md(d: pd.DataFrame) -> str:
    head = ("| specimen | T180 | v_i (m/s) | tip peak (m/s) | carriage peak (m/s) | COM peak (m/s) | "
            "tip − carriage peak (m/s) | e_tip | e_com | e_rel | m·e_tip² (g) | m·e_com² (g) | m·e_rel² (g) | "
            "integral, COM first peak (m/s) | integral, tip − carriage first peak (m/s) |\n"
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")
    out = []
    for sp in SPECS:
        r = d.set_index("specimen").loc[sp]
        star = " *" if r.significant_deformation else ""
        out.append(
            f"| {sp}{star} | {r.T180_mean:.3f} | {r.v_top_initial_mean:.2f} | "
            f"{r.v_top_peak_mean:.3f} ± {r.v_top_peak_sd:.3f} | {r.v_bottom_peak_mean:.3f} ± {r.v_bottom_peak_sd:.3f} | "
            f"{r.v_com_peak_mean:.3f} ± {r.v_com_peak_sd:.3f} | {r.v_rel_peak_mean:.3f} ± {r.v_rel_peak_sd:.3f} | "
            f"{r.e_tip_mean:.3f} ± {r.e_tip_sd:.3f} | {r.e_com_mean:.3f} ± {r.e_com_sd:.3f} | "
            f"{r.e_rel_mean:.3f} ± {r.e_rel_sd:.3f} | {r.m_e_tip2_mean:.3f} | {r.m_e_com2_mean:.3f} | "
            f"{r.m_e_rel2_mean:.4f} | {r.int_vcom_first_peak_mean:.3f} ± {r.int_vcom_first_peak_sd:.3f} | "
            f"{r.int_vrel_first_peak_mean:.3f} ± {r.int_vrel_first_peak_sd:.3f} |")
    return head + "\n".join(out) + "\n"


def main():
    specs = json.loads((HERE / "inputs" / "specimens.json").read_text())
    clips = pd.read_csv(RES / "video_per_clip.csv")
    clips = clips[clips.status == "ok"]
    shape = pd.read_csv(RES / "shape_per_clip.csv")
    sig = set(pd.read_csv(RES / "shape_per_specimen.csv").query("significant_deformation").specimen)

    vp, traces = video(clips, shape)
    vp.to_csv(RES / "round7_com_per_clip.csv", index=False, float_format="%.4f")
    d = per_specimen(vp, specs, sig)

    acc, med = accel(d)
    acc.to_csv(RES / "round7_integral_per_drop.csv", index=False, float_format="%.4f")
    keys = [c for c in acc.columns if c.startswith("int_")]
    a = acc.groupby("specimen")[keys].agg(["mean", "std", "median"])
    a.columns = [f"{c}_{s if s != 'std' else 'sd'}" for c, s in a.columns]
    d = d.merge(a.reset_index(), on="specimen")
    d.to_csv(RES / "round7_specimen_summary.csv", index=False, float_format="%.4f")

    soft = d.significant_deformation.to_numpy()
    st: dict = dict(W=W, n_frames=N, search_ms=list(SEARCH))
    for k in ("e_tip", "e_com", "e_rel", "m_e_tip2", "m_e_com2", "m_e_rel2"):
        st[f"t180_{k}"] = corr(d.T180_mean, d[f"{k}_mean"])
        st[f"t180_{k}_40"] = corr(d.T180_mean[~soft], d[f"{k}_mean"][~soft])
    for w in W_SENS:
        st[f"t180_e_com_w{w}"] = corr(d.T180_mean, d[f"e_com_w{w}_mean"])
    pairs = [("e_tip", "e_com"), ("e_tip", "e_rel"), ("e_com", "e_rel"), ("m_e_tip2", "m_e_com2")]
    for x, y in pairs:
        st[f"rank_{x}_vs_{y}"] = {**corr(d[f"{x}_mean"], d[f"{y}_mean"]), **rank_moves(d[f"{x}_mean"], d[f"{y}_mean"])}
        st[f"rank_{x}_vs_{y}_40"] = {**corr(d[f"{x}_mean"][~soft], d[f"{y}_mean"][~soft]),
                                    **rank_moves(d[f"{x}_mean"][~soft], d[f"{y}_mean"][~soft])}
    for k in ("e_tip", "e_com", "e_rel", "e_carriage", "v_top_peak", "v_bottom_peak", "v_com_peak", "v_rel_peak",
              "t_top_peak", "t_com_peak", "t_rel_peak", "v_bottom_at_top_peak", "dv_carriage"):
        x = d[f"{k}_mean"]
        st[f"range_{k}"] = dict(all=[float(x.min()), float(x.max())],
                                deg40=[float(x[~soft].min()), float(x[~soft].max())],
                                deg80=[float(x[soft].min()), float(x[soft].max())],
                                mean40=float(x[~soft].mean()), mean80=float(x[soft].mean()))
    st["e_tip_clip_max"] = float(vp.e_tip.max())
    st["e_com_clip_max"] = float(vp.e_com.max())
    st["v_rel_freefall"] = dict(mean=float(vp.v_rel_freefall.mean()), sd=float(vp.v_rel_freefall.std()),
                                max_abs=float(vp.v_rel_freefall.abs().max()))
    st["v_bottom_initial_minus_top"] = R6.diff_stats(vp.v_bottom_initial, vp.v_top_initial)
    # e_rel noise floor: the within-specimen SD on the 40-degree designs
    st["e_rel_within_sd_40_median"] = float(d.e_rel_sd[~soft].median())
    st["e_rel_between_sd_40"] = float(d.e_rel_mean[~soft].std(ddof=1))
    st["e_tip_within_sd_40_median"] = float(d.e_tip_sd[~soft].median())
    st["e_tip_between_sd_40"] = float(d.e_tip_mean[~soft].std(ddof=1))
    st["e_com_within_sd_40_median"] = float(d.e_com_sd[~soft].median())
    st["e_com_between_sd_40"] = float(d.e_com_mean[~soft].std(ddof=1))
    # integrals against the video
    comps = [("tip_first", "v_top_peak", "int_vt_first_peak"), ("tip_max", "v_top_peak", "int_vt_max"),
             ("com_first", "v_com_peak", "int_vcom_first_peak"), ("com_max", "v_com_peak", "int_vcom_max"),
             ("rel_first", "v_rel_peak", "int_vrel_first_peak"), ("rel_max", "v_rel_peak", "int_vrel_max"),
             ("bottom_first", "v_bottom_peak", "int_vb_first_peak"), ("bottom_max", "v_bottom_peak", "int_vb_max"),
             ("bottom_change", "dv_carriage", "int_vb_change")]
    for key, x, y in comps:
        X, Y = d[f"{x}_mean"], d[f"{y}_mean"]
        s = {**corr(X, Y), **R6.diff_stats(Y, X)}
        c40 = corr(X[~soft], Y[~soft])
        s.update(r_40=c40["r"], r_40_p=c40["r_p"], rho_40=c40["rho"], rho_40_p=c40["rho_p"],
                 mean_40=float((Y - X)[~soft].mean()), sd_40=float((Y - X)[~soft].std(ddof=1)),
                 mean_80=float((Y - X)[soft].mean()), n_missing=int(Y.isna().sum()))
        st[f"integral_{key}"] = s
    st["int_vrel_first_peak_missing_drops"] = int(acc.int_vrel_first_peak.isna().sum())
    st["int_vrel_at_t50_minus_1ms"] = dict(mean=float(acc.int_vrel_at_t50_minus_1ms.mean()),
                                           sd=float(acc.int_vrel_at_t50_minus_1ms.std()))
    # pairs of specimens put in the same order by the integral and by the video (Kendall)
    for key, x, y in [("tip_first", "v_top_peak", "int_vt_first_peak"), ("rel_first", "v_rel_peak", "int_vrel_first_peak")]:
        for lab, msk in (("all", np.ones(len(d), bool)), ("40", ~soft)):
            tau = float(stats.kendalltau(d[f"{x}_mean"][msk], d[f"{y}_mean"][msk]).statistic)
            st[f"integral_{key}"][f"kendall_tau_{lab}"] = tau
            st[f"integral_{key}"][f"pairs_same_order_{lab}"] = (1 + tau) / 2
    st["video_tip_peak_between_sd_40"] = float(d.v_top_peak_mean[~soft].std(ddof=1))
    # the same integral started from one initial velocity for every specimen (the mean of all 27)
    vbar = float(d.v_top_initial_mean.mean())
    ic = d.int_vt_first_peak_mean + (d.v_top_initial_mean - vbar)
    st["integral_tip_first_constant_v0"] = dict(
        v0=vbar, v_initial_sd=float(d.v_top_initial_mean.std(ddof=1)),
        **corr(d.v_top_peak_mean, ic),
        r_40=corr(d.v_top_peak_mean[~soft], ic[~soft])["r"], rho_40=corr(d.v_top_peak_mean[~soft], ic[~soft])["rho"],
        kendall_tau_40=float(stats.kendalltau(d.v_top_peak_mean[~soft], ic[~soft]).statistic))
    # drift test: offset needed to bring each integral to zero at 80 to 100 ms, and the detrended reading
    st["integral_end_of_record"] = {k: dict(v_end_mean=float(acc[f"int_{k}_end"].mean()),
                                            v_end_sd=float(acc[f"int_{k}_end"].std()),
                                            offset_g_mean=float(acc[f"int_{k}_offset_g"].mean()))
                                    for k in ("vt", "vb", "vrel")}
    for key, x, y in [("tip_detrend", "v_top_peak", "int_vt_detrend_first_peak"),
                      ("rel_detrend", "v_rel_peak", "int_vrel_detrend_first_peak")]:
        X, Y = d[f"{x}_mean"], d[f"{y}_mean"]
        s = {**corr(X, Y), **R6.diff_stats(Y, X)}
        s.update(r_40=corr(X[~soft], Y[~soft])["r"], rho_40=corr(X[~soft], Y[~soft])["rho"],
                 mean_40=float((Y - X)[~soft].mean()), mean_80=float((Y - X)[soft].mean()))
        st[f"integral_{key}"] = s
    # carriage: deceleration after its peak, and its share of the COM peak
    st["carriage_decel_g"] = dict(median=float(vp.carriage_decel_g.median()),
                                  q10=float(vp.carriage_decel_g.quantile(0.1)),
                                  q90=float(vp.carriage_decel_g.quantile(0.9)))
    sh = d.carriage_share_of_com_peak_mean
    st["carriage_share_of_com_peak"] = dict(mean40=float(sh[~soft].mean()), min40=float(sh[~soft].min()),
                                            max40=float(sh[~soft].max()), mean80=float(sh[soft].mean()),
                                            min80=float(sh[soft].min()), max80=float(sh[soft].max()))
    st["e_tip_vs_e_carriage_40"] = corr(d.e_tip_mean[~soft], d.e_carriage_mean[~soft])
    st["e_carriage_between_sd_40"] = float(d.e_carriage_mean[~soft].std(ddof=1))
    for k in ("e_tip", "e_com", "e_rel", "e_carriage"):
        x2 = d[f"{k}_mean"] ** 2
        st[f"range_{k}_squared"] = dict(deg40=[float(x2[~soft].min()), float(x2[~soft].max())],
                                        deg80=[float(x2[soft].min()), float(x2[soft].max())])
    tr40 = d.t_rel_peak_mean[~soft]
    st["t_rel_peak_40"] = dict(n_within_2p6_ms=int((tr40 <= 2.6).sum()), n_after_30_ms=int((tr40 > 30).sum()))
    st["T180_range_40"] = [float(d.T180_mean[~soft].min()), float(d.T180_mean[~soft].max())]
    st["T180_range_80"] = [float(d.T180_mean[soft].min()), float(d.T180_mean[soft].max())]
    ei = d.int_vt_first_peak_mean / d.v_top_initial_mean
    st["integral_tip_first_ratio_vs_e_tip"] = corr(d.e_tip_mean, ei)
    bound = 1 + 2 * d.v_bottom_peak_mean / d.v_top_initial_mean
    st["elastic_bound_1_plus_2vr_over_vi"] = [float(bound.min()), float(bound.max())]
    # the integral ratio on the specimen-alone scale
    d["int_e_rel"] = d.int_vrel_first_peak_mean / d.int_vb_change_mean
    st["integral_e_rel_vs_video"] = {**corr(d.e_rel_mean, d.int_e_rel), **R6.diff_stats(d.int_e_rel, d.e_rel_mean)}
    st["integral_e_rel_vs_T180"] = corr(d.T180_mean, d.int_e_rel)

    (RES / "round7_stats.json").write_text(json.dumps(st, indent=1))
    (RES / "round7_table.md").write_text(
        "Round 7: tip, carriage, center of mass and the specimen alone (mean ± SD over the 3 filmed drops; "
        "integrals over drops 1 to 20; * = 80° design that deforms significantly). Velocities are vertical, "
        "+ up; COM = (tip + carriage) / 2.\n\n" + table_md(d))
    fig_traces(d, vp, traces)
    fig_t180(d, st)
    fig_integral(d, st)
    print(json.dumps(st, indent=1))


if __name__ == "__main__":
    main()
