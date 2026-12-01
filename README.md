<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img alt="Lazuli" src="assets/logo.svg" width="300">
  </picture>
</p>

<p align="center"><b>Low-level programming doesn't have to look low-level.</b></p>

<p align="center">🇵🇱 <a href="README.pl.md">Polska wersja</a></p>

---

I wanted a language that's as fast as C and can touch the hardware like C, but that I could actually read a week
later. That's Lazuli.

```go
fn main() {
    name := "Lazuli"
    print("Hello from \(name)!")

    for i in 1..4 {
        print(i, "squared is", i * i)
    }
}
```

It compiles to real native code through LLVM, the same backend that clang and Rust use. There's no virtual machine and
no garbage collector, and the program you get doesn't need anything else installed to run.

## What it's like

**It reads like a scripting language.** No semicolons, no header files, no build system to learn. You write
`x := 5` and Lazuli works out the type. When you want to give the type yourself, the name always comes first:
`x: i32 = 5`, `fn add(a: int, b: int)`, `hp: int = 100`. That's one rule, used everywhere.

**Memory takes care of itself, without hiding what happens.** Arrays, text and structs are freed at the end of the
block they live in. It isn't a collector running in the background: the compiler puts the cleanup at the exact spot
where the block ends. If you want to manage something yourself, there's `new` and `free`.

**Mistakes stop you, instead of corrupting memory.** Reading past the end of an array, dividing by zero or using a null
pointer stops the program and tells you which line did it. The compiler's errors try to sound like a person, too:

```
game.lzu:3:14: error: 'y' must be i32, but this is int
   |
 3 |     y: i32 = x
   |              ^
   = help: use i32(...) to convert
```

**And the low-level stuff is still all there.** Pointers, inline assembly, SIMD vectors that work on eight numbers at
once, atomics, exact-size integers. You don't have to use any of it, but it's there when you need it.

**Every C library is a Lazuli library.** Lazuli has no big standard library of its own, on purpose. Write
`import "raylib.h"` and call raylib. Lazuli reads the header for you, so you don't write any bindings. C++ headers and
Rust crates work too.

```go
import "math.h"

fn main() {
    v := f32x8(1.5) * 2.0            // eight floats in one instruction
    print(v.sum(), sqrt(2.0))
}
```

## Try it

Lazuli is young, so for now you build it yourself. You need Linux on x86-64 and LLVM 21 (clang and libclang):

```sh
git clone https://github.com/Nexoniarz/Lazuli
cd Lazuli
nix-shell                     # or install clang, libclang and pkg-config from LLVM 21 yourself
bootstrap/build.sh            # gives you build/lazuli
```

Then:

```sh
./build/lazuli run examples/hello.lzu
./build/lazuli new game       # starts a project in game/
cd game && ../build/lazuli run
```

Your programs can also be built for Windows, macOS, ARM64 and Android with `--target`. The compiler itself only runs on
Linux x86-64 for now.

There's a VS Code extension in `editors/vscode`, Kate support in `editors/kate`, and `lazuli lsp` for any other editor
that speaks LSP.

## Learn it

**The guide** goes from your first program to pointers and SIMD, and explains what each thing does in memory along the
way. Read it in [English](docs/en/guide.md) or in [Polish](docs/pl/przewodnik.md).

After that, `examples/` has real programs: a guessing game, a word counter, a todo list, a SIMD benchmark, and windows
with GLFW, OpenGL, Vulkan and raylib.

## How it's built

The compiler is written in Lazuli itself (`src/`). To build it the first time, `bootstrap/` holds a *seed*: the
compiler already translated to LLVM IR. clang turns the seed into a first compiler, which builds the real one from
`src/`, which then builds itself once more to check that nothing changed along the way.

```
src/        the compiler: lexer, parser, code generator, C import, language server
runtime/    a small C runtime linked into every program
bootstrap/  the seed and build.sh
examples/   example programs
editors/    VS Code, Kate
tests/      tests/run.sh runs all of them
docs/       the guide
assets/     the logo (make_logo.py draws it)
```

Lazuli used to be called **Finch**. It got a new name, lost its standard library (C's is better and already
there), and its syntax was made simpler.

## License

[Apache 2.0](LICENSE). Made by Nexoniarz.
