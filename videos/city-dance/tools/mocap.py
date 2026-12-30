"""Real dancers -> our blocks. Reads CMU motion capture (BVH, mocap.cs.cmu.edu, free for any use) and writes moves.js.
usage: mocap.py <dir with data/NNN/NN_NN.bvh> <moves.js>"""
import numpy as np, sys, base64, json
from scipy.ndimage import gaussian_filter1d as G
from scipy.spatial.transform import Rotation as Ro
ROOT, OUT = sys.argv[1:3]; FPS = 30
# name: (file, from s, to s, facing: 'slow' = always turned to us, number = only the first heading is taken away, spins stay)
CLIPS = {'kazak': ('90_31', 2.3, 7.4, 'slow'), 'kazak2': ('90_30', 4.2, 10.2, 'slow'), 'kick': ('120_07', 1.8, 7.9, 'slow'), 'mickey': ('120_06', 1.4, 9.8, 'slow'), 'cross': ('120_05', 2.2, 10.0, 'slow'),
 'split': ('60_01', 4.6, 9.4, 'slow'), 'salsa': ('60_01', 9.0, 17.0, 'slow'), 'salsa2': ('61_03', 2.4, 13.0, 'slow'), 'lamba': ('55_02', 6.0, 17.5, 'slow'), 'groove': ('113_04', 0.3, 6.9, 'slow'), 'groove2': ('111_05', 0.2, 5.0, 'slow'),
 'chicken': ('18_15', 0.2, 12.4, 'slow'), 'chicken2': ('20_01', 0.5, 10.2, 'slow'), 'charles': ('93_08', 0.3, 4.6, 'slow'), 'charles2': ('93_05', 0.3, 3.8, 'slow'), 'lindy': ('93_06', 0.3, 3.3, 'slow'),
 'india': ('94_05', 2.0, 13.0, 'slow'), 'india2': ('94_01', 17.0, 27.0, 'slow'), 'whirl': ('55_01', 0.4, 14.0, 'slow'), 'pirou': ('05_11', 0.8, 4.4, 'end'), 'ballet': ('05_13', 2.8, 8.2, 'end'), 'arab': ('49_09', 1.6, 7.0, 'end')}
def load(k):
    n = int(k.split('_')[0]); L = open(f'{ROOT}/data/{n:03d}/{k}.bvh').read().split('\n'); names, par, off, st, i, cur, end = [], [], [], [], 0, -1, False
    while not L[i].startswith('MOTION'):
        w = L[i].split(); i += 1
        if not w: continue
        if w[0] in ('ROOT', 'JOINT'): names.append(w[1]); par.append(cur); off.append(None); nxt = len(names) - 1; end = False
        elif w[0] == 'End': end = True
        elif w[0] == '{': st.append(cur); cur = cur if end else nxt
        elif w[0] == '}': cur = st.pop(); end = False
        elif w[0] == 'OFFSET' and not end: off[cur] = [float(x) for x in w[1:]]
    F = int(L[i + 1].split()[1]); dt = float(L[i + 2].split()[2]); M = np.array([l.split() for l in L[i + 3:i + 3 + F] if l.strip()], float)[1:]; M = M[::max(1, round(1 / FPS / dt))]
    N = len(M); a = M[:, 3:].reshape(N, len(names), 3); P = np.zeros((N, len(names), 3)); R = np.zeros((N, len(names), 3, 3)); off = np.array(off)
    for j, p in enumerate(par):
        r = Ro.from_euler('ZYX', a[:, j], degrees=True).as_matrix()
        if p < 0: P[:, j] = M[:, :3]; R[:, j] = r
        else: R[:, j] = R[:, p] @ r; P[:, j] = P[:, p] + R[:, p] @ off[j]
    return {n: i for i, n in enumerate(names)}, P, R
un = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9); mv = lambda M, v: np.einsum('...ij,...j->...i', M, v); T_ = lambda M: np.swapaxes(M, -1, -2)
def scaled(R, k, lim): v = Ro.from_matrix(R).as_rotvec() * k; n = np.linalg.norm(v, axis=1, keepdims=True); return Ro.from_rotvec(v * np.minimum(1, lim / (n + 1e-9))).as_matrix()
def basis(u, side):                                       # y points back along the bone, z is where the joint folds to
    y = -u; z = un(side - (side * y).sum(-1, keepdims=True) * y); x = np.cross(y, z); return np.stack([x, y, z], -1)
