# The Lazuli guide

Hi! This guide takes you from your first line of Lazuli to pointers, C libraries and SIMD. Read it in order, as each
part uses the ones before it. Every example is a whole program, or a part of one, that you can paste into a file and
run.

Lazuli tries to tell you what the computer is really doing, so you'll see words like *memory*, *bytes* and *address*
early on. Don't worry, none of it is magic. If you know that a computer keeps everything as numbers in memory, you
already know the most important part.

> 🇵🇱 [Polska wersja](../pl/przewodnik.md)

**Contents**

1. [Your first program](#1-your-first-program)
2. [Variables: named places in memory](#2-variables-named-places-in-memory)
3. [Numbers and how big they are](#3-numbers-and-how-big-they-are)
4. [Text](#4-text)
5. [Making decisions](#5-making-decisions)
6. [Loops](#6-loops)
7. [Functions](#7-functions)
8. [Arrays](#8-arrays)
9. [Maps](#9-maps)
10. [Structs: your own types](#10-structs-your-own-types)
11. [Enums and match](#11-enums-and-match)
12. [When something can go wrong](#12-when-something-can-go-wrong)
13. [Memory: who cleans up?](#13-memory-who-cleans-up)
14. [Pointers](#14-pointers)
15. [Generics and interfaces](#15-generics-and-interfaces)
16. [Files, modules and projects](#16-files-modules-and-projects)
17. [Using C, C++ and Rust libraries](#17-using-c-c-and-rust-libraries)
18. [SIMD: many numbers at once](#18-simd-many-numbers-at-once)
19. [Assembly](#19-assembly)
20. [Tests](#20-tests)
21. [The `lazuli` command](#21-the-lazuli-command)

---

## 1. Your first program

Make a file called `hello.lzu`:

```go
fn main() {
    print("Hello!")
}
```

and run it:

```sh
lazuli run hello.lzu
```

What happened? `lazuli` turned your text into machine code (the instructions your processor understands), saved it as
a program and started it. `fn main()` is where every program starts. `print` writes a line on the screen.

`lazuli run` builds and starts the program in one go. To get a program file you can keep or send to someone, use
`build`:

```sh
lazuli build hello.lzu -o hello
./hello
```

That file is a real native program. It doesn't need Lazuli installed to run, just like a program written in C.

For something bigger than one file, start a project:

```sh
lazuli new game
cd game
lazuli run
```

This makes a `game/` folder with `lazuli.toml` (the project's name and where it starts) and `src/main.lzu`. Inside a
project you can leave out the file name: `lazuli run`, `lazuli build`, `lazuli test`.

A few small things to know right away:

- `//` starts a comment. Lazuli ignores everything after it on that line.
- There are no semicolons. One line is one statement.
- `print` takes any number of things and puts a space between them: `print("I am", 30, "years old")`.

## 2. Variables: named places in memory

Your computer's memory is a long row of bytes, each with its own number (its *address*). A variable is a name for a
few of those bytes. You say what goes there, and from then on you use the name, not the address.

```go
fn main() {
    age := 30
    name := "Ola"
    print(name, "is", age)

    age = 31          // put a new value in the same place
    age += 1          // the same as  age = age + 1
    print(age)        // 32
}
```

`:=` makes a new variable and `=` changes one that already exists. Lazuli works out the type from the value: `30` is a
whole number (`int`), `"Ola"` is text (`str`).

Sometimes you want to say the type yourself. The name comes first, then a colon and the type:

```go
fn main() {
    lives: int = 3
    speed: float = 2.5
    letter: char = 'L'
    ready: bool = false
    print(lives, speed, letter, ready)

    score: int          // no value given: it starts at zero
    print(score)        // 0
}
```

This is the one rule for names in Lazuli, and it is the same everywhere: in variables, function parameters and struct
fields. **The name first, then the type.**

Values that never change are `const`:

```go
const WIDTH = 640
const GRAVITY: float = 9.8

fn main() {
    print(WIDTH, GRAVITY)
}
```

One more thing: if you make a variable and never use it, Lazuli warns you, because it is often a typo or something you
forgot to finish. If that's on purpose, start the name with `_`, like `_unused`.

## 3. Numbers and how big they are

Every value takes up some bytes in memory. One byte is 8 bits, so it can hold 256 different values (0 to 255).

| Type | Size | Holds |
|---|---|---|
| `int` | 8 bytes | whole numbers, about ±9 quintillion. Use this one by default. |
| `float` | 8 bytes | numbers with a decimal point, like `2.5` |
| `bool` | 1 byte | `true` or `false` |
| `char` | 1 byte | one character, like `'a'` |
| `i8` `i16` `i32` `i64` | 1, 2, 4, 8 bytes | whole numbers that can be negative |
| `u8` `u16` `u32` `u64` | 1, 2, 4, 8 bytes | whole numbers from 0 up (`u` means *unsigned*, no minus sign) |
| `f32` `f64` | 4, 8 bytes | decimal numbers, less or more precise |

For everyday code, `int` and `float` are enough. The sized types are for when the exact size matters: file formats,
pixels, network packets, or C libraries.

```go
fn main() {
    print(7 / 2)              // 3: two whole numbers give a whole number
    print(7.0 / 2)            // 3.5
    print(7 % 2)              // 1: what's left over after dividing
    print(float(7) / 2)       // 3.5: convert first
    print(int(9.99))          // 9: the part after the point is dropped

    small: u8 = 255
    small += 1
    print(small)              // 0: a byte can't hold 256, so it wraps around, just like the hardware does

    big := 1_000_000          // _ is only there to make it easier to read
    color := 0xFF8800         // hexadecimal, often used for colors
    print(big, color)
}
```

A smaller type fits into a bigger one by itself. The other way around you have to say so with a conversion, like
`i32(x)`, because a value might not fit. If you forget, Lazuli tells you:

```
game.lzu:3:14: error: 'y' must be i32, but this is int
   |
 3 |     y: i32 = x
   |              ^
   = help: use i32(...) to convert
```

Dividing a whole number by zero doesn't do something random: the program stops and tells you which line did it.

## 4. Text

Text is `str`. In memory it is a row of bytes (one per letter, for plain English letters) plus its length.

```go
fn main() {
    name := "Ada"
    hp := 7

    print("Hi " + name + "!")                 // + joins text
    print("Hi \(name), you have \(hp) hp")    // \( ) puts a value inside the text
    print("next turn: \(hp - 1)")             // any expression works there

    print(name.len)              // 3
    print(name[0])               // A: the first character
    print(name.upper())          // ADA
    print("a,b,c".split(","))    // ["a", "b", "c"]
    print("  hi  ".trim())       // hi
    print(str(42) + "!")         // a number made into text
    print(int("42") or 0)        // text made into a number (or 0 if it isn't one, see part 12)

    for c in "abc" {             // one character at a time
        print(c)
    }
}
```

Other useful ones: `contains`, `starts_with`, `ends_with`, `find`, `replace`, `sub(start, end)`, `lower`, `repeat`.

Text over several lines goes between `"""`:

```go
fn main() {
    menu := """
        1. Play
        2. Quit
        """
    print(menu)
}
```

The shared indentation at the start of the lines is removed for you.

## 5. Making decisions

```go
fn main() {
    hp := 15

    if hp <= 0 {
        print("game over")
    } else if hp < 20 {
        print("careful!")
    } else {
        print("all good")
    }
}
```

Comparisons are `==` `!=` `<` `<=` `>` `>=`. To combine them, use `&&` (and), `||` (or) and `!` (not):
`if hp > 0 && !paused { }`.

`if` can also give you a value, so you don't need a variable you fill in later:

```go
fn main() {
    hp := 15
    mood := if hp < 20 { "worried" } else { "happy" }
    print(mood)
}
```

## 6. Loops

```go
fn main() {
    for i in 0..5 {          // 0, 1, 2, 3, 4  (5 is where it stops, so it isn't included)
        print(i)
    }

    count := 3
    while count > 0 {        // repeats as long as this is true
        print(count)
        count -= 1
    }

    for i in 0..10 {
        if i == 2 {
            continue         // skip the rest of this round
        }
        if i == 5 {
            break            // leave the loop
        }
        print(i)             // 0 1 3 4
    }
}
```

`for x in something` also goes through arrays, text and maps, as you'll see below.

## 7. Functions

A function is a piece of code with a name that you can run again and again.

```go
fn add(a: int, b: int) -> int {
    return a + b
}

fn greet(name: str) {
    print("Hi,", name)
}

fn main() {
    print(add(2, 3))     // 5
    greet("Ola")
}
```

The parameters follow the same rule as variables, name first: `a: int`. `-> int` says what the function gives back.
A function that gives nothing back has no arrow.

**What does a function get?** A *copy* of each value. If `greet` changed `name`, the caller's variable wouldn't
change. That keeps things safe: a function can't change your data behind your back.

When you *do* want a function to change your variable, say `mut`, both where the function is written and where it's
called. Then anyone reading the call can see that something will change:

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

Under the hood, `mut` passes the variable's address instead of a copy. It's a pointer (part 14) without the pointer
syntax.

Functions are values too. You can keep one in a variable, or write one right where you need it:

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

## 8. Arrays

An array is many values of the same type, one after another in memory. `[]int` means "an array of ints".

```go
fn main() {
    nums := [10, 20, 30]

    print(nums[0])       // 10: positions start at 0
    print(nums.len)      // 3

    nums.push(40)        // add at the end
    nums[1] = 25         // change one
    print(nums)          // [10, 25, 30, 40]

    for n in nums {
        print(n)
    }
    for i, n in nums {   // with the position too
        print(i, n)
    }

    names: []str         // an empty array of text
    names.push("Ann")
    print(names)
}
```

How it looks in memory: the variable itself is small. It holds where the elements are, how many there are, and how
much room is reserved. The elements live in a separate block of memory, which grows when you `push` more than fits.

If you ask for a position that doesn't exist, you get a clear message instead of reading random memory:

```
game.lzu:4: runtime error: index 5 is out of range (the length is 3)
```

Some more of what arrays can do: `pop()`, `insert(i, x)`, `remove(i)`, `clear()`, `contains(x)`, `find(x)`, `sort()`,
`reverse()`, `slice(start, end)`, and for text `join(", ")`.

You can also give them a small function to decide things:

```go
fn main() {
    nums := [5, -2, 8, -1, 3]

    positive := nums.filter(fn(n) { return n > 0 })      // [5, 8, 3]
    doubled := nums.map(fn(n: int) -> int { return n * 2 })
    print(positive, doubled)

    nums.sort_by(fn(a, b) { return a > b })              // biggest first
    print(nums)
    print(nums.any(fn(n) { return n > 7 }))              // true
}
```

## 9. Maps

A map finds a value by a key, like a dictionary finds a definition by a word.

```go
fn main() {
    ages := ["ann": 31, "bob": 25]

    ages["cy"] = 40              // add or change
    print(ages["ann"])           // 31
    print(ages.has("zed"))       // false
    print(ages.get("zed", 0))    // 0: a value for when the key isn't there

    for name, age in ages {      // in the order they were added
        print(name, age)
    }

    counts: map[str]int
    for word in "a b a c a".split(" ") {
        counts[word] += 1        // a new key starts at 0
    }
    print(counts)
}
```

The type of a map is written `map[key]value`, so `map[str]int` is a map from text to whole numbers.

## 10. Structs: your own types

A struct puts a few values together under one name. In memory, its fields simply sit next to each other.

```go
struct Player {
    name: str
    hp: int = 100        // a default value
    x: float
    y: float
}

fn main() {
    p := Player(name: "Ann", x: 1.5, y: 2.0)    // fields by name, in any order
    q := Player("Bob", 50, 0.0, 0.0)             // or all of them, in order
    p.hp -= 10
    print(p.name, p.hp)                           // Ann 90
    print(q)                                      // the whole struct, with field names
}
```

Fields you don't give start at their default, or at zero.

**Methods** are functions that belong to a type. Inside, `self` is the value the method was called on:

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
    p := Player(name: "Ann")
    p.hit(30)
    print(p.hp, p.alive())       // 70 true
}
```

Structs can hold arrays and other structs, and arrays can hold structs. When a struct goes away, everything inside it
goes away too (part 13).

## 11. Enums and match

An enum is a type with a fixed list of possible values:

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

`match` checks a value against several options and runs the one that fits. It also works with numbers and text, and
`else` catches everything else:

```go
fn main() {
    n := 4
    size := match n {
        1, 2, 3 -> "small"
        4, 5 -> "medium"
        else -> "large"
    }
    print(size)
}
```

Each value of an enum can also carry its own data:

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

## 12. When something can go wrong

Some things can fail: a file might not be there, or some text might not be a number. Lazuli makes that part of the type,
so you can't forget about it.

**A value that might be missing** has a `?` after its type. `null` means "nothing here":

```go
fn find_age(name: str) -> int? {
    if name == "ann" {
        return 31
    }
    return null
}

fn main() {
    print(find_age("ann") or 0)      // 31
    print(find_age("zed") or 0)      // 0: "or" gives a fallback

    if age := find_age("ann") {      // only runs when there is a value, and names it
        print("found", age)
    }
}
```

**An action that might fail** has a `!` after its type, and gives back an `error("...")` with a message:

```go
fn parse_port(text: str) -> int! {
    n := int(text) or { return error("'\(text)' is not a number") }
    if n < 1 || n > 65535 {
        return error("\(n) is not a port")
    }
    return n
}

fn main() {
    print(parse_port("8080") or 80)          // 8080
    print(parse_port("abc") or 80)           // 80

    parse_port("99999") or {                 // a block runs on failure; err is the message
        print("oops:", err)
    }
}
```

There are three ways to deal with a possible failure:

- `x or fallback`: use a fallback value.
- `x or { ... }`: run some code (it sees `err`). It has to `return`, `continue`, `break`, or give a value.
- `try x`: if it failed, give the same error back to whoever called you. This only works inside a function that has
  a `!` itself.

`main` can have one too: `fn main() -> !`. Then a `try` that fails ends the program with the message.

```go
fn main() -> ! {
    text := try read_file("notes.txt")       // no file? the program stops and says why
    print(text.len, "bytes")
}
```

## 13. Memory: who cleans up?

Every program needs memory for its values, and it has to give that memory back when it's done. If it never does, it
uses more and more. If it does it too early, it reads garbage. A lot of languages solve this with a *garbage
collector*, a helper that runs now and then, looks for memory nobody uses any more, and frees it. That costs time,
and you can't tell when it will run.

Lazuli has no garbage collector. Its rule is simple:

> **A value belongs to one variable. When that variable's block `{ }` ends, the value is freed.**

```go
fn main() {
    for i in 0..3 {
        words := ["a", "b", "c"]     // memory taken here...
        print(i, words.len)
    }                                // ...and given back here, every round
}
```

So there's no `free` to forget, and nothing runs in the background. The compiler puts the cleanup at the exact spot
where the block ends.

Assigning or passing an array or struct makes a copy, so two variables never share the same memory by accident:

```go
fn main() {
    a := [1, 2, 3]
    b := a           // b gets its own copy
    b.push(4)
    print(a, b)      // [1, 2, 3] [1, 2, 3, 4]
}
```

Copying a big array costs time, so Lazuli skips the copy when it can see the original isn't used any more (for
example, when you `return` it). If you want a function to work on your array without a copy, use `mut` (part 7).

**`defer`** runs a line when the block ends, whichever way it ends. It's handy for closing things:

```go
fn main() {
    print("open")
    defer print("close")         // runs last, even if we return early
    print("work")
}
```

## 14. Pointers

A pointer is an address: a number that says where in memory something is. `ptr[int]` is "the address of an int".

```go
fn double(p: ptr[int]) {
    p.value = p.value * 2        // .value is what's at that address
}

fn main() {
    x := 21
    p := addr(x)                 // addr(x): where x lives
    double(p)
    print(x)                     // 42

    nothing: ptr[int] = null     // an address that points nowhere
    print(nothing == null)       // true
}
```

Using a pointer that is `null` stops the program with a message instead of crashing somewhere random.

You don't need pointers for everyday code, because `mut` covers most cases. They matter for two things: C libraries,
which use them everywhere, and data that has to outlive its block, like a linked list. For that, `new(...)` puts a
value on the *heap* (memory that stays until you give it back), and `free(...)` gives it back:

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
        free(n)                      // you took it with new, so you give it back
        n = next
    }
}
```

This is the only memory you manage yourself: what you take with `new` (or C's `malloc`), you give back with `free`.

## 15. Generics and interfaces

**Generics** let you write something once for many types. `T` stands for "some type, decided when it's used":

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
    s.push("hi")
    print(s.items)
}
```

The compiler makes a separate version for each type you use, so this costs nothing at run time.

An **interface** describes what a type can *do*. Any struct with those methods counts, and you don't have to say so:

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

## 16. Files, modules and projects

Reading and writing files:

```go
fn main() -> ! {
    try write_file("note.txt", "hello\n")
    text := try read_file("note.txt")
    print(text)
    try delete_file("note.txt")

    name := input("Your name? ")       // a line from the keyboard
    print("Hi,", name)
}
```

When a program grows, split it into files. Each `.lzu` file is a *module*. `import` it by its name, without `.lzu`,
and use what's inside with a dot:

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

Folders work too: `import ui/button`, or with a shorter name, `import ui/button as btn`.

## 17. Using C, C++ and Rust libraries

Lazuli has no big library of its own. It doesn't need one, because it can use the libraries that already exist:
thousands of them, written in C, C++ and Rust. You import a C header and call what's in it. Lazuli reads the header
for you, so there is nothing to write by hand:

```go
import "stdio.h"
import "math.h"

fn main() {
    printf("%d + %d = %d\n", 2, 3, 5)
    print(sqrt(2.0), M_PI)
}
```

For a library that isn't part of the system C library, also say `link` with its name, like you would give `-l` to a C
compiler:

```go
import "GLFW/glfw3.h"
link "glfw"
```

`link` also takes your own source files, and builds them for you:

- `link "helpers.c"` builds a C file and adds it to your program.
- `link "engine.cpp"` does the same for a C++ file.
- `link "mylib/Cargo.toml"` builds a Rust crate with cargo and adds it.

C++ headers can be imported directly too (`import "engine.hpp"`): namespaces become `geo.length(v)`, and overloads,
default arguments and references work. For Rust, you write a small C header for the functions the crate exports (or
let `cbindgen` write it).

When a C function wants a pointer, give it `addr(x)`, or `list.ptr` for an array's elements. C structs, unions,
`#define` constants and callbacks (`addr(my_function)`) all work. See `examples/` for GLFW, OpenGL, Vulkan, raylib and
LLVM.

## 18. SIMD: many numbers at once

Modern processors have wide registers that hold several numbers side by side and do the same thing to all of them in
one instruction. That's called SIMD (Single Instruction, Multiple Data). In Lazuli it's a type: `f32x8` is eight `f32`
numbers next to each other.

```go
fn main() {
    a := f32x8(1, 2, 3, 4, 5, 6, 7, 8)
    b := f32x8(10.0)                 // the same number in all eight places
    c := a * b + 1.0                 // eight multiplies and eight adds, at once
    print(c)
    print(c.sum(), c.max())
}
```

The usual way to use it is to go through an array eight values at a time:

```go
fn sum_all(list: []f32) -> f32 {
    acc := f32x8(0.0)
    i := 0
    while i + 8 <= list.len {
        acc = acc + f32x8(list, i)   // list[i] to list[i+7], loaded together
        i += 8
    }
    total := acc.sum()
    while i < list.len {             // the few that are left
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

There are vectors for every size: `f32x4`, `f32x8`, `f64x4`, `i32x8`, `i8x32`, `u8x16` and more. They have `min`,
`max`, `abs`, `sqrt`, `select(...)` and more, and `v.store(list, i)` writes a vector back into an array.

By default your program runs on any x86-64 (or ARM64) processor. Build with `--cpu native` to use everything your own
processor has, like AVX2 or AVX-512. `examples/simd.lzu` measures how much faster it gets.

## 19. Assembly

When you want one exact instruction, write it with `asm`. Variables go in `{ }`, and `mut` marks the ones the
instruction changes:

```go
fn main() {
    total := 40
    two := 2
    asm("add {total}, {two}", mut total, two)
    print(total)                 // 42
}
```

On x86-64 it's Intel syntax. When an instruction needs a specific register, name it:
`asm("cpuid", eax: mut a, ebx: mut b, ecx: mut c, edx: mut d)`. On ARM64 you write ARM instructions, and the register
sizes are picked for you.

## 20. Tests

Write tests right next to your code:

```go
fn add(a: int, b: int) -> int {
    return a + b
}

test "add works" {
    assert(add(2, 3) == 5)
    assert(add(-1, 1) == 0, "adding opposites gives zero")
}
```

`lazuli test file.lzu` (or just `lazuli test` in a project) runs every test on its own and tells you which ones failed
and why. Tests aren't part of the normal program.

## 21. The `lazuli` command

| Command | What it does |
|---|---|
| `lazuli new game` | makes a new project |
| `lazuli run [file]` | builds and runs |
| `lazuli build [file] -o name` | builds a program file |
| `lazuli test [file]` | runs the `test` blocks |
| `lazuli fmt file` | lays out the code the standard way |
| `lazuli ir file` | shows the LLVM IR, the step before machine code |
| `lazuli lsp` | the language server for editors (VS Code, Kate, and others) |

Useful options:

- `--cpu native` uses everything your processor can do.
- `-g` adds debug info for gdb or lldb.
- `-O0` turns off optimisation, which makes builds faster and debugging easier.
- `--target windows`, `arm64`, `macos` or `android` builds for another system.

When a program stops with a runtime error, it shows the line and the chain of calls that led there.

---

That's the whole language. To keep going, read the programs in [`examples/`](../../examples), make something small, and
make it bigger one piece at a time. Have fun!
