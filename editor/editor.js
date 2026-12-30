// The OPL drawing editor: edits an SVG of drawing-tools/svg/ in the page, and saves it through serve.py.
'use strict';
const NS = 'http://www.w3.org/2000/svg';
const $ = s => document.querySelector(s);
const stage = $('#stage'), canvas = $('#canvas'), wrap = $('#canvaswrap'), ov = $('#overlay');
const r2 = v => Math.round(v * 100) / 100;
const r3 = v => Math.round(v * 1000) / 1000;

let cfg, names = [], icons = [], parts = [], partInfo = null, stamp = Date.now();
let name = null, isNew = false, root = null, sel = [], hist = [], fut = [], dirty = false, saved = '';
let ink = '#154273', lastPt = null, listKind = '', zoom = 1, tab = 'shape';
let clip = null;
try { clip = JSON.parse(sessionStorage.getItem('opl-clip') || 'null'); } catch (e) { clip = null; }

// ---------- status ----------
function status(msg, err = false) { const s = $('#status'); s.textContent = msg; s.className = err ? 'err' : ''; }
function setDirty(d) {
  if (d === false) saved = root ? snapshot() : '';
  dirty = isNew || (!!root && snapshot() !== saved);
  $('#title').textContent = name ? `${KIND_SHORT[kind()] || ''}: ${pretty(name)}` : 'OPL drawing editor';
  $('#title').title = !name ? '' : partInfo ? `svg/${name}.svg, used by ${usedBy(partInfo.users)}` : `svg/${name}.svg → static/images/${name.slice(3)}.webp`;
  $('#dirtybadge').hidden = !dirty;
  syncChrome();
}
const usedBy = us => us.length ? `${us.length} drawing${us.length > 1 ? 's' : ''}: ${us.join(', ')}` : 'no drawing yet';
window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });

// ---------- theme ----------
// The editor chrome is light or dark. The drawing keeps its own colours.
function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  const dark = theme === 'dark', b = $('#themebtn');
  b.title = dark ? 'Light theme' : 'Dark theme';
  b.setAttribute('aria-label', b.title);
  b.querySelector('use').setAttribute('href', dark ? '/vendor/mdi-svg/svg/weather-sunny.svg#mdi-weather-sunny' : '/vendor/mdi-svg/svg/weather-night.svg#mdi-weather-night');
}
applyTheme(document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light');
$('#themebtn').addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('theme', next); } catch (e) { /* private mode */ }
  applyTheme(next);
});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
  let saved = '';
  try { saved = localStorage.getItem('theme') || ''; } catch (err) { saved = ''; }
  if (saved !== 'dark' && saved !== 'light') applyTheme(e.matches ? 'dark' : 'light');
});

