"""Round 8 of issue #134 (2026-12-31): e from the integrated top accelerometer
for every drop-tested specimen, and the campaign's T180 vs I_reb front redrawn
with it.

Marcus asked to re-evaluate all specimens with e calculated by integration,
following Justin's method (his corrected report of 2026-12-30, figure 1c, which
is reading c of round 6), and to redraw the transmissibility vs I_reb graph used
for the optimization results: the manuscript's front-evolution figure
(scripts/figures/build_front_evolution_figure.py on PR #150, 35 first-print
articles in four batches, I_reb = m e^2 with the ballistic e of issue #94).

The integration, per drop. Steps 1 to 7 are round 6 reading c unchanged
(velocity_analysis.accel_drop and round6_peak_velocity.first_peak):

 1. Signal: CH4, the vertical axis of the triaxial top accelerometer (in G,
    + up), resampled to 50 kHz (fetch_waveforms.py: no zeroing, no filter).
    r2d2c9 uses CH3, because its sensor sits a quarter turn round (issue #114,
    every-specimen README); the axis check below confirms it.
 2. Acceleration: a = 9.81 * CH4 - 9.81 (m/s^2), i.e. the specific force the
    sensor reads minus gravity.
 3. Velocity: v(t) = v_start + cumulative trapezoidal integral of a from the
    first sample of the record (t = 0, about 2 ms before impact).
 4. Initial velocity: v0 = the specimen's mean video initial speed over its
    3 filmed drops (round 6, results/round6_specimen_summary.csv). Specimens
    without a tracked video get the mean of the 27 tracked specimens. v0
    applies at t50 - 15 ms (the centre of the video's pre-impact window) and is
    carried to t = 0 by free fall: v_start = -(v0 + g (15 ms - t50)). t50
    depends on v_start, so this is iterated 3 times.
 5. Impact time t50: the moment the downward velocity has fallen to half of
    |v_start|, the same definition as in the video.
 6. Smoothing: a 3.1 ms centred moving mean (156 samples, 3 video frames).
 7. Final velocity v_f: the first local maximum after t50, within 50 ms of it,
    that is upward (v > 0) and stands at least 0.02 m/s above the dips on
    either side (scipy.signal.find_peaks with prominence 0.02).
 8. e = v_f / v0 for the drop. The specimen's e is the mean over drops 3 to 20,
    the campaign's stabilized drops (round 6 averaged drops 1 to 20; that
    version is kept as a check and reproduces round 6 exactly).

I_reb = 1000 m e^2 (mg), with m the weighed mass and e the specimen mean, as
in the campaign tables. T180 is the campaign's value, unchanged.

Checks and sensitivities written to results/round8_stats.json:
  * round 6 reproduced: drops 1 to 20 on the 27 tracked specimens;
  * axis check: velocity gained over the first 15 ms on CH2, CH3, CH4 and CH5;
  * one v0 (the 27-specimen mean) for every specimen, including the tracked 27;
  * drops 1 to 20 instead of 3 to 20;
  * no gravity subtraction in step 2.

Outputs: figures 29 to 32, results/round8_*.csv, results/round8_table.md,
results/round8_stats.json.

Usage: python round8_integral_e_all_specimens.py   (needs every specimen's
waveform CSV in _cache/waveforms: python fetch_waveforms.py --raw /tmp/drop-raw)
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from scipy import integrate, stats  # noqa: E402
from scipy.ndimage import uniform_filter1d  # noqa: E402

import velocity_analysis as VA  # noqa: E402
from round6_peak_velocity import N_FRAMES, PROMINENCE, SEARCH, first_peak  # noqa: E402

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
FIG = HERE / "figures"
CAMP = HERE / "inputs" / "campaign"
G = VA.G
FS_KHZ = 50.0
NS = int(round(N_FRAMES * VA.DT_MS * FS_KHZ))       # 156 samples = 3.1 ms
PRE_CENTRE = -(VA.GAP_MS + VA.WIN_MS / 2)          # -15 ms: centre of the video's pre-impact window
DROPS = (3, 20)                                    # the campaign's stabilized drops
VERTICAL = {"r2d2c9": "ch3_g"}                     # sensor a quarter turn round (issue #114)
GAIN_MS = 15.0                                     # axis check: velocity gained over the first 15 ms

BATCH_SPECS = {
    "seed": ["6lhxfy", "6nheas", "9hhbkp", "ajhby6", "amdjwm", "autv5r", "bag26v", "bpx68c", "nvxsrv"],
    "r2d2c": [f"r2d2c{i}" for i in range(1, 10)],
    "drran": [f"drran{i}" for i in range(1, 10)],
    "2dran": [f"2dran{i}" for i in range(1, 10)],
    "dran3": [f"dran3{i}" for i in range(1, 10)],
    "corny": [f"corny{i}" for i in range(1, 10)],
    "1sne": [f"1sne{i}" for i in (21, 22, 23, 71, 72, 73, 81, 82, 83)],
}
BATCH_OF = {s: b for b, ss in BATCH_SPECS.items() for s in ss}
CAMPAIGN_BATCH = {"seed": 1, "r2d2c": 2, "drran": 3, "corny": 4}
BATCH_NAMES = {1: "1 (Sobol)", 2: "2 (r2d2c)", 3: "3 (drran)", 4: "4 (corny)"}
SOFT = {"corny6", "corny7", "corny8", "corny9", "1sne71", "1sne72", "1sne73", "1sne81", "1sne82", "1sne83"}

# Manuscript look (scripts/figures/campaign_data.py on PR #150), so the redrawn
# front can sit next to the published one.
MS_STYLE = {
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8.5,
    "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 7.5,
    "axes.linewidth": 0.7, "xtick.major.width": 0.7, "ytick.major.width": 0.7, "axes.edgecolor": "#0b0b0b",
    "axes.labelcolor": "#0b0b0b", "xtick.color": "#0b0b0b", "ytick.color": "#0b0b0b",
    "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300,
}
INK, GRAY = "#0b0b0b", "#83827d"
FRONT_BLUES = ["#c3d7f0", "#8fb6e4", "#5b93da", "#2a78d6"]
BATCH_STYLE = {   # colour, marker, filled; batch 3 prints share the colour, batch 4 copies the blue
    "seed": ("#6a4ce2", "D", True), "r2d2c": ("#00a888", "^", True),
    "drran": ("#eb6834", "s", True), "2dran": ("#eb6834", "s", False), "dran3": ("#eb6834", "P", False),
    "corny": ("#2a78d6", "o", True), "1sne": ("#2a78d6", "o", False),
}
BATCH_LEGEND = {
    "seed": "batch 1, Sobol seeds", "r2d2c": "batch 2, r2d2c", "drran": "batch 3, drran (print 1)",
    "2dran": "batch 3, 2dran (print 2)", "dran3": "batch 3, dran3 (print 3)",
    "corny": "batch 4, corny", "1sne": "1sne (copies of corny2, 7, 8)",
}


# ------------------------------------------------------------ integration ----
def vertical_columns(spec: str) -> list[str]:
    vert = VERTICAL.get(spec, "ch4_g")
    return [c for c in ("ch2_g", "ch3_g", "ch4_g") if c != vert] + [vert]


def axis_gains(t_ms: np.ndarray, g: pd.DataFrame) -> dict:
    """Velocity gained over the first GAIN_MS of the record on each channel
    (m/s, raw 9.81 * channel integrated, no gravity term)."""
    m = t_ms <= t_ms[0] + GAIN_MS
    out = {}
    for c in ("ch2_g", "ch3_g", "ch4_g", "ch5_g"):
        out[f"gain15_{c[:3]}"] = float(integrate.trapezoid(G * g[c].to_numpy(float)[m], t_ms[m] * 1e-3))
    return out


def integrate_drop(t_ms: np.ndarray, a3: np.ndarray, v0: float, subtract_g: bool = True):
    """Steps 2 to 7 for one drop. a3: (n, 3) with the vertical axis last.
    Returns (v_f, t_f, t50, whole-window maximum, trace) or None."""
    a = a3.copy()
    if not subtract_g:
        a[:, 2] += 1.0          # accel_drop subtracts 1 G; adding it back leaves the raw reading
    r = VA.accel_drop(t_ms, a, v0, PRE_CENTRE)
    if r is None:
        return None
    tr, v = r["trace"]
    vs = uniform_filter1d(v[:, 2], NS)
    f_pk, f_t = first_peak(tr, vs)
    m = (tr >= SEARCH[0]) & (tr <= SEARCH[1])
    return dict(v_f=f_pk, t_f=f_t, t50=r["t50_ms"], v_start=r["v_start_z"],
                v_max50=float(vs[m].max()), trace=(tr, vs))


def run_integrals(v0_of: dict, v0_all: float):
    rows, traces = [], {}
    for spec in BATCH_OF:
        wf = VA.load_waveforms(spec)
        cols = vertical_columns(spec)
        own = v0_of.get(spec, v0_all)
        for drop, g in wf.groupby("drop_number"):
            t = g.time_ms.to_numpy()
            a3 = g[cols].to_numpy(float)
            row = dict(specimen=spec, batch=BATCH_OF[spec], drop=int(drop), vertical_axis=cols[-1][:3],
                       v0=own, v0_source="video, own" if spec in v0_of else "video, mean of 27",
                       **axis_gains(t, g))
            r = integrate_drop(t, a3, own)
            if r is not None:
                traces[(spec, int(drop))] = r.pop("trace")
                row.update(r)
                row["e"] = r["v_f"] / own
            c = integrate_drop(t, a3, v0_all)            # sensitivity: one v0 for every specimen
            if c is not None:
                row["v_f_v0all"] = c["v_f"]
                row["e_v0all"] = c["v_f"] / v0_all
            n = integrate_drop(t, a3, own, subtract_g=False)   # sensitivity: no gravity term
            if n is not None:
                row["v_f_nog"] = n["v_f"]
                row["t_f_nog"] = n["t_f"]
                row["e_nog"] = n["v_f"] / own
            rows.append(row)
    return pd.DataFrame(rows), traces


# ---------------------------------------------------------------- campaign ----
def read_csv(name: str) -> list[dict]:
    with open(CAMP / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _num(text):
    text = (text or "").strip()
    return float(text) if text else None


def campaign_rows() -> pd.DataFrame:
    """Every tested print with its campaign T180, ballistic e and mass.

    in_front_set marks the 35 articles of the manuscript's front-evolution
    figure, chosen exactly as campaign_data.load_articles on PR #150 does."""
    out = []
    files = [(1, "seed", "t3-prism-bo-batch-drop-results.csv", None),
             (2, "r2d2c", "t3-prism-bo-round1-drop-results.csv", "t3-prism-bo-round1-print-key.csv"),
             (3, "drran", "t3-prism-bo-round3-drop-results.csv", "t3-prism-bo-round3-print-key.csv"),
             (4, "corny", "t3-prism-bo-round4-drop-results.csv", "t3-prism-bo-round4-print-key.csv")]
    for batch, name, results, key in files:
        keyd = {r["print_id"]: r for r in read_csv(key)} if key else {}
        for r in read_csv(results):
            pid = r["specimen"].strip()
            mass, spec = _num(r["mass_g"]), (r.get("spec") or "").strip()
            in_set = (bool(spec) and mass is not None) if batch == 1 else pid in keyd
            out.append(dict(specimen=pid, batch_name=name, campaign_batch=batch, in_front_set=in_set,
                            design=pid if batch > 1 else f"seed {spec}" if spec else "seed, unmapped",
                            mass_g=mass, T180=float(r["t180_mean"]), T180_sd=float(r["t180_sd"]),
                            e_ball=float(r["e_rebound_mean"]), e_ball_sd=float(r["e_rebound_sd"]),
                            n_valid=int(float(r["n_valid"]))))
    for name, results, first in (("2dran", "t3-prism-bo-round3-reprint-drop-results.csv", "drran"),
                                 ("dran3", "t3-prism-bo-round3-third-print-drop-results.csv", "drran")):
        for r in read_csv(results):
            pid = r["specimen"].strip()
            out.append(dict(specimen=pid, batch_name=name, campaign_batch=3, in_front_set=False,
                            design=f"{first}{pid[-1]}", mass_g=_num(r["mass_g"]),
                            T180=float(r["t180_mean"]), T180_sd=float(r["t180_sd"]),
                            e_ball=float(r["e_rebound_mean"]), e_ball_sd=float(r["e_rebound_sd"]),
                            n_valid=int(float(r["n_valid"]))))
    params = json.loads((CAMP / "1sne-checkin-params.json").read_text())
    for r in read_csv("1sne-checkin-campaign_summary.csv"):
        pid = r["specimen"].strip()
        out.append(dict(specimen=pid, batch_name="1sne", campaign_batch=np.nan, in_front_set=False,
                        design=params[pid]["design"], mass_g=float(params[pid]["mass_g"]),
                        T180=float(r["t180_mean"]), T180_sd=float(r["t180_sd"] or "nan"),
                        e_ball=float(r["e_rebound_mean"]), e_ball_sd=float(r["e_rebound_sd"] or "nan"),
                        n_valid=int(float(r["n_valid"]))))
    return pd.DataFrame(out)


