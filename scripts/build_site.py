#!/usr/bin/env python3
"""Build the static one-page site from data/resources.json.

Standard library only. Writes index.html at the repository root, which is what
GitHub Pages serves for a project site. Run from the repository root:

    python scripts/build_site.py

The prose below is site-only copy; the entry data comes from the JSON record so
the page stays in sync with the READMEs.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SECTIONS = [
    (
        "agents",
        "Agents & Applications",
        "From selecting a model for the first request to choosing how to correct a mask.",
        "Agents & Applications",
    ),
    (
        "harnesses",
        "Harnesses & Frameworks",
        "Reusable execution machinery: planning, code generation and tests, presets, traces, budgets, retries and evaluation splits.",
        "Harnesses & Frameworks",
    ),
    (
        "tools",
        "Tools & Integrations",
        "Backends, MCP servers, skills, plugins and fixed pipelines an agent can call. The host and the backend are the point.",
        "Tools & Integrations",
    ),
    (
        "evaluation",
        "Evaluation & Benchmarks",
        "What is measured matters: a script that runs, a model judging its own mask and accuracy against annotation are different things.",
        "Evaluation & Benchmarks",
    ),
    (
        "examples",
        "Examples & Tutorials",
        "Runnable walkthroughs. Each belongs to a project listed above; it is a way in, not a separate project.",
        "Examples & Tutorials",
    ),
    (
        "papers",
        "Papers & Surveys",
        "Research that directly informs segmentation agents. Where a project has a card, its paper is linked there instead.",
        "Papers & Surveys",
    ),
]

DECISIONS = {
    "tool": "Choose a tool",
    "target": "Identify the target",
    "prompt": "Revise the prompt",
    "mask": "Edit the mask",
}

PATTERNS = [
    (
        "Where the score comes from.",
        "The critic in ask-to-mask estimates quality. In LORE’s evaluation the policy receives Dice "
        "computed against a reference mask, so this evaluation assumes a label is available.",
    ),
    (
        "What the agent sees.",
        "nnInteractive Agent exposes 3D renders. ComfyUI Segmentation Agent shows numbered candidates. "
        "In ask-to-mask, a vision-language model critiques the generated mask.",
    ),
    (
        "What gets measured.",
        "MedSegAgent measures model selection, SegAgent evaluates mask overlap, and BIABench scores "
        "both the workflow and its result.",
    ),
    (
        "Coverage.",
        "Medical imaging accounts for six of the 13 agent entries and three of the ten tools. "
        "We have yet to verify an industrial inspection system with an inspectable tool loop.",
    ),
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def paper_link(entry: dict) -> str:
    for url in entry.get("evidence", []):
        if url != entry["url"] and any(
            host in url for host in ("arxiv.org", "aclanthology.org", "ieeexplore.ieee.org", "doi.org")
        ):
            return url
    return ""


def tags(entry: dict) -> str:
    values = []
    for group in ("domain", "prompt", "dim"):
        values.extend(entry["tags"].get(group, []))
    return "".join(f'<span class="tag">{esc(v)}</span>' for v in values)


def card(entry: dict) -> str:
    link = paper_link(entry)
    paper = f'<a class="paper" href="{esc(link)}">paper</a>' if link else ""
    domains = "|".join(entry["tags"]["domain"])
    decision = entry.get("decision", "")
    source = ""
    if decision:
        url = next(url for url in entry["evidence"] if "#L" in url)
        source = (
            f'<a class="source" href="{esc(url)}" aria-label="{esc(entry["name"])}: '
            f'{DECISIONS[decision]} in source code">{decision.title()} · source ↗</a>'
        )
    return f"""      <article class="card" data-domains="{esc(domains)}" data-decision="{esc(decision)}">
        <h3><a href="{esc(entry['url'])}">{esc(entry['name'])}</a> {paper}</h3>
        <p>{esc(entry['description_en'])}</p>
        <div class="tags">{tags(entry)}{source}</div>
      </article>
"""


def build() -> str:
    data = json.loads((ROOT / "data" / "resources.json").read_text(encoding="utf-8"))
    entries = data["entries"]
    domains = sorted({domain for entry in entries for domain in entry["tags"]["domain"]})
    parts: list[str] = []

    parts.append(
        """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome Agentic Segmentation</title>
