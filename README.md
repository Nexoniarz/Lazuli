<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img alt="Lazuli" src="assets/logo.svg" width="400">
  </picture>
</p>

<p align="center"><b>Low-level programming doesn't have to look low-level.</b></p>

Lazuli is a programming language that compiles to native code through LLVM. Everyday code is short and easy to read,
and when you need the machine — pointers, assembly, SIMD, any C, C++ or Rust library — it is right there, in the same
language.

> 🇵🇱 [Polska wersja](README.pl.md)

```c
fn main() {
    name := "Lazuli"
    print("Hello from", name, "!")

    for i in 1..4 {
        print(i, "squared is", i * i)
    }
}
```

## Why Lazuli

- **Easy to read.** No semicolons, no headers, no preprocessor, no build system to learn. One way to do each thing.
- **Native and fast.** Compiled through LLVM's `-O2` pipeline, with no garbage collector. Lists, text and structs free
  themselves at the end of their block: no `free` to forget.
- **Safe where it is cheap.** Out-of-range indexes, division by zero and null pointers stop the program with a clear
  message instead of undefined behaviour.
- **Low level when you want it.** Pointers, inline assembly (`asm`), SIMD vectors (`f32x8`, `i8x32`, …), atomics.
- **Any C, C++ or Rust library.** `import "raylib.h"` and call it. Headers are read for you, so there is nothing to
  declare by hand. There is no big standard library of its own: the C, C++ and Rust libraries are the library.
- **Errors that talk like a person:**
  ```
  game.lzu:3:14: error: 'y' must be i32, but this is int
     |
   3 |     y: i32 = x
     |              ^
     = help: use i32(...) to convert
  ```
- **Helpful warnings.** A variable nobody uses is pointed out; name it `_x` when that's on purpose.
- **One rule for names and types.** The name comes first everywhere: `x := 5`, `x: i32 = 5`, `fn add(a: int, b: int)`,
  struct fields `hp: int = 100`.
- **Written in itself.** The compiler is Lazuli code (`src/*.lzu`), built from a seed (its own LLVM IR, `bootstrap/`)
  and then from itself.

## Quick start

Lazuli is new, so there are no ready builds yet. Building it needs `clang` and libclang from LLVM 21, on Linux x86-64:

```sh
cd Lazuli
nix-shell                           # or install clang + libclang (LLVM 21) + pkg-config yourself
bootstrap/build.sh                  # the compiler is build/lazuli: built from the seed, then from itself

./build/lazuli run examples/hello.lzu
./build/lazuli new game && cd game && ../build/lazuli run     # a new project: lazuli.toml + src/main.lzu
./build/lazuli build examples/tour.lzu -o tour && ./tour
tests/run.sh                        # every test
```

Programs for other systems are built with `--target windows|arm64|macos|android`. The compiler itself runs on Linux
x86-64 for now; the seeds for macOS, Windows and Linux ARM64 come later (see [bootstrap/README.md](bootstrap/README.md)).

Editors: **VS Code** (`editors/vscode`), **Kate** (`editors/kate/install.sh`), or any editor with LSP support
(`lazuli lsp`).

## Documentation

One guide, in [English](docs/en/guide.md) and [Polish](docs/pl/przewodnik.md), is being written.

## The language at a glance