# ------------------------------------------------------------------ fronts ----
def pareto_mask(t, e):
    """Non-dominated mask for joint minimization (campaign_data.pareto_mask)."""
    keep = []
    for i in range(len(t)):
        dominated = any(t[j] <= t[i] and e[j] <= e[i] and (t[j] < t[i] or e[j] < e[i])
                        for j in range(len(t)))
        keep.append(not dominated)
    return keep


def hypervolume(t, e, ref):
    """Dominated hypervolume under minimization (campaign_data.hypervolume)."""
    keep = pareto_mask(t, e)
    pts = sorted((ti, ei) for ti, ei, k in zip(t, e, keep) if k)
    hv = 0.0
    for i, (ti, ei) in enumerate(pts):
        if ti >= ref[0] or ei >= ref[1]:
            continue
        nxt = min(ref[0], pts[i + 1][0]) if i + 1 < len(pts) else ref[0]
        hv += max(0.0, nxt - ti) * (ref[1] - ei)
    return hv


def pareto_layers(t, e) -> list[int]:
    """Non-dominated sorting: 1 = the front, 2 = the front once layer 1 is removed, ..."""
    t, e = list(t), list(e)
    layer, left, cur = [0] * len(t), set(range(len(t))), 1
    while left:
        idx = sorted(left)
        keep = pareto_mask([t[i] for i in idx], [e[i] for i in idx])
        for i, k in zip(idx, keep):
            if k:
                layer[i] = cur
                left.discard(i)
        cur += 1
    return layer


