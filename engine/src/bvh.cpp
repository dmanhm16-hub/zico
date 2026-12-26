// Binned surface-area tree, built in parallel, then folded to eight children per node.
#include "engine.h"
#include <atomic>
#include <cmath>
#include <cstring>
#include <limits>
namespace rt {
namespace {
constexpr float INF = std::numeric_limits<float>::infinity();
struct Box { float lo[3] = {INF, INF, INF}, hi[3] = {-INF, -INF, -INF}; void add(const float *a, const float *b) { for (int k = 0; k < 3; k++) { lo[k] = std::min(lo[k], a[k]); hi[k] = std::max(hi[k], b[k]); } } void add(const Box &b) { add(b.lo, b.hi); } float area() const { const float x = hi[0] - lo[0], y = hi[1] - lo[1], z = hi[2] - lo[2]; return x < 0 ? 0 : x * y + y * z + z * x; } };
struct Ref { float lo[3]; int id; float hi[3]; int pad; };
struct Bin2 { Box b; int l = -1, r = -1, first = 0, n = 0; };
constexpr int BINS = 16, LEAF = 8;
struct Builder {
  vec<Ref> ref; vec<Bin2> node; std::atomic<int> used{0};
  int make() { return used++; }
  // splits [a, b); returns the middle, or -1 for a leaf
  int split(int a, int b, const Box &bb) {
    const int n = b - a; if (n <= LEAF) return -1; Box c; for (int i = a; i < b; i++) { float m[3]; for (int k = 0; k < 3; k++) m[k] = ref[i].lo[k] + ref[i].hi[k]; c.add(m, m); }
    Box bin[3][BINS]; int cnt[3][BINS] = {}; float sc[3]; for (int k = 0; k < 3; k++) { const float e = c.hi[k] - c.lo[k]; sc[k] = e > 1e-9f ? BINS * .9999f / e : 0; }
    for (int i = a; i < b; i++) for (int k = 0; k < 3; k++) if (sc[k] > 0) { const int q = std::min(BINS - 1, int((ref[i].lo[k] + ref[i].hi[k] - c.lo[k]) * sc[k])); bin[k][q].add(ref[i].lo, ref[i].hi); cnt[k][q]++; }
    float best = INF; int bk = -1, bq = 0;
    for (int k = 0; k < 3; k++) if (sc[k] > 0) { float ra[BINS]; int rn[BINS]; Box r; int m = 0; for (int q = BINS - 1; q > 0; q--) { r.add(bin[k][q]); m += cnt[k][q]; ra[q] = r.area(); rn[q] = m; } Box l; m = 0; for (int q = 1; q < BINS; q++) { l.add(bin[k][q - 1]); m += cnt[k][q - 1]; if (!m || !rn[q]) continue; const float s = l.area() * ((m + 7) >> 3) + ra[q] * ((rn[q] + 7) >> 3); if (s < best) { best = s; bk = k; bq = q; } } }
    (void)bb; if (bk < 0) return a + n / 2;                                    // all centres in one spot
    int i = a, j = b - 1; while (i <= j) { const int q = std::min(BINS - 1, int((ref[i].lo[bk] + ref[i].hi[bk] - c.lo[bk]) * sc[bk])); if (q < bq) i++; else std::swap(ref[i], ref[j--]); } return i == a || i == b ? a + n / 2 : i;
  }
  int leaf(int a, int b, const Box &bb) { const int id = make(); node[id].b = bb; node[id].first = a; node[id].n = b - a; return id; }
  Box bound(int a, int b) { Box x; for (int i = a; i < b; i++) x.add(ref[i].lo, ref[i].hi); return x; }
  int go(int a, int b) { const Box bb = bound(a, b); const int m = split(a, b, bb); if (m < 0) return leaf(a, b, bb); const int id = make(); node[id].b = bb; const int l = go(a, m), r = go(m, b); node[id].l = l; node[id].r = r; return id; }
};
}
void Tree::build(const Tri *t, int n, int first, const uint8_t *casts) {
  nodes.clear(); tris.clear(); root = 0x7fffffff; if (n <= 0) return; Builder B; B.ref.resize(n); B.node.resize(2 * (size_t)n + 2);
  parallel(n, 16384, [&](int a, int b, int) { for (int i = a; i < b; i++) { Box x; for (int k = 0; k < 3; k++) x.add(t[i].p + 3 * k, t[i].p + 3 * k); memcpy(B.ref[i].lo, x.lo, 12); memcpy(B.ref[i].hi, x.hi, 12); B.ref[i].id = i; } });
  struct Job { int a, b, parent, side; }; std::vector<Job> open{{0, n, -1, 0}}, jobs; const int big = std::max(4096, n / 48); int top = -1;
  while (!open.empty()) {                                                      // upper levels: one wave of nodes at a time
    std::vector<Job> next(open.size() * 2, Job{0, 0, 0, 0}); std::vector<char> small(open.size(), 0); std::vector<int> ids(open.size(), -1);
    parallel((int)open.size(), 1, [&](int a, int b, int) { for (int i = a; i < b; i++) { const Job j = open[i]; if (j.b - j.a <= big) { small[i] = 1; continue; } const Box bb = B.bound(j.a, j.b); const int m = B.split(j.a, j.b, bb), id = B.make(); B.node[id].b = bb; ids[i] = id; next[2 * i] = {j.a, m, id, 0}; next[2 * i + 1] = {m, j.b, id, 1}; } });
    std::vector<Job> keep; for (size_t i = 0; i < open.size(); i++) { if (small[i]) { jobs.push_back(open[i]); continue; } if (open[i].parent < 0) top = ids[i]; else (open[i].side ? B.node[open[i].parent].r : B.node[open[i].parent].l) = ids[i]; keep.push_back(next[2 * i]); keep.push_back(next[2 * i + 1]); }
    open.swap(keep);
  }
  parallel((int)jobs.size(), 1, [&](int a, int b, int) { for (int i = a; i < b; i++) { const Job j = jobs[i]; const int id = B.go(j.a, j.b); if (j.parent < 0) top = id; else (j.side ? B.node[j.parent].r : B.node[j.parent].l) = id; } });
  // ---- fold ----
  nodes.reserve(n / 8 + 16); tris.reserve(n / 4 + 16);
  auto emit = [&](const Bin2 &q) { ispc::Tri8 T; memset(&T, 0, sizeof T); for (int j = 0; j < 8; j++) T.prim[j] = -1; for (int j = 0; j < q.n; j++) { const int id = B.ref[q.first + j].id; const float *p = t[id].p; for (int k = 0; k < 3; k++) { T.v0[k][j] = p[k]; T.e1[k][j] = p[3 + k] - p[k]; T.e2[k][j] = p[6 + k] - p[k]; } T.prim[j] = first + id; T.mask[j] = casts[t[id].mat]; } tris.push_back(T); return ~int(tris.size() - 1); };
  struct Fold { int bin, node; }; if (B.node[top].l < 0) { root = emit(B.node[top]); return; }
  std::vector<Fold> st; nodes.emplace_back(); root = 0; st.push_back({top, 0});
  while (!st.empty()) {
    const Fold f = st.back(); st.pop_back(); int ch[8], c = 2; ch[0] = B.node[f.bin].l; ch[1] = B.node[f.bin].r;
    while (c < 8) { int w = -1; float a = -1; for (int i = 0; i < c; i++) if (B.node[ch[i]].l >= 0 && B.node[ch[i]].b.area() > a) { a = B.node[ch[i]].b.area(); w = i; } if (w < 0) break; const int q = ch[w]; ch[w] = B.node[q].l; ch[c++] = B.node[q].r; }
    ispc::Node8 N; memset(&N, 0, sizeof N);
    for (int i = 0; i < 8; i++) { for (int k = 0; k < 3; k++) { N.b[k][i] = i < c ? B.node[ch[i]].b.lo[k] : INF; N.b[3 + k][i] = i < c ? B.node[ch[i]].b.hi[k] : -INF; } N.child[i] = 0x7fffffff; if (i >= c) continue; if (B.node[ch[i]].l < 0) N.child[i] = emit(B.node[ch[i]]); else { N.child[i] = (int)nodes.size(); nodes.emplace_back(); st.push_back({ch[i], N.child[i]}); } }
    nodes[f.node] = N;
  }
}
}