// ---------- loading ----------
// Links in a drawing are relative to svg/ (icons/…, parts/…, raster/…, ../vendor/mdi-svg/…): in the editor they
// point at /svg/ or /vendor/. A link to a part carries ?v=…, changed when a part is saved, so that the browser
// fetches the part again.
const toEditor = s => s.replace(/href="\.\.\/vendor\//g, 'href="/vendor/').replace(/href="(?!#|\/|[a-z]+:)/g, 'href="/svg/').replace(/(href="\/svg\/parts\/[\w.-]+\.svg)#/g, `$1?v=${stamp}#`);
const toFile = s => s.replace(/(href="\/svg\/[\w.\/-]+\.svg)\?v=\d+#/g, '$1#').replace(/href="\/svg\//g, 'href="').replace(/href="\/vendor\//g, 'href="../vendor/');
const kind = () => (name || '').startsWith('parts/') ? 'part' : (name || '').slice(0, 2);
const isPart = u => u && u.tagName === 'use' && /\/parts\//.test(u.getAttribute('href') || '');
const partFile = u => ((u.getAttribute('href') || '').match(/\/parts\/([\w-]+)\.svg/) || [, ''])[1];
const size = () => cfg.sizes[kind()] || cfg.sizes.pn;

async function getJSON(u) { const r = await fetch(u); return r.json(); }

async function init() {
  cfg = await getJSON('/api/config');
  buildPalette();
  await refreshList();
  icons = await getJSON('/api/icons');
  buildIcons();
  buildParts();
  const h = decodeURIComponent(location.hash.slice(1));
  if (h) openDrawing(h);
}

async function refreshList() {
  names = await getJSON('/api/drawings');
  parts = await getJSON('/api/parts');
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
const KIND_SHORT = { hd: 'Header', pn: 'Panel', st: 'Stage', ex: 'Example', ic: 'Icon', part: 'Part' };
const pretty = n => (n || '').replace(/^parts\//, '').replace(/^(hd|pn|st|ex|ic)_/, '').replace(/-/g, ' ');
const thumbSrc = n => n.startsWith('parts/') ? `/preview/parts/${n.slice(6)}.svg` : `/preview/${n}.svg`;
const matches = (n, f) => !f || n.toLowerCase().includes(f) || pretty(n).toLowerCase().includes(f);

let openKinds = new Set();   // the groups the user opened; All with no search starts collapsed
const thumbWatch = new IntersectionObserver(entries => {
  for (const e of entries) if (e.isIntersecting) {
    const img = e.target; img.src = img.dataset.src; thumbWatch.unobserve(img);
  }
}, { root: $('#library'), rootMargin: '80px' });
function drawingBtn(n, pt) {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'drawing';
  b.dataset.name = n;
  b.title = pt ? `svg/${n}.svg, used by ${usedBy(parts.find(p => 'parts/' + p.name === n).users)}` : `svg/${n}.svg → static/images/${n.slice(3)}.webp`;
  b.classList.toggle('on', n === name);
  const img = document.createElement('img');
  img.alt = ''; img.dataset.src = thumbSrc(n); thumbWatch.observe(img);
  const meta = document.createElement('span');
  meta.className = 'meta';
  meta.innerHTML = `<span class="pretty"></span><span class="file"></span>`;
  meta.querySelector('.pretty').textContent = pretty(n);
  meta.querySelector('.file').textContent = n;
  b.append(img, meta);
  b.addEventListener('click', () => openDrawing(n));
  return b;
}
function recentNames() {
  let recent = [];
  try { recent = JSON.parse(localStorage.getItem('recent') || '[]'); } catch (e) { recent = []; }
  return recent.filter(n => n.startsWith('parts/') ? parts.some(p => 'parts/' + p.name === n) : names.includes(n));
}
function remember(n) {
  let recent = [];
  try { recent = JSON.parse(localStorage.getItem('recent') || '[]'); } catch (e) { recent = []; }
  localStorage.setItem('recent', JSON.stringify([n, ...recent.filter(x => x !== n)].slice(0, 12)));
}
function fillList() {
  const f = $('#find').value.trim().toLowerCase();
  const l = $('#list');
  l.innerHTML = '';
  l.classList.toggle('recent', listKind === 'recent');
  document.querySelectorAll('#kinds button').forEach(b => b.classList.toggle('on', b.dataset.kind === listKind));
  if (listKind === 'recent') {
    const ns = recentNames().filter(n => matches(n, f));
    const ul = document.createElement('div');
    ul.className = 'names';
    for (const n of ns) ul.appendChild(drawingBtn(n, n.startsWith('parts/')));
    if (ns.length) l.appendChild(ul);
    else l.textContent = f ? 'No drawing matches.' : 'No drawing opened yet.';
    const on = l.querySelector('.drawing.on');
    if (on) on.scrollIntoView({ block: 'nearest' });
    return;
  }
  const groups = { ...KINDS, 'parts/': 'Parts: our own compositions that drawings share' };
  const flat = !!(f || listKind);
  for (const [k, label] of Object.entries(groups)) {
    if (listKind && listKind !== k) continue;
    const pt = k === 'parts/';
    const ns = pt ? parts.map(p => 'parts/' + p.name).filter(n => matches(n, f)) : names.filter(n => n.startsWith(k + '_') && matches(n, f));
    if (!ns.length) continue;
    const ul = document.createElement('div');
    ul.className = 'names';
    for (const n of ns) ul.appendChild(drawingBtn(n, pt));
    if (flat) { l.appendChild(ul); continue; }
    const d = document.createElement('details');
    d.dataset.k = k;
    d.open = openKinds.has(k);
    d.innerHTML = `<summary><span>${pt ? 'Parts' : KIND_SHORT[k.slice(0, 2)] || k}</span> <span class="n">${ns.length}</span></summary>`;
    d.addEventListener('toggle', () => { if (d.open) openKinds.add(k); else openKinds.delete(k); });
    d.appendChild(ul);
    l.appendChild(d);
  }
  if (!l.children.length) l.textContent = 'No drawing matches.';
  const on = l.querySelector('.drawing.on');
  if (on) {
    const d = on.closest('details');
    if (d && !d.open) { d.open = true; openKinds.add(d.dataset.k); }
    on.scrollIntoView({ block: 'nearest' });
  }
}
function collapseAll() { if (listKind === '' && !$('#find').value.trim()) openKinds.clear(); }
$('#find').addEventListener('input', () => { collapseAll(); fillList(); });
$('#find').addEventListener('keydown', e => { const b = $('#list .drawing'); if (e.key === 'Enter' && b) openDrawing(b.dataset.name); });
$('#find').addEventListener('search', () => { collapseAll(); fillList(); });
document.querySelectorAll('#kinds button').forEach(b => b.addEventListener('click', () => { listKind = b.dataset.kind; collapseAll(); fillList(); }));

async function openDrawing(n) {
  if (dirty && !confirm('Discard the changes to ' + name + '?')) return;
  if (n.startsWith('parts/')) return openPart(n.slice(6));
  const r = await fetch('/svg/' + encodeURIComponent(n) + '.svg');
  if (!r.ok) return status('No drawing svg/' + n + '.svg', true);
  name = n; isNew = false; partInfo = null; location.hash = n;
  load(await r.text());
  remember(n);
  fillList();
  status('Opened svg/' + n + '.svg');
}

// ---------- parts ----------
// A part file holds one <symbol>. To edit it, its shapes are taken out of the symbol and shown as a drawing in the
// symbol's viewBox; saving puts them back. Its icons are drawn in the house blue, where they take currentColor.
function showPart(p, svg, users, fresh) {   // unwrap the one symbol, so the part edits as a drawing
  const doc = new DOMParser().parseFromString(svg, 'image/svg+xml');
  const syms = doc.querySelectorAll('symbol'), other = [...doc.documentElement.children].filter(e => !['defs', 'symbol'].includes(e.tagName));
  if (syms.length !== 1 || other.length) return status(`svg/parts/${p}.svg holds ${syms.length} symbols and ${other.length} other shapes: edit it by hand.`, true);
  const sym = syms[0];
  partInfo = { attrs: [...sym.attributes].map(a => [a.name, a.value]), users, color: doc.documentElement.getAttribute('color'), vb: doc.documentElement.getAttribute('viewBox') };
  doc.documentElement.setAttribute('viewBox', sym.getAttribute('viewBox') || doc.documentElement.getAttribute('viewBox'));
  if (!partInfo.color) doc.documentElement.setAttribute('color', '#154273');
  while (sym.firstChild) sym.parentNode.insertBefore(sym.firstChild, sym);
  sym.remove();
  name = 'parts/' + p; isNew = !!fresh; location.hash = name;
  load(new XMLSerializer().serializeToString(doc));
  remember(name);
  fillList();
  status(fresh ? `New part parts/${p}: save it to create svg/parts/${p}.svg` : `Opened the part svg/parts/${p}.svg, used by ${usedBy(users)}. Saving renders them again.`);
}
async function openPart(p) {
  const r = await fetch('/api/part?name=' + encodeURIComponent(p));
  if (!r.ok) return status('No part svg/parts/' + p + '.svg', true);
  const j = await r.json();
  showPart(p, j.svg, j.users, false);
}
function partText() {   // the open part as its file: its shapes back in the symbol
  const c = root.cloneNode(true), sym = document.createElementNS(NS, 'symbol');
  for (const [a, v] of partInfo.attrs) sym.setAttribute(a, v);
  for (const n of [...c.childNodes]) if (n.nodeType === 1 && n.tagName !== 'defs') sym.appendChild(n);
  const after = [...c.children].filter(n => n.tagName === 'defs').at(-1);
  if (after) after.after(sym); else c.appendChild(sym);
  if (partInfo.vb) c.setAttribute('viewBox', partInfo.vb);
  if (!partInfo.color) c.removeAttribute('color');
  return new XMLSerializer().serializeToString(c).replace(/<\/symbol><\/svg>$/, '</symbol>\n</svg>\n');
}
function openSelPart() {
  const u = sel.length === 1 && target(sel[0]);
  if (!isPart(u)) return status('Select a part first.', true);
  openDrawing('parts/' + partFile(u));
}

function load(text) {
  const doc = new DOMParser().parseFromString(toEditor(text), 'image/svg+xml');
  if (doc.querySelector('parsererror')) return status('Not valid SVG', true);
  if (root) root.remove();
  root = document.importNode(doc.documentElement, true);
  canvas.insertBefore(root, ov);
  $('#empty').hidden = true;
  $('#zoombar').hidden = false;
  zoom = 1; applyZoom();
  showTab(tab);
  ensureDefs();
  const g = groupDiscs();
  sel = []; hist = []; fut = []; lastPt = null;
  if (g) setTimeout(() => status(`Grouped ${g} icon${g > 1 ? 's' : ''} with ${g > 1 ? 'their' : 'its'} white disc.`), 0);
  setDirty(false);
  $('#zones').hidden = kind() !== 'hd';
  $('#partnote').hidden = kind() !== 'part';
  if (partInfo) $('#partnote').textContent = `Part: ${name.slice(6)}. Used by ${usedBy(partInfo.users)}. Saving changes it in all of them.`;
  draw();
}

// An icon on a disc is a circle followed by the icon, centred on it: the shadowed white disc of lib.icon_disc and
// disc_badge, or the light circle of an element icon (ic_). Put each such pair in one group, so that they move, scale
// and colour together, and the icon's size can be set with the disc following it (discProps).
function groupDiscs() {
  let n = 0;
  const white = c => ['#fff', '#ffffff', 'white'].includes((c || '').toLowerCase());
  const discs = [...root.querySelectorAll('g[filter="url(#sh)"]')].filter(d => d.children.length === 1 && d.children[0].tagName === 'circle' && white(d.children[0].getAttribute('fill')))
    .concat([...root.querySelectorAll('circle')].filter(c => !c.closest('g[filter]')));
  for (const d of discs) {
    const c = d.tagName === 'circle' ? d : d.children[0];
    if (d.getAttribute('transform') || (d !== c && c.getAttribute('transform'))) continue;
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
// The disc and icon of a selected icon on a disc: a group of a circle (in a shadow group or not) and a use.
function discParts(g) {
  if (!g || g.tagName !== 'g' || g.children.length !== 2 || g.getAttribute('data-gauge')) return null;
  const [d, u] = g.children, c = d.tagName === 'circle' ? d : d.tagName === 'g' && d.children.length === 1 && d.children[0].tagName === 'circle' ? d.children[0] : null;
  if (!c || u.tagName !== 'use' || c.getAttribute('transform') || u.getAttribute('transform') || (d !== c && d.getAttribute('transform'))) return null;
  return { c, u };
}
const discOf = () => sel.length === 1 ? discParts(sel[0]) || discParts(target(sel[0])) : null;   // also in a turned group
// The one icon, sticky or part of the selection (a use, also in a turned or shadowed group), for the Size field.
function iconOf() {
  if (sel.length !== 1) return null;
  const t = target(sel[0]);
  return t && t.tagName === 'use' && +t.getAttribute('width') > 0 && +t.getAttribute('height') > 0 ? t : null;
}
function discProps() {
  const D = discOf(), u = D ? D.u : iconOf();
  $('#discbox').hidden = !u;
  if (!u) return;
  if (document.activeElement !== $('#discedit')) $('#discedit').value = r2(+u.getAttribute('width'));
  $('#discrow').hidden = !D;
  const plain = !D && sel.length === 1 && describe(sel[0], false) === 'Icon';
  $('#disctoggle').hidden = !(D || plain);
  $('#ondiscsel').checked = !!D;
  if (D) $('#discr').textContent = r2(+D.c.getAttribute('r'));
}
// On a disc or off it: the white disc with a shadow of lib.icon_disc (radius DISC_R for an icon DISC_W wide) put behind
// the icon, both in one group, or the disc taken away with the group, leaving the icon where it was.
// The icon's own transform moves onto that group, so a moved, turned or scaled icon keeps the disc on its centre.
const DISC_RATIO = 52 / 76;
$('#ondiscsel').addEventListener('change', e => {
  const on = e.target.checked;
  change(() => {
    const D = discOf();
    if (!on) {
      if (!D) return false;
      const g = D.u.parentNode;
      const tr = [g.getAttribute('transform'), D.u.getAttribute('transform')].filter(Boolean).join(' ');
      if (tr) D.u.setAttribute('transform', tr);
      g.parentNode.insertBefore(D.u, g); g.remove();
      tidy(D.u);
      sel = [D.u.parentNode === root ? D.u : topOf(D.u)];
      return;
    }
    const u = iconOf();
    if (D || !u || describe(sel[0], false) !== 'Icon') return false;
    const w = +u.getAttribute('width'), h = +u.getAttribute('height');
    const cx = +u.getAttribute('x') + w / 2, cy = +u.getAttribute('y') + h / 2;
    const g = document.createElementNS(NS, 'g'), sh = document.createElementNS(NS, 'g'), c = document.createElementNS(NS, 'circle');
    sh.setAttribute('filter', 'url(#sh)');
    c.setAttribute('cx', r2(cx)); c.setAttribute('cy', r2(cy)); c.setAttribute('r', r2(Math.max(w, h) * DISC_RATIO)); c.setAttribute('fill', '#fff');
    sh.appendChild(c);
    u.parentNode.insertBefore(g, u); g.append(sh, u);
    const tr = u.getAttribute('transform');
    if (tr) { g.setAttribute('transform', tr); u.removeAttribute('transform'); }
    if (sel[0] === u) sel = [g];
    ensureDefs();
  });
  status(on ? 'The icon is on a disc.' : 'The disc is taken away.');
});
$('#discedit').addEventListener('change', () => {
  const D = discOf(), u = D ? D.u : iconOf(), i = $('#discedit'), w = +i.value;
  if (!u) return;
  if (!isNum(i.value.trim(), i)) { status(`Size: ${numHint(i)}, please.`, true); i.value = r2(+u.getAttribute('width')); return; }
  change(() => {
    const w0 = +u.getAttribute('width'), h0 = +u.getAttribute('height'), f = w / w0;
    if (f === 1) return false;
    // around the disc's centre, or the icon's own; the numbers change, not a transform, so a shadow keeps its size
    const cx = D ? +D.c.getAttribute('cx') : +u.getAttribute('x') + w0 / 2, cy = D ? +D.c.getAttribute('cy') : +u.getAttribute('y') + h0 / 2;
    const ix = +u.getAttribute('x') + w0 / 2 - cx, iy = +u.getAttribute('y') + h0 / 2 - cy;   // the icon's offset from that centre
    u.setAttribute('width', r2(w)); u.setAttribute('height', r2(h0 * f));
    u.setAttribute('x', r2(cx + ix * f - w / 2)); u.setAttribute('y', r2(cy + iy * f - h0 * f / 2));
    if (D) D.c.setAttribute('r', r2(+D.c.getAttribute('r') * f));
  });
  status(D ? `Icon ${r2(w)} wide, on a disc of radius ${r2(+D.c.getAttribute('r'))}.` : `${describe(sel[0], false)} ${r2(w)} wide.`);
});

function ensureDefs() {   // the shadow and arrow head of lib.svg, for shapes added to an older drawing
  let d = root.querySelector('defs');
  if (!d) { d = document.createElementNS(NS, 'defs'); root.prepend(d); }
  const tmp = new DOMParser().parseFromString(`<svg xmlns="${NS}">${cfg.defs}</svg>`, 'image/svg+xml');
  for (const n of tmp.documentElement.children) if (!root.querySelector('#' + n.id)) d.appendChild(document.importNode(n, true));
}

const NEW_HINT = {
  hd: 'a header named <b>my-practice-flow</b> becomes <b>hd_my-practice-flow</b>',
  pn: 'a panel named <b>my-practice-flow</b> becomes <b>pn_my-practice-flow</b>',
  st: 'a stage named <b>my-practice-flow</b> becomes <b>st_my-practice-flow</b>',
  ex: 'an example named <b>my-practice-flow</b> becomes <b>ex_my-practice-flow</b>',
  ic: 'an icon named <b>my-practice-flow</b> becomes <b>ic_my-practice-flow</b>',
};
function syncNewKind() {
  const k = $('#newkind').value, part = k === 'part';
  $('#newboardrow').hidden = k !== 'hd';
  $('#newnamelabel').textContent = part ? 'Part name' : 'Image name';
  $('#newname').title = part ? 'The file and the symbol: drawings link to that name' : 'Without the prefix: the editor adds it';
  $('#newname').placeholder = part ? 'e.g. idea-pile' : 'e.g. my-practice-flow';
  $('#newhint').innerHTML = part
    ? 'The name is the file and the symbol, so <b>idea-pile</b> becomes <b>svg/parts/idea-pile.svg</b>, and a drawing links to <b>#idea-pile</b>.'
    : 'The editor adds the prefix, so ' + (NEW_HINT[k] || NEW_HINT.pn) + '.';
}
$('#newkind').addEventListener('change', syncNewKind);
syncNewKind();
function openNew() {
  const k = listKind === 'parts/' ? 'part' : listKind;
  if (k in NEW_HINT || k === 'part') $('#newkind').value = k;
  syncNewKind();
  $('#newdlg').showModal();
  $('#newname').focus();
}
$('#newbtn').addEventListener('click', openNew);
$('#welcomenew').addEventListener('click', openNew);
$('#welcomefind').addEventListener('click', () => { $('#find').focus(); $('#find').select(); });
$('#newcancel').addEventListener('click', () => $('#newdlg').close());
$('#newgo').addEventListener('click', async () => {
  const k = $('#newkind').value, part = k === 'part';
  const base = $('#newname').value.trim().toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-|-$/g, '');
  if (!base) return status(part ? 'Give the new part a name.' : 'Give the new drawing an image name.', true);
  const n = part ? 'parts/' + base : k + '_' + base;
  if (part ? parts.some(p => p.name === base) : names.includes(n)) return status(n + ' exists already: open it from the list.', true);
  if (dirty && !confirm('Discard the changes to ' + name + '?')) return;
  const j = await getJSON('/api/blank?kind=' + encodeURIComponent(k) + (k === 'hd' ? '&board=' + encodeURIComponent($('#newboard').value) : '') + (part ? '&name=' + encodeURIComponent(base) : ''));
  if (!j.svg) return status(j.error || 'Could not start that drawing.', true);
  $('#newdlg').close();
  if (part) return showPart(base, j.svg, [], true);
  name = n; isNew = true; partInfo = null; location.hash = n;
  load(j.svg); setDirty(true);
  remember(n);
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
  return (+el.getAttribute('x') || 0) === vb.x && (+el.getAttribute('y') || 0) === vb.y && +el.getAttribute('width') === vb.width && +el.getAttribute('height') === vb.height;
}
// ---------- background ----------
// The background is a rect over the whole viewBox, straight after the defs. It can't be clicked, so that it never
// gets in the way of the shapes on it. Properties sets it when nothing is selected: transparent (no rect), or a
// colour from the palette, the one palette of the editor. A drawing keeps our gradient (url(#bg), as lib.svg) until
// another colour is picked; no swatch is ringed for it.
const PALETTE_HINT = 'Click a colour to use it for new shapes and to recolour the selection.';
const bgRect = () => [...root.children].find(isBg);
const bgFill = () => { const r = bgRect(); return r ? norm(r.getAttribute('fill')) : null; };
let bgPicking = false;   // Colour chosen on a transparent drawing: the palette sets the background once a colour is picked
// With nothing selected and Background on Colour, the palette (the only one) sets the background.
const bgByPalette = () => !!root && !sel.length && (!!bgFill() || bgPicking);
function setBg(fill) {   // null: transparent
  bgPicking = false;
  change(() => {
    let r = bgRect();
    if (!fill) { if (!r) { bgProps(); return false; } r.remove(); return; }
    if (!r) {
      const vb = root.viewBox.baseVal;
      r = document.createElementNS(NS, 'rect');
      if (vb.x) r.setAttribute('x', vb.x);
      if (vb.y) r.setAttribute('y', vb.y);
      r.setAttribute('width', vb.width); r.setAttribute('height', vb.height);
      const defs = [...root.children].filter(n => n.tagName === 'defs').at(-1);
      root.insertBefore(r, defs ? defs.nextSibling : root.firstChild);
    } else if (norm(r.getAttribute('fill')) === norm(fill)) return false;
    r.setAttribute('fill', fill);
  });
}
function bgProps() {
  const show = !!root && !sel.length;
  $('#bgbox').hidden = !show;
  if (!show) { bgPicking = false; $('#palettehint').textContent = PALETTE_HINT; return; }
  const f = bgFill(), colour = !!f || bgPicking;
  $('#bgbox [data-bg="none"]').classList.toggle('on', !colour);
  $('#bgbox [data-bg="colour"]').classList.toggle('on', colour);
  $('#palettehint').textContent = colour ? 'Click a colour to set the background of the drawing.' : PALETTE_HINT;
  markInk();
}
$('#bgbox [data-bg="none"]').addEventListener('click', () => setBg(null));
$('#bgbox [data-bg="colour"]').addEventListener('click', () => { if (!bgFill()) { bgPicking = true; bgProps(); } });
const items = () => [...root.children].filter(e => e.tagName !== 'defs' && !isBg(e));
function topOf(t) { while (t && t.parentNode !== root) t = t.parentNode; return t; }
function pick(t, deep) {
  if (!root || !root.contains(t) || t === root) return null;
  let it = deep ? t : topOf(t);
  if (it && it.tagName === 'tspan') it = it.closest('text');   // a line of a text: the whole text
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
function commit(snap) { hist.push(snap); if (hist.length > 200) hist.shift(); fut = []; setDirty(true); status('Ready.'); }
function change(fn) { if (!root) return; const s = snapshot(); if (fn() !== false) { commit(s); draw(); } }
function restore(from, to) {
  if (!from.length) return;
  to.push(snapshot()); root.innerHTML = from.pop(); sel = []; setDirty(true); draw(); status(dirty ? 'Ready.' : 'Back to the last saved drawing.');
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
  for (const el of sel) {
    const b = box(el);
    if (!b) continue;
    if (isPart(target(el)))   // a part: a lilac frame with a tab, as it is one shape here, changed only in the part itself
      o += `<rect x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" fill="#7c5cc4" fill-opacity=".06" stroke="#7c5cc4" stroke-width="${2 * u}" stroke-dasharray="${10 * u} ${5 * u}"/>`
         + `<rect x="${b.x}" y="${b.y - 18 * u}" width="${46 * u}" height="${16 * u}" rx="${3 * u}" fill="#7c5cc4"/>`
         + `<path d="M${b.x + 8 * u} ${b.y - 10 * u}h${30 * u}M${b.x + 8 * u} ${b.y - 6 * u}h${20 * u}" stroke="#fff" stroke-width="${2 * u}"/>`;
    else o += `<rect x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" fill="none" stroke="#154273" stroke-width="${u}" stroke-dasharray="${4 * u} ${3 * u}"/>`;
  }
  const b = selBox();
  if (b) {
    const h = 9 * u, cx = b.x + b.w / 2;
    o += `<rect x="${b.x - 3 * u}" y="${b.y - 3 * u}" width="${b.w + 6 * u}" height="${b.h + 6 * u}" fill="none" stroke="#ec6624" stroke-width="${1.5 * u}"/>`;
    o += `<path d="M${cx} ${b.y - 3 * u} V${b.y - 26 * u}" stroke="#ec6624" stroke-width="${1.5 * u}"/>`;
    o += `<circle data-h="rot" cx="${cx}" cy="${b.y - 30 * u}" r="${h * .7}" fill="#fff" stroke="#ec6624" stroke-width="${2 * u}"/>`;
    o += `<rect data-h="scale" x="${b.x + b.w + 3 * u - h / 2}" y="${b.y + b.h + 3 * u - h / 2}" width="${h}" height="${h}" fill="#fff" stroke="#ec6624" stroke-width="${2 * u}"/>`;
    const L = sel.length === 1 && lineOf(target(sel[0]));
    if (!L) { lineEl = null; activeNode = null; activeSect = null; }
    if (L) {
      const { NP, SP, S } = L, f = p => `${p.x} ${p.y}`;
      if (target(sel[0]) !== lineEl) { lineEl = target(sel[0]); activeNode = null; activeSect = null; }
      if (activeNode != null && activeNode >= NP.length) activeNode = null;
      if (activeSect != null && activeSect >= S.length) activeSect = null;
      const sd = i => `M${f(NP[i])} ${S[i].type === 'C' ? `C${f(SP[i].a)} ${f(SP[i].b)}` : 'L'} ${f(NP[i + 1])}`;
      const sw = Math.max(14 * u, (+target(sel[0]).getAttribute('stroke-width') || 0) * Math.hypot(toRoot(target(sel[0])).a, toRoot(target(sel[0])).b));
      if (activeSect != null)   // the selected section
        o += `<path d="${sd(activeSect)}" fill="none" stroke="#2b8fd6" stroke-opacity=".45" stroke-width="${10 * u}" stroke-linecap="round" pointer-events="none"/>`;
      S.forEach((s, i) => { o += `<path data-h="s${i}" d="${sd(i)}" fill="none" stroke="#000" stroke-opacity="0" stroke-width="${sw}" pointer-events="stroke"/>`; });   // a section to click
      S.forEach((s, i) => {
        if (s.type !== 'C') return;
        o += `<path d="M${f(NP[i])} L${f(SP[i].a)} M${f(NP[i + 1])} L${f(SP[i].b)}" stroke="#154273" stroke-width="${1.5 * u}" stroke-dasharray="${4 * u} ${3 * u}" pointer-events="none"/>`;
        for (const ab of ['a', 'b']) o += `<circle data-h="c${i}${ab}" cx="${SP[i][ab].x}" cy="${SP[i][ab].y}" r="${4.5 * u}" fill="#fff" stroke="#154273" stroke-width="${2 * u}"/>`;
      });
      NP.forEach((p, i) => {   // the points: small squares, the active one larger with a blue rim
        const a = i === activeNode, w = (a ? 11 : 8) * u;
        o += `<rect data-h="n${i}" x="${p.x - w / 2}" y="${p.y - w / 2}" width="${w}" height="${w}" fill="#ec6624" stroke="${a ? '#2b8fd6' : '#fff'}" stroke-width="${(a ? 2.5 : 1.5) * u}"/>`;
      });
    }
  }
  ov.innerHTML = o;
  info();
  props();
  fillLayers();
  syncChrome();
}
$('#safe').addEventListener('change', draw);
$('#mid').checked = localStorage.getItem('mid') === '1';
$('#mid').addEventListener('change', () => { localStorage.setItem('mid', $('#mid').checked ? '1' : '0'); draw(); });
$('#wide').addEventListener('change', draw);
new ResizeObserver(() => draw()).observe(stage);

// A line is a path of one stroke: M, then sections L, H, V, C or Q (absolute or relative, no Z, arcs or second M):
// lib.arrow, lib.curve and the bumps of Continuous Integration. Its points N and, per section, a type: straight (L)
// or curved (C, with control points a and b; a Q is read as the same curve in C form). In its own numbers, and in the
// drawing's (NP, and SP for the control points). Editing writes it back absolute, as M … L … C ….
// A path of more than one section is a line only without a fill, so that drawn shapes stay shapes.
function parsePath(d) {
  const tok = (d || '').match(/[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?/g);
  if (!tok || !/^[Mm]$/.test(tok[0])) return null;
  const N = [], S = [];
  let i = 0, cmd = '', cur = { x: 0, y: 0 };
  const isN = () => i < tok.length && !/[A-Za-z]/.test(tok[i]);
  const num = () => { if (!isN()) throw 0; return +tok[i++]; };
  try {
    while (i < tok.length) {
      if (!isN()) { cmd = tok[i++]; if (!/^[MmLlHhVvCcQq]$/.test(cmd) || (/[Mm]/.test(cmd) && N.length)) return null; }
      const rel = cmd === cmd.toLowerCase(), C = cmd.toUpperCase(), o = cur;
      const P = () => { const x = num(), y = num(); return rel ? { x: o.x + x, y: o.y + y } : { x, y }; };
      if (C === 'M') { cur = P(); N.push(cur); cmd = rel ? 'l' : 'L'; continue; }   // numbers after M are an L
      if (C === 'L') { cur = P(); S.push({ type: 'L' }); }
      else if (C === 'H') { const v = num(); cur = { x: rel ? o.x + v : v, y: o.y }; S.push({ type: 'L' }); }
      else if (C === 'V') { const v = num(); cur = { x: o.x, y: rel ? o.y + v : v }; S.push({ type: 'L' }); }
      else if (C === 'C') { const a = P(), b = P(); cur = P(); S.push({ type: 'C', a, b }); }
      else { const q = P(), k = 2 / 3; cur = P();   // Q
        S.push({ type: 'C', a: { x: o.x + k * (q.x - o.x), y: o.y + k * (q.y - o.y) }, b: { x: cur.x + k * (q.x - cur.x), y: cur.y + k * (q.y - cur.y) } }); }
      N.push(cur);
    }
  } catch (_) { return null; }
  if (!S.length || N.some(p => !isFinite(p.x) || !isFinite(p.y))) return null;
  return { N, S };
}
function lineOf(el) {
  if (!el || el.tagName !== 'path') return null;
  const L = parsePath(el.getAttribute('d'));
  if (!L || (L.S.length > 1 && el.getAttribute('fill') !== 'none')) return null;
  const M = toRoot(el), tr = p => { const q = new DOMPoint(p.x, p.y).matrixTransform(M); return { x: q.x, y: q.y }; };
  return { ...L, NP: L.N.map(tr), SP: L.S.map(s => s.type === 'C' ? { a: tr(s.a), b: tr(s.b) } : null),
           type: L.S.every(s => s.type === 'L') ? 'L' : 'C' };
}
const seg = lineOf;
function writeLine(el, L) {
  const f = p => `${r2(p.x)} ${r2(p.y)}`;
  el.setAttribute('d', `M${f(L.N[0])}` + L.S.map((s, i) => s.type === 'C' ? ` C${f(s.a)} ${f(s.b)} ${f(L.N[i + 1])}` : ` L${f(L.N[i + 1])}`).join(''));
}
const lerp = (p, q, t) => ({ x: p.x + (q.x - p.x) * t, y: p.y + (q.y - p.y) * t });
const bez = (p, a, b, q, t) => lerp(lerp(lerp(p, a, t), lerp(a, b, t), t), lerp(lerp(a, b, t), lerp(b, q, t), t), t);
const atSect = (N, S, i, t) => S[i].type === 'C' ? bez(N[i], S[i].a, S[i].b, N[i + 1], t) : lerp(N[i], N[i + 1], t);   // S: S or SP
function moveNode(L, k, q) {   // a point to q, the control points beside it along with it
  const d = { x: q.x - L.N[k].x, y: q.y - L.N[k].y }, by = p => ({ x: p.x + d.x, y: p.y + d.y });
  if (k > 0 && L.S[k - 1].type === 'C') L.S[k - 1].b = by(L.S[k - 1].b);
  if (k < L.S.length && L.S[k].type === 'C') L.S[k].a = by(L.S[k].a);
  L.N[k] = q;
}
function splitSect(L, i, t) {   // a new point on section i, at t from its start; a curve stays the same curve
  const p = L.N[i], q = L.N[i + 1], s = L.S[i];
  if (s.type === 'L') { L.N.splice(i + 1, 0, lerp(p, q, t)); L.S.splice(i + 1, 0, { type: 'L' }); return; }
  const ab = lerp(p, s.a, t), bc = lerp(s.a, s.b, t), cd = lerp(s.b, q, t), abc = lerp(ab, bc, t), bcd = lerp(bc, cd, t);
  L.N.splice(i + 1, 0, lerp(abc, bcd, t));
  L.S.splice(i, 1, { type: 'C', a: ab, b: abc }, { type: 'C', a: bcd, b: cd });
}
function removeNode(L, k) {   // a point away; the sections beside it become one
  if (L.S.length < 2) return false;
  if (k === 0) { L.N.shift(); L.S.shift(); return true; }
  if (k === L.N.length - 1) { L.N.pop(); L.S.pop(); return true; }
  const s0 = L.S[k - 1], s1 = L.S[k];
  const m = s0.type === 'L' && s1.type === 'L' ? { type: 'L' }
    : { type: 'C', a: s0.a || lerp(L.N[k - 1], L.N[k], 2 / 3), b: s1.b || lerp(L.N[k + 1], L.N[k], 2 / 3) };
  L.S.splice(k - 1, 2, m); L.N.splice(k, 1);
  return true;
}
function setSectType(L, i, type) {   // straight, or curved: bent a little, so that the control points show
  const p = L.N[i], q = L.N[i + 1], dx = q.x - p.x, dy = q.y - p.y, k = .2;
  L.S[i] = type === 'L' ? { type: 'L' }
    : { type: 'C', a: { x: p.x + dx / 3 - dy * k, y: p.y + dy / 3 + dx * k }, b: { x: p.x + 2 * dx / 3 - dy * k, y: p.y + 2 * dy / 3 + dx * k } };
}
// The selected line's active point (clicked, or just added: Delete removes it) or active section (clicked: under
// Properties it gets a point in its middle, or is made curved or straight).
let lineEl = null, activeNode = null, activeSect = null;
function editLine(fn) {   // change the selected line: fn gets its numbers, false changes nothing
  return change(() => { const el = target(sel[0]), L = lineOf(el); if (!L || fn(L) === false) return false; writeLine(el, L); });
}
function delPoint() {
  editLine(L => {
    if (activeNode == null || activeNode >= L.N.length) return false;
    if (!removeNode(L, activeNode)) { status('A line keeps at least one section.', true); return false; }
    activeNode = null; activeSect = null; status('Point removed.');
  });
}

// ---------- arrow heads ----------
// Our head is the marker #ah of lib.AH. On a line's start it is turned round: orient="auto-start-reverse", which
// draws a marker-end as orient="auto" does.
const lineLike = t => t && (t.tagName === 'line' || t.tagName === 'polyline' || (t.tagName === 'path' && (t.getAttribute('fill') === 'none' || (lineOf(t) || {}).type === 'L')));
const headLines = () => sel.map(target).filter(lineLike);
function headProps() {
  const ls = headLines();
  $('#headbox').hidden = !ls.length;
  if (!ls.length) return;
  $('#headstart').checked = ls.every(t => t.getAttribute('marker-start'));
  $('#headend').checked = ls.every(t => t.getAttribute('marker-end'));
}
// The style of a line: continuous, dashed (dashes 2.5 and gaps 1.8 times the line width, as most of our dashed
// lines) or dotted (round dots 2.2 line widths apart, as lib.py's dotted lines: dash 1 and a round cap).
const dashOf = t => { const d = (t.getAttribute('stroke-dasharray') || '').trim().split(/[\s,]+/).map(Number).filter(isFinite);
  return !d.length || d.every(v => !v) ? 'solid' : d[0] <= 1 ? 'dotted' : 'dashed'; };
function dashLine(t, style) {
  const w = +t.getAttribute('stroke-width') || 1;
  if (style === 'solid') { t.removeAttribute('stroke-dasharray'); return; }
  if (style === 'dotted') { t.setAttribute('stroke-dasharray', `1 ${r2(w * 2.2)}`); t.setAttribute('stroke-linecap', 'round'); }
  else t.setAttribute('stroke-dasharray', `${r2(w * 2.5)} ${r2(w * 1.8)}`);
}
function dashProps() {
  const ls = headLines();
  $('#dashbox').hidden = !ls.length;
  if (!ls.length) return;
  const st = new Set(ls.map(dashOf));
  document.querySelectorAll('#dashbox [data-dash]').forEach(b => b.classList.toggle('on', st.size === 1 && st.has(b.dataset.dash)));
}
document.querySelectorAll('#dashbox [data-dash]').forEach(b => b.addEventListener('click', () => change(() => {
  const ls = headLines().filter(t => dashOf(t) !== b.dataset.dash);
  if (!ls.length) return false;
  ls.forEach(t => dashLine(t, b.dataset.dash));
  status(`${ls.length} line${ls.length > 1 ? 's' : ''} ${b.dataset.dash === 'solid' ? 'continuous' : b.dataset.dash}.`);
})));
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
  '#8aa0b8': 'soft grey', '#c7d3df': 'light grey', '#5d7a99': 'skin', '#8aa2bb': 'skin', '#3f5f80': 'skin', '#7d93ab': 'skin',
  '#3f9b3a': 'palm green', '#f59e0b': 'amber', '#e5484d': 'red', '#9b59b6': 'purple', '#9b2f12': 'dark rust' };
const colourName = c => c ? (COLOUR_NAMES[norm(c)] || norm(c)) : '';
const partName = u => ((u.getAttribute('href') || '').match(/#([\w-]+)/) || [, ''])[1].replace(/^mdi-/, '');
const iconPaint = u => u.getAttribute('color') || u.getAttribute('fill');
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
  const disc = discParts(el) || discParts(t);
  if (disc) return with_('Icon on a disc', partName(disc.u), colourName(iconPaint(disc.u)), `icon ${r2(+disc.u.getAttribute('width'))}, disc r ${r2(+disc.c.getAttribute('r'))}`);
  if (isPart(t)) {
    const p = parts.find(q => q.name === partFile(t));
    return with_('Part', partFile(t), p && `shared by ${p.users.length} drawing${p.users.length !== 1 ? 's' : ''}`, detail && 'open it to change it');
  }
  if (t.tagName === 'use') {
    const p = partName(t), m = p.match(/^timer-(\d+)$/);
    if (m) return with_('Timer', m[1] + ' minutes');
    return with_('Icon', p, colourName(iconPaint(t)));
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
    if (S) return with_(S.type === 'L' ? 'Line' : 'Curve (Bézier)', c, S.S.length > 1 && `${S.S.length} sections`);
    return with_('Path', c);
  }
  if (t.tagName === 'circle') return with_('Circle', colourName(t.getAttribute('fill')));
  if (t.tagName === 'ellipse') return with_('Ellipse', colourName(t.getAttribute('fill')));
  if (t.tagName === 'line') return with_('Line', colourName(t.getAttribute('stroke')));
  if (t.tagName === 'image') return with_('Picture', (t.getAttribute('href') || '').split('/').pop());
  if (t.tagName === 'text') return with_('Text', JSON.stringify(linesOf_(t).join(' ').slice(0, 30)));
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
  if (!wrap.contains(e.target)) return;
  const h = e.target.closest && e.target.closest('[data-h]');
  if (h) { e.preventDefault(); return handle(h.dataset.h, e); }
  const it = pick(e.target, e.altKey);
  if (!it) { lastPt = snapP(pt(e)); if (!e.shiftKey) sel = []; draw(); return band(e); }
  if (e.shiftKey) { sel = sel.includes(it) ? sel.filter(s => s !== it) : [...sel, it]; return draw(); }
  if (!sel.includes(it)) sel = [it];
  showTab('shape');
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
  if (/^s\d+$/.test(k)) { activeSect = +k.slice(1); activeNode = null; draw(); return move(e); }   // a section of the line: select it, and drag the line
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
  } else {   // a point of a line (n0, n1 …), or a control point of a curved section (c0a, c0b …)
    const el = target(sel[0]), L0 = lineOf(el), m = k.match(/^([nc])(\d+)([ab]?)$/);
    if (!L0 || !m) return;
    const i = +m[2];
    if (m[1] === 'n') { activeNode = i; activeSect = null; draw(); }
    // Shift: in 15° steps from the point it belongs to (a control point from its point, a point from the one before)
    const anchor = m[1] === 'c' ? L0.NP[m[3] === 'a' ? i : i + 1] : L0.NP[i === 0 ? 1 : i - 1];
    const copy = () => ({ N: L0.N.map(p => ({ ...p })), S: L0.S.map(s => ({ ...s })) });
    drag(e, (p, ev) => {
      if (ev.shiftKey) {
        const a = Math.round(Math.atan2(p.y - anchor.y, p.x - anchor.x) / (Math.PI / 12)) * (Math.PI / 12), r = Math.hypot(p.x - anchor.x, p.y - anchor.y);
        p = { x: anchor.x + r * Math.cos(a), y: anchor.y + r * Math.sin(a) };
      } else p = snapP(p);
      const q = new DOMPoint(p.x, p.y).matrixTransform(toRoot(el).inverse()), L = copy();
      if (m[1] === 'n') moveNode(L, i, { x: q.x, y: q.y }); else L.S[i][m[3]] = { x: q.x, y: q.y };
      writeLine(el, L);
      done = true; draw();
    }, () => { if (done) { commit(s); draw(); } });
    return;
  }
  function end() { if (done) { sel.forEach(tidy); commit(s); draw(); } status('Ready.'); }
}

// ---------- properties ----------
// The numbers of a shape, to type in. A group that holds one shape (a card, a board) shows that shape's.
function target(el) {
  let t = el;
  // a group around one shape, also a turned one (lib.pencil, a sticky): that shape. Its numbers are in the group's turn.
  while (t && t.tagName === 'g' && t.children.length === 1 && !t.hasAttribute('data-gauge')) t = t.children[0];
  return t || el;
}
const isBoard = el => { const t = target(el); return kind() === 'hd' && t.tagName === 'rect' && +t.getAttribute('width') >= 600 && +t.getAttribute('height') >= 400; };
// ---------- properties ----------
// The fields of the selected shape, by what it is (describe): only those that mean something for it. Positions are the
// centre of the shape in the drawing's numbers, also inside a turned group; turning goes about that centre.
const centreOf = el => { const b = box(el); return b ? { x: b.x + b.w / 2, y: b.y + b.h / 2 } : { x: 0, y: 0 }; };
function moveBy(el, dx, dy) {
  const t = target(el);
  if (['rect', 'use', 'image'].includes(t.tagName) && toRoot(t).isIdentity) { t.setAttribute('x', r2(+t.getAttribute('x') + dx)); t.setAttribute('y', r2(+t.getAttribute('y') + dy)); }
  else if (['circle', 'ellipse'].includes(t.tagName) && toRoot(t).isIdentity) { t.setAttribute('cx', r2(+t.getAttribute('cx') + dx)); t.setAttribute('cy', r2(+t.getAttribute('cy') + dy)); }
  else { const v = vecLocal(el, dx, dy); setT(el, `translate(${r2(v.x)} ${r2(v.y)})`, el.getAttribute('transform')); tidy(el); }
}
const angleOf = el => { const m = toRoot(target(el)); return r2(Math.atan2(m.b, m.a) * 180 / Math.PI); };
// A field: its label, its value (get), what a new value does (set), and what it takes: neg (below zero), min, max, int,
// text (not a number), wide (a whole row).
const F = (label, get, set, o = {}) => ({ label, get, set, ...o });
const attrF = (t, a, label, o = {}) => F(label, () => t.getAttribute(a) ?? '', v => t.setAttribute(a, r2(+v)), o);
const posF = el => [
  F('x', () => r2(centreOf(el).x), v => moveBy(el, +v - centreOf(el).x, 0), { neg: 1 }),
  F('y', () => r2(centreOf(el).y), v => moveBy(el, 0, +v - centreOf(el).y), { neg: 1 })];
const turnF = el => F('turn °', () => angleOf(el), v => { const c = centreOf(el); setT(el, rotate(el, c, +v - angleOf(el)), el.getAttribute('transform')); tidy(el); }, { neg: 1, min: -360, max: 360 });
const opacityF = t => F('opacity', () => t.getAttribute('opacity') ?? '', v => t.setAttribute('opacity', r2(+v)), { max: 1, empty: () => t.removeAttribute('opacity'), placeholder: '1' });
const widthF = t => F('line width', () => t.getAttribute('stroke-width') ?? '', v => { const d = lineLike(t) && dashOf(t); t.setAttribute('stroke-width', r2(+v)); if (d && d !== 'solid') dashLine(t, d); }, { min: .5 });
function endF(t, i, label) {   // a point of a line (-1: its end), in the drawing's numbers; its control points go along
  const idx = L => i < 0 ? L.N.length - 1 : i, at = () => { const L = lineOf(t); return L.NP[idx(L)]; };
  const set = (axis, v) => {
    const L = lineOf(t), k = idx(L), p = L.NP[k], q = { x: axis === 'x' ? +v : p.x, y: axis === 'y' ? +v : p.y };
    const l = new DOMPoint(q.x, q.y).matrixTransform(toRoot(t).inverse());
    moveNode(L, k, { x: l.x, y: l.y });
    writeLine(t, L);
  };
  return [F(label + ' x', () => r2(at().x), v => set('x', v), { neg: 1 }), F(label + ' y', () => r2(at().y), v => set('y', v), { neg: 1 })];
}
// ---------- text ----------
// A text of several lines is one <text> with a <tspan> per line, each with its own x and y (as lib.tl writes it).
// Older drawings have a <text> per line: lines of the same size, colour, alignment and x, one under the other, are
// one block here, and become one <text> when their words, size or alignment change.
const tspans = t => [...t.children].filter(n => n.tagName === 'tspan');
const linesOf_ = t => { const ts = tspans(t); return ts.length ? ts.map(n => n.textContent) : [t.textContent]; };
const ysOf = t => { const ts = tspans(t); return ts.length ? ts.map(n => +(n.getAttribute('y') ?? t.getAttribute('y'))) : [+t.getAttribute('y')]; };
const textKey = t => ['font-size', 'text-anchor', 'fill', 'font-weight', 'font-family'].map(a => t.getAttribute(a) || '').join('|');
function textBlocks(el) {   // the blocks of text in a shape, each a list of <text> elements from top to bottom
  const ts = el.tagName === 'text' ? [el] : [...el.querySelectorAll('text')].filter(t => !t.closest('defs'));
  const blocks = [];
  for (const t of ts.sort((a, b) => ysOf(a)[0] - ysOf(b)[0])) {
    const fs = +t.getAttribute('font-size') || 16;
    const b = blocks.find(b => { const l = b.at(-1);
      return l.parentNode === t.parentNode && textKey(l) === textKey(t) && Math.abs(+l.getAttribute('x') - +t.getAttribute('x')) < 1 &&
        !tspans(t).length && ysOf(t)[0] - ysOf(l).at(-1) > 0 && ysOf(t)[0] - ysOf(l).at(-1) < fs * 2; });
    if (b) b.push(t); else blocks.push([t]);
  }
  return blocks;
}
function joined(block) {   // the block as one <text>: the others are joined into the first
  const t = block[0];
  if (block.length > 1) {
    const lines = block.flatMap(linesOf_), ys = block.flatMap(ysOf);
    writeLines(t, lines, ys);
    for (const o of block.slice(1)) o.remove();
    block.length = 1;
  }
  return t;
}
function writeLines(t, lines, ys) {   // the lines of t at the baselines ys
  const x = t.getAttribute('x');
  t.textContent = '';
  if (lines.length === 1) { t.textContent = lines[0]; t.setAttribute('y', r2(ys[0])); return; }
  t.setAttribute('y', r2(ys[0]));
  lines.forEach((l, i) => {
    const n = document.createElementNS(NS, 'tspan');
    n.setAttribute('x', x); n.setAttribute('y', r2(ys[i])); n.textContent = l; t.appendChild(n);
  });
}
function lineGap(t) { const ys = ysOf(t); return ys.length > 1 ? (ys.at(-1) - ys[0]) / (ys.length - 1) : (+t.getAttribute('font-size') || 16) * 1.25; }
function setWords(block, v) {   // new lines, around the same middle, at the same line spacing
  const t = joined(block), ys = ysOf(t), mid = (ys[0] + ys.at(-1)) / 2, gap = lineGap(t);
  const lines = v.split('\n').map(l => l.trimEnd());
  writeLines(t, lines, lines.map((_, i) => mid + (i - (lines.length - 1) / 2) * gap));
}
function setSize(block, v) {   // a new font size; the line spacing grows or shrinks with it
  const t = joined(block), f = +v / (+t.getAttribute('font-size') || +v), ys = ysOf(t), mid = (ys[0] + ys.at(-1)) / 2;
  t.setAttribute('font-size', r2(+v));
  writeLines(t, linesOf_(t), ys.map(y => mid + (y - mid) * f));
}
function align(block, a) {   // left, centred or right, the block staying where it is
  const t = joined(block), b = t.getBBox();
  const x = r2(a === 'start' ? b.x : a === 'end' ? b.x + b.width : b.x + b.width / 2);
  t.setAttribute('text-anchor', a); t.setAttribute('x', x);
  for (const n of tspans(t)) n.setAttribute('x', x);
}
const anchorOf = t => t.getAttribute('text-anchor') || 'start';
const wordsF = (block, label = 'words') => F(label, () => block.flatMap(linesOf_).join('\n'), v => setWords(block, v), { text: 1, wide: 1, area: 1 });
const sizeF = (block, label = 'size') => F(label, () => block[0].getAttribute('font-size') ?? '', v => setSize(block, v), { min: 1 });
// Text that belongs to the selected shape, such as the lines on a sticky: click selects the shape, and these fields change the words.
function textFields(el) {
  if (target(el).tagName === 'text') return [];
  const bs = textBlocks(el);
  return bs.flatMap((b, i) => {
    const n = bs.length > 1 ? ` ${i + 1}` : '';
    return [wordsF(b, 'words' + n), sizeF(b, 'size' + n)];
  });
}
function alignProps() {
  const bs = sel.length === 1 ? textBlocks(target(sel[0]).tagName === 'text' ? target(sel[0]) : sel[0]) : [];
  $('#alignbox').hidden = !bs.length;
  if (!bs.length) return;
  const a = anchorOf(bs[0][0]);
  document.querySelectorAll('#alignbox [data-align]').forEach(b => b.classList.toggle('on', b.dataset.align === a));
}
document.querySelectorAll('#alignbox [data-align]').forEach(b => b.addEventListener('click', () => change(() => {
  if (sel.length !== 1) return false;
  const el = target(sel[0]).tagName === 'text' ? target(sel[0]) : sel[0];
  const bs = textBlocks(el); if (!bs.length) return false;
  for (const bl of bs) align(bl, b.dataset.align);
  propsFor = null;   // the fields again: the blocks may have been joined
})));
function fieldsFor(el) {
  return [...textFields(el), ...shapeFields(el)];
}
function shapeFields(el) {
  const t = target(el), k = describe(el, false);
  switch (k) {
    case 'Sticky': case 'Icon': case 'Icon on a disc': case 'Part': case 'Timer': case 'Group of stickies': case 'Group':
      return [...posF(el), turnF(el)];
    case 'Picture': {
      const keep = (a, v) => { const w0 = +t.getAttribute('width'), h0 = +t.getAttribute('height'), f = +v / (a === 'width' ? w0 : h0), c = centreOf(el);
        t.setAttribute('width', r2(w0 * f)); t.setAttribute('height', r2(h0 * f)); moveBy(el, c.x - centreOf(el).x, c.y - centreOf(el).y); };
      return [...posF(el), F('w', () => t.getAttribute('width'), v => keep('width', v), { min: 1 }), F('h', () => t.getAttribute('height'), v => keep('height', v), { min: 1 }), turnF(el)];
    }
    case 'Gauge': return posF(el);
    case 'Board': return [attrF(t, 'width', 'w', { min: 1 }), attrF(t, 'height', 'h', { min: 1 })];
    case 'Card': return [...posF(el), attrF(t, 'width', 'w', { min: 1 }), attrF(t, 'height', 'h', { min: 1 }), attrF(t, 'rx', 'corner')];
    case 'Rectangle': return [...posF(el), sideF(t, 'width', 'w', { min: 1 }), sideF(t, 'height', 'h', { min: 1 }), attrF(t, 'rx', 'corner'), opacityF(t)];
    case 'Circle': return [...posF(el), attrF(t, 'r', 'radius', { min: .5 }), opacityF(t)];
    case 'Ellipse': return [...posF(el), sideF(t, 'rx', 'rx', { min: .5 }), sideF(t, 'ry', 'ry', { min: .5 }), opacityF(t)];
    case 'Text': { const b = textBlocks(t)[0] || [t]; return [wordsF(b), sizeF(b), ...posF(el)]; }
  }
  const L = lineOf(t);
  if (L) return [...endF(t, 0, 'start'), ...endF(t, -1, 'end'),
    ...(activeNode > 0 && activeNode < L.N.length - 1 ? endF(t, activeNode, `point ${activeNode + 1}`) : []), widthF(t), opacityF(t)];
  if (t.tagName === 'line') return [attrF(t, 'x1', 'start x', { neg: 1 }), attrF(t, 'y1', 'start y', { neg: 1 }), attrF(t, 'x2', 'end x', { neg: 1 }), attrF(t, 'y2', 'end y', { neg: 1 }), widthF(t), opacityF(t)];
  if (t.tagName === 'path') return [...posF(el), ...(t.getAttribute('stroke') && t.getAttribute('stroke') !== 'none' ? [widthF(t)] : []), opacityF(t),
    F('path', () => t.getAttribute('d') || '', v => t.setAttribute('d', v), { text: 1, wide: 1 })];
  return posF(el);
}
// A square or a circle: a rectangle with its width equal to its height, an ellipse with rx equal to ry. Square (Circle)
// under Properties makes it one; while it is one, a side typed in sets the other too. Unticking lets the sides go apart.
const unlocked = new WeakSet();
const pairOf = t => t.tagName === 'rect' ? ['width', 'height'] : t.tagName === 'ellipse' ? ['rx', 'ry'] : null;
const locked = t => { const p = pairOf(t); return !!p && +t.getAttribute(p[0]) === +t.getAttribute(p[1]) && !unlocked.has(t); };
const sideF = (t, a, label, o = {}) => F(label, () => t.getAttribute(a) ?? '', v => { for (const n of locked(t) ? pairOf(t) : [a]) t.setAttribute(n, r2(+v)); }, o);
function squareProps() {
  const t = sel.length === 1 && target(sel[0]), k = t && describe(sel[0], false);
  const on = k === 'Rectangle' || k === 'Ellipse';
  $('#squarebox').hidden = !on;
  if (!on) return;
  $('#squarelabel').textContent = k === 'Rectangle' ? 'Square' : 'Circle';
  $('#squaresel').checked = locked(t);
}
$('#squaresel').addEventListener('change', e => {
  const t = target(sel[0]), p = pairOf(t);
  if (!p) return;
  if (!e.target.checked) { unlocked.add(t); return draw(); }
  unlocked.delete(t);
  change(() => { if (t.getAttribute(p[1]) === t.getAttribute(p[0])) return false; t.setAttribute(p[1], t.getAttribute(p[0])); });
});
// The active section of the selected line: a point in its middle, and curved or straight; or the active point: remove it.
// Built again only when one of them changes.
let sectSig = '';
const mdi = n => `<svg viewBox="0 0 24 24" aria-hidden="true"><use href="/vendor/mdi-svg/svg/${n}.svg#mdi-${n}" fill="currentColor"/></svg>`;
function sectProps() {
  const box = $('#sectbox'), L = sel.length === 1 && lineOf(target(sel[0]));
  box.hidden = !L;
  if (!L) { sectSig = ''; return; }
  const t = activeSect != null && L.S[activeSect] ? L.S[activeSect].type : '';
  const sig = `${t}|${activeSect}|${activeNode}|${L.S.length}`;
  if (sig === sectSig) return;
  sectSig = sig;
  const b = (k, n, label, title, off) => `<button type="button" data-sect="${k}" title="${title}"${off ? ' disabled' : ''}>${mdi(n)} ${label}</button>`;
  box.innerHTML = t ? `<span class="what">Section</span><div class="grid2">`
      + b('split', 'vector-point-plus', 'Add point', 'A point in the middle of this section')
      + (t === 'L' ? b('C', 'vector-curve', 'Curve', 'Bend this section: drag its two control points') : b('L', 'vector-line', 'Straight', 'Make this section straight')) + '</div>'
    : activeNode != null ? `<span class="what">Point</span><div class="grid2">`
      + b('del', 'vector-point-minus', 'Remove point', 'Remove this point (Delete): the sections beside it become one', L.S.length < 2) + '</div>'
    : `<p class="hint">Click a section of the line to bend, straighten or split it; click a point to remove it. Double-click the line to add a point there.</p>`;
}
$('#sectbox').addEventListener('click', e => {
  const bt = e.target.closest('[data-sect]'); if (!bt) return;
  const k = bt.dataset.sect;
  if (k === 'del') return delPoint();
  editLine(L => {
    const i = activeSect;
    if (i == null || !L.S[i]) return false;
    if (k === 'split') { splitSect(L, i, .5); activeNode = i + 1; activeSect = null; return; }
    if (L.S[i].type === k) return false;
    setSectType(L, i, k);
  });
});
// Double-click on the selected line: a new point on it, there.
stage.addEventListener('dblclick', e => {
  const h = e.target.closest && e.target.closest('[data-h]');
  if (!root || (h && !/^s\d+$/.test(h.dataset.h))) return;
  const L = sel.length === 1 && lineOf(target(sel[0]));
  if (!L) return;
  const p = pt(e), u = 1 / root.getScreenCTM().a, SP = L.S.map((s, j) => L.SP[j] ? { ...s, ...L.SP[j] } : s);
  let best = null;
  L.S.forEach((s, i) => { for (let n = 1; n < 60; n++) { const t = n / 60, q = atSect(L.NP, SP, i, t), d = Math.hypot(q.x - p.x, q.y - p.y); if (!best || d < best.d) best = { i, t, d }; } });
  if (!best || best.d > 16 * u + (+target(sel[0]).getAttribute('stroke-width') || 0)) return;
  editLine(M => { splitSect(M, best.i, best.t); activeNode = best.i + 1; activeSect = null; });
  status('Point added: drag it, or press Delete to remove it.');
});
let propsFor = null, propsFields = [];
function props() {
  const sec = $('#propsec'), box = $('#props');
  sec.hidden = false;
  $('#noprop').hidden = !!sel.length;
  bgProps();
  $('#centrebtns').hidden = !sel.length;
  $('#boardbtns').hidden = !(sel.length === 1 && isBoard(sel[0]));
  stickyProps();
  gaugeProps();
  headProps();
  dashProps();
  discProps();
  alignProps();
  sectProps();
  squareProps();
  $('#openpart').hidden = !(sel.length === 1 && isPart(target(sel[0])));
  $('#makeboard').hidden = !sel.some(el => target(el).tagName === 'rect' && !boardLike(target(el)));
  shadowProps();
  if (sel.length !== 1) { box.innerHTML = sel.length ? `<span class="what">${sel.length} shapes</span>` : ''; propsFor = null; return; }
  const el = sel[0], k = describe(el, false) + (lineOf(target(el)) ? `:${activeNode}:${activeSect}` : '');   // build the fields again for another shape, or when it became another kind
  if (propsFor !== el || box.dataset.kind !== k) {
    propsFor = el; box.dataset.kind = k;
    propsFields = fieldsFor(el);
    let h = '<span class="what"></span>';
    propsFields.forEach((f, n) => {
      const o = [f.text ? '' : 'inputmode="decimal"', f.wide ? 'class="wide"' : '', f.neg ? 'data-neg="1"' : '',
        f.min !== undefined ? `data-min="${f.min}"` : '', f.max !== undefined ? `data-max="${f.max}"` : '', f.placeholder ? `placeholder="${f.placeholder}"` : ''].join(' ');
      h += f.area
        ? `<label for="pp-${n}">${f.label}</label><textarea id="pp-${n}" data-f="${n}" class="wide" rows="3" spellcheck="false" title="One line per row"></textarea>`
        : `<label for="pp-${n}">${f.label}</label><input id="pp-${n}" data-f="${n}" ${o} autocomplete="off">`;
    });
    box.innerHTML = h;
    box.querySelectorAll('input, textarea').forEach(i => i.addEventListener('change', () => { setField(propsFields[+i.dataset.f], i); if (i.tagName === 'TEXTAREA') propsFor = null; }));
  }
  box.querySelector('.what').textContent = describe(el);
  box.querySelectorAll('input, textarea').forEach(i => {
    if (document.activeElement === i) return;
    i.value = propsFields[+i.dataset.f].get();
    if (i.tagName === 'TEXTAREA') i.rows = Math.max(2, Math.min(8, i.value.split('\n').length));
  });
}
function setField(f, i) {
  const v = f.area ? i.value.replace(/^\s*\n|\s+$/g, '') : i.value.trim();   // a text keeps its lines
  if (v === '' && f.empty) return change(() => { f.empty(); });
  if (v === '' || (!f.text && !isNum(v, i))) { status(`${f.label}: ${f.text ? 'a value' : numHint(i)}, please.`, true); i.value = f.get(); return; }
  change(() => { if (String(f.get()) === v) return false; f.set(v); });
}

// ---------- number fields ----------
// Fields for numbers take only digits, a point and (where a number can be below zero) a minus sign while typing; on
// change the value must be a number in the field's range (data-min, data-max; data-int: whole numbers).
const POSITIVE = ['width', 'height', 'r', 'rx', 'ry', 'opacity', 'stroke-width'];
const numField = i => i.matches('input.num, #props input[inputmode="decimal"]');
const canBeNegative = i => i.dataset.neg === '1' || (i.dataset.a && !POSITIVE.includes(i.dataset.a));
function isNum(v, i) {
  if (!/^-?(\d+\.?\d*|\.\d+)$/.test(v)) return false;
  const n = +v;
  if (i.dataset.int && !Number.isInteger(n)) return false;
  if (i.dataset.min !== undefined && n < +i.dataset.min) return false;
  if (i.dataset.max !== undefined && n > +i.dataset.max) return false;
  if (!canBeNegative(i) && n < 0) return false;
  return true;
}
function numHint(i) {
  const lo = i.dataset.min ?? (canBeNegative(i) ? null : 0), hi = i.dataset.max ?? null;
  return (i.dataset.int ? 'a whole number' : 'a number') + (lo !== null && hi !== null ? ` from ${lo} to ${hi}` : lo !== null ? ` of ${lo} or more` : '');
}
document.addEventListener('input', e => {
  const i = e.target;
  if (!(i instanceof HTMLInputElement) || !numField(i)) return;
  let v = i.value.replace(i.dataset.int ? /[^\d-]/g : /[^\d.-]/g, '');
  v = (canBeNegative(i) && v.startsWith('-') ? '-' : '') + v.replace(/-/g, '');
  const dot = v.indexOf('.');
  if (dot >= 0) v = v.slice(0, dot + 1) + v.slice(dot + 1).replace(/\./g, '');
  if (v !== i.value) { const p = i.selectionStart - (i.value.length - v.length); i.value = v; i.setSelectionRange(p, p); }
});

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
// Stickies: svg/icons/sticky-note-blank, -two, sticky-note (three lines) and -four; our shape is 100:84.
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
  const i = $('#gaugeedit');
  if (!isNum(i.value.trim(), i)) { status(`Gauge: ${numHint(i)}, please.`, true); i.value = g.getAttribute('data-gauge'); return; }
  const v = +i.value;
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
// Our shadow (filter url(#sh), as lib.py puts it on a group) on the selected shapes, or off them. A shape has it when
// it, or a group in it, carries the shadow; a shape inside a shadowed group (picked with Alt+click) shares the group's,
// so the box shows it ticked and greyed: select the group to change it.
const ownShadows = el => [el, ...el.querySelectorAll('[filter="url(#sh)"]')].filter(n => n.getAttribute('filter') === 'url(#sh)');
const inShadow = el => el.parentNode && el.parentNode !== root && shadowed(el.parentNode);
function shadowProps() {
  const box = $('#shadowbox'), i = $('#shadowsel');
  box.hidden = !sel.length;
  if (!sel.length) return;
  const on = sel.map(el => ownShadows(el).length > 0 || !!inShadow(el));
  i.checked = on.every(Boolean); i.indeterminate = !i.checked && on.some(Boolean);
  i.disabled = sel.every(inShadow);
}
$('#shadowsel').addEventListener('change', e => {
  const on = e.target.checked;
  change(() => {
    let n = 0;
    sel = sel.map(el => {
      if (inShadow(el)) return el;
      const own = ownShadows(el);
      if (!on) { own.forEach(s => s.removeAttribute('filter')); n += own.length ? 1 : 0; return el; }
      if (own.length) return el;
      ensureDefs();
      const g = document.createElementNS(NS, 'g');
      g.setAttribute('filter', 'url(#sh)');
      el.parentNode.insertBefore(g, el); g.appendChild(el); n++;
      return g;
    });
    if (!n) return false;
    status(on ? `Our shadow on ${n} shape${n > 1 ? 's' : ''}.` : `Shadow taken off ${n} shape${n > 1 ? 's' : ''}.`);
  });
});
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
  copy: copySel,
  cut: () => { if (copySel() !== false) commands.del(); },
  paste: pasteClip,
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
    let n = 0;
    for (const g of gs) {
      const extra = [...g.attributes].map(a => a.name).filter(a => a !== 'transform' && a !== 'xmlns' && !a.startsWith('xmlns:'));
      if (extra.length) { status(`This group carries ${extra.join(', ')} (such as the shadow): it stays a group.`, true); out.push(g); continue; }
      const t = g.getAttribute('transform') || '';
      for (const c of [...g.children]) { if (t) { setT(c, t, c.getAttribute('transform')); tidy(c); } g.parentNode.insertBefore(c, g); out.push(c); }
      g.remove();
      n++;
    }
    sel = out;
    if (!n) return false;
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
  openSelPart,
  delPoint,
  boardSquare: () => board(740, 600),
  boardRect: () => board(1120, 600),
};
document.querySelectorAll('[data-do]').forEach(b => b.addEventListener('click', e => commands[b.dataset.do](e)));

// ---------- colour ----------
const SKIP = /^(none|transparent|currentcolor|context-stroke|context-fill|inherit)$|^url\(/i;
const norm = c => {   // a colour as #rrggbb in lower case, so that #FFF, #fff and white match the palette's #ffffff
  c = (c || '').trim().toLowerCase();
  if (c === 'white') return '#ffffff'; if (c === 'black') return '#000000';
  return /^#[0-9a-f]{3}$/.test(c) ? '#' + [...c.slice(1)].map(h => h + h).join('') : c;
};
function paints(el) {
  const out = [];
  for (const n of [el, ...el.querySelectorAll('*')]) for (const a of ['color', 'fill', 'stroke']) {
    const v = n.getAttribute(a);
    if (v && !SKIP.test(v.trim())) out.push([n, a, norm(v)]);
  }
  return out;
}
// The paints that give a shape its colour: those of its shapes and icons, leaving its words aside (a sticky with
// three lines of dark blue text is the colour of the sticky); a shape of words only keeps the colour of its words.
const TEXT = new Set(['text', 'tspan', 'textPath']);
function shapePaints(el) {
  const ps = paints(el), own = ps.filter(([n]) => !TEXT.has(n.tagName));
  return own.length ? own : ps;
}
function mainColour(el) {   // the most used colour of a shape, leaving white and black aside unless there is no other
  const ps = shapePaints(el), count = {};
  for (const [, , v] of ps) count[v] = (count[v] || 0) + 1;
  const best = list => list.sort((a, b) => count[b] - count[a])[0];
  return best(Object.keys(count).filter(v => v !== '#ffffff' && v !== '#000000')) || best(Object.keys(count).filter(v => v === '#ffffff'));
}
function recolour(c) {
  change(() => {
    if (!sel.length) return false;
    for (const el of sel) { const m = mainColour(el); if (m) for (const [n, a, v] of shapePaints(el)) if (v === m) n.setAttribute(a, c); }
  });
}
function buildPalette() {
  const p = $('#palette');
  for (const [, cs] of Object.entries(cfg.palette)) {
    for (const c of cs) {
      const b = document.createElement('button');
      b.style.background = c; b.title = c; b.dataset.c = c;
      b.addEventListener('click', () => { if (bgByPalette()) return setBg(c); ink = c; markInk(true); if (sel.length) recolour(c); });
      p.appendChild(b);
    }
    const g = document.createElement('span'); g.className = 'gap'; p.appendChild(g);
  }
  markInk(true);
}
function markInk(own) {
  // the colour of the selection (of every selected shape, if they share it), the background, or the colour for new shapes
  let c = norm(ink);
  if (bgByPalette()) c = bgFill();
  else if (!own && sel.length) { const ms = new Set(sel.map(mainColour)); c = ms.size === 1 ? [...ms][0] : null; }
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
  line: () => ({ kind: 'line', w: size().note * .8, lw: size().arrow }),
  card: () => ({ kind: 'card', w: size().note * 1.6, h: size().note * 1.1, c: '#ffffff' }),
  board: () => ({ kind: 'board', board: $('#board').value }),
  gauge: () => ({ kind: 'gauge', r: r2(size().note * .9), pct: $('#gaugepct').value, c: ink === '#154273' ? '#76b82a' : ink }),
  timer: () => ({ kind: 'timer', w: size().icon * 1.2, m: $('#minutes').value }),
  text: () => ({ kind: 'text', text: 'Text', fs: r2(size().note * .28) }),
  ellipse: () => ({ kind: 'ellipse', w: r2(size().note * 1.2), h: r2(size().note * .6) }),
  rect: () => ({ kind: 'rect', w: r2(size().note * 1.4), h: r2(size().note) }),
};
document.querySelectorAll('[data-add]').forEach(b => b.addEventListener('click', () => {
  const i = $('#gaugepct');
  if (b.dataset.add === 'gauge' && !isNum(i.value.trim(), i)) return status(`Gauge: ${numHint(i)}, please.`, true);
  add(ADD[b.dataset.add]());
}));

const iconWatch = new IntersectionObserver(entries => {
  for (const e of entries) if (e.isIntersecting) {
    const svg = e.target;
    svg.innerHTML = `<use href="${svg.dataset.href}" width="24" height="24" fill="currentColor"/>`;
    iconWatch.unobserve(svg);
  }
}, { root: $('#inspector'), rootMargin: '80px' });
function buildIcons() {
  const box = $('#icons');
  for (const [f, id, href] of icons) {
    const b = document.createElement('button');
    b.title = id; b.dataset.id = id;
    b.innerHTML = `<svg viewBox="0 0 24 24" data-href="${href}"></svg><span></span>`;
    b.querySelector('span').textContent = id;
    iconWatch.observe(b.querySelector('svg'));
    b.addEventListener('click', () => add({ kind: $('#ondisc').checked ? 'disc-icon' : 'icon', file: f, id, w: size().icon }));
    box.appendChild(b);
  }
}
function buildParts() {   // our compositions, to add to a drawing: a third of its width
  const box = $('#addparts');
  box.innerHTML = '';
  for (const p of parts) {
    const b = document.createElement('button');
    b.title = `${p.name}, used by ${usedBy(p.users)}`;
    b.innerHTML = `<svg viewBox="${p.viewBox}"><use href="/svg/parts/${p.name}.svg?v=${stamp}#${p.id}"/></svg><span>${p.name}</span>`;
    b.addEventListener('click', () => {
      if (kind() === 'part') return status('A part goes in a drawing, not in another part.', true);
      add({ kind: 'part', file: p.name, w: r2(root.viewBox.baseVal.width / 3) });
    });
    box.appendChild(b);
  }
}
$('#pfind').addEventListener('input', e => {
  const f = e.target.value.trim().toLowerCase();
  document.querySelectorAll('#icons button').forEach(b => { b.hidden = f && !b.dataset.id.includes(f); });
});

// ---------- clipboard ----------
// Copy keeps the selection, or every shape when nothing is selected, so it can be pasted into another drawing.
function stripIds(el) { el.removeAttribute('id'); el.querySelectorAll('[id]').forEach(n => n.removeAttribute('id')); }
function copySel() {
  if (!root) { status('Open a drawing first.', true); return false; }
  const picked = sel.length ? sel : items();
  if (!picked.length) { status('Nothing to copy.', true); return false; }
  const chosen = order(picked.filter(el => !picked.some(o => o !== el && o.contains(el))));
  const nodes = chosen.map(el => {
    const c = el.cloneNode(true);
    stripIds(c);
    if (el.parentNode === root) return c;
    const g = document.createElementNS(NS, 'g'), m = toRoot(el.parentNode);
    g.setAttribute('transform', `matrix(${[m.a, m.b, m.c, m.d, m.e, m.f].map(r3).join(' ')})`);
    g.appendChild(c);
    return g;
  });
  const vb = root.viewBox.baseVal;
  clip = { from: name, n: 0, vb: { x: vb.x, y: vb.y, w: vb.width, h: vb.height }, box: union(chosen.map(box)), nodes: nodes.map(n => new XMLSerializer().serializeToString(n)) };
  sessionStorage.setItem('opl-clip', JSON.stringify(clip));
  syncChrome();
  status(`Copied ${chosen.length} shape${chosen.length > 1 ? 's' : ''}${sel.length ? '' : ' of this drawing'}. Open another drawing and paste.`);
  return true;
}
function redrawUses(els) {   // a pasted <use> has no size until its icon has loaded
  const again = () => { if (root) draw(); };
  for (const el of els) for (const u of el.tagName === 'use' ? [el] : [...el.querySelectorAll('use')]) u.addEventListener('load', again, { once: true });
  setTimeout(again, 50);
  setTimeout(again, 250);
}
function pasteClip() {
  if (!root) return status('Open a drawing first.', true);
  if (!clip || !clip.nodes || !clip.nodes.length) return status('Copy shapes first.', true);
  const html = clip.nodes.join('');
  if (kind() === 'part' && /\/parts\//.test(html)) return status('A part goes in a drawing, not in another part.', true);
  change(() => {
    ensureDefs();
    const els = frag(html);
    if (!els.length) return false;
    els.forEach(el => root.appendChild(el));
    const b = clip.box, vb = root.viewBox.baseVal;
    let dx = 0, dy = 0;
    if (clip.from === name) {
      clip.n = (clip.n || 0) + 1;
      const d = 20 * (cfg.sizes[kind()] ? size().note / 100 : 1) * clip.n;
      dx = d; dy = d;
    } else if (b && clip.vb) {
      const same = clip.vb.w === vb.width && clip.vb.h === vb.height;
      const cx = b.x + b.w / 2, cy = b.y + b.h / 2;
      if (!same) {
        dx = vb.x + (cx - clip.vb.x) / clip.vb.w * vb.width - cx;
        dy = vb.y + (cy - clip.vb.y) / clip.vb.h * vb.height - cy;
      } else if (b.x + b.w < vb.x || b.y + b.h < vb.y || b.x > vb.x + vb.width || b.y > vb.y + vb.height) {
        dx = vb.x + vb.width / 2 - cx;
        dy = vb.y + vb.height / 2 - cy;
      }
    }
    if (dx || dy) els.forEach(el => {
      const v = vecLocal(el, dx, dy);
      setT(el, `translate(${r2(v.x)} ${r2(v.y)})`, el.getAttribute('transform'));
      tidy(el);
    });
    sel = els;
    redrawUses(els);
  });
  sessionStorage.setItem('opl-clip', JSON.stringify(clip));
  status('Pasted. Drag the shapes into place.');
}

// ---------- saving ----------
async function save() {
  if (!root || !dirty) return;
  const s = toFile(partInfo ? partText() : new XMLSerializer().serializeToString(root));
  status('Saving…');
  const r = await fetch('/api/save', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Editor': '1' }, body: JSON.stringify({ name, svg: s, new: isNew }) });
  const j = await r.json();
  if (!j.ok) return status(j.error, true);
  if (isNew) { isNew = false; await refreshList(); }
  setDirty(false);
  if (partInfo) { stamp = Date.now(); await refreshList(); buildParts(); return status(j.message); }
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
  if (ctrl && k.toLowerCase() === 'c') return run(commands.copy);
  if (ctrl && k.toLowerCase() === 'x') return run(commands.cut);
  if (ctrl && k.toLowerCase() === 'v') return run(commands.paste);
  if (ctrl && k.toLowerCase() === 'g') return run(e.shiftKey ? commands.ungroup : commands.group);
  if (ctrl && k.toLowerCase() === 'a') return run(() => { sel = items(); draw(); });
  if (ctrl) return;
  if (k === 'Delete' || k === 'Backspace') return run(activeNode != null && sel.length === 1 && lineOf(target(sel[0])) ? commands.delPoint : commands.del);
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
  if (k === '/' && !ctrl) return run(() => { $('#find').focus(); $('#find').select(); });
  if (k === '?' || (e.shiftKey && k === '/')) return run(() => $('#help').showModal());
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && $('#help').open) $('#help').close();
});

function showTab(id) {
  tab = id;
  document.querySelectorAll('#tabs button').forEach(b => b.classList.toggle('on', b.dataset.tab === id));
  for (const t of ['shape', 'add', 'layers']) $('#tab-' + t).hidden = t !== id;
}
document.querySelectorAll('#tabs button').forEach(b => b.addEventListener('click', () => showTab(b.dataset.tab)));
$('#helpbtn').addEventListener('click', () => $('#help').showModal());

function applyZoom() {
  canvas.style.width = (zoom * 100) + '%';
  canvas.style.height = (zoom * 100) + '%';
  $('#zoomlabel').textContent = zoom === 1 ? 'Fit' : Math.round(zoom * 100) + '%';
  if (root) draw();
}
function setZoom(z) { zoom = Math.min(4, Math.max(.5, Math.round(z * 20) / 20)); applyZoom(); }
$('#zoomin').addEventListener('click', () => setZoom(zoom + .25));
$('#zoomout').addEventListener('click', () => setZoom(zoom - .25));
$('#zoomfit').addEventListener('click', () => { zoom = 1; applyZoom(); wrap.scrollTo(0, 0); });
wrap.addEventListener('wheel', e => {
  if (!root || !(e.ctrlKey || e.metaKey)) return;
  e.preventDefault();
  setZoom(zoom + (e.deltaY < 0 ? .1 : -.1));
}, { passive: false });

function fillLayers() {
  const box = $('#layers');
  if (!box) return;
  box.innerHTML = '';
  if (!root) { box.innerHTML = '<p class="hint">Open a drawing to see its layers.</p>'; return; }
  const els = items().slice().reverse();
  if (!els.length) { box.innerHTML = '<p class="hint">This drawing has no shapes yet. Add one from the Add tab.</p>'; return; }
  for (const el of els) {
    const b = document.createElement('button');
    b.type = 'button';
    b.classList.toggle('on', sel.includes(el));
    const left = document.createElement('span'); left.textContent = describe(el, false);
    const right = document.createElement('span'); right.className = 'kind';
    const full = describe(el), short = describe(el, false);
    right.textContent = full.startsWith(short) ? full.slice(short.length).replace(/^, /, '') : full;
    b.append(left, right);
    b.addEventListener('click', e => {
      sel = e.shiftKey ? (sel.includes(el) ? sel.filter(s => s !== el) : [...sel, el]) : [el];
      showTab('layers');
      draw();
    });
    box.appendChild(b);
  }
}

function syncChrome() {
  const has = !!root, hasSel = sel.length > 0;
  const dis = {
    undo: !hist.length, redo: !fut.length, save: !dirty,
    dup: !hasSel, copy: !has || !items().length, paste: !has || !clip || !clip.nodes || !clip.nodes.length,
    del: !hasSel, group: sel.length < 2,
    ungroup: !sel.some(el => el.tagName === 'g'),
    lower: !hasSel, raise: !hasSel, flip: !hasSel, reroll: !hasSel,
  };
  for (const [k, v] of Object.entries(dis)) document.querySelectorAll(`[data-do="${k}"]`).forEach(b => { b.disabled = v; });
}

$('#zones').hidden = true;
syncChrome();
init();
