"""Round 4 of issue #134 (2026-12-05): put the tracked point on the tip the
small white accelerometer cable enters.

Rounds 1 to 3 tracked the upper of the left-hand (top) tips in the camera
image (annotations.json, key tip_upper_rounds1_3). In every reference frame
the white cable enters the lowest of the left-hand tips instead (the upper-left
tip with the video turned upright). That tip was confirmed by eye on all 27
frames; this script places the point on it the same way in every specimen:

1. Cut the 64 x 64 px patch around the round 1 to 3 point from the reference
   clip's rest frame (frame n - 3), so the patch shows the left end of a top
   tip housing.
2. Match it (normalized cross-correlation) over the region 50 to 320 px below
   that point and within 70 px of it sideways.
3. Of the local maxima with a correlation of at least 0.65 and within 25 px
   sideways of the old point (the left-hand column of tips), take the lowest
   in the frame. That is the same spot on the lowest tip housing.

It writes the result to annotations.json (key tip) and a check montage with the
old point (red dot) and the new one (green ring) on each reference frame,
annotation/round4_white_cable_tips.jpg.

Usage: python pick_wired_tip.py --videos /tmp/vid
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

import track_tip as T

HERE = Path(__file__).resolve().parent
H = 32
NOTE = ("white accelerometer cable enters this tip: the lowest of the left-hand (top) tips in the image, "
        "the upper-left tip with the video upright")


def candidates(g: np.ndarray, tx: int, ty: int) -> list[tuple[float, int, int]]:
    tpl = g[ty - H:ty + H, tx - H:tx + H]
    x0, x1 = tx - 70 - H, tx + 70 + H
    y0, y1 = ty + 50 - H, min(g.shape[0], ty + 320 + H)
    res = cv2.matchTemplate(g[y0:y1, x0:x1], tpl, cv2.TM_CCOEFF_NORMED)
    peaks = np.argwhere((res == cv2.dilate(res, np.ones((31, 31), np.uint8))) & (res > 0.45))
    return sorted([(float(res[r, c]), int(x0 + c + H), int(y0 + r + H)) for r, c in peaks], key=lambda t: t[2])


def crop(im: np.ndarray, a: dict, old, new, S: int = 2) -> np.ndarray:
    x0 = a["x_top"] - 60
    y0 = max(0, old[1] - 100)
    c = cv2.resize(im[y0:y0 + 420, x0:x0 + 320], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
    cv2.circle(c, ((old[0] - x0) * S, (old[1] - y0) * S), 5, (0, 0, 255), -1)
    cv2.circle(c, ((new[0] - x0) * S, (new[1] - y0) * S), 6, (0, 255, 0), 2)
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", type=Path, required=True)
    args = ap.parse_args()
    ann = json.loads((HERE / "annotations.json").read_text())
    tiles = {}
    for clip, a in ann.items():
        batch = next(b for b in ("corny", "drran", "2dran") if clip.startswith(b))
        im, _ = T.last_frame(args.videos / batch / f"{clip}.MP4")
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
        tx, ty = a.get("tip_upper_rounds1_3", a["tip"])
        ok = [c for c in candidates(g, tx, ty) if c[0] >= 0.65 and abs(c[1] - tx) <= 25]
        s, x, y = max(ok, key=lambda c: c[2])
        a.update(tip=[x, y], note=NOTE, tip_upper_rounds1_3=[tx, ty])
        tiles[clip] = cv2.resize(crop(im, a, (tx, ty), (x, y)), (320, 420), interpolation=cv2.INTER_AREA)
        cv2.putText(tiles[clip], clip, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
        print(clip, (tx, ty), "->", (x, y), f"ncc {s:.2f}")
    (HERE / "annotations.json").write_text(json.dumps(ann, indent=1))
    order = ([c for c in ann if c.startswith("corny")] + sorted(c for c in ann if c.startswith("drran"))
             + sorted(c for c in ann if c.startswith("2dran")))
    rows = [np.hstack([tiles[c] for c in order[i:i + 9]]) for i in range(0, len(order), 9)]
    cv2.imwrite(str(HERE / "annotation" / "round4_white_cable_tips.jpg"), np.vstack(rows),
                [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    main()
