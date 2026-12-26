// Wavefront path tracing: whole batches of paths are shaded 16 at a time, trace.ispc answers the rays.
#include "shared.isph"
#define INVPI 0.31830989f
typedef float<3> F3; typedef float<2> F2;
extern "C" void trace_closest(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n);
extern "C" void trace_any(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n, uniform int32 blocked[]);
extern "C" void packet_closest(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n);
extern "C" void packet_any(const uniform Bvh bvh[], uniform int nb, uniform Rays &R, const uniform int32 idx[], uniform int n, uniform int32 blocked[]);
static inline F3 f3(float x, float y, float z) { F3 r = {x, y, z}; return r; }
static inline F3 f3(float x) { F3 r = {x, x, x}; return r; }
static inline float dot(F3 a, F3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static inline F3 cross(F3 a, F3 b) { return f3(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
static inline F3 norm(F3 a) { return a * rsqrt(max(dot(a, a), 1e-20f)); }
static inline F3 mix(F3 a, F3 b, float k) { return a + (b - a) * k; }
static inline float mix(float a, float b, float k) { return a + (b - a) * k; }
static inline float lum(F3 c) { return dot(c, f3(.2126f, .7152f, .0722f)); }
static inline float sat(float x) { return clamp(x, 0.0f, 1.0f); }
static inline float step3(float a, float b, float x) { const float t = sat((x - a) / (b - a)); return t * t * (3 - 2 * t); }
static inline F3 u3(const uniform float c[3]) { return f3(c[0], c[1], c[2]); }

// ---- random numbers: a low-discrepancy sequence per pixel, shifted by a hash for every dimension ----
static inline unsigned int hash(unsigned int x) { x ^= x >> 16; x *= 0x7feb352du; x ^= x >> 15; x *= 0x846ca68bu; x ^= x >> 16; return x; }
static inline float unit(unsigned int h) { return (h >> 8) * 5.9604645e-8f; }
static inline F2 rnd2(unsigned int px, unsigned int s, unsigned int dim) {
  const unsigned int h = hash(px * 0x9E3779B1u + dim * 0x85EBCA77u); const unsigned int g = hash(h ^ 0x5bd1e995u); F2 r = {unit(h + s * 3242174889u), unit(g + s * 2447445413u)}; return r;
}

// ---- textures ----
static inline F3 texel3(const uniform Scene &S, unsigned int p, bool srgb) {
  const int r = p & 255; const int g = (p >> 8) & 255; const int b = (p >> 16) & 255; if (srgb) return f3(S.lin[r], S.lin[g], S.lin[b]); return f3(r, g, b) * (1.0f / 255);
}
static inline F3 sample(const uniform Scene &S, int id, F2 uv, float foot, float &alpha) {
  const uniform Tex *T = &S.tex[id]; int w = T->w; int h = T->h; int off = T->off; const int fl = T->flags;
  int lv = clamp((int)(log(max(foot, 1.0f)) * 1.4426950f + .5f), 0, T->levels - 1); while (lv > 0) { off += w * h; w = max(w >> 1, 1); h = max(h >> 1, 1); lv--; }
  float u = uv.x; float v = (fl & 4) ? uv.y : 1 - uv.y; if (fl & 2) { u -= floor(u); v -= floor(v); }
  const float x = u * w - .5f; const float y = v * h - .5f; const float fx = floor(x); const float fy = floor(y); const float ax = x - fx; const float ay = y - fy;
  int x0 = (int)fx; int y0 = (int)fy; int x1 = x0 + 1; int y1 = y0 + 1;
  if (fl & 2) { x0 = x0 < 0 ? x0 + w : x0; x1 = x1 >= w ? x1 - w : x1; y0 = y0 < 0 ? y0 + h : y0; y1 = y1 >= h ? y1 - h : y1; }
  x0 = clamp(x0, 0, w - 1); x1 = clamp(x1, 0, w - 1); y0 = clamp(y0, 0, h - 1); y1 = clamp(y1, 0, h - 1);
  #pragma ignore warning(perf)
  const unsigned int a = S.texel[off + y0 * w + x0];
  #pragma ignore warning(perf)
  const unsigned int b = S.texel[off + y0 * w + x1];
  #pragma ignore warning(perf)
  const unsigned int c = S.texel[off + y1 * w + x0];
  #pragma ignore warning(perf)
  const unsigned int d = S.texel[off + y1 * w + x1];
  const bool q = (fl & 1) != 0; const float wa = (1 - ax) * (1 - ay); const float wb = ax * (1 - ay); const float wc = (1 - ax) * ay; const float wd = ax * ay;
  alpha = ((a >> 24) * wa + (b >> 24) * wb + (c >> 24) * wc + (d >> 24) * wd) * (1.0f / 255);
  return texel3(S, a, q) * wa + texel3(S, b, q) * wb + texel3(S, c, q) * wc + texel3(S, d, q) * wd;
}

// ---- surfaces ----
static inline void basis(F3 n, F3 &t, F3 &b) { const float s = n.z >= 0 ? 1.0f : -1.0f; const float a = -1 / (s + n.z); const float c = n.x * n.y * a; t = f3(1 + s * n.x * n.x * a, s * c, -s * n.x); b = f3(c, s + n.y * n.y * a, -n.y); }
static inline F3 schlick(F3 f0, float c) { const float k = 1 - c; const float k2 = k * k; return f0 + (f3(1) - f0) * (k2 * k2 * k); }
static inline float smithL(float c, float a2) { return .5f * (sqrt(1 + a2 * max(1 / max(c * c, 1e-6f) - 1, 0.0f)) - 1); }
struct Surf { F3 n, v, base, f0; float a, metal; };                             // a: roughness squared
static inline F3 brdf(const Surf &s, F3 l) {                                    // times the cosine
  const float nl = dot(s.n, l); if (nl <= 0) return f3(0);
  const float nv = max(dot(s.n, s.v), 1e-3f); const F3 h = norm(l + s.v); const float a2 = s.a * s.a; const float nh = sat(dot(s.n, h)); const float d0 = nh * nh * (a2 - 1) + 1;
  const float D = a2 * INVPI / (d0 * d0); const float G = 1 / (1 + smithL(nl, a2) + smithL(nv, a2)); const F3 F = schlick(s.f0, sat(dot(s.v, h)));
  return (f3(1) - F) * s.base * ((1 - s.metal) * INVPI * nl) + F * (D * G / (4 * nv));
}
// Takes single hues out of a colour. What is left is as bright as before, a little lighter for the dark ones (red, blue).
static inline F3 drained(const uniform Env &E, F3 c, F3 pos) {
  const float hi = max(c.x, max(c.y, c.z)); const float lo = min(c.x, min(c.y, c.z)); const float d = hi - lo; if (d < 1e-5f) return c;
  float h = hi == c.x ? (c.y - c.z) / d : hi == c.y ? 2 + (c.z - c.x) / d : 4 + (c.x - c.y) / d; h = h * 2; if (h < 0) h += 12; const float f = floor(h); const float k = h - f; const int a = ((int)f) % 12; const int b = (a + 1) % 12;
  const F3 q = pos - u3(E.drainP); const float o = step3(E.drainR - E.drainS, E.drainR + E.drainS, sqrt(dot(q, q)));
  #pragma ignore warning(perf)
  const float kin = E.keepIn[a] * (1 - k) + E.keepIn[b] * k;
  #pragma ignore warning(perf)
  const float kout = E.keepOut[a] * (1 - k) + E.keepOut[b] * k;
  return mix(f3(lum(c) * .72f + hi * .28f), c, kin + (kout - kin) * o);
}
static inline F3 sky(const uniform Env &E, F3 d) { return mix(u3(E.skyB), u3(E.skyA), step3(-.02f, .55f, d.y)); }
static inline F3 skyLight(const uniform Env &E, F3 d) { const F3 up = mix(sky(E, d), u3(E.amb), .65f); return mix(u3(E.gnd), up, step3(-.25f, .1f, d.y)) * E.skyK; }

#define NB 4096
export uniform int64 tile_scratch() { return (uniform int64)NB * 48; }          // floats
#define PL(k) (mem + (uniform int64)(k) * NB)
#define PI32(k) ((uniform int32 *uniform)PL(k))
#define ADD3(buf, c) { buf[fp] += (c).x; buf[fp + A] += (c).y; buf[fp + 2 * A] += (c).z; }

// Samples s0..s1 of the tile x0..x1, y0..y1 (at most NB pixels) are added to the film.
export void render_tile(const uniform Scene &S, uniform Film &F, uniform int x0, uniform int y0, uniform int x1, uniform int y1, uniform int s0, uniform int s1, uniform float mem[], uniform Stats &stats) {
  const uniform Env E = *S.env; const uniform Cam C = *S.cam; const uniform int W = x1 - x0; const uniform int N = W * (y1 - y0);
  uniform Rays R = {PL(0), PL(1), PL(2), PL(3), PL(4), PL(5), PL(6), PL(7), PL(8), PI32(9)};                                                     // the paths
  uniform Rays Q0 = {PL(10), PL(11), PL(12), PL(13), PL(14), PL(15), PL(16), NULL, NULL, NULL}; uniform Rays Q1 = {PL(10), PL(11), PL(12), PL(17), PL(18), PL(19), PL(20), NULL, NULL, NULL};   // towards the sun, towards one lamp
  uniform float *uniform tr = PL(21), *uniform tg = PL(22), *uniform tb = PL(23), *uniform ft = PL(24), *uniform ds = PL(25), *uniform ar = PL(26), *uniform ag = PL(27), *uniform ab = PL(28), *uniform br = PL(29), *uniform bg = PL(30), *uniform bb = PL(31), *uniform lr = PL(32), *uniform lg = PL(33), *uniform lb = PL(34);
  uniform int32 *uniform depth = PI32(35), *uniform mir = PI32(36), *uniform act = PI32(37), *uniform nxt = PI32(38), *uniform q0 = PI32(39), *uniform q1 = PI32(40), *uniform blk = PI32(41);
  const uniform int64 A = (uniform int64)F.w * F.h; const uniform float pixAng = 2 * C.ty / F.h; const uniform bool sun = E.sunC[0] + E.sunC[1] + E.sunC[2] > 0;
  for (uniform int s = s0; s < s1; s++) {
    foreach (i = 0 ... N) {
      const int x = x0 + i % W; const int y = y0 + i / W; const unsigned int px = y * F.w + x; const F2 j = rnd2(px, s, 0);
      const float a = (2 * (x + j.x) / F.w - 1) * C.tx; const float b = (1 - 2 * (y + j.y) / F.h) * C.ty; F3 d = u3(C.x) * a + u3(C.y) * b + u3(C.z); F3 o = u3(C.p);
      if (C.lens > 0) { const F2 l = rnd2(px, s, 1); const float r = C.lens * sqrt(l.x); const float th = 2 * PI * l.y; const F3 q = u3(C.x) * (r * cos(th)) + u3(C.y) * (r * sin(th)); d = d * C.focus - q; o = o + q; }
      d = norm(d); R.ox[i] = o.x; R.oy[i] = o.y; R.oz[i] = o.z; R.dx[i] = d.x; R.dy[i] = d.y; R.dz[i] = d.z; tr[i] = 1; tg[i] = 1; tb[i] = 1; ft[i] = pixAng; ds[i] = 0; depth[i] = 0; mir[i] = 1; lr[i] = 0; lg[i] = 0; lb[i] = 0;
    }
    uniform int n = 0; for (uniform int by = 0; by < y1 - y0; by += 4) for (uniform int bx = 0; bx < W; bx += 4) for (uniform int y = by; y < min(by + 4, y1 - y0); y++) for (uniform int x = bx; x < min(bx + 4, W); x++) act[n++] = y * W + x;   // neighbours stay together
    for (uniform int iter = 0; iter < E.maxDepth + 32 && n > 0; iter++) {
      foreach (k = 0 ... n) { const int i = act[k];
        #pragma ignore warning(perf)
        R.t[i] = 1e30f; }
      if (iter == 0) packet_closest(S.bvh, S.nbvh, R, act, n); else trace_closest(S.bvh, S.nbvh, R, act, n); stats.closest += n; uniform int m = 0; uniform int n0 = 0; uniform int n1 = 0; const uniform unsigned int dim = 2 + iter * 40;
      #pragma ignore warning(perf)
      foreach (k = 0 ... n) {
        const int i = act[k]; const F3 o = f3(R.ox[i], R.oy[i], R.oz[i]); const F3 d = f3(R.dx[i], R.dy[i], R.dz[i]); F3 T = f3(tr[i], tg[i], tb[i]); const int dep = depth[i]; const int prim = R.prim[i]; const float t = R.t[i];
        const unsigned int px = (y0 + i / W) * F.w + x0 + i % W; const int64 fp = px; bool go = false; F3 add = f3(0);
        if (prim < 0) {
          if (dep == 0) { const F3 L = sky(E, d) * T; ADD3(F.emi, L); F.z[fp] += 1e4f; ADD3(F.alb, f3(1)); } else add = skyLight(E, d);
        } else {
          const uniform TriS *P = &S.tri[prim]; const uniform Mat *M = &S.mat[P->mat]; const int fl = M->flags; const float u = R.u[i]; const float v = R.v[i]; const float w = 1 - u - v; const F3 pos = o + d * t; const float dist = ds[i] + t;
          F3 ng = f3(P->ng[0], P->ng[1], P->ng[2]); F3 n0v = norm(f3(P->n[0] * w + P->n[3] * u + P->n[6] * v, P->n[1] * w + P->n[4] * u + P->n[7] * v, P->n[2] * w + P->n[5] * u + P->n[8] * v)); if (dot(ng, d) > 0) ng = f3(0) - ng; if (dot(n0v, ng) < 0) n0v = f3(0) - n0v;
          F2 uv = {P->uv[0] * w + P->uv[2] * u + P->uv[4] * v, P->uv[1] * w + P->uv[3] * u + P->uv[5] * v}; const float foot = P->dens * ft[i] * dist / max(-dot(ng, d), .15f);
          F3 base = f3(M->c[0], M->c[1], M->c[2]); F3 em = f3(M->e[0], M->e[1], M->e[2]); float op = M->opacity; float al = 1;
          if (fl & 16) { const unsigned int a = P->col[0]; const unsigned int b = P->col[1]; const unsigned int c = P->col[2]; base = base * (texel3(S, a, true) * w + texel3(S, b, true) * u + texel3(S, c, true) * v); }
          if (M->map >= 0) { base = base * sample(S, M->map, uv, foot, al); if ((fl & 68) || M->cutoff > 0) op *= al; }
          if (M->emap >= 0) { float q; em = em * sample(S, M->emap, uv, foot, q); }
          if (E.drain > 0 && !(fl & 1024)) { base = drained(E, base, pos); if (em.x + em.y + em.z > 0) em = drained(E, em, pos); }
          const F2 r0 = rnd2(px, s, dim); bool pass = (fl & 4) && r0.x >= op;
          if (dep == 0 && (fl & 5) == 5 && op < .98f) { float fog = 0; if (!(fl & 8)) fog = step3(E.fogN, E.fogF, dist); const F3 q = T * mix(base, u3(E.fogC), fog) * op; ADD3(F.emi, q); T = T * (1 - op); pass = true; }   // mist and smoke, without chance
          if (M->cutoff > 0) pass = op < M->cutoff;
          if (dep == 0 && (fl & 384)) { const bool front = dot(f3(P->ng[0], P->ng[1], P->ng[2]), d) < 0; if (front ? (fl & 256) != 0 : (fl & 128) != 0) pass = true; }
          if (fl & 64) { const F3 q = T * base * op; if (dep == 0) { ADD3(F.emi, q); } else if (mir[i]) add = base * op; pass = true; }
          if (E.cut > -90) em = em * step3(E.cut - 2, E.cut + 2, pos.z);
          if (pass) { go = true; R.ox[i] = pos.x; R.oy[i] = pos.y; R.oz[i] = pos.z; ds[i] = dist; }
          else {
            if (dep == 0 && !(fl & 8)) { const float fog = step3(E.fogN, E.fogF, dist); const F3 q = T * u3(E.fogC) * fog; ADD3(F.emi, q); T = T * (1 - fog); }
            if (dep == 0) { F.z[fp] += dist; ADD3(F.nrm, n0v); }
            if (fl & 1) { const F3 q = T * base; if (dep == 0) { ADD3(F.emi, q); ADD3(F.alb, f3(1)); } else add = base; }
            else {
              Surf sf; sf.v = f3(0) - d; sf.n = n0v;
              if (M->nmap >= 0) {
                float q; const F3 b = sample(S, M->nmap, uv, foot, q) * 2 - f3(1); const F3 tg0 = f3(P->tg[0], P->tg[1], P->tg[2]); const F3 tx = norm(tg0 - n0v * dot(n0v, tg0)); const F3 ty = cross(n0v, tx) * P->tg[3];
                const F3 nn = norm(tx * (b.x * M->nscale) + ty * (b.y * M->nscale) + n0v * b.z); if (dot(nn, sf.v) > .02f) sf.n = nn;
              }
              const float nv = max(dot(sf.n, sf.v), 1e-3f); if (M->sheen > 0) base = base + f3(M->sc[0], M->sc[1], M->sc[2]) * (M->sheen * pow(1 - sat(nv), M->sp));
              base = f3(min(base.x, .96f), min(base.y, .96f), min(base.z, .96f)); sf.base = base; sf.metal = M->metal; sf.f0 = mix(f3(.04f), base, sf.metal); float r1st = M->rough;
              if ((fl & 512) && E.wet > 0) { const float pd = step3(-.25f, .75f, sin(pos.x * .55f + 1.3f * sin(pos.z * .4f)) * sin(pos.z * .47f + sin(pos.x * .3f)) + .35f * sin(pos.x * 1.7f + pos.z * 1.3f)); const float k = E.wet * (.6f + .4f * pd); r1st = mix(r1st, .07f, k); sf.n = norm(mix(sf.n, n0v, k * .9f)); base = base * (1 - .75f * k); sf.base = base; sf.f0 = f3(.04f + .4f * k); }
              const float rough = dep > 0 && !mir[i] ? max(r1st, .5f) : r1st; sf.a = max(rough * rough, .015f);
              if (dep == 0) { const F3 q = f3(max(base.x, .04f), max(base.y, .04f), max(base.z, .04f)); ADD3(F.alb, q); const F3 g = em * T; ADD3(F.emi, g); } else if (mir[i] || !(fl & 32)) add = em;
              { const F3 q = base * u3(E.flat); if (dep == 0) { const F3 g = q * T; ADD3(F.rad, g); } else add = add + q; }
              const F3 off = pos + ng * (1e-3f + 2e-4f * t); Q0.ox[i] = off.x; Q0.oy[i] = off.y; Q0.oz[i] = off.z;
              float ws = 0; F3 pk = f3(0); F3 pl = f3(0); float pd = 0; float r1 = rnd2(px, s, dim + 2).x;
              if (sun) {                                                       // sunlight, with a soft edge
                const F2 r = rnd2(px, s, dim + 1); F3 sx; F3 sy; const F3 sd = u3(E.sunD); basis(sd, sx, sy); const float q = E.sunR * sqrt(r.x); const F3 l = norm(sd + sx * (q * cos(2 * PI * r.y)) + sy * (q * sin(2 * PI * r.y)));
                if (dot(l, ng) > 0) { const F3 c = brdf(sf, l) * u3(E.sunC) * (iter > 0 ? f3(1) : T); if (iter > 0) { const float wt = lum(c); if (wt > 0) { ws = wt; pk = c * (1 / wt); pl = l; pd = 1e30f; } } else if (c.x + c.y + c.z > 0) { Q0.dx[i] = l.x; Q0.dy[i] = l.y; Q0.dz[i] = l.z; Q0.t[i] = 1e30f; ar[i] = c.x; ag[i] = c.y; ab[i] = c.z; n0 += packed_store_active(&q0[n0], i); } }
              }
              // one lamp out of several candidates; after the first hit the sun is one of them
              for (uniform int j = 0; j < 2; j++) if (E.ptR[j] > 0) {
                const F3 q = u3(E.ptP[j]) - pos; const float dd = sqrt(dot(q, q)); const F3 l = q * (1 / max(dd, 1e-4f)); const float g = dd / E.ptR[j]; const float g4 = g * g * g * g; const float win = sat(1 - g4);
                const F3 c = brdf(sf, l) * u3(E.ptC[j]) * (win * win * pow(max(dd, .1f), -1.4f)); const float wt = dot(l, ng) > 0 ? lum(c) : 0.0f;
                if (wt > 0) { ws += wt; const float pr = wt / ws; if (r1 < pr) { pk = c * (1 / wt); pl = l; pd = max(dd - .6f, .05f); r1 = r1 / pr; } else r1 = (r1 - pr) / (1 - pr); }
              }
              if (E.fillC[0] + E.fillC[1] + E.fillC[2] > 0) {
                const F2 r = rnd2(px, s, dim + 30); F3 sx; F3 sy; const F3 sd = u3(E.fillD); basis(sd, sx, sy); const float q = E.fillR * sqrt(r.x); const F3 l = norm(sd + sx * (q * cos(2 * PI * r.y)) + sy * (q * sin(2 * PI * r.y))); const F3 c = brdf(sf, l) * u3(E.fillC); const float wt = dot(l, ng) > 0 ? lum(c) : 0.0f;
                if (wt > 0) { ws += wt; const float pr = wt / ws; if (r1 < pr) { pk = c * (1 / wt); pl = l; pd = 1e30f; r1 = r1 / pr; } else r1 = (r1 - pr) / (1 - pr); }
              }
              if (S.nlight > 0) { const uniform int J = iter == 0 ? 8 : 3; for (uniform int j = 0; j < J; j++) {
                const F2 r = rnd2(px, s, dim + 3 + j * 2); const F2 h = rnd2(px, s, dim + 4 + j * 2); const uniform Light *G = &S.light[S.pick[min((int)(h.x * S.npick), S.npick - 1)]]; const float su = sqrt(r.x); const float a = 1 - su; const float b = r.y * su;
                const F3 q = f3(G->p[0] + G->e1[0] * a + G->e2[0] * b, G->p[1] + G->e1[1] * a + G->e2[1] * b, G->p[2] + G->e1[2] * a + G->e2[2] * b) - pos; const float d2 = max(dot(q, q), 1e-3f); const float dd = sqrt(d2); const F3 l = q * (1 / dd); const float cl = abs(l.x * G->n[0] + l.y * G->n[1] + l.z * G->n[2]);
                const F3 c = brdf(sf, l) * f3(G->L[0], G->L[1], G->L[2]) * (cl / (d2 * G->pdf * J)); const float wt = dot(l, ng) > 0 ? lum(c) : 0.0f;
                if (wt > 0) { ws += wt; const float pr = wt / ws; if (r1 < pr) { pk = c * (1 / wt); pl = l; pd = dd; r1 = r1 / pr; } else r1 = (r1 - pr) / (1 - pr); }
              } }
              if (ws > 0) { F3 c = pk * T * ws; if (dep > 0) c = c * min(1.0f, E.clampL / max(lum(c), 1e-6f)); Q1.dx[i] = pl.x; Q1.dy[i] = pl.y; Q1.dz[i] = pl.z; Q1.t[i] = pd * .998f - .01f; br[i] = c.x; bg[i] = c.y; bb[i] = c.z; n1 += packed_store_active(&q1[n1], i); }
              if (dep + 1 < E.maxDepth) {                                      // where the light came from before
                const F3 Fr = schlick(sf.f0, nv); const float ps = clamp(lum(Fr) / (lum(Fr) + lum(base) * (1 - sf.metal) + 1e-4f), .08f, .96f); const F2 r = rnd2(px, s, dim + 24); const float c0 = rnd2(px, s, dim + 25).x; F3 tx; F3 ty; basis(sf.n, tx, ty); F3 l;
                if (c0 < ps) {
                  const F3 ve = norm(f3(dot(sf.v, tx) * sf.a, dot(sf.v, ty) * sf.a, nv)); const float len = ve.x * ve.x + ve.y * ve.y; F3 T1 = f3(1, 0, 0); if (len > 0) T1 = f3(-ve.y, ve.x, 0) * rsqrt(len); const F3 T2 = cross(ve, T1);
                  const float q = sqrt(r.x); const float ph = 2 * PI * r.y; const float p1 = q * cos(ph); const float ss = .5f * (1 + ve.z); const float p2 = (1 - ss) * sqrt(max(0.0f, 1 - p1 * p1)) + ss * q * sin(ph);
                  const F3 nh = T1 * p1 + T2 * p2 + ve * sqrt(max(0.0f, 1 - p1 * p1 - p2 * p2)); const F3 hh = norm(f3(nh.x * sf.a, nh.y * sf.a, max(nh.z, 1e-6f))); const F3 h = tx * hh.x + ty * hh.y + sf.n * hh.z; l = h * (2 * dot(sf.v, h)) - sf.v;
                  const float nl = dot(sf.n, l); const float a2 = sf.a * sf.a; T = T * schlick(sf.f0, sat(dot(sf.v, h))) * ((1 + smithL(nv, a2)) / (1 + smithL(nv, a2) + smithL(nl, a2)) / ps); go = nl > 0 && dot(l, ng) > 0; mir[i] = rough < .3f ? 1 : 0; ft[i] = max(ft[i], sf.a * .5f);
                } else { const float q = sqrt(r.x); l = tx * (q * cos(2 * PI * r.y)) + ty * (q * sin(2 * PI * r.y)) + sf.n * sqrt(max(0.0f, 1 - r.x)); T = T * base * (f3(1) - Fr) * ((1 - sf.metal) / (1 - ps)); go = dot(l, ng) > 0; mir[i] = 0; ft[i] = .25f; }
                if (dep > 0) { const float q = min(.95f, max(T.x, max(T.y, T.z))); if (rnd2(px, s, dim + 26).x >= q) go = false; else T = T * (1 / q); }
                R.ox[i] = off.x; R.oy[i] = off.y; R.oz[i] = off.z; R.dx[i] = l.x; R.dy[i] = l.y; R.dz[i] = l.z; ds[i] = 0; depth[i] = dep + 1;
              }
            }
          }
        }
        if (dep > 0) { const F3 c = add * f3(tr[i], tg[i], tb[i]); const float k = min(1.0f, E.clampL / max(lum(c), 1e-6f)); lr[i] += c.x * k; lg[i] += c.y * k; lb[i] += c.z * k; }
        tr[i] = T.x; tg[i] = T.y; tb[i] = T.z;
        if (go) m += packed_store_active(&nxt[m], i);
      }
      if (n0 > 0) { packet_any(S.bvh, S.nbvh - 1, Q0, q0, n0, blk); stats.any += n0;
        #pragma ignore warning(perf)
        foreach (k = 0 ... n0) { const int i = q0[k]; if (blk[i] == 0) { lr[i] += ar[i]; lg[i] += ag[i]; lb[i] += ab[i]; } } }
      if (n1 > 0) { if (iter == 0) packet_any(S.bvh, S.nbvh - 1, Q1, q1, n1, blk); else trace_any(S.bvh, S.nbvh - 1, Q1, q1, n1, blk); stats.any += n1;
        #pragma ignore warning(perf)
        foreach (k = 0 ... n1) { const int i = q1[k]; if (blk[i] == 0) { lr[i] += br[i]; lg[i] += bg[i]; lb[i] += bb[i]; } } }
      uniform int32 *uniform z = act; act = nxt; nxt = z; n = m;
    }
    #pragma ignore warning(perf)
    foreach (i = 0 ... N) { const int64 fp = (y0 + i / W) * F.w + x0 + i % W; const F3 c = f3(lr[i], lg[i], lb[i]); ADD3(F.rad, c); const float l = lum(c); F.var[fp] += l * l; }
  }
}