| | |
|---|---|
| Variables | `x := 5`; with a type when it can't be guessed: `x: i32 = 5`, `names: []str`, `head: ptr[Node] = null`; `const W = 640`, `const G: f32 = 9.8` |
| Types | `int` `float` `bool` `char` `str`, sized `i8`…`i64` `u8`…`u64` `f32` `f64`, arrays `[]T`, maps `map[K]V`, pointers `ptr[T]`, vectors `f32x8` `i8x32`… |
| Functions | `fn add(a: int, b: int) -> int { return a + b }`; `fn grow(mut list: []int)` changes the caller's variable: `grow(mut nums)` |
| Structs | `struct Point { … }` with one field per line (`x: int`, `y: int = 0`); create with `Point(1, 2)` or `Point(x: 1)` |
| Methods | `fn Point.move(dx: int) { self.x += dx }` → `p.move(3)` |
| Arrays | `nums := [1, 2, 3]`, `nums.push(4)`, `nums[0]`, `nums.len`, `for i, n in nums { }`, `people.sort_by(fn(a, b) { return a.age < b.age })`, `filter`, `map`, `any`, `all` |
| Functions as values | `f: fn(int) -> int = double`, `f := fn(x: int) -> int { return x + n }` (takes copies of what it uses), struct fields and lists of them |
| Maps | `ages := ["ann": 31]`, `ages["bob"] = 25`, `ages.has("cy")`, `counts[w] += 1`, `for k, v in ages { }` |
| Errors | `fn parse(s: str) -> int! { … return error("bad") }` → `parse(s) or 0`, `parse(s) or { … }`, `try parse(s)` |
| Assembly | `asm("add {x}, {y}", mut x, y)`, `asm("cpuid", eax: mut a)`: Intel syntax on x86, sizes picked for you on ARM64 |
| Vectors (SIMD) | `v := f32x8(list, i)`, `v * 2.0 + w`, `v.sum()`, `select(v > 0.0, v, 0.0)`, `t.lookup(idx)`, `acc.dot_add(a, b)`, `v.store(list, i)` |
| Processors | `--cpu native`; `@cpu("avx2") fn …` with `if cpu_has("avx2")`; floats computed as written (`fma`/`muladd` to fuse) |
| Text | `"hp \(hp)"`, `"a" + "b"`, `str(42)`, `int("42")`, `s.split(",")`, `s.upper()`, `s[0]` |
| Control | `if` / `else if` / `else` (also as a value), `while`, `for i in 0..10`, `break`, `continue`, `defer` |
| Memory | automatic for arrays, text and structs; `new(...)` / `free(...)` for your own heap structures |
| Enums, match | `enum Color { Red, Green }`, `match c { Red -> ... else -> ... }` (also as a value) |
| Generics | `fn max[T](a: T, b: T) -> T`, `struct Stack[T]`, `Stack[int]()` |
| Optional values | `fn find(n: str) -> Person?`, `return null`, `find(n) or guest`, `if p := find(n) { }`, `x == null` |
| Interfaces | `interface Shape { fn area() -> float }`: any struct with those methods is one; `shapes: []Shape = [Circle(1.0), Rect(2.0, 3.0)]` |
| Modules | `import shapes` → `shapes.area(b)`, `import ui/button as btn` |
| Threads | C's threads directly (`import "pthread.h"`), `atomic_add(addr(n), 1)` and the other atomics |
| Tests | `test "name" { assert(x == 3) }` next to the code, run with `lazuli test` |
| C interop | `import "stdio.h"`, `link "glfw"`, `link "mine.c"` / `"glue.cpp"` / `"crate/Cargo.toml"`, unions, `#define`s (also `(Color){…}`), `addr(fn)` for callbacks |
| I/O | `print(...)`, `input("? ")`, `read_file`, `write_file`, `shell` |
| Tools | `lazuli new/run/build/test/fmt/ir/lsp`, `lazuli.toml` for a project, a build cache, `--target windows/arm64/macos/android`, `--cpu native`, `-g` for gdb/lldb, `-O0`, the chain of calls on runtime errors |

## Examples

| File | Shows |
|---|---|
| [`examples/hello.lzu`](examples/hello.lzu) | the smallest program |
| [`examples/tour.lzu`](examples/tour.lzu) | variables, functions, conditions, loops |
| [`examples/guess.lzu`](examples/guess.lzu) | a guessing game: input, loops, C's `rand` |
| [`examples/todo.lzu`](examples/todo.lzu) | structs, arrays, strings and files |
| [`examples/wordcount.lzu`](examples/wordcount.lzu) | maps, methods and errors as values: the most frequent words in a file |
| [`examples/structs.lzu`](examples/structs.lzu) | structs, arrays of structs, a linked list with `new`/`free` |
| [`examples/types.lzu`](examples/types.lzu) | sized numbers and pointers |
| [`examples/c_import.lzu`](examples/c_import.lzu) | `printf`, `math.h`, `malloc`/`free`, `stderr` |
| [`examples/simd.lzu`](examples/simd.lzu) | vectors: a dot product eight numbers at a time, and the time it saves |
| [`examples/window.lzu`](examples/window.lzu) | a GLFW + OpenGL window |
| [`examples/opengl.lzu`](examples/opengl.lzu) | modern OpenGL 3.3: shaders, buffers, a spinning triangle |
| [`examples/vulkan.lzu`](examples/vulkan.lzu) | Vulkan: list the GPUs, their memory and queues, create a device |
| [`examples/raylib.lzu`](examples/raylib.lzu) | raylib with C structs by value |
| [`examples/llvm.lzu`](examples/llvm.lzu) | Lazuli building LLVM IR through the LLVM-C API |
| [`src/`](src/) | the compiler, written in Lazuli (the seed to build it is in [`bootstrap/`](bootstrap/)) |

## Layout

```
src/        the compiler, in Lazuli: lexer, parser, code generation (LLVM IR as text), C import, language server
runtime/    the small C runtime linked into every program
bootstrap/  build.sh and the seed: the compiler's own LLVM IR
examples/   example programs
editors/    VS Code extension, Kate highlighting and LSP setup
tests/      run/ new/ (expected output), fail/ new/fail/ (expected errors), run.sh, cross.sh, shared.sh, lsp_test.py
assets/     the logo (make_logo.py draws it)
docs/       the guide, in English (en/) and Polish (pl/)
```

## History

Lazuli started as **Finch** (2.7). It was renamed and trimmed: no standard library of its own, one guide instead of
four. Names now always come first (`x := 5`, `x: i32 = 5`, `fn add(a: int, b: int)`), unused variables get a warning, and
`lazuli new` starts a project. What comes next: the guide.

## License

[Apache License 2.0](LICENSE). Copyright 2026 Nexoniarz.
