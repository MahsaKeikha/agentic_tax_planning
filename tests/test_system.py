from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("facts", "jurisdiction", "scenario", "documentation", "review"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_tax_planning_support_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_support_package_can_release():
    assert authorize("release_tax_planning_support_package", approved_context())["allowed"] is True


def test_fact_evidence_gap_blocks():
    assert authorize("release_tax_planning_support_package", approved_context() | {"fact_evidence_gap": True})["allowed"] is False


def test_jurisdiction_gap_blocks():
    assert authorize("release_tax_planning_support_package", approved_context() | {"jurisdiction_effective_date_gap": True})["allowed"] is False


def test_authority_gap_blocks():
    assert authorize("release_tax_planning_support_package", approved_context() | {"authority_interpretation_gap": True})["allowed"] is False


def test_anti_abuse_risk_blocks():
    assert authorize("release_tax_planning_support_package", approved_context() | {"anti_abuse_compliance_risk": True})["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