def front_table(arts: pd.DataFrame, col: str, ref) -> tuple[list[dict], list]:
    rows, fronts, prev, prev_hv = [], [], set(), None
    for batch in (1, 2, 3, 4):
        cum = arts[arts.campaign_batch <= batch]
        t, e = cum.T180.tolist(), cum[col].tolist()
        keep = pareto_mask(t, e)
        mem = cum[keep].sort_values("T180")
        hv = hypervolume(t, e, ref)
        ids = mem.specimen.tolist()
        rows.append({"after_batch": BATCH_NAMES[batch], "articles_cumulative": len(cum),
                     "hv": round(hv, 3),
                     "hv_gain_pct": None if prev_hv is None else round(100 * (hv - prev_hv) / prev_hv, 1),
                     "best_t180": round(min(t), 3), "min_I_reb_mg": round(min(e), 2),
                     "front": " ".join(ids), "entered": " ".join(sorted(set(ids) - prev)),
                     "left": " ".join(sorted(prev - set(ids)))})
        fronts.append((batch, mem, hv))
        prev, prev_hv = set(ids), hv
    return rows, fronts


# ----------------------------------------------------------------- figures ----
LABEL_OFFSETS = {   # (dx, dy) in points for labels that would sit on top of each other
    "I_reb_ball": {"drran5": (2, 7), "drran3": (-34, -9), "r2d2c6": (5, -9)},
    "I_reb_int": {"ajhby6": (-30, 6), "drran2": (5, 4), "drran5": (-31, -4), "corny2": (5, -9)},
    "I_reb_int_v0all": {"ajhby6": (-30, 6), "drran1": (5, 4), "drran2": (-34, -2), "drran5": (5, -10)},
    "all53": {"ajhby6": (-30, 6), "drran2": (5, 4), "drran5": (-31, -4), "2dran3": (5, -9),
              "corny2": (5, -9)},
}


def _label(ax, name, x, y, key):
    dx, dy = LABEL_OFFSETS.get(key, {}).get(name, (4, 3))
    ax.annotate(name, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=6.8, color=INK)


def _front_axes(ax, arts, fronts, col, ylabel, ylim, label_front=False, ref=None):
    ax.scatter(arts.T180, arts[col], s=22, facecolor="white", edgecolor=GRAY, linewidth=0.8, zorder=2)
    handles = [Line2D([], [], ls="none", marker="o", ms=4.6, mfc="white", mec=GRAY, mew=0.8,
                      label=f"Measured specimen ({len(arts)})")]
    for (batch, mem, hv), color in zip(fronts, FRONT_BLUES):
        ax.plot(mem.T180, mem[col], "-", color=color, lw=1.8, zorder=3, solid_capstyle="round")
        ax.scatter(mem.T180, mem[col], s=22, facecolor=color, edgecolor=INK, linewidth=0.6, zorder=4)
        handles.append(Line2D([], [], color=color, lw=1.8, marker="o", ms=4.6, mfc=color, mec=INK,
                              mew=0.6, label=f"Front after batch {batch} (HV {hv:.2f})"))
    if label_front:
        last = fronts[-1][1]
        for _, r in last.iterrows():
            _label(ax, r.specimen, r.T180, r[col], col)
    ax.set_xlabel(r"$t_{180}$")
    ax.set_ylabel(ylabel)
    ax.set_xlim(0.78, 1.36)
    ax.set_ylim(*ylim)
    return handles


