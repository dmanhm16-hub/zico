# -*- coding: utf-8 -*-
"""Render khung hình 3D (Blender bpy, Cycles CPU) theo timeline của audio.py.

    python3 render.py                       # toàn bộ -> out/frames/f_00000.png ...
    python3 render.py --shots 0,5 --mid     # thử: 1 khung giữa mỗi shot -> out/preview/
    python3 render.py --start 0 --end 400   # một đoạn khung (chạy song song / tiếp tục)

Khung đã có sẽ được bỏ qua (chạy lại để render tiếp).
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import bpy  # noqa: E402

import lib3d as L  # noqa: E402

FPS = 30          # video mẫu 30 fps
W, H = 576, 1024


def face_boxes(stage):
    """Khung mặt (pixel trên 1080x1920) của các nhân vật đang hiện — để compose đặt phụ đề không che mặt."""
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    sc = bpy.context.scene
    bpy.context.view_layer.update()
    out = []
    for actor, off, r in ((stage.mao, 0.24, 0.31), (stage.ong, 0.27, 0.31), (stage.ba, 0.27, 0.31)):
        if actor.coll.hide_render:
            continue
        m = actor.head.matrix_world
        c = m @ Vector((0, 0, off))
        k = m.to_scale()[0]
        pts = [c + Vector(v) * r * k for v in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1),
                                                (0, 1, 0), (0, -1, 0))]
        uv = [world_to_camera_view(sc, sc.camera, p) for p in pts]
        if uv[0].z <= 0:
            continue
        xs = [p.x * 1080 for p in uv]
        ys = [(1 - p.y) * 1920 for p in uv]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        if x1 < 0 or x0 > 1080 or y1 < 0 or y0 > 1920:
            continue
        out.append([round(x0), round(y0), round(x1), round(y1)])
    return out


def build():
    L.reset()
    import sets
    if not os.path.exists(os.path.join(HERE, "assets", "cal_20.png")):
        sets.make_calendar_images()
    from shots3d import SHOTS3D, Stage
    stage = Stage()
    return stage, SHOTS3D


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="")
    ap.add_argument("--mid", action="store_true")
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=10 ** 9)
    ap.add_argument("--samples", type=int, default=20)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    tl = json.load(open(os.path.join(HERE, "out", "timeline.json")))
    stage, shots = build()
    L.render_settings(int(W * a.scale) // 2 * 2, int(H * a.scale) // 2 * 2, a.samples)
    sc = bpy.context.scene
    print("look:", sc.view_settings.view_transform, sc.view_settings.look, flush=True)
    sel = [int(x) for x in a.shots.split(",") if x != ""] or list(range(len(shots)))
    jobs = []   # (frame, shot, t)
    if a.mid:
        for i in sel:
            s = tl["shots"][i]
            jobs.append((i, i, (s["t1"] - s["t0"]) * 0.6))
        outdir = a.out or os.path.join(HERE, "out", "preview")
    else:
        nfr = int(round(tl["total"] * FPS))
        for f in range(max(0, a.start), min(nfr, a.end)):
            T = f / FPS
            for s in tl["shots"]:
                if s["t0"] <= T < s["t1"] or s is tl["shots"][-1]:
                    break
            if s["i"] in sel:
                jobs.append((f, s["i"], T - s["t0"]))
        outdir = a.out or os.path.join(HERE, "out", "frames")
    os.makedirs(outdir, exist_ok=True)
    fdir = os.path.join(HERE, "out", "faces")
    os.makedirs(fdir, exist_ok=True)
    cur = None
    t_start = time.time()
    done = 0
    for f, i, t in jobs:
        path = os.path.join(outdir, (f"shot_{f:02d}.png" if a.mid else f"f_{f:05d}.png"))
        fpath = os.path.join(fdir, f"f_{f:05d}.json")
        if os.path.exists(path) and (a.mid or os.path.exists(fpath)):
            continue
        s = tl["shots"][i]
        spec = shots[i]
        if cur != i:
            stage.setup(spec)
            cur = i
        d = s["t1"] - s["t0"]
        v0 = s["voice_t0"] - s["t0"]
        v1 = v0 + s["voice_d"]

        def sp(tt, v0=v0, v1=v1):
            return 1.0 if v0 + 0.02 <= tt <= v1 - 0.05 else 0.0
        spec["fn"](stage, t, d, sp)
        if not a.mid:
            with open(fpath, "w") as fh:
                json.dump(face_boxes(stage), fh)
            if os.path.exists(path):
                continue
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        done += 1
        el = time.time() - t_start
        print(f"frame {f} shot {i} t={t:.2f} | {el / done:.1f}s/khung | còn ~{(len(jobs) - done) * el / done / 60:.0f} phút",
              flush=True)


if __name__ == "__main__":
    main()
