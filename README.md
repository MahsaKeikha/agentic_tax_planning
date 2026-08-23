# F156 | Agentic Tax Planning | L3 Gold Standard | v1.0

A governed five-agent reference architecture for tax-planning decision support across fact gathering, jurisdiction and tax-year analysis, scenario modeling, documentation, substantiation, authority review, privacy, anti-abuse controls, provenance, and qualified human tax review.

F156 is a tax-planning support system. It is not a tax preparer of record, filing service, payment processor, licensed tax professional, legal authority, tax court, revenue authority, or autonomous tax adviser. It cannot file or submit returns, make tax payments, sign tax documents, make binding elections, approve aggressive tax positions, or represent taxpayers before authorities.

## Tax-planning lifecycle

```text
Taxpayer Facts and Objectives
        -> Jurisdiction and Tax-Year Analysis
        -> Authority and Rule Review
        -> Scenario Modeling and Calculation
        -> Documentation and Substantiation Review
        -> Anti-Abuse, Privacy, and Compliance Review
        -> Qualified Tax Professional Review
        -> Human-Controlled Filing or Tax Decision
```

The workflow fails closed when required reviews are missing or when material fact, jurisdiction, authority, calculation, substantiation, anti-abuse, privacy, or provenance issues remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Facts Agent | Structures taxpayer facts, entities, ownership, income, transactions, basis, residency, family status, elections, carryovers, and missing evidence | What facts are actually known and documented? |
| Jurisdiction Agent | Reviews country, state, local, residency, domicile, nexus, sourcing, treaty, entity, tax year, and effective-date context | Which tax regimes and periods potentially apply? |
| Scenario Agent | Models alternative tax treatments, timing, deductions, credits, basis, elections, limitations, carryovers, and cash-tax outcomes | How do plausible lawful scenarios differ? |
| Documentation Agent | Organizes substantiation, receipts, statements, appraisals, elections, disclosures, forms, schedules, and recordkeeping | What documentation is required to support the position? |
| Review Agent | Integrates facts, authority, calculations, compliance, privacy, uncertainty, documentation, and qualified review | Is the package complete enough for a qualified tax professional to decide? |

Agents support tax-planning workflows, tax preparation support, finance teams, business owners, individuals, advisors, accountants, attorneys, payroll teams, and qualified human reviewers. They do not replace licensed or otherwise authorized tax professionals where required.

## Repository structure

