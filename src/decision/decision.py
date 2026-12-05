"""Decide whether an in-house open-weight build is defensible at all.

This module deliberately does not compute total cost of ownership. That
arithmetic is solved and maintained elsewhere; see `handoff` in the returned
decision, which emits a configuration for an existing calculator rather than
reimplementing one. What this module adds is the layer that arithmetic tools
lack: the measured outcome distribution for in-house builds, and the gates that
should stop a build before the cost model is ever opened.

Every prior is loaded from data/priors.json, which carries a source URL and an
as_of date per entry. Nothing is hardcoded here.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

DATA = Path(__file__).resolve().parents[2] / "data" / "priors.json"

SENSITIVITY_LEVELS = ("public", "internal", "regulated")


def load_priors(path: Path = DATA) -> dict[str, dict[str, Any]]:
    """Return priors keyed by id, or raise if the file is missing."""
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    return {entry["id"]: entry for entry in payload["priors"]}


@dataclass(frozen=True)
class Workload:
    """The minimum a decision needs to know about the proposed work."""

    daily_requests: int
    data_sensitivity: str
    has_platform_team: bool
    can_absorb_a_failed_attempt: bool

    def __post_init__(self) -> None:
        if self.daily_requests < 0:
            raise ValueError("daily_requests must be non-negative")
        if self.data_sensitivity not in SENSITIVITY_LEVELS:
            raise ValueError(
                f"data_sensitivity must be one of {SENSITIVITY_LEVELS}, "
                f"got {self.data_sensitivity!r}"
            )


@dataclass(frozen=True)
class Gate:
    """One blocking or warning condition, with the prior that justifies it."""

    name: str
    blocks: bool
    reason: str
    prior_id: str | None = None
    prior_value: float | None = None
    prior_caveat: str | None = None


@dataclass
class Decision:
    """A recommendation plus everything needed to argue with it."""

    recommendation: str
    gates: list[Gate] = field(default_factory=list)
    outcome_context: dict[str, Any] = field(default_factory=dict)
    handoff: dict[str, Any] = field(default_factory=dict)

    @property
    def blocked(self) -> bool:
        return any(g.blocks for g in self.gates)


def evaluate(workload: Workload, priors: dict[str, dict[str, Any]] | None = None) -> Decision:
    """Return a decision for the given workload.

    The recommendation is one of:

    - ``external`` when a gate blocks the in-house branch outright;
    - ``self_host`` when no gate blocks and the sensitivity level requires it;
    - ``defer`` when no gate blocks but the workload is too small to justify
      owning the operational burden.
    """
    priors = priors if priors is not None else load_priors()
    gates: list[Gate] = []

    skills = priors["futurum_nonusers_lack_skills"]
    if not workload.has_platform_team:
        gates.append(
            Gate(
                name="skill_gap",
                blocks=True,
                reason=(
                    "No platform team. The largest single reported reason for not "
                    "adopting open weights is missing self-hosting and fine-tuning "
                    "skills, so an in-house build has no owner."
                ),
                prior_id=skills["id"],
                prior_value=skills["value"],
                prior_caveat=skills["caveat"],
            )
        )

    failure = priors["stanford_prior_failure"]
    if not workload.can_absorb_a_failed_attempt:
        gates.append(
            Gate(
                name="failure_tolerance",
                blocks=False,
                reason=(
                    "Most successful enterprise deployments were preceded by at "
                    "least one failure whose cost never appears in the final ROI. "
                    "A programme that cannot absorb that should not start."
                ),
                prior_id=failure["id"],
                prior_value=failure["value"],
                prior_caveat=failure["caveat"],
            )
        )

    inhouse = priors["futurum_inhouse_roi_at_scale"]
    external = priors["futurum_external_roi_at_scale"]
    outcome_context = {
        "inhouse_sustained_roi_at_scale": inhouse["value"],
        "external_sustained_roi_at_scale": external["value"],
        "inhouse_no_traction": priors["futurum_inhouse_no_traction"]["value"],
        "interpretation": (
            "These are shares of respondents reporting sustained ROI at scale, "
            "not probabilities of success. They are not comparable to a project "
            "outcome and must not be multiplied into an expected value."
        ),
        "sources": [inhouse["source_url"], external["source_url"]],
        "as_of": [inhouse["as_of"], external["as_of"]],
    }

    if any(g.blocks for g in gates):
        recommendation = "external"
    elif workload.data_sensitivity == "regulated":
        recommendation = "self_host"
    elif workload.daily_requests < 1000:
        recommendation = "defer"
    else:
        recommendation = "self_host"

    handoff = {
        "note": (
            "Cost arithmetic is deliberately not computed here. Configure an "
            "existing total-cost-of-ownership calculator with the fields below."
        ),
        "calculator": "https://github.com/nkrimmel/llm-tco",
        "suggested_inputs": {
            "requests_per_day": workload.daily_requests,
            "data_sensitivity": workload.data_sensitivity,
            "ops_overhead_fte": 0.25 if workload.has_platform_team else 0.0,
        },
    }

    return Decision(
        recommendation=recommendation,
        gates=gates,
        outcome_context=outcome_context,
        handoff=handoff,
    )


def render(decision: Decision) -> str:
    """Return a plain-text summary suitable for a decision record."""
    lines = [f"recommendation: {decision.recommendation}", ""]
    for gate in decision.gates:
        kind = "BLOCKS" if gate.blocks else "WARNS"
        lines.append(f"[{kind}] {gate.name}: {gate.reason}")
        if gate.prior_id:
            lines.append(f"        prior {gate.prior_id} = {gate.prior_value}")
            if gate.prior_caveat:
                lines.append(f"        caveat: {gate.prior_caveat}")
    ctx = decision.outcome_context
    if ctx:
        lines += [
            "",
            "outcome context (shares of respondents, not probabilities):",
            f"  in-house sustained ROI at scale: {ctx['inhouse_sustained_roi_at_scale']}",
            f"  external sustained ROI at scale: {ctx['external_sustained_roi_at_scale']}",
            f"  in-house no traction: {ctx['inhouse_no_traction']}",
            f"  {ctx['interpretation']}",
        ]
    lines += ["", f"cost hand-off: {decision.handoff.get('calculator')}"]
    return "\n".join(lines)