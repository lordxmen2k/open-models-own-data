#!/usr/bin/env python3
"""Fail the build when any dated claim has passed its class time-to-live.

This is the gate that converts "someone should check the model table" into
"the build will not ship". Every dated claim in data/ carries an as_of date and
a ttl_class; the class maps to a maximum age in days. Anything older fails.

Usage:
    python3 tools/check_asof.py
    python3 tools/check_asof.py --today 2027-01-01     # for testing
    python3 tools/check_asof.py --warn-only            # report without failing
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def ttl_classes() -> dict[str, int]:
    """Read the class table from its single source of truth."""
    with open(DATA / "ttl_classes.json", encoding="utf-8") as fh:
        return json.load(fh)["classes_days"]


def walk(node: Any, path: str = "") -> Iterator[tuple[str, dict[str, Any]]]:
    """Yield every dict that carries both an as_of date and a ttl_class."""
    if isinstance(node, dict):
        if "as_of" in node and "ttl_class" in node:
            yield path, node
        for key, value in node.items():
            yield from walk(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk(value, f"{path}[{index}]")


def parse_date(value: str) -> dt.date:
    return dt.date.fromisoformat(value)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--today", help="ISO date to evaluate against")
    parser.add_argument("--warn-only", action="store_true")
    args = parser.parse_args()

    today = parse_date(args.today) if args.today else dt.date.today()
    classes = ttl_classes()
    expired: list[str] = []
    ageing: list[str] = []
    checked = 0

    for filename in sorted(DATA.glob("*.json")):
        with open(filename, encoding="utf-8") as fh:
            payload = json.load(fh)
        for path, node in walk(payload, filename.name):
            checked += 1
            ttl_class = node["ttl_class"]
            if ttl_class not in classes:
                print(f"FAIL {path}: unknown ttl_class {ttl_class!r}")
                expired.append(path)
                continue
            try:
                as_of = parse_date(node["as_of"])
            except ValueError:
                print(f"FAIL {path}: as_of {node['as_of']!r} is not ISO 8601")
                expired.append(path)
                continue
            age = (today - as_of).days
            limit = classes[ttl_class]
            if age > limit:
                expired.append(path)
                print(
                    f"FAIL {path}: {age} days old, limit {limit} "
                    f"({ttl_class}, as_of {as_of})"
                )
            elif age > limit * 0.75:
                ageing.append(path)
                print(
                    f"WARN {path}: {age} days old, limit {limit} "
                    f"({ttl_class}, as_of {as_of})"
                )

    print(f"\nchecked {checked} dated claims against {today.isoformat()}")
    if expired:
        print(f"{len(expired)} expired")
        return 0 if args.warn_only else 1
    print("all dated claims within their class time-to-live")
    if ageing:
        print(f"{len(ageing)} approaching expiry")
    return 0


if __name__ == "__main__":
    sys.exit(main())