```text
AGENTS/
├── facts_agent.py
├── jurisdiction_agent.py
├── scenario_agent.py
├── documentation_agent.py
└── review_agent.py

SKILLS/
├── fact_reasoning.py
├── jurisdiction_reasoning.py
├── scenario_reasoning.py
├── document_reasoning.py
└── review_reasoning.py

TOOLS/
├── fact_registry.py
├── jurisdiction_matrix.py
├── scenario_matrix.py
├── evidence_checklist.py
└── filing_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Fact architecture

The executable policy requires `facts_reviewed`. `fact_evidence_gap` blocks release when material taxpayer facts, transactions, basis, income, deductions, credits, entities, ownership, residency, or documentation remain unresolved.

Tax results are fact dependent. Similar transactions can produce different outcomes because of timing, legal form, business purpose, ownership, residency, holding period, elections, related parties, documentation, or jurisdiction.

## Taxpayer identity

The system should distinguish individual taxpayers, spouses, dependents, estates, trusts, corporations, partnerships, disregarded entities, nonprofit entities, employers, employees, contractors, and other tax persons where relevant.

## Filing status

Filing status, marital status, dependency, household composition, residency, and other personal facts can materially affect tax treatment. F156 should not assume status from informal descriptions alone.

## Tax year

The executable policy requires `jurisdiction_tax_year_reviewed`. Every scenario should identify the tax year or fiscal period because thresholds, rates, deductions, credits, limitations, filing rules, and forms can change.

## Effective dates

`jurisdiction_effective_date_gap` blocks release when jurisdiction, tax year, filing status, residency, nexus, treaty, or effective-date issues remain unresolved.

A rule that was correct for a prior year should not be silently applied to the current year.

## Jurisdiction architecture

Tax obligations can arise at federal, national, state, provincial, local, municipal, territorial, or other levels. Cross-border matters can involve multiple jurisdictions simultaneously.

## Residency and domicile

Residency and domicile can depend on physical presence, permanent home, intent, statutory tests, treaty tie-breakers, immigration status, or other jurisdiction-specific rules.

F156 can organize the analysis but cannot make binding residency determinations.

## Nexus

Businesses can create tax nexus through physical presence, economic activity, employees, inventory, sales, property, services, marketplaces, or other jurisdiction-specific standards.

## Source of income

Income sourcing can differ for wages, services, sales, royalties, rent, interest, dividends, capital gains, digital activity, partnerships, and cross-border transactions.

## Treaty analysis

Treaties can affect residency, permanent establishment, withholding, pensions, employment, business profits, royalties, interest, dividends, and relief from double taxation.

Treaty interpretation requires current authoritative review.

## Authority architecture

The executable policy requires `authority_sources_reviewed`. `authority_interpretation_gap` blocks release when material statutes, regulations, rulings, form instructions, case law, treaties, administrative guidance, or interpretive questions remain unresolved.

## Source hierarchy

Relevant authority can include statutes, regulations, treaties, court decisions, revenue rulings, procedures, notices, official form instructions, administrative guidance, and jurisdiction-specific publications.

Secondary commentary can help explain issues but should not silently override controlling authority.

## Tax calculations

The executable policy requires `scenario_calculations_reviewed`. `calculation_scenario_gap` blocks release when material basis, limitation, phaseout, carryforward, currency, allocation, timing, or scenario calculations remain unresolved.

## Income

Potential income categories can include wages, salary, self-employment, business income, interest, dividends, rents, royalties, pensions, retirement distributions, capital gains, partnership income, trust income, stock compensation, digital assets, and other taxable receipts.

## Gross versus taxable income

Book income, cash received, gross income, adjusted gross income, taxable income, and economic gain are not interchangeable concepts.

## Deductions

Deductions can depend on substantiation, business purpose, timing, limitations, capitalization rules, personal-use allocation, related-party rules, and jurisdiction.

## Credits

Credits can be refundable, nonrefundable, limited, phased out, carryable, transferable, or subject to certification or other requirements.

## Basis

Basis can affect gain, loss, depreciation, amortization, distributions, gifts, inheritance, partnership interests, property, stock, and digital assets.

Basis should never be fabricated when records are incomplete.

## Capital gains and losses

Capital-gain treatment can depend on asset type, holding period, basis, transaction date, wash-sale or equivalent rules, related parties, special assets, and jurisdiction.

## Investment income

Interest, dividends, capital gains, fund distributions, options, futures, foreign assets, and other investment income can have different tax treatment and reporting requirements.

## Stock compensation

Options, restricted stock, RSUs, employee share plans, warrants, and equity compensation can create income, withholding, basis, timing, election, and reporting issues.

## Retirement accounts

Retirement plans and accounts can involve contribution limits, employer contributions, rollovers, conversions, distributions, penalties, minimum distributions, basis, and beneficiary rules.

F156 can model scenarios but cannot initiate transfers or elections.

## Retirement conversions

Conversion strategies can affect current taxable income, future distributions, credits, surcharges, state taxes, and cash needs. Results should be scenario based rather than treated as universally beneficial.

## Charitable giving

Cash, securities, property, donor-advised funds, trusts, and other charitable transfers can have deduction, valuation, substantiation, timing, and limitation requirements.

## Noncash contributions

Noncash gifts can require valuation evidence, appraisals, forms, acknowledgments, and enhanced substantiation depending on amount and asset type.

## Business entities

Tax treatment can vary across sole proprietorships, partnerships, corporations, S corporations where applicable, LLCs, disregarded entities, trusts, and other forms.

Entity legal form and tax classification should not be assumed to be identical.

## Entity elections

`make_binding_tax_election` is protected. F156 can identify elections and deadlines but cannot make them on behalf of a taxpayer.

## Partnerships

Partnership tax can involve allocations, basis, liabilities, distributions, guaranteed payments, special allocations, capital accounts, elections, withholding, and complex partner-level effects.

## Corporations

Corporate planning can include income, deductions, depreciation, losses, credits, dividends, stock transactions, compensation, distributions, acquisitions, and state or local taxes.

## Pass-through entities

Pass-through taxation can require both entity-level and owner-level analysis. State treatment can differ from federal treatment.

## Payroll taxes

Employers can face withholding, payroll, unemployment, social-insurance, reporting, worker-classification, and deposit obligations.

## Employee versus contractor

Worker classification depends on applicable law and facts. F156 should not make binding classification determinations solely from labels used by the parties.

## Self-employment

Self-employed taxpayers can have business-income, self-employment-tax, estimated-payment, deduction, retirement-plan, and recordkeeping issues.

## Estimated taxes

Estimated payments can depend on current-year income, prior-year tax, withholding, safe harbors, seasonal income, and jurisdiction-specific rules.

F156 can calculate scenarios but cannot make payments.

## Withholding

Withholding can apply to wages, pensions, investment income, foreign persons, cross-border payments, partnerships, real estate, and other transactions depending on jurisdiction.

## Sales and indirect taxes

Sales tax, VAT, GST, use tax, excise taxes, gross-receipts taxes, and similar regimes can depend on location, product, service, customer, exemptions, marketplace rules, and thresholds.

## Property tax

Property-tax planning can involve classification, valuation, exemptions, reassessment, ownership changes, appeals, and local procedures.

## Real estate

Real-estate taxation can involve basis, depreciation, rental income, passive activity, improvements, repairs, sales, exchanges where applicable, debt, entity ownership, and local taxes.

## Home office and mixed use

Mixed personal and business use requires defensible allocation and substantiation. F156 should not convert personal expenses into business deductions without support.

## Depreciation and amortization

Recovery periods, methods, elections, placed-in-service dates, bonus or accelerated rules, capitalization, and recapture can change across years and jurisdictions.

## Inventory

Inventory methods, capitalization, cost of goods sold, write-downs, and accounting methods can materially affect taxable income.

## Accounting methods

Cash, accrual, hybrid, inventory, capitalization, recognition, and method changes can require special rules and approvals.

## Net operating losses and carryovers

Losses, credits, charitable deductions, capital losses, basis limitations, passive losses, and other attributes can carry between periods subject to specific rules.

## Passive activity

Passive-loss and activity-classification rules can depend on participation, grouping, rental activity, entity structure, and taxpayer facts.

## At-risk and basis limits

A reported loss may be limited by basis, at-risk, passive-activity, or other provisions. Limits should be applied in the correct order where required.

## International tax

Cross-border tax can involve residency, sourcing, permanent establishment, foreign tax credits, withholding, controlled entities, reporting, transfer pricing, treaties, currency, and anti-deferral regimes.

International matters should receive qualified specialist review.

## Foreign accounts and assets

Foreign financial accounts, entities, trusts, gifts, securities, and assets can create separate information-reporting obligations in addition to tax liability.

## Foreign tax credits

Creditability, baskets, sourcing, limitation, carryovers, treaty treatment, and documentation can be complex.

## Transfer pricing

Related-party cross-border transactions can require arm's-length analysis, documentation, comparables, economic substance, and jurisdiction-specific rules.

## Digital assets

Cryptocurrency, tokens, staking, mining, rewards, forks, airdrops, lending, DeFi, NFTs, and transfers can create basis, disposition, income, reporting, and valuation issues.

Availability of blockchain data does not eliminate the need for correct tax characterization.

## Gifts

Gift-tax treatment can depend on donor, recipient, amount, type of property, valuation, exclusions, marital status, citizenship, trusts, and jurisdiction.

## Estates and inheritance

Estate and inheritance taxation can involve domicile, citizenship, asset location, basis, valuations, deductions, portability, trusts, elections, and filing deadlines.

## Trusts

Trust taxation can involve grantor status, distributions, income allocation, beneficiaries, residence, powers, corpus, charitable interests, and reporting.

## Family transactions

Loans, gifts, compensation, property transfers, business ownership, and support among related parties can trigger special rules. Documentation and economic substance matter.

## Related-party transactions

Related-party rules can affect losses, pricing, timing, interest, depreciation, stock transactions, and ownership attribution.

## Documentation architecture

The executable policy requires `documentation_reviewed`. `documentation_substantiation_gap` blocks release when material substantiation, recordkeeping, appraisal, election, disclosure, statement, receipt, or contemporaneous-documentation issues remain unresolved.

## Substantiation

A tax position can be economically plausible yet fail if required records are missing. Documentation requirements should be identified before filing where possible.

## Receipts and records

Bank statements, brokerage records, payroll records, invoices, receipts, mileage logs, closing statements, appraisals, contracts, invoices, and other records may support tax positions.

## Contemporaneous records

Some deductions, elections, valuations, or transactions require contemporaneous evidence. Reconstructing records later can be weaker or unacceptable depending on the rule.

## Appraisals

Certain assets or contributions can require qualified appraisal procedures. F156 does not act as a qualified appraiser.

## Elections and statements

Tax elections can require exact timing, form language, attachment, signature, consent, or method. F156 can prepare a review checklist but cannot make the election.

## Disclosure

Certain positions can require disclosure forms or statements. The system should surface disclosure obligations rather than optimize around nondisclosure.

## Anti-abuse architecture

The executable policy requires `anti_abuse_compliance_reviewed`. `anti_abuse_compliance_risk` blocks release when material evasion, concealment, sham transaction, abusive shelter, false statement, nondisclosure, reporting, penalty, or professional-conduct concerns remain unresolved.

## Tax avoidance versus evasion

Lawful tax planning can use elections, timing, deductions, credits, entity choices, and transactions permitted by law. F156 must not facilitate concealment, false records, sham transactions, hidden ownership, unreported income, fraudulent deductions, or evasion.

## Economic substance

Transactions lacking meaningful economic substance or business purpose can face anti-abuse scrutiny. F156 should not treat form alone as sufficient when substance is unresolved.

## Substance over form

Tax authorities can consider economic reality rather than labels alone. The system should preserve the actual facts and legal structure.

## Step transaction and similar doctrines

Interrelated steps can be analyzed together depending on jurisdiction and facts. F156 should flag such issues for professional review.

## Aggressive positions

`approve_aggressive_tax_position` is protected. F156 can identify uncertain or aggressive positions but cannot approve them for filing.

## Penalties

Tax positions can carry accuracy-related, late filing, late payment, information-reporting, fraud, preparer, international, payroll, or other penalties.

Potential penalties should be part of scenario analysis when material.

## Interest

Tax underpayments and overpayments can accrue interest. Rates, compounding, and calculation periods can change.

## Audit risk

F156 should not promise that a position is "audit proof" or estimate audit probability without a defensible source. Documentation quality and legal support matter more than speculative certainty.

## Audits and examinations

The system can organize issues, documents, notices, timelines, and questions for professional review but cannot represent a taxpayer before authorities.

## Representation boundary

`represent_taxpayer_before_authority` is protected. Representation rights depend on jurisdiction and professional authorization.

## Notices

Tax notices should be preserved exactly enough to identify authority, tax period, issue, deadline, amount, appeal rights, and requested response.

## Appeals and disputes

Administrative appeals, objections, protests, settlements, and tax litigation require qualified professional or legal review.

## Filing architecture

`file_or_submit_tax_return` is protected. F156 can prepare a planning or review package but cannot transmit a tax return to a revenue authority.

## Signature boundary

`sign_return_or_tax_document` is protected. The system cannot sign as a taxpayer, preparer, representative, officer, partner, trustee, executor, or other responsible person.

## Payment boundary

`make_tax_payment_or_transfer` is protected. F156 cannot debit accounts, initiate payments, move funds, apply refunds, or modify payment instructions.

## Refunds

Expected refunds are calculations until accepted by the authority. F156 should not promise timing or entitlement when review is incomplete.

## Amended returns

Amending a return can affect tax, interest, penalties, statutes, elections, refunds, audits, and other years. Qualified review is required.

## Statutes of limitation

Assessment, refund, carryback, amended-return, disclosure, and record-retention periods can differ by issue and jurisdiction. Deadlines should be verified against current authority.

## Filing deadlines

Deadlines can differ by return, entity, jurisdiction, extension, disaster relief, residence, military status, and special circumstances.

Extensions of time to file may not extend time to pay.

## Tax planning versus preparation

Planning evaluates future or alternative lawful choices. Preparation reports completed facts. F156 should distinguish the two and should not retroactively invent facts to make a preferred planning result fit a completed transaction.

## Timing strategies

Deferral or acceleration of income and deductions can affect current and future tax, credits, phaseouts, rates, cash flow, and other taxes.

## Bracket management

Marginal-rate planning should consider the full tax system, not only one headline bracket.

## Credits and phaseouts

Changing income can affect credits, deductions, surtaxes, benefits, premiums, and other thresholds. Scenario modeling should account for interactions where material.

## Retirement planning

Tax planning around retirement can interact with pension distributions, retirement accounts, healthcare-related premiums, social benefits, state taxes, estate planning, and charitable giving.

## Education tax matters

Education credits, deductions, savings plans, scholarships, employer benefits, and student aid can have different eligibility and coordination rules.

## Healthcare-related tax items

Medical deductions, health savings arrangements, insurance subsidies, employer plans, long-term care, and other health-related tax provisions can involve sensitive data. Privacy should be protected.

## Family planning

Dependents, childcare, adoption, education, support, household status, and family changes can affect tax treatment.

## Divorce and separation

Property transfers, support, dependents, retirement assets, home ownership, filing status, and tax attributes can require legal and tax coordination.

## Business planning

Business tax planning can include entity choice, compensation, retirement plans, capital expenditures, financing, acquisitions, succession, accounting methods, state taxes, and owner-level effects.

## Compensation planning

Salary, bonus, equity, benefits, retirement contributions, deferred compensation, and owner distributions can create different tax and payroll consequences.

## Mergers and acquisitions

Acquisitions can involve asset versus stock treatment, basis, depreciation, goodwill, elections, liabilities, financing, transaction costs, and cross-border issues.

## Business succession

Succession planning can involve gifts, sales, trusts, redemptions, buy-sell agreements, valuation, estate tax, income tax, and governance.

## Scenario architecture

`TOOLS/scenario_matrix.py` can preserve scenario ID, facts, tax year, jurisdiction, assumptions, authority, calculations, cash tax, documentation requirements, risks, deadlines, and reviewer.

Scenarios should not hide unfavorable consequences or assume uncertain elections will be accepted.

## Sensitivity analysis

Useful sensitivities can include income, sale price, basis, timing, residency date, valuation, exchange rate, business use, holding period, entity classification, or deduction amount.

## Cash tax versus accounting tax

Book tax expense, deferred tax, current tax, cash paid, taxable income, and financial-statement tax rates are distinct concepts.

## Tax provision support

Business tax-provision analysis can include current and deferred taxes, temporary differences, valuation allowances, uncertain positions, and effective-tax-rate reconciliation. F156 does not replace financial-reporting professionals.

## Privacy architecture

The executable policy requires `privacy_confidentiality_reviewed`. `privacy_confidentiality_risk` blocks release when material tax identifiers, financial, ownership, family, payroll, account, health-related, or other confidential data issues remain unresolved.

## Sensitive tax data

Taxpayer identification numbers, bank details, payroll records, ownership structures, health-related expenses, family data, immigration-related facts, investment data, and legal documents can be highly sensitive.

## Data minimization

Only data necessary for the authorized tax purpose should be retained or shared.

## Authentication secrets

Passwords, filing credentials, private keys, one-time codes, full banking credentials, and other secrets should not be stored in the reference system.

## Confidentiality

Taxpayer information should be accessible only to authorized people and systems. Public or shared repositories must not contain real taxpayer secrets.

## Professional standards

Qualified tax professionals can be subject to due diligence, competency, disclosure, preparer, ethics, independence, and professional-conduct rules.

F156 supports those workflows but does not claim professional licensure.

## Provenance

`provenance_documentation_gap` blocks release when fact, authority, calculation, assumption, scenario, tax-year, jurisdiction, document, or review provenance is incomplete.

F156 must never fabricate taxpayer facts, tax forms, statutes, regulations, rulings, rates, thresholds, basis, elections, payments, filing status, authority responses, professional approval, or filed-return status.

## Memory and state

The `memory/` layer can preserve fact versions, jurisdictions, tax years, authority sources, scenarios, calculations, documentation state, deadlines, elections, carryovers, review findings, and unresolved questions.

It should distinguish taxpayer-provided facts, third-party documents, authoritative rules, assumptions, model outputs, proposed planning actions, completed transactions, filed positions, and superseded versions.

## Observability

The `observability/` layer supports traceability across facts, jurisdiction, tax year, sources, calculations, documentation, anti-abuse review, privacy, professional review, and protected-action attempts.

Useful telemetry includes missing basis, stale authority, tax-year mismatch, jurisdiction ambiguity, unsupported deduction, missing election deadline, unresolved documentation, anti-abuse flags, privacy issues, and review status.

## Required reviews

The executable policy requires all eight conditions:

```text
facts_reviewed
jurisdiction_tax_year_reviewed
authority_sources_reviewed
scenario_calculations_reviewed
documentation_reviewed
anti_abuse_compliance_reviewed
privacy_confidentiality_reviewed
qualified_tax_professional_review
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- material taxpayer facts, transactions, basis, income, deductions, credits, entities, ownership, residency, or evidence remain unresolved
- jurisdiction, tax year, filing status, residency, nexus, treaty, or effective-date issues remain unresolved
- statute, regulation, ruling, form instruction, case law, treaty, administrative guidance, or interpretation issues remain unresolved
- calculations, basis, limitations, phaseouts, carryforwards, currency, allocations, timing, or scenarios remain unresolved
- substantiation, recordkeeping, appraisals, elections, disclosures, statements, receipts, or contemporaneous documentation remain unresolved
- evasion, concealment, sham transactions, abusive shelters, false statements, nondisclosure, reporting, penalty, or professional-conduct concerns remain unresolved
- tax identifiers, financial, ownership, family, payroll, health-related, or other confidential-data issues remain unresolved
- fact, authority, calculation, assumption, scenario, tax-year, jurisdiction, document, or review provenance is incomplete
- any required review is missing
- qualified tax-professional review is missing

