# SPDX-License-Identifier: Apache-2.0
"""Deterministic gate for conditional functional commissions.

Commissions are task-scoped assignments around a bounded mission, not agents
or a new epistemic mode. This module performs no source inspection, tool call,
execution, mutation, or readback; it gates declarations supplied by a caller.
"""
from dataclasses import dataclass, replace
from typing import Optional, Tuple

from .gate import Decision, Request, evaluate


@dataclass(frozen=True)
class MissionEnvelope:
    """The bounded task, source jurisdiction, output, and persistence boundary."""

    objective: str
    deliverable: str
    jurisdiction: str = "generic"
    audience: str = ""
    destination: str = ""
    artifact_form: str = ""
    governing_source: str = ""
    source_version_or_time_boundary: str = ""
    bounded: bool = False
    authorized: bool = False
    source_inspected: Tuple[str, ...] = ()
    source_gaps: Tuple[str, ...] = ()
    source_conflicts: Tuple[str, ...] = ()
    output_contract: str = ""
    boundaries: Tuple[str, ...] = ()
    source_changed: bool = False
    useful_backlog: bool = False
    direct_sufficient: bool = False
    required_competencies: Tuple[str, ...] = ()
    write_requested: bool = False
    write_authorized: bool = False
    mutation_previewed: bool = False
    destination_gate_passed: Optional[bool] = None
    execution_verified: bool = False
    observed_readback: str = ""
    readback_source: str = ""


@dataclass(frozen=True)
class CommissionCard:
    """Temporary function/question assignment using one existing PRISMA mode."""

    function: str
    question: str
    request: Request
    mandate: str = ""
    allowed_knowledge: Tuple[str, ...] = ()
    output: str = ""
    criteria: Tuple[str, ...] = ()
    dependencies: Tuple[str, ...] = ()
    destination: str = ""
    competencies: Tuple[str, ...] = ()


@dataclass(frozen=True)
class CardResult:
    function: str
    mode: str
    decision: Decision
    competencies: Tuple[str, ...] = ()


@dataclass(frozen=True)
class CommissionDecision:
    state: str
    route: str
    deliverable: str = ""
    cards: Tuple[CardResult, ...] = ()
    independence: str = "not_verified"
    persistence: str = "READ_ONLY"
    required_competencies: Tuple[str, ...] = ()
    available_competencies: Tuple[str, ...] = ()
    missing_competencies: Tuple[str, ...] = ()
    reasons: Tuple[str, ...] = ()


def _result(state, route, *reasons, mission=None, cards=(), independence="not_verified",
            persistence="READ_ONLY", available=(), missing=()):
    return CommissionDecision(
        state=state,
        route=route,
        deliverable=mission.deliverable if mission else "",
        cards=tuple(cards),
        independence=independence,
        persistence=persistence,
        required_competencies=mission.required_competencies if mission else (),
        available_competencies=tuple(available),
        missing_competencies=tuple(missing),
        reasons=tuple(reasons),
    )


