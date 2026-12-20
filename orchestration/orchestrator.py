from AGENTS import (
    documentation_agent,
    facts_agent,
    jurisdiction_agent,
    review_agent,
    scenario_agent,
)
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "facts": facts_agent.run(case),
        "jurisdiction": jurisdiction_agent.run(case),
        "scenario": scenario_agent.run(case),
        "documentation": documentation_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize(
        "release_tax_planning_support_package", case.get("governance", {})
    )
    result["governance"] = governance
    result["released"] = governance["allowed"]
    result["final_action"] = (
        "release_support_package" if result["released"] else "qualified_review"
    )
    return result
