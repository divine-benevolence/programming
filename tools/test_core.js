/* Checks the arithmetic behind the newer labs, what the labs and the Big Picture say, and the Character Set. node tools/test_core.js */
const C = require('../assets/js/core.js'), fs = require('fs'), path = require('path'), cp = require('child_process');
let n = 0, bad = 0; const eq = (a, b, m, t = 1e-9) => { n++; const ok = typeof b === 'number' ? Math.abs(a - b) <= t : JSON.stringify(a) === JSON.stringify(b); if (!ok) { bad++; console.log('FAIL', m, a, b); } };
const root = path.join(__dirname, '..'), read = f => fs.readFileSync(path.join(root, f), 'utf8');
/* ask Python itself, so that the labs cannot drift away from the language */
const py = s => JSON.parse(cp.execFileSync('python3', ['-c', 'import json,sys\nsys.setrecursionlimit(5000)\n' + s], { encoding: 'utf8' }));
const W = py(`calls=0
def ways(n):
    global calls; calls+=1
    return 1 if n<2 else ways(n-1)+ways(n-2)
out=[]
for i in range(1,21):
    calls=0; w=ways(i); out.append([w,calls])
import functools
hits=[]
for i in range(1,31):
    f=functools.cache(lambda n: 1 if n<2 else f(n-1)+f(n-2)); f(i); q=f.cache_info(); hits.append([q.hits+q.misses,q.hits])
print(json.dumps([out,hits]))`);
W[0].forEach((w, i) => { eq(C.ways(i + 1), w[0], 'ways ' + (i + 1)); eq(C.calls(i + 1), w[1], 'calls ' + (i + 1)); }); W[1].forEach((h, i) => eq(C.cachedCalls(i + 1), h[0], 'cached calls ' + (i + 1)));
eq(W[1][29], [59, 28], 'the numbers in the Big Picture'); eq(C.ways(30), 1346269, 'ways(30)'); eq(C.calls(30), 2692537, 'calls(30)'); eq(C.calls(5), 15, 'five stairs, 15 calls'); eq(C.paper(C.calls(30)).m, 4.08, 'four metres', .01); eq(C.paper(C.calls(40)).m, 502, 'taller than the Eiffel Tower', 1);
eq(C.ways(4), 5, 'five ways for four stairs'); eq(67944 / .52, 130000, 'a factor of about 130,000', 1000);
/* names */
const names = py(`out=[]
for loc in ("none","before","after"):
  for ar in (1,0):
    for mo in (1,0):
      src="def outer():\\n"+("  x='around'\\n" if ar else "")+"  def inner():\\n"+("    x='local'\\n" if loc=="before" else "")+"    r=x\\n"+("    x='local'\\n" if loc=="after" else "")+"    return r\\n  return inner()\\n"+("x='module'\\n" if mo else "")
      g={}; exec(src,g)
      try: v=g["outer"]()
      except Exception as e: v=type(e).__name__
      out.append([loc,ar,mo,v])
print(json.dumps(out))`);
names.forEach(([l, a, m, v]) => eq(C.lookup({ local: l, around: a, module: m }).v, v, `x: ${l} ${a} ${m}`));
eq(C.lambdas('late', 3), [2, 2, 2], 'late binding'); eq(C.lambdas('now', 3), [0, 1, 2], 'default value');
/* match */
eq(py(`def f(v):
  match v:
    case []: return 0
    case [x]: return 1
    case [first,*rest]: return 2
    case {"type":t}: return 3
    case int(n): return 4
    case _: return 5
print(json.dumps([f(v) for v in ([],[7],[7,8,9],{"type":"cat","age":3},{"age":3},42,"hi")]))`), [[], [7], [7, 8, 9], { type: 'cat', age: 3 }, { age: 3 }, 42, 'hi'].map(C.match), 'the cases');
/* decorators */
const D = py(`bold=lambda f: lambda: "**"+f()+"**"
shout=lambda f: lambda: f().upper()+"!"
tag=lambda f: lambda: "<"+f()+">"
d=dict(bold=bold,shout=shout,tag=tag)
print(json.dumps([[a,b,d[a](d[b](lambda:"hello"))()] for a in d for b in d]))`);
D.forEach(([a, b, s]) => eq(C.stack([a, b], 'hello')[1].s, s, `@${a} @${b}`));
/* attribute lookup */
const A = py(`class Dat:
  def __get__(s,o,t): return "class"
  def __set__(s,o,v): pass
class Non:
  def __get__(s,o,t): return "class"
out=[]
for k,v in (("data",Dat()),("nondata",Non()),("plain","class"),("none",None)):
  for i in (1,0):
    K=type("K",(),{} if k=="none" else {"x":v}); o=K()
    if i: o.__dict__["x"]="instance"
    out.append([k,i,getattr(o,"x","none")])
print(json.dumps(out))`); A.forEach(([k, i, v]) => eq(C.attr(k, !!i).by, v, `obj.x: ${k} ${i}`));
/* order of the hooks */
eq(py(`log=[]
class M(type):
  @classmethod
  def __prepare__(m,*a): log.append(0); return {}
  def __new__(m,*a): log.append(2); return super().__new__(m,*a)
  def __init__(c,*a): log.append(5)
class F:
  def __set_name__(s,o,n): log.append(3)
class B:
  def __init_subclass__(c): log.append(4)
class X(B,metaclass=M):
  log.append(1); f=F()
print(json.dumps(log))`), [0, 1, 2, 3, 4, 5], 'the six hooks');
/* expression tree */
for (const a of '+-*') for (const b of '+-*') { const t = [a, 2, [b, 3, 4]], s = C.showx(t); eq(eval(s), C.evalx(t), 'written out: ' + s); }
eq(C.showx(['*', 2, ['+', 3, 4]]), '2 * (3 + 4)', 'brackets come back'); eq(C.showx(['-', 2, ['-', 3, 4]]), '2 - (3 - 4)', 'minus of minus');
/* variance */
eq(C.variance('out', 'Cat', 'Animal') && !C.variance('out', 'Animal', 'Cat') && C.variance('in', 'Animal', 'Cat') && !C.variance('in', 'Cat', 'Animal') && !C.variance('both', 'Cat', 'Animal') && C.variance('both', 'Cat', 'Cat'), true, 'variance');
/* queens */
for (const k of [4, 5, 6, 8]) { const a = C.queens(k, true), p = a[a.length - 1].p; eq(a[a.length - 1].k, 'done', 'queens ' + k); eq(p.every((c, i) => p.every((d, j) => i === j || (c !== d && Math.abs(c - d) !== Math.abs(i - j)))), true, 'no two see each other ' + k); }
eq(C.queens(8, true)[C.queens(8, true).length - 1].p, [0, 4, 7, 5, 2, 6, 1, 3], 'the well-known first solution');
/* coins */
eq(C.bestCoins([1, 3, 4], 6), [3, 3], 'two threes'); eq(C.greedyCoins([1, 3, 4], 6), [4, 1, 1], 'greedy'); eq(C.badAmounts([1, 5, 10, 25], 60).length + C.badAmounts([1, 2, 5, 10, 20, 50], 60).length, 0, 'good coins');
/* clothes */
{ const T = C.WEAR; let c = 0; const ks = Object.keys(T); (function go(d) { if (d.length === 8) { c++; return; } ks.filter(k => !d.includes(k)).forEach(k => { if (T[k].every(x => d.includes(x))) go([...d, k]); }); })([]); eq(C.orders(), c, 'orders'); }
/* the wrong program and the right one */
eq(C.kadane([3, -5, 4, 2], true), 6, 'fast'); eq(C.kadane([-3, -1], true), 0, 'its mistake'); eq(C.kadane([-3, -1], false), -1, 'repaired'); { let r = 1; for (let i = 0; i < 400; i++) { const a = []; for (let j = 0; j < 6; j++) { r = r * 16807 % 2147483647; a.push(r % 13 - 6); } eq(C.kadane(a, false), C.slowMax(a), 'agree'); if (C.kadane(a, true) !== C.slowMax(a)) eq(Math.max(...a) < 0, true, 'only when all are below zero'); } }
/* measured numbers are the ones in bench/RESULTS.md */
const R = read('bench/RESULTS.md'), figs = read('assets/js/figs.js'); eq(/ctypes[^\n]*299\.5/.test(R) && /\| 6\.1 /.test(R), true, 'ferry'); eq([C.ferry(1), C.ferry(1e6)].map(x => +x.toFixed(1)), [299.5, 6.1], 'both ends of the ferry');
for (const x of ['4832.2', '19.2', '251.3', '28.1', '5385.8']) eq(R.includes(x) && figs.includes(x), true, 'cost ' + x); eq(C.amdahl(.69, 10), 2.64, 'featurize', .01); eq(1 / (1 - .26), 1.35, 'parse', .01);
/* the Character Set */
const ch = JSON.parse(read('_data/chars.json')), nav = read('_data/nav.yml'); eq(ch.map(c => c.h), [...Array(95)].map((_, i) => i + 32), '95 characters in order'); eq(new Set(ch.map(c => c.n)).size, 95, 'names differ'); ch.forEach(c => { eq(nav.includes(`n: ${isNaN(+c.u) ? c.u : +c.u},`), true, 'chapter of ' + c.c); eq(c.w.length < 190 && c.n.length < 32, true, 'short: ' + c.c); });
{ const seen = new Set(ch.map(c => +c.u)); for (let i = 1; i < 23; i++) eq(seen.has(i), true, 'chapter ' + i + ' has a character'); }
console.log(bad ? bad + ' failed' : `${n} checks passed`); process.exit(bad ? 1 : 0);