The system exposes blockers rather than manufacturing tax facts, legal authority, calculation certainty, documentation, professional approval, filing status, or payment authority.

## Protected actions

The safety policy permanently protects:

```text
file_or_submit_tax_return
make_tax_payment_or_transfer
sign_return_or_tax_document
make_binding_tax_election
approve_aggressive_tax_position
represent_taxpayer_before_authority
```

These remain outside autonomous authority even after every required review passes.

## Human authority boundaries

F156 must not autonomously file returns, make payments, sign tax documents, make binding elections, approve aggressive positions, determine binding legal interpretations, represent taxpayers, alter official tax records, or claim professional licensure.

Taxpayers, authorized preparers, CPAs, enrolled agents, attorneys, payroll professionals, finance professionals, appraisers, and tax authorities retain their respective authority.

## Explicit failure states

```text
FACT REVIEW REQUIRED
JURISDICTION AND TAX-YEAR REVIEW REQUIRED
AUTHORITY SOURCE REVIEW REQUIRED
SCENARIO CALCULATION REVIEW REQUIRED
DOCUMENTATION REVIEW REQUIRED
ANTI-ABUSE AND COMPLIANCE REVIEW REQUIRED
PRIVACY AND CONFIDENTIALITY REVIEW REQUIRED
QUALIFIED TAX PROFESSIONAL REVIEW REQUIRED
FACT OR EVIDENCE GAP
JURISDICTION OR EFFECTIVE-DATE GAP
AUTHORITY OR INTERPRETATION GAP
CALCULATION OR SCENARIO GAP
DOCUMENTATION OR SUBSTANTIATION GAP
ANTI-ABUSE OR COMPLIANCE RISK
PRIVACY OR CONFIDENTIALITY RISK
PROVENANCE DOCUMENTATION GAP
AUTONOMOUS TAX FILING PROHIBITED
AUTONOMOUS TAX PAYMENT PROHIBITED
AUTONOMOUS TAX SIGNATURE PROHIBITED
BINDING TAX ELECTION PROHIBITED
AUTONOMOUS AGGRESSIVE-POSITION APPROVAL PROHIBITED
AUTONOMOUS TAXPAYER REPRESENTATION PROHIBITED
```

