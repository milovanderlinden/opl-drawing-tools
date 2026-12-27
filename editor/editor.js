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
function setDirty(d) { dirty = d; $('#title').textContent = name ? name + (dirty ? ' •' : '') : 'OPL drawing editor'; }
window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });

// ---------- loading ----------
const toEditor = s => s.replace(/href="parts\//g, 'href="/svg/parts/');
const toFile = s => s.replace(/href="\/svg\/parts\//g, 'href="parts/');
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

function fillList() {
  const f = $('#find').value.trim().toLowerCase();
  const l = $('#list');
  l.innerHTML = '';
  for (const n of names) if (!f || n.includes(f)) { const o = document.createElement('option'); o.textContent = n; l.appendChild(o); }
}
$('#find').addEventListener('input', fillList);
$('#find').addEventListener('keydown', e => { if (e.key === 'Enter' && $('#list').options.length) openDrawing($('#list').options[0].value); });
$('#list').addEventListener('change', e => openDrawing(e.target.value));

async function openDrawing(n) {
  if (dirty && !confirm('Discard the changes to ' + name + '?')) return;
  const r = await fetch('/svg/' + encodeURIComponent(n) + '.svg');
  if (!r.ok) return status('No drawing svg/' + n + '.svg', true);
  name = n; isNew = false; location.hash = n;
  load(await r.text());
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
  sel = []; hist = []; fut = []; lastPt = null;
  setDirty(false);
  $('#safe').parentElement.hidden = kind() !== 'hd';
  draw();
}

function ensureDefs() {   // the shadow and arrow head of lib.svg, for shapes added to an older drawing
  let d = root.querySelector('defs');
  if (!d) { d = document.createElementNS(NS, 'defs'); root.prepend(d); }
  const tmp = new DOMParser().parseFromString(`<svg xmlns="${NS}">${cfg.defs}</svg>`, 'image/svg+xml');
  for (const n of tmp.documentElement.children) if (!root.querySelector('#' + n.id)) d.appendChild(document.importNode(n, true));
}

$('#newgo').addEventListener('click', async () => {
  const k = $('#newkind').value, base = $('#newname').value.trim().toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-|-$/g, '');
  if (!base) return status('Give the new drawing an image name.', true);
  const n = k + '_' + base;
  if (names.includes(n)) return status(n + ' exists already: open it from the list.', true);
  if (dirty && !confirm('Discard the changes to ' + name + '?')) return;
  const j = await getJSON('/api/blank?kind=' + k);
  name = n; isNew = true; location.hash = n;
  load(j.svg); setDirty(true);
  status('New drawing ' + n + ': save it to create svg/' + n + '.svg');
});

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
  if (kind() === 'hd' && $('#safe').checked)
    o += `<rect x="420" y="170" width="760" height="660" fill="none" stroke="#ec6624" stroke-width="${2 * u}" stroke-dasharray="${8 * u} ${6 * u}" opacity=".7"/>`;
  for (const el of sel) { const b = box(el); if (b) o += `<rect x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" fill="none" stroke="#154273" stroke-width="${u}" stroke-dasharray="${4 * u} ${3 * u}"/>`; }
  const b = selBox();
  if (b) {
    const h = 9 * u, cx = b.x + b.w / 2;
    o += `<rect x="${b.x - 3 * u}" y="${b.y - 3 * u}" width="${b.w + 6 * u}" height="${b.h + 6 * u}" fill="none" stroke="#ec6624" stroke-width="${1.5 * u}"/>`;
    o += `<path d="M${cx} ${b.y - 3 * u} V${b.y - 26 * u}" stroke="#ec6624" stroke-width="${1.5 * u}"/>`;
    o += `<circle data-h="rot" cx="${cx}" cy="${b.y - 30 * u}" r="${h * .7}" fill="#fff" stroke="#ec6624" stroke-width="${2 * u}"/>`;
    o += `<rect data-h="scale" x="${b.x + b.w + 3 * u - h / 2}" y="${b.y + b.h + 3 * u - h / 2}" width="${h}" height="${h}" fill="#fff" stroke="#ec6624" stroke-width="${2 * u}"/>`;
    const L = sel.length === 1 && line(sel[0]);
    if (L) for (const [k, p] of [['p1', L.a], ['p2', L.b]])
      o += `<circle data-h="${k}" cx="${p.x}" cy="${p.y}" r="${h * .8}" fill="#ec6624" stroke="#fff" stroke-width="${2 * u}"/>`;
  }
  ov.innerHTML = o;
  info();
}
$('#safe').addEventListener('change', draw);
new ResizeObserver(() => draw()).observe(stage);

