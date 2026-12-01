<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img alt="Lazuli" src="assets/logo.svg" width="400">
  </picture>
</p>

<p align="center"><b>Programowanie niskopoziomowe nie musi wyglądać niskopoziomowo.</b></p>

Lazuli to język programowania kompilowany do kodu maszynowego przez LLVM. Codzienny kod jest krótki i łatwy do
czytania, a gdy potrzebujesz maszyny — wskaźników, asemblera, SIMD, dowolnej biblioteki C, C++ lub Rusta — masz ją
pod ręką, w tym samym języku.

> 🇬🇧 [English version](README.md)

```c
fn main() {
    imie := "Lazuli"
    print("Cześć od", imie, "!")

    for i in 1..4 {
        print(i, "do kwadratu to", i * i)
    }
}
```

## Dlaczego Lazuli

- **Łatwy do czytania.** Bez średników, bez plików nagłówkowych, bez preprocesora, bez systemu budowania do nauki.
  Jeden sposób na każdą rzecz.
- **Natywny i szybki.** Kompilowany przez optymalizacje `-O2` z LLVM, bez garbage collectora. Listy, tekst i
  struktury zwalniają się same na końcu bloku: nie ma `free`, o którym można zapomnieć.
- **Bezpieczny tam, gdzie to tanie.** Indeks poza zakresem, dzielenie przez zero i pusty wskaźnik zatrzymują program
  z czytelnym komunikatem zamiast niezdefiniowanego zachowania.
- **Niski poziom, kiedy chcesz.** Wskaźniki, wstawki asemblera (`asm`), wektory SIMD (`f32x8`, `i8x32`, …), operacje
  atomowe.
- **Dowolna biblioteka C, C++ lub Rusta.** `import "raylib.h"` i wywołujesz. Nagłówki są czytane za ciebie, nic nie
  trzeba deklarować ręcznie. Nie ma dużej własnej biblioteki standardowej: bibliotekami są te z C, C++ i Rusta.
- **Błędy, które mówią po ludzku:**
  ```
  gra.lzu:3:14: error: 'y' must be i32, but this is int
     |
   3 |     y: i32 = x
     |              ^
     = help: use i32(...) to convert
  ```
- **Pomocne ostrzeżenia.** Zmienna, której nic nie używa, jest wskazana; nazwij ją `_x`, jeśli to celowe.
- **Jedna zasada dla nazw i typów.** Nazwa jest zawsze pierwsza: `x := 5`, `x: i32 = 5`, `fn dodaj(a: int, b: int)`,
  pola struktur `hp: int = 100`.
- **Napisany w sobie samym.** Kompilator to kod w Lazuli (`src/*.lzu`), budowany z ziarna (własnego IR LLVM,
  `bootstrap/`), a potem sam przez siebie.

## Na start

Lazuli jest nowy, więc nie ma jeszcze gotowych wersji do pobrania. Do zbudowania potrzeba `clang` i libclang z LLVM 21,
na Linuksie x86-64:

```sh
cd Lazuli
nix-shell                           # albo zainstaluj sam clang + libclang (LLVM 21) + pkg-config
bootstrap/build.sh                  # kompilator to build/lazuli: zbudowany z ziarna, potem sam przez siebie

./build/lazuli run examples/hello.lzu
./build/lazuli new gra && cd gra && ../build/lazuli run       # nowy projekt: lazuli.toml + src/main.lzu
./build/lazuli build examples/tour.lzu -o tour && ./tour
tests/run.sh                        # wszystkie testy
```

Programy na inne systemy buduje się z `--target windows|arm64|macos|android`. Sam kompilator działa na razie na
Linuksie x86-64; ziarna dla macOS, Windowsa i Linuksa ARM64 będą później (zob. [bootstrap/README.md](bootstrap/README.md)).

Edytory: **VS Code** (`editors/vscode`), **Kate** (`editors/kate/install.sh`) albo dowolny edytor z LSP
(`lazuli lsp`).

## Dokumentacja

Jeden przewodnik, po [polsku](docs/pl/przewodnik.md) i po [angielsku](docs/en/guide.md), jest w przygotowaniu.

