"""Tracking check video for issue #134 (rounds 3 and 4).

Picks 10 of the 27 tracked specimens at random (seed 134), one filmed drop
each, and draws the tracked point of the wired top tip on every frame of the
tracked window. Round 4 keeps the same 10 clips, so the video can be compared
with round 3's, and adds one clip of each 80-degree design the draw left out
(corny6 to corny9), because those are the clips where the tracker has to get
past the middle tip folding over the wired tip. The clips are joined into one
MP4.

The frames are read exactly as run_tracking.py read them (seek to the window
start, then read in order), and the point drawn on each frame is the position
stored in results/tracks/<clip>_track.csv for that frame, i.e. the same
positions the velocities were computed from.

Usage:
    python tracking_check_video.py --videos /tmp/vid [--out figures/09_tracking_check_clips.mp4]

--videos must hold <batch>/<clip>.MP4 (the layout run_tracking.py uses).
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

import velocity_analysis as VA

HERE = Path(__file__).resolve().parent
TRACKS = HERE / "results" / "tracks"
FPS_CAPTURE = 959.04          # frames/s, captureFps in the Sony XML sidecars
FPS_OUT = 30                  # playback rate: 32 times slower than real time
SEED = 134
OUT_W, OUT_H = 1280, 720
SCALE = OUT_W / 1920
BATCHES = ("corny", "drran", "2dran")
PRE_FRAMES = 15               # frames shown before the first tracked frame
INSET_SRC = 120               # full-size px around the tracked point in the zoomed inset
INSET_DST = 360               # inset size on the output frame (3x zoom)
HEAD = 150                    # black text band above the frame


def batch_of(spec: str) -> str:
    return next(b for b in BATCHES if spec.startswith(b))


def pick_clips(per_clip: pd.DataFrame, n: int = 10, seed: int = SEED) -> list[tuple[str, str]]:
    ok = per_clip[per_clip["status"] == "ok"]
    specs = sorted(ok["specimen"].unique(), key=lambda s: (BATCHES.index(batch_of(s)), s))
    rng = np.random.default_rng(seed)
    chosen = rng.choice(specs, size=n, replace=False)
    out = []
    for s in chosen:
        clips = sorted(ok[ok["specimen"] == s]["clip"])
        out.append((str(s), clips[rng.integers(len(clips))]))
    # round 4: one clip of each 80-degree design not already drawn
    rng4 = np.random.default_rng(seed + 4)
    for s in ("corny6", "corny7", "corny8", "corny9"):
        if s in chosen or s not in set(ok["specimen"]):
            continue
        clips = sorted(ok[ok["specimen"] == s]["clip"])
        out.append((s, clips[rng4.integers(len(clips))]))
    return out


def text(img, s, org, scale=0.8, color=(255, 255, 255), thick=2):
    cv2.putText(img, s, org, cv2.FONT_HERSHEY_SIMPLEX, scale, (0, 0, 0), thick + 3, cv2.LINE_AA)
    cv2.putText(img, s, org, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thick, cv2.LINE_AA)


def dot(img, x, y, r, fill=(0, 0, 255), ring=(255, 255, 255)):
    """Filled red dot with a thin white ring, sub-pixel centre."""
    sh = 4
    c = (int(round(x * 2 ** sh)), int(round(y * 2 ** sh)))
    cv2.circle(img, c, int((r + 1.5) * 2 ** sh), ring, -1, cv2.LINE_AA, sh)
    cv2.circle(img, c, int(r * 2 ** sh), fill, -1, cv2.LINE_AA, sh)


def title_card(lines: list[str]) -> np.ndarray:
    img = np.zeros((OUT_H + HEAD, OUT_W, 3), np.uint8)
    y = 340
    for i, s in enumerate(lines):
        text(img, s, (80, y), 1.1 if i == 0 else 0.8, (255, 255, 255) if i == 0 else (200, 200, 200), 2)
        y += 60 if i == 0 else 45
    return img


def render_clip(path: Path, spec: str, clip: str, kc: int, n: int, t50: float, true_mm: float):
    stem = Path(clip).stem
    meta = json.loads((TRACKS / f"{stem}_meta.json").read_text())
    tr = pd.read_csv(TRACKS / f"{stem}_track.csv")
    start = int(meta["window_start"])
    assert int(tr["frame"].iloc[0]) == start
    finite = np.isfinite(tr["x_px"].to_numpy())
    first = int(np.argmax(finite))
    i0 = max(0, first - PRE_FRAMES)

    cap = cv2.VideoCapture(str(path))
    cap.set(cv2.CAP_PROP_POS_FRAMES, start)   # same seek as track_tip.read_frames
    frames = []
    for i in range(len(tr)):
        ok, im = cap.read()
        if not ok:
            break
        if i >= i0:
            frames.append((i, im))
    cap.release()

    # per-frame velocity exactly as velocity_analysis.video_clip computes it,
    # and which samples went into the two averages
    vc = VA.video_clip(TRACKS / f"{stem}_track.csv", meta, {"true_height_mm": true_mm})
    tr_rel = vc["_trace"]["t_rel_ms"]            # sample k: between frames start+k and start+k+1
    vz = vc["_trace"]["vz"]                      # + up, glitches in the final window blanked
    pre = (tr_rel >= -VA.GAP_MS - VA.WIN_MS) & (tr_rel <= -VA.GAP_MS) & np.isfinite(vz)
    med = np.median(vz[pre])
    dropped = np.zeros(len(vz), bool)
    dropped[pre] = np.abs(vz[pre] - med) > 0.25 * abs(med)
    post_all = (tr_rel >= VA.GAP_MS) & (tr_rel <= VA.GAP_MS + VA.WIN_MS)
    dropped |= post_all & ~np.isfinite(vz) & np.isfinite(tr["x_px"].to_numpy()[:-1]) \
        & np.isfinite(tr["x_px"].to_numpy()[1:])

    for i, im in frames:
        f = start + i
        t_ms = (f - t50) / FPS_CAPTURE * 1e3
        x, y = tr["x_px"].iloc[i], tr["y_px"].iloc[i]
        src = str(tr["source"].iloc[i]) if "source" in tr and isinstance(tr["source"].iloc[i], str) else ""
        k = min(i, len(vz) - 1)                  # velocity from this frame to the next
        frame = cv2.resize(im, (OUT_W, OUT_H), interpolation=cv2.INTER_AREA)
        out = np.zeros((OUT_H + HEAD, OUT_W, 3), np.uint8)
        # zoomed inset around the tracked point (or the rest position before the tip arrives)
        cx, cy = (x, y) if np.isfinite(x) else tuple(meta["tip_rest_px"])
        h = INSET_SRC // 2
        x0, y0 = int(round(cx)) - h, int(round(cy)) - h
        pad = cv2.copyMakeBorder(im, h, h, h, h, cv2.BORDER_CONSTANT, value=0)
        crop = pad[y0 + h:y0 + h + INSET_SRC, x0 + h:x0 + h + INSET_SRC]
        z = INSET_DST / INSET_SRC
        inset = cv2.resize(crop, (INSET_DST, INSET_DST), interpolation=cv2.INTER_CUBIC)
        if np.isfinite(x):
            dot(inset, (x - x0) * z, (y - y0) * z, 6)
            dot(frame, x * SCALE, y * SCALE, 4)
        out[HEAD:] = frame
        ix, iy = 20, HEAD + OUT_H - INSET_DST - 20
        out[iy:iy + INSET_DST, ix:ix + INSET_DST] = inset
        cv2.rectangle(out, (ix - 1, iy - 1), (ix + INSET_DST, iy + INSET_DST), (255, 255, 255), 1)
        text(out, f"zoom x{z:.0f} around the tracked point", (ix + 8, iy + 26), 0.6)

        # header
        text(out, f"{kc}/{n}  {spec}  ({clip})", (20, 36), 0.85)
        text(out, f"frame {f}   t - t_impact = {t_ms:+6.1f} ms", (20, 70), 0.75)
        tk = tr_rel[k]
        if np.isfinite(vz[k]):
            text(out, f"vertical velocity to the next frame: {vz[k]:+.2f} m/s (+ up)", (20, 104), 0.7)
        if -VA.GAP_MS - VA.WIN_MS <= tk <= -VA.GAP_MS:
            lab, col = "in the initial-velocity average (-25 to -5 ms)", (80, 220, 255)
        elif VA.GAP_MS <= tk <= VA.GAP_MS + VA.WIN_MS:
            lab, col = "in the final-velocity average (+5 to +25 ms)", (120, 255, 120)
        elif not np.isfinite(x):
            lab, col = "not tracked in this frame", (180, 180, 180)
        else:
            lab, col = "outside the two averaging windows (not used)", (180, 180, 180)
        if dropped[k]:
            lab, col = lab.replace("in the", "dropped from the") + ": glitch", (60, 60, 255)
        if meta.get("joined") and src:
            lab += "  [forward pass]" if src == "fwd" else "  [backward pass]"
        text(out, lab, (20, 136), 0.7, col)
        text(out, f"played at {FPS_OUT} frames/s ({FPS_CAPTURE / FPS_OUT:.0f} times slower than real time)",
             (OUT_W - 560, 34), 0.55, (200, 200, 200), 1)
        text(out, "red dot: tracked point of the wired top tip (white cable)", (OUT_W - 560, 68), 0.55,
             (200, 200, 200), 1)
        text(out, "camera turned a quarter turn: the drop runs left to right", (OUT_W - 560, 102), 0.55,
             (200, 200, 200), 1)
        yield out, t_ms, inset


GRID_TIMES_MS = (-45, -35, -25, -15, -5, 0, 5, 15, 25, 40)


def inset_grid(rows, out: Path, cell: int = 150):
    """One row per clip, one column per time from impact: the zoomed inset
    around the tracked point, as it appears in the video."""
    head_h, lab_w = 34, 150
    W = lab_w + cell * len(GRID_TIMES_MS)
    img = np.full((head_h + cell * len(rows), W, 3), 255, np.uint8)
    for j, T in enumerate(GRID_TIMES_MS):
        x = lab_w + j * cell
        if -VA.GAP_MS - VA.WIN_MS <= T <= -VA.GAP_MS:
            cv2.rectangle(img, (x, 0), (x + cell - 1, head_h - 1), (255, 228, 200), -1)
        elif VA.GAP_MS <= T <= VA.GAP_MS + VA.WIN_MS:
            cv2.rectangle(img, (x, 0), (x + cell - 1, head_h - 1), (210, 245, 210), -1)
        cv2.putText(img, f"{T:+d} ms", (x + 38, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (20, 20, 20), 1, cv2.LINE_AA)
    for i, (spec, clip, best) in enumerate(rows):
        y = head_h + i * cell
        cv2.putText(img, spec, (8, y + 66), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (20, 20, 20), 2, cv2.LINE_AA)
        cv2.putText(img, Path(clip).stem, (8, y + 92), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (80, 80, 80), 1, cv2.LINE_AA)
        for j, T in enumerate(GRID_TIMES_MS):
            x = lab_w + j * cell
            if T in best:
                img[y:y + cell, x:x + cell] = cv2.resize(best[T][1], (cell, cell), interpolation=cv2.INTER_AREA)
            cv2.rectangle(img, (x, y), (x + cell - 1, y + cell - 1), (255, 255, 255), 1)
    cv2.imwrite(str(out), img, [cv2.IMWRITE_JPEG_QUALITY, 85])


def offpath_check(per_clip: pd.DataFrame, tol_px: float = 8.0) -> pd.DataFrame:
    """All 81 clips: frames where the tracked point is more than tol_px
    sideways (frame y) off the tip's path, taken as the median y from 35 to
    5 ms before impact. Before impact the tip moves along the frame x axis, so
    a sideways jump means the tracker is on another feature (it happens while
    the tip crosses the light background at the left of the frame)."""
    rows = []
    dt = 1000.0 / FPS_CAPTURE
    for c in per_clip[per_clip["status"] == "ok"].itertuples():
        stem = Path(c.clip).stem
        tr = pd.read_csv(TRACKS / f"{stem}_track.csv")
        t = (tr["frame"].to_numpy() - c.t50_frame) * dt
        x, y = tr["x_px"].to_numpy(), tr["y_px"].to_numpy()
        ok = np.isfinite(x)
        ref = np.median(y[ok & (t > -35) & (t < -5)])
        off = ok & (np.abs(y - ref) > tol_px)
        early = off & (t < -VA.GAP_MS - VA.WIN_MS)
        inwin = off & (t >= -VA.GAP_MS - VA.WIN_MS) & (t <= -VA.GAP_MS)
        rows.append(dict(specimen=c.specimen, clip=c.clip, first_tracked_ms=round(float(t[ok].min()), 1),
                         n_offpath_before_window=int(early.sum()),
                         last_offpath_before_window_ms=round(float(t[early].max()), 1) if early.any() else np.nan,
                         n_offpath_in_initial_window=int(inwin.sum())))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=HERE / "figures" / "09_tracking_check_clips.mp4")
    ap.add_argument("--crf", type=int, default=28)
    args = ap.parse_args()

    per_clip = pd.read_csv(HERE / "results" / "video_per_clip.csv")
    sel = pick_clips(per_clip)
    offpath_check(per_clip).to_csv(HERE / "results" / "tracking_offpath_per_clip.csv", index=False)
    (HERE / "results" / "tracking_check_video_clips.json").write_text(json.dumps(
        {"seed": SEED, "clips": [{"specimen": s, "clip": c} for s, c in sel],
         "video": args.out.name, "fps_out": FPS_OUT}, indent=1))

    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OUT_W}x{OUT_H + HEAD}", "-r", str(FPS_OUT), "-i", "-",
           "-c:v", "libx264", "-preset", "slow", "-crf", str(args.crf), "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(args.out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = len(sel)
    grid_rows = []
    for k, (spec, clip) in enumerate(sel, 1):
        row = per_clip[(per_clip["specimen"] == spec) & (per_clip["clip"] == clip)].iloc[0]
        card = title_card([f"Clip {k} of {n}: {spec}", f"file {clip} on Box ({batch_of(spec)} folder)",
                           "red dot = tracked point used for the velocity",
                           f"initial {row.v_initial:.2f} m/s, final {row.v_final:.2f} m/s, ratio {row.ratio:.3f}"])
        for _ in range(int(1.5 * FPS_OUT)):
            proc.stdin.write(card.tobytes())
        path = args.videos / batch_of(spec) / clip
        nfr = 0
        best = {}
        for fr, t_ms, inset in render_clip(path, spec, clip, k, n, float(row.t50_frame), float(row.true_height_mm)):
            proc.stdin.write(fr.tobytes())
            nfr += 1
            for T in GRID_TIMES_MS:
                if abs(t_ms - T) < 0.53 and (T not in best or abs(t_ms - T) < best[T][0]):
                    best[T] = (abs(t_ms - T), inset.copy())
        grid_rows.append((spec, clip, best))
        print(f"{k}/{n} {spec} {clip}: {nfr} frames", flush=True)
    proc.stdin.close()
    proc.wait()
    inset_grid(grid_rows, args.out.with_name("09_tracking_check_insets.jpg"))
    print("wrote", args.out, args.out.stat().st_size / 1e6, "MB")


if __name__ == "__main__":
    main()
