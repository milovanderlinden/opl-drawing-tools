#!/usr/bin/env python3
"""A drawing editor in the browser, for the SVG files in svg/.

    python3 editor/serve.py            # then open http://127.0.0.1:1112
    python3 editor/serve.py 8123       # on another port

Open a drawing, move, turn, scale, colour, group or delete its shapes, add stickies, arrows, icons and parts
(drawn by lib.py, so they look as in the page scripts), and save: the editor writes svg/<name>.svg and
renders it to the website's image with render-svg.py, as an edit by hand would.

A part (svg/parts/) is one of our own compositions that several drawings link to, such as idea-pile. In a
drawing it is one shape: open the part itself to change it, and saving it renders every drawing that uses it.

The editor keeps the house rules: colours only from the palette, scaling without stretching, and no text
tool; saving is refused when a drawing has more text than it had before.
It only listens on 127.0.0.1, and only reads and writes files in svg/.
"""

import json
import os
import random
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

EDITOR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(EDITOR)
SVG = os.path.join(HERE, "svg")
ICONS = os.path.join(SVG, "icons")   # icons and shapes, one symbol each (a few hold variants)
PARTS = os.path.join(SVG, "parts")   # our own compositions, made of icons
sys.path.insert(0, HERE)
import lib  # noqa: E402

NAME = re.compile(r"^(hd|pn|st|ex|ic)_[\w.-]+$")
FILE = re.compile(r"^[\w.-]+\.svg$")
RASTER = re.compile(r"^[\w.-]+\.(webp|png|jpg)$")
STATIC = {"/": ("index.html", "text/html"), "/editor.js": ("editor.js", "text/javascript"),
          "/editor.css": ("editor.css", "text/css")}

# The palette the editor offers: the lib.py colours, the soft greys used for lines, and white.
PALETTE = {
    "house": [lib.B, lib.R, lib.G, lib.P],
    "notes": [lib.Y, lib.BL, lib.PK, lib.LG, lib.OR],
    "light": lib.LIGHT,
    "skin": lib.SKIN,
    "grey": ["#8aa0b8", "#c7d3df", "#ffffff"],
}
# Sizes per kind of drawing: a sticky's width and an arrow's line width (lib.ARROW_*), and an icon's width.
SIZES = {
    "hd": {"note": 110, "arrow": lib.ARROW_HD, "icon": lib.DISC_W},
    "pn": {"note": 100, "arrow": lib.ARROW_PN, "icon": lib.DISC_W},
    "st": {"note": 70, "arrow": lib.ARROW_ST, "icon": 48},
    "ex": {"note": 100, "arrow": lib.ARROW_PN, "icon": lib.DISC_W},
    "ic": {"note": 72, "arrow": lib.ARROW_PN, "icon": lib.ICON_W},
}


# The boards of a header: the white panel with a shadow that holds its drawing.
BOARDS = {
    "rect": lib.card(240, 200, 1120, 600, rx=20),    # the usual board (Event Modeling, Event Storming, Abstraction Laddering)
    "square": lib.card(430, 200, 740, 600, rx=20),   # the square board (4Ls Retrospective, Eisenhower Matrix)
}


def drawings():
    return sorted(f[:-4] for f in os.listdir(SVG) if f.endswith(".svg") and NAME.match(f[:-4]))


def icons():
    """Every symbol in svg/icons/, as [file, id]: most files hold one symbol, a few hold variants."""
    out = []
    for f in sorted(os.listdir(ICONS)):
        if f.endswith(".svg"):
            for sid in re.findall(r'<symbol id="([\w-]+)"', open(os.path.join(ICONS, f)).read()):
                out.append([f[:-4], sid])
    return out