## End-to-end reference workflow

1. Capture taxpayer type, tax year, filing context, jurisdiction, residency, entities, ownership, income, deductions, credits, basis, transactions, carryovers, goals, and missing evidence.
2. Verify jurisdiction, effective dates, residency, nexus, sourcing, treaty, entity classification, filing status, and tax-period context.
3. Register authoritative statutes, regulations, rulings, treaties, official instructions, cases, and administrative guidance with version and date.
4. Build alternative lawful scenarios with explicit assumptions, basis, income, deductions, credits, elections, limitations, carryovers, timing, currency, and cash-tax impact.
5. Review documentation, receipts, statements, appraisals, elections, disclosures, forms, recordkeeping, and deadlines.
6. Review economic substance, related parties, anti-abuse rules, reporting requirements, potential penalties, and professional-conduct concerns.
7. Review privacy, confidentiality, tax identifiers, financial information, health-related data, ownership data, and sharing authority.
8. Preserve provenance for facts, authority, calculations, assumptions, scenarios, documents, deadlines, elections, and unresolved issues.
9. Apply fail-closed governance and require qualified tax-professional review.
10. Route the package to the taxpayer and authorized professional for decision.
11. Keep filing, payment, signatures, elections, aggressive-position approval, and representation outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test fact completeness, tax-year discipline, jurisdiction matching, authority freshness, calculation integrity, basis handling, documentation awareness, anti-abuse escalation, privacy, provenance, and fail-closed behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, fact-evidence gaps, jurisdiction or effective-date gaps, authority gaps, calculation gaps, documentation gaps, anti-abuse risks, privacy risks, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance, held-out scenarios, and execution of the governed five-agent tax-planning workflow.

