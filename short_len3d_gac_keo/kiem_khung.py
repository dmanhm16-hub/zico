"""Kiểm tra bố cục: nhân vật có bị cắt ở mép khung không (chiếu đầu/thân/chân lên camera), không render.
Với shot bị cắt, thử thu nhỏ tiêu cự (0,95 ... 0,75) đến khi hết cắt -> ghi out/framing.json {shot: hệ số}.
    python3 kiem_khung.py            # toàn bộ
    python3 kiem_khung.py 18,23      # vài shot
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy  # noqa
from mathutils import Vector  # noqa
from bpy_extras.object_utils import world_to_camera_view  # noqa
import render  # noqa
import actors  # noqa


def actor_pts(a):
    bpy.context.view_layer.update()
    h = a.head.matrix_world
    k = h.to_scale()[0]
    c = h @ Vector((0, 0, 0.25))
    pts = {"đầu": [c + Vector(v) * 0.3 * k for v in ((1, 0, 0), (-1, 0, 0), (0, 0, 1))],
           "thân": [a.body.matrix_world @ Vector((0, 0, 0))],
           "chân": [a.root.matrix_world @ Vector((0, 0, 0.02))]}
    return pts


def main():
    tl = json.load(open(os.path.join(HERE, "out", "timeline.json")))
    stage, shots = render.build()
    render.L.render_settings(576, 1024, 1)
    sc = bpy.context.scene
    sel = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else range(len(shots))
    res = {}
    for i in sel:
        s = tl["shots"][i]
        d = s["t1"] - s["t0"]
        spec = shots[i]
        stage.setup(spec)
        best = None
        for lk in (1.0, 0.95, 0.9, 0.85, 0.8, 0.75):
            actors.FX.update(t=0.0, emph=0.0, shake=0.0, lens_k=lk)
            bad = check(stage, spec, d, sc)
            if lk == 1.0:
                first = bad
            if not bad:
                best = lk
                break
        if first:
            print(i, spec["fn"].__name__, {f"{n}/{p}": v[:4] for (n, p), v in first.items()},
                  "-> hệ số", best if best else "0.75 (vẫn sát mép)", flush=True)
            res[i] = best or 0.75
    with open(os.path.join(HERE, "out", "framing.json"), "w") as f:
        json.dump(res, f, indent=1)


def check(stage, spec, d, sc):
    bad = {}
    for k in range(10):
        t = d * (0.02 + 0.96 * k / 9)
        actors.FX["t"] = t
        spec["fn"](stage, t, d, lambda tt: 0.0)
        for name, a in (("Mão", stage.mao), ("ông", stage.ong), ("bà", stage.ba)):
            if a.coll.hide_render:
                continue
            for part, ps in actor_pts(a).items():
                for p in ps:
                    uv = world_to_camera_view(sc, sc.camera, p)
                    if uv.z <= 0:
                        continue
                    if (-0.25 < uv.x < 0.04 or 0.96 < uv.x < 1.25) and 0 < uv.y < 1:
                        bad.setdefault((name, part), []).append(round(t, 1))
    return bad


if __name__ == "__main__":
    main()