def users():
    """For each part in svg/parts/, the drawings that use it, also through another part."""
    links = {}
    for folder in (SVG, PARTS):
        for f in os.listdir(folder):
            if f.endswith(".svg"):
                key = f[:-4] if folder == SVG else "parts/" + f[:-4]
                links[key] = set(re.findall(r'href="parts/([\w-]+)\.svg#', open(os.path.join(folder, f)).read()))
    def of(part, seen):
        out = set()
        for k, ls in links.items():
            if part in ls and k not in seen:
                seen.add(k)
                out |= of(k[6:], seen) if k.startswith("parts/") else {k}
        return out
    return {f[:-4]: sorted(of(f[:-4], set())) for f in sorted(os.listdir(PARTS)) if f.endswith(".svg")}


def part_list():
    """The parts, with their size (from the symbol's viewBox) and the drawings that use them."""
    out = []
    for name, used in users().items():
        m = re.search(r'<symbol id="([\w-]+)"[^>]*viewBox="([^"]+)"', open(os.path.join(PARTS, name + ".svg")).read())
        if m:
            out.append({"name": name, "id": m.group(1), "viewBox": m.group(2), "users": used})
    return out


def for_browser(name):
    """A part as the browser gets it when a drawing links to it. Its links are written as in a drawing (icons/…),
    which rsvg-convert reads from the drawing's folder; a browser reads them from the part's own folder, svg/parts/."""
    s = open(os.path.join(PARTS, name)).read()
    stamp = lambda m: f'href="../{m.group(1)}/{m.group(2)}.svg?v={int(os.stat(os.path.join(SVG, m.group(1), m.group(2) + ".svg")).st_mtime)}#'
    return re.sub(r'href="(icons|parts)/([\w-]+)\.svg#', stamp, s)


def num(q, key, default):
    try:
        return float(q.get(key, [default])[0])
    except ValueError:
        return float(default)


def snippet(q):
    """A shape drawn by lib.py, for the editor to add to a drawing."""
    kind = q.get("kind", [""])[0]
    c = q.get("c", [lib.B])[0]
    if not re.match(r"^#[0-9a-fA-F]{6}$", c):
        c = lib.B
    x, y, w = num(q, "x", 200), num(q, "y", 130), num(q, "w", 72)
    rnd = random.Random()
    if kind == "sticky":
        lines = q.get("lines", [""])[0]
        lines = int(lines) if lines in ("0", "2", "3", "4") else rnd.choice((2, 3, 4))
        return lib.sticky(x, y, c, round(rnd.uniform(-4, 4), 1), lines, w, w * .84)   # our shape, 100:84
    if kind == "arrow":
        return lib.arrow(round(x - w), round(y), round(x + w), round(y), c, num(q, "lw", lib.ARROW_PN))
    if kind == "part":   # one of our compositions, w wide, as tall as its viewBox makes it
        f = q.get("file", [""])[0]
        p = next((p for p in part_list() if p["name"] == f), None) if re.match(r"^[\w-]+$", f) else None
        if not p:
            return None
        vb = [float(v) for v in p["viewBox"].split()]
        h = w * vb[3] / vb[2]
        return f'<use href="parts/{f}.svg#{p["id"]}" x="{lib._n(x - w / 2)}" y="{lib._n(y - h / 2)}" width="{lib._n(w)}" height="{lib._n(h)}"/>'
    if kind == "icon":
        f, sid = q.get("file", [""])[0], q.get("id", [""])[0]
        if not (re.match(r"^[\w-]+$", f) and re.match(r"^[\w-]+$", sid) and os.path.exists(os.path.join(ICONS, f + ".svg"))):
            return None
        return f'<use href="icons/{f}.svg#{sid}" x="{lib._n(x - w / 2)}" y="{lib._n(y - w / 2)}" width="{lib._n(w)}" height="{lib._n(w)}" color="{c}"/>'
    if kind == "disc":
        f = q.get("file", ["check-circle-solid"])[0]
        if not re.match(r"^[\w-]+$", f) or not os.path.exists(os.path.join(ICONS, f + ".svg")):
            return None
        return lib.disc_badge(f, x, y, w / 2, c)
    if kind == "disc-icon":   # a white disc with a shadow and an icon on it
        f, sid = q.get("file", [""])[0], q.get("id", [""])[0]
        if not (re.match(r"^[\w-]+$", f) and re.match(r"^[\w-]+$", sid) and os.path.exists(os.path.join(ICONS, f + ".svg"))):
            return None
        r = w * lib.DISC_R / lib.DISC_W
        return (f'<g><g filter="url(#sh)"><circle cx="{lib._n(x)}" cy="{lib._n(y)}" r="{lib._n(r)}" fill="#fff"/></g>'
                f'<use href="icons/{f}.svg#{sid}" x="{lib._n(x - w / 2)}" y="{lib._n(y - w / 2)}" width="{lib._n(w)}" height="{lib._n(w)}" color="{c}"/></g>')
    if kind == "gauge":   # lib.gauge, in a group that keeps its numbers, so that the editor can draw it again
        pct = max(0.0, min(100.0, num(q, "pct", 50)))
        r = num(q, "r", 90)
        return (f'<g data-gauge="{lib._n(pct)}" data-x="{lib._n(x)}" data-y="{lib._n(y)}" data-r="{lib._n(r)}">'
                + lib.gauge(x, y, r, pct / 100, c) + '</g>')
    if kind == "board":
        return BOARDS.get(q.get("board", [""])[0])
    if kind == "card":
        h = num(q, "h", w * .7)
        return lib.card(round(x - w / 2), round(y - h / 2), round(w), round(h), c)
    if kind == "timer":
        m = int(num(q, "m", 5))
        return lib.timer(x, y, m if m in (1, 2, 5, 8, 10, 15, 25, 30, 60) else 5, w / 2)
    return None