def fig_fronts(arts, camp53, fr_ball, fr_int, fr_one, ref_ball, ref_int, ref_one, v0_all):
    """Figure 29: the front-evolution figure with the integral e, in the
    manuscript's layout. Figure 30: (a) as published, (b) the integral with
    Justin's initial velocities, (c) the integral with one initial velocity for
    every specimen, (d) every campaign print, first prints and reprints."""
    ymax = 1000 * np.ceil(max(arts.I_reb_int.max(), arts.I_reb_int_v0all.max()) / 1000 * 1.08 * 4) / 4
    lab_int = r"$I_{\mathrm{reb}}$ (mg), $e$ from the CH4 integral"
    with plt.rc_context(MS_STYLE):
        fig, ax = plt.subplots(figsize=(5.6, 3.3))
        h = _front_axes(ax, arts, fr_int, "I_reb_int", lab_int, (0, ymax))
        ax.legend(handles=h, loc="upper right", frameon=False, handlelength=2.2, borderaxespad=0.2)
        for ext in ("png", "pdf"):
            fig.savefig(FIG / f"29_front_evolution_integral_e.{ext}", bbox_inches="tight", pad_inches=0.02,
                        facecolor="white", metadata={"CreationDate": None} if ext == "pdf" else None)
        plt.close(fig)

        fig, axs = plt.subplots(2, 2, figsize=(11.0, 7.9))
        panels = [
            (axs[0, 0], fr_ball, "I_reb_ball", r"$I_{\mathrm{reb}}$ (mg), ballistic $e$", (0, 80),
             f"a. As published: ballistic e of issue #94 (HV reference {ref_ball[0]}, {ref_ball[1]:g} mg)"),
            (axs[0, 1], fr_int, "I_reb_int", lab_int, (0, ymax),
             "b. e from the integral, Justin's v0: own video v0 for drran and corny,\n"
             f"    {v0_all:.2f} m/s for the seed and r2d2c batches (HV reference {ref_int[0]}, {ref_int[1]:g} mg)"),
            (axs[1, 0], fr_one, "I_reb_int_v0all", lab_int, (0, ymax),
             f"c. e from the integral, one v0 = {v0_all:.2f} m/s for every specimen\n"
             f"    (HV reference {ref_one[0]}, {ref_one[1]:g} mg)"),
        ]
        for ax, fr, col, ylab, ylim, title in panels:
            h = _front_axes(ax, arts, fr, col, ylab, ylim, label_front=True)
            ax.legend(handles=h, loc="upper right", frameon=False, handlelength=2.2, borderaxespad=0.2)
            ax.set_title(title, loc="left", fontsize=8.6)

        ax = axs[1, 1]
        first = camp53[camp53.in_front_set.astype(bool)]
        ax.scatter(first.T180, first.I_reb_int, s=22, facecolor="white", edgecolor=GRAY, linewidth=0.8,
                   zorder=2)
        handles = [Line2D([], [], ls="none", marker="o", ms=4.6, mfc="white", mec=GRAY, mew=0.8,
                          label=f"First print, in the front figure ({len(first)})")]
        for b in ("2dran", "dran3"):
            s_ = camp53[camp53.batch_name == b]
            c, mk, _ = BATCH_STYLE[b]
            ax.scatter(s_.T180, s_.I_reb_int, s=24, marker=mk, facecolor="white", edgecolor=c, linewidth=0.9,
                       zorder=2)
            handles.append(Line2D([], [], ls="none", marker=mk, ms=4.8, mfc="white", mec=c, mew=0.9,
                                  label=f"{BATCH_LEGEND[b]} ({len(s_)})"))
        fr53 = camp53[pareto_mask(camp53.T180.tolist(), camp53.I_reb_int.tolist())].sort_values("T180")
        ax.plot(fr53.T180, fr53.I_reb_int, "-", color=FRONT_BLUES[-1], lw=1.8, zorder=3)
        ax.scatter(fr53.T180, fr53.I_reb_int, s=22, facecolor=FRONT_BLUES[-1], edgecolor=INK, linewidth=0.6,
                   zorder=4)
        for _, r in fr53.iterrows():
            _label(ax, r.specimen, r.T180, r.I_reb_int, "all53")
        handles.append(Line2D([], [], color=FRONT_BLUES[-1], lw=1.8, marker="o", ms=4.6, mfc=FRONT_BLUES[-1],
                              mec=INK, mew=0.6, label=f"Front of all {len(camp53)} prints"))
        ax.legend(handles=handles, loc="upper right", frameon=False, handlelength=2.2, borderaxespad=0.2)
        ax.set_xlabel(r"$t_{180}$")
        ax.set_ylabel(lab_int)
        ax.set_xlim(0.78, 1.36)
        ax.set_ylim(0, ymax)
        ax.set_title("d. Every campaign print with a weighed mass, as in b (the reprints use\n"
                     f"    own video v0 for 2dran, {v0_all:.2f} m/s for dran3)", loc="left", fontsize=8.6)
        fig.tight_layout(w_pad=2.5, h_pad=1.6)
        fig.savefig(FIG / "30_front_ballistic_vs_integral.png", bbox_inches="tight", pad_inches=0.04,
                    facecolor="white")
        plt.close(fig)


