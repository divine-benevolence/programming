/* The Character Set: an ASCII chart where every character is one idea of the guide. */
(function () {
  'use strict';
  var V = window.V, H = V.h, K = window.KIT;
  function tape(str, h) { /* seven bits and the feed hole, lowest bit at the bottom, as on eight-hole tape */
    var u = 26, a = str.split(''), w = a.length * u + 34, g = [V.path('M8 6H' + (w - 8) + 'l-7 13 7 13 -7 13 7 13 -7 13 7 13 -7 13 7 13 -7 13 7 13 -7 13 7 13 -7 13 7 13V188H8l7 -13 -7 -13 7 -13 -7 -13 7 -13 -7 -13 7 -13 -7 -13 7 -13 -7 -13 7 -13 -7 -13 7 -13Z', 'pn', { style: 'fill:var(--tape)' })];
    a.forEach(function (c, i) { var n = c.charCodeAt(0) & 127, x = 17 + (i + .5) * u; for (var b = 0; b < 7; b++) { var y = 172 - b * 20 - (b > 2 ? 14 : 0); g.push(V.dot(x, y, 7, n >> b & 1 ? 'hole' : 'nohole')); } g.push(V.dot(x, 115, 3, 'hole')); g.push(V.t(x, 207, c === ' ' ? '␣' : c, 'm mo')); });
    return V.svg(w, 212, g, { class: 'fit tape', style: 'height:' + h + ';width:auto;max-width:100%' });
  }
  function fold(x) { return x === ' ' ? '␣' : x; }
  document.querySelectorAll('.cs').forEach(function (el) {
    var P = JSON.parse(el.querySelector('script').textContent), D = P.chars, cells = [], part = 0, cur = 32;
    var line = function (d) { return (P.pages[isNaN(+d.u) ? d.u : String(+d.u)] || [0, 0, 0])[2]; };
    var panel = H('div', { class: 'cs-p', 'aria-live': 'polite' }), grid = H('div', { class: 'cs-g', role: 'group', 'aria-label': 'ASCII chart, 95 characters' });
    var word = H('input', { type: 'text', maxlength: 14, value: 'Hello', id: 'csw', spellcheck: 'false', autocomplete: 'off', on: { input: strip } }), out = H('div', { class: 'cs-t' });
    function strip() { var s = word.value.replace(/[^ -~]/g, ''); out.textContent = ''; if (s) out.appendChild(tape(s, '8.4rem')); }
    var bar = H('div', { class: 'cs-b' }, [H('button', { type: 'button', 'data-l': 0, 'aria-pressed': 'true', on: { click: function () { pick(0); } } }, 'All')].concat([1, 2, 3, 4, 5, 6].filter(function (l) { return P.parts[l] && D.some(function (d) { return line(d) === l; }); }).map(function (l) { return H('button', { type: 'button', class: 'l-' + l, 'data-l': l, 'aria-pressed': 'false', on: { click: function () { pick(l); } } }, P.parts[l]); })));
    function pick(l) { part = l; bar.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.l === l ? 'true' : 'false'); }); cells.forEach(function (c, i) { c.classList.toggle('dimd', !!l && line(D[i]) !== l); }); if (l && line(D[cur - 32]) !== l) show(D.findIndex(function (d) { return line(d) === l; }) + 32); }
    function show(n) {
      cur = n; var d = D[n - 32], pg = P.pages[isNaN(+d.u) ? d.u : String(+d.u)]; cells.forEach(function (c, i) { c.setAttribute('aria-pressed', i === n - 32 ? 'true' : 'false'); });
      panel.className = 'cs-p l-' + line(d); panel.textContent = '';
      var b = ('0000000' + n.toString(2)).slice(-7);
      panel.appendChild(H('div', { class: 'cs-k' }, [H('span', { class: 'cs-c' }, fold(d.c)), H('div', {}, [H('h3', {}, d.n), H('p', { class: 'cs-n' }, n + '  ·  0x' + n.toString(16).toUpperCase() + '  ·  ' + b.slice(0, 3) + ' ' + b.slice(3))])]));
      var txt = panel.firstChild.lastChild; txt.appendChild(H('p', { class: 'cs-w' }, d.w)); txt.appendChild(H('p', { class: 'go-to' }, H('a', { href: K.base + pg[0] + '.html' }, pg[1]))); var run = H('div', { class: 'cs-run' }); panel.appendChild(run);
      run.appendChild(H('pre', { class: 'cs-s' }, H('code', {}, [d.s ? d.s + '\n' : '', H('b', {}, '>>> ' + d.x)])));
      run.appendChild(H('pre', { class: 'cs-o' }, H('code', {}, d.o)));
    }
    function key(e) { var i = cells.indexOf(document.activeElement), m = { ArrowDown: 1, ArrowUp: -1, ArrowRight: 16, ArrowLeft: -16 }[e.key]; if (i < 0 || !m) return; e.preventDefault(); var j = i + m; if (j >= 0 && j < 95) { cells[j].focus(); show(j + 32); } }
    grid.appendChild(H('span', { class: 'cs-h' })); for (var c = 2; c < 8; c++) grid.appendChild(H('span', { class: 'cs-h' }, ('00' + c.toString(2)).slice(-3)));
    for (var r = 0; r < 16; r++) { grid.appendChild(H('span', { class: 'cs-r' }, ('000' + r.toString(2)).slice(-4))); for (c = 2; c < 8; c++) (function (n) { if (n === 127) { grid.appendChild(H('span', { class: 'cs-x', title: 'Delete: all seven holes punched, so that a mistake on the tape can be skipped' }, [H('b', {}, 'DEL'), H('i', {}, 'all holes')])); return; } var d = D[n - 32], bt = H('button', { type: 'button', class: 'l-' + line(d), 'aria-pressed': 'false', 'aria-label': (n === 32 ? 'space' : d.c) + ': ' + d.n, on: { click: function () { show(n); if (innerWidth < 760) panel.scrollIntoView({ block: 'nearest', behavior: V.still ? 'auto' : 'smooth' }); } } }, [H('b', {}, fold(d.c)), H('i', {}, d.n)]); cells[n - 32] = bt; grid.appendChild(bt); })(c * 16 + r); }
    grid.addEventListener('keydown', key);
    el.appendChild(bar); el.appendChild(panel); el.appendChild(grid); el.appendChild(H('div', { class: 'cs-l' }, [H('label', { for: 'csw' }, 'Punch a word into paper tape'), word, out]));
    var q = decodeURIComponent(location.hash.slice(1)); show(q.length === 1 && q >= ' ' && q <= '~' ? q.charCodeAt(0) : 64); strip();
  });
})();
