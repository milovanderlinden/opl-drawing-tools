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
| `render-svg.py` | Renders SVG files edited by hand to the website's images, without running the page scripts. |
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

### Editing a drawing by hand

A page script writes its SVG files again from code, so running it overwrites changes made by hand. To change a drawing by hand, edit its file in `svg/` and render it with `render-svg.py`:

```sh
python3 ../opl-drawing-tools/render-svg.py --changed            # all SVG files changed since the last commit
python3 ../opl-drawing-tools/render-svg.py hd_team-net-value-illustration
```

Then commit the SVG here and the image in the website. A drawing changed by hand no longer matches its page script, so don't run that script again, or make the same change in the script first.

Contact sheets and other scratch output go to `opl-drawing` in the system's temp folder.

Rendering needs Python 3 with [Pillow](https://pypi.org/project/pillow/), and `rsvg-convert` (librsvg) to turn SVG into images.

### Third-party artwork

The Kanban Picture stage drawings (`pages/nt_kp.py`, `svg/st_kanban-picture-*.svg`) contain emoji images from [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google, licensed under the [Apache License 2.0](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE). The script fetches them at a fixed commit, and removes editor metadata so that they render with `rsvg-convert`. Some emojis are mirrored so they face the same way as in the Kanban Picture; the artwork is otherwise unchanged. All other drawings are made in this repository.