def texts(s):
    return len(re.findall(r"<text\b", s))


def symbols(s):
    return sorted(re.findall(r'<symbol id="([\w-]+)"', s))


def save_part(name, body):
    """Write svg/parts/<name>.svg and render every drawing that uses it."""
    path = os.path.join(PARTS, name + ".svg")
    if not re.match(r"^[\w-]+$", name) or not os.path.exists(path):
        return {"ok": False, "error": f"No part svg/parts/{name}.svg: new parts are made in lib.py or by hand."}
    try:
        ET.fromstring(body)
    except ET.ParseError as e:
        return {"ok": False, "error": f"Not valid SVG: {e}"}
    before = open(path).read()
    if symbols(body) != symbols(before):
        return {"ok": False, "error": "The part must keep its symbol and id: drawings link to it."}
    if texts(body) > texts(before):
        return {"ok": False, "error": "The part has more text than before. Drawings take no words."}
    open(path, "w").write(body)
    used = users().get(name, [])
    r = subprocess.run([sys.executable, os.path.join(HERE, "render-svg.py"), "--part", name],
                       cwd=HERE, capture_output=True, text=True)
    if r.returncode:
        return {"ok": False, "error": "Saved the part, but rendering failed: " + render_error(r)}
    return {"ok": True, "message": f"Saved svg/parts/{name}.svg and rendered the {len(used)} drawing{'s' * (len(used) != 1)} that use it: "
            + ", ".join(used) + "."}


def save(name, body, new=False):
    """Write svg/<name>.svg and render it; the result as a dict for the editor."""
    if name.startswith("parts/"):
        return save_part(name[6:], body)
    if not NAME.match(name):
        return {"ok": False, "error": "Not a drawing name: it starts with hd_, pn_, st_, ex_ or ic_."}
    try:
        ET.fromstring(body)
    except ET.ParseError as e:
        return {"ok": False, "error": f"Not valid SVG: {e}"}
    path = os.path.join(SVG, name + ".svg")
    if new and os.path.exists(path):
        return {"ok": False, "error": f"svg/{name}.svg exists already: open it, or choose another name."}
    before = open(path).read() if os.path.exists(path) else ""
    if texts(body) > texts(before):
        return {"ok": False, "error": "The drawing has more text than before. Drawings take no words (lib.allowed_text is the one way past)."}
    open(path, "w").write(body)
    r = subprocess.run([sys.executable, os.path.join(HERE, "render-svg.py"), name],
                       cwd=HERE, capture_output=True, text=True)
    if r.returncode:
        return {"ok": False, "error": "Saved the SVG, but rendering failed: " + render_error(r)}
    return {"ok": True, "message": (r.stdout.strip() or f"Saved svg/{name}.svg and rendered it.")}


