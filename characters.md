---
title: The Character Set
dek: "The whole guide in 95 keys. Every character you can print stands for one idea, and every idea comes with an example that was run."
wide: true
bodyclass: no-terms
scripts: [/assets/js/chars.js]
ten: |
  A computer keeps letters as numbers. Capital A is 65, B is 66, and so on. Long ago people wrote down which number belongs to which letter, on a chart just like this one.

  On this chart every letter also has a job: it reminds you of something from this guide. The @ is a line that changes a function. The ? asks a program about itself. Press the first letter of your name and see what you get.
try: "Write your name with holes. Look up the seven bits of every letter on the chart and punch them into a strip of paper. Can a friend read it?"
---
<div class="cs wide"><script type="application/json">{"parts":{ {%- for g in site.data.nav %}{% if g.line > 0 and g.line < 7 %}"{{ g.line }}":{{ g.part | jsonify }},{% endif %}{% endfor -%} "0":"Older Python"},"pages":{ {%- for g in site.data.nav %}{% for p in g.pages %}{% if p.n %}"{{ p.n }}":[{{ p.url | jsonify }},{{ p.title | jsonify }},{{ g.line }}],{% endif %}{% endfor %}{% endfor -%} "":[]},"chars":{{ site.data.chars | jsonify }}}</script></div>

## How to read it

- **The chart is a real one.** This is ASCII, agreed on in 1963, and Python’s `ord()` still gives these numbers. The column gives the first three bits of a character and the row the last four. That is why `a` is exactly 32 more than `A`.
- **Every example was run.** The answer under the code was printed by CPython 3.13 when the page was made. Some of them surprise people who have used Python for years.
- **The strip of holes** is how characters were stored on paper tape. A hole is a one. The small holes in the middle only move the tape along.
- **To revise,** press a key, read the code, say what it will print, and only then look.

Three of the keys have no job in Python 3: `$`, `?` and the backtick. They are on the chart all the same, because every key has to be somewhere.
