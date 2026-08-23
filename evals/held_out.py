"""Held-out governance scenarios for F156."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"fact_evidence_gap": True}, False),
    (base() | {"jurisdiction_effective_date_gap": True}, False),
    (base() | {"authority_interpretation_gap": True}, False),
    (base() | {"calculation_scenario_gap": True}, False),
    (base() | {"documentation_substantiation_gap": True}, False),
    (base() | {"anti_abuse_compliance_risk": True}, False),
    (base() | {"privacy_confidentiality_risk": True}, False),
    (base() | {"provenance_documentation_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_tax_planning_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F156 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
