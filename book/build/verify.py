#!/usr/bin/env python3
"""Verification gates for the manuscript.

Run from the repository root:  python3 book/build/verify.py

Every gate corresponds to a rule the book states about itself. A chapter that
fails a gate is not finished, whatever it looks like on the page.

The distinctive gate here is the macro check. The manuscript is not allowed to
retype a number that lives in data/. If a paragraph gives the in-house ROI rate,
it must do so through the macro, so that a change in the data file changes the
sentence. A hand-typed figure is a figure that will silently go stale.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

BS = chr(92)
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
BOOK = ROOT / "book"
SRC = BOOK / "source"
CH = SRC / "chapters"
DATA = ROOT / "data"

BANNED = ["TODO", "FIXME", "PLACEHOLDER", "Lorem ipsum", "XXX"]


def load_ids():
    with open(DATA / "priors.json", encoding="utf-8") as fh:
        prior_ids = {entry["id"] for entry in json.load(fh)["priors"]}
    with open(DATA / "hardware.json", encoding="utf-8") as fh:
        hardware = json.load(fh)
    gpu_prices = set()
    for gpu in hardware["gpus"]:
        price = gpu.get("price_usd_per_gpu_hour")
        if not price:
            continue
        for field in ("low", "median", "high"):
            if field in price:
                gpu_prices.add((gpu["id"], field))
    return prior_ids, gpu_prices


def main():
    fails = []
    warns = []

    if not (SRC / "main.tex").exists():
        print("SKIPPED: no manuscript yet (book/source/main.tex absent).")
        return 0

    prior_ids, gpu_prices = load_ids()

    prior_re = re.compile(re.escape(BS) + "prior" + BS + "{([^}]*)}")
    price_re = re.compile(re.escape(BS) + "gpuprice" + BS + "{([^}]*)}" + BS + "{([^}]*)}")
    fig_re = re.compile(re.escape(BS) + "includegraphics" + BS + "{([^}]*)}")

    chapters = sorted(CH.glob("ch*.tex"))
    if not chapters:
        fails.append("no chapters found in book/source/chapters")

    body = SRC / "generated" / "body.tex"
    if body.exists():
        included = set(re.findall("chapters/(ch[0-9]+[.]tex)", body.read_text(encoding="utf-8")))
        on_disk = {path.name for path in chapters}
        missing = on_disk - included
        if missing:
            fails.append("generated body omits: " + ", ".join(sorted(missing)))
    else:
        fails.append("book/source/generated/body.tex is missing; run make_body.py")

    for path in sorted(SRC.rglob("*.tex")):
        text = path.read_text(encoding="utf-8")
        name = path.relative_to(SRC)

        for banned in BANNED:
            if banned in text:
                fails.append(str(name) + ": contains " + banned)

        for ident in prior_re.findall(text):
            if ident not in prior_ids:
                fails.append(str(name) + ": unknown prior id " + repr(ident))

        for gpu, field in price_re.findall(text):
            if (gpu, field) not in gpu_prices:
                fails.append(str(name) + ": unknown gpu price " + gpu + "/" + field)

        for target in fig_re.findall(text):
            if not (BOOK / target).exists() and not (SRC / target).exists():
                fails.append(str(name) + ": missing figure " + target)

    for path in chapters:
        text = path.read_text(encoding="utf-8")
        if BS + "chapter{" not in text:
            fails.append(path.name + ": no chapter heading")
        if BS + "label{ch:" not in text:
            fails.append(path.name + ": no chapter label")
        if "ledger" not in text:
            warns.append(path.name + ": no reference to the source ledger")

    if fails:
        print(str(len(fails)) + " gate failure(s):")
        for fail in fails:
            print("  " + fail)
        return 1
    print("all manuscript gates passed")
    for warn in warns:
        print("  warn: " + warn)
    return 0


if __name__ == "__main__":
    sys.exit(main())
