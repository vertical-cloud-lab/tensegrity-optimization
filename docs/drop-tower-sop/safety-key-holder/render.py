"""Shaded render of the key holder with two simplified safety keys in it.
Usage: python render.py <step> <out.jpg>"""
import sys
import numpy as np
import cadquery as cq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

step, out = sys.argv[1], sys.argv[2]
holder = cq.importers.importStep(step)


def key(x, y):
    shank = cq.Workplane("XY").circle(4.76 / 2).extrude(150).translate((x, y, -150))
    ferrule = cq.Workplane("XY").circle(6).workplane(offset=25).circle(11).loft().translate((x, y, 0))
    handle = cq.Workplane("XY").circle(15).extrude(85).translate((x, y, 25)).edges(">Z").fillet(5)
    return shank.union(ferrule).union(handle)


parts = [(holder, (0.80, 0.82, 0.86)), (key(-30, 30), (0.25, 0.25, 0.25)), (key(30, 30), (0.25, 0.25, 0.25))]
light = np.array([0.5, 0.7, 0.6]); light /= np.linalg.norm(light)
fig = plt.figure(figsize=(7, 7), dpi=150)
ax = fig.add_subplot(111, projection="3d")
allv, allp, allc = [], [], []
for shape, rgb in parts:
    verts, tris = shape.val().tessellate(0.2, 0.2)
    V = np.array([[v.x, v.y, v.z] for v in verts])
    T = np.array(tris)
    polys = V[T]
    n = np.cross(polys[:, 1] - polys[:, 0], polys[:, 2] - polys[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    shade = 0.45 + 0.55 * np.clip(np.abs(n @ light), 0, 1)
    cols = np.clip(np.outer(shade, rgb), 0, 1)
    allv.append(V)
    allp.append(polys)
    allc.append(cols)
pc = Poly3DCollection(np.vstack(allp), facecolors=np.vstack(allc), edgecolors="none")
ax.add_collection3d(pc)
V = np.vstack(allv)
mid = (V.max(0) + V.min(0)) / 2
r = (V.max(0) - V.min(0)).max() / 2
ax.set_xlim(mid[0] - r, mid[0] + r); ax.set_ylim(mid[1] - r, mid[1] + r); ax.set_zlim(mid[2] - r, mid[2] + r)
ax.set_box_aspect((1, 1, 1))
ax.view_init(elev=24, azim=58)
ax.set_axis_off()
plt.tight_layout()
fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.05, facecolor="white")
print("wrote", out)
