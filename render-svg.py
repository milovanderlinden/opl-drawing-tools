#!/usr/bin/env python3
"""Render edited SVG sources to the website's images, without running the page scripts.

A page script writes the SVG again from code, so it would overwrite changes made by hand.
This only converts SVG files that already exist, with the same settings as lib.py.

    render-svg.py --changed                    # every SVG in svg/ changed since the last commit
    render-svg.py hd_team-net-value-illustration st_team-net-value-survey.svg

The SVG name without its prefix (hd_, pn_ or st_) is the image name:
svg/hd_x.svg becomes static/images/x.webp in the website repository. That is the current
folder when it has static/images, or else ../openpracticelibrary next to this repository.
"""

import os
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(HERE, "svg")
PREFIXES = ("hd_", "pn_", "st_")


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


def main(args):
    if not args:
        sys.exit(__doc__)
    names = changed_svgs() if args == ["--changed"] else args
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
            print(f"skipped  {name}: not an svg/hd_, pn_ or st_ file")
            failed = True
            continue
        target = os.path.join(images, base[3:] + ".webp")
        png = os.path.join(scratch, base + ".png")
        subprocess.run(["rsvg-convert", src, "-o", png], check=True)
        Image.open(png).convert("RGB").save(target, quality=88, method=6)
        print(f"rendered {base}.svg -> static/images/{base[3:]}.webp")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