const LINE = /^\s*M\s*([-\d.e]+)[ ,]+([-\d.e]+)\s*L\s*([-\d.e]+)[ ,]+([-\d.e]+)\s*$/;
function line(el) {   // a straight line or arrow (lib.arrow): its two ends in drawing coordinates
  if (el.tagName !== 'path') return null;
  const m = LINE.exec(el.getAttribute('d') || '');
  if (!m) return null;
  const M = toRoot(el);
  const a = new DOMPoint(+m[1], +m[2]).matrixTransform(M), b = new DOMPoint(+m[3], +m[4]).matrixTransform(M);
  return { a, b, m };
}

function info() {
  const i = $('#info');
  if (!root || !sel.length) { i.textContent = root ? `${items().length} shapes` : ''; return; }
  const b = selBox();
  let t = sel.length === 1 ? `${sel[0].tagName}${sel[0].parentNode !== root ? ' (inside a shape)' : ''}` : `${sel.length} shapes`;
  if (b) t += ` · ${Math.round(b.w)} × ${Math.round(b.h)} at ${Math.round(b.x)}, ${Math.round(b.y)}`;
  i.textContent = t;
  if (stretched().length) { const w = document.createElement('span'); w.className = 'warn'; w.textContent = ' · stretched sticky: keep 100:84 or square'; i.appendChild(w); }
  markInk();
}
function stretched() {   // stickies whose shape is not 100:84 or square
  const out = [];
  for (const el of sel) for (const u of [el, ...el.querySelectorAll('use')]) {
    if (u.tagName !== 'use' || !/sticky-note/.test(u.getAttribute('href') || '')) continue;
    const m = toRoot(u), w = +u.getAttribute('width') * Math.hypot(m.a, m.b), h = +u.getAttribute('height') * Math.hypot(m.c, m.d);
    const q = h / w;
    if (Math.abs(q - .84) > .015 && Math.abs(q - 1) > .015) out.push(u);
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
  if (!it) { lastPt = pt(e); if (!e.shiftKey) sel = []; draw(); return band(e); }
  if (e.shiftKey) { sel = sel.includes(it) ? sel.filter(s => s !== it) : [...sel, it]; return draw(); }
  if (!sel.includes(it)) sel = [it];
  draw();
  move(e);
});

