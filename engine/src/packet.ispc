// Sixteen rays that run side by side (from the lens, towards the sun) walk the tree together (compiled 16 wide). Same hits as one by one, several times faster.
#include "shared.isph"
extern "C" void one_closest(const uniform Bvh *uniform B, uniform int32 cur, const uniform Rays &R, uniform int i, uniform float hit[3], uniform int32 &best);
extern "C" uniform bool one_any(const uniform Bvh *uniform B, uniform int32 cur, const uniform Rays &R, uniform int i);
#ifndef FEW
#define FEW 2
#endif
static inline float inv1(float d) { return 1.0f / (abs(d) < 1e-12f ? (d < 0 ? -1e-12f : 1e-12f) : d); }
static inline bool tri1(const uniform Tri8 *uniform T, uniform int j, float ox, float oy, float oz, float dx, float dy, float dz, float tmax, float &t, float &u, float &v) {
  const uniform float ax = T->e1[0][j], ay = T->e1[1][j], az = T->e1[2][j], bx = T->e2[0][j], by = T->e2[1][j], bz = T->e2[2][j];
  const float px = dy * bz - dz * by, py = dz * bx - dx * bz, pz = dx * by - dy * bx;
  const float det = ax * px + ay * py + az * pz; const float inv = 1.0f / det;
  const float sx = ox - T->v0[0][j], sy = oy - T->v0[1][j], sz = oz - T->v0[2][j];
  u = (sx * px + sy * py + sz * pz) * inv;
  const float cx = sy * az - sz * ay, cy = sz * ax - sx * az, cz = sx * ay - sy * ax;
  v = (dx * cx + dy * cy + dz * cz) * inv; t = (bx * cx + by * cy + bz * cz) * inv;
  return det != 0 && u >= 0 && v >= 0 && u + v <= 1 && t > TMIN && t < tmax;
}
#define LOAD const int i = idx[min(k + programIndex, n - 1)]; const bool on = k + programIndex < n; \
  const float ox = R.ox[i], oy = R.oy[i], oz = R.oz[i], dx = R.dx[i], dy = R.dy[i], dz = R.dz[i]; const float rx = inv1(dx), ry = inv1(dy), rz = inv1(dz);
#define SLAB(c) const float x0 = (N->b[0][c] - ox) * rx, x1 = (N->b[3][c] - ox) * rx, y0 = (N->b[1][c] - oy) * ry, y1 = (N->b[4][c] - oy) * ry, z0 = (N->b[2][c] - oz) * rz, z1 = (N->b[5][c] - oz) * rz; \
  const float a = max(max(min(x0, x1), min(y0, y1)), max(min(z0, z1), 0.0f)), b = min(min(max(x0, x1), max(y0, y1)), min(max(z0, z1), tmax));
#pragma ignore warning(perf)
export void packet_closest(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n) {
  uniform int32 stack[256]; uniform float key[256]; float tn[256];
  for (uniform int k = 0; k < n; k += programCount) {
    LOAD
    #pragma ignore warning(perf)
    float tmax = on ? R.t[i] : -1.0f; int best = -1; float bu = 0, bv = 0;
    for (uniform int s = 0; s < nb; s++) {
      const uniform Bvh *uniform B = &bvh[s]; if (B->root == EMPTY) continue; uniform int sp = 1; stack[0] = B->root; tn[0] = 0;
      while (sp > 0) {
        sp--; const bool go = tn[sp] <= tmax; const uniform int few = popcnt((uniform int32)packmask(go)); if (few == 0) continue; const uniform int32 cur = stack[sp];
        if (few <= FEW) {
          uniform unsigned int m = packmask(go);
          while (m != 0) { const uniform int l = count_trailing_zeros((uniform int32)m); m &= m - 1; uniform float hit[3]; hit[0] = extract(tmax, l); hit[1] = extract(bu, l); hit[2] = extract(bv, l); uniform int32 b = extract(best, l); one_closest(B, cur, R, extract(i, l), hit, b); tmax = insert(tmax, l, hit[0]); bu = insert(bu, l, hit[1]); bv = insert(bv, l, hit[2]); best = insert(best, l, b); }
          continue;
        }
        if (cur >= 0) {
          const uniform Node8 *uniform N = &B->nodes[cur]; const uniform int base = sp;
          for (uniform int c = 0; c < 8; c++) {
            if (N->child[c] == EMPTY) continue; SLAB(c)
            const bool h = a <= b * 1.0000004f; if (none(h)) continue; const float q = h ? a : 1e30f; const uniform float m = reduce_min(q); uniform int p = sp++;
            while (p > base && key[p - 1] < m) { key[p] = key[p - 1]; stack[p] = stack[p - 1]; tn[p] = tn[p - 1]; p--; }
            key[p] = m; stack[p] = N->child[c]; tn[p] = q;
          }
        } else {
          const uniform Tri8 *uniform T = &B->tris[~cur];
          for (uniform int j = 0; j < 8; j++) { if (T->prim[j] < 0) break; float t, u, v; if (tri1(T, j, ox, oy, oz, dx, dy, dz, tmax, t, u, v)) { tmax = t; best = T->prim[j]; bu = u; bv = v; } }
        }
      }
    }
    #pragma ignore warning(perf)
    if (on) { R.t[i] = tmax; R.prim[i] = best; R.u[i] = bu; R.v[i] = bv; }
  }
}
export void packet_any(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n, uniform int32 blocked[]) {
  uniform int32 stack[256]; uniform unsigned int who[256];
  for (uniform int k = 0; k < n; k += programCount) {
    LOAD
    #pragma ignore warning(perf)
    float tmax = on ? R.t[i] : -1.0f; int hit = 0;                              // a ray that is blocked gets tmax -1: it opens no more boxes
    for (uniform int s = 0; s < nb && any(tmax > 0); s++) {
      const uniform Bvh *uniform B = &bvh[s]; if (B->root == EMPTY) continue; uniform int sp = 1; stack[0] = B->root; who[0] = packmask(tmax > 0);
      while (sp > 0) {
        const uniform int32 cur = stack[--sp]; uniform unsigned int m = who[sp] & packmask(tmax > 0); if (m == 0) continue;
        if (popcnt((uniform int32)m) <= FEW) { while (m != 0) { const uniform int l = count_trailing_zeros((uniform int32)m); m &= m - 1; if (one_any(B, cur, R, extract(i, l))) { hit = insert(hit, l, 1); tmax = insert(tmax, l, -1.0f); } } continue; }
        if (cur >= 0) { const uniform Node8 *uniform N = &B->nodes[cur]; for (uniform int c = 0; c < 8; c++) { if (N->child[c] == EMPTY) continue; SLAB(c) const uniform unsigned int w = packmask(a <= b * 1.0000004f); if (w != 0) { stack[sp] = N->child[c]; who[sp++] = w; } } }
        else {
          const uniform Tri8 *uniform T = &B->tris[~cur];
          for (uniform int j = 0; j < 8; j++) { if (T->prim[j] < 0) break; if (T->mask[j] == 0) continue; float t, u, v; if (tri1(T, j, ox, oy, oz, dx, dy, dz, tmax, t, u, v)) { hit = 1; tmax = -1; } }
          if (none(tmax > 0)) break;
        }
      }
    }
    #pragma ignore warning(perf)
    if (on) blocked[i] = hit;
  }
}
