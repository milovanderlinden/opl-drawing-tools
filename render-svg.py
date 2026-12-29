#!/usr/bin/env python3
"""Render edited SVG sources to the website's images, without running the page scripts.

A page script never writes an SVG that already exists, so changes made by hand are safe.
This only converts SVG files that already exist, with the same settings as lib.py.

    render-svg.py --changed                    # every SVG in svg/ changed since the last commit
    render-svg.py hd_team-net-value-illustration st_team-net-value-survey.svg
    render-svg.py --part sticky-note           # every drawing that links to svg/icons/sticky-note.svg
    render-svg.py --part account               # every drawing that links to the MDI account icon
    render-svg.py --part idea-pile             # every drawing that uses svg/parts/idea-pile.svg
    render-svg.py --watch                      # render each drawing again when you save it
    render-svg.py --watch hd_x st_y            # only watch these drawings (and the icons and parts they use)

A changed icon in svg/icons/ or part in svg/parts/ counts as a change to every drawing that uses it.

--watch also writes each render as a PNG to opl-drawing/preview/ in the system's temp folder:
keep that PNG open in your editor next to the SVG, and it shows the drawing with its icons and parts,
as the website gets it. Stop watching with Ctrl+C.

The SVG name without its prefix (hd_, pn_, st_, ex_ or ic_) is the image name:
svg/hd_x.svg becomes static/images/x.webp in the website repository. That is the current
folder when it has static/images, or else ../openpracticelibrary next to this repository.
"""

import os
import re
import subprocess
import sys
import tempfile
import time

from PIL import Image

import lib

HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "svg")
PREFIXES = ("hd_", "pn_", "st_", "ex_", "ic_")


def site_images():
    for root in (os.getcwd(), os.path.join(HERE, "..", "openpracticelibrary")):
        images = os.path.join(root, "static", "images")
        if os.path.isdir(images):
            return os.path.abspath(images)
    sys.exit("Website not found: run this from the website repository.")


def changed_svgs():
    out = subprocess.run(
        ["git", "-C", HERE, "status", "--porcelain", "--untracked-files=all", "--", "svg"],
        capture_output=True, text=True, check=True,
    ).stdout
    # lines like " M svg/hd_x.svg" or "?? svg/st_y.svg"; skip deleted files
    return [line[3:].strip() for line in out.splitlines() if line.endswith(".svg") and "D" not in line[:2]]


def users_of(name, seen=None):
    """The drawings in svg/ that link to svg/icons/<name>.svg or svg/parts/<name>.svg, also through a part that links
    to it (the stickies in svg/parts/idea-pile.svg)."""
    seen = seen if seen is not None else {name}
    link = re.compile(rf'href="(?:(?:icons|parts)/{re.escape(name)}\.svg#|(?:\.\./)+vendor/mdi-svg/svg/{re.escape(name)}\.svg#)')
    out = [f for f in os.listdir(SVG) if f.endswith(".svg") and link.search(open(os.path.join(SVG, f)).read())]
    parts = os.path.join(SVG, "parts")
    for f in os.listdir(parts):
        if f.endswith(".svg") and f[:-4] not in seen and link.search(open(os.path.join(parts, f)).read()):
            seen.add(f[:-4])
            out += users_of(f[:-4], seen)
    return sorted(set(out))


def with_part_users(names):
    out = []
    for name in names:
        if name.startswith(("svg/icons/", "svg/parts/")):
            out += users_of(os.path.basename(name)[:-4])
        else:
            out.append(name)
    return list(dict.fromkeys(os.path.basename(n) for n in out))


def render(base, images, png):
    """Render svg/<base>.svg to png and to the website's image."""
    lib.svg_to_png(os.path.join(SVG, base + ".svg"), png)
    im = Image.open(png)                    # keep transparency where a drawing has it (icon images)
    if "A" in im.getbands() and im.getchannel("A").getextrema()[0] < 255:
        im.save(os.path.join(images, base[3:] + ".webp"), "WEBP", quality=88, method=6)
    else:
        im.convert("RGB").save(os.path.join(images, base[3:] + ".webp"), "WEBP", quality=88, method=6)


def watch(only):
    """Render a drawing again each time it, or a part it uses, is saved."""
    images = site_images()
    preview = os.path.join(tempfile.gettempdir(), "opl-drawing", "preview")
    os.makedirs(preview, exist_ok=True)
    shared = (os.path.join(SVG, "icons"), os.path.join(SVG, "parts"))
    only = {n[:-4] if n.endswith(".svg") else n for n in (os.path.basename(a) for a in only)}

    def files():
        out = {}
        for folder in (SVG, *shared):
            for f in os.listdir(folder):
                if f.endswith(".svg") and (folder in shared or not only or f[:-4] in only):
                    p = os.path.join(folder, f)
                    out[p] = os.stat(p).st_mtime_ns
        return out

    seen = files()
    print(f"watching {'the drawings in svg/' if not only else ', '.join(sorted(only))} and svg/icons/ and svg/parts/")
    print(f"previews: {preview}/<name>.png   (Ctrl+C to stop)")
    while True:
        time.sleep(.5)
        now = files()
        changed = [p for p, t in now.items() if seen.get(p) != t]
        seen = now
        todo = []
        for p in changed:
            name = os.path.basename(p)[:-4]
            if os.path.dirname(p) in shared:
                todo += [u[:-4] for u in users_of(name) if not only or u[:-4] in only]
            elif name.startswith(PREFIXES):
                todo.append(name)
        for base in dict.fromkeys(todo):
            png = os.path.join(preview, base + ".png")
            try:
                render(base, images, png)
                print(f"{time.strftime('%H:%M:%S')} rendered {base}.svg -> {png}")
            except subprocess.CalledProcessError as e:
                msg = (e.stderr or "").strip().splitlines()
                print(f"{time.strftime('%H:%M:%S')} failed   {base}.svg: {msg[-1] if msg else e}")


def main(args):
    if not args:
        sys.exit(__doc__)
    if args[0] == "--watch":
        try:
            watch(args[1:])
        except KeyboardInterrupt:
            print()
        return
    if args[0] == "--part":
        names = [u for part in args[1:] for u in users_of(part)]
    else:
        names = with_part_users(changed_svgs() if args == ["--changed"] else args)
    if not names:
        print("No changed SVG files.")
        return
    images = site_images()
    scratch = tempfile.mkdtemp(prefix="opl-render-")
    failed = False
    for name in names:
        base = os.path.basename(name)
        base = base[:-4] if base.endswith(".svg") else base
        src = os.path.join(SVG, base + ".svg")
        if not base.startswith(PREFIXES) or not os.path.isfile(src):
            print(f"skipped  {name}: not an svg/hd_, pn_, st_, ex_ or ic_ file")
            failed = True
            continue
        render(base, images, os.path.join(scratch, base + ".png"))
        print(f"rendered {base}.svg -> static/images/{base[3:]}.webp")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
