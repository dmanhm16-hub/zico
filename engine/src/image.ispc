// After the paths: remove the grain (edge-aware wavelet filter), add glow, map to screen colours.
#include "shared.isph"
static inline float lum3(float r, float g, float b) { return r * .2126f + g * .7152f + b * .0722f; }
#define BORD 32
// Buffers here are padded by BORD pixels on every side; P = padded width.
export void gather_inputs(const uniform Film &F, uniform float spp, uniform int y, uniform float ir[], uniform float ig[], uniform float ib[], uniform float va[], uniform float nx[], uniform float ny[], uniform float nz[], uniform float zz[]) {
  const uniform int P = F.w + 2 * BORD; const uniform int64 A = (uniform int64)F.w * F.h; const uniform int64 row = (uniform int64)y * F.w; const uniform int64 o = (uniform int64)(y + BORD) * P + BORD; const uniform float k = 1 / spp;
  foreach (x = 0 ... F.w) {
    const uniform float e = 1e-3f; const float ar = max(F.alb[row + x] * k, e); const float ag = max(F.alb[row + A + x] * k, e); const float ab = max(F.alb[row + 2 * A + x] * k, e);
    const float r = F.rad[row + x] * k; const float g = F.rad[row + A + x] * k; const float b = F.rad[row + 2 * A + x] * k; const float l = lum3(r, g, b); const float al = lum3(ar, ag, ab);
    ir[o + x] = r / ar; ig[o + x] = g / ag; ib[o + x] = b / ab; va[o + x] = max(F.var[row + x] * k - l * l, 0.0f) / max(spp - 1, 1.0f) / (al * al);
    const float a = F.nrm[row + x]; const float c = F.nrm[row + A + x]; const float d = F.nrm[row + 2 * A + x]; const float q = rsqrt(max(a * a + c * c + d * d, 1e-12f)); nx[o + x] = a * q; ny[o + x] = c * q; nz[o + x] = d * q; zz[o + x] = F.z[row + x] * k;
  }
}
export void despeckle_row(uniform int w, uniform int y, const uniform float ir[], const uniform float ig[], const uniform float ib[], uniform float oR[], uniform float og[], uniform float ob[], const uniform float va[], uniform float vo[]) {
  const uniform int P = w + 2 * BORD; const uniform int64 o = (uniform int64)(y + BORD) * P + BORD;
  foreach (x = 0 ... w) {
    float m1 = 0; float m2 = 0; float v = 0; float wv = 0;
    for (uniform int j = -1; j <= 1; j++) for (uniform int i = -1; i <= 1; i++) { if (i == 0 && j == 0) continue; const uniform int64 q = o + j * P + i; const float l = lum3(ir[q + x], ig[q + x], ib[q + x]); m2 = max(m2, min(l, m1)); m1 = max(m1, l); }
    // a handful of samples says little about how noisy one pixel is: ask the neighbourhood
    for (uniform int j = -3; j <= 3; j++) for (uniform int i = -3; i <= 3; i++) { const uniform float g = (4 - abs(i)) * (4 - abs(j)); v += va[o + j * P + i + x] * g; wv += g; }
    const float l = lum3(ir[o + x], ig[o + x], ib[o + x]); const float k = min(1.0f, (m2 * 1.1f + .01f) / max(l, 1e-6f)); oR[o + x] = ir[o + x] * k; og[o + x] = ig[o + x] * k; ob[o + x] = ib[o + x] * k; vo[o + x] = v / wv;
  }
}
export void atrous_row(uniform int w, uniform int y, uniform int step, uniform float sigL, const uniform float ir[], const uniform float ig[], const uniform float ib[], const uniform float va[], const uniform float nx[], const uniform float ny[], const uniform float nz[], const uniform float zz[], uniform float oR[], uniform float og[], uniform float ob[], uniform float vo[]) {
  const uniform int P = w + 2 * BORD; const uniform int64 o = (uniform int64)(y + BORD) * P + BORD; const uniform float K[3] = {.375f, .25f, .0625f};
  foreach (x = 0 ... w) {
    const float r0 = ir[o + x]; const float g0 = ig[o + x]; const float b0 = ib[o + x]; const float v0 = va[o + x]; const float l0 = lum3(r0, g0, b0); const float a0 = nx[o + x]; const float c0 = ny[o + x]; const float d0 = nz[o + x]; const float z0 = zz[o + x];
    if (z0 > 9000) { oR[o + x] = r0; og[o + x] = g0; ob[o + x] = b0; vo[o + x] = v0; }
    else {
      const float gx = min(abs(zz[o + x + 1] - z0), abs(z0 - zz[o + x - 1])); const float gy = min(abs(zz[o + x + P] - z0), abs(z0 - zz[o + x - P])); const float iz = 1 / ((gx + gy) * step * 1.5f + z0 * .004f + 1e-4f); const float il = 1 / (sigL * sqrt(v0) + .004f + .02f * l0);
      const uniform float kc = K[0] * K[0]; float sw = kc; float sr = r0 * kc; float sg = g0 * kc; float sb = b0 * kc; float sv = v0 * kc * kc;
      for (uniform int j = -2; j <= 2; j++) for (uniform int i = -2; i <= 2; i++) {
        if (i == 0 && j == 0) continue; const uniform int64 q = o + (uniform int64)j * step * P + i * step; const float r = ir[q + x]; const float g = ig[q + x]; const float b = ib[q + x];
        float dn = max(0.0f, a0 * nx[q + x] + c0 * ny[q + x] + d0 * nz[q + x]); dn *= dn; dn *= dn; dn *= dn; dn *= dn; dn *= dn;
        const float e = abs(zz[q + x] - z0) * iz + abs(lum3(r, g, b) - l0) * il; const float wt = K[abs(i)] * K[abs(j)] * dn * exp(-e); sw += wt; sr += r * wt; sg += g * wt; sb += b * wt; sv += va[q + x] * wt * wt;
      }
      const float k = 1 / sw; oR[o + x] = sr * k; og[o + x] = sg * k; ob[o + x] = sb * k; vo[o + x] = sv * k * k;
    }
  }
}
export void combine_row(uniform Film &F, uniform float spp, uniform int y, const uniform float ir[], const uniform float ig[], const uniform float ib[], uniform float hdr[]) {
  const uniform int P = F.w + 2 * BORD; const uniform int64 A = (uniform int64)F.w * F.h; const uniform int64 row = (uniform int64)y * F.w; const uniform int64 o = (uniform int64)(y + BORD) * P + BORD; const uniform float k = 1 / spp;
  foreach (x = 0 ... F.w) { hdr[row + x] = ir[o + x] * F.alb[row + x] * k + F.emi[row + x] * k; hdr[row + A + x] = ig[o + x] * F.alb[row + A + x] * k + F.emi[row + A + x] * k; hdr[row + 2 * A + x] = ib[o + x] * F.alb[row + 2 * A + x] * k + F.emi[row + 2 * A + x] * k; }
}
export void raw_row(uniform Film &F, uniform float spp, uniform int y, uniform float hdr[]) { const uniform int64 A = (uniform int64)F.w * F.h; const uniform int64 row = (uniform int64)y * F.w; for (uniform int c = 0; c < 3; c++) foreach (x = 0 ... F.w) hdr[row + c * A + x] = (F.rad[row + c * A + x] + F.emi[row + c * A + x]) / spp; }
// glow: quarter-size bright pass, then two passes of a wide blur
export void bright_row(const uniform float hdr[], uniform int w, uniform int h, uniform int y, uniform float o[]) {
  const uniform int qw = w / 4; const uniform int64 A = (uniform int64)w * h; const uniform int64 B = (uniform int64)qw * (h / 4);
  foreach (x = 0 ... qw) { float c[3];
    for (uniform int k = 0; k < 3; k++) { float s = 0; for (uniform int j = 0; j < 4; j++) for (uniform int i = 0; i < 4; i++) {
      #pragma ignore warning(perf)
      s += min(hdr[k * A + (uniform int64)(y * 4 + j) * w + x * 4 + i], 6.0f); } c[k] = s * .0625f; }
    const float l = lum3(c[0], c[1], c[2]); const float t = clamp((l - 1.0f) / 1.2f, 0.0f, 1.0f); const float g = t * t * (3 - 2 * t); for (uniform int k = 0; k < 3; k++) o[k * B + (uniform int64)y * qw + x] = c[k] * g; }
}
export void blur_row(const uniform float a[], uniform float o[], uniform int w, uniform int h, uniform int y, uniform int r, uniform bool vert) {
  const uniform float s2 = 2 / ((uniform float)r * r) * 1.2f; uniform float K[64]; uniform float sum = 0; for (uniform int i = 0; i <= 2 * r; i++) { K[i] = exp(-(i - r) * (i - r) * s2); sum += K[i]; }
  foreach (x = 0 ... w) { float s = 0; for (uniform int i = -r; i <= r; i++) { if (vert) { const uniform int yy = clamp(y + i, 0, h - 1); s += a[(uniform int64)yy * w + x] * K[i + r]; } else { const int xx = clamp(x + i, 0, w - 1);
    #pragma ignore warning(perf)
    s += a[(uniform int64)y * w + xx] * K[i + r]; } } o[(uniform int64)y * w + x] = s / sum; }
}
static inline float srgb(float v) { v = clamp(v, 0.0f, 1.0f); return v < .0031308f ? v * 12.92f : 1.055f * pow(max(v, 1e-6f), 1 / 2.4f) - .055f; }
// soft background: half-size picture with the size of the blur in the fourth plane
export void half_row(const uniform float hdr[], const uniform float z[], uniform float spp, uniform int w, uniform int h, uniform int y, uniform float focus, uniform float soft, uniform float o[]) {
  const uniform int hw = w / 2; const uniform int64 A = (uniform int64)w * h; const uniform int64 B = (uniform int64)hw * (h / 2);
  foreach (x = 0 ... hw) { const int64 p = (uniform int64)y * 2 * w + x * 2;
    #pragma ignore warning(perf)
    { for (uniform int k = 0; k < 3; k++) o[k * B + (uniform int64)y * hw + x] = min(.25f * (hdr[k * A + p] + hdr[k * A + p + 1] + hdr[k * A + p + w] + hdr[k * A + p + w + 1]), 4.0f); const float d = z[p] / spp / focus; const float t = clamp((d - 1.35f) / 4.15f, 0.0f, 1.0f); o[3 * B + (uniform int64)y * hw + x] = soft * t * t * (3 - 2 * t); } }
}
export void disc_row(const uniform float a[], uniform int w, uniform int h, uniform int y, uniform float o[]) {
  const uniform int64 B = (uniform int64)w * h;
  foreach (x = 0 ... w) { const int64 p = (uniform int64)y * w + x; const float c = a[3 * B + p]; float s[3]; for (uniform int k = 0; k < 3; k++) s[k] = a[k * B + p]; float sw = 1;
    if (c > .02f) for (uniform int i = 0; i < 40; i++) { const uniform float r = sqrt((i + .5f) / 40) * 6; const uniform float t = i * 2.39996f; const int xx = clamp((int)floor(x + cos(t) * r * c + .5f), 0, w - 1); const int yy = clamp((int)floor(y + sin(t) * r * c + .5f), 0, h - 1); const int64 q = (int64)yy * w + xx;
      #pragma ignore warning(perf)
      { const float e = clamp(a[3 * B + q] / (.35f * c), 0.0f, 1.0f); sw += e; for (uniform int k = 0; k < 3; k++) s[k] += a[k * B + q] * e; } }
    for (uniform int k = 0; k < 3; k++) o[k * B + p] = s[k] / sw; o[3 * B + p] = c; }
}
static inline float tap(const uniform float a[], uniform int w, uniform int h, float fx, uniform float fy) {
  fx = clamp(fx, 0.0f, w - 1.001f); const uniform float gy = clamp(fy, 0.0f, h - 1.001f); const int x0 = (int)fx; const float ax = fx - x0; const uniform int y0 = (uniform int)gy; const uniform float ay = gy - y0; const int64 p = (uniform int64)y0 * w + x0;
  #pragma ignore warning(perf)
  return (a[p] * (1 - ax) + a[p + 1] * ax) * (1 - ay) + (a[p + w] * (1 - ax) + a[p + w + 1] * ax) * ay;
}
// glow, soft background, colour grade, neutral tone curve, 8 bits
export void screen_row(const uniform float hdr[], const uniform float g0[], const uniform float g1[], const uniform float dof[], uniform int w, uniform int h, uniform int y, const uniform Look &L, uniform int ch, uniform unsigned int8 out[]) {
  const uniform int64 A = (uniform int64)w * h; const uniform int64 row = (uniform int64)y * w; const uniform int qw = w / 4; const uniform int qh = h / 4; const uniform int64 B = (uniform int64)qw * qh; const uniform int hw = w / 2; const uniform int hh = h / 2; const uniform int64 D = (uniform int64)hw * hh;
  foreach (x = 0 ... w) {
    float c[3]; for (uniform int k = 0; k < 3; k++) c[k] = hdr[row + k * A + x];
    if (L.soft > 0) { const float hx = (x + .5f) * .5f - .5f; const uniform float hy = (y + .5f) * .5f - .5f; const float co = tap(&dof[3 * D], hw, hh, hx, hy); if (co > .06f) { const float l = lum3(c[0], c[1], c[2]); const float t = clamp((co - .06f) / .34f, 0.0f, 1.0f); const float v = clamp((l - 1.15f) / .85f, 0.0f, 1.0f); const float m = t * t * (3 - 2 * t) * (1 - v); for (uniform int k = 0; k < 3; k++) c[k] += (tap(&dof[k * D], hw, hh, hx, hy) - c[k]) * m; } }
    const float qx = (x + .5f) * .25f - .5f; const uniform float qy = (y + .5f) * .25f - .5f; for (uniform int k = 0; k < 3; k++) c[k] += tap(&g0[k * B], qw, qh, qx, qy) * L.glow + tap(&g1[k * B], qw, qh, qx, qy) * L.glowWide;
    float l = lum3(c[0], c[1], c[2]); for (uniform int k = 0; k < 3; k++) c[k] = max(0.0f, l + (c[k] - l) * L.sat);
    const float t0 = clamp(l / .75f, 0.0f, 1.0f); const float t = t0 * t0 * (3 - 2 * t0); c[0] *= .93f + .12f * t; c[1] *= .98f + .03f * t; c[2] *= 1.1f - .16f * t; if (l < 1) for (uniform int k = 0; k < 3; k++) { const float q = min(c[k], 1.0f); c[k] += (c[k] * c[k] * (3 - 2 * q) - c[k]) * .16f; }
    const float vx = ((x + .5f) / w - .5f) * .8f; const uniform float vy = (y + .5f) / h - .5f; const float r0 = clamp((sqrt(vx * vx + vy * vy) - .34f) / .44f, 0.0f, 1.0f); const float vg = (1 - L.vignette * r0 * r0 * (3 - 2 * r0)) * L.exposure; for (uniform int k = 0; k < 3; k++) c[k] *= vg;
    const float m = min(c[0], min(c[1], c[2])); const float of = m < .08f ? m - 6.25f * m * m : .04f; for (uniform int k = 0; k < 3; k++) c[k] -= of; const float p = max(c[0], max(c[1], c[2]));                   // the Khronos neutral curve
    const uniform float st = .76f; const uniform float d = 1 - st; if (p > st) { const float np = 1 - d * d / (p + d - st); const float s = np / p; const float g = 1 - 1 / (.15f * (p - np) + 1); for (uniform int k = 0; k < 3; k++) c[k] = c[k] * s * (1 - g) + np * g; }
    for (uniform int k = 0; k < 3; k++) { const float v = srgb(c[k]) * 255 + .5f;
      #pragma ignore warning(perf)
      out[(row + x) * ch + k] = (unsigned int8)(int)v; }
    if (ch == 4) {
      #pragma ignore warning(perf)
      out[(row + x) * ch + 3] = 255; }
  }
}
