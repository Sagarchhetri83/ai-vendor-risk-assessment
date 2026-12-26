# NIST mapping review

26 December 2026 | Source review, not a conformity finding

Sources read directly: [NIST AI 100-1, January 2023](https://doi.org/10.6028/NIST.AI.100-1), Tables 1–4, printed pages 22–24, 26–28, 29–31 and 32–33; [NIST AI 600-1, July 2024](https://doi.org/10.6028/NIST.AI.600-1), selected action tables, printed pages 17, 20–21, 31 and 41–42. Page numbers refer to printed page labels, not PDF viewer offsets. The 22 RMF references and 11 selected profile action IDs were compared against the official PDFs. The meanings below are brief scenario-specific interpretations. These are selected links to the framework, not a certification checklist or an assertion of implementation.

## AI RMF 1.0

**Relevant** means the proposed activity is relevant to the referenced outcome; **Partial** means the mapping needs a stronger or more specific proposed activity. All operating evidence is open.

| Reference | Review | Reviewer note / evidence needed |
|---|---|---|
| GOVERN 1.1 | Relevant | Obtain jurisdiction and legal applicability assessment; do not assume every named law applies. |
| GOVERN 1.2 | Relevant | Approved acceptable-use and human-review procedure, not just a draft. |
| GOVERN 1.7 | Relevant | Test exit, access removal, retention/deletion and alternative workflow. |
| GOVERN 6.1 | Relevant | Supplier due diligence and third-party usage rights review. |
| GOVERN 6.2 | Relevant | Document tested contingency and incident escalation for third-party failure. |
| MAP 1.1 | Partial | Scope is a start; add intended users, impacts, assumptions, benefits and evaluation criteria. |
| MAP 2.3 | Partial | Vendor opacity alone is not a test-design approach. Describe sampling, representativeness, selection, metrics, constraints and evaluation records. |
| MAP 3.5 | Relevant | Define reviewer responsibility and measure review effectiveness. |
| MAP 4.1 | Partial | Component inventory alone is not a legal/technical risk mapping. Link each component to identified risks and rights. |
| MAP 5.1 | Partial | Scores document an estimate; add beneficial impacts, supporting exposure assumptions and affected parties. |
| MEASURE 2.5 | Relevant | Test a representative support dataset and document generalization limits. |
| MEASURE 2.6 | Partial | Add explicit fail-safe criteria, stop/recovery behavior and safety tolerances. |
| MEASURE 2.7 | Relevant | Evidence of actual security and resilience evaluation, not product claims. |
| MEASURE 2.10 | Relevant | Privacy assessment, retention and minimization evidence. |
| MEASURE 2.11 | Relevant | Test representative languages/segments and report errors, sample sizes and disparities. |
| MANAGE 1.3 | Relevant | Treatments, owners, deadlines and supported decision record. |
| MANAGE 2.2 | Relevant | Measure business value and quality together against manual baseline. |
| MANAGE 2.4 | Relevant | Approved pause procedure with accountable operator and tested recovery. |
| MANAGE 3.1 | Relevant | Monitor supplier evidence, changes, and actual control implementation. |
| MANAGE 3.2 | Partial | Use model-change monitoring insofar as applicable to hosted model use; record model/version visibility limits, not assert training access. |
| MANAGE 4.1 | Partial | Include customer/agent complaint feedback, overrides, exit, recovery and change mechanisms. |
| MANAGE 4.2 | Relevant | Trace improvements to measurable metrics and stakeholder feedback. |

## Generative AI Profile

| Action ID | Printed page | Review | Scenario application and limitation |
|---|---:|---|---|
| GV-6.1-001 | 20 | Relevant | Document rights and data classifications of KB material. |
| GV-6.1-005 | 21 | Partial | Use-case supplier review is suitable; add changes, provenance monitoring and anomaly escalation. |
| GV-6.1-006 | 21 | Relevant | Request contractual evaluation rights; counsel must review terms. |
| GV-6.1-007 | 21 | Partial | Add approved supplier list as well as downstream inventory. |
| GV-6.1-008 | 21 | Partial | KB versioning matters; specifically capture third-party content changes and their provenance. |
| GV-1.7-001 | 17 | Relevant | Approved workspace deactivation workflow and replacement process. |
| MS-2.5-001 | 31 | Relevant | Do not extrapolate from a few local fixtures. |
| MS-2.5-003 | 31 | Relevant | Verify source references in actual outputs before deployment and during monitoring. |
| MS-2.5-005 | 31 | Partial | Record test and KB data provenance; request training-data provenance information from supplier, note unavailable information. |
| MG-2.4-002 | 42 | Relevant | Escalate incidents to designated risk authority when stop criteria are met. |
| MG-2.4-004 | 42 | Relevant | Define and regularly revisit deactivation thresholds relative to appetite. |

The workbook's use-case prioritization of the 12 profile risk categories should not imply low residual risk for unverified safeguards. In particular, revise the labels for harmful/abusive content and CBRN relevance to **lower relevance to the defined business purpose; residual unassessed**. Environmental impact belongs in a broader supplier review. Neither a vendor filter claim nor the narrow scope proves effective controls.

**Recommended additional mappings:** GV-6.1-009 for procurement diligence; GV-6.2-006 for fallback testing; GV-1.3-002 for deployment thresholds; MAP 2.2 for documented knowledge limits and oversight; MEASURE 2.1 for evaluation artifacts; MANAGE 1.4 for residual risk record. Not a requirement to implement every profile action.
