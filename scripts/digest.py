#!/usr/bin/env python3
"""One-page digest of the sage-wiki store: themes, key entities, terms.

Reads wiki/communities/*.md (themes) and .sage/wiki.db via read-only SQLite
(nodes, live edges). This routes around sage-wiki's global-QA community
selection, which collapses on corpus-level questions; see
knowledge_base/2026-12-22-sage-wiki-sota-review.md.

stdlib only. The load-bearing table/column names are pinned to one
schema_version; the script refuses to run on any other.
"""

import json
import re
import sqlite3
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

EXPECTED_SCHEMA_VERSION = 15
DB_RELATIVE = ".sage/wiki.db"
COMMUNITIES_RELATIVE = "wiki/communities"


def check_schema(con: sqlite3.Connection) -> None:
    # schema_version is an append-log: one row per migration, take MAX().
    row = con.execute("SELECT MAX(version) FROM schema_version").fetchone()
    if row is None or row[0] != EXPECTED_SCHEMA_VERSION:
        sys.exit(
            f"schema_version is {row[0] if row else 'missing'}, "
            f"script pins {EXPECTED_SCHEMA_VERSION}; re-check table/column names "
            "against the upstream release before overriding."
        )


def parse_community(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    fm = text.split("---", 2)[1] if text.startswith("---") else ""
    keywords = re.search(r'keywords:\s*\[(.*?)\]', fm, re.S)
    terms = re.findall(r'"([^"]+)"', keywords.group(1)) if keywords else []
    body = re.sub(r"^---.*?---\s*", "", text, flags=re.S).strip()
    first_sentence = re.split(r"(?<=[.!?])\s+", body)[0]
    if len(first_sentence) > 180:
        first_sentence = first_sentence[:177].rstrip() + "..."
    return {"id": path.stem, "keywords": terms, "summary": first_sentence}


def load_graph(db_path: Path) -> tuple[dict, list]:
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        check_schema(con)
        con.row_factory = sqlite3.Row
        entities = {
            r["id"]: {"name": r["name"], "type": r["type"]}
            for r in con.execute("SELECT id, name, type FROM entities")
        }
        edges = []
        for table in ("relations", "derived_relations"):
            for r in con.execute(
                f"SELECT source_id, relation, target_id, confidence, evidence, source_doc"
                f" FROM {table} WHERE invalidated_by = ''"
            ):
                edges.append(dict(r))
        return entities, edges
    finally:
        con.close()


def is_artifact(edge: dict) -> bool:
    """Contradicts edges with no confidence or evidence are extractor noise."""
    return (
        edge["relation"] == "contradicts"
        and (not edge["confidence"] or not (edge["evidence"] or "").strip())
    )


def main() -> None:
    project = Path(sys.argv[1] if len(sys.argv) > 1 else "sage")
    entities, edges = load_graph(project / DB_RELATIVE)
    communities = sorted(
        (parse_community(p) for p in (project / COMMUNITIES_RELATIVE).glob("*.md")),
        key=lambda c: c["id"],
    )

    degree = Counter()
    doc_spread = {}  # entity -> set of distinct source docs asserting it
    for e in edges:
        if is_artifact(e):
            continue
        degree[e["source_id"]] += 1
        degree[e["target_id"]] += 1
        if e.get("source_doc"):
            for node in (e["source_id"], e["target_id"]):
                doc_spread.setdefault(node, set()).add(e["source_doc"])

    top_entities = sorted(degree.items(), key=lambda kv: (-kv[1], kv[0]))[:15]
    hubs = sorted(
        ((n, s) for n, s in doc_spread.items() if len(s) >= 2),
        key=lambda kv: (-len(kv[1]), kv[0]),
    )[:10]
    terms = Counter(t for c in communities for t in c["keywords"])

    lines = [
        f"# Corpus digest — {date.today().isoformat()}",
        "",
        f"{len(communities)} communities · {len(entities)} entities · "
        f"{len(edges)} live edges · deterministic build (see scripts/digest.py).",
        "",
        "## Themes",
        "",
    ]
    for c in communities:
        kw = ", ".join(c["keywords"][:4])
        lines.append(f"- **{c['id']}** ({kw}): {c['summary']}")
    lines += ["", "## Key entities (by relation degree)", ""]
    for node, deg in top_entities:
        info = entities.get(node, {"name": node, "type": "?"})
        lines.append(f"- {info['name']} ({info['type']}) — {deg} edges")
    lines += ["", "## Cross-document hubs (asserted by 2+ sources)", ""]
    if hubs:
        for node, docs in hubs:
            info = entities.get(node, {"name": node, "type": "?"})
            lines.append(f"- {info['name']} ({info['type']}) — {len(docs)} sources")
    else:
        lines.append("- none yet at this corpus size")
    lines += ["", "## Terms (community keyword frequency)", ""]
    lines.append(", ".join(f"{t} ({n})" for t, n in terms.most_common(20)))
    lines.append("")

    out = project / "wiki" / "outputs" / f"digest-{date.today().isoformat()}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out} ({len(lines)} lines, {len(edges)} edges scanned)")


if __name__ == "__main__":
    main()