def smoothR(R, s): q = Ro.from_matrix(R).as_quat(); f = np.cumprod(np.concatenate([[1], np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)])); q = G(q * f[:, None], s, axis=0, mode='nearest'); return Ro.from_quat(un(q)).as_matrix()
def joint(u, f, ref, sign):                               # orientation and fold of a two-part limb, steady when it is nearly straight
    a = np.arccos(np.clip((u * f).sum(1), -1, 1)); z = np.zeros_like(u); prev = ref[0]
    for i in range(len(u)): pf = f[i] - (f[i] @ u[i]) * u[i]; w = sign * pf + .10 * prev + .10 * ref[i]; w = w - (w @ u[i]) * u[i]; prev = w / (np.linalg.norm(w) + 1e-9); z[i] = prev
    return basis(u, G(z, 1.2, axis=0, mode='nearest')), a
out = {}
for name, (k, a, b, face) in CLIPS.items():
    I, P, R = load(k); f0, f1 = int(a * FPS), min(len(P), int(b * FPS)); pad = min(f0, 15); P, R = P[f0 - pad:f1], R[f0 - pad:f1]; N = len(P); g = lambda n: P[:, I[n]]
    fw = R[:, I['Hips']] @ [0, 0, 1.]; yaw = np.unwrap(np.arctan2(fw[:, 0], fw[:, 2])); yaw0 = G(yaw, 11, mode='nearest') if face == 'slow' else np.full(N, yaw[-20:].mean()); Y = Ro.from_euler('y', -yaw0[:, None]).as_matrix(); P = np.einsum('nij,nkj->nki', Y, P); R = np.einsum('nij,nkjl->nkil', Y, R)
    Qp = smoothR(R[:, I['Hips']], .8); chest = R[:, I['Spine1']]; Rc = smoothR(scaled(T_(Qp) @ chest, 1.35, 1.15), .8); Ch = Qp @ Rc; Rh = smoothR(scaled(T_(Ch) @ R[:, I['Head']], .9, .8), 1); rec = []
    for s, side in ((-1, 'Right'), (1, 'Left')):          # our left hand is on the left of the picture
        ax = np.array([s, 1, 1.]); u = mv(T_(chest), un(g(side + 'ForeArm') - g(side + 'Arm'))); f = mv(T_(chest), un(g(side + 'Hand') - g(side + 'ForeArm')))
        x = s * u[:, 0]; lo = np.interp(u[:, 1], [-1, -.3, .5, 1], [.10, .10, .22, .30]); u[:, 0] = s * np.logaddexp(8 * x, 8 * lo) / 8; u = un(u); S0 = np.array([s * 1.13, 2.86, 0]); h = S0 + .5 * u + .86 * f; hx = s * h[:, 0]
        for i in range(N):                                # keep the hands out of the chest and the head
            p = h[i]; 
            if s * p[0] < -.35: p[0] = -.35 * s
            if p[1] < 3.1 and abs(p[0]) < 1.12 and abs(p[2]) < .8: p[2] = .8 if p[2] > -.25 else -.8
            r = np.hypot(p[0], p[2])
            if p[1] >= 3.0 and r < .88: q = np.array([p[0] + s * .35, 0, p[2] + .15]); q /= np.linalg.norm(q); p[0], p[2] = q[0] * .88, q[2] * .88
        h = G(h, 1.2, axis=0, mode='nearest'); f = un(h - S0 - .5 * u); B, al = joint(u, f, np.tile([0, .3, 1.], (N, 1)), 1); rec.append((smoothR(Rc @ B, .9), G(al, .9, mode='nearest')))
    legs = []; feet = []
    for s, side in ((-1, 'Right'), (1, 'Left')):
        o = 'Left' if s < 0 else 'Right'; u = mv(T_(Qp), un(g(side + 'Leg') - g(side + 'UpLeg'))); f = mv(T_(Qp), un(g(side + 'Foot') - g(side + 'Leg'))); d = g(side + 'Foot') - g(o + 'Foot'); dz = np.abs(mv(T_(Qp), d)[:, 2]) / 7
        for v, m in ((u, .0), (f, -.06)): lo = m - .35 * np.clip(dz, 0, 1); x = s * v[:, 0]; v[:, 0] = s * np.logaddexp(9 * x, 9 * lo) / 9
        u, f = un(u), un(f); B, al = joint(u, f, np.tile([0, 0, 1.], (N, 1)), -1); B = smoothR(B, .8); al = G(al, .8, mode='nearest'); W = Qp @ B; Sh = W @ Ro.from_euler('x', al[:, None]).as_matrix()
        t = un(g(side + 'ToeBase') - g(side + 'Foot')); hor = np.hypot(t[:, 0], t[:, 2]); pit = np.arctan2(t[:, 1], hor) + .23; d = np.stack([t[:, 0] / hor * np.cos(pit), np.sin(pit), t[:, 2] / hor * np.cos(pit)], 1)
        an = np.clip(np.arctan2(-(d * Sh[:, :, 1]).sum(1), (d * Sh[:, :, 2]).sum(1)), -.75, .75); an = G(an, .8, mode='nearest'); Ft = Sh @ Ro.from_euler('x', an[:, None]).as_matrix()
        hip = mv(Qp, np.array([s * .375, 0, 0.])); ank = hip + mv(W, np.array([0, -.7, 0.])) + mv(Sh, np.array([0, -.45, 0.])); cor = np.stack([ank + mv(Ft, np.array([0, -.35, z])) for z in (-.36, .6)], 1); legs.append((B, al, an)); feet.append(cor)
    low = np.min([f[:, :, 1].min(1) for f in feet], 0); mlow = np.min([np.minimum(g(q + 'ToeBase')[:, 1], g(q + 'Foot')[:, 1] - 1.0) for q in ('Left', 'Right')], 0); clr = np.maximum(0, mlow - np.percentile(mlow, 12) - .35) * 1.5 / 14.5; hy = G(-low + G(clr, .8, mode='nearest') * 1.15, .6, mode='nearest')
    dx = np.zeros((N, 2))
    for i in range(1, N): w = np.array([np.exp(-14 * (f[i, :, 1].min() + hy[i])) for f in feet]) + 1e-3; mvd = np.array([(f[i].mean(0) - f[i - 1].mean(0))[[0, 2]] for f in feet]); dx[i] = -(w[:, None] * mvd).sum(0) / w.sum()
    X = np.cumsum(dx, 0); X = X - G(X, 26, axis=0, mode='nearest'); X = G(X, .8, axis=0, mode='nearest')
    pel = np.stack([X[:, 0], hy, X[:, 1]], 1); pos = pel - mv(Qp, np.array([0, 1.5, 0.]))
    # its own beat: a dancer slows down between two moves
    v = np.linalg.norm(np.diff(P[:, [I[n] for n in ('LeftHand', 'RightHand', 'LeftFoot', 'RightFoot')]], axis=0), axis=-1).sum(1); v = np.append(v, v[-1]); v = G(v, 1.5) - G(v, 14); lags = range(9, 28); ac = [np.mean(v[l:] * v[:-l]) / (np.mean(v ** 2) + 1e-9) for l in lags]; bt = lags[int(np.argmax(ac))]; ph = int(np.argmin([v[pad + j::bt].mean() for j in range(bt)]))
    q4 = lambda M: (lambda q: q * np.cumprod(np.concatenate([[1], np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)]))[:, None])(Ro.from_matrix(M).as_quat())
    D = np.concatenate([pos / 4, q4(Qp), q4(Rc), q4(Rh)] + [np.concatenate([q4(B), -al[:, None] / 4], 1) for B, al in rec] + [np.concatenate([q4(B), al[:, None] / 4, an[:, None] / 4], 1) for B, al, an in legs], 1)[pad:]
    out[name] = dict(n=len(D), bt=bt / FPS, t0=ph / FPS, d=base64.b64encode((np.clip(D, -1, 1) * 32000).astype('<i2').tobytes()).decode()); print(f'{name:9s} {k} {len(D)/FPS:5.1f}s beat {bt/FPS:.2f}s ({max(ac):.2f}) hop {clr.max():.2f} low {hy.min():.2f}')
open(OUT, 'w').write("// Written by tools/mocap.py from CMU motion capture (mocap.cs.cmu.edu; the database was created with funding from NSF EIA-0196217).\nexport const FPS = %d, W = %d, CLIP = %s;\n" % (FPS, D.shape[1], json.dumps(out)))
