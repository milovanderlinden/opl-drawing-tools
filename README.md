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

The left side lists the drawings: search by file name or by the readable name (`human in the loop`), filter by Headers, Panels, Stages, Examples, Icons or Parts, and reopen a recent drawing. Each row shows a small preview. *New drawing* asks for the kind and the image name. The drawing sits in the middle; *Fit*, *−* and *+* zoom it, and Ctrl+wheel zooms too. The right side has three tabs: *Shape* (properties and colour), *Add* (stickies, arrows, cards, boards, gauges, timers, parts and labelled icons) and *Layers* (the shapes, front first). *Help* lists the keys.

Click a shape to select it (Alt+click picks a shape inside a group), drag it to move it, and use the round handle to turn it and the corner square to scale it. Drag the ends of a line or arrow to change it; *Curve* bends it into a Bézier curve with two control points to drag, and *Straight* makes it straight again. *Arrow head* under *Properties* puts our arrow head at the start or the end of the selected lines, or both. *Size* under *Properties* sets the width of the selected icon, sticky or part, with its height in proportion, around its centre: icons, stickies and pictures are never stretched. An icon on a disc (a white disc with a shadow, or the light circle of an element icon) is one shape, and its disc follows the icon in proportion, with its shadow kept as it is. *on a disc* next to *Size* puts a selected icon on our white disc with a shadow (as `lib.icon_disc`), or takes the disc away. The palette recolours a shape's main colour. *Properties* shows only the numbers that mean something for the selected shape, to type in: its position (its centre, in the drawing's numbers) and turn for stickies, icons, parts and groups; the start, end and line width of a line, arrow or curve; the width, height and corner of a card or rectangle; a board's size; and opacity only for plain shapes. It also sets a sticky's writing (blank, 2, 3 or 4 lines), centres the selection in the drawing, and sets a header's board to the square or rectangle size, centred. Add adds stickies, arrows, cards, boards, gauges filled to a percentage (also changed later under *Properties*), timers, our parts and the icons of `svg/icons/` (the person is `user`, the pencil `edit-pencil`), drawn by `lib.py` in the sizes of a header, panel or stage. *Save and render* writes `svg/<name>.svg` and renders it with `render-svg.py`, like an edit by hand. *Grid* (or G) snaps to a grid of 10 to 50: a dragged shape puts its nearest edge or centre on a grid line, the points of lines and new shapes go to grid points, and the arrow keys move one grid step. `/` focuses the search.

A part (see *Icons and parts* below) is one shape in a drawing, shown with a lilac frame: it moves and scales as a whole, and *Open the part to change it* opens it. The parts are also listed on the left, under Parts. Saving an open part writes `svg/parts/<name>.svg` and renders every drawing that uses it again; it keeps the part's symbol and id, as drawings link to them.

*Copy* (or Ctrl+C) copies the selection, or the whole drawing when nothing is selected. Open another drawing and *Paste* (or Ctrl+V): the shapes keep their place when both drawings are the same size, and keep their arrangement when the sizes differ. Pasting again into the same drawing offsets the shapes, as *Duplicate* does. Ctrl+X cuts.

The editor keeps the drawing rules: only the palette's colours, one kind of sticky, in our shape of 100:84 (it warns about a square or stretched one, and *Make 100:84* fixes it), scaling that keeps a shape's proportions, no text tool, and a save is refused if a drawing has more text than before. A new header starts on a rectangle board (1120 × 600) or a square board (740 × 600), and *Board* adds one behind an open header. On a header it shows the square safe zone (x 420–1180, y 170–830, in every crop) and the wide 2.2 : 1 crop (y 136–864, mobile and cards), as in `crops.py`. *Centre* (or C) shows two lines through the centre of the drawing. It listens only on 127.0.0.1 and reads and writes only the files in `svg/`.

### Icons and parts

Shapes that many drawings use live once, as a `<symbol>` in a file of their own, and a drawing links to them instead of holding its own copy. There are two kinds:

- **Icons**, in `svg/icons/`: one shape each, such as `user.svg`, `search.svg`, `check-circle-solid.svg` and `rocket.svg`, the stickies (`sticky-note.svg` and its variants) and the timers. Most are icons from Material Design Icons (see the credits below).
- **Parts**, in `svg/parts/`: our own compositions, made of icons, that several drawings share. `idea-pile.svg` is the pile of ideas with the pencil of 10 for 10, Affinity Mapping and Backlog Refinement (`lib.idea_pile`). Change a part, in the editor or by hand, and every drawing that uses it changes with it.

A drawing sets an icon's colour and size on the link:

