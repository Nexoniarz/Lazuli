# Lazuli brand

> 🇵🇱 Opis po polsku jest niżej.

**Name:** Lazuli, from *lapis lazuli*, a deep blue stone with small flecks of gold. Files end in `.lzu`.

**Motto:** *Low-level programming doesn't have to look low-level.*

## Logo

The mark is a hexagon with rounded corners, split into three blues as if lit from the top left, with a white **L**
and one gold dot (the gold in real lapis lazuli). It's simple on purpose: it should still read at 16 pixels. The
wordmark is **Lazuli** in a bold sans-serif, set to the right of the mark. Don't recolor, rotate, stretch, outline or
shade the mark.

| File | Use |
|---|---|
| `logo.svg` / `logo.png` | mark + name, for light backgrounds |
| `logo-dark.svg` / `logo-dark.png` | mark + name, for dark backgrounds |
| `logo-mark.svg` | the mark alone |
| `icon.svg`, `icon.png`, `icon-256.png`, `favicon-64.png` | app icon / avatar / favicon (the mark, on a transparent background) |
| `social-preview.svg` / `social-preview.png` | GitHub social preview (1280×640) |

`python3 assets/make_logo.py --png` draws every file above (the PNGs need `rsvg-convert`), and the VS Code file icons.

## Colors

| Name | Hex | Use |
|---|---|---|
| Lazuli Blue | `#2A55C8` | the main color |
| Light | `#6E95EE` | the lit face, links, accents |
| Deep | `#173584` | the shaded face |
| Gold | `#F0C23B` | the dot only |
| Ink | `#121831` | text on light, dark backgrounds |
| Cloud | `#EEF2FF` | text on dark, light backgrounds |

---

## Po polsku

**Nazwa:** Lazuli, od *lapis lazuli* (lazuryt), ciemnoniebieskiego kamienia z drobinkami złota. Pliki mają końcówkę `.lzu`.

**Hasło:** *Programowanie niskopoziomowe nie musi wyglądać niskopoziomowo.*

**Znak** to sześciokąt z zaokrąglonymi rogami, podzielony na trzy odcienie niebieskiego (światło pada z lewej góry), z
białym **L** i jedną złotą kropką (złoto, które ma prawdziwy lazuryt). Jest celowo prosty, żeby był czytelny nawet w
rozmiarze 16 pikseli. Obok niego stoi nazwa **Lazuli** pisana grubym bezszeryfowym krojem. Znaku nie przebarwiamy, nie
obracamy, nie rozciągamy i nie dodajemy mu obrysu ani cienia. Pliki i kolory są w tabelach wyżej;
wszystkie rysuje `python3 assets/make_logo.py --png`.
