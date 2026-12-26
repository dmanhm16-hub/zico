// One ray against eight boxes or eight triangles at a time (compiled 8 wide).
#include "shared.isph"
struct Ray1 { float o[3], d[3], r[3]; int32 nx, ny, nz; };
static inline uniform float inv1(uniform float d) { return 1.0f / (abs(d) < 1e-12f ? (d < 0 ? -1e-12f : 1e-12f) : d); }
static inline void setup(uniform Ray1 &q, const uniform Rays &R, uniform int i) {
  q.o[0] = R.ox[i]; q.o[1] = R.oy[i]; q.o[2] = R.oz[i]; q.d[0] = R.dx[i]; q.d[1] = R.dy[i]; q.d[2] = R.dz[i];
  for (uniform int k = 0; k < 3; k++) q.r[k] = inv1(q.d[k]);
  q.nx = q.r[0] >= 0 ? 0 : 3; q.ny = q.r[1] >= 0 ? 1 : 4; q.nz = q.r[2] >= 0 ? 2 : 5;
}
static inline uniform unsigned int boxes(const uniform Node8 *uniform N, const uniform Ray1 &q, uniform float tmax, uniform float tn[8]) {
  const int j = programIndex;
  const float x0 = (N->b[q.nx][j] - q.o[0]) * q.r[0], x1 = (N->b[3 - q.nx][j] - q.o[0]) * q.r[0];
  const float y0 = (N->b[q.ny][j] - q.o[1]) * q.r[1], y1 = (N->b[5 - q.ny][j] - q.o[1]) * q.r[1];
  const float z0 = (N->b[q.nz][j] - q.o[2]) * q.r[2], z1 = (N->b[7 - q.nz][j] - q.o[2]) * q.r[2];
  const float a = max(max(x0, y0), max(z0, 0.0f)), b = min(min(x1, y1), min(z1, tmax));
  tn[j] = a;
  return packmask(a <= b * 1.0000004f);
}
static inline bool tris(const uniform Tri8 *uniform T, const uniform Ray1 &q, uniform float tmax, float &t, float &u, float &v) {
  const int j = programIndex;
  const float ax = T->e1[0][j], ay = T->e1[1][j], az = T->e1[2][j], bx = T->e2[0][j], by = T->e2[1][j], bz = T->e2[2][j];
  const float px = q.d[1] * bz - q.d[2] * by, py = q.d[2] * bx - q.d[0] * bz, pz = q.d[0] * by - q.d[1] * bx;
  const float det = ax * px + ay * py + az * pz; const float inv = 1.0f / det;
  const float sx = q.o[0] - T->v0[0][j], sy = q.o[1] - T->v0[1][j], sz = q.o[2] - T->v0[2][j];
  u = (sx * px + sy * py + sz * pz) * inv;
  const float cx = sy * az - sz * ay, cy = sz * ax - sx * az, cz = sx * ay - sy * ax;
  v = (q.d[0] * cx + q.d[1] * cy + q.d[2] * cz) * inv; t = (bx * cx + by * cy + bz * cz) * inv;
  return det != 0 && u >= 0 && v >= 0 && u + v <= 1 && t > TMIN && t < tmax && T->prim[j] >= 0;
}
export void trace_closest(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n) {
  uniform int32 stack[256]; uniform float st[256], tn[8];
  for (uniform int k = 0; k < n; k++) {
    const uniform int i = idx[k]; uniform Ray1 q; setup(q, R, i); uniform float tmax = R.t[i]; uniform int32 best = -1; uniform float bu = 0, bv = 0;
    for (uniform int s = 0; s < nb; s++) {
      const uniform Bvh *uniform B = &bvh[s]; if (B->root == EMPTY) continue; uniform int sp = 0; uniform int32 cur = B->root;
      while (true) {
        if (cur >= 0) {
          const uniform Node8 *uniform N = &B->nodes[cur]; uniform unsigned int m = boxes(N, q, tmax, tn);
          if (m != 0) {                                                       // nearest child next, the others wait in order
            uniform int a = count_trailing_zeros((uniform int32)m); m &= m - 1;
            if (m == 0) { cur = N->child[a]; continue; }
            const uniform int base = sp; stack[sp] = N->child[a]; st[sp++] = tn[a];
            while (m != 0) {
              a = count_trailing_zeros((uniform int32)m); m &= m - 1; const uniform float d = tn[a]; const uniform int32 c = N->child[a]; uniform int p = sp++;
              while (p > base && st[p - 1] < d) { st[p] = st[p - 1]; stack[p] = stack[p - 1]; p--; }
              st[p] = d; stack[p] = c;
            }
            cur = stack[--sp]; continue;
          }
        } else {
          const uniform Tri8 *uniform T = &B->tris[~cur]; float t, u, v; const bool h = tris(T, q, tmax, t, u, v);
          if (any(h)) { const float c = h ? t : 1e30f; const uniform float m = reduce_min(c); const uniform int l = count_trailing_zeros((uniform int32)packmask(c == m)); tmax = m; best = T->prim[l]; bu = extract(u, l); bv = extract(v, l); }
        }
        uniform bool more = false; while (sp > 0) { sp--; if (st[sp] <= tmax) { cur = stack[sp]; more = true; break; } }
        if (!more) break;
      }
    }
    R.t[i] = tmax; R.prim[i] = best; R.u[i] = bu; R.v[i] = bv;
  }
}
// blocked[i] = 1 when anything that casts a shadow lies in the way
export void trace_any(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n, uniform int32 blocked[]) {
  uniform int32 stack[256]; uniform float tn[8];
  for (uniform int k = 0; k < n; k++) {
    const uniform int i = idx[k]; uniform Ray1 q; setup(q, R, i); const uniform float tmax = R.t[i]; uniform bool hit = false;
    for (uniform int s = 0; s < nb && !hit; s++) {
      const uniform Bvh *uniform B = &bvh[s]; if (B->root == EMPTY) continue; uniform int sp = 0; stack[sp++] = B->root;
      while (sp > 0) {
        const uniform int32 cur = stack[--sp];
        if (cur >= 0) { const uniform Node8 *uniform N = &B->nodes[cur]; uniform unsigned int m = boxes(N, q, tmax, tn); while (m != 0) { const uniform int a = count_trailing_zeros((uniform int32)m); m &= m - 1; stack[sp++] = N->child[a]; } }
        else { const uniform Tri8 *uniform T = &B->tris[~cur]; float t, u, v; if (any(tris(T, q, tmax, t, u, v) && T->mask[programIndex] != 0)) { hit = true; break; } }
      }
    }
    blocked[i] = hit ? 1 : 0;
  }
}

