#!/usr/bin/env python3
"""The Character Set: 95 printable characters, one idea each.

    python3 tools/make_chars.py          # run every example, write _data/chars.json
    python3 tools/make_chars.py --check  # exit 1 if an example prints something else now (CPython 3.13)

Each entry: character | name | chapter | what it is | setup (may be empty) | expression.  The result is repr() of the expression.
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
R = [
(" ", "Indentation", "01", "Spaces at the start of a line are grammar. The tokenizer turns them into INDENT and DEDENT.", "import io, tokenize\ntext = 'if a:\\n  b\\n'\nnames = tokenize.tok_name", "[names[t.type] for t in tokenize.generate_tokens(io.StringIO(text).readline)][4:7]"),
("!", "Not the same", "02", "Not equal compares values. “Is not” compares things. A name can be equal to a twin and still be another.", "a, b = [1, 2], [1, 2]", "a != b, a is not b"),
('"', "Text", "02", "A string never changes. Every method hands back a new one, and all old names still see the old text.", "s = 'abc'; t = s.upper()", "s, t"),
("#", "Comment", "01", "The tokenizer drops it. No comment ever reaches the bytecode.", "a = compile('x = 1  # why', '', 'exec'); b = compile('x = 1', '', 'exec')", "a.co_code == b.co_code"),
("$", "What does it cost?", "13", "Python has no use for this key. Here it stands for the question before all others: how does the work grow?", "", "[n * (n - 1) // 2 for n in (10, 20, 40)]"),
("%", "Remainder", "19", "Wraps round. A dict finds the first shelf to look at in this way, and a ring buffer never runs out.", "", "[i % 4 for i in range(7)], -1 % 4"),
("&", "Bitmask", "20", "A whole number is a set of small numbers. One “and” gives what two sets share.", "", "bin(0b1101 & 0b1011), 12 & -12"),
("'", "Code as text", "12", "Between quotes a program is only text. Something has to compile it before it runs.", "", "eval('2 * 21')"),
("(", "Where to put the brackets", "16", "The order of a chain of products changes the work and not the result. A table over all stretches finds the best.", "", "10*100*5 + 10*5*50, 100*5*50 + 10*100*50"),
(")", "Return", "01", "A call makes a frame with room for its names. At the return the frame is gone, unless somebody kept it.", "def f(x):\n    y = x + 1\n    return y", "f(41), f.__code__.co_varnames"),
("*", "Unpack", "05", "Takes things out of anything that can be walked through, one by one.", "first, *rest = 'loop'", "first, rest, [*range(3), *'ab']"),
("+", "Who does the adding?", "04", "The left side is asked first. If it says NotImplemented, the right side gets its turn.", "", "(1).__add__(1.5), (1.5).__radd__(1), 1 + 1.5"),
(",", "Tuple", "06", "The comma makes it, not the brackets. It cannot change, so it can be a key.", "", "type((1)).__name__, type((1,)).__name__, {(0, 1): 'ok'}[0, 1]"),
("-", "Minus one is all ones", "20", "Python numbers behave as if they had endless sign bits. Mask them to see a machine word.", "", "-1 & 0xFF, ~5, -7 // 2"),
(".", "The dot", "04", "A search with fixed steps: class, own pocket, class again. Methods, property and super() all hook into it.", "", "[c.__name__ for c in bool.__mro__]"),
("/", "Divide and conquer", "14", "Split, solve the parts, join. The master theorem says which of the three costs most.", "import math", "math.ceil(math.log2(1_000_000)), round(8 * math.log2(8))"),
("0", "Base case", "14", "The smallest question, answered by hand. An empty sum is 0, an empty product is 1.", "import math", "sum([]), math.prod([]), all([])"),
("1", "Constant, on average", "13", "Appending is cheap because the list grows by a share of itself, and so rarely moves.", "import sys\nxs, caps = [], []\nfor i in range(40):\n    xs.append(i); c = (sys.getsizeof(xs) - 56) // 8\n    if c not in caps: caps.append(c)", "caps"),
("2", "Binary search", "14", "Halve what is left. A million needs twenty questions.", "import bisect", "bisect.bisect_left([1, 3, 5, 7, 9], 6), (10**6).bit_length()"),
("3", "Subsets of subsets", "20", "Each thing is out, in the big set, or in both. Three choices each, so all pairs together are 3 to the n.", "", "sum(2 ** m.bit_count() for m in range(2 ** 5)), 3 ** 5"),
("4", "Four bytes", "20", "One small float: a sign, eight bits for the size, 23 for the digits. 0.1 does not fit exactly.", "import struct", "struct.pack('>f', 0.1).hex(), struct.unpack('>f', struct.pack('>f', 0.1))[0]"),
("5", "The numbers kept in stock", "02", "CPython makes −5 to 256 once and reuses them. That is why “is” seems to work on small numbers.", "", "int('256') is int('256'), int('257') is int('257')"),
("6", "When a dict moves", "19", "At two thirds full a dict takes a table twice as large. These are the sizes at which it moves.", "import sys\nd, moves, last = {}, [], sys.getsizeof({})\nfor i in range(100):\n    d[i] = 0\n    if sys.getsizeof(d) != last: last = sys.getsizeof(d); moves.append(len(d))", "moves"),
("7", "Seven fields", "15", "State, step, start, order, answer, cost, way back. Fill in all seven before you write a line.", "ways = [1, 1]\nfor n in range(2, 9): ways.append(ways[n-1] + ways[n-2])", "ways"),
("8", "Backtracking", "14", "Eight queens. Set one, go on, take it back. Do not follow a path that is already lost.", "def q(r, c, a, b):\n    return 1 if r == 8 else sum(q(r+1, c|{i}, a|{r+i}, b|{r-i}) for i in range(8) if i not in c and r+i not in a and r-i not in b)", "q(0, frozenset(), frozenset(), frozenset())"),
("9", "Where the time goes", "21", "Make nine tenths of a program ten times as fast, and the whole is five times as fast. Measure first.", "", "round(1 / (0.1 + 0.9 / 10), 2)"),
(":", "What fits", "07", "After the colon you say what you expect. A Protocol asks what a thing can do, not what it is called.", "from typing import Protocol, runtime_checkable\n@runtime_checkable\nclass HasLen(Protocol):\n    def __len__(self) -> int: ...", "isinstance([], HasLen), isinstance(3, HasLen)"),
(";", "One at a time", "08", "The GIL lets one thread run bytecode at a time. But x += 1 is several orders, and nothing promises that they stay together.", "import dis", "[i.opname for i in dis.get_instructions(compile('x += 1', '', 'exec'))][1:5]"),
("<", "The only question sort asks", "19", "Sorting needs nothing but “less than”. A list that is already in order needs one look per neighbour.", "n = 0\nclass C(int):\n    def __lt__(self, o):\n        global n; n += 1; return int(self) < int(o)\nsorted(map(C, range(1000)))", "n"),
("=", "A name for a thing", "02", "Assignment ties a name to a thing. It never copies. Two names may be tied to one thing.", "a = b = []\na.append(1)", "b, a is b"),
(">", "Shift", "20", "Move all bits at once. With one shift per coin you learn every sum that can be paid.", "reach = 1\nfor coin in (3, 5, 9): reach |= reach << coin", "[s for s in range(18) if reach >> s & 1]"),
("?", "Ask the program", "12", "Another key without a job in Python. The module inspect answers instead: what does this take, where is it from?", "import inspect", "str(inspect.signature(sorted))"),
("@", "Decorator", "09", "One line on top. The function goes in, another comes out under the same name.", "def twice(f): return lambda x: f(f(x))\n@twice\ndef add3(x): return x + 3", "add3(10)"),
("A", "Adjacency list", "18", "A graph is a dict from each dot to its neighbours. Most walks need no more.", "g = {'a': ['b', 'c'], 'b': ['c'], 'c': []}", "sum(map(len, g.values())), g['a']"),
("B", "Breadth first", "18", "Ring by ring, like water spreading. The first time you arrive is the shortest way.", "from collections import deque\ng = {1: [2, 3], 2: [4], 3: [4], 4: [5], 5: []}; d = {1: 0}; q = deque([1])\nwhile q:\n    v = q.popleft()\n    for w in g[v]:\n        if w not in d: d[w] = d[v] + 1; q.append(w)", "d"),
("C", "Coins", "15", "The fewest coins for every amount, built up from the amount one coin smaller.", "best = [0]\nfor a in range(1, 7): best.append(1 + min(best[a-c] for c in (1, 3, 4) if c <= a))", "best"),
("D", "Dijkstra", "18", "Always go on from the nearest dot you have not finished. Works as long as no road has a negative length.", "import heapq\ng = {'a': {'b': 4, 'c': 1}, 'b': {}, 'c': {'b': 2}}; d = {}; q = [(0, 'a')]\nwhile q:\n    k, v = heapq.heappop(q)\n    if v not in d:\n        d[v] = k\n        for w, x in g[v].items(): heapq.heappush(q, (k + x, w))", "d"),
("E", "Edit distance", "16", "How many letters to change, add or drop. The word error rate of speech recognition is the same table.", "def e(a, b):\n    r = list(range(len(b) + 1))\n    for i, x in enumerate(a, 1):\n        p, r[0] = r[0], i\n        for j, y in enumerate(b, 1): p, r[j] = r[j], min(r[j] + 1, r[j-1] + 1, p + (x != y))\n    return r[-1]", "e('kitten', 'sitting')"),
("F", "Fibonacci, twice over", "15", "The plain recursion asks the same small questions millions of times. Write the answers down and it is over at once.", "calls = [1, 1]\nfor n in range(2, 31): calls.append(1 + calls[n-1] + calls[n-2])", "calls[30]"),
("G", "Greedy", "17", "Take the film that ends first, then the next that fits. A swap argument proves that this is never worse.", "end, seen = 0, []\nfor a, b in sorted([(1, 4), (3, 5), (0, 6), (5, 7), (6, 8), (8, 9)], key=lambda x: x[1]):\n    if a >= end: seen.append((a, b)); end = b", "seen"),
("H", "Huffman", "17", "Join the two rarest, again and again. Common letters end up with short codes.", "import heapq\nq = [(5, 'a'), (2, 'b'), (1, 'c'), (1, 'd')]; heapq.heapify(q); depth = dict.fromkeys('abcd', 0)\nwhile len(q) > 1:\n    (m, s), (n, t) = heapq.heappop(q), heapq.heappop(q)\n    for c in s + t: depth[c] += 1\n    heapq.heappush(q, (m + n, s + t))", "depth"),
("I", "Import", "12", "Looks in a dict of loaded modules first. Only then does it search, and hooks can change where.", "import sys, json", "'json' in sys.modules, sys.modules['json'] is json"),
("J", "Join", "21", "Collect the pieces, then join them once. Adding to a string may copy it every time.", "", "'-'.join(str(i) for i in range(5))"),
("K", "Knapsack", "15", "One row, filled from the right: each thing goes in once. Filled from the left, as often as you like.", "best = [0] * 11\nfor w, v in ((5, 60), (4, 50), (6, 70)):\n    for c in range(10, w - 1, -1): best[c] = max(best[c], best[c-w] + v)", "best[10]"),
("L", "Longest rising row", "16", "Keep the smallest possible end for every length. Binary search finds the place.", "from bisect import bisect_left\ntails = []\nfor x in (10, 9, 2, 5, 3, 7, 101, 18):\n    i = bisect_left(tails, x); tails[i:i+1] = [x]", "len(tails)"),
("M", "Merge", "14", "Two sorted rows become one in a single walk. Merge sort is this, all the way down.", "import heapq", "list(heapq.merge([1, 4, 9], [2, 3, 10]))"),
("N", "No fast way known", "13", "For some problems nobody has found a method that does not explode. Learn to recognise them early.", "import math", "[math.factorial(n) for n in (5, 10, 15)]"),
("O", "Big O", "13", "What is left when you ignore machines and constants: how the work grows with the size.", "", "[(n, n * n, 2 ** n) for n in (4, 8, 16)]"),
("P", "Prefix sums", "19", "Add up once from the left. After that any stretch is one subtraction.", "from itertools import accumulate\np = [0, *accumulate([3, 1, 4, 1, 5, 9])]", "p, p[5] - p[2]"),
("Q", "Quickselect", "14", "You want the middle value, not a sorted list. Split, and go on in one half only.", "def pick(xs, k):\n    p = xs[len(xs) // 2]; lo = [x for x in xs if x < p]; eq = xs.count(p)\n    return pick(lo, k) if k < len(lo) else p if k < len(lo) + eq else pick([x for x in xs if x > p], k - len(lo) - eq)", "pick([9, 1, 8, 2, 7, 3, 5], 3)"),
("R", "Recursion", "14", "A function that asks itself something smaller. Python stops you after a thousand open calls.", "def up(n): return 0 if n == 0 else 1 + up(n - 1)\ntry: up(10**5); r = 'fine'\nexcept RecursionError as e: r = type(e).__name__", "up(500), r"),
("S", "Stack that only rises", "19", "For every day, how long until a warmer one? Keep the days still waiting for an answer.", "t = [30, 28, 29, 27, 31]; wait = [0] * 5; st = []\nfor i, x in enumerate(t):\n    while st and t[st[-1]] < x: j = st.pop(); wait[j] = i - j\n    st.append(i)", "wait"),
("T", "Topological order", "18", "Socks before shoes. An order in which nothing comes before what it needs; backpropagation walks it in reverse.", "from graphlib import TopologicalSorter", "[*TopologicalSorter({'shoes': ['socks', 'trousers'], 'coat': ['shoes']}).static_order()]"),
("U", "Union-find", "18", "Who belongs together? Each group has a chief. Joining two groups means one chief follows the other.", "p = list(range(6))\ndef find(x):\n    while p[x] != x: p[x] = p[p[x]]; x = p[x]\n    return x\nfor a, b in ((0, 1), (1, 2), (4, 5)): p[find(a)] = find(b)", "find(0) == find(2), find(0) == find(4)"),
("V", "Viterbi", "16", "The most likely path through hidden states. A table with one column per moment.", "up = {('r','r'): .7, ('r','s'): .3, ('s','r'): .4, ('s','s'): .6}; see = {'r': .9, 's': .2}\np = {'r': (.45, 'r'), 's': (.1, 's')}\nfor _ in range(2): p = {b: max((p[a][0] * up[a, b] * see[b], p[a][1] + b) for a in 'rs') for b in 'rs'}", "max(p.values())[1]"),
("W", "Window", "19", "Two fingers on the row. Both only move to the right, so the work is one walk.", "s, seen, a, best = 'abcabcbb', {}, 0, 0\nfor i, c in enumerate(s): a = max(a, seen.get(c, -1) + 1); seen[c] = i; best = max(best, i - a + 1)", "best"),
("X", "Exclusive or", "20", "The same number twice cancels. What is left is the one that came alone.", "from functools import reduce\nfrom operator import xor", "reduce(xor, [4, 1, 2, 1, 2])"),
("Y", "Yes or no?", "14", "If “is ten enough?” is easy to answer, search for the smallest yes by halving.", "import bisect\nboxes = [3, 2, 2, 4, 1, 4]\ndef days(cap):\n    n, load = 1, 0\n    for b in boxes:\n        if load + b > cap: n, load = n + 1, 0\n        load += b\n    return n", "4 + bisect.bisect_left(range(4, 17), True, key=lambda c: days(c) <= 3)"),
("Z", "Zobrist", "20", "A fingerprint for a set: xor one random number per member. Adding and removing are the same step.", "import random\nr = random.Random(0); z = {k: r.getrandbits(16) for k in 'abc'}", "z['a'] ^ z['b'] ^ z['c'] == z['c'] ^ z['a'] ^ z['b']"),
("[", "List", "19", "A row of arrows in memory. The end and any index are cheap. The front is not.", "import sys", "sys.getsizeof([0] * 1000) - sys.getsizeof([])"),
("\\", "Leave one out", "16", "The best tour through a set ends somewhere. Leave that place out and you have a smaller set. That is Held and Karp.", "import math", "[(math.factorial(n - 1), n * n * 2 ** n) for n in (10, 20)]"),
("]", "The end is not included", "14", "From a up to b, without b. Lengths are then a subtraction, and halves fit without a gap.", "", "len(range(3, 7)), 'python'[:2] + 'python'[2:]"),
("^", "Not a power", "20", "In mathematics this is a power. In Python it means either, but not both.", "", "2 ^ 3, 2 ** 3, {1, 2} ^ {2, 3}"),
("_", "Two underscores", "04", "Names that Python itself calls. It looks for them on the class, never on the thing.", "class Box: pass\nb = Box(); b.__len__ = lambda: 3\ntry: r = len(b)\nexcept TypeError as e: r = type(e).__name__", "r"),
("`", "The key that retired", "D", "In Python 2 it was short for repr(). Python 3 dropped it. Languages forget as well as learn.", "", "repr('a')"),
("a", "The tree of a program", "12", "Your code as branches. Read it, swap one, and compile the result.", "import ast\nt = ast.parse('a + b * c', mode='eval')\nt.body.op = ast.Sub()", "ast.unparse(t), type(t.body.right.op).__name__"),
("b", "Bytecode", "01", "The small orders that Python really follows. They change with every version.", "import dis", "[i.opname for i in dis.get_instructions(lambda x: x + 1)]"),
("c", "Closure", "03", "A function that remembers a variable, not its value. That is why these three all say 2.", "", "[f() for f in [lambda: i for i in range(3)]]"),
("d", "Descriptor", "10", "A thing in a class that answers when its name is read. Property and methods are made of it.", "class Ten:\n    def __get__(self, obj, cls): return 10\nclass A: x = Ten()", "A().x"),
("e", "Exception", "05", "Climbs up through the callers until somebody catches it. Trying is free, failing is not.", "log = []\ntry:\n    try: {}['k']\n    finally: log.append('tidy up')\nexcept KeyError as e: log.append(repr(e))", "log"),
("f", "A function is a thing", "06", "You can pass it, keep it, and hand it to max(). The honest ones change nothing.", "", "max(['bb', 'a', 'ccc'], key=len), sorted([3, -4, 1], key=abs)"),
("g", "Generator", "05", "A function that hands out one value and sleeps. A billion numbers in a few hundred bytes.", "g = (n * n for n in range(10**9))", "next(g), next(g), next(g)"),
("h", "Heap", "19", "A tree inside a list. The smallest is always at the front.", "import heapq\nh = [5, 2, 8, 1, 9]; heapq.heapify(h)", "h[0], heapq.nsmallest(3, h)"),
("i", "Told of every child", "11", "__init_subclass__ runs when somebody inherits. For a list of all kinds, you need no more.", "kinds = []\nclass Shape:\n    def __init_subclass__(cls): kinds.append(cls.__name__)\nclass Circle(Shape): pass\nclass Square(Shape): pass", "kinds"),
("j", "A job for another process", "08", "Another process has its own memory, so everything is packed and sent. Not everything can be packed.", "import pickle\ntry: pickle.dumps(lambda: 1); r = 'packed'\nexcept Exception as e: r = 'cannot be packed'", "pickle.loads(pickle.dumps([1, 2])), r"),
("k", "Key", "04", "Things that are equal must have the same hash. 1, 1.0 and True are one key.", "", "{1: 'a', 1.0: 'b', True: 'c'}"),
("l", "Local", "03", "One assignment anywhere makes a name local everywhere in the function.", "x = 1\ndef f():\n    y = x\n    x = 2\ntry: f()\nexcept UnboundLocalError as e: r = type(e).__name__", "r"),
("m", "Metaclass", "11", "The class of a class. Calling it makes a class, with no class statement at all.", "P = type('Point', (), {'x': 1})", "P().x, type(P).__name__"),
("n", "Made once, shared by all", "02", "A default value is made when the function is made. A list there is one list for every call.", "def f(x, xs=[]): xs.append(x); return xs", "f(1) is f(2), f(3)"),
("o", "Object", "02", "Every thing carries a count, a type and a value. Even a one takes 28 bytes.", "import sys", "sys.getsizeof(1), sys.getsizeof(2 ** 100)"),
("p", "Pattern", "06", "Says what a thing should look like, and takes it apart in the same line.", "def area(s):\n    match s:\n        case ('circle', r): return 3 * r * r\n        case ('box', a, b): return a * b", "area(('box', 2, 5)), area(('circle', 2))"),
("q", "The queue of the ready", "08", "One thread, many waits. The event loop runs whoever is ready, until the next await.", "import asyncio\nlog = []\nasync def t(n):\n    for i in range(2): log.append(f'{n}{i}'); await asyncio.sleep(0)\nasync def main(): await asyncio.gather(t('a'), t('b'))\nasyncio.run(main())", "log"),
("r", "Reference count", "02", "How many names are tied to a thing. At zero it goes, at once. Only rings have to wait for the collector.", "import weakref\nclass T: pass\nt = T(); w = weakref.ref(t); before = w() is not None\ndel t", "before, w()"),
("s", "Super", "04", "Not “my parent”, but “the next in line”. The line depends on the object.", "class A:\n    def go(self): return 'A'\nclass B(A):\n    def go(self): return 'B' + super().go()\nclass C(A):\n    def go(self): return 'C' + super().go()\nclass D(B, C):\n    def go(self): return 'D' + super().go()", "D().go(), B().go()"),
("t", "Types", "07", "A note for a checker. Python keeps it and does not act on it.", "def double(x: int) -> int: return x * 2", "double('ab'), double.__annotations__['x'].__name__"),
("u", "Micro-benchmark", "21", "Run it a million times, several times over, and take the best. One run tells you nothing.", "import timeit\nr = timeit.repeat('x + 1', 'x = 5', number=1000, repeat=5)", "len(r), min(r) > 0"),
("v", "Variance", "07", "A list of cats is not a list of animals: somebody might put a dog in.", "cats: list = ['Tom']\ndef adopt(animals): animals.append('Rex the dog')\nadopt(cats)", "cats"),
("w", "With", "05", "Tidies up on the way out, whatever happens inside.", "from contextlib import contextmanager\nlog = []\n@contextmanager\ndef door():\n    log.append('open')\n    try: yield\n    finally: log.append('shut')\ntry:\n    with door(): 1 / 0\nexcept ZeroDivisionError: log.append('caught')", "log"),
("x", "Code that writes code", "11", "A dataclass writes the text of a method and runs it with exec. So the result is as fast as if you had typed it.", "from dataclasses import dataclass\n@dataclass\nclass P: x: int; y: int = 0", "P(1), P(1) == P(1, 0)"),
("y", "Yield", "05", "The bookmark. It hands a value out, and send() can put one in.", "def total():\n    t = 0\n    while True: t += yield t\ng = total(); next(g)", "g.send(3), g.send(4)"),
("z", "Zero copies", "22", "Two views of the same memory. That is how arrays cross into fast code without being carried.", "b = bytearray(b'abcd'); m = memoryview(b)[1:3]; m[0] = 88", "b"),
("{", "Dict", "19", "A hash says on which shelf to look. Finding one in a million is as quick as finding one in ten.", "d = {n: n for n in range(10**6)}", "d[999_999], list({'b': 1, 'a': 2})"),
("|", "One or the other", "07", "In a type it means either. With two dicts it joins them, and the right one wins.", "", "isinstance(3, int | str), {'a': 1} | {'a': 2, 'b': 3}"),
("}", "Set", "19", "A dict without values. Asking “is it in there?” costs the same for ten and for a million.", "", "len({3, 1, 3, 1}), {1, 2, 3} & {2, 3, 4}"),
("~", "Turn every bit", "20", "Equals minus x minus one. So ~0 is the last place in a list, and ~1 the one before.", "", "~0, 'python'[~0], 'python'[~1]"),
]
def run(setup, expr):
    ns = {"__name__": "chars"}
    if setup: exec(setup, ns)
    return repr(eval(expr, ns))
out = [{"c": c, "h": ord(c), "n": n, "u": u, "w": w, "s": s, "x": x, "o": run(s, x)} for c, n, u, w, s, x in R]
assert [e["h"] for e in out] == list(range(32, 127)), "one entry for each printable character, in order"
t = json.dumps(out, ensure_ascii=False, indent=0) + "\n"
f = ROOT / "_data" / "chars.json"
if "--check" in sys.argv:
    old = json.loads(f.read_text(encoding="utf-8")); bad = [e["c"] for e, o in zip(out, old) if e != o]
    print("chars:", len(out), "examples run", "ok" if not bad else "CHANGED: " + " ".join(bad)); sys.exit(bool(bad))
f.write_text(t, encoding="utf-8"); print(len(out), "characters")
if "-v" in sys.argv:
    for e in out: print(e["c"], e["u"], e["x"][:60], "->", e["o"][:110])
