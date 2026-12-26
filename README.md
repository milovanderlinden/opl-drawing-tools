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

To see a drawing as you edit it, with its parts, let `render-svg.py` watch it. It renders the drawing each time you save it, or a part it uses, and writes a PNG to `opl-drawing/preview/` in the system's temp folder. Keep that PNG open next to the SVG: your editor shows it again after each save.

```sh
python3 ../opl-drawing-tools/render-svg.py --watch hd_team-net-value-illustration
```

Then commit the SVG here and the image in the website. A drawing changed by hand no longer matches its page script, so don't run that script again, or make the same change in the script first.

### Shared parts

Shapes that many drawings use live once in `svg/parts/`, as a `<symbol>` in a file of their own, such as `user.svg`, `search.svg`, `check-circle-solid.svg` and `rocket.svg`. A drawing links to a part instead of holding its own copy, and sets the part's colour and size on the link:

```xml
<use href="parts/user.svg#user" x="64" y="78" width="72" height="102" color="#ec6624"/>
<use href="parts/search.svg#search" x="156" y="156" width="110" height="110" color="#154273"/>
```

`color` is the part's main colour; `fill` can set a second colour for a part that has one. Some parts, such as `cogs.svg` and `elephant.svg`, keep their own colours, and `color` doesn't change them. Each part file says how it is coloured. The functions in `lib.py`, such as `person`, `mag`, `ok` and `rocket_part`, write these links. When you change a part, `render-svg.py --changed`, or `render-svg.py --part person`, renders every drawing that uses it again.

`rsvg-convert` follows a link only to a file in the drawing's own folder or below, so a drawing rendered elsewhere needs `lib.embed_parts`, which copies the symbols into the drawing.

Contact sheets and other scratch output go to `opl-drawing` in the system's temp folder.

