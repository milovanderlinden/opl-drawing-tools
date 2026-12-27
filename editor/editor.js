// The OPL drawing editor: edits an SVG of drawing-tools/svg/ in the page, and saves it through serve.py.
'use strict';
const NS = 'http://www.w3.org/2000/svg';
const $ = s => document.querySelector(s);
const stage = $('#stage'), ov = $('#overlay');
const r2 = v => Math.round(v * 100) / 100;
const r3 = v => Math.round(v * 1000) / 1000;

let cfg, names = [], parts = [];
let name = null, isNew = false, root = null, sel = [], hist = [], fut = [], dirty = false;
let ink = '#154273', lastPt = null;

// ---------- status ----------
function status(msg, err = false) { const s = $('#status'); s.textContent = msg; s.className = err ? 'err' : ''; }
function setDirty(d) {
  dirty = d;
  $('#title').textContent = name ? `${KIND_SHORT[name.slice(0, 2)] || ''}: ${name}${dirty ? ' •' : ''}` : 'OPL drawing editor';
  $('#title').title = name ? `svg/${name}.svg → static/images/${name.slice(3)}.webp` : '';
}
window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });

// ---------- loading ----------
// Links in a drawing are relative to svg/ (parts/…, raster/…): in the editor they point at /svg/.
const toEditor = s => s.replace(/href="(?!#|\/|[a-z]+:)/g, 'href="/svg/');
const toFile = s => s.replace(/href="\/svg\//g, 'href="');
const kind = () => (name || '').slice(0, 2);
const size = () => cfg.sizes[kind()] || cfg.sizes.pn;

async function getJSON(u) { const r = await fetch(u); return r.json(); }

async function init() {
  cfg = await getJSON('/api/config');
  buildPalette();
  await refreshList();
  parts = await getJSON('/api/parts');
  buildParts();
  const h = decodeURIComponent(location.hash.slice(1));
  if (h) openDrawing(h);
}

async function refreshList() {
  names = await getJSON('/api/drawings');
  fillList();
}

// What the prefix of a drawing's file name means: it says where the image goes on a page, and its size.
const KINDS = {
  hd: 'Headers: top of a page, 1600 × 1000',
  pn: 'Panels: in the page text, 1200 × 800',
  st: 'Stages: a step, 400 × 260',
  ex: 'Examples: a worked example',
  ic: 'Icons: an element icon, 240 × 240',
};
const KIND_SHORT = { hd: 'Header', pn: 'Panel', st: 'Stage', ex: 'Example', ic: 'Icon' };

let openKinds = new Set();   // the groups the user opened
function fillList() {
  const f = $('#find').value.trim().toLowerCase();
  const l = $('#list');
  l.innerHTML = '';
  for (const [k, label] of Object.entries(KINDS)) {
    const ns = names.filter(n => n.startsWith(k + '_') && (!f || n.includes(f)));
    if (!ns.length) continue;
    const d = document.createElement('details');
    d.dataset.k = k;
    d.open = openKinds.has(k) || (f && ns.length <= 40) || (name && name.startsWith(k + '_') && !f && openKinds.size === 0);
    d.innerHTML = `<summary><b>${k}_</b> ${label} <span class="n">${ns.length}</span></summary>`;
    d.addEventListener('toggle', () => { if (d.open) openKinds.add(k); else openKinds.delete(k); });
    const ul = document.createElement('div');
    ul.className = 'names';
    for (const n of ns) {
      const b = document.createElement('button');
      b.textContent = n; b.title = `svg/${n}.svg → static/images/${n.slice(3)}.webp`;
      b.classList.toggle('on', n === name);
      b.addEventListener('click', () => openDrawing(n));
      ul.appendChild(b);
    }
    d.appendChild(ul);
    l.appendChild(d);
  }
  if (!l.children.length) l.textContent = 'No drawing matches.';
  // the open drawing: its group open, and the list scrolled so that it is the first name in view
  const on = l.querySelector('.names button.on');
  if (on) {
    const d = on.closest('details');
    if (!d.open) { d.open = true; openKinds.add(d.dataset.k); }
    const list = on.parentElement;
    list.scrollTop = on.offsetTop;   // .names is positioned, so offsetTop counts from its top
  }
}
$('#find').addEventListener('input', fillList);
$('#find').addEventListener('keydown', e => { const b = $('#list .names button'); if (e.key === 'Enter' && b) openDrawing(b.textContent); });
$('#find').addEventListener('search', fillList);

async function openDrawing(n) {
  if (dirty && !confirm('Discard the changes to ' + name + '?')) return;
  const r = await fetch('/svg/' + encodeURIComponent(n) + '.svg');
  if (!r.ok) return status('No drawing svg/' + n + '.svg', true);
  name = n; isNew = false; location.hash = n;
  load(await r.text());
  fillList();
  status('Opened svg/' + n + '.svg');
}

function load(text) {
  const doc = new DOMParser().parseFromString(toEditor(text), 'image/svg+xml');
  if (doc.querySelector('parsererror')) return status('Not valid SVG', true);
  if (root) root.remove();
  root = document.importNode(doc.documentElement, true);
  stage.insertBefore(root, ov);
  $('#empty').hidden = true;
  ensureDefs();
  const g = groupDiscs();
  sel = []; hist = []; fut = []; lastPt = null;
  if (g) setTimeout(() => status(`Grouped ${g} icon${g > 1 ? 's' : ''} with ${g > 1 ? 'their' : 'its'} white disc.`), 0);
  setDirty(false);
  $('#zones').hidden = kind() !== 'hd';
  draw();
}

// An icon on a white disc (lib.icon_disc, disc_badge) is a shadowed white circle followed by the icon: put each such
// pair in one group, so that they move, scale and colour together.
function groupDiscs() {
  let n = 0;
  const white = c => ['#fff', '#ffffff', 'white'].includes((c || '').toLowerCase());
  for (const d of [...root.querySelectorAll('g[filter="url(#sh)"]')]) {
    const c = d.children.length === 1 && d.children[0];
    if (!c || c.tagName !== 'circle' || !white(c.getAttribute('fill')) || d.getAttribute('transform')) continue;
    const icon = d.nextElementSibling;
    if (!icon || icon.tagName !== 'use' || icon.getAttribute('transform')) continue;
    const cx = +c.getAttribute('cx'), cy = +c.getAttribute('cy'), r = +c.getAttribute('r');
    const ix = +icon.getAttribute('x') + +icon.getAttribute('width') / 2, iy = +icon.getAttribute('y') + +icon.getAttribute('height') / 2;
    if (Math.hypot(ix - cx, iy - cy) > r * .35 || +icon.getAttribute('width') > r * 2.2) continue;
    const p = d.parentNode;
    if (p !== root && p.children.length === 2) continue;   // already a group of its own
    const g = document.createElementNS(NS, 'g');
    p.insertBefore(g, d); g.append(d, icon); n++;
  }
  return n;
}

function ensureDefs() {   // the shadow and arrow head of lib.svg, for shapes added to an older drawing
  let d = root.querySelector('defs');
  if (!d) { d = document.createElementNS(NS, 'defs'); root.prepend(d); }
  const tmp = new DOMParser().parseFromString(`<svg xmlns="${NS}">${cfg.defs}</svg>`, 'image/svg+xml');
  for (const n of tmp.documentElement.children) if (!root.querySelector('#' + n.id)) d.appendChild(document.importNode(n, true));
}

$('#newkind').addEventListener('change', () => { $('#newboardrow').hidden = $('#newkind').value !== 'hd'; });
$('#newboardrow').hidden = $('#newkind').value !== 'hd';
$('#newgo').addEventListener('click', async () => {
  const k = $('#newkind').value, base = $('#newname').value.trim().toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-|-$/g, '');
  if (!base) return status('Give the new drawing an image name.', true);
  const n = k + '_' + base;
  if (names.includes(n)) return status(n + ' exists already: open it from the list.', true);
  if (dirty && !confirm('Discard the changes to ' + name + '?')) return;
  const j = await getJSON('/api/blank?kind=' + k + (k === 'hd' ? '&board=' + $('#newboard').value : ''));
  name = n; isNew = true; location.hash = n;
  load(j.svg); setDirty(true);
  status('New drawing ' + n + ': save it to create svg/' + n + '.svg');
});

// ---------- grid ----------
// Snapping: a dragged selection puts its nearest edge or centre on a grid line; a point of a line goes to a grid point.
const gridOn = () => $('#grid').checked, gridSize = () => +$('#gridsize').value;
$('#grid').checked = localStorage.getItem('grid') === '1';
if (localStorage.getItem('gridsize')) $('#gridsize').value = localStorage.getItem('gridsize');
for (const id of ['grid', 'gridsize']) $('#' + id).addEventListener('change', () => {
  localStorage.setItem('grid', gridOn() ? '1' : '0'); localStorage.setItem('gridsize', gridSize()); draw();
});
const snapV = v => Math.round(v / gridSize()) * gridSize();
const snapP = p => gridOn() ? { x: snapV(p.x), y: snapV(p.y) } : p;
function snapAxis(lo, size, d) {   // the move d along one axis, changed so that lo, lo+size/2 or lo+size lands on the grid
  let best = null;
  for (const v of [lo + d, lo + size / 2 + d, lo + size + d]) { const diff = snapV(v) - v; if (best === null || Math.abs(diff) < Math.abs(best)) best = diff; }
  return d + best;
}

// ---------- geometry ----------
function pt(e) { const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(root.getScreenCTM().inverse()); return { x: p.x, y: p.y }; }
function toRoot(el) { return root.getScreenCTM().inverse().multiply(el.getScreenCTM()); }   // el's coordinates to the drawing's
function parentM(el) { return el.parentNode === root ? new DOMMatrix() : toRoot(el.parentNode); }
function ptLocal(el, x, y) { const p = new DOMPoint(x, y).matrixTransform(parentM(el).inverse()); return { x: p.x, y: p.y }; }
function vecLocal(el, dx, dy) { const m = parentM(el).inverse(); return { x: m.a * dx + m.c * dy, y: m.b * dx + m.d * dy }; }

function box(el) {   // the bounding box of el in the drawing's coordinates
  let b;
  try { b = el.getBBox(); } catch (e) { return null; }
  const m = toRoot(el);
  const ps = [[b.x, b.y], [b.x + b.width, b.y], [b.x, b.y + b.height], [b.x + b.width, b.y + b.height]]
    .map(([x, y]) => new DOMPoint(x, y).matrixTransform(m));
  const xs = ps.map(p => p.x), ys = ps.map(p => p.y);
  const x = Math.min(...xs), y = Math.min(...ys);
  return { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y };
}
function union(bs) {
  bs = bs.filter(Boolean); if (!bs.length) return null;
  const x = Math.min(...bs.map(b => b.x)), y = Math.min(...bs.map(b => b.y));
  return { x, y, w: Math.max(...bs.map(b => b.x + b.w)) - x, h: Math.max(...bs.map(b => b.y + b.h)) - y };
}
const selBox = () => union(sel.map(box));

// ---------- items ----------
function isBg(el) {
  if (el.tagName !== 'rect') return false;
  const vb = root.viewBox.baseVal;
  return !+el.getAttribute('x') && !+el.getAttribute('y') && +el.getAttribute('width') === vb.width && +el.getAttribute('height') === vb.height;
}
const items = () => [...root.children].filter(e => e.tagName !== 'defs' && !isBg(e));
function topOf(t) { while (t && t.parentNode !== root) t = t.parentNode; return t; }
function pick(t, deep) {
  if (!root || !root.contains(t) || t === root) return null;
  const it = deep ? t : topOf(t);
  if (!it || it.tagName === 'defs' || isBg(it) || it.closest('defs')) return null;
  return it;
}

// ---------- transforms ----------
function setT(el, pre, orig) { el.setAttribute('transform', (pre + ' ' + (orig || '')).trim()); }
function tidy(el) {
  let t = el.getAttribute('transform');
  if (!t) return;
  const T = /^translate\(\s*([-\d.e]+)[ ,]+([-\d.e]+)\s*\)\s*translate\(\s*([-\d.e]+)[ ,]+([-\d.e]+)\s*\)/;
  while (T.test(t)) t = t.replace(T, (m, a, b, c, d) => `translate(${r2(+a + +c)} ${r2(+b + +d)})`);
  t = t.replace(/^translate\(0 0\)\s*/, '').trim();
  if (!t) return el.removeAttribute('transform');
  el.setAttribute('transform', t);
  if (el.transform.baseVal.numberOfItems > 3) {
    const m = el.transform.baseVal.consolidate().matrix;
    el.setAttribute('transform', `matrix(${[m.a, m.b, m.c, m.d, m.e, m.f].map(r3).join(' ')})`);
  }
}
function around(el, c, a, b, cc, d) {   // the transform matrix a b c d about the point c (drawing coordinates), in el's parent coordinates
  const q = ptLocal(el, c.x, c.y);
  return `matrix(${[a, b, cc, d, q.x - a * q.x - cc * q.y, q.y - b * q.x - d * q.y].map(r3).join(' ')})`;
}
function rotate(el, c, deg) { const q = ptLocal(el, c.x, c.y); return `rotate(${r2(deg)} ${r2(q.x)} ${r2(q.y)})`; }

// ---------- scaling ----------
// Scaling changes the shapes themselves (x, y, size, radius, corners, line width) where it can, not a transform
// around them: a transform would also scale the shadow (filter) of a card, board or sticky.
const BAKE = ['x', 'y', 'width', 'height', 'rx', 'ry', 'cx', 'cy', 'r', 'x1', 'y1', 'x2', 'y2', 'stroke-width'];
const BAKEABLE = ['rect', 'circle', 'ellipse', 'use', 'image', 'line'];
function leaves(el) { return el.tagName === 'g' ? [...el.children].flatMap(leaves) : [el]; }
const canBake = els => els.every(el => leaves(el).every(n => BAKEABLE.includes(n.tagName)));
function record(els) { return els.flatMap(leaves).map(n => [n, Object.fromEntries(BAKE.map(a => [a, n.getAttribute(a)]))]); }
function unbake(rec) { for (const [n, o] of rec) for (const [a, v] of Object.entries(o)) v === null ? n.removeAttribute(a) : n.setAttribute(a, v); }
function bake(rec, c, f) {   // scale by f about c (drawing coordinates), in each shape's own coordinates
  for (const [n, o] of rec) {
    const p = new DOMPoint(c.x, c.y).matrixTransform(toRoot(n).inverse());
    const v = a => +(o[a] || 0), set = (a, x) => n.setAttribute(a, r2(x));
    const X = a => set(a, p.x + (v(a) - p.x) * f), Y = a => set(a, p.y + (v(a) - p.y) * f), S = a => { if (o[a] !== null) set(a, v(a) * f); };
    if (n.tagName === 'circle' || n.tagName === 'ellipse') { X('cx'); Y('cy'); S('r'); S('rx'); S('ry'); }
    else if (n.tagName === 'line') { X('x1'); Y('y1'); X('x2'); Y('y2'); }
    else { X('x'); Y('y'); S('width'); S('height'); S('rx'); S('ry'); }
    S('stroke-width');
  }
}

// ---------- history ----------
const snapshot = () => root.innerHTML;
function commit(snap) { hist.push(snap); if (hist.length > 200) hist.shift(); fut = []; setDirty(true); }
function change(fn) { if (!root) return; const s = snapshot(); if (fn() !== false) { commit(s); draw(); } }
function restore(from, to) {
  if (!from.length) return;
  to.push(snapshot()); root.innerHTML = from.pop(); sel = []; setDirty(true); draw();
}

// ---------- overlay ----------
function draw() {
  ov.innerHTML = '';
  if (!root) return info();
  const vb = root.viewBox.baseVal;
  ov.setAttribute('viewBox', `${vb.x} ${vb.y} ${vb.width} ${vb.height}`);
  const u = 1 / root.getScreenCTM().a;   // one screen pixel in drawing units
  let o = '';
  if (gridOn()) {
    const g = gridSize(), step = g * Math.max(1, Math.ceil(6 * u / g));   // no closer than 6 screen pixels
    let d = '';
    for (let x = Math.ceil(vb.x / step) * step; x <= vb.x + vb.width; x += step) d += `M${x} ${vb.y}V${vb.y + vb.height}`;
    for (let y = Math.ceil(vb.y / step) * step; y <= vb.y + vb.height; y += step) d += `M${vb.x} ${y}H${vb.x + vb.width}`;
    o += `<path d="${d}" stroke="#154273" stroke-opacity=".12" stroke-width="${u}"/>`;
  }
  if ($('#mid').checked) {   // the centre of the drawing: a line across each way and a small ring where they meet
    const mx = vb.x + vb.width / 2, my = vb.y + vb.height / 2;
    o += `<path d="M${mx} ${vb.y}V${vb.y + vb.height}M${vb.x} ${my}H${vb.x + vb.width}" stroke="#2b8fd6" stroke-width="${1.5 * u}" stroke-dasharray="${10 * u} ${6 * u}" opacity=".8"/>`;
    o += `<circle cx="${mx}" cy="${my}" r="${8 * u}" fill="none" stroke="#2b8fd6" stroke-width="${1.5 * u}"/>`;
  }
  if (kind() === 'hd' && $('#wide').checked)   // the wide crop, 2.2 : 1 (crops.py): mobile and cards
    o += `<rect x="0" y="136" width="1600" height="728" fill="none" stroke="#76b82a" stroke-width="${2 * u}" stroke-dasharray="${8 * u} ${6 * u}" opacity=".9"/>`;
  if (kind() === 'hd' && $('#safe').checked)   // the safe square: in every crop
    o += `<rect x="420" y="170" width="760" height="660" fill="none" stroke="#ec6624" stroke-width="${2 * u}" stroke-dasharray="${8 * u} ${6 * u}" opacity=".7"/>`;
  for (const el of sel) { const b = box(el); if (b) o += `<rect x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" fill="none" stroke="#154273" stroke-width="${u}" stroke-dasharray="${4 * u} ${3 * u}"/>`; }
  const b = selBox();
  if (b) {
    const h = 9 * u, cx = b.x + b.w / 2;
    o += `<rect x="${b.x - 3 * u}" y="${b.y - 3 * u}" width="${b.w + 6 * u}" height="${b.h + 6 * u}" fill="none" stroke="#ec6624" stroke-width="${1.5 * u}"/>`;
    o += `<path d="M${cx} ${b.y - 3 * u} V${b.y - 26 * u}" stroke="#ec6624" stroke-width="${1.5 * u}"/>`;
    o += `<circle data-h="rot" cx="${cx}" cy="${b.y - 30 * u}" r="${h * .7}" fill="#fff" stroke="#ec6624" stroke-width="${2 * u}"/>`;
    o += `<rect data-h="scale" x="${b.x + b.w + 3 * u - h / 2}" y="${b.y + b.h + 3 * u - h / 2}" width="${h}" height="${h}" fill="#fff" stroke="#ec6624" stroke-width="${2 * u}"/>`;
    const S = sel.length === 1 && seg(target(sel[0]));
    if (S) {
      const P = S.P;
      if (S.type === 'C') for (const [e, c] of [[P[0], P[1]], [P[3], P[2]]])
        o += `<path d="M${e.x} ${e.y} L${c.x} ${c.y}" stroke="#154273" stroke-width="${1.5 * u}" stroke-dasharray="${4 * u} ${3 * u}"/>`;
      P.forEach((p, i) => {
        const ctrl = S.type === 'C' && (i === 1 || i === 2);
        o += ctrl ? `<circle data-h="pt${i}" cx="${p.x}" cy="${p.y}" r="${h * .75}" fill="#fff" stroke="#154273" stroke-width="${2.5 * u}"/>`
                  : `<circle data-h="pt${i}" cx="${p.x}" cy="${p.y}" r="${h * .8}" fill="#ec6624" stroke="#fff" stroke-width="${2 * u}"/>`;
      });
    }
  }
  ov.innerHTML = o;
  info();
  props();
}
$('#safe').addEventListener('change', draw);
$('#mid').checked = localStorage.getItem('mid') === '1';
$('#mid').addEventListener('change', () => { localStorage.setItem('mid', $('#mid').checked ? '1' : '0'); draw(); });
$('#wide').addEventListener('change', draw);
new ResizeObserver(() => draw()).observe(stage);

const LINE = /^\s*M\s*([-\d.e]+)[ ,]+([-\d.e]+)\s*L\s*([-\d.e]+)[ ,]+([-\d.e]+)\s*$/;
const N_ = '([-\\d.e]+)', SEP = '[ ,]+';
const CUBIC = new RegExp(`^\\s*M\\s*${N_}${SEP}${N_}\\s*C\\s*${N_}${SEP}${N_}${SEP}${N_}${SEP}${N_}${SEP}${N_}${SEP}${N_}\\s*$`);
// A straight line (M … L …, lib.arrow) or one Bézier curve (M … C …, lib.curve): its points in its own coordinates
// (pts) and in the drawing's (P). A line has its two ends; a curve its start, two control points and end.
function seg(el) {
  if (!el || el.tagName !== 'path') return null;
  const d = el.getAttribute('d') || '';
  let m = LINE.exec(d), type = 'L';
  if (!m) { m = CUBIC.exec(d); type = 'C'; }
  if (!m) return null;
  const v = m.slice(1).map(Number), pts = [];
  for (let i = 0; i < v.length; i += 2) pts.push({ x: v[i], y: v[i + 1] });
  const M = toRoot(el);
  return { type, pts, P: pts.map(p => new DOMPoint(p.x, p.y).matrixTransform(M)) };
}
function setSeg(el, type, pts) {
  const f = p => `${r2(p.x)} ${r2(p.y)}`;
  el.setAttribute('d', type === 'L' ? `M${f(pts[0])} L${f(pts[1])}` : `M${f(pts[0])} C${f(pts[1])} ${f(pts[2])} ${f(pts[3])}`);
}
function curveIt() {   // a straight line becomes a Bézier curve, bent a little so the control points show
  change(() => {
    const el = sel.length === 1 && target(sel[0]), S = seg(el);
    if (!S || S.type !== 'L') return false;
    const [a, b] = S.pts, dx = b.x - a.x, dy = b.y - a.y, k = .2;
    setSeg(el, 'C', [a, { x: a.x + dx / 3 - dy * k, y: a.y + dy / 3 + dx * k }, { x: a.x + 2 * dx / 3 - dy * k, y: a.y + 2 * dy / 3 + dx * k }, b]);
    sel = [el.parentNode === root ? el : sel[0]];
  });
}
function straighten() {
  change(() => {
    const el = sel.length === 1 && target(sel[0]), S = seg(el);
    if (!S || S.type !== 'C') return false;
    setSeg(el, 'L', [S.pts[0], S.pts[3]]);
  });
}

// ---------- arrow heads ----------
// Our head is the marker #ah of lib.AH. On a line's start it is turned round: orient="auto-start-reverse", which
// draws a marker-end as orient="auto" does.
const lineLike = t => t && (t.tagName === 'line' || t.tagName === 'polyline' || (t.tagName === 'path' && t.getAttribute('fill') === 'none'));
const headLines = () => sel.map(target).filter(lineLike);
function headProps() {
  const ls = headLines();
  $('#headbox').hidden = !ls.length;
  if (!ls.length) return;
  $('#headstart').checked = ls.every(t => t.getAttribute('marker-start'));
  $('#headend').checked = ls.every(t => t.getAttribute('marker-end'));
}
function setHead(at, on) {
  change(() => {
    const ls = headLines();
    if (!ls.length) return false;
    ensureDefs();
    const m = root.querySelector('marker#ah');
    if (m) m.setAttribute('orient', 'auto-start-reverse');
    for (const t of ls) on ? t.setAttribute('marker-' + at, 'url(#ah)') : t.removeAttribute('marker-' + at);
  });
}
$('#headstart').addEventListener('change', e => setHead('start', e.target.checked));
$('#headend').addEventListener('change', e => setHead('end', e.target.checked));

function info() {
  const i = $('#info');
  if (!root || !sel.length) { i.textContent = root ? `${items().length} shapes` : ''; props(); return; }
  const b = selBox();
  let t;
  if (sel.length === 1) t = describe(sel[0]) + (sel[0].parentNode !== root ? ' (inside a shape)' : '');
  else {
    const count = {};
    for (const el of sel) { const k = describe(el, false); count[k] = (count[k] || 0) + 1; }
    t = `${sel.length} shapes: ` + Object.entries(count).map(([k, n]) => n > 1 ? `${n} × ${k.toLowerCase()}` : k.toLowerCase()).join(', ');
  }
  if (b) t += ` · ${Math.round(b.w)} × ${Math.round(b.h)} at ${Math.round(b.x)}, ${Math.round(b.y)}`;
  i.innerHTML = '';
  const k = document.createElement('b'); k.textContent = t.split(' · ')[0]; i.appendChild(k);
  i.append(t.slice(k.textContent.length));
  if (stretched().length) { const w = document.createElement('span'); w.className = 'warn'; w.textContent = ' · sticky not 100:84: Make 100:84 under Properties'; i.appendChild(w); }
  markInk();
}
// What a selected shape is, in words, for the status bar.
const COLOUR_NAMES = { '#154273': 'dark blue', '#ec6624': 'orange', '#76b82a': 'green', '#c2410c': 'dark orange', '#ffd166': 'yellow',
  '#8fd3f4': 'light blue', '#f7a8b8': 'pink', '#b8e08a': 'light green', '#ffb489': 'light orange', '#ffffff': 'white',
  '#8aa0b8': 'soft grey', '#c7d3df': 'light grey', '#5d7a99': 'skin', '#8aa2bb': 'skin', '#3f5f80': 'skin', '#7d93ab': 'skin' };
const colourName = c => c ? (COLOUR_NAMES[norm(c)] || norm(c)) : '';
const partName = u => ((u.getAttribute('href') || '').match(/#([\w-]+)/) || [, ''])[1];
function describe(el, detail = true) {
  const t = target(el), uses = [el, ...el.querySelectorAll('use')].filter(n => n.tagName === 'use');
  const with_ = (k, ...d) => detail ? [k, ...d.filter(Boolean)].join(', ') : k;
  if (el.hasAttribute('data-gauge')) return with_('Gauge', el.getAttribute('data-gauge') + '%', colourName(mainColour(el)));
  const st = uses.filter(stickyOf);
  if (st.length && st.length === uses.length) {
    if (st.length > 1) return with_('Group of stickies', st.length + ' stickies');
    const n = linesOf(st[0]);
    return with_('Sticky', n ? `${n} lines` : 'blank', colourName(st[0].getAttribute('color')), stretched().includes(st[0]) && 'not 100:84');
  }
  const disc = el.tagName === 'g' && el.querySelector('g[filter="url(#sh)"] > circle') && uses.length === 1;
  if (disc) return with_('Icon on a disc', partName(uses[0]), colourName(uses[0].getAttribute('color')));
  if (t.tagName === 'use') {
    const p = partName(t), m = p.match(/^timer-(\d+)$/);
    if (m) return with_('Timer', m[1] + ' minutes');
    return with_('Icon', p, colourName(t.getAttribute('color')));
  }
  if (t.tagName === 'rect') {
    if (boardLike(t) && isBoard(el)) {
      const w = +t.getAttribute('width'), h = +t.getAttribute('height');
      return with_('Board', w === 740 && h === 600 ? 'square' : w === 1120 && h === 600 ? 'rectangle' : `${w} × ${h}`);
    }
    if (boardLike(t)) return with_('Card', 'white with a shadow');
    return with_('Rectangle', colourName(t.getAttribute('fill')));
  }
  if (t.tagName === 'path') {
    const c = colourName(t.getAttribute('stroke') !== 'none' && t.getAttribute('stroke') || t.getAttribute('fill'));
    const S = seg(t);
    if (t.getAttribute('marker-start') && t.getAttribute('marker-end')) return with_(S && S.type === 'L' ? 'Double arrow' : 'Curved double arrow', c);
    if (t.getAttribute('marker-end') || t.getAttribute('marker-start')) return with_(S && S.type === 'L' ? 'Arrow' : S ? 'Curved arrow (Bézier)' : 'Curved arrow', c);
    if (S) return with_(S.type === 'L' ? 'Line' : 'Curve (Bézier)', c);
    return with_('Path', c);
  }
  if (t.tagName === 'circle') return with_('Circle', colourName(t.getAttribute('fill')));
  if (t.tagName === 'ellipse') return with_('Ellipse', colourName(t.getAttribute('fill')));
  if (t.tagName === 'line') return with_('Line', colourName(t.getAttribute('stroke')));
  if (t.tagName === 'image') return with_('Picture', (t.getAttribute('href') || '').split('/').pop());
  if (t.tagName === 'text') return with_('Text', JSON.stringify(t.textContent.slice(0, 30)));
  if (t.tagName === 'g') return with_('Group', `${t.children.length} parts`);
  return t.tagName;
}
function stretched() {   // stickies whose shape is not ours, 100:84
  const out = [];
  for (const el of sel) for (const u of [el, ...el.querySelectorAll('use')]) {
    if (u.tagName !== 'use' || !/sticky-note/.test(u.getAttribute('href') || '')) continue;
    const m = toRoot(u), w = +u.getAttribute('width') * Math.hypot(m.a, m.b), h = +u.getAttribute('height') * Math.hypot(m.c, m.d);
    const q = h / w;
    if (Math.abs(q - .84) > .015) out.push(u);
  }
  return out;
}

// ---------- pointer ----------
function drag(e, move, end) {
  stage.setPointerCapture(e.pointerId);
  const mv = ev => move(pt(ev), ev);
  const up = ev => { stage.removeEventListener('pointermove', mv); stage.removeEventListener('pointerup', up); if (end) end(pt(ev), ev); };
  stage.addEventListener('pointermove', mv); stage.addEventListener('pointerup', up);
}

stage.addEventListener('pointerdown', e => {
  if (!root || e.button !== 0) return;
  const h = e.target.closest && e.target.closest('[data-h]');
  if (h) { e.preventDefault(); return handle(h.dataset.h, e); }
  const it = pick(e.target, e.altKey);
  if (!it) { lastPt = snapP(pt(e)); if (!e.shiftKey) sel = []; draw(); return band(e); }
  if (e.shiftKey) { sel = sel.includes(it) ? sel.filter(s => s !== it) : [...sel, it]; return draw(); }
  if (!sel.includes(it)) sel = [it];
  draw();
  move(e);
});

function move(e) {
  const p0 = pt(e), orig = sel.map(el => el.getAttribute('transform')), s = snapshot(), b0 = selBox();
  let moved = false;
  drag(e, (p, ev) => {
    let dx = p.x - p0.x, dy = p.y - p0.y;
    if (!moved && Math.hypot(dx, dy) < 2 / root.getScreenCTM().a) return;
    if (ev.shiftKey) { if (Math.abs(dx) > Math.abs(dy)) dy = 0; else dx = 0; }
    if (gridOn() && b0) { if (dx) dx = snapAxis(b0.x, b0.w, dx); if (dy) dy = snapAxis(b0.y, b0.h, dy); }
    moved = true;
    sel.forEach((el, i) => { const v = vecLocal(el, dx, dy); setT(el, `translate(${r2(v.x)} ${r2(v.y)})`, orig[i]); });
    draw();
  }, () => { if (moved) { sel.forEach(tidy); commit(s); draw(); } });
}

function band(e) {
  const p0 = pt(e);
  const r = document.createElementNS(NS, 'rect');
  r.setAttribute('fill', 'rgba(21,66,115,.08)'); r.setAttribute('stroke', '#154273'); r.setAttribute('stroke-width', 1 / root.getScreenCTM().a);
  ov.appendChild(r);
  const add = sel.slice();
  drag(e, p => {
    const x = Math.min(p.x, p0.x), y = Math.min(p.y, p0.y), w = Math.abs(p.x - p0.x), h = Math.abs(p.y - p0.y);
    for (const [k, v] of Object.entries({ x, y, width: w, height: h })) r.setAttribute(k, v);
  }, p => {
    const x = Math.min(p.x, p0.x), y = Math.min(p.y, p0.y), w = Math.abs(p.x - p0.x), h = Math.abs(p.y - p0.y);
    if (w > 2 || h > 2) sel = [...new Set([...add, ...items().filter(el => { const b = box(el); return b && b.x < x + w && b.x + b.w > x && b.y < y + h && b.y + b.h > y; })])];
    draw();
  });
}

function handle(k, e) {
  const b = selBox(), c = { x: b.x + b.w / 2, y: b.y + b.h / 2 }, p0 = pt(e);
  const orig = sel.map(el => el.getAttribute('transform')), s = snapshot();
  let done = false;
  if (k === 'scale') {
    const d0 = Math.hypot(p0.x - c.x, p0.y - c.y), rec = canBake(sel) ? record(sel) : null;
    drag(e, p => {
      const f = Math.max(.05, Math.round(Math.hypot(p.x - c.x, p.y - c.y) / d0 * 100) / 100);
      if (rec) { unbake(rec); bake(rec, c, f); }
      else sel.forEach((el, i) => setT(el, around(el, c, f, 0, 0, f), orig[i]));
      done = true; draw(); status(`Scale ${Math.round(f * 100)}%`);
    }, end);
  } else if (k === 'rot') {
    const a0 = Math.atan2(p0.y - c.y, p0.x - c.x);
    drag(e, (p, ev) => {
      let a = (Math.atan2(p.y - c.y, p.x - c.x) - a0) * 180 / Math.PI;
      a = ev.shiftKey ? Math.round(a / 15) * 15 : Math.round(a * 2) / 2;
      sel.forEach((el, i) => setT(el, rotate(el, c, a), orig[i]));
      done = true; draw(); status(`Turn ${a}°`);
    }, end);
  } else {   // a point of a line or curve: an end, or a control point
    const el = target(sel[0]), S = seg(el), i = +k.slice(2), last = S.pts.length - 1;
    // Shift: in 15° steps from the point it belongs to (a control point from its end, an end from the other end)
    const anchor = S.type === 'C' && i === 1 ? S.P[0] : S.type === 'C' && i === 2 ? S.P[3] : S.P[i === 0 ? last : 0];
    drag(e, (p, ev) => {
      if (ev.shiftKey) {
        const a = Math.round(Math.atan2(p.y - anchor.y, p.x - anchor.x) / (Math.PI / 12)) * (Math.PI / 12), r = Math.hypot(p.x - anchor.x, p.y - anchor.y);
        p = { x: anchor.x + r * Math.cos(a), y: anchor.y + r * Math.sin(a) };
      } else p = snapP(p);
      const q = new DOMPoint(p.x, p.y).matrixTransform(toRoot(el).inverse());
      const pts = S.pts.slice(); pts[i] = { x: q.x, y: q.y };
      setSeg(el, S.type, pts);
      done = true; draw();
    }, () => { if (done) { commit(s); draw(); } });
    return;
  }
  function end() { if (done) { sel.forEach(tidy); commit(s); draw(); } status('Ready.'); }
}

// ---------- properties ----------
// The numbers of a shape, to type in. A group that holds one shape (a card, a board) shows that shape's.
const FIELDS = {
  rect: [['x', 'x'], ['y', 'y'], ['width', 'w'], ['height', 'h'], ['rx', 'corner']],
  circle: [['cx', 'x'], ['cy', 'y'], ['r', 'radius']],
  ellipse: [['cx', 'x'], ['cy', 'y'], ['rx', 'rx'], ['ry', 'ry']],
  use: [['x', 'x'], ['y', 'y'], ['width', 'w'], ['height', 'h']],
  line: [['x1', 'x1'], ['y1', 'y1'], ['x2', 'x2'], ['y2', 'y2']],
  image: [['x', 'x'], ['y', 'y'], ['width', 'w'], ['height', 'h']],
};
function target(el) {
  let t = el;
  while (t && t.tagName === 'g' && t.children.length === 1 && !t.getAttribute('transform')) t = t.children[0];
  return t || el;
}
const isBoard = el => { const t = target(el); return kind() === 'hd' && t.tagName === 'rect' && +t.getAttribute('width') >= 600 && +t.getAttribute('height') >= 400; };
let propsFor = null;
function props() {
  const sec = $('#propsec'), box = $('#props');
  sec.hidden = !sel.length;
  $('#boardbtns').hidden = !(sel.length === 1 && isBoard(sel[0]));
  stickyProps();
  gaugeProps();
  headProps();
  const S = sel.length === 1 && seg(target(sel[0]));
  $('#segbox').hidden = !S;
  if (S) { $('#curveit').hidden = S.type !== 'L'; $('#straighten').hidden = S.type !== 'C'; }
  $('#makeboard').hidden = !sel.some(el => target(el).tagName === 'rect' && !boardLike(target(el)));
  if (sel.length !== 1) { box.innerHTML = sel.length ? `<span class="what">${sel.length} shapes</span>` : ''; propsFor = null; return; }
  const t = target(sel[0]);
  if (propsFor !== t) {
    propsFor = t;
    const fs = FIELDS[t.tagName] || [];
    let h = `<span class="what"></span>`;
    for (const [a, l] of fs) h += `<label for="pp-${a}">${l}</label><input id="pp-${a}" data-a="${a}" inputmode="decimal">`;
    if (t.tagName === 'path') h += `<label for="pp-d">path</label><input id="pp-d" data-a="d" class="wide">`;
    h += `<label for="pp-transform">transform</label><input id="pp-transform" data-a="transform" class="wide" placeholder="none">`;
    h += `<label for="pp-opacity">opacity</label><input id="pp-opacity" data-a="opacity" inputmode="decimal" placeholder="1">`;
    box.innerHTML = h;
    box.querySelectorAll('input').forEach(i => i.addEventListener('change', () => setProp(t, i)));
  }
  box.querySelector('.what').textContent = describe(sel[0]) + (t !== sel[0] ? ' · the numbers of its ' + t.tagName : '');
  box.querySelectorAll('input').forEach(i => { if (document.activeElement !== i) i.value = t.getAttribute(i.dataset.a) || ''; });
}
function setProp(t, i) {
  const a = i.dataset.a, v = i.value.trim();
  const numeric = !['d', 'transform'].includes(a);
  if (numeric && v !== '' && !isFinite(+v)) { status(`${a}: a number, please.`, true); i.value = t.getAttribute(a) || ''; return; }
  change(() => {
    if (v === '') { if (['transform', 'opacity', 'rx'].includes(a)) t.removeAttribute(a); else return false; }
    else t.setAttribute(a, numeric ? String(r2(+v)) : v);
  });
}

function centre(axis) {
  change(() => {
    const b = selBox(); if (!b) return false;
    const vb = root.viewBox.baseVal;
    const dx = axis !== 'y' ? r2(vb.x + vb.width / 2 - (b.x + b.w / 2)) : 0, dy = axis !== 'x' ? r2(vb.y + vb.height / 2 - (b.y + b.h / 2)) : 0;
    if (!dx && !dy) return false;
    for (const el of sel) {
      const t = target(el);
      // a plain rect or use straight in the drawing: change its x and y; anything else: move it
      if (sel.length === 1 && ['rect', 'use', 'image'].includes(t.tagName) && toRoot(t).isIdentity) {
        t.setAttribute('x', r2(+t.getAttribute('x') + dx)); t.setAttribute('y', r2(+t.getAttribute('y') + dy));
      } else { const v = vecLocal(el, dx, dy); setT(el, `translate(${r2(v.x)} ${r2(v.y)})`, el.getAttribute('transform')); tidy(el); }
    }
  });
}
// Stickies: svg/parts/sticky-note-blank, -two, sticky-note (three lines) and -four; our shape is 100:84.
const VARIANT = { 0: 'sticky-note-blank', 2: 'sticky-note-two', 3: 'sticky-note', 4: 'sticky-note-four' };
const STICKY = /sticky-note(-blank|-two|-four)?\.svg#sticky-note(-blank|-two|-four)?/;
const stickyOf = u => u.tagName === 'use' && STICKY.test(u.getAttribute('href') || '');
const stickies = () => sel.flatMap(el => [el, ...el.querySelectorAll('use')].filter(stickyOf));
function linesOf(u) { const m = STICKY.exec(u.getAttribute('href')); return { '-blank': 0, '-two': 2, '-four': 4 }[m[1]] ?? 3; }
function setLines(u, n) { const v = VARIANT[n], h = u.getAttribute('href'); u.setAttribute('href', h.replace(STICKY, `${v}.svg#${v}`)); }
function standardSticky() {   // our shape, 100:84: the same width and centre
  change(() => {
    let n = 0;
    for (const u of stickies()) {
      const w = +u.getAttribute('width'), h = +u.getAttribute('height'), y = +u.getAttribute('y');
      if (Math.abs(h / w - .84) <= .015) continue;
      u.setAttribute('height', r2(w * .84)); u.setAttribute('y', r2(y + h / 2 - w * .42)); n++;
    }
    if (!n) return false;
    status(`Gave ${n} ${n > 1 ? 'stickies' : 'sticky'} our shape, 100:84.`);
  });
}
document.querySelectorAll('[data-lines]').forEach(b => b.addEventListener('click', () => change(() => {
  const us = stickies(); if (!us.length) return false;
  us.forEach(u => setLines(u, +b.dataset.lines));
})));
function stickyProps() {
  const us = stickies();
  $('#stickybox').hidden = !us.length;
  if (!us.length) return;
  const ls = new Set(us.map(linesOf));
  document.querySelectorAll('[data-lines]').forEach(b => b.classList.toggle('on', ls.size === 1 && ls.has(+b.dataset.lines)));
  $('#stdsticky').hidden = !stretched().length;
}
// Gauges added in the editor keep their numbers (data-gauge, data-x, data-y, data-r), so they can be drawn again.
const gaugeOf = () => sel.length === 1 && sel[0].hasAttribute('data-gauge') ? sel[0] : null;
function gaugeProps() {
  const g = gaugeOf();
  $('#gaugebox').hidden = !g;
  if (g && document.activeElement !== $('#gaugeedit')) $('#gaugeedit').value = g.getAttribute('data-gauge');
}
$('#gaugeedit').addEventListener('change', async () => {
  const g = gaugeOf(); if (!g) return;
  const v = Math.max(0, Math.min(100, +$('#gaugeedit').value || 0));
  const fill = g.querySelectorAll('path')[1], c = (fill && fill.getAttribute('stroke')) || '#76b82a';   // its colour, also after recolouring
  const q = { kind: 'gauge', x: g.getAttribute('data-x'), y: g.getAttribute('data-y'), r: g.getAttribute('data-r'), pct: v, c };
  const j = await getJSON('/api/snippet?' + new URLSearchParams(q));
  if (!j.svg) return status('Could not draw the gauge.', true);
  change(() => { const n = frag(j.svg)[0]; g.replaceChildren(...n.childNodes); g.setAttribute('data-gauge', n.getAttribute('data-gauge')); });
  status(`Gauge filled to ${v}%.`);
});
function shadowed(t) { for (let e = t; e && e !== root; e = e.parentNode) if (e.getAttribute('filter') === 'url(#sh)') return e; return null; }
const boardLike = t => shadowed(t) && norm(t.getAttribute('fill')) === '#ffffff';
function makeBoard() {   // the selected rectangles as boards: white, with our shadow and corner 20, as lib.card
  change(() => {
    let n = 0;
    sel = sel.map(el => {
      const t = target(el);
      if (t.tagName !== 'rect' || boardLike(t)) return el;
      t.setAttribute('fill', '#fff'); t.setAttribute('rx', 20); t.removeAttribute('ry');
      for (const a of ['opacity', 'fill-opacity', 'stroke', 'stroke-width']) t.removeAttribute(a);
      n++;
      if (shadowed(t)) return el;
      const g = document.createElementNS(NS, 'g');
      g.setAttribute('filter', 'url(#sh)');
      t.parentNode.insertBefore(g, t); g.appendChild(t);
      return el === t ? g : el;
    });
    if (!n) return false;
    status(`Made ${n} board${n > 1 ? 's' : ''}.`);
  });
}
function board(w, h) {   // a header's board in a standard size, centred
  change(() => {
    const t = target(sel[0]), vb = root.viewBox.baseVal;
    let el = t; while (el !== root) { el.removeAttribute('transform'); el = el.parentNode; if (el === sel[0].parentNode) break; }
    t.setAttribute('x', (vb.width - w) / 2); t.setAttribute('y', (vb.height - h) / 2);
    t.setAttribute('width', w); t.setAttribute('height', h); t.setAttribute('rx', 20);
  });
}

// ---------- commands ----------
function nudge(dx, dy) { change(() => { if (!sel.length) return false; sel.forEach(el => { const v = vecLocal(el, dx, dy); setT(el, `translate(${r2(v.x)} ${r2(v.y)})`, el.getAttribute('transform')); tidy(el); }); }); }
function turn(a) { change(() => { const b = selBox(); if (!b) return false; const c = { x: b.x + b.w / 2, y: b.y + b.h / 2 }; sel.forEach(el => { setT(el, rotate(el, c, a), el.getAttribute('transform')); tidy(el); }); }); }
function scale(f) {
  change(() => {
    const b = selBox(); if (!b) return false;
    const c = { x: b.x + b.w / 2, y: b.y + b.h / 2 };
    if (canBake(sel)) return bake(record(sel), c, f);
    sel.forEach(el => { setT(el, around(el, c, f, 0, 0, f), el.getAttribute('transform')); tidy(el); });
  });
}
function flip() { change(() => { const b = selBox(); if (!b) return false; const c = { x: b.x + b.w / 2, y: b.y + b.h / 2 }; sel.forEach(el => { setT(el, around(el, c, -1, 0, 0, 1), el.getAttribute('transform')); tidy(el); }); }); }

const order = els => els.slice().sort((a, b) => a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1);

const commands = {
  undo: () => restore(hist, fut),
  redo: () => restore(fut, hist),
  del: () => change(() => { if (!sel.length) return false; sel.forEach(el => el.remove()); sel = []; }),
  dup: () => change(() => {
    if (!sel.length) return false;
    const d = 20 * (cfg.sizes[kind()] ? size().note / 100 : 1);
    sel = order(sel).map(el => { const c = el.cloneNode(true); c.removeAttribute('id'); el.parentNode.insertBefore(c, order(sel).at(-1).nextSibling); const v = vecLocal(c, d, d); setT(c, `translate(${r2(v.x)} ${r2(v.y)})`, c.getAttribute('transform')); tidy(c); return c; });
  }),
  group: () => change(() => {
    if (sel.length < 2) return false;
    const parent = sel[0].parentNode;
    if (sel.some(el => el.parentNode !== parent)) { status('Group shapes that sit in the same shape.', true); return false; }
    const els = order(sel), g = document.createElementNS(NS, 'g');
    parent.insertBefore(g, els.at(-1).nextSibling);
    els.forEach(el => g.appendChild(el));
    sel = [g];
  }),
  ungroup: () => change(() => {
    const gs = sel.filter(el => el.tagName === 'g');
    if (!gs.length) return false;
    const out = [];
    for (const g of gs) {
      const extra = [...g.attributes].map(a => a.name).filter(n => n !== 'transform');
      if (extra.length) { status(`This group carries ${extra.join(', ')} (such as the shadow): it stays a group.`, true); out.push(g); continue; }
      const t = g.getAttribute('transform') || '';
      for (const c of [...g.children]) { if (t) { setT(c, t, c.getAttribute('transform')); tidy(c); } g.parentNode.insertBefore(c, g); out.push(c); }
      g.remove();
    }
    sel = out;
  }),
  raise: e => change(() => { if (!sel.length) return false; for (const el of order(sel).reverse()) { const n = el.nextElementSibling; if (e && e.shiftKey) el.parentNode.appendChild(el); else if (n) n.after(el); } }),
  lower: e => change(() => {
    if (!sel.length) return false;
    for (const el of order(sel)) {
      const p = el.previousElementSibling;
      const floor = [...el.parentNode.children].filter(n => n.tagName === 'defs' || (el.parentNode === root && isBg(n))).at(-1);
      if (e && e.shiftKey) { if (floor) floor.after(el); else el.parentNode.prepend(el); }
      else if (p && p !== floor) p.before(el);
    }
  }),
  flip,
  reroll: () => change(() => {
    let n = 0;
    for (const el of sel) for (const u of [el, ...el.querySelectorAll('use')]) {
      if (u.tagName !== 'use') continue;
      if (!stickyOf(u)) continue;
      if (linesOf(u) !== 0) setLines(u, [2, 3, 4][Math.floor(Math.random() * 3)]);
      const M = toRoot(u), now = Math.atan2(M.b, M.a) * 180 / Math.PI, want = Math.round((Math.random() * 8 - 4) * 10) / 10;
      const b = box(u), c = { x: b.x + b.w / 2, y: b.y + b.h / 2 };
      setT(el, rotate(el, c, want - now), el.getAttribute('transform')); tidy(el);
      n++;
    }
    if (!n) { status('Select one or more stickies to re-roll.', true); return false; }
  }),
  save,
  centreX: () => centre('x'),
  centreY: () => centre('y'),
  centre: () => centre(),
  makeBoard,
  standardSticky,
  curveIt,
  straighten,
  boardSquare: () => board(740, 600),
  boardRect: () => board(1120, 600),
};
document.querySelectorAll('[data-do]').forEach(b => b.addEventListener('click', e => commands[b.dataset.do](e)));

// ---------- colour ----------
const SKIP = /^(none|transparent|currentcolor|context-stroke|context-fill|inherit)$|^url\(/i;
const norm = c => { c = (c || '').trim().toLowerCase(); if (c === 'white' || c === '#fff') return '#ffffff'; if (c === 'black' || c === '#000') return '#000000'; return c; };
function paints(el) {
  const out = [];
  for (const n of [el, ...el.querySelectorAll('*')]) for (const a of ['color', 'fill', 'stroke']) {
    const v = n.getAttribute(a);
    if (v && !SKIP.test(v.trim())) out.push([n, a, norm(v)]);
  }
  return out;
}
function mainColour(el) {   // the most used colour of a shape, leaving white and black aside unless there is no other
  const ps = paints(el), count = {};
  for (const [, , v] of ps) count[v] = (count[v] || 0) + 1;
  const best = list => list.sort((a, b) => count[b] - count[a])[0];
  return best(Object.keys(count).filter(v => v !== '#ffffff' && v !== '#000000')) || best(Object.keys(count).filter(v => v === '#ffffff'));
}
function recolour(c) {
  change(() => {
    if (!sel.length) return false;
    for (const el of sel) { const m = mainColour(el); if (m) for (const [n, a, v] of paints(el)) if (v === m) n.setAttribute(a, c); }
  });
}
function buildPalette() {
  const p = $('#palette');
  for (const [, cs] of Object.entries(cfg.palette)) {
    for (const c of cs) {
      const b = document.createElement('button');
      b.style.background = c; b.title = c; b.dataset.c = c;
      b.addEventListener('click', () => { ink = c; markInk(true); if (sel.length) recolour(c); });
      p.appendChild(b);
    }
    const g = document.createElement('span'); g.className = 'gap'; p.appendChild(g);
  }
  markInk(true);
}
function markInk(own) {
  const c = !own && sel.length === 1 ? mainColour(sel[0]) : norm(ink);
  document.querySelectorAll('#palette button').forEach(b => b.classList.toggle('on', norm(b.dataset.c) === c));
}

// ---------- adding ----------
function frag(s) {
  const d = new DOMParser().parseFromString(`<svg xmlns="${NS}">${toEditor(s)}</svg>`, 'image/svg+xml');
  return [...d.documentElement.children].map(n => document.importNode(n, true));
}
function spot() {
  if (lastPt) return snapP(lastPt);
  const vb = root.viewBox.baseVal;
  return snapP({ x: vb.x + vb.width / 2, y: vb.y + vb.height / 2 });
}
async function add(q) {
  if (!root) return status('Open a drawing first.', true);
  if (q.kind === 'board' && kind() !== 'hd') return status('A board is for a header (hd_).', true);
  const p = spot();
  const j = await getJSON('/api/snippet?' + new URLSearchParams({ x: r2(p.x), y: r2(p.y), c: ink, ...q }));
  if (!j.svg) return status(j.error || 'Could not add that.', true);
  change(() => {
    const els = frag(j.svg);
    let el = els[0];
    if (els.length > 1) { el = document.createElementNS(NS, 'g'); els.forEach(e => el.appendChild(e)); }
    if (q.kind === 'board') {   // behind everything: after the defs and the background
      const floor = [...root.children].filter(n => n.tagName === 'defs' || isBg(n)).at(-1);
      if (floor) floor.after(el); else root.prepend(el);
    } else root.appendChild(el);
    sel = [el];
  });
  status('Added. Drag it into place.');
}
const ADD = {
  sticky: () => ({ kind: 'sticky', w: size().note, lines: $('#stickyvar').value }),
  arrow: () => ({ kind: 'arrow', w: size().note * .8, lw: size().arrow, c: ink === '#154273' ? '#ec6624' : ink }),
  card: () => ({ kind: 'card', w: size().note * 1.6, h: size().note * 1.1, c: '#ffffff' }),
  board: () => ({ kind: 'board', board: $('#board').value }),
  gauge: () => ({ kind: 'gauge', r: r2(size().note * .9), pct: $('#gaugepct').value, c: ink === '#154273' ? '#76b82a' : ink }),
  timer: () => ({ kind: 'timer', w: size().icon * 1.2, m: $('#minutes').value }),
};
document.querySelectorAll('[data-add]').forEach(b => b.addEventListener('click', () => add(ADD[b.dataset.add]())));

function buildParts() {
  const box = $('#parts');
  for (const [f, id] of parts) {
    const b = document.createElement('button');
    b.title = id; b.dataset.id = id;
    b.innerHTML = `<svg viewBox="0 0 24 24"><use href="/svg/parts/${f}.svg#${id}" width="24" height="24" color="#154273"/></svg>`;
    b.addEventListener('click', () => add({ kind: $('#ondisc').checked ? 'disc-icon' : 'part', file: f, id, w: size().icon }));
    box.appendChild(b);
  }
}
$('#pfind').addEventListener('input', e => {
  const f = e.target.value.trim().toLowerCase();
  document.querySelectorAll('#parts button').forEach(b => { b.hidden = f && !b.dataset.id.includes(f); });
});

// ---------- saving ----------
async function save() {
  if (!root) return;
  const s = toFile(new XMLSerializer().serializeToString(root));
  status('Saving…');
  const r = await fetch('/api/save', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Editor': '1' }, body: JSON.stringify({ name, svg: s, new: isNew }) });
  const j = await r.json();
  if (!j.ok) return status(j.error, true);
  if (isNew) { isNew = false; await refreshList(); }
  setDirty(false);
  status(j.message + ` See http://127.0.0.1:1111/images/${name.slice(3)}.webp`);
}

// ---------- keys ----------
document.addEventListener('keydown', e => {
  if (e.target.matches('input, select, textarea')) return;
  const k = e.key, ctrl = e.ctrlKey || e.metaKey, big = gridOn() ? (e.shiftKey ? 1 : gridSize()) : (e.shiftKey ? 10 : 1);
  const run = f => { e.preventDefault(); f(); };
  if (ctrl && k.toLowerCase() === 's') return run(save);
  if (!root) return;
  if (ctrl && k.toLowerCase() === 'z') return run(e.shiftKey ? commands.redo : commands.undo);
  if (ctrl && k.toLowerCase() === 'y') return run(commands.redo);
  if (ctrl && k.toLowerCase() === 'd') return run(commands.dup);
  if (ctrl && k.toLowerCase() === 'g') return run(e.shiftKey ? commands.ungroup : commands.group);
  if (ctrl && k.toLowerCase() === 'a') return run(() => { sel = items(); draw(); });
  if (ctrl) return;
  if (k === 'Delete' || k === 'Backspace') return run(commands.del);
  if (k === 'Escape') return run(() => { sel = []; draw(); });
  if (k === 'ArrowLeft') return run(() => nudge(-big, 0));
  if (k === 'ArrowRight') return run(() => nudge(big, 0));
  if (k === 'ArrowUp') return run(() => nudge(0, -big));
  if (k === 'ArrowDown') return run(() => nudge(0, big));
  if (k === '[' || k === '{') return run(() => turn(e.shiftKey ? -15 : -1));
  if (k === ']' || k === '}') return run(() => turn(e.shiftKey ? 15 : 1));
  if (k === '-' || k === '_') return run(() => scale(.95));
  if (k === '=' || k === '+') return run(() => scale(1 / .95));
  if (k === 'PageUp') return run(() => commands.raise(e));
  if (k === 'PageDown') return run(() => commands.lower(e));
  if (k.toLowerCase() === 'h') return run(flip);
  if (k.toLowerCase() === 'c' && !ctrl) return run(() => { $('#mid').checked = !$('#mid').checked; $('#mid').dispatchEvent(new Event('change')); });
  if (k.toLowerCase() === 'g') return run(() => { $('#grid').checked = !gridOn(); $('#grid').dispatchEvent(new Event('change')); status(gridOn() ? `Grid on, ${gridSize()}.` : 'Grid off.'); });
  if (k.toLowerCase() === 'r') return run(commands.reroll);
});

init();