<meta name="description" content="A curated list of agents, harnesses, tools and resources for agentic image segmentation.">
<style>
  :root {
    color-scheme: light dark;
    --bg: #ffffff;
    --fg: #0c2030;
    --muted: #475e70;
    --line: #cedbe1;
    --tint: #edf7f6;
    --accent: #066d68;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #091621;
      --fg: #f1f7fb;
      --muted: #afc2ce;
      --line: #314653;
      --tint: #163735;
      --accent: #79e4d1;
    }
  }
  * { box-sizing: border-box }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--fg);
    font: 16px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  }
  .wrap { max-width: 1120px; margin: auto; padding: 0 28px }
  a { color: var(--accent); text-underline-offset: 3px }
  a:hover { text-decoration: underline }
  :focus-visible { outline: 3px solid var(--accent); outline-offset: 3px }
  header, .heading, nav, .card h3 { display: flex; flex-wrap: wrap; align-items: center; gap: 12px }
  header, .heading { justify-content: space-between }
  header { padding: 32px 0 22px }
  h1, h2, h3 { margin: 0; line-height: 1.2; letter-spacing: -.025em }
  h1 { font-size: clamp(28px, 3.25vw, 38px); text-wrap: balance }
  nav { gap: 20px; font-size: 15px; font-weight: 600 }
  nav a, .card h3 a { color: var(--fg); text-decoration: none }
  nav a:hover, .card h3 a:hover { color: var(--accent) }
  figure { margin: 0 }
  .hero { display: block; width: 100%; height: auto }
  figcaption { margin: 10px auto 0; color: var(--muted); font-size: 15px; text-align: center }
  section { padding: 26px 0; border-top: 1px solid var(--line) }
  #browse { border: 0; padding-bottom: 20px }
  .heading { margin-bottom: 14px }
  h2 { font-size: 25px }
  .intro { margin: 6px 0 16px; color: var(--muted); max-width: 820px }
  .filters { display: grid; grid-template-columns: 2fr 1fr 1fr; gap: 10px }
  input, select {
    min-width: 0;
    padding: 11px 12px;
    border: 1px solid var(--line);
    border-radius: 7px;
    background: var(--bg);
    color: var(--fg);
    font: inherit;
  }
  button {
    font: inherit;
    background: none;
    padding: 0;
    border: none;
    color: var(--accent);
    cursor: pointer;
    text-decoration: underline;
    text-underline-offset: 3px;
  }
  .results { display: flex; gap: 14px; align-items: center; color: var(--muted); font-size: 14px }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(310px, 100%), 1fr)); gap: 16px }
  .card { border: 1px solid var(--line); border-radius: 10px; padding: 18px; display: flex; flex-direction: column }
  .card h3 { font-size: 19px; gap: 8px }
  .card .paper { font-size: 14px; font-weight: 500; color: var(--accent); text-decoration: underline }
  .card p { margin: 12px 0 18px; font-size: 15px; color: var(--muted); overflow-wrap: anywhere }
  .tags { display: flex; gap: 6px; flex-wrap: wrap; margin-top: auto }
  .tag { font-size: 13px; color: var(--accent); background: var(--tint); border-radius: 4px; padding: 2px 7px }
  ul.plain { padding-left: 20px }
  ul.plain li { margin-bottom: 10px }
  footer { border-top: 1px solid var(--line); padding: 28px 0 42px; color: var(--muted); font-size: 14px; overflow-wrap: anywhere }
  .source { font-size: 14px; margin-left: auto }
  #decisions { margin-top: 14px; scroll-margin-top: 16px }
  #decisions summary { cursor: pointer; color: var(--accent); font-weight: 600; width: fit-content }
  #decisions .intro { font-size: 14px; margin-bottom: 12px }
  .choices { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px }
  .choices button { border-radius: 10px; min-width: 0; overflow: hidden; background: #0c2030 }
  .choices img { display: block; width: 100%; height: auto }
  .choices button:hover { outline: 2px solid var(--accent); outline-offset: 2px }
  .choices button[aria-pressed="true"] { outline: 4px solid var(--accent); outline-offset: 2px }
  [hidden] { display: none }
  @media (max-width: 720px) {
    .wrap { padding: 0 16px }
    header { padding: 22px 0 16px; justify-content: center; text-align: center }
    nav { gap: 14px; font-size: 14px }
    figcaption { font-size: 14px; text-wrap: pretty }
    .choices { grid-template-columns: 1fr 1fr }
    .filters { grid-template-columns: 1fr 1fr; gap: 8px }
    input { grid-column: 1 / -1 }
    select { padding: 11px 6px; font-size: 14px }
    section { padding: 20px 0 }
    h2 { font-size: 22px }
  }
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>Awesome Agentic Segmentation</h1>
  <nav aria-label="Main">
    <a href="#browse">Browse</a>
    <a href="#decisions">Decisions</a>
    <a href="#patterns">Patterns</a>
    <a href="https://github.com/qingchenzhguang/awesome-agentic-segmentation">GitHub</a>
    <a lang="zh-CN" href="https://github.com/qingchenzhguang/awesome-agentic-segmentation/blob/main/README.zh-CN.md">中文</a>
  </nav>
</header>
<figure>
  <img class="hero" src="assets/hero.svg" width="1200" height="380" alt="A butterfly mask misses the lower right wing. A positive point there leads to a complete mask.">
  <figcaption>In this illustration, the agent adds a point on the missing wing and requests a new mask.</figcaption>
</figure>
<main>
<section id="browse">
  <div class="heading">
    <h2>Browse</h2>
    <div class="results">
      <span id="count" role="status"></span>
      <button type="button" id="clear" hidden>Clear filters</button>
    </div>
  </div>
  <div class="filters" hidden>
    <input id="q" type="search" placeholder="Search projects, tags or descriptions" aria-label="Search projects, tags or descriptions">
    <select id="domain" aria-label="Imaging domain">
      <option value="">All domains</option>
"""
    )
    for domain in domains:
        parts.append(f'      <option>{esc(domain)}</option>\n')
    parts.append(
        """    </select>
    <select id="role" aria-label="Resource type">
      <option value="">All types</option>
"""
    )
    for anchor, title, _, _ in SECTIONS:
        short_title = title.split(" & ")[0]
        parts.append(f'      <option value="{anchor}">{esc(short_title)}</option>\n')
    parts.append(
        """    </select>
  </div>
  <details id="decisions">
    <summary>Agent decisions<span id="selected"></span></summary>
    <p class="intro">Choose a decision to see matching agents. Each project shows one example from its source code.</p>
    <noscript><img class="hero" src="assets/decisions.svg" alt="Tool selection, target identification, prompt revisions and mask edits"></noscript>
    <div class="choices" hidden>
"""
    )
    for key, label in DECISIONS.items():
        parts.append(
            f'      <button type="button" data-value="{key}" aria-pressed="false" aria-label="{label}">'
            f'<img src="assets/decisions.svg#{key}" alt="" width="480" height="240"></button>\n'
        )
    parts.append(
        """    </div>
  </details>
  <p id="empty" hidden>No matching entries. Try a different term or clear the filters.</p>
</section>
"""
    )

    for anchor, title, intro, category in SECTIONS:
        rows = [entry for entry in entries if entry["category"] == category]
        parts.append(f'<section id="{anchor}" class="catalogue">\n<h2>{esc(title)}</h2>\n<p class="intro">{esc(intro)}</p>\n<div class="grid">\n')
        for entry in rows:
            parts.append(card(entry))
        parts.append("</div>\n")
        if anchor == "evaluation":
            parts.append(
                '<p class="intro" style="margin-top:24px">Benchmarks released inside listed projects:</p>\n<ul class="plain">\n'
            )
            for bench in data.get("embedded_benchmarks", []):
                parts.append(
                    f'<li><a href="{esc(bench["url"])}">{esc(bench["name"])}</a> — {esc(bench["measures"])} '
                    f'<span class="tag">{esc(bench["host_entry"])}</span></li>\n'
                )
            parts.append("</ul>\n")
        parts.append("</section>\n")

    parts.append('<section id="related">\n<h2>Related Resources</h2>\n<p class="intro">Useful, but outside the curation boundary.</p>\n<ul class="plain">\n')
    for item in data.get("related", []):
        parts.append(f'<li><a href="{esc(item["url"])}">{esc(item["name"])}</a> — {esc(item["why_en"])}</li>\n')
    parts.append("</ul>\n</section>\n")

    parts.append(
        """<section id="overview">
<h2>Overview</h2>
<p class="intro">In a feedback loop, an agent calls a segmentation tool, inspects the mask and decides whether to change the prompt, edit the mask or stop.</p>
<p class="intro">This guide also covers systems that choose a model before segmentation, along with tools, harnesses and benchmarks. Standalone models are in <a href="#related">Related Resources</a>.</p>
</section>
<section id="patterns">
<h2>Patterns</h2>
<ul class="plain">
"""
    )
    for lead, text in PATTERNS:
        parts.append(f"<li><strong>{esc(lead)}</strong> {esc(text)}</li>\n")
    parts.append("</ul>\n</section>\n")

    parts.append(
        """<section id="maintenance">
<h2>Maintenance</h2>
<p class="intro">The list is kept by reading, not by running. For each candidate: discover through GitHub and the linked awesome lists; read the project's own README and, where the entry claims a loop, the source files that implement it; then record the entry in <a href="https://github.com/qingchenzhguang/awesome-agentic-segmentation/blob/main/data/resources.json">data/resources.json</a>. Nothing is cloned, installed or executed.</p>
<p class="intro">Status and the last-checked date live in that JSON record rather than on every card, so the page stays readable; deprecated or paper-only entries say so in their description. The full list was reviewed on <strong>2026-11-05</strong>. We revisited the source code for all 13 agents on <strong>2026-12-14</strong>.</p>
</section>
"""
    )

    parts.append(
        """</main>
<footer>
<nav aria-label="More resources"><a href="#browse">Browse</a><a href="#overview">Overview</a><a href="#related">Related resources</a><a href="#maintenance">Maintenance</a></nav>
<p><strong>No licence has been chosen for this list.</strong> Every linked project keeps its own licence, which the reader must check before use. No third-party README, image, dataset or code is copied here. Nothing here is medical, safety or security advice.</p>
<p>Source: <a href="https://github.com/qingchenzhguang/awesome-agentic-segmentation">github.com/qingchenzhguang/awesome-agentic-segmentation</a> · data in <a href="https://github.com/qingchenzhguang/awesome-agentic-segmentation/blob/main/data/resources.json">data/resources.json</a></p>
</footer>
</div>
<script>
const input = document.getElementById('q');
const domain = document.getElementById('domain');
const role = document.getElementById('role');
const clear = document.getElementById('clear');
const sections = document.querySelectorAll('.catalogue');
const decisions = document.getElementById('decisions');
const choices = decisions.querySelectorAll('button');
let decision = '';
const cards = Array.from(document.querySelectorAll('.card'), card => ({
  node: card,
  type: card.closest('section').id,
  domains: card.dataset.domains.split('|'),
  text: Array.from(card.querySelectorAll('h3, p, .tag'), el => el.textContent).join(' ').toLowerCase()
}));

function update() {
  const query = input.value.trim().toLowerCase();
  const terms = query.split(/\\s+/);
  let shown = 0;
  for (const button of choices) {
    button.setAttribute('aria-pressed', button.dataset.value === decision);
  }
  const selected = decisions.querySelector('[aria-pressed="true"]');
  document.getElementById('selected').textContent = selected ? ' · ' + selected.getAttribute('aria-label') : '';
  for (const card of cards) {
    const match = (!role.value || role.value === card.type)
      && (!domain.value || card.domains.includes(domain.value))
      && (!decision || card.node.dataset.decision === decision)
      && terms.every(term => card.text.includes(term));
    card.node.hidden = !match;
    if (match) shown++;
  }
  for (const section of sections) {
    section.hidden = !section.querySelector('.card:not([hidden])');
  }
  document.getElementById('count').textContent = shown === cards.length
    ? shown + ' entries'
    : shown + ' of ' + cards.length;
  document.getElementById('empty').hidden = shown > 0;
  clear.hidden = !query && !role.value && !domain.value;
}

clear.addEventListener('click', () => {
  input.value = domain.value = role.value = decision = '';
  update();
  input.focus();
});
input.addEventListener('input', update);
domain.addEventListener('change', update);
role.addEventListener('change', () => {
  decision = '';
  update();
});
for (const button of choices) {
  button.addEventListener('click', () => {
    decision = decision === button.dataset.value ? '' : button.dataset.value;
    role.value = 'agents';
    update();
  });
}
function revealDecisions() {
  if (location.hash === '#decisions') decisions.open = true;
}
decisions.querySelector('.choices').hidden = false;
window.addEventListener('hashchange', revealDecisions);
document.querySelector('a[href="#decisions"]').addEventListener('click', () => {
  decisions.open = true;
});
revealDecisions();
document.querySelector('.filters').hidden = false;
update();
</script>
</body>
</html>
"""
    )
    return "".join(parts)


if __name__ == "__main__":
    output = ROOT / "index.html"
    output.write_text(build(), encoding="utf-8")
    print(f"wrote {output} ({output.stat().st_size} bytes)")