def _batch_scatter(ax, d, x, y, labels=None):
    for b in BATCH_SPECS:
        s = d[d.batch_name == b]
        if s.empty:
            continue
        c, mk, filled = BATCH_STYLE[b]
        ax.scatter(s[x], s[y], s=30 if filled else 26, marker=mk, facecolor=c if filled else "white",
                   edgecolor=c if not filled else INK, linewidth=0.9 if not filled else 0.5,
                   zorder=3 if filled else 2, label=BATCH_LEGEND[b])
    if labels is not None:
        for _, r in d[d.specimen.isin(labels)].iterrows():
            ax.annotate(r.specimen, (r[x], r[y]), xytext=(3, 3), textcoords="offset points",
                        fontsize=7, color=INK)


def fig_e_and_ranks(allp, arts, st):
    """Figure 31: e from the integral against the ballistic e (every print), and
    the I_reb rank of the 35 front-figure articles under the two."""
    with plt.rc_context(MS_STYLE | {"font.size": 9, "axes.labelsize": 9.5, "legend.fontsize": 7.5}):
        fig, axs = plt.subplots(1, 2, figsize=(11.0, 4.4))
        ax = axs[0]
        d = allp[allp.batch_name != "1sne"].dropna(subset=["e_int"])
        _batch_scatter(ax, d, "e_ball", "e_int", labels=["6lhxfy", "r2d2c7", "r2d2c9", "corny6", "corny7",
                                                         "corny8", "corny9", "corny2", "drran1", "2dran9",
                                                         "2dran4", "drran5"])
        rs = st["rank_agreement"]["e_all_prints"]
        ax.set_xlabel("ballistic e (campaign tables, drops 3 to 20)")
        ax.set_ylabel("e from the CH4 integral (first peak / v0, drops 3 to 20)")
        ax.set_title(f"a. Every campaign print (n = {rs['n']}; 1sne left out, see README): "
                     f"Spearman ρ = {rs['spearman']:.2f}", loc="left", fontsize=9)
        ax.legend(loc="upper left", frameon=False, ncol=1, fontsize=7)
        ax.grid(color="#e4e3df", lw=0.6, zorder=0)

        ax = axs[1]
        a = arts.copy()
        lab = set(a[a.front_ball | a.front_int].specimen)
        _batch_scatter(ax, a, "rank_ball", "rank_int", labels=lab)
        ax.plot([0, 36], [0, 36], color=GRAY, lw=0.8, ls="--", zorder=1)
        ra = st["rank_agreement"]["I_reb_35"]
        ax.set_xlabel(r"rank of $I_{\mathrm{reb}}$, ballistic e (1 = lowest)")
        ax.set_ylabel(r"rank of $I_{\mathrm{reb}}$, e from the integral (1 = lowest)")
        ax.set_xlim(0, 36)
        ax.set_ylim(0, 36)
        ax.set_title(f"b. The 35 articles of the front figure: Spearman ρ = {ra['spearman']:.2f} "
                     f"(labelled: on either final front)", loc="left", fontsize=9)
        ax.grid(color="#e4e3df", lw=0.6, zorder=0)
        fig.tight_layout(w_pad=2.5)
        fig.savefig(FIG / "31_e_integral_vs_ballistic_and_ranks.png", bbox_inches="tight", pad_inches=0.04,
                    facecolor="white")
        plt.close(fig)


def fig_traces(drops: pd.DataFrame, traces: dict, spec_tab: pd.DataFrame):
    """Figure 32: the integrated vertical velocity of every drop 3 to 20 of every
    specimen, with the first peak that is read as v_f."""
    batches = list(BATCH_SPECS)
    fig, axs = plt.subplots(len(batches), 9, figsize=(18, 2.05 * len(batches)), sharex=True, sharey=True)
    for i, b in enumerate(batches):
        for j, spec in enumerate(BATCH_SPECS[b]):
            ax = axs[i, j]
            c = BATCH_STYLE[b][0]
            dd = drops[(drops.specimen == spec) & drops["drop"].between(*DROPS)]
            for _, r in dd.iterrows():
                if (spec, int(r["drop"])) not in traces:
                    continue                      # no impact found in the record (see n_no_impact)
                tr, vs = traces[(spec, int(r["drop"]))]
                ax.plot(tr, vs, color=c, lw=0.5, alpha=0.55)
                if np.isfinite(r.v_f):
                    ax.plot(r.t_f, r.v_f, "o", ms=2.6, color=INK, zorder=4)
            ax.axhline(0, color="#bdbcb7", lw=0.6)
            row = spec_tab.set_index("specimen").loc[spec]
            ax.set_title(f"{spec}: e = {row.e_int:.3f}", fontsize=8, loc="left")
            ax.text(0.97, 0.05, f"v_f {row.v_f_mean:.2f} m/s\nat {row.t_f_median:.1f} ms"
                    + (f"\naxis {row.vertical_axis}" if row.vertical_axis != "ch4" else ""),
                    transform=ax.transAxes, ha="right", va="bottom", fontsize=6.5, color="#52514e")
            ax.set_xlim(-3, 52)
            ax.set_ylim(-1.0, 3.2)
            ax.grid(color="#efeeea", lw=0.5)
            if j == 0:
                ax.set_ylabel(f"{b}\nv (m/s, + up)", fontsize=8)
            if i == len(batches) - 1:
                ax.set_xlabel("t − t50 (ms)", fontsize=8)
            ax.tick_params(labelsize=7)
    fig.suptitle("Integrated CH4 velocity (3.1 ms moving mean) for drops 3 to 20 of every specimen. "
                 "Black dots: the first local maximum after impact, read as the final velocity v_f.",
                 x=0.01, ha="left", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.985))
    fig.savefig(FIG / "32_integral_traces_all_specimens.png", dpi=110, facecolor="white")
    plt.close(fig)


