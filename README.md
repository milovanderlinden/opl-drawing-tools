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
| `svg/` | The SVG source of every drawing, written by `lib.py` the first time an image is rendered, and never overwritten by it. |
| `render-svg.py` | Renders SVG files edited by hand to the website's images, without running the page scripts. |
| `editor/` | A drawing editor in the browser: open, change and save the SVG files in `svg/`, and add stickies, arrows and icons drawn by `lib.py`. |
| `vendor/mdi-svg/` | Material Design Icons, `@mdi/svg` 7.4.47, as a git submodule of [Templarian/MaterialDesign-SVG](https://github.com/Templarian/MaterialDesign-SVG) at tag `v7.4.47`. |
| `crops.py` | A contact sheet that shows how a header image is cropped on a practice page. |
| `alt.py` | Sets the alt text of the images of a practice page. |
| `pdfE.py` | Draws a printable canvas as a PDF. |

## How to use

After cloning, fetch the icon submodule once: `git submodule update --init`. The scripts write their images into the website, so run them from the root of the website repository, with this repository next to it:

```sh
cd openpracticelibrary
python3 ../opl-drawing-tools/pages/nt_tnv.py      # writes static/images/team-net-value-*.webp
python3 ../opl-drawing-tools/crops.py check.png team-net-value-illustration
```

### Editing a drawing by hand

A page script never overwrites a drawing. If a drawing's SVG file already exists in `svg/`, the script keeps it, leaves its image alone and prints `kept svg/<name>.svg`. The printable scripts (`pdfE.py`, `pages/pdf_lean-canvas.py` and `pages/slide_lean-canvas.py`) do the same with their PDFs and images. So changes made by hand are safe, and running a page script only adds drawings that don't exist yet. To draw one again from code, delete its SVG file (or, for the printables, its PDF and image) first.

To change a drawing by hand, edit its file in `svg/` and render it with `render-svg.py`:

```sh
python3 ../opl-drawing-tools/render-svg.py --changed            # all SVG files changed since the last commit
python3 ../opl-drawing-tools/render-svg.py hd_team-net-value-illustration
```

To see a drawing as you edit it, with its icons and parts, let `render-svg.py` watch it. It renders the drawing each time you save it, or an icon or part it uses, and writes a PNG to `opl-drawing/preview/` in the system's temp folder. Keep that PNG open next to the SVG: your editor shows it again after each save.

```sh
python3 ../opl-drawing-tools/render-svg.py --watch hd_team-net-value-illustration
```

Then commit the SVG here and the image in the website. A drawing changed by hand no longer matches its page script, so don't run that script again, or make the same change in the script first.

### Editing in the browser

The editor in `editor/` changes a drawing with the mouse instead of in the SVG text. Start it from this repository, with the website next to it, and open http://127.0.0.1:1112:

```sh
python3 editor/serve.py
```

The top bar has the drawing search, by file name or by the readable name (`human in the loop`). The left side lists the drawings: Recent is its own panel, and All, Headers, Panels, Stages, Examples, Icons and Parts filter the rest. Each row shows a small preview. The green *New drawing* icon sits before *Save and render* and asks for the kind (header, panel, stage, example, icon or part) and the name. A new icon starts on the standard light circle, 240 × 240. A new part starts empty, 640 × 640, and saving it writes `svg/parts/<name>.svg` with a symbol of that name. The drawing sits in the middle; the fit, zoom-out and zoom-in icons zoom it, and Ctrl+wheel zooms too. The right side has three tabs: *Shape* (properties and colour), *Add* (stickies, arrows, cards, boards, gauges, timers, text, parts and labelled icons) and *Layers* (the shapes, front first). The Add buttons show their names. The toolbar buttons are icons: hold the pointer on one to see its name. The moon or sun switches the editor between light and dark, and the choice is remembered. *Help* lists the keys.

Click a shape to select it (Alt+click picks a shape inside a group), drag it to move it, and use the round handle to turn it and the corner square to scale it. A line or arrow can have any number of sections, such as the bumps of Continuous Integration: drag its points (small orange squares), and the control points of a curved section (white dots). Click a section to select it: under *Properties*, *Add point* puts a point in its middle, and *Curve* or *Straight* bends or straightens it. Click a point to select it: *Remove point* (or Delete) takes it away, and the sections beside it become one. Double-click the line to add a point there. A path of more sections is a line only when it has no fill. *Arrow head* under *Properties* puts our arrow head at the start or the end of the selected lines, or both. Three buttons above it make the selected lines continuous, dashed or dotted (round dots), in steps that follow the line width, also when it changes. *Size* under *Properties* sets the width of the selected icon, sticky or part, with its height in proportion, around its centre: icons, stickies and pictures are never stretched. An icon on a disc (a white disc with a shadow, or the light circle of an element icon) is one shape, and its disc follows the icon in proportion, with its shadow kept as it is. *on a disc* next to *Size* puts a selected icon on our white disc with a shadow (as `lib.icon_disc`), or takes the disc away. The palette recolours a shape's main colour. With nothing selected, *Background* under *Properties* sets the background of the whole drawing: *Transparent*, or *Colour*: then the palette under *Colour*, the editor's only palette, sets the background instead of the colour for new shapes. A drawing keeps our gradient until another colour is picked. The palette rings the colour of the selection, also of several selected shapes when they share it. The background itself can't be clicked, so that it never gets in the way of the shapes on it. *Properties* shows only the numbers that mean something for the selected shape, to type in: its position (its centre, in the drawing's numbers) and turn for stickies, icons, parts and groups; the start, end and line width of a line, arrow or curve; the width, height and corner of a card or rectangle; a board's size; and opacity only for plain shapes. It also sets a sticky's writing (blank, 2, 3 or 4 lines), the words, size and alignment of selected text and of the text that belongs to the selected shape (the words in a text box, one line per row; a text of several lines is one `<text>` with a `<tspan>` per line, as `lib.lines_text` writes it, and the separate lines of older drawings become one text when you change them), centres the selection in the drawing, and sets a header's board to the square or rectangle size, centred. Add adds stickies, arrows, cards, boards, gauges filled to a percentage (also changed later under *Properties*), timers, text, our parts and the icons (the person is `user`, the pencil `edit-pencil`), drawn by `lib.py` in the sizes of a header, panel or stage. The gallery lists the icons in `svg/icons/` and every Material Design Icon in the submodule. The first time a drawing uses an icon that is not yet in `svg/icons/`, that file is written, so the drawing can link to it. *Save and render* is available when the drawing has unsaved changes. It writes `svg/<name>.svg` and renders it with `render-svg.py`, like an edit by hand. *Grid* (or G) snaps to a grid of 10 to 50: a dragged shape puts its nearest edge or centre on a grid line, the points of lines and new shapes go to grid points, and the arrow keys move one grid step. `/` focuses the search.

