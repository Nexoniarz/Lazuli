# Przewodnik po Lazuli

Cześć! Ten przewodnik prowadzi od pierwszej linijki w Lazuli aż do wskaźników, bibliotek C i SIMD. Najlepiej czytać go
po kolei, bo każda część korzysta z poprzednich. Każdy przykład to cały program albo jego kawałek, który możesz wkleić
do pliku i uruchomić.

Lazuli stara się pokazywać, co komputer naprawdę robi, więc szybko pojawią się słowa takie jak *pamięć*, *bajty* czy
*adres*. Spokojnie, nie ma w tym żadnej magii. Jeśli wiesz, że komputer trzyma wszystko w pamięci jako liczby, to znasz
już najważniejszą rzecz.

> 🇬🇧 [English version](../en/guide.md)

**Spis treści**

1. [Pierwszy program](#1-pierwszy-program)
2. [Zmienne, czyli nazwane miejsca w pamięci](#2-zmienne-czyli-nazwane-miejsca-w-pamięci)
3. [Liczby i ich rozmiary](#3-liczby-i-ich-rozmiary)
4. [Tekst](#4-tekst)
5. [Podejmowanie decyzji](#5-podejmowanie-decyzji)
6. [Pętle](#6-pętle)
7. [Funkcje](#7-funkcje)
8. [Tablice](#8-tablice)
9. [Mapy](#9-mapy)
10. [Struktury, czyli własne typy](#10-struktury-czyli-własne-typy)
11. [Typy wyliczeniowe i match](#11-typy-wyliczeniowe-i-match)
12. [Kiedy coś może się nie udać](#12-kiedy-coś-może-się-nie-udać)
13. [Pamięć: kto sprząta?](#13-pamięć-kto-sprząta)
14. [Wskaźniki](#14-wskaźniki)
15. [Typy generyczne i interfejsy](#15-typy-generyczne-i-interfejsy)
16. [Pliki, moduły i projekty](#16-pliki-moduły-i-projekty)
17. [Biblioteki z C, C++ i Rusta](#17-biblioteki-z-c-c-i-rusta)
18. [SIMD: wiele liczb naraz](#18-simd-wiele-liczb-naraz)
19. [Asembler](#19-asembler)
20. [Testy](#20-testy)
21. [Polecenie `lazuli`](#21-polecenie-lazuli)

---

## 1. Pierwszy program

Utwórz plik `hello.lzu`:

```go
fn main() {
    print("Cześć!")
}
```

i uruchom go:

```sh
lazuli run hello.lzu
```

Co się stało? Kompilator `lazuli` zamienił twój tekst na kod maszynowy (instrukcje, które rozumie procesor), zapisał go jako
program i od razu go uruchomił. Każdy program zaczyna się od `fn main()`, a `print` wypisuje linijkę na ekranie.

`lazuli run` buduje i uruchamia program za jednym razem. Jeśli chcesz dostać plik programu, który możesz zachować albo
komuś wysłać, użyj `build`:

```sh
lazuli build hello.lzu -o hello
./hello
```

To prawdziwy natywny program. Do działania nie potrzebuje zainstalowanego Lazuli, tak samo jak program napisany w C.

Jeśli program ma mieć więcej niż jeden plik, załóż projekt:

```sh
lazuli new gra
cd gra
lazuli run
```

Powstanie folder `gra/` z plikiem `lazuli.toml` (nazwa projektu i miejsce, od którego się zaczyna) oraz
`src/main.lzu`. W projekcie nie trzeba podawać nazwy pliku: wystarczy `lazuli run`, `lazuli build` albo `lazuli test`.

Kilka drobiazgów na start:

- `//` zaczyna komentarz. Lazuli pomija wszystko, co stoi po nim w tej linijce.
- Nie ma średników. Jedna linijka to jedna instrukcja.
- `print` przyjmuje dowolnie wiele rzeczy i stawia między nimi spacje: `print("Mam", 30, "lat")`.

## 2. Zmienne, czyli nazwane miejsca w pamięci

Pamięć komputera to długi rząd bajtów, a każdy z nich ma swój numer (*adres*). Zmienna to nazwa dla kilku takich
bajtów. Mówisz, co ma się w nich znaleźć, a potem posługujesz się nazwą zamiast adresu.

```go
fn main() {
    age := 30
    name := "Ola"
    print(name, "ma", age, "lat")

    age = 31          // nowa wartość w tym samym miejscu
    age += 1          // to samo co  age = age + 1
    print(age)        // 32
}
```

`:=` tworzy nową zmienną, a `=` zmienia taką, która już istnieje. Lazuli sam rozpoznaje typ po wartości: `30` to liczba
całkowita (`int`), a `"Ola"` to tekst (`str`).

Czasem chcesz podać typ samodzielnie. Najpierw piszesz nazwę, potem dwukropek i typ:

```go
fn main() {
    lives: int = 3
    speed: float = 2.5
    letter: char = 'L'
    ready: bool = false
    print(lives, speed, letter, ready)

    score: int          // bez wartości: zaczyna od zera
    print(score)        // 0
}
```

To jedyna zasada dotycząca nazw w Lazuli i obowiązuje wszędzie: w zmiennych, parametrach funkcji i polach struktur.
**Najpierw nazwa, potem typ.**

Wartości, które nigdy się nie zmieniają, to stałe (`const`):

```go
const WIDTH = 640
const GRAVITY: float = 9.8

fn main() {
    print(WIDTH, GRAVITY)
}
```

Jeszcze jedno: jeśli utworzysz zmienną i nigdzie jej nie użyjesz, Lazuli cię ostrzeże, bo to często literówka albo coś
niedokończonego. Jeśli robisz to celowo, zacznij nazwę od `_`, na przykład `_unused`.

## 3. Liczby i ich rozmiary

Każda wartość zajmuje w pamięci kilka bajtów. Bajt to 8 bitów, więc mieści 256 różnych wartości (od 0 do 255).

| Typ | Rozmiar | Co przechowuje |
|---|---|---|
| `int` | 8 bajtów | liczby całkowite, mniej więcej ±9 trylionów. Domyślny wybór. |
| `float` | 8 bajtów | liczby z przecinkiem, np. `2.5` (w kodzie piszemy kropkę) |
| `bool` | 1 bajt | `true` albo `false` |
| `char` | 1 bajt | jeden znak, np. `'a'` |
| `i8` `i16` `i32` `i64` | 1, 2, 4, 8 bajtów | liczby całkowite, także ujemne |
| `u8` `u16` `u32` `u64` | 1, 2, 4, 8 bajtów | liczby całkowite od zera w górę (`u` od *unsigned*, czyli bez znaku) |
| `f32` `f64` | 4, 8 bajtów | liczby z przecinkiem, mniej lub bardziej dokładne |

Na co dzień wystarczą `int` i `float`. Typy z rozmiarem przydają się wtedy, gdy rozmiar ma znaczenie: w formatach
plików, pikselach, pakietach sieciowych albo bibliotekach C.

```go
fn main() {
    print(7 / 2)              // 3: dwie liczby całkowite dają liczbę całkowitą
    print(7.0 / 2)            // 3.5
    print(7 % 2)              // 1: reszta z dzielenia
    print(float(7) / 2)       // 3.5: najpierw zamiana na float
    print(int(9.99))          // 9: część po przecinku jest odcinana

    small: u8 = 255
    small += 1
    print(small)              // 0: bajt nie pomieści 256, więc licznik się przekręca, tak jak w sprzęcie

    big := 1_000_000          // _ jest tylko po to, żeby łatwiej się czytało
    color := 0xFF8800         // zapis szesnastkowy, często używany do kolorów
    print(big, color)
}
```

Mniejszy typ sam zmieści się w większym. W drugą stronę trzeba to napisać wprost, np. `i32(x)`, bo wartość może się
nie zmieścić. Jeśli zapomnisz, Lazuli ci o tym powie:

```
game.lzu:3:14: error: 'y' must be i32, but this is int
   |
 3 |     y: i32 = x
   |              ^
   = help: use i32(...) to convert
```

(Komunikaty kompilatora są po angielsku.)

Dzielenie liczby całkowitej przez zero nie robi nic przypadkowego: program się zatrzymuje i mówi, w której linijce to
się stało.

## 4. Tekst

Tekst to typ `str`. W pamięci jest to rząd bajtów (po jednym na literę, jeśli to zwykłe litery bez polskich znaków)
razem z długością.

```go
fn main() {
    name := "Ada"
    hp := 7

    print("Cześć " + name + "!")             // + łączy teksty
    print("Cześć \(name), masz \(hp) hp")    // \( ) wstawia wartość do tekstu
    print("następna tura: \(hp - 1)")        // można tam wpisać dowolne wyrażenie

    print(name.len)              // 3
    print(name[0])               // A: pierwszy znak
    print(name.upper())          // ADA
    print("a,b,c".split(","))    // ["a", "b", "c"]
    print("  hej  ".trim())      // hej
    print(str(42) + "!")         // liczba zamieniona na tekst
    print(int("42") or 0)        // tekst zamieniony na liczbę (albo 0, jeśli to nie liczba, patrz część 12)

    for c in "abc" {             // po jednym znaku
        print(c)
    }
}
```

Inne przydatne metody: `contains`, `starts_with`, `ends_with`, `find`, `replace`, `sub(start, end)`, `lower`, `repeat`.

Polskie litery działają w tekście bez problemu, ale każda z nich zajmuje dwa bajty, więc `"żółw".len` to 7, a nie 4.

Tekst na kilka linijek wpisuje się między `"""`:

```go
fn main() {
    menu := """
        1. Graj
        2. Wyjdź
        """
    print(menu)
}
```

Wspólne wcięcie na początku linijek zostanie usunięte.

## 5. Podejmowanie decyzji

```go
fn main() {
    hp := 15

    if hp <= 0 {
        print("koniec gry")
    } else if hp < 20 {
        print("uważaj!")
    } else {
        print("wszystko w porządku")
    }
}
```

Porównania to `==` `!=` `<` `<=` `>` `>=`. Łączy się je przez `&&` (i), `||` (lub) oraz `!` (nie):
`if hp > 0 && !paused { }`.

`if` może też dawać wartość, więc nie potrzebujesz zmiennej, którą wypełnisz później:

```go
fn main() {
    hp := 15
    mood := if hp < 20 { "zmartwiony" } else { "zadowolony" }
    print(mood)
}
```

## 6. Pętle

```go
fn main() {
    for i in 0..5 {          // 0, 1, 2, 3, 4  (na 5 pętla się zatrzymuje, więc 5 już nie ma)
        print(i)
    }

    count := 3
    while count > 0 {        // powtarza, dopóki warunek jest spełniony
        print(count)
        count -= 1
    }

    for i in 0..10 {
        if i == 2 {
            continue         // pomiń resztę tego obrotu
        }
        if i == 5 {
            break            // wyjdź z pętli
        }
        print(i)             // 0 1 3 4
    }
}
```

`for x in coś` przechodzi też przez tablice, teksty i mapy. Zobaczysz to niżej.

## 7. Funkcje

Funkcja to kawałek kodu z nazwą, który możesz uruchamiać wiele razy.

```go
fn add(a: int, b: int) -> int {
    return a + b
}

fn greet(name: str) {
    print("Cześć,", name)
}

fn main() {
    print(add(2, 3))     // 5
    greet("Ola")
}
```

Parametry podlegają tej samej zasadzie co zmienne, czyli najpierw nazwa: `a: int`. `-> int` mówi, co funkcja zwraca.
Funkcja, która nic nie zwraca, nie ma strzałki.

**Co dostaje funkcja?** *Kopię* każdej wartości. Gdyby `greet` zmieniła `name`, zmienna u wywołującego zostałaby taka
sama. Dzięki temu funkcja nie zmieni ci danych za plecami.

Jeśli *chcesz*, żeby funkcja zmieniła twoją zmienną, napisz `mut`, i to w obu miejscach: tam, gdzie funkcja jest
zdefiniowana, i tam, gdzie ją wywołujesz. Wtedy każdy, kto czyta wywołanie, widzi, że coś się zmieni:

```go
fn heal(mut hp: int, by: int) {
    hp += by
}

fn main() {
    hp := 10
    heal(mut hp, 5)
    print(hp)            // 15
}
```

Pod spodem `mut` przekazuje adres zmiennej zamiast kopii. To wskaźnik (część 14), tylko bez składni wskaźników.

Funkcje też są wartościami. Możesz trzymać funkcję w zmiennej albo napisać ją od razu tam, gdzie jest potrzebna:

```go
fn double(x: int) -> int {
    return x * 2
}

fn main() {
    f: fn(int) -> int = double
    print(f(21))                         // 42

    n := 10
    add_n := fn(x: int) -> int { return x + n }
    print(add_n(5))                      // 15
}
```

## 8. Tablice

Tablica to wiele wartości tego samego typu, ułożonych w pamięci jedna za drugą. `[]int` oznacza „tablicę intów”.

```go
fn main() {
    nums := [10, 20, 30]

    print(nums[0])       // 10: pozycje liczy się od 0
    print(nums.len)      // 3

    nums.push(40)        // dodaj na końcu
    nums[1] = 25         // zmień jeden element
    print(nums)          // [10, 25, 30, 40]

    for n in nums {
        print(n)
    }
    for i, n in nums {   // razem z pozycją
        print(i, n)
    }

    names: []str         // pusta tablica tekstów
    names.push("Ania")
    print(names)
}
```

Jak to wygląda w pamięci? Sama zmienna jest mała: trzyma informację, gdzie leżą elementy, ile ich jest i na ile jest
zarezerwowane miejsce. Elementy leżą w osobnym kawałku pamięci, który rośnie, kiedy dodasz przez `push` więcej, niż
się mieści.

Jeśli poprosisz o pozycję, której nie ma, dostaniesz jasny komunikat, a nie odczyt przypadkowej pamięci:

```
game.lzu:4: runtime error: index 5 is out of range (the length is 3)
```

Tablice mają też: `pop()`, `insert(i, x)`, `remove(i)`, `clear()`, `contains(x)`, `find(x)`, `sort()`, `reverse()`,
`slice(start, end)`, a tablice tekstów także `join(", ")`.

Możesz im też przekazać małą funkcję, która o czymś decyduje:

```go
fn main() {
    nums := [5, -2, 8, -1, 3]

    positive := nums.filter(fn(n) { return n > 0 })      // [5, 8, 3]
    doubled := nums.map(fn(n: int) -> int { return n * 2 })
    print(positive, doubled)

    nums.sort_by(fn(a, b) { return a > b })              // od największej
    print(nums)
    print(nums.any(fn(n) { return n > 7 }))              // true
}
```

## 9. Mapy

Mapa znajduje wartość po kluczu, tak jak słownik znajduje znaczenie po słowie.

```go
fn main() {
    ages := ["ania": 31, "bartek": 25]

    ages["celina"] = 40          // dodaj albo zmień
    print(ages["ania"])          // 31
    print(ages.has("zenek"))     // false
    print(ages.get("zenek", 0))  // 0: wartość na wypadek, gdyby klucza nie było

    for name, age in ages {      // w kolejności dodawania
        print(name, age)
    }

    counts: map[str]int
    for word in "a b a c a".split(" ") {
        counts[word] += 1        // nowy klucz zaczyna od 0
    }
    print(counts)
}
```

Typ mapy zapisuje się jako `map[klucz]wartość`, więc `map[str]int` to mapa z tekstu na liczby całkowite.

## 10. Struktury, czyli własne typy

Struktura łączy kilka wartości pod jedną nazwą. W pamięci jej pola leżą po prostu obok siebie.

```go
struct Player {
    name: str
    hp: int = 100        // wartość domyślna
    x: float
    y: float
}

fn main() {
    p := Player(name: "Ania", x: 1.5, y: 2.0)   // pola po nazwie, w dowolnej kolejności
    q := Player("Bartek", 50, 0.0, 0.0)         // albo wszystkie, po kolei
    p.hp -= 10
    print(p.name, p.hp)                          // Ania 90
    print(q)                                     // cała struktura, razem z nazwami pól
}
```

Pola, których nie podasz, dostają wartość domyślną albo zero.

**Metody** to funkcje należące do typu. W środku `self` oznacza wartość, na której wywołano metodę:

```go
struct Player {
    name: str
    hp: int = 100
}

fn Player.hit(damage: int) {
    self.hp -= damage
}

fn Player.alive() -> bool {
    return self.hp > 0
}

fn main() {
    p := Player(name: "Ania")
    p.hit(30)
    print(p.hp, p.alive())       // 70 true
}
```

Struktury mogą zawierać tablice i inne struktury, a tablice mogą zawierać struktury. Kiedy struktura znika, znika też
wszystko, co jest w środku (część 13).

## 11. Typy wyliczeniowe i match

Typ wyliczeniowy (`enum`) ma z góry ustaloną listę możliwych wartości:

```go
enum Dir { Up, Down, Left, Right }

fn opposite(d: Dir) -> Dir {
    return match d {
        Up -> Dir.Down
        Down -> Dir.Up
        Left -> Dir.Right
        Right -> Dir.Left
    }
}

fn main() {
    d := Dir.Left
    print(d, opposite(d))        // Left Right
}
```

`match` porównuje wartość z kilkoma możliwościami i wykonuje tę, która pasuje. Działa też z liczbami i tekstem, a
`else` łapie całą resztę:

```go
fn main() {
    n := 4
    size := match n {
        1, 2, 3 -> "mały"
        4, 5 -> "średni"
        else -> "duży"
    }
    print(size)
}
```

Każda wartość typu wyliczeniowego może też nieść własne dane:

```go
enum Shape {
    Circle(float)
    Rect(float, float)
}

fn area(s: Shape) -> float {
    return match s {
        Circle(r) -> 3.14 * r * r
        Rect(w, h) -> w * h
    }
}

fn main() {
    print(area(Shape.Circle(1.0)), area(Shape.Rect(2.0, 3.0)))
}
```

## 12. Kiedy coś może się nie udać

Niektóre rzeczy mogą się nie udać: pliku może nie być, a tekst może nie być liczbą. W Lazuli to jest część typu, więc
nie da się o tym zapomnieć.

**Wartość, której może nie być**, ma `?` za typem. `null` znaczy „nic tu nie ma”:

```go
fn find_age(name: str) -> int? {
    if name == "ania" {
        return 31
    }
    return null
}

fn main() {
    print(find_age("ania") or 0)     // 31
    print(find_age("zenek") or 0)    // 0: "or" podaje wartość zastępczą

    if age := find_age("ania") {     // wykona się tylko wtedy, gdy jest wartość, i nada jej nazwę
        print("znaleziono", age)
    }
}
```

**Działanie, które może się nie udać**, ma `!` za typem i zwraca `error("...")` z opisem problemu:

```go
fn parse_port(text: str) -> int! {
    n := int(text) or { return error("'\(text)' to nie liczba") }
    if n < 1 || n > 65535 {
        return error("\(n) to nie jest numer portu")
    }
    return n
}

fn main() {
    print(parse_port("8080") or 80)          // 8080
    print(parse_port("abc") or 80)           // 80

    parse_port("99999") or {                 // blok wykona się przy błędzie; err to jego opis
        print("ups:", err)
    }
}
```

Z możliwym błędem można sobie poradzić na trzy sposoby:

- `x or zapas`: użyj wartości zastępczej.
- `x or { ... }`: wykonaj jakiś kod (widzi on `err`). Musi się skończyć przez `return`, `continue`, `break` albo dać
  wartość.
- `try x`: jeśli się nie udało, przekaż ten sam błąd temu, kto wywołał twoją funkcję. Działa to tylko w funkcji, która
  sama ma `!`.

`main` też może go mieć: `fn main() -> !`. Wtedy nieudany `try` kończy program i wypisuje opis błędu.

```go
fn main() -> ! {
    text := try read_file("notatki.txt")     // nie ma pliku? program się zatrzyma i powie dlaczego
    print(text.len, "bajtów")
}
```

## 13. Pamięć: kto sprząta?

Każdy program potrzebuje pamięci na swoje wartości i musi ją oddać, kiedy już jej nie potrzebuje. Jeśli nigdy jej
nie oddaje, zużywa coraz więcej. Jeśli odda za wcześnie, czyta śmieci. Wiele języków rozwiązuje to *garbage
collectorem*, czyli pomocnikiem, który co jakiś czas szuka pamięci, której nikt już nie używa, i ją zwalnia. To
kosztuje czas i nie wiadomo, kiedy się uruchomi.

Lazuli nie ma garbage collectora. Zasada jest prosta:

> **Wartość należy do jednej zmiennej. Kiedy kończy się blok `{ }` tej zmiennej, wartość jest zwalniana.**

```go
fn main() {
    for i in 0..3 {
        words := ["a", "b", "c"]     // tutaj pamięć jest zajmowana...
        print(i, words.len)
    }                                // ...a tutaj oddawana, w każdym obrocie pętli
}
```

Nie ma więc `free`, o którym można zapomnieć, i nic nie działa w tle. Kompilator wstawia sprzątanie dokładnie w
miejscu, w którym kończy się blok.

Przypisanie albo przekazanie tablicy lub struktury tworzy kopię, więc dwie zmienne nigdy przypadkiem nie dzielą tej
samej pamięci:

```go
fn main() {
    a := [1, 2, 3]
    b := a           // b dostaje własną kopię
    b.push(4)
    print(a, b)      // [1, 2, 3] [1, 2, 3, 4]
}
```

Kopiowanie dużej tablicy zajmuje czas, więc Lazuli pomija kopię, kiedy widzi, że oryginał nie będzie już używany (na
przykład przy `return`). Jeśli chcesz, żeby funkcja pracowała na twojej tablicy bez kopiowania, użyj `mut` (część 7).

**`defer`** wykonuje linijkę na końcu bloku, niezależnie od tego, jak się on skończy. Przydaje się do zamykania
różnych rzeczy:

```go
fn main() {
    print("otwieram")
    defer print("zamykam")       // wykona się na końcu, nawet przy wcześniejszym return
    print("pracuję")
}
```

## 14. Wskaźniki

Wskaźnik to adres, czyli liczba, która mówi, gdzie w pamięci coś leży. `ptr[int]` to „adres inta”.

```go
fn double(p: ptr[int]) {
    p.value = p.value * 2        // .value to to, co leży pod tym adresem
}

fn main() {
    x := 21
    p := addr(x)                 // addr(x): gdzie mieszka x
    double(p)
    print(x)                     // 42

    nothing: ptr[int] = null     // adres, który nigdzie nie wskazuje
    print(nothing == null)       // true
}
```

Użycie wskaźnika, który jest `null`, zatrzymuje program z komunikatem, zamiast wywalić go w przypadkowym miejscu.

Na co dzień wskaźniki nie są potrzebne, bo większość przypadków załatwia `mut`. Przydają się do dwóch rzeczy: do
bibliotek C, które używają ich na każdym kroku, i do danych, które mają przeżyć swój blok, na przykład listy
wiązanej. Do tego służy `new(...)`, które kładzie wartość na *stercie* (w pamięci, która zostaje, dopóki jej nie
oddasz), oraz `free(...)`, które ją oddaje:

```go
struct Node {
    value: int
    next: ptr[Node]
}

fn main() {
    head: ptr[Node] = null
    for i in 0..3 {
        head = new(Node(value: i, next: head))
    }

    n := head
    while n != null {
        print(n.value)               // 2 1 0
        next := n.next
        free(n)                      // zajęte przez new, więc trzeba oddać
        n = next
    }
}
```

To jedyna pamięć, którą zarządzasz samodzielnie: co weźmiesz przez `new` (albo `malloc` z C), oddajesz przez `free`.

## 15. Typy generyczne i interfejsy

**Typy generyczne** pozwalają napisać coś raz dla wielu typów. `T` oznacza „jakiś typ, ustalony dopiero przy
użyciu”:

```go
fn biggest[T](a: T, b: T) -> T {
    if a > b {
        return a
    }
    return b
}

struct Stack[T] {
    items: []T
}

fn Stack[T].push(x: T) {
    self.items.push(x)
}

fn main() {
    print(biggest(3, 9), biggest("ant", "bee"))
    s := Stack[str]()
    s.push("hej")
    print(s.items)
}
```

Kompilator tworzy osobną wersję dla każdego użytego typu, więc w czasie działania programu nic to nie kosztuje.

**Interfejs** opisuje, co typ *potrafi*. Pasuje do niego każda struktura z takimi metodami i nie trzeba tego nigdzie
deklarować:

```go
interface Shape {
    fn area() -> float
}

struct Circle {
    r: float
}

struct Rect {
    w: float
    h: float
}

fn Circle.area() -> float {
    return 3.14 * self.r * self.r
}

fn Rect.area() -> float {
    return self.w * self.h
}

fn main() {
    shapes: []Shape = [Circle(1.0), Rect(2.0, 3.0)]
    for s in shapes {
        print(s.area())
    }
}
```

## 16. Pliki, moduły i projekty

Odczyt i zapis plików:

```go
fn main() -> ! {
    try write_file("notatka.txt", "cześć\n")
    text := try read_file("notatka.txt")
    print(text)
    try delete_file("notatka.txt")

    name := input("Jak masz na imię? ")      // linijka wpisana z klawiatury
    print("Cześć,", name)
}
```

Kiedy program rośnie, podziel go na pliki. Każdy plik `.lzu` to *moduł*. Importujesz go po nazwie, bez `.lzu`, a do
tego, co jest w środku, odwołujesz się przez kropkę:

```go
// shapes.lzu
fn square(x: int) -> int {
    return x * x
}
```

```go
// main.lzu
import shapes

fn main() {
    print(shapes.square(4))
}
```

Foldery też działają: `import ui/button`, a z krótszą nazwą `import ui/button as btn`.

## 17. Biblioteki z C, C++ i Rusta

Lazuli nie ma dużej biblioteki standardowej. Nie potrzebuje jej, bo może korzystać z bibliotek, które już istnieją:
tysięcy bibliotek napisanych w C, C++ i Ruście. Importujesz nagłówek C i wywołujesz to, co w nim jest. Lazuli sam
czyta nagłówek, więc nie trzeba niczego przepisywać ręcznie:

```go
import "stdio.h"
import "math.h"

fn main() {
    printf("%d + %d = %d\n", 2, 3, 5)
    print(sqrt(2.0), M_PI)
}
```

Jeśli biblioteka nie należy do systemowej biblioteki C, dopisz jeszcze `link` z jej nazwą, tak jak podajesz `-l`
kompilatorowi C:

```go
import "GLFW/glfw3.h"
link "glfw"
```

`link` przyjmuje też twoje własne pliki źródłowe i sam je buduje:

- `link "helpers.c"` buduje plik C i dołącza go do programu.
- `link "engine.cpp"` robi to samo z plikiem C++.
- `link "mylib/Cargo.toml"` buduje bibliotekę (crate) w Ruście przez cargo i ją dołącza.

Nagłówki C++ też można importować bezpośrednio (`import "engine.hpp"`): przestrzenie nazw zamieniają się w
`geo.length(v)`, a przeciążenia, argumenty domyślne i referencje działają. Dla Rusta piszesz mały nagłówek C z
funkcjami, które biblioteka udostępnia (albo generujesz go narzędziem `cbindgen`).

Kiedy funkcja z C chce wskaźnika, podaj jej `addr(x)` albo `list.ptr` dla elementów tablicy. Struktury i unie z C,
stałe z `#define` oraz callbacki (`addr(my_function)`) działają. Przykłady z GLFW, OpenGL, Vulkanem, raylibem i LLVM
znajdziesz w `examples/`.

## 18. SIMD: wiele liczb naraz

Współczesne procesory mają szerokie rejestry, które mieszczą kilka liczb obok siebie i wykonują na wszystkich tę samą
operację jedną instrukcją. Nazywa się to SIMD (Single Instruction, Multiple Data). W Lazuli to zwykły typ: `f32x8` to
osiem liczb `f32` obok siebie.

```go
fn main() {
    a := f32x8(1, 2, 3, 4, 5, 6, 7, 8)
    b := f32x8(10.0)                 // ta sama liczba na wszystkich ośmiu miejscach
    c := a * b + 1.0                 // osiem mnożeń i osiem dodawań naraz
    print(c)
    print(c.sum(), c.max())
}
```

Zwykle przechodzi się w ten sposób przez tablicę, po osiem wartości naraz:

```go
fn sum_all(list: []f32) -> f32 {
    acc := f32x8(0.0)
    i := 0
    while i + 8 <= list.len {
        acc = acc + f32x8(list, i)   // od list[i] do list[i+7], wczytane razem
        i += 8
    }
    total := acc.sum()
    while i < list.len {             // te kilka, które zostały
        total += list[i]
        i += 1
    }
    return total
}

fn main() {
    nums: []f32
    for i in 0..100 {
        nums.push(f32(i))
    }
    print(sum_all(nums))             // 4950
}
```

Wektory są w różnych rozmiarach: `f32x4`, `f32x8`, `f64x4`, `i32x8`, `i8x32`, `u8x16` i inne. Mają `min`, `max`, `abs`,
`sqrt`, `select(...)` i wiele więcej, a `v.store(list, i)` zapisuje wektor z powrotem do tablicy.

Domyślnie program działa na każdym procesorze x86-64 (albo ARM64). Zbuduj go z `--cpu native`, żeby użyć wszystkiego,
co ma twój procesor, na przykład AVX2 albo AVX-512. `examples/simd.lzu` mierzy, o ile to przyspiesza.

## 19. Asembler

Kiedy potrzebujesz jednej konkretnej instrukcji procesora, napisz ją w `asm`. Zmienne wstawiasz w `{ }`, a `mut`
oznacza te, które instrukcja zmienia:

```go
fn main() {
    total := 40
    two := 2
    asm("add {total}, {two}", mut total, two)
    print(total)                 // 42
}
```

Na x86-64 obowiązuje składnia Intela. Kiedy instrukcja potrzebuje konkretnego rejestru, podaj jego nazwę:
`asm("cpuid", eax: mut a, ebx: mut b, ecx: mut c, edx: mut d)`. Na ARM64 piszesz instrukcje ARM, a rozmiary rejestrów
są dobierane automatycznie.

## 20. Testy

Testy piszesz zaraz obok kodu:

```go
fn add(a: int, b: int) -> int {
    return a + b
}

test "dodawanie działa" {
    assert(add(2, 3) == 5)
    assert(add(-1, 1) == 0, "liczby przeciwne dają zero")
}
```

`lazuli test plik.lzu` (albo samo `lazuli test` w projekcie) uruchamia każdy test osobno i pokazuje, które się nie
powiodły i dlaczego. Testy nie wchodzą do zwykłego programu.

## 21. Polecenie `lazuli`

| Polecenie | Co robi |
|---|---|
| `lazuli new gra` | zakłada nowy projekt |
| `lazuli run [plik]` | buduje i uruchamia |
| `lazuli build [plik] -o nazwa` | buduje plik programu |
| `lazuli test [plik]` | uruchamia bloki `test` |
| `lazuli fmt plik` | układa kod w standardowy sposób |
| `lazuli ir plik` | pokazuje LLVM IR, czyli etap przed kodem maszynowym |
| `lazuli lsp` | serwer języka dla edytorów (VS Code, Kate i innych) |

Przydatne opcje:

- `--cpu native` używa wszystkiego, co potrafi twój procesor.
- `-g` dodaje informacje dla debuggera (gdb, lldb).
- `-O0` wyłącza optymalizację, więc budowanie jest szybsze, a debugowanie łatwiejsze.
- `--target windows`, `arm64`, `macos` albo `android` buduje program na inny system.

Kiedy program zatrzyma się z błędem w czasie działania, pokaże linijkę i łańcuch wywołań, który do niej doprowadził.

---

To cały język. Żeby iść dalej, przeczytaj programy w [`examples/`](../../examples), zrób coś małego i rozbudowuj to
krok po kroku. Miłej zabawy!