```xml
<use href="icons/user.svg#user" x="64" y="78" width="72" height="102" color="#ec6624"/>
<use href="icons/search.svg#search" x="156" y="156" width="110" height="110" color="#154273"/>
<use href="parts/idea-pile.svg#idea-pile" x="170" y="180" width="640" height="640"/>
```

`color` is an icon's main colour; `fill` can set a second colour for an icon that has one. Some icons, such as `cogs.svg` and `elephant.svg`, keep their own colours, and `color` doesn't change them. Each icon file says how it is coloured. The functions in `lib.py`, such as `person`, `mag`, `ok`, `rocket_part` and `idea_pile`, write these links. When you change an icon or a part, `render-svg.py --changed`, or `render-svg.py --part user`, renders every drawing that uses it again, also through a part.

A part links to its icons as a drawing does (`icons/…`): `rsvg-convert` reads the links in a part from the drawing's folder. The editor serves a part to the browser with those links pointing from `svg/parts/` to `svg/icons/`.

`rsvg-convert` follows a link only to a file in the drawing's own folder or below, so a drawing rendered elsewhere needs `lib.embed_parts`, which copies the symbols of its icons and parts into the drawing.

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

The Kanban Picture stage drawings (`pages/nt_kanban-picture.py`, `svg/st_kanban-picture-*.svg`) contain emoji images from [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google, licensed under the [Apache License 2.0](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE). The script fetches them at a fixed commit, and removes editor metadata so that they render with `rsvg-convert`. Some emojis are mirrored so they face the same way as in the Kanban Picture; the artwork is otherwise unchanged. The icons `alarm-light.svg`, `source-branch.svg`, `hexagon.svg`, `sync.svg`, `code-tags.svg`, `package-variant-closed.svg`, `bullseye-arrow.svg`, `chart-bar.svg`, `content-cut.svg`, `cricket.svg`, `book.svg`, `book-plus.svg`, `rocket-launch.svg`, `clipboard-text.svg`, `desk-lamp-on.svg`, `chair-rolling.svg`, `window-closed-variant.svg`, `weather-sunny.svg`, `sprout.svg`, `call-split.svg`, `door-open.svg`, `account-star.svg`, `coffee.svg`, `hand-pointing-left.svg`, `monitor.svg`, `bullseye.svg`, `arrow-top-right-thick.svg`, `calendar-clock.svg`, `boom-gate.svg`, `cursor-default.svg`, `hand-coin.svg`, `noodles.svg`, `umbrella.svg`, `water.svg`, `trophy.svg`, `weather-sunset-up.svg`, `account-tie.svg`, `incognito.svg`, `food.svg`, `food-croissant.svg`, `food-hot-dog.svg`, `egg-fried.svg`, `bread-slice.svg`, `filter.svg`, `grave-stone.svg`, `lightbulb.svg`, `cash.svg`, `account-group.svg`, `speedometer.svg`, `trending-up.svg`, `emoticon-happy.svg`, `cog.svg`, `account-convert.svg`, `star-shooting.svg`, `plus.svg`, `message-question.svg`, `message-text.svg`, `check-decagram.svg`, `handshake.svg`, `podium-gold.svg`, `palm-tree.svg`, `toy-brick.svg`, `party-popper.svg`, `chip.svg`, `speedometer-slow.svg`, `file-document.svg`, `application-brackets.svg`, `memory.svg`, `magnify-scan.svg`, `train-car-container.svg`, `barrel.svg`, `sack.svg`, `briefcase.svg`, `magnify.svg`, `signature.svg`, `chart-line.svg`, `backup-restore.svg`, `toggle-switch.svg`, `toggle-switch-off.svg`, `weather-night.svg`, `power.svg`, `lock.svg`, `account-multiple.svg`, `ceiling-light.svg`, `bird.svg`, `not-equal-variant.svg`, `circle.svg`, `triangle.svg`, `office-building.svg`, `lan.svg`, `wall-fire.svg`, `cookie.svg`, `application.svg`, `source-pull.svg`, `minus.svg`, `creation.svg`, `trash-can.svg`, `account-arrow-right.svg`, `bug.svg`, `email.svg`, `phone.svg`, `lightning-bolt.svg`, `exclamation-thick.svg`, `power-plug.svg`, `help.svg`, `marker.svg`, `arrow-right-bold.svg`, `tune.svg`, `cart-plus.svg`, `ab-testing.svg`, `account.svg`, `cart.svg`, `tag.svg`, `truck.svg`, `receipt-text.svg`, `credit-card.svg`, `apple-swift.svg`, `arrow-down.svg`, `arrow-up.svg`, `bank.svg`, `battery-low.svg`, `bell.svg`, `boxing-glove.svg`, `bullhorn.svg`, `calculator.svg`, `calendar.svg`, `candy.svg`, `car.svg`, `cards-playing.svg`, `cards-playing-diamond.svg`, `cards-playing-heart.svg`, `chat-bubble-check.svg`, `chat-bubble-empty.svg`, `comment-question.svg`, `chat-bubble-xmark.svg`, `chat-bubble.svg`, `check-circle-solid.svg`, `check.svg`, `city.svg`, `clipboard-check.svg`, `clock.svg`, `cloud.svg`, `code-brackets.svg`, `cogs-mono.svg`, `cogs.svg`, `comment-alert.svg`, `community.svg`, `compass.svg`, `compress.svg`, `computer.svg`, `copy.svg`, `cube.svg`, `cycling.svg`, `data-transfer-both.svg`, `database-solid.svg`, `dice-five.svg`, `download-circle-solid.svg`, `edit-pencil.svg`, `emoji-grin-wide.svg`, `emoji-grin.svg`, `emoji-quite.svg`, `emoji-really.svg`, `emoji-sad.svg`, `emoji-satisfied.svg`, `emoji-smile-small.svg`, `emoji.svg`, `eye-solid.svg`, `fire-flame.svg`, `flash.svg`, `fire-alert.svg`, `flask.svg`, `foot-print.svg`, `globe.svg`, `graph-up.svg`, `group.svg`, `half-cookie.svg`, `half-moon.svg`, `hammer.svg`, `head-profile.svg`, `headset.svg`, `heart-solid.svg`, `heart.svg`, `help-circle-solid.svg`, `info-circle.svg`, `journal.svg`, `kick-scooter.svg`, `label.svg`, `laptop.svg`, `learning.svg`, `light-bulb.svg`, `list.svg`, `map-pin.svg`, `map.svg`, `microphone.svg`, `minus-circle-solid.svg`, `motorcycle.svg`, `multi-bubble.svg`, `network.svg`, `open-select-hand-gesture.svg`, `page.svg`, `parking.svg`, `pause-solid.svg`, `phone-xmark.svg`, `plus-circle-solid.svg`, `presentation.svg`, `profile-circle.svg`, `puzzle.svg`, `question-mark.svg`, `refresh-circle.svg`, `refresh-double.svg`, `refresh.svg`, `rhombus-arrow-right-solid.svg`, `rhombus.svg`, `rocket.svg`, `running.svg`, `search.svg`, `send-diagonal.svg`, `server.svg`, `settings-filled.svg`, `settings.svg`, `shield-check.svg`, `shield.svg`, `shirt.svg`, `shop.svg`, `skateboarding.svg`, `smartphone-device.svg`, `square-dashed.svg`, `square.svg`, `star-fill.svg`, `star-solid.svg`, `star.svg`, `test-tube.svg`, `thumbs-down.svg`, `thumbs-up.svg`, `timer.svg`, `tools.svg`, `triangle-flag.svg`, `undo-circle-solid.svg`, `undo.svg`, `user-bag.svg`, `user-circle.svg`, `user-star.svg`, `user.svg`, `video-camera.svg`, `view-grid.svg`, `warning-circle-solid.svg`, `warning-triangle.svg`, `wrench.svg`, `human.svg`, `link-variant.svg`, `bookmark.svg`, `ornament.svg`, `paperclip.svg`, `cellphone.svg`, `cable-data.svg`, `gesture-tap-button.svg`, `key.svg`, `gift.svg`, `auto-fix.svg`, `arrow-expand-all.svg`, `currency-usd.svg`, `thumb-up.svg`, `thumb-down.svg`, `hand-back-right.svg`, `fire.svg`, `emoticon-sad.svg`, `cpu-64-bit.svg`, `link-variant-off.svg`, `chat-question.svg`, `tooltip-question.svg` and `xmark-circle-solid.svg` in `svg/icons/` are icons from [Material Design Icons](https://pictogrammers.com/library/mdi/) by Pictogrammers (the npm package `@mdi/svg` 7.4.47), in their solid style, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0); the notice is in `svg/icons/LICENSE-mdi.txt`. Each icon keeps the name it had when it was an Iconoir icon, and the comment in it names the MDI icon it holds and its author. The icons are scaled and moved to fill the place of the earlier icon; `head-profile.svg` is mirrored, `send-diagonal.svg` is turned 45 degrees, the round icons and faces have a white disc behind them so that their cut-out shapes are white, and `undo-circle-solid.svg` is a circle with the `undo` icon on it in white. The cog icons `cogs-mono.svg` and `cogs.svg` are made from the `cog` icon. The icons `hand-solid-0.svg` to `hand-solid-5.svg`, the hands of Confidence Voting, are made from the `hand-front-left` icon from Material Design Icons (by Google): the same path, with the fingers that are not raised lowered to knuckles, and the thumb lowered except on 5. All other drawings, icons and parts are made in this repository.