def render_error(r):
    """A short reason from render-svg.py, without a Python traceback."""
    text = (r.stderr or r.stdout or "").strip()
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith(("Traceback", "File ", "^"))]
    return (lines[-1] if lines else text)[-400:]


class Handler(BaseHTTPRequestHandler):
    def send(self, code, data, kind="application/json"):
        if isinstance(data, (dict, list)):
            data = json.dumps(data)
        if isinstance(data, str):
            data = data.encode()
        self.send_response(code)
        self.send_header("Content-Type", kind + ("; charset=utf-8" if kind.startswith(("text", "application/json")) else ""))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def file(self, folder, name, kind):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            return self.send(404, {"error": "not found"})
        self.send(200, open(path, "rb").read(), kind)

    def do_GET(self):
        u = urlparse(self.path)
        p, q = unquote(u.path), parse_qs(u.query)
        if p in STATIC:
            return self.file(EDITOR, *STATIC[p])
        if p.startswith("/svg/icons/") and FILE.match(p[11:]):
            return self.file(ICONS, p[11:], "image/svg+xml")
        if p.startswith("/svg/parts/") and FILE.match(p[11:]) and os.path.isfile(os.path.join(PARTS, p[11:])):
            return self.send(200, for_browser(p[11:]), "image/svg+xml")
        if p == "/api/part":   # a part as it is on disk, to edit it
            n = q.get("name", [""])[0]
            path = os.path.join(PARTS, n + ".svg")
            if not re.match(r"^[\w-]+$", n) or not os.path.isfile(path):
                return self.send(404, {"error": "not found"})
            return self.send(200, {"svg": open(path).read(), "users": users().get(n, [])})
        if p.startswith("/svg/raster/") and RASTER.match(p[12:]):   # pictures that a few drawings link to
            return self.file(os.path.join(SVG, "raster"), p[12:], "image/" + p.rsplit(".", 1)[1].replace("jpg", "jpeg"))
        if p.startswith("/svg/") and FILE.match(p[5:]):
            return self.file(SVG, p[5:], "image/svg+xml")
        if p == "/api/drawings":
            return self.send(200, drawings())
        if p == "/api/icons":
            return self.send(200, icons())
        if p == "/api/parts":
            return self.send(200, part_list())
        if p == "/api/config":
            return self.send(200, {"palette": PALETTE, "sizes": SIZES, "defs": lib.SH + lib.AH})
        if p == "/api/blank":
            kind = q.get("kind", ["pn"])[0]
            board = BOARDS.get(q.get("board", [""])[0], "")
            blank = {"hd": lambda: lib.svg(1600, 1000, board), "pn": lambda: lib.svg(1200, 800, "", bg=False, white=True),
                     "st": lambda: lib.svg(400, 260, "")}.get(kind)
            return self.send(200, {"svg": blank()}) if blank else self.send(400, {"error": "unknown kind"})
        if p == "/api/snippet":
            s = snippet(q)
            return self.send(200, {"svg": s}) if s else self.send(400, {"error": "unknown shape"})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        if urlparse(self.path).path != "/api/save":
            return self.send(404, {"error": "not found"})
        # Only the editor's own page may save: a page elsewhere cannot post here with this header.
        if self.headers.get("X-Editor") != "1" or self.headers.get("Host", "").split(":")[0] not in ("127.0.0.1", "localhost"):
            return self.send(403, {"error": "forbidden"})
        n = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(n))
        except ValueError:
            return self.send(400, {"error": "bad request"})
        self.send(200, save(str(data.get("name", "")), str(data.get("svg", "")), bool(data.get("new"))))

    def log_message(self, fmt, *args):
        pass


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 1112
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Drawing editor on http://127.0.0.1:{port}  (Ctrl+C stops it)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
