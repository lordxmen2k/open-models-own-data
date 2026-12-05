"""Choose an operating model against real review capacity.

In the enterprise deployments that have been studied in depth, escalation-based
models, where the system handles the large majority autonomously and humans
review exceptions, delivered substantially higher median productivity gains than
approval-based models, where a human approves every output.

That finding is often read as "remove the humans". It is not. Escalation still
requires review capacity for the exceptions, and the arithmetic below is the
part that decides whether a given autonomy target is affordable at all.

Every prior is loaded from data/priors.json.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

DATA = Path(__file__).resolve().parents[2] / "data" / "priors.json"

# The studied escalation regime is defined as the system handling 80% or more
# autonomously. Below that the comparison to approval models does not apply.
ESCALATION_AUTONOMY_FLOOR = 0.8


def load_priors(path: Path = DATA) -> dict[str, dict[str, Any]]:
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    return {entry["id"]: entry for entry in payload["priors"]}


@dataclass(frozen=True)
class Capacity:
    """The human side of the operating model."""

    daily_volume: int
    autonomy_target: float
    review_seconds_per_item: float
    reviewers: int
    review_hours_per_reviewer_per_day: float

    def __post_init__(self) -> None:
        if self.daily_volume < 0:
            raise ValueError("daily_volume must be non-negative")
        if not 0.0 <= self.autonomy_target <= 1.0:
            raise ValueError("autonomy_target must be between 0 and 1")
        if self.review_seconds_per_item < 0:
            raise ValueError("review_seconds_per_item must be non-negative")
        if self.reviewers < 0 or self.review_hours_per_reviewer_per_day < 0:
            raise ValueError("reviewers and review hours must be non-negative")


@dataclass
class OperatingDecision:
    """A recommended operating model with the arithmetic that produced it."""

    model: str = ""
    feasible: bool = False
    exceptions_per_day: float = 0.0
    review_hours_required: float = 0.0
    review_hours_available: float = 0.0
    utilisation: float = 0.0
    rationale: str = ""
    priors: dict[str, Any] = field(default_factory=dict)
    caveats: list[str] = field(default_factory=list)


def evaluate(capacity: Capacity, priors: dict[str, dict[str, Any]] | None = None) -> OperatingDecision:
    """Return an operating model recommendation for the given capacity."""
    priors = priors if priors is not None else load_priors()
    out = OperatingDecision()

    out.exceptions_per_day = capacity.daily_volume * (1.0 - capacity.autonomy_target)
    out.review_hours_required = (
        out.exceptions_per_day * capacity.review_seconds_per_item / 3600.0
    )
    out.review_hours_available = (
        capacity.reviewers * capacity.review_hours_per_reviewer_per_day
    )
    out.utilisation = (
        out.review_hours_required / out.review_hours_available
        if out.review_hours_available > 0
        else float("inf")
    )
    out.feasible = out.review_hours_required <= out.review_hours_available

    escalation = priors["stanford_escalation_gain"]
    approval = priors["stanford_approval_gain"]
    out.priors = {
        "escalation_median_gain": escalation["value"],
        "approval_median_gain": approval["value"],
        "escalation_as_of": escalation["as_of"],
        "sources": [escalation["source_url"]],
    }
    out.caveats = [escalation["caveat"], approval["caveat"]]

    if not out.feasible:
        out.model = "approval"
        out.rationale = (
            "The requested autonomy target produces more exceptions than the "
            "available reviewers can process. Either raise autonomy, reduce volume, "
            "add review capacity, or fall back to an approval model. An escalation "
            "model that cannot review its own exceptions is an unreviewed model."
        )
    elif capacity.autonomy_target >= ESCALATION_AUTONOMY_FLOOR:
        out.model = "escalation"
        out.rationale = (
            "The autonomy target is inside the regime in which escalation-based "
            "models were measured, and review capacity covers the exception load. "
            f"Median productivity gain in that regime was {escalation['value']:.0%} "
            f"against {approval['value']:.0%} for approval models."
        )
    else:
        out.model = "approval"
        out.rationale = (
            "Review capacity is sufficient, but the autonomy target is below the "
            "threshold at which escalation-based models were measured, so the "
            "comparison does not apply and the productivity evidence cannot be "
            "claimed for this configuration."
        )
    return out


def render(decision: OperatingDecision) -> str:
    lines = [
        f"operating model: {decision.model}",
        f"feasible: {decision.feasible}",
        "",
        f"exceptions per day:      {decision.exceptions_per_day:,.0f}",
        f"review hours required:   {decision.review_hours_required:,.2f}",
        f"review hours available:  {decision.review_hours_available:,.2f}",
        f"reviewer utilisation:    {decision.utilisation:.1%}",
        "",
        f"rationale: {decision.rationale}",
    ]
    if decision.caveats:
        lines += ["", "caveats:"]
        lines += [f"  {c}" for c in decision.caveats]
    return "\n".join(lines)