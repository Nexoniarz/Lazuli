# Lazuli for Visual Studio Code

Support for the [Lazuli](https://github.com/Nexoniarz/Lazuli) programming language (`.lzu` files):

- **Syntax highlighting**, bracket matching, comments with `Ctrl+/`
- **Errors as you type**: the real compiler checks the file (`lazuli lsp`)
- **Completion**: variables, functions, structs, keywords, built-ins, struct fields and array/str methods after `.`, names from imported C headers
- **Hover** shows types and signatures; **Go to Definition** (F12); **Outline** of functions and structs; **parameter hints**
- **Run** button (▶ in the editor title, or `Ctrl+F5`) and **Lazuli: Build This File**; compile errors land in the Problems panel
- Snippets: `main`, `fn`, `fnr`, `struct`, `if`, `ife`, `for`, `foreach`, `while`, `input`, `fnv` (a function value), `fnm` (a mut parameter), `sortby`, `asm`, `interface`, `ifv`, `fno`, …

## Requirements

Lazuli 2.3 or newer. The extension runs `lazuli` from your PATH; if it lives somewhere else,
set **Lazuli: Path** (`lazuli.path`) to the full path of `lazuli` / `lazuli.exe`.