Rendering needs Python 3 with [Pillow](https://pypi.org/project/pillow/), and `rsvg-convert` (librsvg) to turn SVG into images.

### Standard sizes

Icons and sticky notes have one size everywhere, set in `lib.py`. Use these helpers, not sizes of your own, so that the pages look alike (the look of the 4Ls Retrospective):

- **Element icon images** (`svg/ic_*.svg`, 240 by 240, transparent): `element_icon(image, light, name)`, a light-coloured circle of radius `ICON_R` (92) with the icon `ICON_W` (104) wide.
- **Icons in a drawing**: `icon_disc(x, y, name)`, a white disc of radius `DISC_R` (52) with a shadow and the icon `DISC_W` (76) wide. On a board of panes, put it at the pane's top left, 72 in from each side.
- **Sticky notes in a drawing**: `NOTE` (72) by 72, about 80 apart.
- **A board of panes**: 16 around and between the panes, so the panes are spread evenly (4Ls, 6 Dimensions of Discovery, AEIOU).
- **The pencil**: `pencil(x, y, angle)` at its default scale `PENCIL` (1, about 200 long), the size of the 10 for 10 header. A drawing shown smaller, such as a stage that repeats a header, scales it with the rest.
- **Light colours** for panes and element circles: `LIGHT` (yellow, blue, green, orange, pink, lilac).

### Third-party artwork

The canary part (`svg/parts/canary.svg`) is based on [Domestic canary silhouette](https://commons.wikimedia.org/wiki/File:Domestic_canary_silhouette.svg) by Skimel, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/): scaled, with an outline, an eye and a beak added. The part and the drawings made with it (`pages/nt_canary-release.py`: `svg/hd_canary-release-illustration.svg`, `svg/st_canary-release-deploy.svg`, `-expose.svg` and `-monitor.svg`) are licensed under CC BY-SA 4.0 too.

The Kanban Picture stage drawings (`pages/nt_kp.py`, `svg/st_kanban-picture-*.svg`) contain emoji images from [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google, licensed under the [Apache License 2.0](https://github.com/googlefonts/noto-emoji/blob/main/LICENSE). The script fetches them at a fixed commit, and removes editor metadata so that they render with `rsvg-convert`. Some emojis are mirrored so they face the same way as in the Kanban Picture; the artwork is otherwise unchanged. The parts `rocket.svg`, `user.svg`, `group.svg`, `plus-circle-solid.svg`, `help-circle-solid.svg`, `minus-circle-solid.svg`, `tools.svg`, `refresh-double.svg`, `community.svg`, `computer.svg`, `multi-bubble.svg`, `bank.svg`, `heart.svg`, `star.svg`, `star-solid.svg`, `globe.svg`, `shop.svg`, `cube.svg`, `settings.svg`, `light-bulb.svg`, `shield-check.svg`, `clipboard-check.svg`, `question-mark.svg`, `user-circle.svg`, `puzzle.svg`, `network.svg`, `compass.svg`, `search.svg`, `graph-up.svg`, `refresh.svg`, `rhombus.svg`, `cloud.svg`, `rhombus-arrow-right-solid.svg` and `check-circle-solid.svg`, `warning-circle-solid.svg`, `xmark-circle-solid.svg`, `fire-flame.svg`, `edit-pencil.svg`, `eye-solid.svg`, `square-dashed.svg`, `running.svg`, `city.svg`, `bell.svg`, `wrench.svg`, `check.svg`, `shield.svg`, `heart-solid.svg`, `user-bag.svg`, `learning.svg`, `emoji.svg`, `clock.svg`, `calendar.svg`, `database-solid.svg`, `timer.svg`, `triangle-flag.svg`, `user-star.svg`, `boxing-glove.svg`, `refresh-circle.svg`, `half-moon.svg`, `server.svg`, `arrow-up.svg`, `arrow-down.svg`, `data-transfer-both.svg`, `undo-circle-solid.svg`, `download-circle-solid.svg`, `chat-bubble.svg`, `chat-bubble-xmark.svg`, `chat-bubble-question.svg`, `pause-solid.svg`, `half-cookie.svg`, `shirt.svg`, `dice-five.svg`, `laptop.svg`, `smartphone-device.svg`, `list.svg`, `view-grid.svg`, `map-pin.svg`, `profile-circle.svg`, `headset.svg`, `open-select-hand-gesture.svg`, `flash.svg`, `emoji-quite.svg`, `label.svg`, `page.svg`, `test-tube.svg`, `flask.svg`, `warning-triangle.svg`, `code-brackets.svg`, `emoji-satisfied.svg`, `emoji-really.svg`, `emoji-sad.svg`, `copy.svg`, `send-diagonal.svg`, `skateboarding.svg`, `cycling.svg`, `motorcycle.svg`, `car.svg`, `square.svg`, `chat-bubble-empty.svg`, `info-circle.svg`, `thumbs-up.svg`, `thumbs-down.svg`, `apple-swift.svg`, `calculator.svg`, `compress.svg`, `parking.svg` and `undo.svg`, `presentation.svg`, `journal.svg`, `map.svg`, `hammer.svg`, `chat-bubble-check.svg`, `microphone.svg`, `video-camera.svg` and `phone-xmark.svg` in `svg/parts/` are the icons of the same name from [Iconoir](https://github.com/iconoir-icons/iconoir) by Luca Burgio (a name ending in `-solid` is from its solid set, the others from its regular set), licensed under the MIT License; the notice is in `svg/parts/LICENSE-iconoir.txt`. The cog parts `settings-filled.svg`, `cogs-mono.svg` and `cogs.svg` are made from its settings icon, filled. The part `head-profile.svg` is made from its learning icon: the head without the thought. The parts `flask.svg` and `test-tube.svg` have a fill path added for the liquid. The parts `emoji-satisfied.svg` and `emoji-really.svg` have a fill path added for the face. The parts `hand-0.svg` to `hand-5.svg` are made from its `open-select-hand-gesture` icon, with the fingers raised or curled for each vote, the thumb closed as in its `one-finger-select-hand-gesture` (out on 5) and a fill path. The part `star-fill.svg` is its `star` icon with the fill left to the drawing. The parts `emoji-smile-small.svg`, `emoji-grin.svg` and `emoji-grin-wide.svg` are made from its `emoji` icon: the same circle and eyes, with another mouth, and a fill path. Iconoir has no scooter: `kick-scooter.svg` is drawn in this repository in the same lines. All other drawings and parts are made in this repository.
