"""Track the carriage in every clip, over the same frames as the tip track
(round 5 of issue #134).

The specimen's bottom joints sit on the carriage, and the carriage moves as one
rigid body, so the distance from the carriage to the tracked tip along the drop
direction is the height of the specimen at the wired tip. Comparing it with the
same distance in the clip's last frame (specimen at rest) gives how much the
specimen is compressed in every frame.

The template is a patch of the carriage in the clip's last frame. Four places
are tried (CANDIDATES): just past the bottom joints, level with the top tips
(the carriage plate, its edge and part of the block behind it, with the label);
the same patch cut down to stay inside the frame; and two patches on the plate
below and above the specimen in the image. A patch is only used if its right
edge is at least 100 px from the right edge of the frame at rest, because the
carriage moves up to about 80 px further right (down in the world) during the
impact, and a patch that leaves the frame gets stuck at the edge. On some drran
clips the carriage sits at the right edge of the frame, so the first patch is
not usable there. Each usable patch is followed backward in time from the end
of the tip track's frames, as the tip is, with NCC template matching and a
sub-pixel peak fit (track_tip.match). The patch with the highest median NCC
from 5 ms before to 60 ms after the impact is kept.

Output: results/tracks/<clip>_carriage.csv (frame, xc_px, yc_px, ncc_c) and
<clip>_carriage.json (the template centre in the last frame, which is the
carriage's rest position).

Usage:
    python track_carriage.py --videos /tmp/vid [--jobs 4] [specimen ...]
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
from run_tracking import ANN, OUT, clips_for

EDGE = 1920 - 100        # a patch must end left of this at rest
CANDIDATES = {           # (x0, x1) from x_bottom, (y0, y1) from the wired tip's y
    "plate_label": ((15, 215), (-150, 50)),
    "plate_label_cut": ((15, None), (-150, 50)),
    "plate_below": ((-30, 110), (130, 330)),
    "plate_above": ((-30, 110), (-330, -130)),
}


def candidate_boxes(meta: dict) -> dict:
    xb = int(round(meta["x_bottom_px"]))
    ty = int(round(meta["tip_rest_px"][1]))
    out = {}
    for name, ((a, b), (c, d)) in CANDIDATES.items():
        x0 = xb + a
        x1 = EDGE if b is None else xb + b
        if b is None and xb + 215 <= EDGE:
            continue                                  # the full patch fits; no need to cut it
        y0, y1 = max(0, ty + c), min(1080, ty + d)
        if x1 > EDGE or x1 - x0 < 100 or y1 - y0 < 120:
            continue
        out[name] = (x0, y0, x1, y1)
    return out


def track_carriage(frames: np.ndarray, rest_g: np.ndarray, box) -> tuple:
    x0, y0, x1, y1 = box
    tpl = rest_g[y0:y1, x0:x1].copy()
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    n = len(frames)
    x = np.full(n, np.nan); y = np.full(n, np.nan); sc = np.full(n, np.nan)
    pos, s = T.match(frames[-1], tpl, (cx, cy), rx=80, ry=20)
    if pos is None:
        return x, y, sc, (cx, cy)
    x[-1], y[-1], sc[-1] = pos[0], pos[1], s
    v = 0.0
    for i in range(n - 2, -1, -1):
        px = x[i + 1] - v
        pos, s = T.match(frames[i], tpl, (px, y[i + 1]), rx=int(10 + 0.5 * abs(v)), ry=8)
        if pos is None:
            break
        x[i], y[i], sc[i] = pos[0], pos[1], s
        j = min(i + 3, n - 1)
        v = (x[j] - x[i]) / (j - i)
    return x, y, sc, (cx, cy)


def process(job):
    spec, clip = job
    meta = json.loads((OUT / f"{clip.stem}_meta.json").read_text())
    tr = pd.read_csv(OUT / f"{clip.stem}_track.csv")
    rest, n = T.last_frame(clip)
    rest_g = cv2.cvtColor(rest, cv2.COLOR_BGR2GRAY)
    start = int(tr.frame.iloc[0])
    frames, start = T.read_frames(clip, start, len(tr))
    # frames from 5 ms before to 60 ms after the impact, located from the tip
    # track: the first frame within 15 px of the tip's final position
    xt = tr.x_px.to_numpy()
    xr = np.nanmedian(xt[-30:])
    near = np.flatnonzero(np.isfinite(xt) & (xt > xr - 15))
    i0 = int(near[0]) if len(near) else len(xt) // 2
    sel = slice(max(0, i0 - 5), min(len(frames), i0 + 58))
    res = {}
    for name, box in candidate_boxes(meta).items():
        xc, yc, sc, c = track_carriage(frames, rest_g, box)
        res[name] = (float(np.nanmedian(sc[sel])) if np.isfinite(sc[sel]).any() else -1.0,
                     xc, yc, sc, c, box)
    best = max(res, key=lambda k: res[k][0])
    score, xc, yc, sc, (cx, cy), box = res[best]
    df = pd.DataFrame({"frame": np.arange(start, start + len(frames)), "xc_px": xc, "yc_px": yc,
                       "ncc_c": sc})
    for name, r in res.items():                       # every candidate, for checking
        df[f"xc_{name}"] = r[1]
        df[f"ncc_{name}"] = r[3]
    df.to_csv(OUT / f"{clip.stem}_carriage.csv", index=False, float_format="%.3f")
    info = dict(clip=clip.name, patch=best, template_box=list(box), carriage_rest_px=[cx, cy],
                tip_rest_px=meta["tip_rest_px"], n_tracked=int(np.isfinite(xc).sum()),
                ncc_median_impact=round(score, 3),
                candidates={k: dict(box=list(r[5]), ncc_median_impact=round(r[0], 3),
                                    rest_px=list(r[4])) for k, r in res.items()})
    (OUT / f"{clip.stem}_carriage.json").write_text(json.dumps(info, indent=1))
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("specimens", nargs="*")
    args = ap.parse_args()
    specs = args.specimens or sorted({k.rsplit("-", 1)[0] for k in ANN})
    jobs = [(s, c) for s in specs for c in clips_for(s, args.videos)]
    with ProcessPoolExecutor(args.jobs) as ex:
        for m in ex.map(process, jobs):
            print(m["clip"], m["patch"], m["ncc_median_impact"],
                  {k: v["ncc_median_impact"] for k, v in m["candidates"].items()}, flush=True)


if __name__ == "__main__":
    main()
