#!/usr/bin/env python3
"""Check Wikipedia:Signs_of_AI_writing for new revisions/sections and record sync state."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API_URL = (
    "https://en.wikipedia.org/w/api.php?"
    + urllib.parse.urlencode(
        {
            "action": "parse",
            "page": "Wikipedia:Signs_of_AI_writing",
            "prop": "sections|revid",
            "format": "json",
        }
    )
)
PAGE_URL = "https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing"


def fetch_wikipedia_state() -> dict:
    req = urllib.request.Request(
        API_URL,
        headers={"User-Agent": "HarossHumanizerSync/1.0 (https://github.com/AriyaSrfZ/haross-humanizer)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    parsed = payload.get("parse")
    if not parsed:
        raise RuntimeError(f"Unexpected Wikipedia API response: {list(payload.keys())}")

    sections = [
        {
            "index": s.get("index"),
            "level": s.get("level"),
            "line": s.get("line"),
            "anchor": s.get("anchor"),
        }
        for s in parsed.get("sections", [])
    ]
    return {
        "source_url": PAGE_URL,
        "revid": parsed.get("revid"),
        "checked_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "section_count": len(sections),
        "sections": sections,
    }


def render_sections_md(state: dict) -> str:
    lines = [
        "# Wikipedia: Signs of AI Writing — Tracked Sections",
        "",
        f"- **Source:** {state['source_url']}",
        f"- **Latest Revision ID:** `{state['revid']}`",
        f"- **Last Checked (UTC):** `{state['checked_at_utc']}`",
        f"- **Section Count:** {state['section_count']}",
        "",
        "## Sections",
        "",
    ]
    for s in state.get("sections", []):
        indent = "  " * max(0, int(s.get("level") or 1) - 1)
        lines.append(f"{indent}- {s.get('line')} (`#{s.get('anchor')}`)")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Wikipedia:Signs_of_AI_writing state.")
    parser.add_argument("--repo-root", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args()

    root = Path(args.repo_root)
    state_path = root / "references" / "wikipedia-sync-state.json"
    md_path = root / "references" / "wikipedia-sections.md"

    prev_revid = None
    prev_sections: list[str] = []
    if state_path.exists():
        prev = json.loads(state_path.read_text(encoding="utf-8"))
        prev_revid = prev.get("revid")
        prev_sections = [s.get("line", "") for s in prev.get("sections", [])]

    new_state = fetch_wikipedia_state()
    new_sections = [s.get("line", "") for s in new_state.get("sections", [])]
    added_sections = [s for s in new_sections if s not in prev_sections]
    removed_sections = [s for s in prev_sections if s not in new_sections]

    state_path.write_text(json.dumps(new_state, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_sections_md(new_state), encoding="utf-8")

    changed = prev_revid != new_state["revid"]
    print(json.dumps({
        "previous_revid": prev_revid,
        "current_revid": new_state["revid"],
        "revision_changed": changed,
        "section_count": new_state["section_count"],
        "added_sections": added_sections,
        "removed_sections": removed_sections,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
