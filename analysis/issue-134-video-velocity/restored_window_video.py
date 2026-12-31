"""Check video for round 5 of issue #134: every clip that got the new final
window (the four 80-degree designs, corny6 to corny9, 3 filmed drops each).

For each clip it shows the frames from 8 ms before the impact to 15 ms after
the moment the shape is restored, cropped around the specimen and the
carriage, with:
  * red dot: the tracked point of the wired tip (the stored track, the same
    positions the velocities are computed from);
  * cyan square: the tracked point of the carriage;
  * yellow line: where the wired tip would be if the specimen had its rest
    shape, given where the carriage is (rest position of the tip plus the
    carriage's movement, scaled by 1/k). Dot to the right of the line: the
    specimen is compressed; dot on the line: shape restored;
  * a strip below the frame with the compression and the tip's vertical
    velocity against time, the round-4 window (grey, 5 to 25 ms), the round-5
    window (green, 6 ms centred on the restored moment) and a cursor.
The frame at the restored moment is held for 1 s.

A still summary (figure 19) shows each clip at the impact, 15 ms after it
(round-4 window), at the restored moment and 10 ms later.

Usage:
    python restored_window_video.py --videos /tmp/vid
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np
import pandas as pd

import rebound_window as RW
import velocity_analysis as VA
from tracking_check_video import dot, text

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
TRACKS = RES / "tracks"
FIG = HERE / "figures"
FPS_CAPTURE = 959.04
DT_MS = 1000.0 / FPS_CAPTURE
FPS_OUT = 20                   # 48 times slower than real time
HOLD_S = 1.0                   # hold on the restored frame
CROP_W, CROP_H = 768, 432      # full-size px around the specimen
OUT_W, OUT_H = 1280, 720
HEAD, STRIP = 130, 230
T_BEFORE, T_AFTER = 8.0, 15.0  # ms before impact / after the restored moment
GREEN = (122, 175, 27)         # BGR of #1baf7a
GREY = (200, 200, 200)
SOFT = ["corny6", "corny7", "corny8", "corny9"]


def crop_box(meta: dict) -> tuple[int, int]:
    x0 = int(round(meta["x_top_px"])) - 200
    y0 = int(round(meta["tip_rest_px"][1])) - 300
    return int(np.clip(x0, 0, 1920 - CROP_W)), int(np.clip(y0, 0, 1080 - CROP_H))


def strip_img(t_ms, c_mm, vz, t_now, win_old, win_new, t_r, span):
    """Compression (top) and tip velocity (bottom) against time, with the windows."""
    img = np.full((STRIP, OUT_W, 3), 18, np.uint8)
    L, R = 200, OUT_W - 30
    def X(t):
        return int(L + (t - span[0]) / (span[1] - span[0]) * (R - L))
    rows = [("compression (mm)", c_mm, (-6.0, 20.0), 12, 108), ("tip velocity (m/s, +up)", vz, (-1.0, 3.0), 122, 218)]
    for lab, y, (lo, hi), top, bot in rows:
        def Y(v):
            return int(bot - (v - lo) / (hi - lo) * (bot - top))
        cv2.rectangle(img, (X(max(win_old[0], span[0])), top), (X(min(win_old[1], span[1])), bot), (70, 70, 70), -1)
        cv2.rectangle(img, (X(win_new[0]), top), (X(win_new[1]), bot), (60, 110, 20), -1)
        cv2.line(img, (L, Y(0)), (R, Y(0)), (120, 120, 120), 1)
        pts = [(X(t), Y(float(np.clip(v, lo, hi)))) for t, v in zip(t_ms, y) if np.isfinite(v) and span[0] <= t <= span[1]]
        for a, b in zip(pts[:-1], pts[1:]):
            cv2.line(img, a, b, (255, 255, 255), 2, cv2.LINE_AA)
        cv2.putText(img, lab, (8, (top + bot) // 2 + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (220, 220, 220), 1,
                    cv2.LINE_AA)
        cv2.putText(img, f"{hi:g}", (L - 28, top + 12), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (160, 160, 160), 1, cv2.LINE_AA)
        cv2.putText(img, f"{lo:g}", (L - 28, bot), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (160, 160, 160), 1, cv2.LINE_AA)
    cv2.line(img, (X(t_r), 10), (X(t_r), STRIP - 10), GREEN, 1)
    cv2.line(img, (X(t_now), 6), (X(t_now), STRIP - 6), (0, 0, 255), 2)
    for t in range(int(np.ceil(span[0] / 10) * 10), int(span[1]) + 1, 10):
        cv2.putText(img, f"{t} ms", (X(t) - 18, STRIP - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (160, 160, 160), 1,
                    cv2.LINE_AA)
    return img


def render(path: Path, row: pd.Series, shape: pd.Series, kc: int, n: int, ct: pd.DataFrame, trace: dict):
    stem = Path(row["clip"]).stem
    meta = json.loads((TRACKS / f"{stem}_meta.json").read_text())
    tr = pd.read_csv(TRACKS / f"{stem}_track.csv").set_index("frame")
    ca = pd.read_csv(TRACKS / f"{stem}_carriage.csv").set_index("frame")
    cj = json.loads((TRACKS / f"{stem}_carriage.json").read_text())
    t50, t_r, k = float(row.t50_frame), float(shape.t_restored_ms), float(shape.k)
    win_old, win_new = (5.0, 25.0), (float(row.post_lo_ms), float(row.post_hi_ms))
    f0 = int(np.floor(t50 - T_BEFORE / DT_MS))
    f1 = int(np.ceil(t50 + (t_r + T_AFTER) / DT_MS))
    span = (-T_BEFORE, t_r + T_AFTER)
    x0, y0 = crop_box(meta)
    z = OUT_W / CROP_W
    xt0 = cj["tip_rest_px"][0]
    xc0 = cj["carriage_rest_px"][0]
    ty = meta["tip_rest_px"][1]
    tc, cc = ct.t_ms.to_numpy(), ct.c_mm_3frame.to_numpy()
    tv, vz = trace["t_rel_ms"], trace["vz"]
    cap = cv2.VideoCapture(str(path))
    cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
    stills = {}
    for f in range(f0, f1 + 1):
        ok, im = cap.read()
        if not ok:
            break
        t = (f - t50) * DT_MS
        crop = im[y0:y0 + CROP_H, x0:x0 + CROP_W]
        fr = cv2.resize(crop, (OUT_W, OUT_H), interpolation=cv2.INTER_CUBIC)
        x, y = (tr.at[f, "x_px"], tr.at[f, "y_px"]) if f in tr.index else (np.nan, np.nan)
        xc, yc, sc = (ca.at[f, "xc_px"], ca.at[f, "yc_px"], ca.at[f, "ncc_c"]) if f in ca.index else (np.nan,) * 3
        c_now = np.nan
        if np.isfinite(xc) and sc >= 0.6:
            xl = xt0 + (xc - xc0) / k                      # tip position for the rest shape
            X = (xl - x0) * z
            cv2.line(fr, (int(X), int((ty - 60 - y0) * z)), (int(X), int((ty + 60 - y0) * z)), (0, 230, 255), 2,
                     cv2.LINE_AA)
            s = 7
            cv2.rectangle(fr, (int((xc - x0) * z) - s, int((yc - y0) * z) - s),
                          (int((xc - x0) * z) + s, int((yc - y0) * z) + s), (255, 255, 0), 2)
            if np.isfinite(x):
                c_now = ((x - xt0) - (xc - xc0) / k) * row.mm_per_px
        if np.isfinite(x):
            dot(fr, (x - x0) * z, (y - y0) * z, 6)
        out = np.zeros((HEAD + OUT_H + STRIP, OUT_W, 3), np.uint8)
        out[HEAD:HEAD + OUT_H] = fr
        j = int(np.argmin(np.abs(tv - t))) if len(tv) else 0
        v_now = vz[j] if len(tv) and abs(tv[j] - t) < DT_MS else np.nan
        out[HEAD + OUT_H:] = strip_img(tc, cc, vz_on(tc, tv, vz), t, win_old, win_new, t_r, span)
        text(out, f"{kc}/{n}  {row.specimen}  ({row['clip']})", (20, 34), 0.8)
        text(out, f"t - t_impact = {t:+6.1f} ms   compression {c_now:+5.1f} mm" if np.isfinite(c_now) else
             f"t - t_impact = {t:+6.1f} ms", (20, 66), 0.72)
        lab, col = "", GREY
        if win_new[0] <= t <= win_new[1]:
            lab, col = f"in the round 5 final window (shape restored at {t_r:.1f} ms, +-3 ms)", GREEN
        elif win_old[0] <= t <= win_old[1]:
            lab, col = "in the round 4 final window (5 to 25 ms): still compressed", (170, 170, 170)
        if np.isfinite(v_now):
            text(out, f"tip vertical velocity {v_now:+.2f} m/s", (20, 98), 0.65)
        text(out, lab, (20, 124), 0.62, col)
        text(out, "red dot: wired tip   cyan square: carriage", (OUT_W - 470, 30), 0.5, (210, 210, 210), 1)
        text(out, "yellow line: wired tip if the specimen had its rest shape", (OUT_W - 470, 58), 0.5,
             (210, 210, 210), 1)
        text(out, f"played at {FPS_OUT} frames/s ({FPS_CAPTURE / FPS_OUT:.0f}x slower than real time)",
             (OUT_W - 470, 86), 0.5, (210, 210, 210), 1)
        for T in (0.0, 15.0, t_r, t_r + 10.0):
            if abs(t - T) <= DT_MS / 2 + 1e-6 and T not in stills:
                stills[T] = fr.copy()
        yield out, t
    cap.release()
    yield None, stills


def vz_on(tc, tv, vz):
    ok = np.isfinite(vz)
    return np.interp(tc, tv[ok], vz[ok], left=np.nan, right=np.nan) if ok.sum() > 2 else np.full(len(tc), np.nan)


def card(lines):
    img = np.zeros((HEAD + OUT_H + STRIP, OUT_W, 3), np.uint8)
    y = 330
    for i, s in enumerate(lines):
        text(img, s, (70, y), 1.05 if i == 0 else 0.72, (255, 255, 255) if i == 0 else (205, 205, 205), 2)
        y += 62 if i == 0 else 44
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=FIG / "19_restored_window_clips.mp4")
    ap.add_argument("--crf", type=int, default=27)
    args = ap.parse_args()
    vc = pd.read_csv(RES / "video_per_clip.csv")
    r4 = pd.read_csv(RES / "round4_window_5_25ms" / "video_per_clip.csv").set_index("clip")
    shape = pd.read_csv(RES / "shape_per_clip.csv").set_index("clip")
    ct = pd.read_csv(RES / "compression_traces.csv")
    traces = np.load(RES / "_traces.npy", allow_pickle=True).item()["video"]
    sel = vc[vc.specimen.isin(SOFT)].copy()
    sel["o"] = sel.specimen.map(SOFT.index)
    sel = sel.sort_values(["o", "clip"])
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", f"{OUT_W}x{HEAD + OUT_H + STRIP}", "-r", str(FPS_OUT), "-i", "-", "-c:v", "libx264",
           "-preset", "slow", "-crf", str(args.crf), "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           str(args.out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = len(sel)
    rows = []
    for kc, (_, row) in enumerate(sel.iterrows(), 1):
        sh = shape.loc[row["clip"]]
        o = r4.loc[row["clip"]]
        c = card([f"Clip {kc} of {n}: {row.specimen} ({row['clip']})",
                  f"peak compression {sh.c_peak_mm:.1f} mm; shape restored {sh.t_restored_ms:.1f} ms after impact",
                  f"round 4 (5 to 25 ms): final {o.v_final:.2f} m/s, ratio {o.ratio:.3f}",
                  f"round 5 ({row.post_lo_ms:.1f} to {row.post_hi_ms:.1f} ms): final {row.v_final:.2f} m/s, "
                  f"ratio {row.ratio:.3f}"])
        for _ in range(int(2.0 * FPS_OUT)):
            proc.stdin.write(c.tobytes())
        path = args.videos / "corny" / row["clip"]
        held = False
        g = ct[ct["clip"] == row["clip"]]
        for fr, t in render(path, row, sh, kc, n, g, traces[row["clip"]]):
            if fr is None:
                rows.append((row, t))
                break
            proc.stdin.write(fr.tobytes())
            if not held and t >= sh.t_restored_ms - DT_MS / 2:
                hold = fr.copy()
                text(hold, "shape restored", (OUT_W // 2 - 120, HEAD + 60), 1.1, GREEN, 3)
                for _ in range(int(HOLD_S * FPS_OUT)):
                    proc.stdin.write(hold.tobytes())
                held = True
        print(kc, row["clip"], flush=True)
    proc.stdin.close()
    proc.wait()
    # still summary: each clip at the impact, 15 ms, the restored moment, and 10 ms later
    cw, chh = 384, 216
    labels = ["impact (0 ms)", "15 ms: round 4 window", "shape restored", "restored + 10 ms"]
    img = np.full((40 + len(rows) * (chh + 6), 150 + 4 * (cw + 6), 3), 255, np.uint8)
    for j, lab in enumerate(labels):
        cv2.putText(img, lab, (150 + j * (cw + 6) + 8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (20, 20, 20), 2,
                    cv2.LINE_AA)
    for i, (row, stills) in enumerate(rows):
        y = 40 + i * (chh + 6)
        cv2.putText(img, row.specimen, (8, y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (20, 20, 20), 2, cv2.LINE_AA)
        cv2.putText(img, Path(row["clip"]).stem.split("-")[1], (8, y + 120), cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (90, 90, 90), 1, cv2.LINE_AA)
        keys = sorted(stills)
        for j, key in enumerate(keys[:4]):
            im = cv2.resize(stills[key], (cw, chh), interpolation=cv2.INTER_AREA)
            img[y:y + chh, 150 + j * (cw + 6):150 + j * (cw + 6) + cw] = im
    cv2.imwrite(str(FIG / "19_restored_window_frames.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 84])
    print("wrote", args.out, round(args.out.stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
