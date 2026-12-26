#!/bin/sh
# Downloads the ISPC compiler into engine/ispc
set -e
cd "$(dirname "$0")/.." && V=1.28.2 && mkdir -p ispc
curl -fsSL "https://github.com/ispc/ispc/releases/download/v$V/ispc-v$V-linux.tar.gz" | tar xz --strip-components=1 -C ispc
ispc/bin/ispc --version
