# -*- coding: utf-8 -*-
"""Tiện ích Blender (bpy): vật liệu len/nỉ/gỗ, khối cơ bản, đường cong, nhóm đối tượng, cài đặt render."""
import math
import os

import bpy
from mathutils import Vector, Euler, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
KNIT_IMG = os.path.join(HERE, "assets", "knit.png")


def hexc(h, a=1.0):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    # sRGB -> tuyến tính
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*c, a)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


# =================================================================== vật liệu
def _sock(sockets, ident):
    for s in sockets:
        if s.identifier == ident:
            return s
    return sockets[ident]


_MATS = {}


def _knit_image():
    img = bpy.data.images.get("knit.png") or bpy.data.images.load(KNIT_IMG)
    img.colorspace_settings.name = "Non-Color"
    return img


def knit(color, st=0.018, color2=None, pattern=None, pscale=6.0, rough=0.88, sheen=0.7, bump=0.55,
         lo=0.55, hi=1.12, emit=0.0, name=None):
    """Chất liệu len đan: vân mũi đan (ảnh BOX theo toạ độ vật thể) + bump + sheen (xơ len).

    st      : bề rộng 1 mũi đan (đơn vị cảnh); ảnh vân có 4 mũi mỗi ô.
    pattern : None | 'checker' | 'stripes_z' | 'stripes_x' | 'tabby'  (pha color/color2).
    """
    key = name or f"knit_{color}_{color2}_{pattern}_{st}_{pscale}_{emit}"
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    N.clear()
    out = N.new("ShaderNodeOutputMaterial")
    bs = N.new("ShaderNodeBsdfPrincipled")
    L.new(bs.outputs["BSDF"], out.inputs["Surface"])
    tc = N.new("ShaderNodeTexCoord")
    mp = N.new("ShaderNodeMapping")
    s = 1.0 / (st * 4)
    mp.inputs["Scale"].default_value = (s, s, s * 1.15)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    im = N.new("ShaderNodeTexImage")
    im.image = _knit_image()
    im.projection = "BOX"
    im.projection_blend = 0.35
    im.interpolation = "Cubic"
    L.new(mp.outputs["Vector"], im.inputs["Vector"])
    # màu nền (có thể pha hoa văn)
    if pattern and color2:
        if pattern == "checker":
            pt = N.new("ShaderNodeTexChecker")
            pt.inputs["Scale"].default_value = pscale
            L.new(tc.outputs["Object"], pt.inputs["Vector"])
            fac = pt.outputs["Fac"]
        else:
            pt = N.new("ShaderNodeTexWave")
            pt.wave_type = "BANDS"
            pt.bands_direction = {"stripes_z": "Z", "stripes_x": "X", "stripes_y": "Y", "tabby": "Z"}[pattern]
            pt.inputs["Scale"].default_value = pscale
            pt.inputs["Distortion"].default_value = 6.0 if pattern == "tabby" else 0.0
            pt.inputs["Detail Scale"].default_value = 0.6
            pt.inputs["Detail"].default_value = 0.5
            L.new(tc.outputs["Object"], pt.inputs["Vector"])
            mr = N.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value = 0.42 if pattern == "tabby" else 0.45
            mr.inputs["From Max"].default_value = 0.58 if pattern == "tabby" else 0.55
            L.new(pt.outputs["Fac"], mr.inputs["Value"])
            fac = mr.outputs["Result"]
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"
        _sock(mx.inputs, "A_Color").default_value = hexc(color)
        _sock(mx.inputs, "B_Color").default_value = hexc(color2)
        L.new(fac, _sock(mx.inputs, "Factor_Float"))
        base = _sock(mx.outputs, "Result_Color")
    else:
        rgb = N.new("ShaderNodeRGB")
        rgb.outputs[0].default_value = hexc(color)
        base = rgb.outputs[0]
    # đậm nhạt theo vân đan
    rng = N.new("ShaderNodeMapRange")
    rng.inputs["To Min"].default_value = lo
    rng.inputs["To Max"].default_value = hi
    L.new(im.outputs["Color"], rng.inputs["Value"])
    mul = N.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"
    _sock(mul.inputs, "Factor_Float").default_value = 1.0
    L.new(base, _sock(mul.inputs, "A_Color"))
    L.new(rng.outputs["Result"], _sock(mul.inputs, "B_Color"))
    L.new(_sock(mul.outputs, "Result_Color"), bs.inputs["Base Color"])
    bp = N.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    bp.inputs["Distance"].default_value = st * 0.35
    L.new(im.outputs["Color"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], bs.inputs["Normal"])
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Sheen Weight"].default_value = sheen
    bs.inputs["Sheen Roughness"].default_value = 0.45
    if emit:
        L.new(_sock(mul.outputs, "Result_Color"), bs.inputs["Emission Color"])
        bs.inputs["Emission Strength"].default_value = emit
    _MATS[key] = m
    return m


