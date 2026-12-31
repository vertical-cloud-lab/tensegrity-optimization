"""Shaded renders of the wire protector, with labels on the main features,
and an STL export.

Usage: python render.py <Wire_Protector.step> <output-dir>

Needs CadQuery 2.8 and matplotlib. Coordinates are the ones in the STEP file
(millimetres): the top flange is at z = -5.08 to 0, the drum is on the inside
face of the wall at x = 0 to 5.08.
"""
import os
import sys

import cadquery as cq
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

step, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
part = cq.importers.importStep(step)
solid = part.val()

cq.exporters.export(part, os.path.join(outdir, "wire-protector.stl"), tolerance=0.02, angularTolerance=0.1)

verts, tris = solid.tessellate(0.02, 0.1)
V = np.array([[v.x, v.y, v.z] for v in verts])
polys = V[np.array(tris)]
normals = np.cross(polys[:, 1] - polys[:, 0], polys[:, 2] - polys[:, 0])
normals /= np.linalg.norm(normals, axis=1, keepdims=True) + 1e-12
mid = (V.max(0) + V.min(0)) / 2
half = (V.max(0) - V.min(0)).max() / 2

# Feature label anchors (points on the part) and text offsets in axes fractions.
LABELS = {
    "a": [
        ("drum (wind the slack here)", (30.5, 50.8, -50.8), (0.80, 0.30)),
        ("pegs with heads (3)", (30.5, 20.3, -82.6), (0.18, 0.12)),
        ("curved cable guides", (30.5, 57.0, -6.0), (0.80, 0.86)),
        ("snap-in cable clip", (2.5, 25.4, 5.0), (0.14, 0.86)),
        ("snap-in cable clip", (36.8, 99.0, 5.0), (0.58, 0.97)),
        ("flange: 2 holes, 10.4 mm, 76.2 mm apart", (88.9, 142.2, 0.0), (0.88, 0.70)),
    ],
    "b": [
        ("lugs with 6.35 mm holes (2)", (75.0, 91.4, -31.8), (0.80, 0.22)),
        ("flange", (50.8, 127.0, 0.0), (0.30, 0.86)),
        ("wall that sits against the edge", (60.0, 99.0, -70.0), (0.25, 0.22)),
    ],
}
VIEWS = {"a": (24, -35), "b": (22, 215)}


def draw(ax, elev, azim, labels):
    e, a = np.radians(elev), np.radians(azim)
    cam = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    light = cam + np.array([0.25, 0.15, 0.6])
    light /= np.linalg.norm(light)
    shade = 0.42 + 0.58 * np.clip(np.abs(normals @ light), 0, 1)
    cols = np.clip(np.outer(shade, (0.80, 0.82, 0.86)), 0, 1)
    ax.add_collection3d(Poly3DCollection(polys, facecolors=cols, edgecolors="none"))
    ax.set_xlim(mid[0] - half, mid[0] + half)
    ax.set_ylim(mid[1] - half, mid[1] + half)
    ax.set_zlim(mid[2] - half, mid[2] + half)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    ax.figure.canvas.draw()
    for text, p, (tx, ty) in labels:
        x2, y2, _ = proj3d.proj_transform(*p, ax.get_proj())
        px, py = ax.transData.transform((x2, y2))
        fx, fy = ax.transAxes.inverted().transform((px, py))
        ax.annotate(text, xy=(fx, fy), xycoords="axes fraction", xytext=(tx, ty), textcoords="axes fraction",
                    fontsize=9, ha="center", va="center",
                    arrowprops=dict(arrowstyle="-", color="0.25", lw=0.8, shrinkA=2, shrinkB=0),
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="0.6", lw=0.5))


fig = plt.figure(figsize=(12, 6), dpi=150)
for k, key in enumerate(("a", "b")):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    draw(ax, *VIEWS[key], LABELS[key])
    ax.set_title(f"({key})", loc="left", fontsize=11)
fig.subplots_adjust(left=0.01, right=0.99, top=0.95, bottom=0.02, wspace=0.02)
fig.savefig(os.path.join(outdir, "render-labeled.png"), dpi=150, facecolor="white")
plt.close(fig)

fig = plt.figure(figsize=(6, 6), dpi=150)
ax = fig.add_subplot(111, projection="3d")
draw(ax, *VIEWS["a"], [])
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
fig.savefig(os.path.join(outdir, "render.png"), dpi=150, facecolor="white", bbox_inches="tight", pad_inches=0.05)
print("wrote", outdir)
