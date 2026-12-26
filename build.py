"""Build the public documentation site from the Markdown files.

Requires Python 3, Pandoc and lxml. No launcher source is needed.
Run: python3 build.py
"""
import html
import json
import re
import subprocess
from pathlib import Path
from lxml import html as lh

ROOT = Path(__file__).resolve().parent
PAGES = {
    "README.md": ("index.html", "Developer guide"),
    "examples.md": ("examples.html", "Worked examples"),
    "advanced.md": ("advanced.html", "Advanced concepts"),
    "api-reference.md": ("api-reference.html", "API reference"),
    "modpe.md": ("modpe.html", "ModPE compatibility"),
    "mcp.md": ("mcp.html", "MCP for AI assistants"),
}
search = []
fragments = {}
for source, (target, label) in PAGES.items():
    rendered = subprocess.check_output(
        ["pandoc", "--from=gfm", "--to=html5", "--no-highlight", str(ROOT / source)], text=True)
    fragment = lh.fragment_fromstring(rendered, create_parent="div")
    for link in fragment.xpath(".//a[@href]"):
        path, sep, anchor = link.get("href").partition("#")
        if path in PAGES:
            link.set("href", PAGES[path][0] + (sep + anchor if sep else ""))
    if source == "api-reference.md":
        namespace = ""
        for element in fragment:
            if element.tag == "h2":
                namespace = element.text_content()
            if element.tag == "table":
                for row in element.xpath(".//tbody/tr"):
                    cells = row.xpath("./td")
                    if len(cells) != 3:
                        continue
                    signature = cells[0].text_content().strip()
                    member = signature.split("(")[0]
                    full = member if namespace == "Globals" else namespace + "." + member
                    anchor = "method-" + re.sub(r"[^a-z0-9]+", "-", full.lower()).strip("-")
                    row.set("id", anchor)
                    a = lh.Element("a", href="#" + anchor, attrib={"class": "method-link", "aria-label": "Link to " + full})
                    a.text = "#"
                    cells[0].append(a)
                    search.append({"title": full, "detail": cells[2].text_content().strip(), "url": target + "#" + anchor, "kind": "API"})
    for heading in fragment.xpath(".//h2[@id] | .//h3[@id]"):
        search.append({"title": heading.text_content(), "detail": label, "url": target + "#" + heading.get("id"), "kind": "Guide"})
    search.append({"title": label, "detail": "Documentation", "url": target, "kind": "Guide"})
    fragments[source] = fragment

def link(url, label, active=False):
    return f'<a href="{html.escape(url)}"' + (' aria-current="page"' if active else '') + f'>{html.escape(label)}</a>'

def render_fragment(fragment):
    return "".join(lh.tostring(child, encoding="unicode", method="html") for child in fragment)

reference = fragments["api-reference.md"]
namespaces = [(h.get("id"), h.text_content()) for h in reference.xpath("./h2[@id]") if h.text_content() not in ("Reading the reference", "Namespace index")]
for source, (target, label) in PAGES.items():
    fragment = fragments[source]
    nav = "".join(link(file, name, file == target) for file, name in PAGES.values())
    namespace_nav = "".join(link("api-reference.html#" + anchor, name) for anchor, name in namespaces)
    heading_list = fragment.xpath(".//h2[@id]") if source != "api-reference.md" else fragment.xpath("./h2[@id]")[:2]
    toc = "".join(link("#" + h.get("id"), h.text_content()) for h in heading_list)
    raw = render_fragment(fragment)
    # HTML text content is generated only from the public Markdown pages.
    page = f"""<!doctype html>
<html lang="en" data-theme="dark">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Eclipse Launcher scripting API 3 documentation for Lua, Python and JavaScript.">
<title>{html.escape(label)} · Eclipse API Docs</title><link rel="stylesheet" href="assets/site.css">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><script src="assets/site.js" defer></script></head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="top"><button id="menu" class="icon-button" aria-label="Toggle navigation" aria-expanded="false">☰</button>
<a class="brand" href="index.html"><span class="eclipse-logo" aria-hidden="true"></span><span>Eclipse <b>API Docs</b></span></a>
<span class="version">API 3</span><button class="search-open" id="open-search" aria-label="Search documentation"><span>⌕</span> Search documentation <kbd>Ctrl K</kbd></button>
<button class="icon-button" id="theme" aria-label="Toggle color theme" title="Toggle color theme">◐</button>
<a class="repo" href="https://github.com/m4theuswtfkkj/eclipse-api-docs">GitHub ↗</a></header>
<div class="layout"><aside class="sidebar" id="sidebar" aria-label="Documentation navigation">
<p class="nav-title">Documentation</p><nav>{nav}</nav><details {'open' if source == 'api-reference.md' else ''}><summary>API namespaces <span>{len(namespaces)}</span></summary><nav class="namespaces">{namespace_nav}</nav></details>
</aside><main id="content" tabindex="-1"><div class="breadcrumbs">Documentation <span>/</span> {html.escape(label)}</div>
{raw}<footer> ECLIPSE API 3 <span> · </span><a href="{source}">View Markdown</a><span> · </span><a href="https://github.com/m4theuswtfkkj/eclipse-api-docs">Documentation repository</a></footer></main>
<aside class="toc"><p class="nav-title">On this page</p><nav>{toc}</nav></aside></div>
<dialog id="search-dialog" aria-labelledby="search-label"><form method="dialog" class="search-top"><label id="search-label" for="search-input">Search documentation</label><button class="icon-button" aria-label="Close search">×</button></form><input type="search" id="search-input" placeholder="Search methods, namespaces, guides…" autocomplete="off"><div id="results" aria-live="polite"></div></dialog>
</body></html>"""
    (ROOT / target).write_text(page, encoding="utf-8")
(ROOT / "assets/search.json").write_text(json.dumps(search, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
assert sum(item["kind"] == "API" for item in search) == 792
print(f"Built {len(PAGES)} pages and {len(search)} searchable entries.")
