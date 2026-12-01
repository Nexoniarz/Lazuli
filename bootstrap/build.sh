#!/bin/sh
# Builds the Lazuli compiler without a compiler for Lazuli: from the seed (the compiler's own LLVM IR),
# then from itself, and checks that the two come out the same.
#
#   bootstrap/build.sh            build/lazuli
#   bootstrap/build.sh seed       also write bootstrap/<system>.ll anew (do this when the compiler got a feature
#                                 its own source uses, or the seed is old: the next build starts from it)
#
# Needs clang and libclang (the C headers are read through it). The compiler is then in build/lazuli. It carries the
# runtime inside itself (src/embedded.lzu), so it runs from anywhere.
set -eu
cd "$(dirname "$0")/.."
mkdir -p build

case "$(uname -s)-$(uname -m)" in
    Linux-x86_64)                 seed=linux-x86_64 ;;
    Linux-aarch64|Linux-arm64)    seed=linux-aarch64 ;;
    Darwin-arm64)                 seed=macos-arm64 ;;
    Darwin-x86_64)                seed=macos-x86_64 ;;
    MINGW*|MSYS*|CYGWIN*)         seed=windows-x86_64 ;;
    *) echo "bootstrap: no seed for $(uname -s) $(uname -m) (see bootstrap/README.md)" >&2; exit 1 ;;
esac
EXE=
case $seed in windows-*) EXE=.exe ;; esac
[ -f "bootstrap/$seed.ll" ] || { echo "bootstrap: bootstrap/$seed.ll is missing" >&2; exit 1; }

CLANG=${LAZULI_CLANG:-clang}
LIBS=${LAZULI_LIBCLANG:--lclang}
INC=
# where clang-c/Index.h is, if clang does not find it itself (Debian and Ubuntu keep it in /usr/lib/llvm-N/include)
if [ -z "${LAZULI_LLVM_INCLUDE:-}" ] && command -v llvm-config > /dev/null 2>&1 \
   && [ -f "$(llvm-config --includedir)/clang-c/Index.h" ]; then
    LAZULI_LLVM_INCLUDE=$(llvm-config --includedir)
fi
[ -z "${LAZULI_LLVM_INCLUDE:-}" ] || INC="-I $LAZULI_LLVM_INCLUDE"
export LAZULI_RT=$PWD/runtime/lazuli_rt.c
# the -L folders of LAZULI_LIBCLANG are where the compiler's own link "clang" is found too
if [ -z "${LAZULI_LDFLAGS:-}" ]; then
    for w in $LIBS; do
        case $w in -L*) LAZULI_LDFLAGS="${LAZULI_LDFLAGS:-} $w" ;; esac
    done
    [ -z "${LAZULI_LDFLAGS:-}" ] || export LAZULI_LDFLAGS
fi
# Windows: libclang.dll has to sit next to the programs that use it (LAZULI_LIBCLANG is then the path of that dll)
if [ -n "$EXE" ]; then cp "$LIBS" build/; fi

echo "bootstrap: seed ($seed) -> build/lazuli0"
$CLANG -O1 -w "bootstrap/$seed.ll" runtime/lazuli_rt.c -o build/lazuli0$EXE -lm $LIBS
echo "bootstrap: build/lazuli0$EXE packs the runtime into src/embedded.lzu"
bootstrap/pack.sh build/lazuli0$EXE
echo "bootstrap: build/lazuli0$EXE builds the compiler -> build/lazuli1"
build/lazuli0$EXE build src/main.lzu -o build/lazuli1$EXE $INC
echo "bootstrap: build/lazuli1$EXE builds the compiler -> build/lazuli"
build/lazuli1$EXE build src/main.lzu -o build/lazuli$EXE $INC

# a compiler that builds itself must come out the same however many times it does
build/lazuli1$EXE ir src/main.lzu $INC > build/stage1.ll
build/lazuli$EXE ir src/main.lzu $INC > build/stage2.ll
if cmp -s build/stage1.ll build/stage2.ll; then
    echo "bootstrap: build/lazuli1$EXE and build/lazuli make the same IR ($(wc -l < build/stage2.ll) lines): done"
else
    echo "bootstrap: the compiler does not reproduce itself (build/stage1.ll and build/stage2.ll differ)" >&2
    exit 1
fi

if [ "${1:-}" = seed ]; then
    cp build/stage2.ll "bootstrap/$seed.ll"
    echo "bootstrap: wrote bootstrap/$seed.ll"
fi
