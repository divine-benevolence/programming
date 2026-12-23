/* Pure functions behind the figures and labs. No page needed: tools/test_core.js runs them in Node. */
(function (root) {
  'use strict';
  var C = {};
  C.ways = function (n) { var a = 1, b = 1; for (var i = 1; i < n; i++) { var t = a + b; a = b; b = t; } return b; };
  C.calls = function (n) { return 2 * C.ways(n) - 1; };
  C.cachedCalls = function (n) { return n < 2 ? 1 : 2 * n - 1; };
  /* one line of print per call, 66 lines on a page, a tenth of a millimetre per sheet */
  C.paper = function (lines) { var p = Math.ceil(lines / 66); return { pages: p, m: p * 1e-4 }; };

  /* where a name is found: scopes = [{n:'local', has:{x:1}}, ...]; assigned = names assigned in the innermost function */
  C.lookup = function (o) { if (o.local === 'before') return { at: 'local', v: 'local' }; if (o.local === 'after') return { at: 'error', v: 'UnboundLocalError' }; if (o.around) return { at: 'around', v: 'around' }; if (o.module) return { at: 'module', v: 'module' }; return { at: 'error', v: 'NameError' }; };
  C.lambdas = function (how, n) { var a = []; for (var i = 0; i < n; i++) a.push(how === 'late' ? n - 1 : i); return a; };

  /* match statement over a few shapes of data */
  C.match = function (v) {
    if (Array.isArray(v) && v.length === 0) return 0;
    if (Array.isArray(v) && v.length === 1) return 1;
    if (Array.isArray(v) && v.length >= 2) return 2;
    if (v && typeof v === 'object' && 'type' in v) return 3;
    if (typeof v === 'number') return 4;
    return 5;
  };

  /* is Box[Cat] fine where Box[Animal] is wanted? kind: out (only gives), in (only takes), both */
  C.variance = function (kind, given, wanted) { var sub = { Kitten: 0, Cat: 1, Animal: 2 }, g = sub[given], w = sub[wanted]; return kind === 'out' ? g <= w : kind === 'in' ? g >= w : g === w; };

  /* wrappers from top to bottom around greet() */
  C.stack = function (ws, name) { var log = [], s = name; for (var i = ws.length - 1; i >= 0; i--) { s = ws[i] === 'bold' ? '**' + s + '**' : ws[i] === 'shout' ? s.toUpperCase() + '!' : '<' + s + '>'; log.push({ w: ws[i], s: s }); } return log; };

  /* attribute lookup with a descriptor in the class and maybe a value in the instance */
  C.attr = function (cls, inst) { if (cls === 'data') return { by: 'class', why: 'data descriptor' }; if (inst) return { by: 'instance', why: 'instance dict' }; if (cls === 'nondata') return { by: 'class', why: 'non-data descriptor' }; if (cls === 'plain') return { by: 'class', why: 'plain class attribute' }; return { by: 'none', why: 'AttributeError' }; };

  C.HOOKS = ['__prepare__', 'the class body runs', '__new__ of the metaclass', '__set_name__', '__init_subclass__', '__init__ of the metaclass'];

  /* a small expression tree: evaluate and print */
  C.evalx = function (t) { if (typeof t === 'number') return t; var a = C.evalx(t[1]), b = C.evalx(t[2]); return t[0] === '+' ? a + b : t[0] === '-' ? a - b : a * b; };
  C.showx = function (t, up) { if (typeof t === 'number') return String(t); var p = t[0] === '*' ? 2 : 1, s = C.showx(t[1], p) + ' ' + t[0] + ' ' + C.showx(t[2], p + (t[0] === '-' ? 1 : 0)); return p < (up || 0) ? '(' + s + ')' : s; };
  C.fold = function (t) { return typeof t === 'number' ? t : C.evalx(t); };

  /* queens: all steps of the search until the first full board */
  C.queens = function (n, prune) {
    var steps = [], pos = [], done = false;
    function ok(r, c) { for (var i = 0; i < r; i++) if (pos[i] === c || Math.abs(pos[i] - c) === r - i) return false; return true; }
    (function go(r) { if (done) return; if (r === n) { if (!prune) { for (var i = 0; i < n; i++) if (!ok(i, pos[i])) return; } done = true; steps.push({ k: 'done', p: pos.slice() }); return; } for (var c = 0; c < n && !done; c++) { if (prune && !ok(r, c)) { steps.push({ k: 'no', r: r, c: c, p: pos.slice(0, r) }); continue; } pos[r] = c; pos.length = r + 1; steps.push({ k: 'put', r: r, c: c, p: pos.slice() }); go(r + 1); if (!done) pos.length = r; } if (!done && r > 0) steps.push({ k: 'back', r: r, p: pos.slice(0, r - 1) }); })(0);
    return steps;
  };

  C.greedyCoins = function (coins, a) { var out = []; coins.slice().sort(function (x, y) { return y - x; }).forEach(function (c) { while (a >= c) { out.push(c); a -= c; } }); return a ? null : out; };
  C.bestCoins = function (coins, a) { var b = [0], from = [0]; for (var i = 1; i <= a; i++) { b[i] = Infinity; coins.forEach(function (c) { if (c <= i && b[i - c] + 1 < b[i]) { b[i] = b[i - c] + 1; from[i] = c; } }); } if (b[a] === Infinity) return null; var out = []; while (a) { out.push(from[a]); a -= from[a]; } return out.sort(function (x, y) { return y - x; }); };
  C.badAmounts = function (coins, upto) { var n = []; for (var a = 1; a <= upto; a++) { var g = C.greedyCoins(coins, a), b = C.bestCoins(coins, a); if (g && b && g.length > b.length) n.push(a); } return n; };

  /* Kahn: which clothes may go on next */
  C.WEAR = { socks: [], pants: [], shirt: [], trousers: ['pants'], shoes: ['socks', 'trousers'], belt: ['trousers', 'shirt'], jumper: ['shirt'], coat: ['jumper', 'belt'] };
  C.ready = function (done) { return Object.keys(C.WEAR).filter(function (k) { return done.indexOf(k) < 0 && C.WEAR[k].every(function (d) { return done.indexOf(d) >= 0; }); }); };
  C.orders = function () { var n = 0; (function go(d) { var r = C.ready(d); if (d.length === 8) { n++; return; } r.forEach(function (k) { go(d.concat(k)); }); })([]); return n; };

  /* moves needed to put n things at the front of a list, one after the other */
  C.frontMoves = function (n) { return n * (n - 1) / 2; };

  /* measured on this guide's machine, bench/ffi_boundary.py: milliseconds for one million cosines */
  C.FERRY = { each: 299.5, all: 6.1, n: 1e6 };
  C.ferry = function (batch) { var perTrip = (C.FERRY.each - C.FERRY.all) / C.FERRY.n; return C.FERRY.n / batch * perTrip + C.FERRY.all; };

  /* three programs for the best sum of a stretch, one of them wrong */
  C.kadane = function (a, bug) { var best = bug ? 0 : -Infinity, cur = 0; a.forEach(function (x) { cur = Math.max(bug ? 0 : x, cur + x); best = Math.max(best, cur); }); return best; };
  C.slowMax = function (a) { var best = -Infinity; for (var i = 0; i < a.length; i++) { var s = 0; for (var j = i; j < a.length; j++) { s += a[j]; best = Math.max(best, s); } } return best; };

  C.amdahl = function (p, k) { return 1 / (1 - p + p / k); };
  C.ringOne = function (r) { return r; };
  root.C = C; if (typeof module !== 'undefined') module.exports = C;
})(typeof window !== 'undefined' ? window : globalThis);