A part (see *Icons and parts* below) is one shape in a drawing, shown with a lilac frame: it moves and scales as a whole, and *Open the part to change it* opens it. The parts are also listed on the left, under Parts. Saving an open part writes `svg/parts/<name>.svg` and renders every drawing that uses it again; it keeps the part's symbol and id, as drawings link to them. *New drawing* can make a part.

*Copy* (or Ctrl+C) copies the selection, or the whole drawing when nothing is selected. Open another drawing and *Paste* (or Ctrl+V): the shapes keep their place when both drawings are the same size, and keep their arrangement when the sizes differ. Pasting again into the same drawing offsets the shapes, as *Duplicate* does. Ctrl+X cuts.

The editor keeps the drawing rules: only the palette's colours, one kind of sticky, in our shape of 100:84 (it warns about a square or stretched one, and *Make 100:84* fixes it), and scaling that keeps a shape's proportions. Text can be added from *Add*, and its words and size are changed under *Properties*. The bar of icons at the top of *Add* holds the primitives, plain shapes in the chosen colour: *Line* (our line width, without a head: *Arrow head* under *Properties* adds one), *Text*, *Ellipse* and *Rectangle*. Their numbers (rx and ry, width, height and corner) are set under *Properties*; *Square* or *Circle* there makes the sides equal, and keeps them equal while it is ticked. *Shadow* under *Properties* puts our shadow (`url(#sh)`, as on cards, boards and discs) under the selected shapes, or takes it off; to put shapes together under one shadow, as `lib.button`, group them first. A shape inside a shadowed group shares the group's shadow: select the group to change it. A new header starts on a rectangle board (1120 × 600) or a square board (740 × 600), and *Board* adds one behind an open header. On a header it shows the square safe zone (x 420–1180, y 170–830, in every crop) and the wide 2.2 : 1 crop (y 136–864, mobile and cards), as in `crops.py`. *Centre* (or C) shows two lines through the centre of the drawing. It listens only on 127.0.0.1 and reads and writes only the files in `svg/`.

### Icons and parts

Shapes that many drawings use live once, as a `<symbol>` in a file of their own, and a drawing links to them instead of holding its own copy. There are two kinds:

- **Icons**, in `svg/icons/`: our own shapes, one each: the stickies (`sticky-note.svg` and its variants), the minute timers, `paper-sheet.svg`, and the confidence-voting hands `hand-solid-0.svg` to `hand-solid-5.svg`. Every Material Design Icon is linked from `vendor/mdi-svg`; none is copied into `svg/icons/`.
- **Parts**, in `svg/parts/`: our own compositions, made of icons, that several drawings share. `idea-pile.svg` is the pile of ideas with the pencil of 10 for 10, Affinity Mapping and Backlog Refinement (`lib.idea_pile`). Change a part, in the editor or by hand, and every drawing that uses it changes with it.

A drawing sets an icon's colour and size on the link:

```xml
<use href="icons/sticky-note.svg#sticky-note" x="64" y="78" width="72" height="60" color="#ffd166"/>
<use href="../vendor/mdi-svg/svg/account.svg#mdi-account" x="40" y="40" width="72" height="72" fill="#ec6624"/>
<use href="../vendor/mdi-svg/svg/magnify.svg#mdi-magnify" x="156" y="156" width="110" height="110" fill="#154273"/>
<use href="parts/idea-pile.svg#idea-pile" x="170" y="180" width="640" height="640"/>
```

