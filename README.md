# Blood Mono

A variable monospace typeface for programming, designed for [Blood Code](https://github.com/decocereus/blood-code).

[Download the variable TTF](https://github.com/decocereus/blood-mono/raw/refs/heads/main/fonts/BloodMono%5Bwght%5D.ttf) · [Download WOFF2](https://github.com/decocereus/blood-mono/raw/refs/heads/main/fonts/BloodMono.woff2)

![Blood Mono in five weights from Light to Bold, with enlarged details of the zero, lowercase i and semicolon, a Blood code sample and programming ligatures.](docs/blood-mono.png)

The drop inside `0` distinguishes it from `O`. The same shape appears above `i` and `j` and in punctuation. The numeral `1`, lowercase `l`, uppercase `I` and vertical bar `|` each have a distinct silhouette.

## Weights and ligatures

One variable font covers weights from Light (300) to Bold (700). Every character keeps the same width as you change the weight, so columns stay aligned.

Nine programming ligatures span two character cells each.

```text
->  =>  <-  !=  ==  <=  >=  |>  ::
```

To try your own code at different sizes and weights, clone the repository and open [the interactive specimen](docs/specimen.html) in a browser.

## Install in an editor or terminal

Download [the TTF](fonts/BloodMono%5Bwght%5D.ttf), install it with your system’s font manager, then select **Blood Mono** in your editor or terminal. Enable contextual alternates if your editor requires them for ligatures.

## Use on the web

Copy [BloodMono.woff2](fonts/BloodMono.woff2) next to your stylesheet. The variable WOFF2 file is about 25 KB.

```css
@font-face {
  font-family: "Blood Mono";
  src: url("BloodMono.woff2") format("woff2");
  font-weight: 300 700;
  font-display: swap;
}

code, pre {
  font-family: "Blood Mono", ui-monospace, monospace;
}
```

Set `font-variant-ligatures: none` to display the original characters separately.

## Character coverage

Version 0.1 includes 199 visible characters covering ASCII, most of Latin-1, currency symbols including € and ₹, arrows, comparison signs, check marks and light box drawing. Use a fallback font for Greek, Cyrillic and heavy or double box drawing. The family currently ships in upright styles only.

## Build from source

Each glyph starts as a series of strokes on a 600 × 1,000 unit grid in [letters.py](sources/letters.py). [pen.py](sources/pen.py) draws the outlines and drops. [build.py](sources/build.py) combines the weights into variable TTF and WOFF2 files.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python sources/build.py fonts
```

## Bug reports

[Bug reports](https://github.com/decocereus/blood-mono/issues/new) are welcome. We don’t accept pull requests.

## License

[MIT](LICENSE). Include the copyright and license notice when redistributing the font.
