/* The pile of paper on the home page: one printed line per call. */
(function () {
  'use strict';
  var V = window.V, C = window.C, H = V.h, R = V.rect, P = V.path, T = V.t, L = V.line, el = document.getElementById('paper'); if (!el) return;
  var n = 30, on = false, box = H('div', { class: 'pap-w' }), o = H('output', {}), say = H('p', { class: 'pap-o', 'aria-live': 'polite' }), line = document.getElementById('cacheLine'), hn = document.getElementById('hn');
  var rg = H('input', { type: 'range', min: 5, max: 40, value: n, 'aria-label': 'Stairs', on: { input: function () { n = +rg.value; draw(); } } });
  var bt = H('button', { type: 'button', on: { click: function () { on = !on; draw(); } } });
  el.textContent = ''; [box, H('div', { class: 'pap-c' }, [H('label', {}, ['Stairs', rg, o]), say, bt])].forEach(function (x) { el.appendChild(x); });
  function person(x, g, k) { var h = 1.7 * k; return V.s('g', { class: 'who' }, [V.dot(x, g - h * .92, h * .075), P('M' + (x - h * .13) + ' ' + (g - h * .82) + 'h' + h * .26 + 'l' + h * .03 + ' ' + h * .36 + 'h' + -h * .06 + 'l' + -h * .02 + ' ' + -h * .24 + 'l' + -h * .01 + ' ' + h * .7 + 'h' + -h * .08 + 'l' + -h * .015 + ' ' + -h * .36 + 'l' + -h * .015 + ' ' + h * .36 + 'h' + -h * .08 + 'l' + -h * .01 + ' ' + -h * .7 + 'l' + -h * .02 + ' ' + h * .24 + 'h' + -h * .06 + 'Z', 'whp')]); }
  function giraffe(x, g, k) { var u = 5.2 * k; return V.s('g', { class: 'who' }, [P('M' + [[0, 0], [0, -.42], [.03, -.52], [.2, -.6], [.33, -.95], [.31, -1], [.36, -.98], [.38, -1], [.39, -.96], [.5, -.9], [.48, -.87], [.4, -.88], [.36, -.56], [.35, -.42], [.35, 0], [.31, 0], [.3, -.36], [.07, -.34], [.04, 0]].map(function (p) { return (x + p[0] * u).toFixed(1) + ' ' + (g + p[1] * u).toFixed(1); }).join('L') + 'Z', 'whp')]); }
  function eiffel(x, g, k) { var u = 330 * k; return V.s('g', { class: 'who' }, [P('M' + [[-.19, 0], [-.115, -.17], [-.06, -.35], [-.025, -.6], [-.012, -.9], [-.004, -.92], [-.002, -1], [.002, -1], [.004, -.92], [.012, -.9], [.025, -.6], [.06, -.35], [.115, -.17], [.19, 0], [.11, 0], [.075, -.08], [0, -.115], [-.075, -.08], [-.11, 0]].map(function (p) { return (x + p[0] * u).toFixed(1) + ' ' + (g + p[1] * u).toFixed(1); }).join('L') + 'Z', 'whp')]); }
  function hgt(m) { return m < .0009 ? 'less than a millimetre' : m < .01 ? V.fmt(m * 1000, 1) + ' mm' : m < 1 ? V.fmt(m * 100, 0) + ' cm' : V.fmt(m, m < 10 ? 1 : 0) + ' m'; }
  function draw() {
    var calls = on ? C.cachedCalls(n) : C.calls(n), q = C.paper(calls), W = 640, Hh = 620, g = 560, big = on ? C.paper(C.calls(n)).m : q.m, view = Math.max(2.15, big * 1.1), k = 510 / view, h = Math.max(q.m * k, on || q.m < .002 ? 3 : 2), kids = [], y = g - h, st = Math.max(9, h / 60), i;
    kids.push(L(0, g, W, g, 'gnd'));
    var z = 'M190 ' + g; for (i = 0; i * st < h - 1; i++) z += 'L' + (i % 2 ? 190 : 330) + ' ' + (g - Math.min(h, (i + 1) * st)).toFixed(1);
    kids.push(R(190, y, 140, h, 'pile')); if (h > 14) kids.push(P(z, 'zig')); for (i = 6; i < h; i += 13) kids.push(V.dot(199, g - i, 2.2, 'pin'), V.dot(321, g - i, 2.2, 'pin'));
    kids.push(T(260, Math.max(40, y - 16), hgt(q.m), 'm xl'));
    if (1.7 * k > 5) kids.push(person(430, g, k)); if (1.7 * k > 26) kids.push(T(430, g + 24, 'a person', 'm'));
    if (view > 5.4 && view < 150) kids.push(giraffe(500, g, k)); if (view > 5.4 && view < 26) kids.push(T(530, g + 24, 'a giraffe', 'm'));
    if (view > 150) kids.push(eiffel(500, g, k), T(500, g + 24, 'the Eiffel Tower, 330 m', 'm'));
    kids.push(T(260, g + 24, V.fmt(q.pages, 0) + (q.pages === 1 ? ' page' : ' pages'), 'm b'));
    box.textContent = ''; box.appendChild(V.svg(W, Hh, kids, { class: 'fit', preserveAspectRatio: 'xMidYMax meet', 'aria-label': 'A pile of printed paper, ' + hgt(q.m) + ' high' }));
    o.textContent = n; hn.textContent = n; line.classList.toggle('off', !on); bt.textContent = on ? 'Take the line away again' : 'Add one line: @cache'; bt.setAttribute('aria-pressed', on ? 'true' : 'false');
    say.innerHTML = '<b>' + V.fmt(calls, 0) + '</b> calls for ' + V.fmt(C.ways(n), 0) + ' ways. ' + (on ? 'Without the line there would be ' + V.fmt(C.calls(n), 0) + '.' : n > 34 ? 'Every stair more makes the pile 1.6 times as high.' : 'Nearly all of them ask something that was asked before.') + ' <small>66 lines on a page, ten sheets to a millimetre.</small>';
  }
  draw();
})();
