---
title: Programming, line by line
permalink: /
wide: true
bodyclass: is-home no-terms
scripts: [/assets/js/home.js]
---
<section class="ho wide">
<div class="ho-t">
<h1>Six lines of code, four metres of paper</h1>
<p>This program counts the ways to climb thirty stairs. Let it print one line whenever it asks itself a question, and the pile is taller than two people.</p>
<div class="lst" aria-label="The program"><ol>
<li class="add off" id="cacheLine"><code>@cache</code></li>
<li><code><b>def</b> ways(n):</code></li>
<li><code>    <b>if</b> n &lt; 2:</code></li>
<li><code>        <b>return</b> 1</code></li>
<li><code>    <b>return</b> ways(n-1) + ways(n-2)</code></li>
<li><code> </code></li>
<li><code>print(ways(<span id="hn">30</span>))</code></li>
</ol></div>
<p>Why? And how can one more line make the pile vanish? This guide answers both.</p>
<div class="go2"><a href="big_picture.html">Follow the six lines</a><a class="q" href="characters.html">95 ideas on 95 keys</a></div>
</div>
<div class="pap" id="paper"><noscript><p style="padding:2rem">The pile of paper needs JavaScript. The rest of the guide reads fine without it.</p></noscript></div>
</section>

<div class="idx wide">
{%- for g in site.data.nav %}{% if g.line > 0 or g.part contains 'Appendi' %}
<section class="l-{{ g.line }}"><h2>{{ g.part }}</h2><ul>
{%- for p in g.pages %}<li><a href="{{ p.url | remove_first: '/' }}.html"><b>{{ p.n }}</b><span>{{ p.title }}</span>{% if p.tease %}<em>{{ p.tease }}</em>{% endif %}</a></li>{% endfor -%}
</ul></section>
{%- endif %}{% endfor %}
</div>

## What you can rely on

Every Python example on these pages was run, and the page shows what came out. A program in the repository runs them all again and complains if one line has changed. Every timing comes from a script you can start yourself, and [the measurements](./bench/RESULTS.md) name the machine. Where Python changed between versions, the chapter says so, and [one table](./appendix_d_python_versions.md) collects the changes.

You should be able to write a small Python program already. Everything else is built up here: start with [the Big Picture](./big_picture.md), or with [the whole subject on one page](./00_grand_overview.md) if you prefer a map. All [thirty-eight labs](./labs.md) are also on one bench.

This guide has neighbours. For tools, tests and packaging see [Software](https://divine-benevolence.github.io/software/), for the shape of larger programs [Design Patterns](https://divine-benevolence.github.io/design-patterns/), and for interview practice [Code](https://divine-benevolence.github.io/code/).