## Język w pigułce

| | |
|---|---|
| Zmienne | `x := 5`; z typem, gdy nie da się go zgadnąć: `x: i32 = 5`, `imiona: []str`, `glowa: ptr[Wezel] = null`; `const W = 640`, `const G: f32 = 9.8` |
| Typy | `int` `float` `bool` `char` `str`, o podanym rozmiarze: `i8`…`i64` `u8`…`u64` `f32` `f64`, tablice `[]T`, mapy `map[K]V`, wskaźniki `ptr[T]`, wektory `f32x8` `i8x32`… |
| Funkcje | `fn dodaj(a: int, b: int) -> int { return a + b }`; `fn powieksz(mut lista: []int)` zmienia zmienną wywołującego: `powieksz(mut liczby)` |
| Struktury | `struct Punkt { … }`, jedno pole w linii (`x: int`, `y: int = 0`); tworzy się je przez `Punkt(1, 2)` albo `Punkt(x: 1)` |
| Metody | `fn Punkt.przesun(dx: int) { self.x += dx }` → `p.przesun(3)` |
| Tablice | `liczby := [1, 2, 3]`, `liczby.push(4)`, `liczby[0]`, `liczby.len`, `for i, n in liczby { }`, `ludzie.sort_by(fn(a, b) { return a.wiek < b.wiek })`, `filter`, `map`, `any`, `all` |
| Funkcje jako wartości | `f: fn(int) -> int = podwoj`, `f := fn(x: int) -> int { return x + n }` (bierze kopie tego, czego używa), także w polach struktur i listach |
| Mapy | `wiek := ["ania": 31]`, `wiek["bob"] = 25`, `wiek.has("cyryl")`, `ile[slowo] += 1`, `for k, v in wiek { }` |
| Błędy | `fn parsuj(s: str) -> int! { … return error("zła liczba") }` → `parsuj(s) or 0`, `parsuj(s) or { … }`, `try parsuj(s)` |
| Asembler | `asm("add {x}, {y}", mut x, y)`, `asm("cpuid", eax: mut a)`: składnia Intela na x86, rozmiary dobierane same na ARM64 |
| Wektory (SIMD) | `v := f32x8(lista, i)`, `v * 2.0 + w`, `v.sum()`, `select(v > 0.0, v, 0.0)`, `t.lookup(idx)`, `acc.dot_add(a, b)`, `v.store(lista, i)` |
| Procesory | `--cpu native`; `@cpu("avx2") fn …` razem z `if cpu_has("avx2")`; liczby zmiennoprzecinkowe liczone tak, jak zapisane (`fma`/`muladd` do łączenia) |
| Tekst | `"hp: \(hp)"`, `"a" + "b"`, `str(42)`, `int("42")`, `s.split(",")`, `s.upper()`, `s[0]` |
| Sterowanie | `if` / `else if` / `else` (również jako wartość), `while`, `for i in 0..10`, `break`, `continue`, `defer` |
| Pamięć | tablice, teksty i struktury zwalniają się same; `new(...)` / `free(...)` dla własnych struktur na stercie |
| Enumy i `match` | `enum Kolor { Czerwony, Zielony }`, `match k { Czerwony -> ... else -> ... }` (również jako wartość) |
| Typy generyczne | `fn max[T](a: T, b: T) -> T`, `struct Stos[T]`, `Stos[int]()` |
| Wartości opcjonalne | `fn znajdz(n: str) -> Osoba?`, `return null`, `znajdz(n) or gosc`, `if o := znajdz(n) { }`, `x == null` |
| Interfejsy | `interface Ksztalt { fn pole() -> float }`: każda struktura z tymi metodami nim jest; `k: []Ksztalt = [Kolo(1.0), Prostokat(2.0, 3.0)]` |
| Moduły | `import ksztalty` → `ksztalty.pole(p)`, `import ui/button as btn` |
| Wątki | wątki z C wprost (`import "pthread.h"`), `atomic_add(addr(n), 1)` i inne operacje atomowe |
| Testy | `test "nazwa" { assert(x == 3) }` tuż obok kodu, uruchamiane przez `lazuli test` |
| Współpraca z C | `import "stdio.h"`, `link "glfw"`, `link "moje.c"` / `"glue.cpp"` / `"biblioteka/Cargo.toml"`, unie, `#define` (także `(Color){…}`), `addr(fn)` jako funkcja zwrotna |
| Wejście i wyjście | `print(...)`, `input("? ")`, `read_file`, `write_file`, `shell` |
| Narzędzia | `lazuli new/run/build/test/fmt/ir/lsp`, `lazuli.toml` dla projektu, pamięć podręczna kompilacji, `--target windows/arm64/macos/android`, `--cpu native`, `-g` dla gdb i lldb, `-O0`, ścieżka wywołań przy błędzie w trakcie działania |