def evaluate_commission(
    mission: Optional[MissionEnvelope],
    cards: Tuple[CommissionCard, ...] = (),
    *,
    simple: bool = False,
    resource_granted: bool = True,
    skill_available: bool = True,
    tool_available: bool = True,
    model_count: int = 1,
) -> CommissionDecision:
    """Gate a functional composition without changing PRISMA's seven modes.

    The ordinary mission authorization and boundedness gates bind even when a
    caller marks work simple. ``execution_verified`` must be set by the runtime
    only after actual execution; accepted mutations also require a non-empty
    observed readback and its source. These are inputs, not facts verified here.
    """
    if mission is None:
        return _result("no_eligible_mission", "no_work", "mission_envelope_missing")
    if not mission.objective.strip() or not mission.deliverable.strip():
        return _result("defer_commission", "defer", "mission_objective_or_deliverable_missing", mission=mission)
    if not mission.bounded:
        return _result("blocked", "blocked", "mission_not_bounded", mission=mission)
    if not mission.authorized:
        return _result("blocked", "blocked", "mission_not_authorized", mission=mission)
    if model_count < 1:
        return _result("blocked", "blocked", "invalid_model_count", mission=mission)
    if simple or mission.direct_sufficient:
        return _result("direct", "direct", "mission_uses_direct_route", mission=mission)
    if not mission.source_changed and not mission.useful_backlog:
        return _result("no_source_delta", "no_work", "no_changed_source_or_useful_backlog", mission=mission)
    if not resource_granted:
        return _result("defer_resource", "defer", "required_resource_unavailable", mission=mission)
    if not skill_available:
        return _result("defer_skill", "defer", "required_skill_unavailable", mission=mission)
    if not tool_available:
        return _result("defer_tool", "defer", "required_tool_unavailable", mission=mission)
    if not cards:
        return _result("defer_commission", "defer", "commission_card_missing", mission=mission)
    if any(not c.function.strip() or not c.question.strip() for c in cards):
        return _result("defer_commission", "defer", "commission_function_or_question_missing", mission=mission)

    available = tuple(sorted({x for c in cards for x in c.competencies}))
    missing = tuple(x for x in mission.required_competencies if x not in available)
    if missing:
        return _result("defer_competency", "defer", "required_competency_uncovered", mission=mission,
                       available=available, missing=missing)

    evaluated = []
    for card in cards:
        # Each commission has one mode and independently passes the existing gates.
        request = replace(card.request, write_authorized=False, readback_verified=False)
        evaluated.append(CardResult(card.function, request.mode, evaluate(request), card.competencies))
    evaluated = tuple(evaluated)

    usable = tuple(c for c in evaluated if c.decision.route != "blocked")
    if not usable:
        return _result("blocked", "blocked", "all_commission_branches_blocked", mission=mission,
                       cards=evaluated, available=(),
                       missing=mission.required_competencies)

    effective = {x for c in evaluated if c.decision.route != "blocked" for x in c.competencies}
    missing_after_gates = tuple(x for x in mission.required_competencies if x not in effective)
    if missing_after_gates:
        return _result("blocked", "blocked", "required_competency_branch_blocked", mission=mission,
                       cards=evaluated, available=tuple(sorted(effective)), missing=missing_after_gates)

    if model_count == 1:
        independence = "not_independent_single_model"
    elif all(c.request.independent_agents_verified for c in cards):
        independence = "verified_by_operator"
    else:
        independence = "not_verified"

    if mission.write_requested:
        if not mission.write_authorized:
            state, persistence = "candidate", "READ_ONLY"
            reason = "write_not_authorized_candidate_only"
        elif not mission.destination.strip():
            state, persistence = "pending_unverified", "pending_unverified"
            reason = "exact_destination_required"
        elif mission.destination_gate_passed is False:
            return _result("blocked", "blocked", "destination_gate_denied", mission=mission,
                           cards=evaluated, independence=independence,
                           persistence="READ_ONLY", available=available)
        elif not mission.mutation_previewed or mission.destination_gate_passed is not True:
            state, persistence = "pending_unverified", "pending_unverified"
            reason = "preview_and_destination_gate_required"
        elif not mission.execution_verified:
            state, persistence = "pending_unverified", "pending_unverified"
            reason = "execution_not_verified"
        elif not mission.observed_readback.strip() or not mission.readback_source.strip():
            state, persistence = "pending_unverified", "pending_unverified"
            reason = "observed_readback_required_before_acceptance"
        else:
            state, persistence = "accepted", "readback_observed"
            reason = "accepted_after_execution_and_observed_readback"
    else:
        state, persistence = "candidate", "READ_ONLY"
        reason = "candidate_deliverable_no_mutation_requested"

    blocked_branches = tuple(c for c in evaluated if c.decision.route == "blocked")
    reasons = (reason, "blocked_commission_branch_present") if blocked_branches else (reason,)
    return _result(state, "commissioned", *reasons, mission=mission, cards=evaluated,
                   independence=independence, persistence=persistence, available=tuple(sorted(effective)))
