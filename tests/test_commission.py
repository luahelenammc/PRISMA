# SPDX-License-Identifier: Apache-2.0
import unittest

from reference.gate import MODES, Request
from reference.commission import CommissionCard, MissionEnvelope, evaluate_commission


class CommissionContractTests(unittest.TestCase):
    def mission(self, **changes):
        values = dict(
            objective="Review a bounded change",
            deliverable="A candidate patch and review notes",
            jurisdiction="public repository",
            bounded=True,
            authorized=True,
            source_inspected=("README.md",),
            source_gaps=(),
            output_contract="Patch candidate plus test report",
            boundaries=("no remote writes",),
            source_changed=True,
            useful_backlog=False,
        )
        values.update(changes)
        return MissionEnvelope(**values)

    def card(self, request=None, **changes):
        values = dict(function="review", question="Does this preserve the contract?",
                      request=request or Request("table"), mandate="check stated invariants",
                      allowed_knowledge=("inspected source",), output="review notes",
                      criteria=("tests pass",), dependencies=(), destination="candidate",
                      competencies=("review",))
        values.update(changes)
        return CommissionCard(**values)

    def test_no_mission_is_explicit_no_eligible_mission(self):
        d = evaluate_commission(None)
        self.assertEqual((d.state, d.route), ("no_eligible_mission", "no_work"))

    def test_simple_work_uses_direct_after_mission_authority_gate(self):
        self.assertEqual(evaluate_commission(None, simple=True).state, "no_eligible_mission")
        unauthorized = evaluate_commission(self.mission(authorized=False), simple=True)
        direct = evaluate_commission(self.mission(), simple=True)
        self.assertEqual(unauthorized.state, "blocked")
        self.assertEqual(direct.state, "direct")

    def test_omitted_authority_and_source_state_do_not_default_to_eligible(self):
        omitted_authority = evaluate_commission(MissionEnvelope("task", "artifact"), simple=True)
        omitted_source = evaluate_commission(MissionEnvelope("task", "artifact", bounded=True, authorized=True))
        self.assertEqual(omitted_authority.state, "blocked")
        self.assertEqual(omitted_source.state, "no_source_delta")

    def test_mission_level_direct_sufficiency_is_explicit(self):
        d = evaluate_commission(self.mission(direct_sufficient=True), (self.card(),))
        self.assertEqual(d.state, "direct")

    def test_unchanged_source_with_useful_backlog_remains_eligible(self):
        d = evaluate_commission(self.mission(source_changed=False, useful_backlog=True), (self.card(),))
        self.assertEqual((d.state, d.route), ("candidate", "commissioned"))
        self.assertEqual(d.deliverable, "A candidate patch and review notes")

    def test_unchanged_source_without_backlog_is_distinct_no_source_delta(self):
        d = evaluate_commission(self.mission(source_changed=False), (self.card(),))
        self.assertEqual((d.state, d.route), ("no_source_delta", "no_work"))

    def test_resource_denial_defers_explicitly(self):
        d = evaluate_commission(self.mission(), (self.card(),), resource_granted=False)
        self.assertEqual((d.state, d.route), ("defer_resource", "defer"))

    def test_missing_skill_and_tool_defer_explicitly(self):
        skill = evaluate_commission(self.mission(), (self.card(),), skill_available=False)
        tool = evaluate_commission(self.mission(), (self.card(),), tool_available=False)
        self.assertEqual(skill.state, "defer_skill")
        self.assertEqual(tool.state, "defer_tool")

    def test_unbounded_or_unauthorized_mission_blocks(self):
        unbounded = evaluate_commission(self.mission(bounded=False), (self.card(),))
        unauthorized = evaluate_commission(self.mission(authorized=False), (self.card(),))
        self.assertEqual(unbounded.state, "blocked")
        self.assertEqual(unauthorized.state, "blocked")

    def test_incomplete_envelope_or_card_defers(self):
        missing_artifact = evaluate_commission(self.mission(deliverable=""), (self.card(),))
        missing_card = evaluate_commission(self.mission(), ())
        missing_question = evaluate_commission(self.mission(), (self.card(question=""),))
        self.assertEqual(missing_artifact.state, "defer_commission")
        self.assertEqual(missing_card.state, "defer_commission")
        self.assertEqual(missing_question.state, "defer_commission")

    def test_missing_required_competency_defers_instead_of_silently_accepting(self):
        d = evaluate_commission(self.mission(required_competencies=("review", "legal")), (self.card(),))
        self.assertEqual((d.state, d.missing_competencies), ("defer_competency", ("legal",)))

    def test_existing_consent_gate_is_preserved(self):
        r = Request("mirror", "mirror", sources=("consented corpus",), consent=False)
        d = evaluate_commission(self.mission(required_competencies=("review",)), (self.card(request=r),))
        self.assertEqual(d.state, "blocked")
        self.assertEqual(d.cards[0].decision.route, "blocked")

    def test_existing_high_risk_gate_is_preserved(self):
        r = Request("table", "private", high_risk=True, identifiable=True)
        d = evaluate_commission(self.mission(required_competencies=("review",)), (self.card(request=r),))
        self.assertEqual(d.state, "blocked")

    def test_existing_high_risk_educational_route_is_preserved(self):
        r = Request("table", high_risk=True, educational=True)
        d = evaluate_commission(self.mission(), (self.card(request=r),))
        self.assertEqual(d.cards[0].decision.route, "synthetic_educational")

    def test_modes_and_labels_remain_existing_prisma_values(self):
        self.assertEqual(MODES, {"lens", "mask", "table", "mirror", "counterproof", "world", "reception"})
        d = evaluate_commission(self.mission(), (self.card(request=Request("lens", sources=("S1",))),))
        self.assertEqual(d.cards[0].mode, "lens")
        self.assertEqual(d.cards[0].decision.label, "supported_interpretation")
        self.assertNotIn(d.route, MODES)

    def test_separate_commissions_apply_independent_mode_gates(self):
        lens = self.card(function="documentary", request=Request("lens", sources=("S1",)))
        mirror = self.card(function="mirror", request=Request("mirror", "mirror", sources=("C1",)))
        d = evaluate_commission(self.mission(), (lens, mirror))
        self.assertEqual(d.cards[0].decision.label, "supported_interpretation")
        self.assertEqual(d.cards[1].decision.route, "blocked")
        self.assertEqual((d.cards[0].mode, d.cards[1].mode), ("lens", "mirror"))

    def test_one_direct_card_does_not_redirect_whole_mission(self):
        direct_card = self.card(request=Request("table", simple=True), competencies=("scope",))
        reviewer = self.card(request=Request("counterproof"), competencies=("review",))
        d = evaluate_commission(self.mission(required_competencies=("scope", "review")), (direct_card, reviewer))
        self.assertEqual(d.route, "commissioned")
        self.assertEqual(d.cards[0].decision.route, "direct")

    def test_blocked_branch_is_preserved_without_inventing_quorum(self):
        blocked = self.card(request=Request("mirror", "mirror", consent=False), competencies=("mirror",))
        usable = self.card(request=Request("counterproof"), competencies=("review",))
        d = evaluate_commission(self.mission(), (blocked, usable))
        self.assertEqual(d.state, "candidate")
        self.assertEqual(d.cards[0].decision.route, "blocked")
        self.assertEqual(d.available_competencies, ("review",))
        self.assertIn("blocked_commission_branch_present", d.reasons)

    def test_all_branches_blocked_cannot_accept_mutation_without_required_competencies(self):
        blocked = self.card(request=Request("mirror", "mirror", consent=False), competencies=("mirror",))
        mission = self.mission(
            write_requested=True,
            write_authorized=True,
            destination="repository main",
            mutation_previewed=True,
            destination_gate_passed=True,
            execution_verified=True,
            observed_readback="commit:abc123",
            readback_source="repository HEAD",
        )
        d = evaluate_commission(mission, (blocked,))
        self.assertEqual((d.state, d.route), ("blocked", "blocked"))
        self.assertEqual(d.cards[0].decision.route, "blocked")
        self.assertEqual(d.available_competencies, ())
        self.assertIn("all_commission_branches_blocked", d.reasons)

    def test_unauthorized_write_stays_read_only_candidate(self):
        m = self.mission(write_requested=True)
        d = evaluate_commission(m, (self.card(request=Request("table", write_authorized=True)),))
        self.assertEqual((d.state, d.persistence), ("candidate", "READ_ONLY"))

    def test_readback_declaration_alone_never_accepts(self):
        m = self.mission(write_requested=True, write_authorized=True,
                         destination="repository main", mutation_previewed=True,
                         destination_gate_passed=True, execution_verified=True)
        r = Request("table", write_authorized=True, readback_verified=True)
        d = evaluate_commission(m, (self.card(request=r),))
        self.assertEqual((d.state, d.persistence), ("pending_unverified", "pending_unverified"))

    def test_no_execution_verification_stays_pending(self):
        m = self.mission(write_requested=True, write_authorized=True,
                         destination="repository main", mutation_previewed=True,
                         destination_gate_passed=True)
        r = Request("table", write_authorized=True)
        d = evaluate_commission(m, (self.card(request=r),))
        self.assertEqual(d.state, "pending_unverified")

    def test_observed_readback_is_required_for_acceptance(self):
        m = self.mission(write_requested=True, write_authorized=True, execution_verified=True,
                         destination="repository main", mutation_previewed=True,
                         destination_gate_passed=True, observed_readback="commit:abc123",
                         readback_source="repository HEAD")
        r = Request("table", write_authorized=True)
        d = evaluate_commission(m, (self.card(request=r),))
        self.assertEqual((d.state, d.persistence), ("accepted", "readback_observed"))

    def test_readback_without_observation_source_stays_pending(self):
        m = self.mission(write_requested=True, write_authorized=True, execution_verified=True,
                         destination="repository main", mutation_previewed=True,
                         destination_gate_passed=True, observed_readback="commit:abc123")
        r = Request("table", write_authorized=True, readback_verified=True)
        d = evaluate_commission(m, (self.card(request=r),))
        self.assertEqual(d.state, "pending_unverified")

    def test_write_acceptance_requires_preview_and_destination_gate(self):
        m = self.mission(write_requested=True, write_authorized=True, execution_verified=True,
                         destination="repository main", observed_readback="commit:abc123",
                         readback_source="repository HEAD")
        d = evaluate_commission(m, (self.card(request=Request("table")),))
        self.assertEqual(d.state, "pending_unverified")
        denied = self.mission(write_requested=True, write_authorized=True,
                              destination="repository main", mutation_previewed=True,
                              destination_gate_passed=False)
        blocked = evaluate_commission(denied, (self.card(),))
        self.assertEqual(blocked.state, "blocked")

    def test_single_model_roles_are_not_independent(self):
        r1 = Request("table", independent_agents_verified=True)
        r2 = Request("counterproof", independent_agents_verified=True)
        d = evaluate_commission(self.mission(), (self.card(request=r1), self.card(function="check", request=r2)), model_count=1)
        self.assertEqual(d.independence, "not_independent_single_model")

    def test_multiple_models_require_operator_verification(self):
        d = evaluate_commission(self.mission(), (self.card(),), model_count=2)
        verified = evaluate_commission(self.mission(), (self.card(request=Request("table", independent_agents_verified=True)),), model_count=2)
        self.assertEqual(d.independence, "not_verified")
        self.assertEqual(verified.independence, "verified_by_operator")


if __name__ == "__main__":
    unittest.main()