## Przykłady

| Plik | Co pokazuje |
|---|---|
| [`examples/hello.lzu`](examples/hello.lzu) | najkrótszy program |
| [`examples/tour.lzu`](examples/tour.lzu) | zmienne, funkcje, warunki, pętle |
| [`examples/guess.lzu`](examples/guess.lzu) | gra w zgadywanie liczby: wczytywanie, pętle, `rand` z C |
| [`examples/todo.lzu`](examples/todo.lzu) | struktury, tablice, teksty i pliki |
| [`examples/wordcount.lzu`](examples/wordcount.lzu) | mapy, metody i błędy jako wartości: najczęstsze słowa w pliku |
| [`examples/structs.lzu`](examples/structs.lzu) | struktury, tablice struktur, lista jednokierunkowa z `new`/`free` |
| [`examples/types.lzu`](examples/types.lzu) | liczby o podanym rozmiarze i wskaźniki |
| [`examples/c_import.lzu`](examples/c_import.lzu) | `printf`, `math.h`, `malloc`/`free`, `stderr` |
| [`examples/simd.lzu`](examples/simd.lzu) | wektory: iloczyn skalarny liczony po osiem liczb naraz i zysk na czasie |
| [`examples/window.lzu`](examples/window.lzu) | okno GLFW z OpenGL |
| [`examples/opengl.lzu`](examples/opengl.lzu) | nowoczesny OpenGL 3.3: shadery, bufory, obracający się trójkąt |
| [`examples/vulkan.lzu`](examples/vulkan.lzu) | Vulkan: lista kart graficznych z ich pamięcią i kolejkami, utworzenie urządzenia |
| [`examples/raylib.lzu`](examples/raylib.lzu) | raylib i struktury C przekazywane przez wartość |
| [`examples/llvm.lzu`](examples/llvm.lzu) | Lazuli, który buduje LLVM IR przez API LLVM-C |
| [`src/`](src/) | kompilator napisany w Lazuli (plik startowy do jego zbudowania leży w [`bootstrap/`](bootstrap/)) |

## Co gdzie leży

```
src/        kompilator w Lazuli: lekser, parser, generowanie kodu (IR LLVM jako tekst), import C, serwer języka
runtime/    mały runtime w C dołączany do każdego programu
bootstrap/  build.sh i ziarno: własne IR LLVM kompilatora
examples/   przykładowe programy
editors/    rozszerzenie VS Code, podświetlanie i LSP dla Kate
tests/      run/ new/ (oczekiwany wynik), fail/ new/fail/ (oczekiwane błędy), run.sh, cross.sh, shared.sh, lsp_test.py
assets/     logo (rysuje je make_logo.py)
docs/       przewodnik, po angielsku (en/) i po polsku (pl/)
```

## Historia

Lazuli zaczynał jako **Finch** (2.7). Dostał nową nazwę i został odchudzony: bez własnej biblioteki standardowej,
jeden przewodnik zamiast czterech. Nazwa jest teraz zawsze pierwsza (`x := 5`, `x: i32 = 5`, `fn dodaj(a: int, b: int)`), nieużywane zmienne dają
ostrzeżenie, a `lazuli new` zakłada projekt. Dalej: przewodnik.

## Licencja

[Apache License 2.0](LICENSE). Copyright 2026 Nexoniarz.