For an icon in `svg/icons/`, `color` is its main colour and `fill` can set a second colour where the icon has one. A Material Design Icon has no `currentColor`, so the drawing sets its colour with `fill`. Some icons keep their own colours. Each icon file says how it is coloured. The functions in `lib.py`, such as `person`, `mag`, `ok`, `rocket_part` and `idea_pile`, write these links. When you change an icon or a part, `render-svg.py --changed`, or `render-svg.py --part sticky-note`, renders every drawing that uses it again, also through a part.

A part links to its icons as a drawing does (`icons/…` or `../vendor/mdi-svg/…`): `rsvg-convert` reads the links in a part from the drawing's folder. The editor serves a part to the browser with those links pointing from `svg/parts/` to `svg/icons/` or `vendor/mdi-svg/`.

`rsvg-convert` follows a link only to a file in the drawing's own folder or below, so rendering copies the symbols of its icons, parts and MDI icons into the drawing first (`lib.embed_parts`).

Contact sheets and other scratch output go to `opl-drawing` in the system's temp folder.

Rendering needs Python 3 with [Pillow](https://pypi.org/project/pillow/), and librsvg to turn SVG into images: `rsvg-convert` from the package `librsvg2-bin`, or, when that command is missing, the Python bindings `python3-gi`, `python3-cairo` and `gir1.2-rsvg-2.0`.

### Standard sizes

Icons and sticky notes have one size everywhere, set in `lib.py`. Use these helpers, not sizes of your own, so that the pages look alike (the look of the 4Ls Retrospective):

- **Element icon images** (`svg/ic_*.svg`, 240 by 240, transparent): `element_icon(image, light, name)`, a light-coloured circle of radius `ICON_R` (92) with the icon `ICON_W` (104) wide.
- **Icons in a drawing**: `icon_disc(x, y, name)`, a white disc of radius `DISC_R` (52) with a shadow and the icon `DISC_W` (76) wide. On a board of panes, put it at the pane's top left, 72 in from each side.
- **Badges** (a round solid icon such as a tick, cross, plus or question mark on a white rim with a shadow, on a card, server or chart): `disc_badge(name, x, y, BADGE, c)` in a header or panel, radius 34 with its rim, and `disc_badge(name, x, y, BADGE_ST, c)` in a stage, radius 24 with its rim. All badges in `svg/` have this size since 2026-12-28. A round icon that is a main item of its own, such as an option in Dark Launches or the last step in a row of icon discs, is not a badge and keeps the size of its drawing. Older page scripts still pass their own radius: their SVGs were resized, so use the standard when you draw one again.
- **Sticky notes in a drawing**: `NOTE` (72) wide, about 80 apart, always in our shape of 100:84: `lib.sticky` makes the height .84 of the width, so a note is never square or stretched.
- **A board of panes**: 16 around and between the panes, so the panes are spread evenly (4Ls, 6 Dimensions of Discovery, AEIOU).
- **The pencil**: `pencil(x, y, angle)` at its default scale `PENCIL` (1, about 200 long), the size of the 10 for 10 header. A drawing shown smaller, such as a stage that repeats a header, scales it with the rest.
- **Light colours** for panes and element circles: `LIGHT` (yellow, blue, green, orange, pink, lilac).

### Third-party artwork

The Kanban Picture stage drawings (`pages/nt_kanban-picture.py`, `svg/st_kanban-picture-*.svg`) contain emoji images from [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google, licensed under the [Apache License 2.0](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE). The script fetches them at a fixed commit, and removes editor metadata so that they render with `rsvg-convert`. Some emojis are mirrored so they face the same way as in the Kanban Picture; the artwork is otherwise unchanged. Material Design Icons come from [Pictogrammers](https://pictogrammers.com/library/mdi/), the npm package `@mdi/svg` 7.4.47, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). The notice is in `svg/icons/LICENSE-mdi.txt`. The full set is the submodule `vendor/mdi-svg`, the same release, and drawings link to those files (`../vendor/mdi-svg/svg/<name>.svg#mdi-<name>`) instead of keeping copies in `svg/icons/`. Page scripts may still use an earlier house name, such as `user` or `check-circle-solid`; `lib.py` maps that name to the MDI icon. A circle whose mark is a cut-out, such as `check-circle`, is drawn on a white disc so the mark stays white. `undo-circle-solid` is a filled circle with the `undo` icon in white. Where a drawing needs the earlier facing or direction, `head` is mirrored and `send` is turned 45 degrees. The icons `hand-solid-0.svg` to `hand-solid-5.svg`, the hands of Confidence Voting, are made from the `hand-front-left` icon from Material Design Icons (by Google), by `hands.py`, on that icon's 24 grid with its finger widths, gaps and round tips. On 0 to 4 the thumb lies across the palm, pointing in, set off by a gap, and each finger that is not raised is a short knuckle. 5 is the icon itself, with the thumb and every finger raised. All other drawings, icons and parts are made in this repository.
