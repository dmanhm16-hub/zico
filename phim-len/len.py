"""Bộ dựng hình len: mỗi mũi đan, sợi xe và lông tơ đều là hình khối thật."""
import os, bpy, numpy as np
from math import pi

rng = np.random.default_rng(7)

# ---------- lưới & vật liệu ----------
def mesh_obj(name, V, F, C, mat, parent=None, smooth=True):
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel())
    k = F.shape[1]
    me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, k, dtype=np.int32))
    a = me.attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    c = np.ones((len(V), 4), np.float32); c[:, :3] = C
    a.data.foreach_set('color', c.ravel())
    me.update(calc_edges=True)
    if smooth: me.shade_smooth()
    me.materials.append(mat)
    return link(name, me, parent)

def link(name, data, parent=None):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o

def empty(name, parent=None, loc=(0, 0, 0)):
    o = link(name, None, parent); o.location = loc; return o

_m = {}
NET = os.environ.get('NET') == '1'      # bản nét: sợi có thớ, lông tơ mịn và dày, mũi nhỏ hơn trên nhân vật
TL = 1.                                 # tỉ lệ cỡ mũi khi dựng nhân vật
def wool():
    if 'wool' in _m: return _m['wool']
    m = bpy.data.materials.new('wool'); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'Col'
    nt.links.new(at.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .95
    b.inputs['Specular IOR Level'].default_value = .1
    b.inputs['Sheen Weight'].default_value = .35
    b.inputs['Sheen Roughness'].default_value = .5
    if NET:                             # thớ sợi li ti và màu len pha không đều
        N = nt.nodes.new; k = nt.links.new; tc = N('ShaderNodeTexCoord'); n1 = N('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 170; n1.inputs['Detail'].default_value = 1; n1.inputs['Distortion'].default_value = 1.5
        k(tc.outputs['Object'], n1.inputs['Vector']); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .006; k(n1.outputs[0], bp.inputs['Height']); k(bp.outputs[0], b.inputs['Normal'])
        mr = N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .3; mr.inputs['From Max'].default_value = .7; mr.inputs['To Min'].default_value = .74; mr.inputs['To Max'].default_value = 1.2; k(n1.outputs[0], mr.inputs['Value'])
        vm = N('ShaderNodeVectorMath'); vm.operation = 'SCALE'; k(at.outputs['Color'], vm.inputs[0]); k(mr.outputs[0], vm.inputs['Scale']); k(vm.outputs[0], b.inputs['Base Color'])
        b.inputs['Sheen Weight'].default_value = .3; b.inputs['Sheen Roughness'].default_value = .35
    _m['wool'] = m; return m

def shine(o, k, name='glow'):
    """Đổi sang len tự phát sáng (cửa sổ, lửa, sao)."""
    if name not in _m:
        m = wool().copy(); m.name = name; nt = m.node_tree; b = nt.nodes['Principled BSDF']; a = [n for n in nt.nodes if n.type == 'ATTRIBUTE'][0]
        nt.links.new(a.outputs['Color'], b.inputs['Emission Color']); _m[name] = m
    _m[name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = k
    for q in [o] + list(o.children_recursive):
        if q.data and hasattr(q.data, 'materials'): q.data.materials.clear(); q.data.materials.append(_m[name])
    return o
def power(name, k): _m[name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = k

def plain(name, col, rough=.8, coat=0., spec=.5):
    if name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Specular IOR Level'].default_value = spec
    _m[name] = m; return m

# ---------- sợi len xe ----------
def norm(a): return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)

def sweep(P, r, up, plies=3, twist=9., sides=5, rad=None):
    """Quét sợi xe `plies` tao dọc đường P. r: bán kính ngoài; rad: hệ số thon theo điểm."""
    n = len(P); T = norm(np.gradient(P, axis=0))
    up = np.broadcast_to(np.asarray(up, float), P.shape)
    N = norm(up - (up * T).sum(1, keepdims=True) * T); B = np.cross(T, N)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    k = np.ones(n) if rad is None else rad
    a = np.linspace(0, 2 * pi, sides, endpoint=False)
    Vs, Fs = [], []
    ro, rp = (r * .5, r * .56) if plies > 1 else (0, r)
    for p in range(plies):
        ph = twist * s / r / 6 + 2 * pi * p / plies
        C = P + (ro * k)[:, None] * (np.cos(ph)[:, None] * N + np.sin(ph)[:, None] * B)
        R = C[:, None] + (rp * k)[:, None, None] * (np.cos(a)[None, :, None] * N[:, None] + np.sin(a)[None, :, None] * B[:, None])
        i = np.arange(n - 1)[:, None] * sides; j = np.arange(sides)[None]; j2 = (j + 1) % sides
        F = np.stack([i + j, i + j2, i + sides + j2, i + sides + j], -1).reshape(-1, 4)
        Fs.append(F + p * n * sides); Vs.append(R.reshape(-1, 3))
    return np.concatenate(Vs), np.concatenate(Fs)

def yarn(name, P, r, col, up=(0, 0, 1), parent=None, fuzz=0, **kw):
    P = np.asarray(P, float); V, F = sweep(P, r, up, **kw)
    o = mesh_obj(name, V, F, np.asarray(col) * (1 + .1 * rng.standard_normal((len(V), 1)) * .3), wool(), parent)
    if fuzz:
        i = rng.integers(0, len(V), fuzz); c = P[np.clip((i // kw.get('sides', 5)) % len(P), 0, len(P) - 1)]
        hairs(name + '_f', V[i], norm(V[i] - c), np.tile(col, (fuzz, 1)), r * 1.1, o)
    return o

# ---------- lông tơ ----------
def hairs(name, P, N, C, L, parent=None, rad=.0016, curl=.7, k=4):
    m = len(P); hc = bpy.data.hair_curves.new(name); hc.add_curves([k] * m)
    d = norm(N + curl * rng.standard_normal(N.shape)); b = norm(np.cross(d, rng.standard_normal(N.shape)))
    L = L * (.45 + .8 * rng.random((m, 1)))
    t = np.linspace(0, 1, k); w = rng.random(m) * 6
    Q = np.stack([P + d * L * ti + b * L * .38 * np.sin(w + ti * 4)[:, None] - b * L * .38 * np.sin(w)[:, None] for ti in t], 1)
    hc.position_data.foreach_set('vector', Q.astype(np.float32).ravel())
    ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT')
    ra.data.foreach_set('value', np.tile(rad * np.linspace(1, .45, k), m).astype(np.float32))
    a = hc.attributes.new('Col', 'FLOAT_COLOR', 'CURVE'); c = np.ones((m, 4), np.float32); c[:, :3] = np.clip(C * 1.15, 0, 1)
    a.data.foreach_set('color', c.ravel()); hc.materials.append(wool())
    return link(name, hc, parent)

# ---------- mũi đan chữ V ----------
def template(seg=9, sides=5, plies=2, fat=.31):
    V, F, n = [], [], 0
    t = np.linspace(0, 1, seg)
    for sg in (-1, 1):
        P = np.stack([sg * (.09 + .30 * np.sin(t * pi * .55)), -.22 + 1.42 * t, -.16 + .36 * np.sin(pi * t) ** .8], 1)
        v, f = sweep(P, fat, (0, 0, 1), plies=plies, twist=sg * 6.5, sides=sides, rad=.62 + .38 * np.sin(pi * t) ** .6)
        V.append(v); F.append(f + n); n += len(v)
    return np.concatenate(V), np.concatenate(F)

T_HI, T_MID, T_LO = template(10, 5, 3), template(7, 5, 2), template(6, 4, 2)

def stitches(name, P, X, Y, sw, sh, C, parent=None, tpl=T_HI, fuzz=0, fl=.75, depth=1., rad=.0016):
    """Đặt mũi đan tại P; X: hướng ngang, Y: hướng cột mũi. sw/sh: rộng/cao."""
    TV, TF = tpl; m = len(P); X = norm(X); N = norm(np.cross(X, Y)); Y = np.cross(N, X)
    sw = np.broadcast_to(sw, (m,))[:, None, None]; sh = np.broadcast_to(sh, (m,))[:, None, None]
    j = 1 + .05 * rng.standard_normal((m, 1, 1))
    V = P[:, None] + X[:, None] * TV[None, :, :1] * sw * j + Y[:, None] * TV[None, :, 1:2] * sh + N[:, None] * TV[None, :, 2:] * sw * j * depth
    F = (TF[None] + np.arange(m)[:, None, None] * len(TV)).reshape(-1, 4)
    C = np.asarray(C) * (1 + .07 * rng.standard_normal((m, 1)))
    o = mesh_obj(name, V.reshape(-1, 3), F, np.repeat(np.clip(C, 0, 1), len(TV), 0), wool(), parent)
    if fuzz:
        if NET: fuzz = int(fuzz * 2.6); rad *= .55; fl *= .82
        q = rng.integers(0, m, fuzz * m); i = rng.integers(0, len(TV), fuzz * m)
        nn = N[q] + .8 * X[q] * TV[i, :1] * 2
        hairs(name + '_f', V[q, i], nn, C[q], float(sw.mean()) * fl, o, rad=rad)
    return o

def revolve(name, prof, sw, col, ky=1., parent=None, tpl=T_HI, fuzz=20, asp=.82, bend=None, colfn=None, fl=.75):
    """Khối tròn xoay đan len. prof: các điểm (r,z) từ dưới lên."""
    sw = sw * TL; prof = np.asarray(prof, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(prof, axis=0), axis=1))]
    rows = max(3, round(s[-1] / (sw * asp))); sh = s[-1] / rows
    r = lambda q: np.interp(q, s, prof[:, 0]); z = lambda q: np.interp(q, s, prof[:, 1])
    def S(th, q):
        p = np.stack([r(q) * np.cos(th), ky * r(q) * np.sin(th), z(q)], -1)
        return bend(p) if bend else p
    TH, Q, W = [], [], []
    for i in range(rows):
        q = (i + .3) * sh; n = max(4, round(2 * pi * r(q) * (1 + ky) / 2 / sw))
        th = (np.arange(n) + .5) / n * 2 * pi + pi / 2
        TH.append(th); Q.append(np.full(n, q)); W.append(np.full(n, 2 * pi * r(q) * (1 + ky) / 2 / n))
    TH, Q, W = map(np.concatenate, (TH, Q, W)); e = 1e-3
    P = S(TH, Q); X = S(TH + e, Q) - S(TH - e, Q); Y = S(TH, np.minimum(Q + e, s[-1])) - S(TH, np.maximum(Q - e, 0))
    C = np.tile(np.asarray(col, float), (len(P), 1))
    if colfn: C = colfn(P, C)
    o = stitches(name, P, X, Y, np.maximum(W, sw * .55), sh, C, parent, tpl, fuzz, fl)
    # lõi bên trong che khe hở
    a = np.linspace(0, 2 * pi, 28, endpoint=False); q = np.linspace(0, s[-1], 24)
    A, B = np.meshgrid(a, q); V = S(A.ravel(), B.ravel()); cen = V.mean(0); V = cen + (V - cen) * .975
    i = np.arange(23)[:, None] * 28; j = np.arange(28)[None]
    F = np.stack([i + j, i + (j + 1) % 28, i + 28 + (j + 1) % 28, i + 28 + j], -1).reshape(-1, 4)
    CC = np.tile(np.asarray(col, float) * .45, (len(V), 1))
    if colfn: CC = colfn(V, CC / .45) * .45
    mesh_obj(name + '_c', V, F, CC, wool(), o)
    return o

def ell(rx, rz, n=40, a0=-.5, a1=.5, cz=0, pear=0.):
    t = np.linspace(a0 * pi, a1 * pi, n); r = rx * np.cos(t) * (1 - pear * np.sin(t))
    return np.stack([np.maximum(r, 1e-3), cz + rz * np.sin(t)], 1)

def pompom(name, R, col, n=700, rad=.006, parent=None):
    d = norm(rng.standard_normal((n, 3)))
    return hairs(name, d * R * .1, d, np.tile(col, (n, 1)) * (1 + .12 * rng.standard_normal((n, 1))), R * 1.05, parent, rad=rad, curl=.12)

def ball(name, R, r, col, parent=None, turns=64):
    """Cuộn len: các vòng quấn theo từng bó, mỗi bó một trục."""
    P, U = [], []; t = np.linspace(0, 2 * pi, 130)
    ax = norm(np.array([.3, 1, .2])); lay = 0
    g = turns // 8
    for b in range(g):
        ax = norm(rng.standard_normal(3)) if b else ax
        u = norm(np.cross(ax, [.12, .3, .9])); v = np.cross(ax, u)
        for k in range(8):
            h = ((k + t / 2 / pi) - 4) * r * 1.9; rr = np.sqrt(np.maximum((R * (.88 + .12 * b / g)) ** 2 - h ** 2, 0))
            P.append(rr[:, None] * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v) + h[:, None] * ax)
    V, F, n = [], [], 0
    for p in P:
        v, f = sweep(p, r, p, plies=3, twist=7, sides=5); V.append(v); F.append(f + n); n += len(v)
    V = np.concatenate(V); F = np.concatenate(F)
    o = mesh_obj(name, V, F, np.tile(col, (len(V), 1)), wool(), parent)
    i = rng.integers(0, len(V), 9000); hairs(name + '_f', V[i], norm(V[i]), np.tile(col, (9000, 1)), .06, o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R * .86); c = bpy.context.object; c.parent = o
    c.data.materials.append(plain('core', np.asarray(col) * .4))
    return o