def plain(color, rough=0.5, metal=0.0, emit=0.0, coat=0.0, alpha=1.0, name=None, emit_color=None, spec=0.5):
    key = name or f"plain_{color}_{rough}_{metal}_{emit}_{coat}_{alpha}"
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = hexc(color)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    bs.inputs["Coat Weight"].default_value = coat
    bs.inputs["Specular IOR Level"].default_value = spec
    if emit:
        bs.inputs["Emission Color"].default_value = hexc(emit_color or color)
        bs.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        bs.inputs["Alpha"].default_value = alpha
    _MATS[key] = m
    return m


def bead(color="#121212"):
    """Mắt hạt cườm: đen bóng."""
    return plain(color, rough=0.12, coat=1.0, name=f"bead_{color}")


def felt(color, rough=0.95):
    return knit(color, st=0.006, bump=0.25, lo=0.85, hi=1.05, sheen=0.9, rough=rough, name=f"felt_{color}")


def emission(color, strength=3.0, name=None):
    key = name or f"emit_{color}_{strength}"
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    N = m.node_tree.nodes
    N.clear()
    o = N.new("ShaderNodeOutputMaterial")
    e = N.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = hexc(color)
    e.inputs["Strength"].default_value = strength
    m.node_tree.links.new(e.outputs[0], o.inputs[0])
    _MATS[key] = m
    return m


def image_mat(path, name, emit=0.0):
    if name in _MATS:
        return _MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bs = nt.nodes["Principled BSDF"]
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(path)
    nt.links.new(im.outputs["Color"], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = 0.8
    if emit:
        nt.links.new(im.outputs["Color"], bs.inputs["Emission Color"])
        bs.inputs["Emission Strength"].default_value = emit
    _MATS[name] = m
    return m


# =================================================================== đối tượng
COLL = None


def set_collection(c):
    global COLL
    COLL = c


def new_collection(name):
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c


def _link(ob):
    (COLL or bpy.context.scene.collection).objects.link(ob)
    return ob


def empty(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    ob = bpy.data.objects.new(name, None)
    ob.empty_display_size = 0.05
    ob.location = loc
    ob.rotation_euler = Euler([math.radians(a) for a in rot])
    if parent:
        ob.parent = parent
    return _link(ob)


_MESH_CACHE = {}


def _prim_mesh(kind, seg):
    key = (kind, seg)
    if key in _MESH_CACHE:
        return _MESH_CACHE[key]
    import bmesh
    bm = bmesh.new()
    if kind == "sphere":
        bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg // 2), radius=1.0)
    elif kind == "cyl":
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=1.0, radius2=1.0, depth=1.0)
    elif kind == "cone":
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=1.0, radius2=0.0, depth=1.0)
    elif kind == "cube":
        bmesh.ops.create_cube(bm, size=1.0)
    me = bpy.data.meshes.new(f"{kind}{seg}")
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = kind != "cube"
    _MESH_CACHE[key] = me
    return me


