"""Classify a corpus and route it, without instructing anyone to clean it first.

The standard instruction is to clean your data before starting. The measured
evidence points the other way: in the successful enterprise deployments that
have been studied in depth, only a small minority had data fully ready, and in
the large majority of the messy cases the models were part of the solution,
unlocking material that earlier approaches could not process at the required
accuracy and scale.

So this module does not measure cleanliness. It measures how much of a corpus
is directly usable, how much a model can unlock, and how much is genuinely
blocked by something no model can fix, such as absent permissions or ownership.
The third bucket is the only one that justifies stopping.

Every prior is loaded from data/priors.json.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

DATA = Path(__file__).resolve().parents[2] / "data" / "priors.json"

# Extension to bucket. Anything unlisted is treated as unknown, not as blocked.
BUCKETS: dict[str, tuple[str, ...]] = {
    "machine_readable": (".txt", ".md", ".csv", ".tsv", ".json", ".jsonl", ".xml", ".yaml", ".yml", ".html"),
    "needs_transcription": (".mp3", ".wav", ".m4a", ".flac", ".mp4", ".mov", ".mkv"),
    "needs_ocr": (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"),
    "needs_layout_parse": (".pdf", ".docx", ".xlsx", ".pptx"),
    "needs_code_extraction": (
        ".c", ".h", ".cpp", ".java", ".cob", ".cbl", ".pl", ".bas", ".f", ".f90",
        ".cs", ".vb", ".pas", ".ada", ".rpg", ".sql",
    ),
}

UNLOCK_PATH: dict[str, str] = {
    "needs_transcription": "speech-to-text pass over audio and video",
    "needs_ocr": "optical character recognition pass over images of text",
    "needs_layout_parse": "layout-aware document parsing to preserve tables and structure",
    "needs_code_extraction": "source analysis and summarisation over legacy code",
}


def load_priors(path: Path = DATA) -> dict[str, dict[str, Any]]:
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    return {entry["id"]: entry for entry in payload["priors"]}


@dataclass(frozen=True)
class Artefact:
    """One item in a corpus. `blocked_reason` is set only when no model can help."""

    path: str
    blocked_reason: str | None = None

    @property
    def extension(self) -> str:
        return Path(self.path).suffix.lower()


@dataclass
class Triage:
    """Bucket counts, ratios and a routing recommendation."""

    counts: dict[str, int] = field(default_factory=dict)
    total: int = 0
    readiness_ratio: float = 0.0
    unlockable_ratio: float = 0.0
    blocked_ratio: float = 0.0
    route: str = ""
    rationale: str = ""
    unlock_paths: dict[str, str] = field(default_factory=dict)
    caveats: list[str] = field(default_factory=list)


def classify(artefact: Artefact) -> str:
    """Return the bucket for one artefact."""
    if artefact.blocked_reason:
        return "blocked"
    ext = artefact.extension
    for bucket, extensions in BUCKETS.items():
        if ext in extensions:
            return bucket
    return "unknown"


def triage(artefacts: Iterable[Artefact], priors: dict[str, dict[str, Any]] | None = None) -> Triage:
    """Classify a corpus and return a routing recommendation."""
    priors = priors if priors is not None else load_priors()
    items = list(artefacts)
    result = Triage()
    result.total = len(items)
    for item in items:
        bucket = classify(item)
        result.counts[bucket] = result.counts.get(bucket, 0) + 1

    if result.total:
        result.readiness_ratio = result.counts.get("machine_readable", 0) / result.total
        unlockable = sum(
            result.counts.get(b, 0) for b in UNLOCK_PATH
        )
        result.unlockable_ratio = unlockable / result.total
        result.blocked_ratio = result.counts.get("blocked", 0) / result.total

    for bucket in UNLOCK_PATH:
        if result.counts.get(bucket):
            result.unlock_paths[bucket] = UNLOCK_PATH[bucket]

    unlock_prior = priors["stanford_model_unlocked_data"]
    ready_prior = priors["stanford_data_ai_ready"]
    result.caveats.append(unlock_prior["caveat"])

    if not result.total:
        result.route = "empty"
        result.rationale = "No artefacts supplied."
    elif result.blocked_ratio > 0.5:
        result.route = "stop"
        result.rationale = (
            "More than half the corpus is blocked by something no model can fix. "
            "Resolve permissions, ownership and access before spending on models."
        )
    elif result.readiness_ratio >= 0.7:
        result.route = "retrieval"
        result.rationale = (
            "Most of the corpus is directly machine-readable, so retrieval over "
            "the existing text is the cheapest correct first step."
        )
    else:
        result.route = "unlock_then_retrieve"
        result.rationale = (
            "The corpus is mostly not directly readable, but the largest share is "
            "unlockable by a model rather than blocked. Run the unlock passes "
            "first, then retrieve. Do not wait for a clean corpus: in the "
            f"deployments that have been studied, models unlocked previously "
            f"inaccessible data in {unlock_prior['value']:.0%} of cases where "
            "data challenges existed, and only "
            f"{ready_prior['value']:.0%} of implementations had data fully ready."
        )
    return result


def render(triage: Triage) -> str:
    lines = [f"route: {triage.route}", f"rationale: {triage.rationale}", ""]
    lines.append(f"total artefacts: {triage.total}")
    for bucket in sorted(triage.counts):
        lines.append(f"  {bucket}: {triage.counts[bucket]}")
    lines += [
        "",
        f"readiness ratio:  {triage.readiness_ratio:.1%}",
        f"unlockable ratio: {triage.unlockable_ratio:.1%}",
        f"blocked ratio:    {triage.blocked_ratio:.1%}",
    ]
    if triage.unlock_paths:
        lines += ["", "unlock passes required:"]
        for bucket, path in sorted(triage.unlock_paths.items()):
            lines.append(f"  {bucket}: {path}")
    if triage.caveats:
        lines += ["", "caveats:"]
        lines += [f"  {c}" for c in triage.caveats]
    return "\n".join(lines)