"""
Wiki MCP Server
---------------
Exposes ~/wiki as an MCP server over StreamableHTTP on port 7771.
Both the HTML artifact (via fetch) and Hermes agents connect to this server.

Tools:
  wiki_list        - list all pages (with type, tags, confidence)
  wiki_read        - read a specific page by slug
  wiki_search      - full-text search across all pages
  wiki_write       - create or update a wiki page
  wiki_ingest      - fetch a URL and save to raw/, then summarize into wiki
  wiki_get_index   - return index.md content
  wiki_log         - append an entry to log.md
  wiki_open_questions - extract all open questions across all pages
"""

import json
import os
import re
import hashlib
import datetime
import urllib.request
import urllib.error
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

WIKI = Path(os.environ.get("WIKI_PATH", Path.home() / "wiki"))

mcp = FastMCP("wiki")


# ── Helpers ───────────────────────────────────────────────────────────────────

def _all_md_files():
    for section in ["entities", "concepts", "comparisons", "queries"]:
        d = WIKI / section
        if d.exists():
            yield from d.glob("*.md")


def _parse_frontmatter(text: str) -> tuple[dict, str]:
    """Split YAML frontmatter from body. Returns (meta_dict, body)."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fm = text[3:end].strip()
    body = text[end + 4:].strip()
    meta = {}
    for line in fm.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            raw = v.strip().strip('"').strip("'")
            # handle yaml lists like [a, b, c]
            if raw.startswith("[") and raw.endswith("]"):
                raw = [x.strip().strip('"').strip("'") for x in raw[1:-1].split(",") if x.strip()]
            meta[k.strip()] = raw
    return meta, body


def _slug_to_path(slug: str) -> Path | None:
    for section in ["entities", "concepts", "comparisons", "queries"]:
        p = WIKI / section / f"{slug}.md"
        if p.exists():
            return p
    return None


def _today() -> str:
    return datetime.date.today().isoformat()


def _append_log(action: str, subject: str):
    log_path = WIKI / "log.md"
    entry = f"\n## [{_today()}] {action} | {subject}\n"
    with open(log_path, "a") as f:
        f.write(entry)


# ── Tools ─────────────────────────────────────────────────────────────────────

@mcp.tool()
def wiki_list(type_filter: str = "") -> str:
    """
    List all wiki pages. Returns JSON array of {slug, title, type, tags, confidence}.
    Optionally filter by type: 'entity' or 'concept'.
    """
    pages = []
    for p in _all_md_files():
        text = p.read_text()
        meta, _ = _parse_frontmatter(text)
        t = meta.get("type", "")
        if type_filter and t != type_filter:
            continue
        pages.append({
            "slug": p.stem,
            "title": meta.get("title", p.stem),
            "type": t,
            "tags": meta.get("tags", []),
            "confidence": meta.get("confidence", ""),
            "updated": meta.get("updated", ""),
        })
    return json.dumps(pages, indent=2)


@mcp.tool()
def wiki_read(slug: str) -> str:
    """
    Read a wiki page by slug (filename without .md).
    Returns the full markdown content including frontmatter.
    Example: wiki_read('constitutional-ai')
    """
    path = _slug_to_path(slug)
    if path is None:
        return json.dumps({"error": f"Page '{slug}' not found"})
    return json.dumps({"slug": slug, "path": str(path), "content": path.read_text()})


@mcp.tool()
def wiki_search(query: str) -> str:
    """
    Full-text search across all wiki pages. Case-insensitive.
    Returns JSON array of {slug, title, matches} where matches are excerpt lines.
    """
    results = []
    q = query.lower()
    for p in _all_md_files():
        text = p.read_text()
        meta, body = _parse_frontmatter(text)
        hits = [line.strip() for line in body.splitlines() if q in line.lower() and line.strip()]
        if hits:
            results.append({
                "slug": p.stem,
                "title": meta.get("title", p.stem),
                "matches": hits[:5],
            })
    # Also search raw/
    for raw in (WIKI / "raw").rglob("*.md"):
        text = raw.read_text()
        hits = [line.strip() for line in text.splitlines() if q in line.lower() and line.strip()]
        if hits:
            results.append({
                "slug": f"raw/{raw.stem}",
                "title": f"[RAW] {raw.stem}",
                "matches": hits[:3],
            })
    return json.dumps(results, indent=2)


@mcp.tool()
def wiki_write(slug: str, section: str, title: str, type: str, tags: list[str],
               content: str, confidence: str = "medium") -> str:
    """
    Create or update a wiki page.
    slug: filename without .md (e.g. 'transformer-architecture')
    section: directory — 'entities', 'concepts', 'comparisons', or 'queries'
    title: human-readable title
    type: 'entity', 'concept', 'comparison', or 'query'
    tags: list of tags (must be in SCHEMA.md taxonomy)
    content: full markdown body (no frontmatter — this tool adds it)
    confidence: 'high', 'medium', or 'low'
    """
    dest_dir = WIKI / section
    dest_dir.mkdir(exist_ok=True)
    dest = dest_dir / f"{slug}.md"

    today = _today()
    existing_created = today
    if dest.exists():
        old_meta, _ = _parse_frontmatter(dest.read_text())
        existing_created = old_meta.get("created", today)

    tags_str = "[" + ", ".join(tags) + "]"
    fm = f"""---