def _baked(kind, seg, scale, extra=None):
    """Lưới có tỉ lệ thật (để vân đan theo toạ độ vật thể không bị kéo giãn)."""
    key = (kind, seg, tuple(round(s, 4) for s in scale), extra)
    if key in _MESH_CACHE:
        return _MESH_CACHE[key]
    me = _prim_mesh(kind, seg).copy()
    me.transform(Matrix.Diagonal((*scale, 1.0)))
    if extra:
        extra(me)
    _MESH_CACHE[key] = me
    return me


def obj(name, kind, loc=(0, 0, 0), scale=(1, 1, 1), mat=None, parent=None, rot=(0, 0, 0), seg=32, extra=None):
    if isinstance(scale, (int, float)):
        scale = (scale, scale, scale)
    me = _baked(kind, seg, scale, extra)
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = Euler([math.radians(a) for a in rot])
    if parent:
        ob.parent = parent
    if mat:
        _set_mat(ob, mat)
    return _link(ob)


def _set_mat(ob, mat):
    # vật liệu gắn theo đối tượng (lưới dùng chung giữa nhiều đối tượng)
    if len(ob.data.materials) == 0:
        ob.data.materials.append(None)
    ob.material_slots[0].link = "OBJECT"
    ob.material_slots[0].material = mat


def sphere(name, loc, r, mat, parent=None, rot=(0, 0, 0), seg=32):
    r = (r, r, r) if isinstance(r, (int, float)) else r
    return obj(name, "sphere", loc, r, mat, parent, rot, seg)


def cyl(name, loc, r, h, mat, parent=None, rot=(0, 0, 0), seg=24, r2=None):
    """Trụ tâm ở loc, trục Z, cao h."""
    if r2 is not None:
        return _tapered(name, loc, r, r2, h, mat, parent, rot, seg)
    return obj(name, "cyl", loc, (r, r, h), mat, parent, rot, seg)


def _tapered(name, loc, r1, r2, h, mat, parent, rot, seg):
    import bmesh
    key = ("taper", seg, round(r1, 4), round(r2, 4), round(h, 4))
    me = _MESH_CACHE.get(key)
    if me is None:
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
        me = bpy.data.meshes.new("taper")
        bm.to_mesh(me)
        bm.free()
        for p in me.polygons:
            p.use_smooth = True
        _MESH_CACHE[key] = me
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = Euler([math.radians(a) for a in rot])
    if parent:
        ob.parent = parent
    _set_mat(ob, mat)
    return _link(ob)


def cone(name, loc, r, h, mat, parent=None, rot=(0, 0, 0), seg=32):
    return obj(name, "cone", loc, (r, r, h), mat, parent, rot, seg)


def box(name, loc, size, mat, parent=None, rot=(0, 0, 0)):
    return obj(name, "cube", loc, size, mat, parent, rot)


def torus(name, loc, R, r, mat, parent=None, rot=(0, 0, 0), scale=(1, 1, 1), seg=(40, 16)):
    import bmesh
    key = ("torus", round(R, 4), round(r, 4), tuple(round(s, 4) for s in scale), seg)
    me = _MESH_CACHE.get(key)
    if me is None:
        me = bpy.data.meshes.new("torus")
        verts, faces = [], []
        U, V = seg
        for i in range(U):
            a = 2 * math.pi * i / U
            for j in range(V):
                b = 2 * math.pi * j / V
                x = (R + r * math.cos(b)) * math.cos(a)
                y = (R + r * math.cos(b)) * math.sin(a)
                z = r * math.sin(b)
                verts.append((x * scale[0], y * scale[1], z * scale[2]))
        for i in range(U):
            for j in range(V):
                a0 = i * V + j
                a1 = ((i + 1) % U) * V + j
                a2 = ((i + 1) % U) * V + (j + 1) % V
                a3 = i * V + (j + 1) % V
                faces.append((a0, a1, a2, a3))
        me.from_pydata(verts, [], faces)
        for p in me.polygons:
            p.use_smooth = True
        _MESH_CACHE[key] = me
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = Euler([math.radians(a) for a in rot])
    if parent:
        ob.parent = parent
    _set_mat(ob, mat)
    return _link(ob)


