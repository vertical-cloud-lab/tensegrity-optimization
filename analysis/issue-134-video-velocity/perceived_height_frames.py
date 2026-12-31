"""Frames used to measure the perceived height, with the measurement drawn on.

For each of the 27 tracked specimens: the frame the height was marked on (the
reference clip's frame n - 3, specimen at rest on the carriage, as in
track_tip.last_frame), cropped around the specimen. Drawn on it:

- the two levels that were marked by hand (annotations.json): x_top, the
  outer end of the top tips, and x_bottom, the outer edge of the bottom
  joints where they meet the carriage;
- the measured line between them, along the drop direction, with its length
  in pixels (the perceived height);
- the wired tip that was tracked (red dot): since round 4, the tip the small
  white accelerometer cable enters. The tip tracked in rounds 1 to 3 (the
  wrong one) is marked with a grey cross.

The camera is turned a quarter turn, so the drop runs left to right and the
height is a horizontal distance in the frame.

Usage:
    python perceived_height_frames.py --videos /tmp/vid
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

import track_tip as T

HERE = Path(__file__).resolve().parent
ANN = json.loads((HERE / "annotations.json").read_text())
SPECS = json.loads((HERE / "inputs" / "specimens.json").read_text())
BATCHES = ("corny", "drran", "2dran")
OUT = HERE / "figures"
Z = 1.5                                   # crop enlargement


def text(img, s, org, scale=0.6, color=(255, 255, 255), thick=1):
    cv2.putText(img, s, org, cv2.FONT_HERSHEY_SIMPLEX, scale, (0, 0, 0), thick + 3, cv2.LINE_AA)
    cv2.putText(img, s, org, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thick, cv2.LINE_AA)


def arrow_both(img, p, q, color, thick=2):
    cv2.arrowedLine(img, p, q, color, thick, cv2.LINE_AA, tipLength=0.04)
    cv2.arrowedLine(img, q, p, color, thick, cv2.LINE_AA, tipLength=0.04)


def tile(ref: str, videos: Path) -> tuple[np.ndarray, dict]:
    a = ANN[ref]
    spec = ref.rsplit("-", 1)[0]
    batch = next(b for b in BATCHES if spec.startswith(b))
    im, n = T.last_frame(videos / batch / f"{ref}.MP4")
    xt, xb = a["x_top"], a["x_bottom"]
    tx, ty = a["tip"]
    ox, oy = a.get("tip_upper_rounds1_3", a["tip"])   # top of the specimen in the frame
    x0, x1 = max(0, xt - 140), min(1920, xb + 120)
    y0, y1 = max(0, oy - 170), min(1080, max(oy + 290, ty + 150))
    c = cv2.resize(im[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC)
    P = lambda x, y: (int(round((x - x0) * Z)), int(round((y - y0) * Z)))
    h, w = c.shape[:2]
    cyan, yellow, red = (255, 255, 0), (0, 220, 255), (0, 0, 255)
    # the two marked levels, across the whole crop
    cv2.line(c, P(xt, y0), P(xt, y1), cyan, 2, cv2.LINE_AA)
    cv2.line(c, P(xb, y0), P(xb, y1), cyan, 2, cv2.LINE_AA)
    # the measured line, along the drop direction, above the specimen
    ym = oy - 120
    arrow_both(c, P(xt, ym), P(xb, ym), yellow, 2)
    px = xb - xt
    text(c, f"perceived height = {px} px", (P(xt, ym)[0] + 10, P(xt, ym)[1] - 12), 0.65, yellow, 2)
    # the tip tracked in rounds 1 to 3, then the tracked tip
    if (ox, oy) != (tx, ty):
        cv2.drawMarker(c, P(ox, oy), (170, 170, 170), cv2.MARKER_TILTED_CROSS, 16, 2, cv2.LINE_AA)
        text(c, "rounds 1-3", (P(ox, oy)[0] + 12, P(ox, oy)[1] - 10), 0.5, (170, 170, 170), 1)
    cv2.circle(c, P(tx, ty), 6, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(c, P(tx, ty), 4, red, -1, cv2.LINE_AA)
    true_mm = SPECS[spec]["true_height_mm"] if isinstance(SPECS, dict) else None
    text(c, f"{spec}   {ref}.MP4, frame {n - 3} of {n}", (8, 24), 0.62, (255, 255, 255), 1)
    lines = [f"x_top = {xt} px, x_bottom = {xb} px"]
    if true_mm:
        lines.append(f"true height {true_mm:.1f} mm -> {true_mm / px:.4f} mm/px")
    for i, s in enumerate(lines):
        text(c, s, (8, h - 14 - 24 * (len(lines) - 1 - i)), 0.55, (230, 230, 230), 1)
    info = dict(specimen=spec, reference_clip=f"{ref}.MP4", frame=n - 3, n_frames=n,
                x_top_px=xt, x_bottom_px=xb, perceived_height_px=px, tip_px=[tx, ty],
                true_height_mm=true_mm)
    return c, info


def sheet(tiles: list[np.ndarray], cols: int = 3) -> np.ndarray:
    H = max(t.shape[0] for t in tiles); W = max(t.shape[1] for t in tiles)
    rows = []
    for r in range(0, len(tiles), cols):
        row = []
        for t in tiles[r:r + cols]:
            pad = np.zeros((H, W, 3), np.uint8)
            pad[:t.shape[0], :t.shape[1]] = t
            row.append(pad)
        while len(row) < cols:
            row.append(np.zeros((H, W, 3), np.uint8))
        rows.append(np.hstack([np.pad(x, ((4, 4), (4, 4), (0, 0)), constant_values=255) for x in row]))
    return np.vstack(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", type=Path, required=True)
    args = ap.parse_args()
    (OUT / "height_frames").mkdir(parents=True, exist_ok=True)
    infos = []
    for batch in BATCHES:
        refs = sorted((r for r in ANN if r.startswith(batch)), key=lambda r: int(r[len(batch)]))
        tiles = []
        for ref in refs:
            c, info = tile(ref, args.videos)
            cv2.imwrite(str(OUT / "height_frames" / f"{info['specimen']}.jpg"), c, [cv2.IMWRITE_JPEG_QUALITY, 88])
            tiles.append(c); infos.append(info)
        cv2.imwrite(str(OUT / f"10_perceived_height_{batch}.jpg"), sheet(tiles), [cv2.IMWRITE_JPEG_QUALITY, 82])
    (HERE / "results" / "perceived_height_frames.json").write_text(json.dumps(infos, indent=1))
    print(len(infos), "frames")


if __name__ == "__main__":
    main()
