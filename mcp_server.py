# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp==1.29.0"]
# ///
"""Read-only MCP server for the public Eclipse API documentation."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

ROOT = Path(__file__).resolve().parent
SITE = "https://m4theuswtfkkj.github.io/eclipse-api-docs/"
PAGES = {
    "guide": ("README.md", "index.html", "Developer guide"),
    "reference": ("api-reference.md", "api-reference.html", "API reference"),
    "examples": ("examples.md", "examples.html", "Worked examples"),
    "advanced": ("advanced.md", "advanced.html", "Advanced concepts"),
    "modpe": ("modpe.md", "modpe.html", "ModPE compatibility"),
    "mcp": ("mcp.md", "mcp.html", "MCP setup"),
}

server = FastMCP(
    "Eclipse API Docs",
    instructions=(
        "Read-only public Eclipse API 3 documentation. Search first, then use "
        "get_api for exact method contracts and read_doc for complete examples. "
        "Cite the returned URLs; do not invent unsupported APIs. A documented "
        "method may be limited to local worlds or particular game versions."
    ),
    website_url=SITE,
)
READ_ONLY = ToolAnnotations(
    readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False
)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.casefold()).strip("-")


def page_key(value: str) -> str:
    value = value.strip().casefold()
    for key, (filename, html, _) in PAGES.items():
        if value in (key, filename.casefold(), html):
            return key
    raise ValueError("Unknown page. Use list_docs to select a public document.")


@lru_cache(maxsize=None)
def markdown(page: str) -> str:
    # Only these exact public files can be read. Parameters are never paths.
    return (ROOT / PAGES[page][0]).read_text(encoding="utf-8")


@lru_cache(maxsize=1)
def site_index() -> list[dict]:
    return json.loads((ROOT / "assets/search.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=None)
def sections(page: str) -> list[dict]:
    source = markdown(page)
    headings = []
    fenced = False
    offset = 0
    for line in source.splitlines(keepends=True):
        if re.match(r"^\s*(?:```|~~~)", line):
            fenced = not fenced
        match = re.match(r"^(#{2,3}) (.+?)\s*$", line) if not fenced else None
        if match:
            headings.append((offset, len(match[1]), match[2]))
        offset += len(line)
    page_html = PAGES[page][1]
    anchors = {}
    for item in site_index():
        url = item["url"]
        if item["kind"] == "Guide" and url.startswith(page_html + "#"):
            anchors.setdefault(item["title"], []).append(url)
    result = []
    for i, (start, level, title) in enumerate(headings):
        end = next(
            (pos for pos, other_level, _ in headings[i + 1:] if other_level <= level),
            len(source),
        )
        possible = anchors.get(title, [])
        href = possible.pop(0) if possible else page_html + "#" + slug(title)
        result.append({
            "title": title, "anchor": href.partition("#")[2],
            "url": SITE + href, "text": source[start:end].strip(),
        })
    return result


@lru_cache(maxsize=1)
def methods() -> dict[str, dict]:
    namespace = ""
    index = {}
    for line in markdown("reference").splitlines():
        if line.startswith("## "):
            namespace = line[3:].strip()
        match = re.fullmatch(r"\| `([^`]+)` \| (.*?) \| (.*?) \|", line)
        if not match:
            continue
        signature, returns, description = match.groups()
        member = signature.split("(", 1)[0]
        name = member if namespace == "Globals" else namespace + "." + member
        index[name.casefold()] = {
            "name": name, "namespace": namespace,
            "signature": signature if namespace == "Globals" else namespace + "." + signature,
            "returns": returns, "description": description,
            "url": SITE + "api-reference.html#method-" + slug(name),
        }
    return index


STOP = {"a", "an", "the", "to", "for", "how", "do", "i", "in", "of", "on", "and", "with", "can", "is", "it"}


def tokens(value: str) -> set[str]:
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", value)
    return {word for word in re.findall(r"[a-z0-9]+", value.casefold()) if word not in STOP}


def score(query: str, title: str, detail: str) -> int:
    query = query.strip()
    q = query.casefold()
    title_lower = title.casefold()
    terms = tokens(query)
    title_words, body_words = tokens(title), tokens(detail)
    result = 8 * len(terms & title_words) + 2 * len(terms & body_words)
    if q == title_lower:
        result += 100
    elif q in title_lower:
        result += 30
    elif q in detail.casefold():
        result += 12
    return result


@server.tool(annotations=READ_ONLY)
def list_docs() -> list[dict]:
    """List the public documentation pages, section names and source URLs."""
    return [
        {"page": key, "title": title, "url": SITE + html,
         "sections": [{"title": s["title"], "anchor": s["anchor"]} for s in sections(key)]}
        for key, (_, html, title) in PAGES.items()
    ]


@server.tool(annotations=READ_ONLY)
def search_docs(query: str, limit: int = 10) -> list[dict]:
    """Search public API names, signatures, restrictions and guide content. Returns source links."""
    query = query.strip()
    if not query or len(query) > 300:
        raise ValueError("Provide a search query between 1 and 300 characters.")
    limit = max(1, min(limit, 30))
    results = []
    for method in methods().values():
        relevance = score(query, method["name"], method["signature"] + " " + method["description"])
        if relevance:
            results.append((relevance + 1, {"kind": "API", **method}))
    for key, (_, _, label) in PAGES.items():
        for section in sections(key):
            relevance = score(query, section["title"], section["text"])
            if relevance:
                results.append((relevance, {
                    "kind": "guide", "page": key, "title": section["title"],
                    "description": section["text"][:400], "url": section["url"],
                    "document": label, "section": section["anchor"],
                }))
    results.sort(key=lambda item: (-item[0], item[1].get("name", item[1].get("title", ""))))
    return [item for _, item in results[:limit]]


@server.tool(annotations=READ_ONLY)
def get_api(name: str) -> dict:
    """Look up a public API member by full name, e.g. Eclipse.player.getPos. Includes signature, return type, description and URL."""
    requested = name.strip().split("(", 1)[0].casefold()
    index = methods()
    exact = index.get(requested) or index.get("eclipse." + requested)
    if exact:
        return exact
    matches = [item for key, item in index.items() if key.endswith("." + requested)] if requested else []
    if len(matches) == 1:
        return matches[0]
    return {"found": False, "message": "No unique exact API match. Use a fully qualified name.",
            "suggestions": matches[:10] if matches else search_docs(name, 5)}


@server.tool(annotations=READ_ONLY)
def read_doc(page: str, section: str = "", offset: int = 0, max_chars: int = 16000) -> dict:
    """Read Markdown from an allowed public page or heading. Use next_offset for long sections."""
    key = page_key(page)
    source = markdown(key)
    url = SITE + PAGES[key][1]
    if section:
        wanted = section.strip().lstrip("#").casefold()
        matches = [
            item for item in sections(key)
            if wanted in (item["anchor"].casefold(), item["title"].casefold())
        ]
        if len(matches) != 1:
            raise ValueError("Unknown or ambiguous section. Use list_docs for its exact anchor.")
        source, url = matches[0]["text"], matches[0]["url"]
    if offset < 0 or offset > len(source):
        raise ValueError("Offset must be within the selected document.")
    size = max(1, min(max_chars, 24000))
    end = min(offset + size, len(source))
    return {"page": key, "url": url, "markdown": source[offset:end],
            "offset": offset, "next_offset": end if end < len(source) else None,
            "total_chars": len(source)}


def register_resources() -> None:
    for page, (_, _, label) in PAGES.items():
        def make_reader(key: str):
            def resource() -> str:
                return markdown(key)
            return resource
        server.resource(
            f"eclipse://docs/{page}", name=label, mime_type="text/markdown",
            description="Public Eclipse API documentation: " + label,
        )(make_reader(page))


register_resources()

if __name__ == "__main__":
    server.run(transport="stdio")
