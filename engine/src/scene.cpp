#include "engine.h"
#include <atomic>
#include <chrono>
#include <cmath>
#include <condition_variable>
#include <cstdio>
#include <cstring>
#include <mutex>
#include <stdexcept>
#include <thread>
namespace rt {
double now() { return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count(); }
namespace {
struct Pool {                                                                  // threads that sleep between jobs
  std::vector<std::thread> th; std::mutex m; std::condition_variable go, done; const std::function<void(int, int, int)> *f = nullptr; std::atomic<int> next{0}; int n = 0, grain = 1, gen = 0, busy = 0; bool quit = false; int count;
  Pool() { const char *e = getenv("RT_THREADS"); count = e ? std::max(1, atoi(e)) : std::max(1u, std::thread::hardware_concurrency()); for (int i = 1; i < count; i++) th.emplace_back([this, i] { int seen = 0; for (;;) { { std::unique_lock<std::mutex> l(m); go.wait(l, [&] { return quit || gen != seen; }); if (quit) return; seen = gen; } work(i); std::lock_guard<std::mutex> l(m); if (--busy == 0) done.notify_one(); } }); }
  void work(int w) { for (;;) { const int a = next.fetch_add(grain); if (a >= n) break; (*f)(a, std::min(n, a + grain), w); } }
  void run(int n_, int g, const std::function<void(int, int, int)> &fn) { { std::lock_guard<std::mutex> l(m); f = &fn; n = n_; grain = g; next = 0; busy = count - 1; gen++; } go.notify_all(); work(0); std::unique_lock<std::mutex> l(m); done.wait(l, [&] { return busy == 0; }); }
  ~Pool() { { std::lock_guard<std::mutex> l(m); quit = true; } go.notify_all(); for (auto &t : th) t.join(); }
};
Pool &pool() { static Pool p; return p; }
struct Bytes { const uint8_t *p, *e; void get(void *d, size_t n) { if ((size_t)(e - p) < n) throw std::runtime_error("scene block is too short"); memcpy(d, p, n); p += n; } template <class T> void all(std::vector<T> &v, size_t at, size_t n) { if (n > (size_t)(e - p) / sizeof(T)) throw std::runtime_error("scene block is too short"); v.resize(at + n); if (n) get(v.data() + at, n * sizeof(T)); } };
bool fill(FILE *f, void *p, size_t n) { return fread(p, 1, n, f) == n; }
}
int workers() { return pool().count; }
void parallel(int n, int grain, const std::function<void(int, int, int)> &f) { if (n > 0) pool().run(n, std::max(1, grain), f); }
Scene::Scene() { for (int i = 0; i < 256; i++) { const float v = i / 255.f; lin[i] = v <= .04045f ? v / 12.92f : std::pow((v + .055f) / 1.055f, 2.4f); } }
void Scene::texture(int id, const uint8_t *p, size_t n) {
  Bytes r{p, p + n}; int32_t q[3]; r.get(q, sizeof q); if (id < 0 || id > 65535 || q[0] < 1 || q[1] < 1 || q[0] > 8192 || q[1] > 8192) throw std::runtime_error("bad texture"); if ((int)tex.size() <= id) tex.resize(id + 1, ispc::Tex{}); ispc::Tex &T = tex[id];
  size_t need = 0; int lv = 0; for (int x = q[0], y = q[1];; x = std::max(1, x / 2), y = std::max(1, y / 2)) { need += (size_t)x * y; lv++; if (x == 1 && y == 1) break; }
  if (T.w != q[0] || T.h != q[1]) { if (texel.size() + need > 0x7fffffff) throw std::runtime_error("too many textures"); T.off = (int)texel.size(); texel.resize(texel.size() + need); } T.w = q[0]; T.h = q[1]; T.flags = q[2]; T.levels = lv; r.get(&texel[T.off], (size_t)T.w * T.h * 4);
  for (int a = T.off, x = T.w, y = T.h; x > 1 || y > 1;) {                     // the smaller copies
    const int nw = std::max(1, x / 2), nh = std::max(1, y / 2), b = a + x * y;
    parallel(nh, 64, [&](int j0, int j1, int) { for (int j = j0; j < j1; j++) for (int k = 0; k < nw; k++) { const int y0 = std::min(2 * j, y - 1) * x, y1 = std::min(2 * j + 1, y - 1) * x, x0 = std::min(2 * k, x - 1), x1 = std::min(2 * k + 1, x - 1); const uint32_t s[4] = {texel[a + y0 + x0], texel[a + y0 + x1], texel[a + y1 + x0], texel[a + y1 + x1]}; uint32_t o = 0; for (int c = 0; c < 32; c += 8) o |= ((((s[0] >> c) & 255) + ((s[1] >> c) & 255) + ((s[2] >> c) & 255) + ((s[3] >> c) & 255) + 2) >> 2) << c; texel[b + j * nw + k] = o; } });
    a = b; x = nw; y = nh; }
}
bool Scene::next(FILE *f) {
  Block b; std::vector<uint8_t> m;
  while (fill(f, &b, sizeof b)) {
    if (b.bytes > (1ull << 32)) throw std::runtime_error("this is not a scene"); m.resize(b.bytes); if (!fill(f, m.data(), m.size())) throw std::runtime_error("the scene breaks off"); Bytes r{m.data(), m.data() + m.size()};
    if (b.kind == 0x54584554) texture((int)b.id, m.data(), m.size());
    else if (b.kind == 0x54415453) { tri.clear(); r.all(tri, 0, m.size() / sizeof(Tri)); still = (int)tri.size(); fresh = true; }
    else if (b.kind == 0x4d415246) {
      int32_t q[4]; r.get(q, sizeof q); w = q[0]; h = q[1]; number = (int)b.id; if (w < 16 || h < 16 || w > 16384 || h > 16384 || q[2] < 1 || q[3] < 0) throw std::runtime_error("bad picture block"); r.get(&look, sizeof look); r.get(&cam, sizeof cam); r.get(&env, sizeof env); mat.clear(); r.all(mat, 0, q[2]); tri.resize(still); r.all(tri, still, q[3]);
      const int nx = (int)tex.size(); for (const auto &t : tri) if (t.mat < 0 || t.mat >= q[2]) throw std::runtime_error("bad material number"); for (const auto &k : mat) for (int x : {k.map, k.nmap, k.emap}) if (x >= nx || (x >= 0 && !tex[x].w)) throw std::runtime_error("bad texture number"); return true;
    } else throw std::runtime_error("this is not a scene");
  }
  return false;
}
void Scene::prepare() {
  const int n = (int)tri.size(); shade.resize(n); auto lum = [](const float *c) { return c[0] * .2126f + c[1] * .7152f + c[2] * .0722f; };
  std::vector<uint8_t> casts(mat.size()); for (size_t i = 0; i < mat.size(); i++) { casts[i] = !(mat[i].flags & 2); mat[i].flags &= ~32; if (lum(mat[i].e) > .4f && mat[i].emap < 0 && !(mat[i].flags & (1 | 4 | 64)) && mat[i].map < 0) mat[i].flags |= 32; }
  const int solid = still + int(std::stable_partition(tri.begin() + still, tri.end(), [&](const Tri &t) { return casts[t.mat] != 0; }) - (tri.begin() + still));   // what throws no shadow gets a tree of its own, which shadow rays skip
  const int from = fresh ? 0 : still; parallel(n - from, 8192, [&](int a0, int b0, int) { for (int i = a0 + from; i < b0 + from; i++) {
    const Tri &t = tri[i]; ispc::TriS &s = shade[i]; memcpy(s.n, t.n, sizeof s.n); memcpy(s.uv, t.uv, sizeof s.uv); memcpy(s.col, t.col, sizeof s.col); s.mat = t.mat; float e1[3], e2[3], g[3]; for (int k = 0; k < 3; k++) { e1[k] = t.p[3 + k] - t.p[k]; e2[k] = t.p[6 + k] - t.p[k]; } g[0] = e1[1] * e2[2] - e1[2] * e2[1]; g[1] = e1[2] * e2[0] - e1[0] * e2[2]; g[2] = e1[0] * e2[1] - e1[1] * e2[0];
    const float l = std::sqrt(g[0] * g[0] + g[1] * g[1] + g[2] * g[2]); for (int k = 0; k < 3; k++) s.ng[k] = l > 0 ? g[k] / l : k == 1; const float u1 = t.uv[2] - t.uv[0], v1 = t.uv[3] - t.uv[1], u2 = t.uv[4] - t.uv[0], v2 = t.uv[5] - t.uv[1], det = u1 * v2 - u2 * v1; const auto &m = mat[t.mat]; const int q = m.map >= 0 ? m.map : m.nmap >= 0 ? m.nmap : m.emap; s.dens = q >= 0 && l > 1e-12f ? std::sqrt(std::fabs(det) * tex[q].w * tex[q].h / l) : 0;
    float tl = 0; for (int k = 0; k < 3; k++) { s.tg[k] = (e1[k] * v2 - e2[k] * v1) * (det < 0 ? -1 : 1); tl += s.tg[k] * s.tg[k]; } if (tl < 1e-24f) { s.tg[0] = std::fabs(s.ng[0]) < .9f; s.tg[1] = s.tg[0] == 0; s.tg[2] = 0; } else for (int k = 0; k < 3; k++) s.tg[k] /= std::sqrt(tl); s.tg[3] = det < 0 ? -1 : 1; } });
  light.clear(); std::vector<double> pw; double sum = 0;
  for (int i = 0; i < n; i++) { const auto &m = mat[tri[i].mat]; if (!(m.flags & 32)) continue; const Tri &t = tri[i]; ispc::Light L{}; for (int k = 0; k < 3; k++) { L.p[k] = t.p[k]; L.e1[k] = t.p[3 + k] - t.p[k]; L.e2[k] = t.p[6 + k] - t.p[k]; L.n[k] = shade[i].ng[k]; L.L[k] = m.e[k]; } const float x = L.e1[1] * L.e2[2] - L.e1[2] * L.e2[1], y = L.e1[2] * L.e2[0] - L.e1[0] * L.e2[2], z = L.e1[0] * L.e2[1] - L.e1[1] * L.e2[0], ar = .5f * std::sqrt(x * x + y * y + z * z); if (ar < 1e-9f) continue; L.pdf = ar; light.push_back(L); pw.push_back(ar * lum(m.e)); sum += pw.back(); }
  const int K = 1 << 17; pick.assign(light.empty() ? 0 : K, 0); if (!light.empty()) { std::vector<int> c(light.size()); size_t j = 0; double acc = pw[0]; for (int i = 0; i < K; i++) { const double x = (i + .5) / K * sum; while (acc < x && j + 1 < light.size()) acc += pw[++j]; pick[i] = (int)j; c[j]++; } for (size_t i = 0; i < light.size(); i++) light[i].pdf = c[i] / (float)K / light[i].pdf; }
  if (fresh) tree[0].build(tri.data(), still, 0, casts.data()); fresh = false; tree[1].build(tri.data() + still, solid - still, still, casts.data()); tree[2].build(tri.data() + solid, n - solid, solid, casts.data());
}
ispc::Scene Scene::view(ispc::Bvh *b) { b[0] = tree[0].view(); b[1] = tree[1].view(); b[2] = tree[2].view(); ispc::Scene s{}; s.bvh = b; s.nbvh = 3; s.nlight = (int)light.size(); s.tri = shade.data(); s.mat = mat.data(); s.tex = tex.data(); s.texel = texel.data(); s.lin = lin; s.light = light.data(); s.pick = pick.data(); s.npick = (int)pick.size(); s.env = &env; s.cam = &cam; return s; }
void draw(Scene &S, const Options &o, std::vector<uint8_t> &rgb, Timing &T) {
  const int w = S.w, h = S.h; const size_t A = (size_t)w * h; ispc::Bvh b[3]; ispc::Scene sc = S.view(b); S.env.maxDepth = o.bounces; static vec<float> buf, hdr; buf.assign(A * 14, 0.f); hdr.resize(A * 3); ispc::Film F{w, h, &buf[0], &buf[3 * A], &buf[6 * A], &buf[9 * A], &buf[12 * A], &buf[13 * A]}; double t0 = now();
  static std::vector<vec<float>> mem; mem.resize(workers()); std::vector<ispc::Stats> st(workers() * 8); const int B = 32, tx = (w + B - 1) / B, ty = (h + B - 1) / B;
  parallel(tx * ty, 1, [&](int a, int e, int k) { if (mem[k].empty()) mem[k].resize(ispc::tile_scratch()); for (int i = a; i < e; i++) { const int x = i % tx * B, y = i / tx * B; ispc::render_tile(sc, F, x, y, std::min(w, x + B), std::min(h, y + B), 0, o.spp, mem[k].data(), st[k * 8]); } });
  for (int k = 0; k < workers(); k++) T.rays += st[k * 8].closest + st[k * 8].any;
  double t1 = now(); T.trace += t1 - t0;
  if (o.denoise) {
    const int BD = 32, P = w + 2 * BD; const size_t N = (size_t)P * (h + 2 * BD); static vec<float> pb; pb.resize(N * 12); float *q[12]; for (int i = 0; i < 12; i++) q[i] = &pb[i * N]; float **c = q, **d = q + 4, **g = q + 8;          // rgb + variance twice, normal + distance
    auto pad = [&](float **v, int n) { parallel(n, 1, [&](int a, int e, int) { for (int i = a; i < e; i++) { float *f = v[i]; for (int y = 0; y < h; y++) { float *r = f + (size_t)(y + BD) * P; for (int x = 0; x < BD; x++) { r[x] = r[BD]; r[BD + w + x] = r[BD + w - 1]; } } for (int y = 0; y < BD; y++) { memcpy(f + (size_t)y * P, f + (size_t)BD * P, P * 4); memcpy(f + (size_t)(BD + h + y) * P, f + (size_t)(BD + h - 1) * P, P * 4); } } }); };
    parallel(h, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::gather_inputs(F, (float)o.spp, y, d[0], d[1], d[2], d[3], g[0], g[1], g[2], g[3]); }); pad(d, 4); pad(g, 4);
    parallel(h, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::despeckle_row(w, y, d[0], d[1], d[2], c[0], c[1], c[2], d[3], c[3]); });
    for (int s = 1; s <= 16; s *= 2) { pad(c, 4); parallel(h, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::atrous_row(w, y, s, o.sigma, c[0], c[1], c[2], c[3], g[0], g[1], g[2], g[3], d[0], d[1], d[2], d[3]); }); std::swap(c, d); }
    parallel(h, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::combine_row(F, (float)o.spp, y, c[0], c[1], c[2], hdr.data()); });
  } else parallel(h, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::raw_row(F, (float)o.spp, y, hdr.data()); });
  double t2 = now(); T.clean += t2 - t1; const int qw = w / 4, qh = h / 4, hw = w / 2, hh = h / 2; const size_t Q = (size_t)qw * qh; static vec<float> g0, g1, g2, d0, d1; g0.resize(Q * 3); g1.resize(Q * 3); g2.resize(Q * 3); parallel(qh, 8, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::bright_row(hdr.data(), w, h, y, g0.data()); });
  auto blur = [&](vec<float> &src, vec<float> &dst, int r) { for (int k = 0; k < 3; k++) { parallel(qh, 8, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::blur_row(&src[k * Q], &g1[k * Q], qw, qh, y, r, false); }); parallel(qh, 8, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::blur_row(&g1[k * Q], &dst[k * Q], qw, qh, y, r, true); }); } };
  blur(g0, g0, 8); blur(g0, g2, 28); d0.resize((size_t)hw * hh * 4); d1.resize((size_t)hw * hh * 4);
  if (S.look.soft > 0) { parallel(hh, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::half_row(hdr.data(), F.z, (float)o.spp, w, h, y, S.look.focus, S.look.soft, d0.data()); }); parallel(hh, 8, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::disc_row(d0.data(), hw, hh, y, d1.data()); }); }
  rgb.resize(A * o.channels); parallel(h, 16, [&](int a, int e, int) { for (int y = a; y < e; y++) ispc::screen_row(hdr.data(), g0.data(), g2.data(), d1.data(), w, h, y, S.look, o.channels, rgb.data()); }); T.screen += now() - t2;
}
}