title: {title}
created: {existing_created}
updated: {today}
type: {type}
tags: {tags_str}
sources: []
confidence: {confidence}
---"""
    dest.write_text(fm + "\n\n" + content)
    _append_log("update" if dest.exists() else "create", title)
    return json.dumps({"ok": True, "path": str(dest), "slug": slug})


@mcp.tool()
def wiki_ingest(url: str, topic_hint: str = "") -> str:
    """
    Fetch a URL, save it to raw/articles/, and return a summary of its content
    so an agent can then call wiki_write to create wiki pages from it.
    topic_hint: optional context about why this source matters.
    """
    # Fetch
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "wiki-mcp/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw_bytes = resp.read(200_000)
        raw_text = raw_bytes.decode("utf-8", errors="replace")
    except Exception as e:
        return json.dumps({"error": f"Fetch failed: {e}"})

    # Strip HTML tags crudely for non-HTML content
    if "<html" in raw_text.lower():
        raw_text = re.sub(r"<[^>]+>", " ", raw_text)
        raw_text = re.sub(r"[ \t]{2,}", " ", raw_text)
        raw_text = re.sub(r"\n{3,}", "\n\n", raw_text)

    sha = hashlib.sha256(raw_text.encode()).hexdigest()[:16]
    slug = re.sub(r"[^a-z0-9-]", "-", url.split("//")[-1].split("/")[0].lower())[:40]
    slug = f"{slug}-{sha[:8]}"

    raw_dir = WIKI / "raw" / "articles"
    raw_dir.mkdir(parents=True, exist_ok=True)
    dest = raw_dir / f"{slug}.md"

    fm = f"""---
source_url: {url}
ingested: {_today()}
sha256: {sha}
topic_hint: {topic_hint}
---

"""
    dest.write_text(fm + raw_text[:50_000])
    _append_log("ingest", f"{url} → raw/articles/{slug}.md")

    # Return a truncated preview for the agent to summarize
    preview = raw_text[:3000]
    return json.dumps({
        "ok": True,
        "raw_path": str(dest),
        "slug": slug,
        "preview": preview,
        "char_count": len(raw_text),
    })


@mcp.tool()
def wiki_get_index() -> str:
    """Return the full contents of index.md."""
    idx = WIKI / "index.md"
    if not idx.exists():
        return json.dumps({"error": "index.md not found"})
    return json.dumps({"content": idx.read_text()})


@mcp.tool()
def wiki_update_index(content: str) -> str:
    """Overwrite index.md with new content. Agent should read it first, then write back updated version."""
    idx = WIKI / "index.md"
    idx.write_text(content)
    return json.dumps({"ok": True})


@mcp.tool()
def wiki_log(action: str, subject: str) -> str:
    """Append an entry to log.md. action: ingest|update|query|lint|create|archive."""
    _append_log(action, subject)
    return json.dumps({"ok": True})


@mcp.tool()
def wiki_open_questions() -> str:
    """
    Extract all open questions from all wiki pages.
    Returns JSON array of {slug, title, question}.
    """
    questions = []
    for p in _all_md_files():
        text = p.read_text()
        meta, body = _parse_frontmatter(text)
        in_questions = False
        for line in body.splitlines():
            if re.match(r"##\s+Open Questions", line, re.IGNORECASE):
                in_questions = True
                continue
            if in_questions:
                if line.startswith("##"):
                    break
                line = line.strip().lstrip("-").strip()
                if line:
                    questions.append({
                        "slug": p.stem,
                        "title": meta.get("title", p.stem),
                        "question": line,
                    })
    return json.dumps(questions, indent=2)


@mcp.tool()
def wiki_stats() -> str:
    """Return stats: page counts by type, tag frequencies, last updated dates."""
    counts = {}
    tags = {}
    recent = []
    for p in _all_md_files():
        text = p.read_text()
        meta, _ = _parse_frontmatter(text)
        t = meta.get("type", "unknown")
        counts[t] = counts.get(t, 0) + 1
        for tag in (meta.get("tags") or []):
            tags[tag] = tags.get(tag, 0) + 1
        recent.append((meta.get("updated", ""), meta.get("title", p.stem)))
    recent.sort(reverse=True)
    return json.dumps({
        "total": sum(counts.values()),
        "by_type": counts,
        "tag_frequencies": dict(sorted(tags.items(), key=lambda x: -x[1])),
        "recently_updated": recent[:5],
    })


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    app = mcp.streamable_http_app()
    print("Wiki MCP server starting on http://localhost:7771/mcp")
    uvicorn.run(app, host="0.0.0.0", port=7771, log_level="info")