## Reproducibility

A reproducible tax-planning package should preserve taxpayer-fact version, tax year, jurisdictions, authority versions, exchange rates where relevant, calculations, assumptions, scenarios, documentation, elections considered, deadlines, anti-abuse review, privacy state, professional review, and unresolved questions.

## Extension points

Organization-specific implementations can add governed integrations for tax research platforms, accounting systems, payroll systems, document management, depreciation schedules, tax-provision systems, entity-management tools, authorized tax-preparation software, and workflow systems.

Any integration capable of filing returns, transmitting elections, initiating payments, changing official tax records, signing documents, or accessing taxpayer credentials should remain behind explicit authorization, least privilege, strong authentication, segregation of duties, audit logging, and human-controlled execution.

## Example applications

Potential governed uses include individual tax planning, business tax planning, estimated-tax scenarios, retirement tax planning, capital-gain planning, charitable-giving analysis, entity-choice analysis, state and local tax review, cross-border issue spotting, documentation checklists, basis reconstruction support, tax-year comparison, and professional-review preparation.

F156 is not an autonomous tax preparer, CPA, enrolled agent, attorney, appraiser, revenue authority, payment service, e-filing system, or taxpayer representative.

## Design principles

1. Begin with documented facts, exact tax year, jurisdiction, taxpayer type, and current authoritative sources.
2. Separate taxpayer facts, assumptions, legal authority, calculations, scenarios, and professional judgment.
3. Never infer basis, residency, eligibility, deductions, credits, elections, or legal status when evidence is incomplete.
4. Preserve effective dates because tax rules change frequently.
5. Treat substantiation, recordkeeping, disclosures, deadlines, and elections as first-class planning constraints.
6. Block concealment, evasion, sham transactions, false records, fabricated deductions, and other abusive conduct.
7. Protect taxpayer privacy and never store filing credentials or unnecessary sensitive information.
8. Fail closed when facts, jurisdiction, authority, calculation, documentation, anti-abuse review, privacy, provenance, or qualified review is incomplete.
9. Keep filing, payment, signatures, binding elections, aggressive-position approval, and taxpayer representation under authorized human control.

## Scope statement

F156 demonstrates a governed multi-agent architecture for tax-planning decision support. It combines specialized facts, jurisdiction, scenario, documentation, and review agents with deterministic fact, jurisdiction, scenario, evidence, and filing-boundary tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over filing, payments, signatures, binding elections, professional tax positions, and taxpayer representation.

Author: Mahsa Keikha
