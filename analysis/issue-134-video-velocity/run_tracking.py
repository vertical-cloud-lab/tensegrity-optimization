"""Track the wired top tip in every clip of the specimens listed in
annotations.json, and write one CSV of frame-by-frame positions per clip.

annotations.json holds, for one reference clip per specimen, the position of
the wired tip (the top tip the small white accelerometer cable enters) in that
clip's last frame (specimen at rest on the carriage), plus the left-most extent
of the top tips (x_top) and the right-most extent of the bottom joints
(x_bottom), all in full-size pixels. Rounds 1 to 3 tracked a different tip
(the upper one in the image, chosen by following a dark background cable);
it is kept as tip_upper_rounds1_3 and still sets the region used for the
camera shift, so the shifts are the same as in those rounds. The other clips of the same
specimen are matched to the reference by NCC on the specimen region of their
own last frame, which gives the camera shift between clips.

Usage:
    python run_tracking.py --videos /tmp/vid [--jobs 4] [specimen ...]
"""
from __future__ import annotations

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import pandas as pd

import track_tip as T

HERE = Path(__file__).resolve().parent
OUT = HERE / "results" / "tracks"
ANN = json.loads((HERE / "annotations.json").read_text())


def clips_for(spec: str, videos: Path) -> list[Path]:
    batch = next(b for b in ("corny", "drran", "2dran", "dran3", "1sne") if spec.startswith(b))
    return sorted(p for p in (videos / batch).glob(f"{spec}-*.MP4"))


def reference_clip(spec: str) -> str:
    return next(k for k in ANN if k.rsplit("-", 1)[0] == spec)


def camera_shift(ref_img: np.ndarray, img: np.ndarray, a: dict) -> tuple[float, float, float]:
    """Shift of the specimen region between two rest frames (NCC)."""
    ty = a.get("tip_upper_rounds1_3", a["tip"])[1]
    x0 = max(0, a["x_top"] - 40); x1 = min(1920, a["x_bottom"] + 20)
    y0 = max(0, ty - 110); y1 = min(1080, ty + 230)
    tpl = ref_img[y0:y1, x0:x1]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    pos, s = T.match(img, tpl, (cx, cy), rx=200, ry=150)
    if pos is None:
        return 0.0, 0.0, -1.0
    return pos[0] - cx, pos[1] - cy, s


AGREE_PX = 3.0   # the two passes are on the same housing when closer than this


def stitch(frames, rest_g, tip, xb, yb, sb):
    """Join the backward pass (from the rest frame) with a forward pass (from
    free fall, 32 frames before the tip first comes within 15 px of its final
    position).

    Where the backward pass is on the wired tip in free fall (it agrees with
    the forward pass there; every 40-degree design), the track is the backward
    pass, as in rounds 1 to 3. Where it is not (the 80-degree designs, on
    which the middle top tip folds down over the wired tip after impact and
    the backward pass ends up on it), the track is the forward pass up to the
    first frame after which the passes agree, and the backward pass from there
    on. Frames before the forward pass starts are then left out."""
    xr = np.nanmedian(xb[-30:])
    near = np.flatnonzero(np.isfinite(xb) & (xb > xr - 15))
    first = int(np.argmax(np.isfinite(xb)))
    ki = int(near[0]) if len(near) else len(xb) - 1
    k0 = max(first + 2, ki - 32)
    nan = np.full(len(xb), np.nan)
    xf, yf, sf = nan, nan, nan
    for kk in range(k0, min(k0 + 13, len(xb)), 3):     # start a few frames later if the first try fails
        if np.isfinite(xb[kk]):
            xf, yf, sf = T.track_forward(frames, rest_g, tip, kk, float(xb[kk]))
            if np.isfinite(xf).any():
                k0 = kk
                break
    d = np.hypot(xb - xf, yb - yf)
    x, y, sc = xb.copy(), yb.copy(), sb.copy()
    src = np.where(np.isfinite(xb), "bwd", "")
    # the forward pass needs a frame or two to pick up the tip's speed, so the
    # passes are compared over its first 10 frames (in free fall, before the
    # initial window)
    d10 = d[k0:k0 + 10]
    d10 = float(np.median(d10[np.isfinite(d10)])) if np.isfinite(d10).any() else np.nan
    info = dict(fwd_start_frame_idx=int(k0), near_rest_frame_idx=int(ki),
                bwd_fwd_px_median_first10=None if not np.isfinite(d10) else round(d10, 1))
    if not np.isfinite(xf).any():
        info.update(joined=False, forward_pass_failed=True)
    elif np.isfinite(d10) and d10 < AGREE_PX:
        info["joined"] = False
    else:
        agree = np.flatnonzero((np.arange(len(d)) > k0) & (d < AGREE_PX))
        j = int(agree[0]) if len(agree) else int(np.flatnonzero(np.isfinite(xf))[-1]) + 1
        x[:k0] = np.nan; y[:k0] = np.nan; sc[:k0] = np.nan; src[:k0] = ""
        x[k0:j], y[k0:j], sc[k0:j] = xf[k0:j], yf[k0:j], sf[k0:j]
        src[k0:j] = np.where(np.isfinite(xf[k0:j]), "fwd", "")
        info.update(joined=True, join_frame_idx=j, passes_agree_after_join=bool(len(agree) > 0))
    # how far apart the passes are, frame by frame, is kept for the check figures
    info.update(xf=xf, yf=yf)
    return x, y, sc, src, info


