# AI Vendor Risk Assessment | ChatGPT Enterprise

**GRC and AI governance portfolio case study — Version 2.1 review, 26 December 2026**

A simulated Third-Party Risk Management (TPRM) assessment for fictional ExampleCo's customer support team. The proposed ChatGPT Enterprise workspace drafts replies using approved knowledge base excerpts; a human agent reviews every draft before an external ticketing system sends it.

> **NO-GO for production and any live synthetic Enterprise pilot.** No vendor contacted; no actual contract, independent assurance report or tenant inspected. All PT tests remain NOT RUN. The local LAB exercises are training results, not enterprise evidence. AI-assisted educational project; individual learner validation remains pending.

## Start here

| Artifact | Purpose |
|---|---|
| [Master workbook](AI_Vendor_Risk_Master_V2.xlsx) | 25 linked assessment, vendor due diligence, evidence, testing and monitoring worksheets |
| [Assessment](assessment.md) | Detailed context, risks, NIST mapping, control requirements, references and gates |
| [Pilot plan](pilot_test_plan.md) | 12 proposed Enterprise tests and six prerequisites, NOT RUN |
| [Validation report](VALIDATION-REPORT.md) | Actual offline exercises, formula checks and outstanding issues |
| [Offline script](local_governance_lab.py) and [results](lab-results.json) | Reproducible deterministic synthetic data checks |
| [Formula test results](formula-results.json) | Calculation-engine tests and observed dashboard changes |
| [Original workbook](AI_Vendor_Risk_Workbook.xlsx) | Original three-sheet baseline retained for comparison |
| [Change log](CHANGELOG.md) | Version 2 and follow-up review changes |
| [Risk scoring workpaper](RISK-REVIEW.md) | Six independent scenario challenges and score justification |
| [NIST mapping review](NIST-MAPPING-REVIEW.md) | 22 RMF references and 11 profile action IDs checked against official publications |
| [Findings and follow-up](FINDINGS-REVIEW.md) | Negative tests, open gaps, proposed actions and learner notes |

## Workflow

```mermaid
flowchart TD
 A[Supplier intake and criticality] --> B[Scope and data inventory]
 B --> C[Identify and assess inherent risk]
 C --> D[Map controls and proposed treatments]
 D --> E[Request evidence and verify controls]
 E --> F[Evaluate current residual risk]
 F --> G{Gate and owner approval}
 G -->|No| H[Remediate or stop]
 G -->|Yes| I[Limited rollout and monitoring]
 H --> D
 I --> F
```

## How to use the workbook

1. Read Executive Dashboard and Assessment Methodology. Understand the draft 12-month scoring horizon and risk appetite.
2. Complete Vendor Profile, Vendor Intake, Vendor Criticality, Data Inventory and Data Flow. Confirm the exact product, intended purpose, jurisdiction and data scope.
3. Use the AI Risk Register, criteria and 5×5 matrix. Explain every likelihood and impact rating. Inputs must be integers 1–5; a missing or invalid score is Unassessed, not zero.
4. Review Risk Treatment Plan and NIST mappings. Validate references using authorized material. Proposed controls are not effective controls.
5. Use Vendor Due Diligence, Shared Responsibility, Evidence Request Tracker, Contract Review and Control Gap Assessment. Assign genuine dates and reviewers. Only mark Verified after reviewing actual authorized evidence.
6. Use Pilot Test Plan and Test Results Tracker. LAB means local synthetic fixture; PT means the proposed Enterprise pilot/evidence test.
7. Record findings and corrective actions, examine Risk Acceptance, review gate status and monitor. Workbook status is a decision aid; real approval requires management and documented evidence.

## Baseline findings

| Metric | Result |
|---|---:|
| Canonical risks | 6 |
| Supplemental considerations, unscored | 3 |
| Critical / high inherent | 2 / 3 |
| Current residual unassessed | 9 |
| Vendor / internal evidence requests | 12 / 8 |
| Verified vendor evidence | 0 |
| Enterprise tests executed | 0 of 12 |
| Local synthetic checks executed | 7 |

All ratings are hypothetical. Targets are not measured residual scores. Organization-defined risk bands: 1–5 Low, 6–10 Moderate, 11–15 High, 16–25 Critical.

### Executive dashboard

![Dashboard](Dashboard-V2.png)

### Risk matrix

![Risk matrix](Risk-Matrix-V2.png)

## Reproduce the practical exercises

Python 3, no external packages:

```bash
python local_governance_lab.py
```

The script checks synthetic redaction, dummy marker detection, seeded policy mistakes, fixture roster roles, KB approval, an offline fallback example and evidence hashing. No model request or tenant session is used. Passing these checks does not demonstrate a real person's performance, model accuracy, DLP, SSO, SCIM or production control effectiveness.

For spreadsheet tests, open a copy of the master workbook. Change AI Risk Register G6 (R1 inherent likelihood), check I6 and J6 and the dashboard critical count. Restore 4; try invalid/blank inputs and observe validation or Unassessed. See [formula test results](formula-results.json). Desktop Excel was not used by the calculation check engine.

## Sources and limitations

- [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1)
- [NIST AI 600-1 Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI domain verification](https://help.openai.com/en/articles/8871611-verifying-your-domain-for-openai-identity)
- [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data)
- [OpenAI data and inference residency](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)

The follow-up source review checked all 22 existing RMF references and 11 selected profile action IDs against the official NIST publications. Mapping relevance was reviewed, not implementation. The remaining vendor references have not been comprehensively verified. Neither restricted assurance reports nor actual commercial agreements have been received. Not a security attestation, legal opinion, certification or real procurement decision.

## Follow-up review results

Six alternative risk scenarios were tested on an imported copy of the saved workbook (6/6 passed). Seven baseline local checks were rerun (7/7 passed). Seven negative cases exposed four fixture-rule gaps. A separate proposed local remedy passed ten regression cases; see the findings workpaper. Enterprise controls remain unverified. The baseline workbook was unchanged. No live Enterprise test or real sign-off was performed.

## Independent learner next steps

Challenge at least three risk ratings, review selected NIST actions, execute the local script independently, reproduce spreadsheet checks in desktop Excel, record personal findings and commit your own review. Actual Enterprise tests require proper authorization and access; never publish real customer data, credentials or restricted vendor reports.

## License

See [LICENSE](LICENSE) for separate license scopes: original documentation under CC BY 4.0; original code under MIT; third-party referenced material excluded.

**Portfolio owner:** Sagar Chhetri | B.Tech CSE (Cybersecurity)
