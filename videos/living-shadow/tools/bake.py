"""Blender Cycles lights the town once (the film itself is animated in Three.js).
usage: python tools/bake.py <dir with town.bin/.json> <out dir> <size> <samples>
SKY = open-sky light with colour bounce, SUN = bounce of the low evening sun, LAMP = lanterns and windows at night."""
import bpy, sys, json, math, time, numpy as np
from mathutils import Vector
src, out, N, spp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
SUN = Vector((-.24, .42, -.87)).normalized()          # same direction as the evening key light in film.js
t0 = time.time(); say = lambda *a: print(f'[{time.time()-t0:6.1f}s]', *a, flush=True)
info = json.load(open(src + '/town.json')); A = np.fromfile(src + '/town.bin', np.float32); n = len(A) // 18
P, NR = A[:n*9].reshape(n, 3, 3), A[n*9:].reshape(n, 3, 3); cnt = np.array([i[0] for i in info]); mid = np.repeat(np.arange(len(info)), cnt); assert cnt.sum() == n

# ---- one flat chart per mesh and facing side, packed in rows ----
fn = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); ax = np.abs(fn).argmax(1); side = ax * 2 + (fn[np.arange(n), ax] < 0)
key = mid * 6 + side; ids, inv = np.unique(key, return_inverse=True); k = len(ids)
UA = np.array([[2, 1], [0, 2], [0, 1]])[ax]; q = np.take_along_axis(P, UA[:, None, :].repeat(3, 1), 2)
lo = np.full((k, 2), 1e9); hi = np.full((k, 2), -1e9)
for c in range(3): np.minimum.at(lo, inv, q[:, c]); np.maximum.at(hi, inv, q[:, c])
wh = hi - lo; dens = np.where(ids % 6 == 3, .3, 1.) * np.where(wh.max(1) > 40, .8, 1.); PAD = 3
def pack(s):
    px = np.maximum(np.ceil(wh * dens[:, None] * s), 1).astype(int) + 2 * PAD; o = np.argsort(-px[:, 1], kind='stable'); pos = np.zeros((k, 2), int); x = y = h = 0
    if px.max() > N: return None
    for i in o:
        if x + px[i, 0] > N: x, y, h = 0, y + h, 0
        if h == 0: h = px[i, 1]
        if y + h > N: return None
        pos[i] = x, y; x += px[i, 0]
    return pos, px
a, b = .5, 200.
for _ in range(16):
    m = (a + b) / 2
    if pack(m): a = m
    else: b = m
pos, px = pack(a); say(k, 'charts,', round(a, 1), 'pixels per unit')
uv = (pos[inv][:, None] + PAD + (q - lo[inv][:, None]) / np.maximum(wh[inv][:, None], 1e-6) * (px[inv][:, None] - 2 * PAD)) / N
np.round(np.clip(uv, 0, 1) * 65535).astype(np.uint16).tofile(out + '/uv.bin')

# ---- scene ----
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; bl = lambda v: np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1)
me = bpy.data.meshes.new('town'); me.vertices.add(n * 3); me.vertices.foreach_set('co', bl(P).astype(np.float32).ravel()); me.loops.add(n * 3); me.loops.foreach_set('vertex_index', np.arange(n * 3, dtype=np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * 3, 3, dtype=np.int32))
me.update(calc_edges=True); L = me.uv_layers.new(name='lm'); L.data.foreach_set('uv', uv.astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth', np.ones(n, bool))
col = np.array([[min(1, c * i[4]) for c in i[1:4]] + [1] for i in info], np.float32)[mid]; at = me.color_attributes.new('col', 'FLOAT_COLOR', 'CORNER'); at.data.foreach_set('color', col.repeat(3, 0).ravel())
kind = np.array([i[5] for i in info])[mid]; me.normals_split_custom_set(bl(NR).reshape(-1, 3)); im = bpy.data.images.new('lm', N, N, float_buffer=True, alpha=True); em = []
for j in range(3):
    m = bpy.data.materials.new(str(j)); m.use_nodes = True; nd, ln = m.node_tree.nodes, m.node_tree.links; nd.clear(); o = nd.new('ShaderNodeOutputMaterial'); d = nd.new('ShaderNodeBsdfDiffuse'); v = nd.new('ShaderNodeVertexColor'); v.layer_name = 'col'; ln.new(v.outputs[0], d.inputs[0]); e = nd.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .66, .3, 1); e.inputs[1].default_value = 0; em.append(e); ad = nd.new('ShaderNodeAddShader'); ln.new(d.outputs[0], ad.inputs[0]); ln.new(e.outputs[0], ad.inputs[1]); ln.new(ad.outputs[0] if j else d.outputs[0], o.inputs[0]); t = nd.new('ShaderNodeTexImage'); t.image = im; nd.active = t; me.materials.append(m)