def process(job):
    spec, clip, videos = job
    ref_name = reference_clip(spec)
    a = ANN[ref_name]
    rest, n = T.last_frame(clip)
    rest_g = cv2.cvtColor(rest, cv2.COLOR_BGR2GRAY)
    if clip.stem == ref_name:
        dx = dy = 0.0; s_shift = 1.0
    else:
        ref_clip = next(p for p in clips_for(spec, videos) if p.stem == ref_name)
        ref_img = cv2.cvtColor(T.last_frame(ref_clip)[0], cv2.COLOR_BGR2GRAY)
        dx, dy, s_shift = camera_shift(ref_img, rest_g, a)
    tip = (a["tip"][0] + dx, a["tip"][1] + dy)
    kf, kidx = T.keyframe_scan(clip)
    k = T.find_impact_keyframe(kf, kidx, tip)
    frames, start = T.read_frames(clip, k - 170, 260)
    xb, yb, sb = T.track(frames, rest_g, tip)
    x, y, sc, src, st = stitch(frames, rest_g, tip, xb, yb, sb)
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame({"frame": np.arange(start, start + len(frames)), "x_px": x, "y_px": y, "ncc": sc,
                       "source": src, "x_bwd": xb, "y_bwd": yb, "x_fwd": st.pop("xf"), "y_fwd": st.pop("yf")})
    df.to_csv(OUT / f"{clip.stem}_track.csv", index=False, float_format="%.3f")
    meta = dict(specimen=spec, clip=clip.name, reference_clip=ref_name, n_frames=n,
                shift_px=[round(dx, 2), round(dy, 2)], shift_ncc=round(s_shift, 3),
                tip_rest_px=[round(tip[0], 1), round(tip[1], 1)],
                x_top_px=round(a["x_top"] + dx, 1), x_bottom_px=round(a["x_bottom"] + dx, 1),
                impact_keyframe=int(k), window_start=int(start), n_tracked=int(np.isfinite(x).sum()),
                **st)
    (OUT / f"{clip.stem}_meta.json").write_text(json.dumps(meta, indent=1))
    return meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("specimens", nargs="*")
    args = ap.parse_args()
    specs = args.specimens or sorted({k.rsplit("-", 1)[0] for k in ANN})
    jobs = [(s, c, args.videos) for s in specs for c in clips_for(s, args.videos)]
    with ProcessPoolExecutor(args.jobs) as ex:
        for m in ex.map(process, jobs):
            print(m["clip"], "shift", m["shift_px"], m["shift_ncc"], "tracked", m["n_tracked"], flush=True)


if __name__ == "__main__":
    main()
