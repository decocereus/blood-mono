# Blood Mono

A code font whose dots are drops of blood.

![Blood Mono in Light, Regular and Bold, with the drops in 0, i and the semicolon, some code, and arrows](docs/blood-mono.png)

Every letter is a pen stroke with round ends. The dots on i and j, the full stop, the colon and the mark inside the zero are drops. It was drawn for [Blood Code](https://github.com/decocereus/blood-code), and works anywhere.

- One variable file, weights 300 to 700. 25 KB as WOFF2.
- 199 characters: ASCII, most of Latin-1, €, ₹, arrows, comparison signs, ticks and light box lines.
- Nine ligatures: `->` `=>` `<-` `!=` `==` `<=` `>=` `|>` `::`
- `0O`, `1lI|` and `rn m` are easy to tell apart.

## Install

Download `BloodMono[wght].ttf` from [`fonts/`](fonts), open it, and choose **Blood Mono** in your editor or terminal.

On a website, with `fonts/BloodMono.woff2`:

```css
@font-face {
  font-family: "Blood Mono";
  src: url("BloodMono.woff2") format("woff2");
  font-weight: 300 700;
}

code {
  font-family: "Blood Mono", ui-monospace, monospace;
}
```

To turn the ligatures off, set `font-variant-ligatures: none`, or your editor's ligature setting.

## State

This is version 0.1. There is no italic yet, no heavy or double box lines, and no Cyrillic or Greek. Letters it lacks come from your next font.

## Change it

The letters are text in [`sources/letters.py`](sources/letters.py): one line of strokes for each, on a grid of 600 by 1000. `sources/pen.py` turns strokes into outlines and drops, and `sources/build.py` writes the font.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python sources/build.py fonts
```

Open `docs/specimen.html` to look at the result.

## Licence

[MIT](LICENSE). Use it, change it, ship it, and keep the notice with it.
