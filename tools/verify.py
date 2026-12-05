#!/usr/bin/env python3
"""Editorial contract. Fails when a claim is unsourced, undated, or the
generated tables are stale.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLES = ROOT / "docs" / "tables.md"

failures: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        failures.append(message)


def walk(node: Any, path: str = "") -> Iterator[tuple[str, dict[str, Any]]]:
    if isinstance(node, dict):
        if "as_of" in node:
            yield path, node
        for key, value in node.items():
            yield from walk(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk(value, f"{path}[{index}]")


def check_data_file(path: Path) -> None:
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)

    for entry in payload.get("priors", []):
        ident = f"{path.name} prior {entry.get('id')}"
        for field in ("id", "value", "unit", "ttl_class", "as_of", "population", "claim", "source_title", "source_url", "caveat"):
            check(field in entry and entry[field] not in (None, ""), f"{ident}: missing {field}")
        if "source_url" in entry:
            check(entry["source_url"].startswith("https://"), f"{ident}: source_url must be https")

    for node_path, node in walk(payload, path.name):
        if "ttl_class" in node:
            for field in ("as_of", "ttl_class"):
                check(node.get(field) not in (None, ""), f"{node_path}: missing {field}")
            if "source_url" in node:
                check(node["source_url"].startswith("https://"), f"{node_path}: source_url must be https")
                check(node.get("source_title") not in (None, ""), f"{node_path}: missing source_title")


def check_tables_fresh() -> None:
    if not TABLES.exists():
        failures.append("docs/tables.md is missing; run tools/build_tables.py")
        return
    before = TABLES.read_text(encoding="utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_tables.py")], check=True, capture_output=True)
    after = TABLES.read_text(encoding="utf-8")
    check(before == after, "docs/tables.md is stale; regenerate with tools/build_tables.py")


def main() -> int:
    for path in sorted(DATA.glob("*.json")):
        check_data_file(path)
    check_tables_fresh()

    if failures:
        print(f"{len(failures)} contract failure(s):")
        for failure in failures:
            print(f"  {failure}")
        return 1
    print("editorial contract satisfied")
    return 0


if __name__ == "__main__":
    sys.exit(main())