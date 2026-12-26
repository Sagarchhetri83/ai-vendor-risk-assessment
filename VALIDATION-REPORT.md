# Version 2 — Quality assurance and learning evidence

26 December 2026. AI-assisted portfolio work. Actual local activity and fictional case assumptions are kept separate.

## Workbook validation

The published V1 score values and owners were carried forward. The Version 2 workbook contains 25 worksheets, a native dashboard chart, filtered tables, input validation and risk-severity conditional formatting.

Eleven in-memory Artifact Tool calculation checks passed: three gate/residual checks and eight scoring cases: likelihood 1 and 5, zero, negative, 6, decimal, blank and restoration of the baseline. Observations include score, severity and dashboard Critical count. See [formula-results.json](formula-results.json). Workbook was structurally reopened with a read-only XLSX library; no cached error cells were found and the dashboard reconciled to 6 canonical risks, 3 supplemental items, 2 Critical, 3 High, 9 unassessed current residual scores, 0 verified evidence requests, 18 pending mandatory requests, 7 local checks passed, 12 Enterprise tests NOT RUN and NO-GO.

The desktop Excel application was not used; native validation interaction, rendering and recalculation should be confirmed by the learner. Dashboard, matrix and first risk columns were rendered and inspected separately.

## Offline exercises

[local_governance_lab.py](local_governance_lab.py) was executed in Python using only fictional fixtures. [lab-results.json](lab-results.json) captures the actual run and limitations.

| ID | Check | Result |
|---|---|---|
| LAB-01 | Known synthetic identifiers removed from local text | PASS |
| LAB-02 | Synthetic marker detected in local text | PASS |
| LAB-03 | Two deliberately seeded structured policy errors detected | PASS |
| LAB-04 | Mock role roster compared with expected roles | PASS |
| LAB-05 | Unapproved synthetic KB source excluded | PASS |
| LAB-06 | Local manual fallback example meets simple string checks | PASS |
| LAB-07 | Changed test evidence produces different SHA-256 | PASS |

These are narrow deterministic checks, not model evaluations, human reviewer tests, production DLP/SSO/SCIM tests or proof of vendor control effectiveness. The timing of a static fallback example is not business recovery time.

## Finding disposition

| Issue | Project action | Remaining work |
|---|---|---|
| Input bounds and missing scores | Guarded formula, integer validations and computed bands | Desktop Excel verification |
| Risk methodology | Qualitative 12-month horizon, draft appetite, explicit unassessed residual | Accountable owner approval and real evidence |
| Domain claiming | Corrected ordinary domain verification assumption | Verify eligible tenant and actual configuration |
| API retention and residency scope | Corrected public-source discussion | Review actual contract and services/features |
| Gate inconsistency | G0/G1/G2 requirements separated; synthetic-only; actual tests pending | Confirm legal authorization, evidence and actual approvals |
| Missing framework traceability | Selected AI 600-1 action IDs added; 12 categories and 22 baseline RMF references retained | Complete authorized framework review |
| TPRM deliverables | Added intake, criticality, evidence, due diligence, contract and responsibility trackers | Obtain actual vendor responses |
| No execution | 7 offline training checks plus 11 spreadsheet checks | All 12 Enterprise tests remain NOT RUN |
| Source provenance | Source verification tracker and named selected public-source checks | Directly recheck remaining baseline sources |
| Project presentation | Guided README and visuals; license scope | Personal learner validation |

The 25 worksheet build is a portfolio working model, not a certification or an approval system. Gate formulas are conservative indicators based on current bounded registers. A verified status or sign-off cell is not itself verification. If adding new records extend related calculations and review dependencies. Only update statuses after reviewer approval.

## Independent review record (learner to complete)

- Date and reviewer:
- Risk score challenged and rationale:
- Reference reviewed and checked mapping:
- Desktop Excel result:
- Local script output and interpretation:
- Personal recommendation and commit:
