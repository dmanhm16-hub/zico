// Everything needed to load a scene, build its tree and draw it.
#pragma once
#include <cstdint>
#include <functional>
#include <string>
#include <vector>
#include "trace_ispc.h"
#include "shade_ispc.h"
#include "image_ispc.h"
namespace rt {
struct Tri { float p[9], n[9], uv[6]; uint32_t col[3]; int32_t mat; };         // as written by web/export.js
template <class T> struct Al { using value_type = T; Al() = default; template <class U> Al(const Al<U> &) {} T *allocate(size_t n) { void *p = nullptr; if (posix_memalign(&p, 64, n * sizeof(T) + 64)) throw std::bad_alloc(); return (T *)p; } void deallocate(T *p, size_t) { free(p); } template <class U> bool operator==(const Al<U> &) const { return true; } template <class U> bool operator!=(const Al<U> &) const { return false; } };
template <class T> using vec = std::vector<T, Al<T>>;
void parallel(int n, int grain, const std::function<void(int, int, int)> &f);  // f(begin, end, worker)
int workers();
struct Tree { vec<ispc::Node8> nodes; vec<ispc::Tri8> tris; ispc::Bvh view() { return {nodes.data(), tris.data(), root, 0}; } int root = 0x7fffffff; void build(const Tri *t, int n, int first, const uint8_t *casts); };
// A scene file is a row of blocks: textures, the still part of the set, then one block per picture. The same bytes can come down a pipe.
struct Block { uint32_t kind, id; uint64_t bytes; };                           // kind: 'TEXT', 'STAT', 'FRAM'
struct Scene {
  std::vector<Tri> tri; std::vector<ispc::Mat> mat; std::vector<ispc::Tex> tex; std::vector<uint32_t> texel; vec<ispc::TriS> shade; std::vector<ispc::Light> light; std::vector<int32_t> pick; ispc::Cam cam{}; ispc::Env env{}; ispc::Look look{}; int w = 0, h = 0, still = 0, number = 0; bool fresh = false; Tree tree[2]; float lin[256];
  Scene(); bool next(FILE *f);                                                 // reads up to the next picture; false at the end
  void prepare(); ispc::Scene view(ispc::Bvh *b);
  void texture(int id, const uint8_t *p, size_t n);
};
struct Options { int spp = 8, bounces = 3, channels = 3; bool denoise = true; float sigma = 8; };
struct Timing { double trace = 0, clean = 0, screen = 0; long long rays = 0; };
void draw(Scene &s, const Options &o, std::vector<uint8_t> &rgb, Timing &t);
double now();
}