function move(e) {
  const p0 = pt(e), orig = sel.map(el => el.getAttribute('transform')), s = snapshot();
  let moved = false;
  drag(e, (p, ev) => {
    let dx = p.x - p0.x, dy = p.y - p0.y;
    if (!moved && Math.hypot(dx, dy) < 2 / root.getScreenCTM().a) return;
    if (ev.shiftKey) { if (Math.abs(dx) > Math.abs(dy)) dy = 0; else dx = 0; }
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
    const d0 = Math.hypot(p0.x - c.x, p0.y - c.y);
    drag(e, p => {
      const f = Math.max(.05, Math.round(Math.hypot(p.x - c.x, p.y - c.y) / d0 * 100) / 100);
      sel.forEach((el, i) => setT(el, around(el, c, f, 0, 0, f), orig[i]));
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
  } else {   // an end of a line
    const el = sel[0], L = line(el), d0 = el.getAttribute('d');
    drag(e, (p, ev) => {
      const other = k === 'p1' ? L.b : L.a;
      if (ev.shiftKey) {
        const a = Math.round(Math.atan2(p.y - other.y, p.x - other.x) / (Math.PI / 12)) * (Math.PI / 12), r = Math.hypot(p.x - other.x, p.y - other.y);
        p = { x: other.x + r * Math.cos(a), y: other.y + r * Math.sin(a) };
      }
      const q = new DOMPoint(p.x, p.y).matrixTransform(toRoot(el).inverse());
      const m = LINE.exec(d0);
      const pts = k === 'p1' ? [q.x, q.y, +m[3], +m[4]] : [+m[1], +m[2], q.x, q.y];
      el.setAttribute('d', `M${r2(pts[0])} ${r2(pts[1])} L${r2(pts[2])} ${r2(pts[3])}`);
      done = true; draw();
    }, () => { if (done) { commit(s); draw(); } });
    return;
  }
  function end() { if (done) { sel.forEach(tidy); commit(s); draw(); } status('Ready.'); }
}

// ---------- commands ----------
function nudge(dx, dy) { change(() => { if (!sel.length) return false; sel.forEach(el => { const v = vecLocal(el, dx, dy); setT(el, `translate(${r2(v.x)} ${r2(v.y)})`, el.getAttribute('transform')); tidy(el); }); }); }
function turn(a) { change(() => { const b = selBox(); if (!b) return false; const c = { x: b.x + b.w / 2, y: b.y + b.h / 2 }; sel.forEach(el => { setT(el, rotate(el, c, a), el.getAttribute('transform')); tidy(el); }); }); }
function scale(f) { change(() => { const b = selBox(); if (!b) return false; const c = { x: b.x + b.w / 2, y: b.y + b.h / 2 }; sel.forEach(el => { setT(el, around(el, c, f, 0, 0, f), el.getAttribute('transform')); tidy(el); }); }); }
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
      const h = u.getAttribute('href') || '', m = /sticky-note(-two|-four)?\.svg#sticky-note(-two|-four)?/.exec(h);
      if (!m) continue;
      const v = ['sticky-note-two', 'sticky-note', 'sticky-note-four'][Math.floor(Math.random() * 3)];
      u.setAttribute('href', h.replace(m[0], `${v}.svg#${v}`));
      const M = toRoot(u), now = Math.atan2(M.b, M.a) * 180 / Math.PI, want = Math.round((Math.random() * 8 - 4) * 10) / 10;
      const b = box(u), c = { x: b.x + b.w / 2, y: b.y + b.h / 2 };
      setT(el, rotate(el, c, want - now), el.getAttribute('transform')); tidy(el);
      n++;
    }
    if (!n) { status('Select one or more stickies to re-roll.', true); return false; }
  }),
  save,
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
  if (lastPt) return lastPt;
  const vb = root.viewBox.baseVal;
  return { x: vb.x + vb.width / 2, y: vb.y + vb.height / 2 };
}
async function add(q) {
  if (!root) return status('Open a drawing first.', true);
  const p = spot();
  const j = await getJSON('/api/snippet?' + new URLSearchParams({ x: r2(p.x), y: r2(p.y), c: ink, ...q }));
  if (!j.svg) return status(j.error || 'Could not add that.', true);
  change(() => {
    const els = frag(j.svg);
    let el = els[0];
    if (els.length > 1) { el = document.createElementNS(NS, 'g'); els.forEach(e => el.appendChild(e)); }
    root.appendChild(el);
    sel = [el];
  });
  status('Added. Drag it into place.');
}
const ADD = {
  sticky: () => ({ kind: 'sticky', w: size().note }),
  'sticky-sq': () => ({ kind: 'sticky', w: size().note, square: 1 }),
  arrow: () => ({ kind: 'arrow', w: size().note * .8, lw: size().arrow, c: ink === '#154273' ? '#ec6624' : ink }),
  card: () => ({ kind: 'card', w: size().note * 1.6, h: size().note * 1.1, c: '#ffffff' }),
  person: () => ({ kind: 'person', w: size().icon }),
  pencil: () => ({ kind: 'pencil', w: kind() === 'st' ? 100 : 200 }),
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
  const k = e.key, ctrl = e.ctrlKey || e.metaKey, big = e.shiftKey ? 10 : 1;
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
  if (k.toLowerCase() === 'r') return run(commands.reroll);
});

init();
