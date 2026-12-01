# The seed

Lazuli's compiler is written in Lazuli. To build it you need something that already runs Lazuli: the **seed**, which is
the compiler's own LLVM IR, one file per system:

| File | System | Built and tested in CI on |
|---|---|---|
| `linux-x86_64.ll` | Linux x86-64 | ubuntu-24.04 |

The seeds for Linux ARM64 (`linux-aarch64.ll`), macOS (`macos-arm64.ll`, `macos-x86_64.ll`) and Windows
(`windows-x86_64.ll`) are not made yet. Lazuli was renamed from Finch, and the old seeds were Finch's compiler, which
can't build Lazuli's sources. Each one is made with a working Lazuli compiler and that system's C headers, as shown
below; the CI jobs for those systems come back when their seeds do.

The CI job builds the compiler from its seed, then from itself, runs every test, and packs the result; a tag `v*` attaches
the packages to the release.

`bootstrap/build.sh` compiles the seed with `clang` (and the runtime, and libclang) into `build/lazuli0`; `lazuli0` builds
`src/` into `lazuli1`; `lazuli1` builds `src/` again into `build/lazuli`; the two must make the same IR, or the script stops.

## Why one per system

The seed includes how this system's C compiler passes structs by value, because the compiler calls libclang with
`CXCursor`, `CXType` and `CXString` (the calling convention is different on x86-64, on ARM64 and on Windows). So a seed
made for one system doesn't run on another, and a seed needs the target system's C headers to be made.

## When to make a new one

When the compiler's own source starts to use a feature that the committed seed doesn't have, `build.sh` fails at the first
step. Make the seed from a working compiler:

```sh
bootstrap/build.sh seed            # writes bootstrap/<this system>.ll
```

For another system, from a machine that has that system's headers and a cross compiler (what `tests/cross.sh` uses):

```sh
LAZULI_CC=aarch64-linux-gnu-gcc build/lazuli ir src/main.lzu --target arm64 > bootstrap/linux-aarch64.ll
```

## Windows and macOS

Windows: `windows-x86_64.ll` is made by `bootstrap/winseed.sh` on Linux (llvm-mingw's MinGW headers and the headers of an
official LLVM for Windows); `bootstrap/winbuild.sh` turns it into `lazuli.exe` for trying under Wine. On a Windows machine
`bootstrap/build.sh` does the same from Git Bash: put llvm-mingw's `bin` in PATH and set `LAZULI_LIBCLANG` (the path of
`libclang.dll`), `LAZULI_LLVM_INCLUDE` (its `include` folder) and `LAZULI_LDFLAGS=-L<folder of libclang.dll>`.

macOS: the seeds were made with the macOS 11.3 SDK. `brew install llvm@21`
gives clang and libclang; set `LAZULI_CLANG`, `LAZULI_LIBCLANG` and `LAZULI_LLVM_INCLUDE` as the CI job does (the CI job in
`.github/workflows/ci.yml` has the lines).