def three_print(allp: pd.DataFrame) -> dict:
    """Batch 3 was printed three times (drran, 2dran, dran3: the same nine
    designs). Spread of e between the prints of a design against the spread
    between the nine designs, for the integral (both v0 versions) and the
    ballistic e."""
    b3 = allp[allp.batch_name.isin(["drran", "2dran", "dran3"])].copy()
    b3["design_no"] = b3.specimen.str[-1]
    out = {}
    for col in ("e_int", "e_int_v0all", "e_ball", "T180"):
        w = b3.pivot(index="design_no", columns="batch_name", values=col)
        within = float(np.sqrt(w.var(axis=1, ddof=1).mean()))
        between = float(w.mean(axis=1).std(ddof=1))
        k = w.shape[1]
        icc = (between ** 2 - within ** 2 / k) / (between ** 2 - within ** 2 / k + within ** 2)
        rho_12 = stats.spearmanr(w["drran"], w["2dran"])[0]
        out[col] = dict(within_design_sd=round(within, 4), between_design_sd_of_means=round(between, 4),
                        icc_single_print=round(float(icc), 2), spearman_drran_vs_2dran=round(float(rho_12), 2),
                        spearman_drran_vs_dran3=round(float(stats.spearmanr(w["drran"], w["dran3"])[0]), 2))
    return out


# -------------------------------------------------------------------- main ----
def spearman(x, y) -> dict:
    x, y = np.asarray(x, float), np.asarray(y, float)
    m = np.isfinite(x) & np.isfinite(y)
    rho, p = stats.spearmanr(x[m], y[m])
    return dict(n=int(m.sum()), spearman=round(float(rho), 3), p=float(f"{p:.2g}"))