// one ray through one branch: a packet hands its last few rays over to these
export void one_closest(const uniform Bvh *uniform B, uniform int32 cur, const uniform Rays &R, uniform int i, uniform float hit[3], uniform int32 &best) {
  uniform int32 stack[256]; uniform float st[256], tn[8]; uniform Ray1 q; setup(q, R, i); uniform float tmax = hit[0]; uniform int sp = 0;
  while (true) {
    if (cur >= 0) {
      const uniform Node8 *uniform N = &B->nodes[cur]; uniform unsigned int m = boxes(N, q, tmax, tn);
      if (m != 0) {
        uniform int a = count_trailing_zeros((uniform int32)m); m &= m - 1; if (m == 0) { cur = N->child[a]; continue; }
        const uniform int base = sp; stack[sp] = N->child[a]; st[sp++] = tn[a];
        while (m != 0) { a = count_trailing_zeros((uniform int32)m); m &= m - 1; const uniform float d = tn[a]; const uniform int32 c = N->child[a]; uniform int p = sp++; while (p > base && st[p - 1] < d) { st[p] = st[p - 1]; stack[p] = stack[p - 1]; p--; } st[p] = d; stack[p] = c; }
        cur = stack[--sp]; continue;
      }
    } else {
      const uniform Tri8 *uniform T = &B->tris[~cur]; float t, u, v; const bool h = tris(T, q, tmax, t, u, v);
      if (any(h)) { const float c = h ? t : 1e30f; const uniform float m = reduce_min(c); const uniform int l = count_trailing_zeros((uniform int32)packmask(c == m)); tmax = m; best = T->prim[l]; hit[1] = extract(u, l); hit[2] = extract(v, l); }
    }
    uniform bool more = false; while (sp > 0) { sp--; if (st[sp] <= tmax) { cur = stack[sp]; more = true; break; } }
    if (!more) break;
  }
  hit[0] = tmax;
}
export uniform bool one_any(const uniform Bvh *uniform B, uniform int32 cur, const uniform Rays &R, uniform int i) {
  uniform int32 stack[256]; uniform float tn[8]; uniform Ray1 q; setup(q, R, i); const uniform float tmax = R.t[i]; uniform int sp = 0;
  while (true) {
    if (cur >= 0) { const uniform Node8 *uniform N = &B->nodes[cur]; uniform unsigned int m = boxes(N, q, tmax, tn); while (m != 0) { const uniform int a = count_trailing_zeros((uniform int32)m); m &= m - 1; stack[sp++] = N->child[a]; } }
    else { const uniform Tri8 *uniform T = &B->tris[~cur]; float t, u, v; if (any(tris(T, q, tmax, t, u, v) && T->mask[programIndex] != 0)) return true; }
    if (sp == 0) return false; cur = stack[--sp];
  }
}