me.polygons.foreach_set('material_index', kind.astype(np.int32)); ob = bpy.data.objects.new('town', me); S.collection.objects.link(ob); ob.select_set(True); bpy.context.view_layer.objects.active = ob; say(n, 'triangles in Blender')
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; nd, ln = w.node_tree.nodes, w.node_tree.links; nd.clear(); bg = nd.new('ShaderNodeBackground'); wo = nd.new('ShaderNodeOutputWorld'); ln.new(bg.outputs[0], wo.inputs[0]); rp = nd.new('ShaderNodeValToRGB'); tc = nd.new('ShaderNodeTexCoord'); sp = nd.new('ShaderNodeSeparateXYZ'); ln.new(tc.outputs['Generated'], sp.inputs[0]); ln.new(sp.outputs[2], rp.inputs[0]); ln.new(rp.outputs[0], bg.inputs[0]); E = rp.color_ramp.elements
sd = bpy.data.lights.new('sun', 'SUN'); sd.angle = math.radians(2); so = bpy.data.objects.new('sun', sd); S.collection.objects.link(so); so.rotation_euler = Vector((SUN.x, -SUN.z, SUN.y)).to_track_quat('Z', 'Y').to_euler()
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.max_bounces = 5; cy.diffuse_bounces = 4; cy.use_adaptive_sampling = False; cy.sample_clamp_indirect = 6; S.view_settings.view_transform = 'Raw'
def light(sky, lo_, hi_, sun, suncol, lamp): E[0].position = 0; E[0].color = (*lo_, 1); E[1].position = .55; E[1].color = (*hi_, 1); bg.inputs[1].default_value = sky; sd.energy = sun * math.pi; sd.color = suncol; so.hide_render = sun == 0; em[1].inputs[1].default_value = lamp * .12; em[2].inputs[1].default_value = lamp
from PIL import Image
def bake(name, flt, f, s):
    cy.samples = s; bpy.ops.object.bake(type='DIFFUSE', pass_filter=flt, margin=PAD, use_clear=True); a = np.empty(N * N * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(N, N, 4)[..., :3]; np.save(f'{src}/{name}.npy', a); v = f(a); s8 = np.where(v < .0031308, v * 12.92, 1.055 * np.maximum(v, 1e-6) ** (1 / 2.4) - .055)
    Image.fromarray((np.clip(s8, 0, 1) * 255 + .5).astype(np.uint8)[::-1]).save(f'{out}/{name}.jpg', quality=93, subsampling=0); say(name, 'mean', a[a.sum(2) > 0].mean().round(3), 'p99', np.percentile(a, 99).round(2))
W1 = (1, 1, 1)
light(1, W1, W1, 0, W1, 0); bake('sky', {'DIRECT', 'INDIRECT'}, lambda a: a / 1.25, spp)
light(0, W1, W1, 1, W1, 0); bake('sun', {'INDIRECT'}, lambda a: a, spp)
light(0, W1, W1, 0, W1, 40); bake('lamp', {'DIRECT', 'INDIRECT'}, lambda a: np.sqrt(a / np.percentile(a, 99.7)), spp * 2)

# ---- what shiny things reflect: the street seen from its middle ----
cd = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cd); S.collection.objects.link(co); S.camera = co; co.location = (0, -4, 2.6); co.rotation_euler = (math.pi / 2, 0, 0); cd.type = 'PANO'; cd.panorama_type = 'EQUIRECTANGULAR'; S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 512, 256, 100; cy.samples = 96; cy.use_denoising = True; S.render.image_settings.file_format = 'OPEN_EXR'
for name, a in [('env-day', (1, (1, .52, .24), (.2, .24, .62), 1.5, (1, .62, .3), 0)), ('env-night', (.55, (.16, .26, .7), (.03, .05, .22), 0, W1, 30))]:
    light(*a); S.render.filepath = f'{src}/{name}.exr'; bpy.ops.render.render(write_still=True); i = bpy.data.images.load(S.render.filepath); v = np.empty(512 * 256 * 4, np.float32); i.pixels.foreach_get(v); v = v.reshape(256, 512, 4); v[..., 3] = 1; np.roll(np.minimum(v, 12), -128, 1).astype(np.float16).tofile(f'{out}/{name}.bin'); say(name, 'mean', v[..., :3].mean((0, 1)).round(2))
