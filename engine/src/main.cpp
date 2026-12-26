// robox-rt scene.rbx -o picture.ppm        one or more pictures from a file
// ... | robox-rt - --rgba -o dir/%05d.raw  pictures as they come down a pipe; prints "done <number> <path>" for each
#include "engine.h"
#include <cstdio>
#include <cstring>
#include <stdexcept>
int main(int c, char **v) try {
  std::string in, out = "out.ppm"; rt::Options o; int runs = 1; bool raw = false;
  for (int i = 1; i < c; i++) { const std::string a = v[i]; auto val = [&] { if (i + 1 >= c) throw std::runtime_error("missing value after " + a); return v[++i]; };
    if (a == "-o") out = val(); else if (a == "--spp") o.spp = std::max(1, atoi(val())); else if (a == "--bounces") o.bounces = std::max(1, atoi(val())); else if (a == "--raw") o.denoise = false; else if (a == "--rgba") { raw = true; o.channels = 4; } else if (a == "--runs") runs = std::max(1, atoi(val())); else if (a == "--sigma") o.sigma = atof(val()); else if (a.size() > 1 && a[0] == '-') throw std::runtime_error("unknown option " + a); else in = a; }
  if (in.empty()) { puts("usage: robox-rt scene.rbx|- [-o out.ppm] [--spp 8] [--bounces 4] [--raw] [--rgba] [--runs 1]"); return 2; }
  FILE *f = in == "-" ? stdin : fopen(in.c_str(), "rb"); if (!f) throw std::runtime_error("cannot open " + in); rt::Scene s; std::vector<uint8_t> px; const size_t pc = out.find('%'); int n = 0;
  for (double t = rt::now(); s.next(f); t = rt::now(), n++) {
    const double t1 = rt::now(); s.prepare(); const double t2 = rt::now(); fprintf(stderr, "#%d read %.2fs  prepare %.2fs  %zu triangles (%d still), %zu lamps, %zu textures\n", s.number, t1 - t, t2 - t1, s.tri.size(), s.still, s.light.size(), s.tex.size());
    for (int i = 0; i < runs; i++) { rt::Timing T; rt::draw(s, o, px, T); fprintf(stderr, "   %d samples: trace %.2fs (%.1f million rays/s)  clean %.2fs  screen %.2fs  = %.2fs\n", o.spp, T.trace, T.rays / T.trace / 1e6, T.clean, T.screen, T.trace + T.clean + T.screen); }
    if (s.look.into >= 1) { std::vector<uint8_t> q(12 + (size_t)s.w * s.h * 4, 255); const int32_t hd[3] = {s.w, s.h, 1}; memcpy(q.data(), hd, 12); for (size_t i = 0; i < (size_t)s.w * s.h; i++) memcpy(&q[12 + i * 4], &px[i * o.channels], 3); s.texture((int)s.look.into - 1, q.data(), q.size()); continue; }
    std::string name = out; if (pc != std::string::npos) { char b[16]; const size_t d = out.find('d', pc); if (d == std::string::npos) throw std::runtime_error("use %05d in the output name"); snprintf(b, sizeof b, "%05d", s.number); name = out.substr(0, pc) + b + out.substr(d + 1); }
    FILE *g = fopen(name.c_str(), "wb"); if (!g) throw std::runtime_error("cannot write " + name); if (!raw) fprintf(g, "P6\n%d %d\n255\n", s.w, s.h); const bool ok = fwrite(px.data(), 1, px.size(), g) == px.size(); if (fclose(g) || !ok) throw std::runtime_error("cannot write " + name); printf("done %d %s\n", s.number, name.c_str()); fflush(stdout);
  }
  if (!n) throw std::runtime_error("no picture in " + in); return 0;
} catch (const std::exception &e) { fprintf(stderr, "error: %s\n", e.what()); return 1; }
