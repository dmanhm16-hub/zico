#!/bin/bash
# The third batch: a small map repair in the Berlin film, then the twenty new films in order.
cd "$(dirname "$0")/.."
BUILD=build_ck2 tools/patch_render.sh berlin 195-451 > out/berlin_patch.log 2>&1
BUILD=build_ck2 tools/patch_film.sh berlin 195-451 >> out/berlin_patch.log 2>&1
tools/render_queue.sh ww1 poland winterwar barbarossa pearlharbor airlift iran53 hungary u2 sinoindia sixday bangladesh yomkippur cyprus cambodia hostage grenada panama kosovo ukraine
