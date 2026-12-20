#!/usr/bin/env python3
"""Render a Text2Story graph JSON as an interactive timeline HTML page.

Usage:
    python render_graph.py great-expectations-ch1.json [more.json ...]

For each input <name>.json, writes <name>-graph.html next to it, using
graph_template.html (same directory as this script). The page lays events out
left-to-right in story-time order derived from the Temporal and Causal links,
with one horizontal lane per actor and time expressions as spans on top.
"""
import json
import sys
from pathlib import Path

TEMPLATE = Path(__file__).with_name("graph_template.html")
PLACEHOLDER = "/*__GRAPH_DATA__*/"


def render(json_path: Path) -> Path:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    template = TEMPLATE.read_text(encoding="utf-8")
    title = data.get("metadata", {}).get("source", json_path.stem)
    payload = json.dumps(data, ensure_ascii=False, indent=2).replace("</", "<\\/")
    html = template.replace(PLACEHOLDER, payload).replace(
        "__TITLE__", title.replace("&", "&amp;").replace("<", "&lt;")
    )
    out = json_path.with_name(json_path.stem + "-graph.html")
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        print(f"Visualization saved to: {render(Path(arg)).name}")
