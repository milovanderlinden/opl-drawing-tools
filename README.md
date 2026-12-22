# OPL drawing tools

The scripts that draw the illustrations of the [Open Practice Library](https://github.com/milovanderlinden/openpracticelibrary) pages.

The drawings follow a few rules:

- No words, letters or digits in an image. Symbols such as + − ? × are fine.
- No brands or logos, no stock or AI-generated images, and no photos of people.
- The house colours: dark blue `#154273`, orange `#ec6624` and green `#76b82a`, with a few light accents.
- A header image is 1600 × 1000 and keeps its subject in the middle, so it still reads when a page crops it.

## What is here

| Path | What it is |
|---|---|
| `lib.py` | The drawing library: colours, shapes (people, notes, gears, charts, arrows …) and `header`, `panel` and `stage`, which render an image. |
| `pages/` | One script per page, such as `nt_tnv.py` for Team Net Value, that draws all images of that page. |
| `svg/` | The SVG source of every drawing, written by `lib.py` when an image is rendered. |
| `crops.py` | A contact sheet that shows how a header image is cropped on a practice page. |
| `alt.py` | Sets the alt text of the images of a practice page. |
| `pdfE.py` | Draws a printable canvas as a PDF. |

## How to use

The scripts write their images into the website, so run them from the root of the website repository, with this repository next to it:

```sh
cd openpracticelibrary
python3 ../opl-drawing-tools/pages/nt_tnv.py      # writes static/images/team-net-value-*.webp
python3 ../opl-drawing-tools/crops.py check.png team-net-value-illustration
```

Contact sheets and other scratch output go to `opl-drawing` in the system's temp folder.

Rendering needs Python 3 with [Pillow](https://pypi.org/project/pillow/), and `rsvg-convert` (librsvg) to turn SVG into images.