def tube(name, pts, radius, mat, parent=None, taper=None, res=6):
    """Ống mềm theo các điểm (đường cong NURBS + bevel): dùng cho đuôi, râu, cung mắt cười, miệng."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = radius
    cu.bevel_resolution = 3
    cu.use_fill_caps = True
    cu.resolution_u = res
    sp = cu.splines.new("NURBS")
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (*c, 1.0)
    sp.use_endpoint_u = True
    sp.order_u = min(4, len(pts))
    if taper is not None:
        for p, w in zip(sp.points, taper):
            p.radius = w
    ob = bpy.data.objects.new(name, cu)
    cu.materials.append(mat)
    if parent:
        ob.parent = parent
    return _link(ob)


def arc_pts(cx, cy, cz, rx, rz, a0, a1, n=9, y_bulge=0.0, plane="xz"):
    pts = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        x = cx + rx * math.cos(a)
        z = cz + rz * math.sin(a)
        y = cy - y_bulge * math.sin(math.pi * i / (n - 1))
        pts.append((x, y, z))
    return pts


# =================================================================== nhóm + điều khiển
class Group:
    """Một nhóm đối tượng (nhân vật / đạo cụ) bật tắt cùng nhau."""

    def __init__(self, name):
        self.name = name
        self.coll = new_collection(name)
        self.root = None

    def __enter__(self):
        self._prev = COLL
        set_collection(self.coll)
        return self

    def __exit__(self, *a):
        set_collection(self._prev)

    def show(self, flag=True):
        self.coll.hide_render = not flag
        self.coll.hide_viewport = not flag

    def place(self, loc=None, rz=None, scale=None, rx=None, ry=None):
        r = self.root
        if loc is not None:
            r.location = loc
        if rz is not None:
            r.rotation_euler.z = math.radians(rz)
        if rx is not None:
            r.rotation_euler.x = math.radians(rx)
        if ry is not None:
            r.rotation_euler.y = math.radians(ry)
        if scale is not None:
            r.scale = (scale, scale, scale) if isinstance(scale, (int, float)) else scale


def deg(v):
    return tuple(math.radians(a) for a in v)


def look_at(ob, target, roll=0.0):
    d = Vector(target) - ob.location
    q = d.to_track_quat("-Z", "Y")
    ob.rotation_euler = q.to_euler()
    if roll:
        ob.rotation_euler.rotate_axis("Z", math.radians(roll))


def render_settings(w=576, h=1024, samples=20):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.device = "CPU"
    cy.samples = samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.04
    cy.use_denoising = True
    cy.denoiser = "OPENIMAGEDENOISE"
    try:
        cy.denoising_input_passes = "RGB_ALBEDO_NORMAL"
        cy.denoising_prefilter = "ACCURATE"
    except Exception:
        pass
    cy.max_bounces = 4
    cy.diffuse_bounces = 2
    cy.glossy_bounces = 1
    cy.transmission_bounces = 2
    cy.transparent_max_bounces = 4
    cy.volume_bounces = 0
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.blur_glossy = 1.0
    cy.sample_clamp_indirect = 5.0
    sc.render.resolution_x = w
    sc.render.resolution_y = h
    sc.render.resolution_percentage = 100
    sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.film_transparent = False
    try:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - Punchy"
    except Exception:
        pass
    sc.view_settings.exposure = 0.3
    sc.render.threads_mode = "AUTO"


def plane_img(name, loc, w, h, mat, parent=None, rot=(0, 0, 0)):
    """Mặt phẳng có UV, quay mặt về -Y (dán ảnh: lịch, nhãn...)."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [],
                   [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for li, (u, v) in zip(range(4), ((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[li].uv = (u, v)
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    ob.rotation_euler = Euler([math.radians(a) for a in rot])
    if parent:
        ob.parent = parent
    me.materials.append(mat)
    return _link(ob)