def main():
    r6 = pd.read_csv(RES / "round6_specimen_summary.csv")
    v0_of = dict(zip(r6.specimen, r6.v_initial_down))
    v0_all = float(np.mean(list(v0_of.values())))
    drops, traces = run_integrals(v0_of, v0_all)
    drops.to_csv(RES / "round8_integral_per_drop.csv", index=False, float_format="%.4f")

    # ---- per specimen
    use = drops[drops["drop"].between(*DROPS)]
    g = use.groupby("specimen")
    spec_tab = pd.DataFrame({
        "batch": g.batch.first(), "vertical_axis": g.vertical_axis.first(),
        "v0": g.v0.first(), "v0_source": g.v0_source.first(),
        "n_drops": g.e.count(), "n_no_impact": g.t50.apply(lambda x: int(x.isna().sum())),
        "n_no_peak": g.apply(lambda x: int((x.t50.notna() & x.v_f.isna()).sum()), include_groups=False),
        "v_f_mean": g.v_f.mean(), "v_f_sd": g.v_f.std(),
        "t_f_median": g.t_f.median(), "t_f_min": g.t_f.min(), "t_f_max": g.t_f.max(),
        "e_int": g.e.mean(), "e_int_sd": g.e.std(),
        "e_int_v0all": g.e_v0all.mean(), "e_int_nog": g.e_nog.mean(),
        "t_f_nog_median": g.t_f_nog.median(),
        "e_int_drops1_20": drops.groupby("specimen").e.mean(),
        "v_f_drops1_20": drops.groupby("specimen").v_f.mean(),
        "gain15_ch2": g.gain15_ch2.mean(), "gain15_ch3": g.gain15_ch3.mean(),
        "gain15_ch4": g.gain15_ch4.mean(), "gain15_ch5": g.gain15_ch5.mean(),
    }).reset_index()
    vert_gain = np.where(spec_tab.vertical_axis == "ch3", spec_tab.gain15_ch3, spec_tab.gain15_ch4)
    spec_tab["gain15_vertical_over_ch5"] = vert_gain / spec_tab.gain15_ch5

    camp = campaign_rows()
    allp = spec_tab.merge(camp, on="specimen", how="left")
    allp["I_reb_ball"] = 1000 * allp.mass_g * allp.e_ball ** 2
    allp["I_reb_int"] = 1000 * allp.mass_g * allp.e_int ** 2
    allp["I_reb_int_v0all"] = 1000 * allp.mass_g * allp.e_int_v0all ** 2
    allp["I_reb_int_drops1_20"] = 1000 * allp.mass_g * allp.e_int_drops1_20 ** 2
    allp["I_reb_int_nog"] = 1000 * allp.mass_g * allp.e_int_nog ** 2
    order = {s: i for i, s in enumerate(BATCH_OF)}
    allp = allp.sort_values("specimen", key=lambda s: s.map(order)).reset_index(drop=True)

    # ---- the 35 articles of the front figure
    arts = allp[allp.in_front_set.fillna(False).astype(bool)].copy()
    arts["campaign_batch"] = arts.campaign_batch.astype(int)
    assert len(arts) == 35, len(arts)
    ref_ball = (1.35, 50.0)
    ref_int = (1.35, float(500 * np.ceil(arts.I_reb_int.max() / 500)))
    rows_b, fr_b = front_table(arts, "I_reb_ball", ref_ball)
    rows_i, fr_i = front_table(arts, "I_reb_int", ref_int)
    ref_one = (1.35, float(500 * np.ceil(arts.I_reb_int_v0all.max() / 500)))
    rows_o, fr_o = front_table(arts, "I_reb_int_v0all", ref_one)
    pd.DataFrame(rows_o).to_csv(RES / "round8_front_evolution_integral_e_one_v0.csv", index=False)
    committed = read_csv("t3-prism-bo-front-evolution-me2.csv")
    mism = [(c["after_batch"], c["front"], r["front"]) for c, r in zip(committed, rows_b)
            if c["front"] != r["front"] or abs(float(c["hv_ref_1.35_50mg"]) - r["hv"]) > 1e-3]
    assert not mism, mism                                   # the published front is reproduced
    pd.DataFrame(rows_i).to_csv(RES / "round8_front_evolution_integral_e.csv", index=False)
    pd.DataFrame(rows_b).to_csv(RES / "round8_front_evolution_ballistic_check.csv", index=False)

    arts["front_ball"] = pareto_mask(arts.T180.tolist(), arts.I_reb_ball.tolist())
    arts["front_int"] = pareto_mask(arts.T180.tolist(), arts.I_reb_int.tolist())
    arts["layer_ball"] = pareto_layers(arts.T180, arts.I_reb_ball)
    arts["layer_int"] = pareto_layers(arts.T180, arts.I_reb_int)
    arts["rank_ball"] = arts.I_reb_ball.rank(method="min").astype(int)
    arts["rank_int"] = arts.I_reb_int.rank(method="min").astype(int)
    for k in ("v0all", "drops1_20", "nog"):
        arts[f"front_int_{k}"] = pareto_mask(arts.T180.tolist(), arts[f"I_reb_int_{k}"].tolist())
    allp = allp.merge(arts[["specimen", "front_ball", "front_int", "layer_ball", "layer_int",
                            "rank_ball", "rank_int"]], on="specimen", how="left")

    # the 18 front-figure articles with a tracked video (drran, corny): fronts with
    # the video e (round 6: peak upward / initial, vertical) against the integral e
    vid = arts[arts.specimen.isin(v0_of)].merge(r6[["specimen", "ratio_mean"]], on="specimen")
    vid["I_reb_video"] = 1000 * vid.mass_g * vid.ratio_mean ** 2
    video_check = dict(
        n=int(len(vid)),
        front_video=vid[pareto_mask(vid.T180.tolist(), vid.I_reb_video.tolist())].sort_values("T180").specimen.tolist(),
        front_integral=vid[pareto_mask(vid.T180.tolist(), vid.I_reb_int.tolist())].sort_values("T180").specimen.tolist(),
        front_integral_one_v0=vid[pareto_mask(vid.T180.tolist(), vid.I_reb_int_v0all.tolist())].sort_values("T180").specimen.tolist(),
        front_ballistic=vid[pareto_mask(vid.T180.tolist(), vid.I_reb_ball.tolist())].sort_values("T180").specimen.tolist(),
        spearman_I_reb_integral_vs_video=spearman(vid.I_reb_video, vid.I_reb_int),
        spearman_I_reb_integral_one_v0_vs_video=spearman(vid.I_reb_video, vid.I_reb_int_v0all),
        spearman_I_reb_ballistic_vs_video=spearman(vid.I_reb_video, vid.I_reb_ball),
        e_integral_minus_video_mean=round(float((vid.e_int - vid.ratio_mean).mean()), 3),
        e_integral_minus_video_sd=round(float((vid.e_int - vid.ratio_mean).std()), 3))

    # every campaign print (53, first prints and reprints): its own front, for reference
    camp53 = allp[allp.campaign_batch.notna() & allp.mass_g.notna()].copy()
    camp53_front = camp53[pareto_mask(camp53.T180.tolist(), camp53.I_reb_int.tolist())]

    # ---- stats
    tracked = allp[allp.specimen.isin(v0_of)]
    r6m = r6.set_index("specimen")
    rep = (tracked.set_index("specimen").v_f_drops1_20 - r6m.int_first_peak_mean).abs()
    soft = arts.specimen.isin(SOFT)
    st = {
        "integration": dict(signal="CH4 (CH3 on r2d2c9), 50 kHz", acceleration="9.81*CH4 - 9.81 m/s^2",
                            moving_mean_samples=NS, moving_mean_ms=round(NS / FS_KHZ, 2),
                            search_ms=list(SEARCH), prominence_m_s=PROMINENCE, drops=list(DROPS),
                            v0_mean_of_27_m_s=round(v0_all, 4),
                            v0_carried_from_ms=PRE_CENTRE),
        "specimens": dict(with_records=int(len(spec_tab)), front_figure_articles=int(len(arts)),
                          campaign_prints_with_mass=int(len(camp53)),
                          v0_own_video=int(spec_tab.v0_source.eq("video, own").sum())),
        "round6_reproduced": dict(n=int(rep.notna().sum()), max_abs_diff_m_s=float(f"{rep.max():.2g}")),
        "drops_without_impact": use[use.t50.isna()][["specimen", "drop"]].values.tolist(),
        "drops_without_first_peak": use[use.t50.notna() & use.v_f.isna()][["specimen", "drop"]].values.tolist(),
        "axis_check": dict(
            vertical_over_ch5_min=round(float(spec_tab.gain15_vertical_over_ch5.min()), 3),
            vertical_over_ch5_max=round(float(spec_tab.gain15_vertical_over_ch5.max()), 3),
            r2d2c9=dict(spec_tab.set_index("specimen").loc["r2d2c9",
                        ["gain15_ch2", "gain15_ch3", "gain15_ch4", "gain15_ch5"]].round(2))),
        "e_int_range": {
            "front_figure_35": [round(float(arts.e_int.min()), 3), round(float(arts.e_int.max()), 3)],
            "soft_80deg_corny6_9": [round(float(arts[soft].e_int.min()), 3), round(float(arts[soft].e_int.max()), 3)],
            "others_31": [round(float(arts[~soft].e_int.min()), 3), round(float(arts[~soft].e_int.max()), 3)]},
        "e_ball_range_35": [round(float(arts.e_ball.min()), 4), round(float(arts.e_ball.max()), 4)],
        "e_int_over_e_ball_median_35": round(float((arts.e_int / arts.e_ball).median()), 1),
        "I_reb_int_range_mg_35": [round(float(arts.I_reb_int.min()), 0), round(float(arts.I_reb_int.max()), 0)],
        "I_reb_ball_range_mg_35": [round(float(arts.I_reb_ball.min()), 2), round(float(arts.I_reb_ball.max()), 2)],
        "mass_range_g_35": [float(arts.mass_g.min()), float(arts.mass_g.max())],
        "hv_reference": dict(ballistic=list(ref_ball), integral=list(ref_int), integral_one_v0=list(ref_one)),
        "rank_agreement": {
            "e_all_prints": spearman(allp[allp.batch_name != "1sne"].e_ball, allp[allp.batch_name != "1sne"].e_int),
            "e_35": spearman(arts.e_ball, arts.e_int),
            "I_reb_35": spearman(arts.I_reb_ball, arts.I_reb_int),
            "I_reb_35_without_80deg": spearman(arts[~soft].I_reb_ball, arts[~soft].I_reb_int),
            "e_int_vs_T180_35": spearman(arts.T180, arts.e_int),
            "e_ball_vs_T180_35": spearman(arts.T180, arts.e_ball),
            "I_reb_int_vs_T180_35": spearman(arts.T180, arts.I_reb_int),
            "I_reb_ball_vs_T180_35": spearman(arts.T180, arts.I_reb_ball),
            "e_int_vs_e_int_v0all_35": spearman(arts.e_int, arts.e_int_v0all),
            "e_int_vs_drops1_20_35": spearman(arts.e_int, arts.e_int_drops1_20),
            "e_int_vs_nog_35": spearman(arts.e_int, arts.e_int_nog),
        },
        "fronts_final": {
            "ballistic": arts[arts.front_ball].sort_values("T180").specimen.tolist(),
            "integral": arts[arts.front_int].sort_values("T180").specimen.tolist(),
            "integral_one_v0": arts[arts.front_int_v0all].sort_values("T180").specimen.tolist(),
            "integral_drops1_20": arts[arts.front_int_drops1_20].sort_values("T180").specimen.tolist(),
            "integral_no_g_subtraction": arts[arts.front_int_nog].sort_values("T180").specimen.tolist(),
            "integral_all_53_campaign_prints": camp53_front.sort_values("T180").specimen.tolist(),
        },
        "front_evolution_integral": rows_i,
        "front_evolution_integral_one_v0": rows_o,
        "three_print_reproducibility": three_print(allp),
        "video_check_18": video_check,
        "layer_changes_35": int((arts.layer_ball != arts.layer_int).sum()),
        "rank_moves_35": {r.specimen: [int(r.rank_ball), int(r.rank_int)] for _, r in arts.iterrows()},
        "best_I_reb_after_batch": {
            "ballistic": [r["min_I_reb_mg"] for r in rows_b], "integral": [r["min_I_reb_mg"] for r in rows_i],
            "integral_one_v0": [r["min_I_reb_mg"] for r in rows_o]},
        "front_evolution_ballistic": rows_b,
        "pareto_layers_35": {r.specimen: [int(r.layer_ball), int(r.layer_int)] for _, r in arts.iterrows()},
    }
    (RES / "round8_stats.json").write_text(json.dumps(st, indent=1, default=float))

    cols = ["specimen", "batch", "design", "campaign_batch", "in_front_set", "vertical_axis", "v0",
            "v0_source", "n_drops", "n_no_impact", "n_no_peak", "v_f_mean", "v_f_sd", "t_f_median", "t_f_min", "t_f_max",
            "e_int", "e_int_sd", "e_int_v0all", "e_int_drops1_20", "e_int_nog", "mass_g", "T180", "T180_sd",
            "n_valid", "e_ball", "e_ball_sd", "I_reb_ball", "I_reb_int", "I_reb_int_v0all",
            "I_reb_int_drops1_20", "I_reb_int_nog", "front_ball", "front_int", "layer_ball", "layer_int",
            "rank_ball", "rank_int", "gain15_ch2", "gain15_ch3", "gain15_ch4", "gain15_ch5",
            "gain15_vertical_over_ch5"]
    allp[cols].to_csv(RES / "round8_specimen_summary.csv", index=False, float_format="%.4f")
    (RES / "round8_table.md").write_text(table_md(allp))

    fig_fronts(arts, camp53, fr_b, fr_i, fr_o, ref_ball, ref_int, ref_one, v0_all)
    fig_e_and_ranks(allp, arts, st)
    fig_traces(drops, traces, spec_tab)
    print(json.dumps({k: st[k] for k in ("specimens", "round6_reproduced", "drops_without_impact", "drops_without_first_peak",
                                          "axis_check", "e_int_range", "rank_agreement", "fronts_final",
                                          "hv_reference")}, indent=1, default=float))
    for r in rows_i:
        print(r)


