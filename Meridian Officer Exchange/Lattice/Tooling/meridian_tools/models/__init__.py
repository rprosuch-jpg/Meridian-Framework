"""Meridian Pydantic v2 control-plane models and schema registry."""

from __future__ import annotations

from typing import Type

from pydantic import BaseModel

from .bastion_brief import BastionAssignment, BastionBrief
from .common import LineRange, Officer, RelPath, Sha256, StrictModel
from .firewalls import AnchorItem, Firewalls, HardConstraint
from .inbox_envelope import InboxEnvelope
from .phase4_verdict import (
    ATLAS_DELTA_TYPES,
    FORGE_DELTA_TYPES,
    RUFUS_DELTA_TYPES,
    AtlasDeltaType,
    BlockingCharge,
    CandidateDelta,
    ForgeDeltaType,
    Phase4Verdict,
    Phase4Verdicts,
    RufusDeltaType,
    TagTransition,
)
from .phase5_receipt import CharacterAction, Phase5Receipt
from .run_contract import CharacterPin, PhaseState, PinnedSource, RunContract
from .sr5_retrieval import ContentType, SR5Hit, SR5RetrievalResult

MODEL_REGISTRY: dict[str, Type[BaseModel]] = {
    "run_contract": RunContract,
    "firewalls": Firewalls,
    "bastion_brief": BastionBrief,
    "phase4_verdict": Phase4Verdict,
    "phase4_verdicts": Phase4Verdicts,
    "phase5_receipt": Phase5Receipt,
    "sr5_retrieval_result": SR5RetrievalResult,
    "inbox_envelope": InboxEnvelope,
}

CHECKPOINT_BLOCKS: tuple[str, ...] = (
    "run_contract",
    "firewalls",
    "bastion_brief",
    "phase4_verdicts",
    "phase5_receipt",
)

__all__ = [
    "AnchorItem",
    "BastionAssignment",
    "BastionBrief",
    "BlockingCharge",
    "CandidateDelta",
    "CharacterAction",
    "CharacterPin",
    "CHECKPOINT_BLOCKS",
    "ContentType",
    "Firewalls",
    "ATLAS_DELTA_TYPES",
    "AtlasDeltaType",
    "FORGE_DELTA_TYPES",
    "ForgeDeltaType",
    "RUFUS_DELTA_TYPES",
    "RufusDeltaType",
    "HardConstraint",
    "InboxEnvelope",
    "LineRange",
    "MODEL_REGISTRY",
    "Officer",
    "Phase4Verdict",
    "Phase4Verdicts",
    "Phase5Receipt",
    "PhaseState",
    "PinnedSource",
    "RelPath",
    "RunContract",
    "Sha256",
    "SR5Hit",
    "SR5RetrievalResult",
    "StrictModel",
    "TagTransition",
]
