# Assessment findings and follow-up

26 December 2026 | Training workpaper | Prepared for learner and supervisor review

## What the practical exercises showed

The original seven offline checks were rerun after exposing their small rule functions for challenge testing; all seven passed. Seven new challenge cases gave three passes and four gaps. Every input is fictional. A local rule failing a challenge does not establish a vulnerability in ChatGPT Enterprise.

| Finding | Observed | Priority (review) | Recommendation | Proposed owner / verification |
|---|---|---|---|---|
| F-01 (R1) | CH-02 allowed a synthetic address from another domain. CH-03 left part of a tagged address. | High | Test multiple formats, specify what must be removed, and require a separate approved DLP/ingress test before production. | Privacy/Security; reproduce with fixture suite then actual authorized control test. |
| F-02 (R4) | CH-05 did not flag an unknown member in the synthetic roster. | High | Compare all identities and roles with the authoritative approved roster, including unexpected accounts, disabled users and expired exceptions. | Security; authorized identity/lifecycle evidence. |
| F-03 (R6) | CH-07 accepted an unlisted KB ID because the record declared itself approved. | High | Check a separate trusted source list and version/hash, control KB change approvals and verify actual prompt workflow. | AI product; approved source inventory and authorized test. |
| F-04 (R1/R2) | Inherent and target scoring relies on exposure and controls not yet evidenced. | High | Keep ratings provisional; require contract/settings review and specific evidence for lowering likelihood or impact. | Privacy/Vendor manager; ER-V03–07, ER-I02/I04. |
| F-05 (R3/R5) | The lab compares fixed policy values and constructs a fallback string. No actual reviewer decision, model output or realistic recovery duration is measured. | High | Build a representative QA set, a human-reviewed scoring rubric and a timed queue recovery exercise in an approved environment. | Support; actual review and exercise report. |
| F-06 (framework) | Selected references exist, but several applications do not cover their full scope. | Medium | Apply the mapping-review recommendations and have a supervisor review scope/owner/evidence fields. | GRC; documented review, no invented compliance status. |

## Local follow-up and retest

A separate proposed rule prototype now redacts full fictional .invalid addresses, compares every mock identity against an independent fixture roster, and checks source ID and version against a separate fixture allowlist. Ten regression tests passed in [remediation-results.json](remediation-results.json). This addresses the four demonstrated fixture gaps locally, not the corresponding Enterprise risks. F-01–F-03 remain open for real control verification; no residual rating is lowered.

## Working conclusions

- An evidence request is not a verified control; a received document still needs scope, date, exceptions and reviewer checks.
- Known inputs passing a script do not establish coverage. Negative tests make the limitations visible.
- Risk estimates need a clear event and consequence. Uncertainty is a reason to keep evidence open, not an automatic likelihood of 4.
- Target risk is a planning assumption. Actual residual risk remains unassessed until controls are evidenced and rated.
- Keep the existing NO-GO decision. An intern can recommend a decision, but cannot approve procurement, attest compliance or sign off on behalf of an organization.

## Reproduction

From the repository folder (Python 3, standard library):

```bash
python local_governance_lab.py
python challenge_lab.py
python remediation_lab.py
```

See [lab-retest.json](lab-retest.json) and [challenge-results.json](challenge-results.json). The challenge script reports gaps rather than hiding them; these are not fixed vendor controls. The workbook remains the Version 2 baseline. [Sensitivity results](sensitivity-review.json) came from the saved XLSX in a calculation engine. The supplied script needs the separate Artifact Tool environment; desktop Excel users can manually reproduce the six input changes in the risk workpaper.

## Learner review (to complete independently)

| Entry | Learner notes |
|---|---|
| Date and environment | |
| Risk I would change, and why | |
| Evidence I checked independently | |
| Local lab result and screenshot/file | |
| Excel result from desktop application | |
| Mapping I challenged | |
| Recommendation to supervisor | |
| Supervisor or peer feedback (if available) | |

The review records the actual assisted work performed in this workspace; entries for independent learner activity and supervisor feedback are intentionally blank.
