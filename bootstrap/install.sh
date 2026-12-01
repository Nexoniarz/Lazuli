#!/bin/sh
# Installs the compiler you built (bootstrap/build.sh) under a prefix:
#   bootstrap/install.sh               /usr/local   (needs sudo)
#   bootstrap/install.sh ~/.local
# lazuli goes to <prefix>/bin; the runtime and the standard library go to <prefix>/share/lazuli, where lazuli looks for them.
set -eu
cd "$(dirname "$0")/.."
prefix=${1:-/usr/local}
[ -x build/lazuli ] || { echo "install: run bootstrap/build.sh first" >&2; exit 1; }
mkdir -p "$prefix/bin" "$prefix/share/lazuli"
cp build/lazuli "$prefix/bin/lazuli"
rm -rf "$prefix/share/lazuli/runtime"
cp -r runtime "$prefix/share/lazuli/"
echo "installed: $prefix/bin/lazuli ($("$prefix/bin/lazuli" version))"
