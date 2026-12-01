<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img alt="Lazuli" src="assets/logo.svg" width="300">
  </picture>
</p>

<p align="center"><b>Programowanie niskopoziomowe nie musi wyglądać niskopoziomowo.</b></p>

<p align="center">🇬🇧 <a href="README.md">English version</a></p>

---

Lazuli wziął się z prostej potrzeby: języka, który jest szybki jak C i sięga do sprzętu jak C, ale który da się
przeczytać po tygodniu.

```go
fn main() {
    name := "Lazuli"
    print("Cześć z \(name)!")

    for i in 1..4 {
        print(i, "do kwadratu to", i * i)
    }
}
```

Lazuli kompiluje się do prawdziwego kodu maszynowego przez LLVM, czyli ten sam backend, którego używają clang i Rust.
Nie ma maszyny wirtualnej ani garbage collectora, a gotowy program nie potrzebuje do działania niczego więcej.

## Jaki jest Lazuli

**Czyta się go jak język skryptowy.** Bez średników, bez plików nagłówkowych, bez systemu budowania do nauki. Piszesz
`x := 5`, a Lazuli sam rozpoznaje typ. Kiedy chcesz podać typ samodzielnie, nazwa zawsze stoi pierwsza:
`x: i32 = 5`, `fn add(a: int, b: int)`, `hp: int = 100`. Jedna zasada, wszędzie ta sama.

**Pamięć dba o siebie sama, ale nic nie jest ukryte.** Tablice, teksty i struktury są zwalniane na końcu bloku, w
którym żyją. To nie jest collector działający w tle: kompilator wstawia sprzątanie dokładnie w miejscu, gdzie kończy
się blok. Jeśli chcesz czymś zarządzać samodzielnie, masz `new` i `free`.

**Błąd zatrzymuje program, zamiast psuć pamięć.** Wyjście poza tablicę, dzielenie przez zero czy pusty wskaźnik
zatrzymują program i pokazują, która linijka to zrobiła. Komunikaty kompilatora też starają się brzmieć po ludzku
(na razie po angielsku):

```
game.lzu:3:14: error: 'y' must be i32, but this is int
   |
 3 |     y: i32 = x
   |              ^
   = help: use i32(...) to convert
```

**A wszystko, co niskopoziomowe, dalej jest na miejscu.** Wskaźniki, wstawki w asemblerze, wektory SIMD liczące osiem
liczb naraz, operacje atomowe, liczby o dokładnym rozmiarze. Nie musisz z nich korzystać, ale są pod ręką, kiedy będą
potrzebne.

**Każda biblioteka C jest biblioteką Lazuli.** Lazuli celowo nie ma własnej dużej biblioteki standardowej. Piszesz
`import "raylib.h"` i wywołujesz raylib. Lazuli sam czyta nagłówek, więc nie piszesz żadnych bindingów. Nagłówki C++
i biblioteki z Rusta też działają.

```go
import "math.h"

fn main() {
    v := f32x8(1.5) * 2.0            // osiem liczb w jednej instrukcji
    print(v.sum(), sqrt(2.0))
}
```

## Wypróbuj

Lazuli jest młody, więc na razie trzeba go zbudować samodzielnie. Potrzebny jest Linux na x86-64 i LLVM 21 (clang i libclang):

```sh
git clone https://github.com/Nexoniarz/Lazuli
cd Lazuli
nix-shell                     # albo zainstaluj samodzielnie clang, libclang i pkg-config z LLVM 21
bootstrap/build.sh            # powstaje build/lazuli
```

Potem:

```sh
./build/lazuli run examples/hello.lzu
./build/lazuli new gra        # zakłada projekt w gra/
cd gra && ../build/lazuli run
```

Programy możesz też budować na Windowsa, macOS, ARM64 i Androida przez `--target`. Sam kompilator działa na razie tylko
na Linuksie x86-64.

Jest rozszerzenie do VS Code w `editors/vscode`, obsługa Kate w `editors/kate`, a `lazuli lsp` działa z każdym innym
edytorem obsługującym LSP.

## Nauka

**Przewodnik** prowadzi od pierwszego programu do wskaźników i SIMD, a po drodze wyjaśnia, co każda rzecz robi w
pamięci. Jest [po polsku](docs/pl/przewodnik.md) i [po angielsku](docs/en/guide.md).

Potem zajrzyj do `examples/`, gdzie są prawdziwe programy: zgadywanka, licznik słów, lista zadań, test szybkości SIMD
oraz okna z GLFW, OpenGL, Vulkanem i raylibem.

## Jak to jest zbudowane

Kompilator jest napisany w samym Lazuli (`src/`). Żeby zbudować go za pierwszym razem, w `bootstrap/` leży *ziarno*
(seed): kompilator już przetłumaczony na LLVM IR. clang robi z ziarna pierwszy kompilator, ten buduje właściwy z
`src/`, a właściwy buduje się jeszcze raz sam, żeby sprawdzić, że po drodze nic się nie zmieniło.

```
src/        kompilator: lekser, parser, generator kodu, import z C, serwer języka
runtime/    mały runtime w C dołączany do każdego programu
bootstrap/  ziarno i build.sh
examples/   przykładowe programy
editors/    VS Code, Kate
tests/      tests/run.sh uruchamia wszystkie
docs/       przewodnik
assets/     logo (rysuje je make_logo.py)
```

Lazuli nazywał się kiedyś **Finch**. Dostał nową nazwę, stracił własną bibliotekę standardową (ta z C jest lepsza i
już jest na miejscu), a jego składnia została uproszczona.

## Licencja

[Apache 2.0](LICENSE). Autor: Nexoniarz.
