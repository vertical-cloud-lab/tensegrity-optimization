"""Round 5 of issue #134 (2026-12-07): figures and tables for the final
window taken at the moment the specimen's shape is restored.

Run after rebound_window.py, velocity_analysis.py and
ballistic_and_short_window.py.

Figures:
  16  compression at the wired tip against time, every specimen, with the
      3 mm threshold and the two final windows
  17  the four 80-degree designs: compression and tip velocity of each clip,
      with the round-4 window, the new window, and the integrated
      accelerometer
  18  vertical velocity of the tip against that of the carriage over the
      same final window: how much of the final velocity is the carriage

Tables: results/window_sensitivity.csv (final velocity of the 80-degree designs
for other window widths and restored-moment thresholds),
results/carriage_velocity_per_clip.csv, results/round5_table.md (every number
per specimen), results/round5_stats.json.

Usage: python round5_figures.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import rebound_window as RW  # noqa: E402
import velocity_analysis as VA  # noqa: E402
from make_figures import (BATCH_COLOR, BATCH_LABEL, GRID, INK, INK2, MUTED, NEW_WIN, ORDER, R4,  # noqa: E402
                          SOFT)

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
FIG = HERE / "figures"
DT_MS = 1000.0 / 959.04


def traces():
    ct = pd.read_csv(RES / "compression_traces.csv")
    return {c: g for c, g in ct.groupby("clip")}


def fig_compression_all(clips: pd.DataFrame, shape: pd.DataFrame, ct: dict):
    specs = [s for b in ["corny", "drran", "2dran"] for s in ORDER[b]]
    fig, axes = plt.subplots(3, 9, figsize=(24, 8.6), sharex=True, sharey=True)
    shades = ["#2a78d6", "#5f9be3", "#93bdee"]
    sh = shape.set_index("clip")
    for ax, sp in zip(axes.ravel(), specs):
        cs = clips[clips.specimen == sp]
        ax.axvspan(5, 25, color="#f0efec", zorder=0)
        ax.axhline(0, color=MUTED, lw=0.8)
        ax.axhline(RW.PEAK_MM, color="#eb6834", lw=0.9, ls=":")
        for k, (_, c) in enumerate(cs.iterrows()):
            g = ct[c["clip"]]
            ax.plot(g.t_ms, g.c_mm_3frame, lw=1.3, color=shades[k % 3])
            if sp in SOFT:
                tr = sh.loc[c["clip"], "t_restored_ms"]
                ax.axvspan(tr - RW.HALF_MS, tr + RW.HALF_MS, color=NEW_WIN, alpha=0.18, lw=0, zorder=0)
                ax.plot([tr], [0], "v", color=NEW_WIN, ms=6, mec="white", mew=0.6, zorder=5)
        pk = shape[shape.specimen == sp].c_peak_mm.median()
        ax.set_title(f"{sp}: peak {pk:.1f} mm", loc="left", fontsize=9.5,
                     color=INK if sp in SOFT else INK2, fontweight="bold" if sp in SOFT else "normal")
        ax.set_xlim(-25, 90)
        ax.set_ylim(-5, 20)
        ax.grid(color=GRID, lw=0.7)
    for ax in axes[-1]:
        ax.set_xlabel("time from impact t50 (ms)")
    for ax in axes[:, 0]:
        ax.set_ylabel("compression at the\nwired tip (mm)")
    h = [plt.Line2D([], [], color=shades[0], lw=1.3),
         plt.Rectangle((0, 0), 1, 1, color="#f0efec"),
         plt.Rectangle((0, 0), 1, 1, color=NEW_WIN, alpha=0.3),
         plt.Line2D([], [], color=NEW_WIN, marker="v", ls="", ms=6),
         plt.Line2D([], [], color="#eb6834", lw=0.9, ls=":")]
    lab = ["compression of each filmed drop (one shade per drop; 3-frame mean)",
           "round 4 final window, 5 to 25 ms (kept for the 23 40° designs)",
           "round 5 final window: 6 ms centred on the moment the shape is restored (80° designs)",
           "moment the shape is restored",
           f"threshold for significant deformation: {RW.PEAK_MM:.0f} mm at the peak"]
    fig.legend(h, lab, loc="lower left", ncol=3, frameon=False, fontsize=9, bbox_to_anchor=(0.01, 0.0))
    fig.suptitle("How far each specimen is compressed after impact: distance from the wired tip to the carriage, "
                 "compared with the same distance at rest (positive: compressed; negative: stretched)",
                 x=0.01, ha="left", color=INK, fontsize=11.5)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(FIG / "16_compression_all_specimens.png", dpi=130)
    plt.close(fig)


def accel_traces(summ: pd.DataFrame, specs) -> dict:
    """Median integrated CH4 velocity over drops 1 to 20, per specimen, on a
    common time grid (ms after the integral's own t50)."""
    grid = np.arange(-2.0, 60.0, 0.1)
    out = {}
    for sp in specs:
        s = summ.set_index("specimen").loc[sp]
        wf = VA.load_waveforms(sp)
        vv = []
        for _, g in wf.groupby("drop_number"):
            r = VA.accel_drop(g.time_ms.to_numpy(), g[["ch2_g", "ch3_g", "ch4_g"]].to_numpy(float),
                              -s.v_initial_z_mean, -(VA.GAP_MS + VA.WIN_MS / 2))
            if r is None:
                continue
            t, v = r["trace"]
            vv.append(np.interp(grid, t, v[:, 2], left=np.nan, right=np.nan))
        out[sp] = (grid, np.nanmedian(np.array(vv), axis=0))
    return out


def fig_soft_detail(clips: pd.DataFrame, shape: pd.DataFrame, ct: dict, summ: pd.DataFrame,
                    vtr: dict, acc: dict):
    fig, axes = plt.subplots(2, 4, figsize=(20, 8.4), sharex=True)
    shades = ["#2a78d6", "#5f9be3", "#93bdee"]
    sh = shape.set_index("clip")
    s_idx = summ.set_index("specimen")
    r4 = pd.read_csv(R4 / "specimen_summary.csv").set_index("specimen")
    for j, sp in enumerate(SOFT):
        cs = clips[clips.specimen == sp]
        top, bot = axes[0, j], axes[1, j]
        for ax in (top, bot):
            ax.axvspan(5, 25, color="#f0efec", zorder=0)
            ax.grid(color=GRID, lw=0.7)
        top.axhline(0, color=MUTED, lw=0.8)
        bot.axhline(0, color=MUTED, lw=0.8)
        for k, (_, c) in enumerate(cs.iterrows()):
            g = ct[c["clip"]]
            stem = c["clip"].replace(".MP4", "")
            tr = sh.loc[c["clip"], "t_restored_ms"]
            tp = sh.loc[c["clip"], "t_passes_part_ms"]
            lab = c["clip"].replace(".MP4", "").split("-")[1]
            top.plot(g.t_ms, g.c_mm_3frame, lw=1.4, color=shades[k], label=f"drop {lab}")
            top.plot([tr], [0], "v", color=NEW_WIN, ms=8, mec="white", mew=0.8, zorder=5)
            if np.isfinite(tp):
                top.plot([tp], [-3.6], "|", color=INK2, ms=9, mew=1.5)
            for ax in (top, bot):
                ax.axvspan(c.post_lo_ms, c.post_hi_ms, color=NEW_WIN, alpha=0.16, lw=0, zorder=0)
            v = vtr.get(c["clip"])
            if v is not None:
                bot.plot(v["t_rel_ms"], v["vz"], "o-", ms=2.6, lw=0.8, color=shades[k])
            del stem
        if sp in acc:
            t, v = acc[sp]
            bot.plot(t, v, color="#eb6834", lw=1.8, label="accelerometer integral, CH4\n(median of drops 1 to 20)")
        r = s_idx.loc[sp]
        top.set_title(f"{sp}: shape restored at {cs.post_lo_ms.mean() + RW.HALF_MS:.1f} ms (mean)",
                      loc="left", fontsize=10, color=INK)
        bot.set_title(f"final vertical velocity: {r.v_final_z_mean:.2f} m/s "
                      f"(round 4: {r4.loc[sp, 'v_final_z_mean']:.2f})\n"
                      f"ratio {r.ratio_mean:.3f} (round 4: {r4.loc[sp, 'ratio_mean']:.3f})",
                      loc="left", fontsize=9.5, color=INK2)
        top.set_ylim(-5, 20)
        bot.set_ylim(-1.0, 3.0)
        bot.set_xlim(-3, 60)
        bot.set_xlabel("time from impact t50 (ms)")
        top.legend(frameon=False, fontsize=8, loc="upper right")
    axes[0, 0].set_ylabel("compression at the wired tip (mm)\n(3-frame mean)")
    axes[1, 0].set_ylabel("vertical velocity of the wired tip\n(m/s, + up; video dots)")
    axes[1, 0].legend(frameon=False, fontsize=8, loc="upper right")
    axes[0, 0].text(0.02, 0.04, "| : the two tracking passes part\n(the top housings separate)",
                    transform=axes[0, 0].transAxes, fontsize=8, color=INK2, va="bottom")
    fig.suptitle("The four 80° designs: grey band = round 4 final window (5 to 25 ms); green band = round 5 window, "
                 "6 ms centred on the moment the compression returns to zero (green triangle), one band per drop",
                 x=0.01, ha="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "17_restored_window_80deg.png", dpi=140)
    plt.close(fig)


def window_sensitivity(clips: pd.DataFrame, shape: pd.DataFrame, ct: dict) -> pd.DataFrame:
    """Final vertical velocity of the 80-degree clips for other window widths and
    for the restored moment defined at +-0.5 mm instead of 0."""
    vc = pd.read_csv(RES / "video_per_clip.csv")
    specs = json.loads((HERE / "inputs" / "specimens.json").read_text())
    rows = []
    for _, c in vc[vc.specimen.isin(SOFT)].iterrows():
        stem = c["clip"].replace(".MP4", "")
        meta = json.loads((RES / "tracks" / f"{stem}_meta.json").read_text())
        g = ct[c["clip"]]
        t, cs = g.t_ms.to_numpy(), g.c_mm_3frame.to_numpy()
        row = dict(specimen=c.specimen, clip=c["clip"])
        for lvl in (-0.5, 0.0, 0.5):
            tr = RW.restored_time(t, cs - lvl)
            row[f"t_restored_at_{lvl:+.1f}mm"] = tr
            for w in (3.0, 6.0, 10.0):
                r = VA.video_clip(RES / "tracks" / f"{stem}_track.csv", meta, specs[c.specimen],
                                  (tr - w / 2, tr + w / 2))
                row[f"vf_z_w{w:g}_at_{lvl:+.1f}mm"] = r.get("v_final_z", np.nan)
        rows.append(row)
    d = pd.DataFrame(rows)
    d.to_csv(RES / "window_sensitivity.csv", index=False, float_format="%.4f")
    return d


def carriage_velocity(clips: pd.DataFrame, shape: pd.DataFrame) -> pd.DataFrame:
    """Vertical velocity of the carriage over the clip's initial and final
    windows (same formula as the tip; the carriage patch's pixels divided by k)."""
    sh = shape.set_index("clip")
    rows = []
    for _, c in clips.iterrows():
        stem = c["clip"].replace(".MP4", "")
        ca = pd.read_csv(RES / "tracks" / f"{stem}_carriage.csv")
        k = sh.loc[c["clip"], "k"]
        x = ca.xc_px.to_numpy().copy()
        x[ca.ncc_c.to_numpy() < 0.6] = np.nan
        t = (ca.frame.to_numpy()[:-1] + 0.5 - c.t50_frame) * DT_MS
        vz = -np.diff(x) * c.mm_per_px * 1e-3 / k / (DT_MS * 1e-3)      # m/s, + up
        pre = (t >= -25) & (t <= -5) & np.isfinite(vz)
        post = (t >= c.post_lo_ms) & (t <= c.post_hi_ms) & np.isfinite(vz)
        old = (t >= 5) & (t <= 25) & np.isfinite(vz)
        rows.append(dict(specimen=c.specimen, clip=c["clip"], carriage_v_initial_z=float(np.mean(vz[pre])),
                         carriage_v_final_z=float(np.mean(vz[post])),
                         carriage_v_5_25ms_z=float(np.mean(vz[old])),
                         tip_v_initial_z=c.v_initial_z, tip_v_final_z=c.v_final_z))
    d = pd.DataFrame(rows)
    d.to_csv(RES / "carriage_velocity_per_clip.csv", index=False, float_format="%.4f")
    return d


def fig_carriage(cv: pd.DataFrame, summ: pd.DataFrame) -> dict:
    a = cv.groupby("specimen").agg(carr=("carriage_v_final_z", "mean"), carr_sd=("carriage_v_final_z", "std"),
                                   tip=("tip_v_final_z", "mean"), tip_sd=("tip_v_final_z", "std"),
                                   ci=("carriage_v_initial_z", "mean"), ti=("tip_v_initial_z", "mean")).reset_index()
    a["batch"] = a.specimen.map(summ.set_index("specimen").batch)
    fig, ax = plt.subplots(figsize=(6.6, 6.0))
    for b, col in BATCH_COLOR.items():
        e = a[a.batch == b]
        ax.errorbar(e.carr, e.tip, xerr=e.carr_sd, yerr=e.tip_sd, fmt="o", ms=7, color=col, mec="white", mew=1.2,
                    capsize=2.5, elinewidth=1.1, label=BATCH_LABEL[b], zorder=3)
    e = a[a.specimen.isin(SOFT)]
    ax.scatter(e.carr, e.tip, s=170, facecolors="none", edgecolors=INK, lw=1.0, zorder=4,
               label="80° designs (window around the restored moment)")
    for _, r in e.iterrows():
        ax.annotate(r.specimen, (r.carr, r.tip), xytext=(7, -3), textcoords="offset points", fontsize=8, color=INK2)
    lim = (0, 1.45)
    ax.plot(lim, lim, color=MUTED, lw=1.2, ls="--", zorder=0)
    ax.text(lim[1] - 0.03, lim[1] - 0.1, "equal", color=MUTED, ha="right", fontsize=8)
    ax.set_xlim(lim); ax.set_ylim(lim); ax.set_aspect("equal")
    ax.grid(color=GRID, lw=0.8)
    ax.set_xlabel("carriage: vertical velocity over the final window (m/s, + up)")
    ax.set_ylabel("wired tip: vertical velocity over the final window (m/s, + up)")
    soft = a.specimen.isin(SOFT)
    d40 = (a.tip - a.carr)[~soft]
    d80 = (a.tip - a.carr)[soft]
    ax.text(0.40, 0.64, f"tip − carriage, 40° designs:\nmean {d40.mean():+.2f} m/s "
                        f"(range {d40.min():+.2f} to {d40.max():+.2f})\n"
                        f"tip − carriage, 80° designs:\nmean {d80.mean():+.2f} m/s "
                        f"(range {d80.min():+.2f} to {d80.max():+.2f})",
            transform=ax.transAxes, va="top", fontsize=8.3, color=INK2)
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.set_title("How much of the tip's final velocity is the carriage\n(each point: one specimen, mean ± SD "
                 "over its 3 filmed drops;\nsame window for the tip and the carriage)", loc="left", color=INK,
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(FIG / "18_tip_vs_carriage_final_velocity.png", dpi=160)
    plt.close(fig)
    return dict(tip_minus_carriage_40_mean=float(d40.mean()), tip_minus_carriage_40_min=float(d40.min()),
                tip_minus_carriage_40_max=float(d40.max()), tip_minus_carriage_80_mean=float(d80.mean()),
                tip_minus_carriage_80_min=float(d80.min()), tip_minus_carriage_80_max=float(d80.max()),
                carriage_share_40_median=float((a.carr / a.tip)[~soft].median()),
                carriage_share_80_median=float((a.carr / a.tip)[soft].median()),
                initial_tip_minus_carriage_max_abs=float((a.ti - a.ci).abs().max()))


def main():
    clips = pd.read_csv(RES / "video_per_clip.csv")
    clips = clips[clips.status == "ok"]
    shape = pd.read_csv(RES / "shape_per_clip.csv")
    summ = pd.read_csv(RES / "specimen_summary.csv")
    ct = traces()
    vtr = np.load(RES / "_traces.npy", allow_pickle=True).item()["video"]
    fig_compression_all(clips, shape, ct)
    acc = accel_traces(summ, SOFT)
    fig_soft_detail(clips, shape, ct, summ, vtr, acc)
    ws = window_sensitivity(clips, shape, ct)
    cv = carriage_velocity(clips, shape)
    st = dict(carriage=fig_carriage(cv, summ))
    sp = shape.groupby("specimen").c_peak_mm.median()
    soft = sp.index.isin(SOFT)
    st["peak_compression_40_max_mm"] = float(sp[~soft].max())
    st["peak_compression_80_min_mm"] = float(sp[soft].min())
    st["peak_compression_80_max_mm"] = float(sp[soft].max())
    s80 = shape[shape.specimen.isin(SOFT)]
    st["t_restored_min_ms"] = float(s80.t_restored_ms.min())
    st["t_restored_max_ms"] = float(s80.t_restored_ms.max())
    st["t_passes_part_min_ms"] = float(s80.t_passes_part_ms.min())
    st["t_passes_part_max_ms"] = float(s80.t_passes_part_ms.max())
    st["window_start_minus_passes_part_min_ms"] = float((s80.t_restored_ms - RW.HALF_MS - s80.t_passes_part_ms).min())
    st["k_min"], st["k_max"] = float(shape.k.min()), float(shape.k.max())
    base = ws["vf_z_w6_at_+0.0mm"]
    for col in [c for c in ws.columns if c.startswith("vf_z_")]:
        dlt = ws[col] - base
        st[f"sens_{col}_mean_diff"] = float(dlt.mean())
        st[f"sens_{col}_max_abs_diff"] = float(dlt.abs().max())
    for lvl in ("-0.5", "+0.5"):
        dt = ws[f"t_restored_at_{lvl}mm"] - ws["t_restored_at_+0.0mm"]
        st[f"t_restored_shift_at_{lvl}mm_mean"] = float(dt.mean())
    (RES / "round5_stats.json").write_text(json.dumps(st, indent=1))
    round5_table()
    print(json.dumps(st, indent=1))
    print(ws.groupby("specimen").mean(numeric_only=True).round(3).T.to_string())


def round5_table() -> str:
    """Every number per specimen in one table (results/round5_table.md)."""
    s = pd.read_csv(RES / "specimen_summary.csv").set_index("specimen")
    e = pd.read_csv(RES / "mass_times_ratio_squared.csv").set_index("specimen")
    ri = pd.read_csv(RES / "ratio_integral_vs_video.csv").set_index("specimen")
    bv = pd.read_csv(RES / "ballistic_video_v0_summary.csv").set_index("specimen")
    sh = pd.read_csv(RES / "shape_per_specimen.csv").set_index("specimen")
    r4 = pd.read_csv(R4 / "specimen_summary.csv").set_index("specimen")

    def pm(m, sd, f="{:.3f}"):
        if not np.isfinite(m):
            return ""
        return f.format(m) + ("" if not np.isfinite(sd) else " ± " + f.format(sd))
    lines = ["| specimen | peak compression (mm) | final window (ms after impact) | initial speed (m/s) "
             "| final speed (m/s) | final vertical (m/s, + up) | ratio final/initial | round 4 ratio | T180 "
             "| mass (g) | m·ratio² (g) | integral, final vertical (m/s) | integral ratio, whole record "
             "| integral ratio, pulse only | ballistic ratio (Δv) | ballistic ratio (video v_i) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for sp in [x for b in ["corny", "drran", "2dran"] for x in ORDER[b]]:
        r = s.loc[sp]
        win = f"{r.post_lo_ms:.1f} to {r.post_hi_ms:.1f}"
        star = " *" if sp in SOFT else ""
        lines.append(
            f"| {sp}{star} | {sh.loc[sp, 'c_peak_mm_median']:.1f} | {win} | {pm(r.v_initial_mean, r.v_initial_sd, '{:.2f}')} | "
            f"{pm(r.v_final_mean, r.v_final_sd)} | {pm(r.v_final_z_mean, r.v_final_z_sd)} | "
            f"{pm(r.ratio_mean, r.ratio_sd)} | {r4.loc[sp, 'ratio_mean']:.3f} | {pm(r.T180_mean, r.T180_sd)} | "
            f"{e.loc[sp, 'mass_g']:.2f} | {pm(e.loc[sp, 'm_ratio2_mean'], e.loc[sp, 'm_ratio2_sd'])} | "
            f"{pm(r.acc_vf_z_mean, r.acc_vf_z_sd)} | {pm(ri.loc[sp, 'int_full_ratio'], ri.loc[sp, 'int_full_ratio_sd'])} | "
            f"{pm(ri.loc[sp, 'int_pulse_ratio'], ri.loc[sp, 'int_pulse_ratio_sd'])} | "
            f"{pm(bv.loc[sp, 'e_dv'], bv.loc[sp, 'e_dv_sd'])} | {pm(bv.loc[sp, 'e_v0'], bv.loc[sp, 'e_v0_sd'])} |")
    md = "\n".join(lines) + "\n"
    (RES / "round5_table.md").write_text(md)
    return md


if __name__ == "__main__":
    main()