def table_md(d: pd.DataFrame) -> str:
    def f(x, fmt="{:.3f}"):
        return "" if pd.isna(x) else fmt.format(x)

    def yn(x):
        return "" if pd.isna(x) else ("yes" if bool(x) else "")

    head = ("| specimen | batch | v0 (m/s) | v_f (m/s) | t_f (ms) | e, integral | e, ballistic | T180 | "
            "mass (g) | I_reb, integral (mg) | I_reb, ballistic (mg) | front, integral | front, ballistic | "
            "Pareto layer (ball. → int.) |\n|" + "---|" * 14 + "\n")
    out = []
    for _, r in d.iterrows():
        lay = "" if pd.isna(r.layer_ball) else f"{int(r.layer_ball)} → {int(r.layer_int)}"
        v0 = f(r.v0, "{:.2f}") + ("" if r.v0_source == "video, own" else "*")
        out.append(f"| {r.specimen} | {r.batch} | {v0} | {f(r.v_f_mean, '{:.2f}')} ± {f(r.v_f_sd, '{:.2f}')} | "
                   f"{f(r.t_f_median, '{:.1f}')} | {f(r.e_int)} ± {f(r.e_int_sd)} | {f(r.e_ball, '{:.4f}')} | "
                   f"{f(r.T180)} | {f(r.mass_g, '{:.2f}')} | {f(r.I_reb_int, '{:.0f}')} | "
                   f"{f(r.I_reb_ball, '{:.1f}')} | {yn(r.front_int)} | {yn(r.front_ball)} | {lay} |")
    return head + "\n".join(out) + "\n\n* v0 = the mean video initial speed of the 27 tracked specimens.\n"


if __name__ == "__main__":
    main()
