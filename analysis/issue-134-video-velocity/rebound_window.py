"""Round 5 of issue #134: how far each specimen is compressed after impact,
and, for the ones that deform significantly, the moment the shape is restored.

Justin noted that the final window (5 to 25 ms after impact) catches many
specimens while they are still compressed and rebounding. For the specimens
that deform significantly, the final velocity is instead taken over a short
window centred on the moment the specimen is back to its original shape.

Compression at the wired tip, per frame:
  c = [(x_tip - x_tip_rest) - (x_carr - x_carr_rest) / k] * mm_per_px
  * x_tip: the tracked tip (results/tracks/<clip>_track.csv); x_carr: the
    carriage (track_carriage.py). The camera is turned, so +x is down in the
    world. Rest positions are from the clip's last frame (specimen at rest).
  * k: how many more pixels the carriage patch moves than the tip for the same
    movement. The carriage face is nearer the camera than the tip, so k is
    1.03 to 1.20. It is fitted per clip over free fall (25 to 4 ms before
    impact), where the specimen cannot deform:
    x_carr - x_carr_rest = k (x_tip - x_tip_rest) + b.
  * c > 0: the tip is closer to the carriage than at rest (compressed).
  "Original shape" is the specimen at rest (c = 0), which is also where the
  perceived height was measured.

Significant deformation: compressed by more than PEAK_MM = 3 mm (about 3.5 %
of the height) at the peak, within 45 ms of impact, on the specimen's median
clip. The 23 40-degree designs peak at 2.2 mm or less; the four 80-degree designs
at 5.6 mm or more.

Restored moment t_r, per clip of those specimens: the end of the compressed
phase is the last time within 45 ms of impact where the compression (3-frame
mean) is above ENDC_MM = 1.5 mm; t_r is the first time after it where the
compression is back to zero, interpolated between frames.

New final window: t_r - HALF_MS to t_r + HALF_MS (6 ms, about 6 frames).
velocity_analysis.py reads the windows from results/final_windows.csv.

Usage: python rebound_window.py
Writes results/shape_per_clip.csv, results/shape_per_specimen.csv,
results/final_windows.csv, results/compression_traces.csv.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
TRACKS = RES / "tracks"
DT_MS = 1000.0 / 959.04
PEAK_MM = 3.0
ENDC_MM = 1.5
HALF_MS = 3.0
FF_FIT = (-25.0, -4.0)
OLD_WIN = (5.0, 25.0)


def compression(stem: str, t50_frame: float, mm_per_px: float):
    tr = pd.read_csv(TRACKS / f"{stem}_track.csv")
    ca = pd.read_csv(TRACKS / f"{stem}_carriage.csv")
    cj = json.loads((TRACKS / f"{stem}_carriage.json").read_text())
    t = (tr.frame.to_numpy() - t50_frame) * DT_MS
    xt = tr.x_px.to_numpy()
    xc = ca.xc_px.to_numpy().copy()
    xc[ca.ncc_c.to_numpy() < 0.6] = np.nan
    xt0, xc0 = cj["tip_rest_px"][0], cj["carriage_rest_px"][0]
    m = (t >= FF_FIT[0]) & (t <= FF_FIT[1]) & np.isfinite(xt) & np.isfinite(xc)
    k, b = np.polyfit(xt[m] - xt0, xc[m] - xc0, 1)
    resid = (xc[m] - xc0) - (k * (xt[m] - xt0) + b)
    c = ((xt - xt0) - (xc - xc0) / k) * mm_per_px
    cs = pd.Series(c).rolling(3, center=True, min_periods=2).mean().to_numpy()
    # separation of the two passes after the overlap (80-degree designs): the
    # first frame after the join where they are more than 3 px apart
    t_sep = np.nan
    if tr.source.eq("fwd").any():
        d = np.hypot(tr.x_bwd - tr.x_fwd, tr.y_bwd - tr.y_fwd).to_numpy()
        j = int(np.flatnonzero(tr.source.eq("fwd").to_numpy())[-1]) + 1
        after = np.flatnonzero((np.arange(len(d)) >= j) & (d > 3.0))
        if len(after):
            t_sep = float(t[after[0]])
    info = dict(k=float(k), k_fit_rms_px=float(np.sqrt(np.mean(resid ** 2))), n_ff=int(m.sum()),
                carriage_patch=cj.get("patch", "plate_label"), t_passes_part_ms=t_sep)
    return t, c, cs, info


def restored_time(t, cs):
    post = (t > 0) & (t <= 45) & np.isfinite(cs)
    above = np.flatnonzero(post & (cs > ENDC_MM))
    if not len(above):
        return np.nan
    i0 = int(above[-1])
    for i in range(i0 + 1, len(t)):
        if np.isfinite(cs[i]) and cs[i] <= 0:
            j = i - 1
            while j > i0 and not np.isfinite(cs[j]):
                j -= 1
            return float(t[j] + (t[i] - t[j]) * cs[j] / (cs[j] - cs[i]))
    return np.nan


def main():
    vc = pd.read_csv(RES / "video_per_clip.csv")
    rows, traces = [], []
    for _, r in vc.iterrows():
        stem = r["clip"].replace(".MP4", "")
        t, c, cs, info = compression(stem, r.t50_frame, r.mm_per_px)
        post = (t > 0) & (t <= 45) & np.isfinite(cs)
        ip = int(np.flatnonzero(post)[np.argmax(cs[post])])
        ff = (t >= FF_FIT[0]) & (t <= FF_FIT[1])
        ow = (t >= OLD_WIN[0]) & (t <= OLD_WIN[1])
        rows.append(dict(specimen=r.specimen, clip=r["clip"], true_height_mm=r.true_height_mm, **info,
                         c_freefall_mm=float(np.nanmean(c[ff])),
                         c_peak_mm=float(cs[ip]), t_peak_ms=float(t[ip]),
                         c_peak_pct=float(100 * cs[ip] / r.true_height_mm),
                         c_mean_old_window_mm=float(np.nanmean(c[ow])),
                         c_min_after_mm=float(np.nanmin(np.where(post, cs, np.nan))),
                         t_restored_ms=restored_time(t, cs)))
        keep = (t >= -30) & (t <= 100)
        traces.append(pd.DataFrame(dict(clip=r["clip"], t_ms=t[keep], c_mm=c[keep], c_mm_3frame=cs[keep])))
    clips = pd.DataFrame(rows)
    spec = clips.groupby("specimen").agg(
        c_peak_mm_median=("c_peak_mm", "median"), c_peak_mm_max=("c_peak_mm", "max"),
        c_peak_pct_median=("c_peak_pct", "median"),
        c_mean_old_window_mm=("c_mean_old_window_mm", "mean"),
        t_restored_ms_mean=("t_restored_ms", "mean"), t_restored_ms_sd=("t_restored_ms", "std"),
        k_mean=("k", "mean")).reset_index()
    spec["significant_deformation"] = spec.c_peak_mm_median > PEAK_MM
    sig = set(spec.specimen[spec.significant_deformation])
    clips["significant_deformation"] = clips.specimen.isin(sig)
    win = []
    for _, r in clips.iterrows():
        if r.significant_deformation and np.isfinite(r.t_restored_ms):
            win.append(dict(clip=r["clip"], specimen=r.specimen, rule="restored",
                            t_restored_ms=r.t_restored_ms,
                            post_lo_ms=r.t_restored_ms - HALF_MS, post_hi_ms=r.t_restored_ms + HALF_MS))
        else:
            win.append(dict(clip=r["clip"], specimen=r.specimen, rule="5 to 25 ms",
                            t_restored_ms=np.nan, post_lo_ms=OLD_WIN[0], post_hi_ms=OLD_WIN[1]))
    win = pd.DataFrame(win)
    clips.to_csv(RES / "shape_per_clip.csv", index=False, float_format="%.3f")
    spec.to_csv(RES / "shape_per_specimen.csv", index=False, float_format="%.3f")
    win.to_csv(RES / "final_windows.csv", index=False, float_format="%.3f")
    pd.concat(traces).to_csv(RES / "compression_traces.csv", index=False, float_format="%.3f")
    pd.set_option("display.width", 220)
    print(clips[clips.significant_deformation].round(2).to_string())
    print(spec.round(2).to_string())


if __name__ == "__main__":
    main()
