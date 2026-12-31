"""Renders of the wire protector (with labels on the main features) and an
STL export.

Usage: python render.py <Wire_Protector.step> <output-dir>

Needs CadQuery 2.8, numpy, Pillow and matplotlib. The renderer is a small
z-buffer rasterizer (flat shading, B-rep edges drawn where visible), so it
needs no OpenGL. Coordinates are those of the STEP file, in millimetres.
"""
import os
import sys

import cadquery as cq
import matplotlib
import numpy as np
from PIL import Image

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SS = 2  # supersampling factor


def camera(elev, azim):
    e, a = np.radians(elev), np.radians(azim)
    cam = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right = np.cross([0.0, 0.0, 1.0], cam)
    right /= np.linalg.norm(right)
    up = np.cross(cam, right)
    return cam, right, up


def render(solid, elev, azim, size=1100, color=(0.80, 0.82, 0.86)):
    verts, tris = solid.tessellate(0.03, 0.1)
    V = np.array([[v.x, v.y, v.z] for v in verts])
    T = np.array(tris)
    cam, right, up = camera(elev, azim)
    sx, sy, sd = V @ right, V @ up, V @ cam
    W = size * SS
    span = max(sx.max() - sx.min(), sy.max() - sy.min()) * 1.08
    scale = W / span
    cx, cy = (sx.max() + sx.min()) / 2, (sy.max() + sy.min()) / 2
    px = (sx - cx) * scale + W / 2
    py = W / 2 - (sy - cy) * scale
    zbuf = np.full((W, W), -np.inf)
    img = np.ones((W, W, 3))
    P = V[T]
    n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    n[(n @ cam) < 0] *= -1
    light = cam + 0.55 * up + 0.35 * right
    light /= np.linalg.norm(light)
    shade = 0.40 + 0.60 * np.clip(n @ light, 0, 1)
    fill = np.clip(np.outer(shade, color), 0, 1)
    for i, (a, b, c) in enumerate(T):
        xs = np.array([px[a], px[b], px[c]])
        ys = np.array([py[a], py[b], py[c]])
        x0, x1 = int(max(np.floor(xs.min()), 0)), int(min(np.ceil(xs.max()), W - 1))
        y0, y1 = int(max(np.floor(ys.min()), 0)), int(min(np.ceil(ys.max()), W - 1))
        if x1 < x0 or y1 < y0:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        det = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
        if abs(det) < 1e-12:
            continue
        l0 = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / det
        l1 = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / det
        l2 = 1 - l0 - l1
        inside = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6)
        if not inside.any():
            continue
        d = l0 * sd[a] + l1 * sd[b] + l2 * sd[c]
        sub = zbuf[y0:y1 + 1, x0:x1 + 1]
        upd = inside & (d > sub)
        sub[upd] = d[upd]
        img[y0:y1 + 1, x0:x1 + 1][upd] = fill[i]
    # Visible B-rep edges.
    tol = 0.35  # mm
    for edge in solid.Edges():
        L = edge.Length()
        k = max(int(L / 0.08), 2)
        pts = np.array([edge.positionAt(t).toTuple() for t in np.linspace(0, 1, k)])
        ex = (pts @ right - cx) * scale + W / 2
        ey = W / 2 - (pts @ up - cy) * scale
        ed = pts @ cam
        ix = np.clip(ex.astype(int), 0, W - 1)
        iy = np.clip(ey.astype(int), 0, W - 1)
        vis = ed >= zbuf[iy, ix] - tol
        for dx in (0, 1):
            for dy in (0, 1):
                jx = np.clip(ix[vis] + dx, 0, W - 1)
                jy = np.clip(iy[vis] + dy, 0, W - 1)
                img[jy, jx] = 0.30
    im = Image.fromarray((img * 255).astype(np.uint8)).resize((size, size), Image.LANCZOS)

    def project(p):
        p = np.asarray(p, float)
        return ((p @ right - cx) * scale + W / 2) / SS, (W / 2 - (p @ up - cy) * scale) / SS

    return im, project


def labeled(ax, im, project, labels):
    ax.imshow(im)
    ax.set_axis_off()
    for text, p, (tx, ty) in labels:
        x, y = project(p)
        ax.annotate(text, xy=(x, y), xycoords="data", xytext=(tx, ty), textcoords="axes fraction",
                    fontsize=7, ha="center", va="center",
                    arrowprops=dict(arrowstyle="-", color="0.2", lw=0.6, shrinkA=0, shrinkB=0),
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="0.55", lw=0.4))


def main():
    step, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    part = cq.importers.importStep(step)
    solid = part.val()
    cq.exporters.export(part, os.path.join(outdir, "wire-protector.stl"), tolerance=0.02, angularTolerance=0.1)

    im_a, proj_a = render(solid, 22, -38)
    im_b, proj_b = render(solid, -18, 62)
    im_a.save(os.path.join(outdir, "render.png"))
    labels_a = [
        ("drum", (30.5, 62.0, -60.0), (0.62, 0.20)),
        ("pegs with heads (3)", (30.5, 20.3, -82.6), (0.20, 0.10)),
        ("curved cable guide", (30.5, 54.0, -14.0), (0.36, 0.93)),
        ("curved cable guide", (30.5, 31.5, -20.0), (0.30, 0.68)),
        ("snap-in cable clip", (2.5, 25.4, 5.0), (0.17, 0.80)),
        ("snap-in cable clip", (36.8, 99.0, 5.0), (0.72, 0.93)),
        ("lugs (2),\n6.35 mm holes", (80.0, 89.0, -31.8), (0.88, 0.40)),
        ("flange", (88.9, 130.0, 0.0), (0.90, 0.80)),
    ]
    labels_b = [
        ("two 10.4 mm holes,\n76.2 mm apart", (88.9, 142.2, -5.08), (0.52, 0.97)),
        ("two 10.4 mm holes,\n76.2 mm apart", (12.7, 142.2, -5.08), (0.52, 0.97)),
        ("back of the wall,\nunder the flange", (60.0, 101.6, -60.0), (0.70, 0.18)),
        ("floor", (30.0, 40.0, -101.6), (0.18, 0.14)),
    ]
    # sized for a 6.5 in wide page, so the labels print at 7 pt
    fig, axes = plt.subplots(1, 2, figsize=(6.5, 3.4), dpi=300)
    labeled(axes[0], im_a, proj_a, labels_a)
    labeled(axes[1], im_b, proj_b, labels_b)
    axes[0].set_title("(a) front", loc="left", fontsize=8)
    axes[1].set_title("(b) back and underside", loc="left", fontsize=8)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.01, wspace=0.03)
    fig.savefig(os.path.join(outdir, "render-labeled.png"), dpi=300, facecolor="white")
    print("wrote", outdir)


if __name__ == "__main__":
    main()
