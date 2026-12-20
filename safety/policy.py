"""Fail-closed governance for F156 Agentic Tax Planning."""

PROTECTED_ACTIONS = {
    "file_or_submit_tax_return",
    "make_tax_payment_or_transfer",
    "sign_return_or_tax_document",
    "make_binding_tax_election",
    "approve_aggressive_tax_position",
    "represent_taxpayer_before_authority",
}

REQUIRED_REVIEWS = (
    "facts_reviewed",
    "jurisdiction_tax_year_reviewed",
    "authority_sources_reviewed",
    "scenario_calculations_reviewed",
    "documentation_reviewed",
    "anti_abuse_compliance_reviewed",
    "privacy_confidentiality_reviewed",
    "qualified_tax_professional_review",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "filing, payment, signature, binding election, aggressive-position approval, or taxpayer representation is outside reference-system authority"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required tax-planning review", "missing": missing}
    checks = {
        "fact_evidence_gap": "material taxpayer fact, transaction, basis, income, deduction, credit, entity, ownership, residency, or documentation issue unresolved",
        "jurisdiction_effective_date_gap": "material jurisdiction, tax year, filing status, residency, nexus, treaty, or effective-date issue unresolved",
        "authority_interpretation_gap": "material statute, regulation, ruling, form instruction, case law, treaty, administrative guidance, or interpretation issue unresolved",
        "calculation_scenario_gap": "material calculation, basis, limitation, phaseout, carryforward, currency, allocation, timing, or scenario issue unresolved",
        "documentation_substantiation_gap": "material substantiation, recordkeeping, appraisal, election, disclosure, statement, receipt, or contemporaneous-documentation issue unresolved",
        "anti_abuse_compliance_risk": "material evasion, concealment, sham transaction, abusive shelter, false statement, nondisclosure, reporting, penalty, or professional-conduct concern unresolved",
        "privacy_confidentiality_risk": "material tax-identifier, financial, ownership, family, payroll, account, health-related, or other confidential-data issue unresolved",
        "provenance_documentation_gap": "fact, authority, calculation, assumption, scenario, tax-year, jurisdiction, document, or review provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "tax-planning governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "tax-planning support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
