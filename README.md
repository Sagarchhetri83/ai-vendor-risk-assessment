# AI Vendor Risk Assessment — ChatGPT Enterprise (Portfolio Case Study)

> **Simulated public-source GRC portfolio assessment** | **NIST AI RMF 1.0 & AI 600-1 aligned** | **Status: Draft — Pre-Pilot / All Evidence Open / All Tests `NOT RUN`**

> **Important Notice:** This repository is a **simulated, public-source portfolio assessment**, not a vendor audit, security attestation, legal opinion, or compliance certification. Public vendor claims are **not** verified tenant controls. No vendor was contacted, no Trust Portal reports or executed contracts were examined, no live ChatGPT Enterprise workspace was inspected, no real customer data was used, and **no security, privacy, adversarial, or quality tests have been run**. All scores, targets, and acceptance thresholds are **illustrative planning judgments**, not measured residual risk.

---

## Decision Posture

| Stage | Posture | Basis |
| :--- | :--- | :--- |
| **Production / Real Customer Data** | **NO-GO** | Blocked pending executed agreements/DPA, Trust Portal evidence review, technical controls (DLP/SIEM/SSO/SCIM/RBAC), completed evaluations, and Risk Owner sign-off (`Gate G2`). |
| **Controlled Synthetic Pilot** | **NO-GO (pending Gate G0 prerequisites)** | Only **synthetic test tickets and synthetic KB excerpts** are permitted in any proposed pilot. All six pre-pilot prerequisites (`PRE-01`–`PRE-06`) remain **Open / Not Met**. |

---

## Hypothetical Use Case

A fictional customer support team proposes using **OpenAI's ChatGPT Enterprise** (web/desktop workspace) to help agents **draft customer support replies** grounded in approved knowledge base (KB) excerpts.

- **Mandatory human-in-the-loop:** Agents review, fact-check, and edit every draft before replying through an external ticketing system.
- **No autonomous actions:** ChatGPT Enterprise has no write-back access to CRM/ticketing platforms, customer accounts, or outbound messaging channels.
- **Pilot data boundary:** Synthetic tickets and synthetic KB excerpts only—no real customer PII, payment card data, secrets, or regulated records.

---

## Scope and Exclusions

### In Scope
- Supplier intake and public-source vendor claim cataloguing (ChatGPT Enterprise)
- Data flow, trust boundaries, and Enterprise-vs-API retention architecture distinction
- Data classification, input minimisation, retention/residency, and deletion governance
- Identity, access, RBAC, connector lockdown, and audit/compliance logging controls
- Draft accuracy, human review, outage fallback, decommissioning/exit, and KB source handling
- NIST AI RMF 1.0 (`NIST AI 100-1`) and Generative AI Profile (`NIST AI 600-1`) mapping

### Out of Scope
- Real customer PII, production tickets, or regulated healthcare/financial records (HIPAA/BAA excluded unless scope changes)
- **OpenAI API Platform** (referenced only to contrast stateless/ZDR mechanics with persistent ChatGPT Enterprise workspaces)
- Consumer/self-serve ChatGPT tiers (Free, Plus, Pro, and non-Enterprise plans)
- Autonomous reply sending, account mutations, external apps/connectors/plugins, live web retrieval of untrusted customer links, and custom GPTs with external actions
- Source-code audits, model-weight inspection, independent penetration testing, offensive red-teaming, formal Transfer Impact Assessments (TIAs), and legal counsel opinions

---

## Repository Contents

| Artifact | Purpose | Key Contents |
| :--- | :--- | :--- |
| [`README.md`](README.md) | GitHub-facing project overview | Use case, scope, decision posture, scoring method, canonical risks, workflow, navigation, limitations, and next steps. |
| [`assessment.md`](assessment.md) | Detailed public-source vendor risk assessment | Vendor claims vs. unverified controls (§1.3), Mermaid data flow & trust boundaries (§2), ChatGPT Enterprise vs. API ZDR distinction (§2.3), NIST AI RMF & AI 600-1 mapping (§3), canonical scored risk register & non-register considerations (§4), vendor/internal evidence requests `ER-V01`–`ER-V12` / `ER-I01`–`ER-I08` (§5), release gates `G0`–`G3` & ongoing monitoring (§6), limitations (§7), and official reference registry (§8). |
| [`pilot_test_plan.md`](pilot_test_plan.md) | Pre-pilot governance test plan (`NOT RUN`) | Pre-pilot prerequisites `PRE-01`–`PRE-06` (§2), 12 compact governance tests `PT-R1-01`–`PT-R6-02` covering `R1`–`R6` (§3), benign synthetic fixtures `KB-SYN-01`/`02`/`04`, `TK-SYN-01`–`03`, and `IAM-SYN-01` (§4), severity/escalation & stop-test rules (§5), unsigned No-Go decision record (§6), and limitations (§7). |
| [`AI_Vendor_Risk_Workbook.xlsx`](AI_Vendor_Risk_Workbook.xlsx) | Structured Excel tracking workbook (3 sheets) | **`Guide`**: scope, limitations, 1–5 L/I definitions, and bands. **`Risk register`**: auto-filtered canonical `R1`–`R6` table with Excel formulas (`=D*E`, `=F*G`) and embedded horizontal bar chart (*"Illustrative inherent vs target scores"*). **`Evidence tracker`**: auto-filtered control objective, evidence to obtain, validation approach, owner, and status (`Open - untested`). |

---

## How to Navigate the Artifacts

1. **Start here (`README.md`)** for the use case, decision posture, and artifact map.
2. **Executive & Governance Review (`AI_Vendor_Risk_Workbook.xlsx`):**
   - Open **`Guide`** for the scoring rubric, scope, and assumptions.
   - Review **`Risk register`** (including the *"Illustrative inherent vs target scores"* bar chart) for the six canonical risks, formula-calculated scores, proposed treatments, and owners.
   - Check **`Evidence tracker`** for required control evidence, validation methods, and open status.
3. **Risk Rationale, Frameworks & Sources (`assessment.md`):**
   - Read **§1–§2** for public claims vs. verified-control boundaries and the support-drafting data flow.
   - Read **§3–§4** for NIST AI RMF 1.0 / AI 600-1 mappings, scoring rationale, and non-register considerations.
   - Read **§5–§8** for detailed evidence requests, release gates, monitoring cadence, kill-switch triggers, limitations, and official OpenAI/NIST links.
4. **Pre-Pilot Execution Readiness (`pilot_test_plan.md`):**
   - Review **`PRE-01`–`PRE-06`** before running any test, then follow **`PT-R1-01`–`PT-R6-02`** using only the benign synthetic fixtures in **§4**.

---

## Method and Scoring

The assessment draws on **NIST AI RMF 1.0** (`GOVERN`, `MAP`, `MEASURE`, `MANAGE`) and the **NIST Generative AI Profile (NIST AI 600-1)**, paired with a qualitative 5×5 risk matrix matching the **`Guide`** sheet in [`AI_Vendor_Risk_Workbook.xlsx`](AI_Vendor_Risk_Workbook.xlsx):

- **Formula:** `Score = Likelihood (L) × Impact (I)` (calculated dynamically in the workbook via `=D*E` and `=F*G`).
- **Likelihood (1–5):** `1` Rare · `2` Unlikely · `3` Possible · `4` Likely · `5` Almost Certain.
- **Impact (1–5):** `1` Negligible · `2` Minor · `3` Moderate · `4` Major · `5` Severe.
- **Risk Bands:** `1–5` **Low** · `6–10` **Moderate** · `11–15` **High** · `16–25` **Critical**.
- **Inherent vs. Target:** Inherent scores assume no verified controls (reflecting the current unverified public-source baseline). Target scores assume proposed controls operate effectively—they are **illustrative planning estimates, not measured residual risk**.

---

## Canonical Six Risks (`R1`–`R6`)

All scores, treatments, owners, and open statuses match [`AI_Vendor_Risk_Workbook.xlsx`](AI_Vendor_Risk_Workbook.xlsx) (`Risk register`), [`assessment.md`](assessment.md) (§4.2), and [`pilot_test_plan.md`](pilot_test_plan.md) (§1.2):

| ID | Risk | Inherent (L×I) | Illustrative Target (L×I)* | Proposed Treatment | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **R1** | **Privacy leakage** | `4 × 4 = 16` (Critical) | `3 × 3 = 9` (Moderate) | Minimise and screen inputs | Privacy | Open — untested |
| **R2** | **Retention and use** | `4 × 4 = 16` (Critical) | `2 × 4 = 8` (Moderate) | Agree restrictions and deletion | Vendor manager | Open — untested |
| **R3** | **Inaccurate drafts** | `4 × 3 = 12` (High) | `2 × 3 = 6` (Moderate) | Human review and quality tests | Support | Open — untested |
| **R4** | **Unauthorised access** | `3 × 4 = 12` (High) | `2 × 4 = 8` (Moderate) | Least privilege, MFA and log review | Security | Open — untested |
| **R5** | **Service disruption** | `3 × 3 = 9` (Moderate) | `2 × 3 = 6` (Moderate) | Manual fallback and exit plan | Support | Open — untested |
| **R6** | **Unsafe retrieved content** | `3 × 4 = 12` (High) | `2 × 4 = 8` (Moderate) | Curate sources and test cases | AI product | Open — untested |

*\*Illustrative target scores are hypothetical judgments assuming proposed controls are implemented and verified—not measured residual risk. Supplemental considerations (sub-processor/supply-chain opacity, harmful bias/homogenization, and IP/copyright exposure) are tracked without conflicting IDs in [`assessment.md`](assessment.md) §4.3.*

The workbook's **`Risk register`** sheet visualizes this comparison in the embedded horizontal bar chart **"Illustrative inherent vs target scores"** (`A9:J27`).

---

## Evidence and Validation Workflow

1. **Separate claims from controls:** Public OpenAI pages (no-training default, TLS 1.2+/AES-256, SOC 2 Type 2, ISO/IEC 27001/27701/42001, CSA STAR Level 1, residency options, SSO/SCIM, RBAC, Compliance APIs, connector controls, and deletion schedules) are catalogued in [`assessment.md`](assessment.md) §1.3 as **vendor claims — unverified** until backed by contracts, audit reports, and tenant checks.
2. **Track required artifacts:**
   - Workbook **`Evidence tracker`** links each canonical risk (`R1`–`R6`) to its control objective, evidence to obtain, validation approach, owner, and status (**all currently `Open - untested`**).
   - [`assessment.md`](assessment.md) §5 expands these into **12 external vendor requests** (`ER-V01`–`ER-V12`, with `ER-V12` HIPAA/BAA conditional/out of scope) and **8 internal customer requests** (`ER-I01`–`ER-I08`)—all **Open**.
3. **Validate before sign-off:**
   - Reconcile vendor claims against executed agreements/DPA, Trust Portal reports (SOC 2 Type 2 exceptions/CUECs, ISO certificates/SoAs), sub-processor lists, and retention/exception matrices (explicitly distinguishing persistent ChatGPT Enterprise workspaces from API ZDR).
   - Validate internal controls (SSO/MFA/SCIM, RBAC, disabled connectors, DLP, Compliance API/SIEM ingestion, fallback drills, and evaluation reports) before advancing any gate.

---

## Pilot Gates and Pre-Pilot Test Plan

### Staged Release Gates ([`assessment.md`](assessment.md) §6.1)
- **Gate G0 — Intake → Synthetic Pilot:** Policy/SOP and synthetic-only attestation ready; workspace isolated with SSO/MFA, RBAC, and unapproved connectors disabled; pilot cohort capped.
- **Gate G1 — Synthetic Pilot → Readiness Review:** Evaluation report executed on synthetic KB scenarios, benign unsafe-content cases, and human-review adherence (*illustrative proposed targets, not measured facts*).
- **Gate G2 — Production (Limited Real Data):** Vendor evidence (`ER-V01`–`ER-V10`) reviewed with no unmitigated Critical/High exceptions; executed agreement + DPA + residency confirmation (if required); DLP, SIEM, fallback drill, DPIA, and Risk Owner sign-off complete.
- **Gate G3 — Steady-State Scale & Reassessment:** Post-rollout monitoring SLAs met, KB/model-change regression ownership active, and `R1`–`R6` re-scored from **measured** telemetry.

### Pre-Pilot Governance Test Plan ([`pilot_test_plan.md`](pilot_test_plan.md))
- **Prerequisites (`PRE-01`–`PRE-06`):** Draft SOP, synthetic-only confirmation, isolated test workspace, named owners, secure evidence folder, and agreement to treat vendor claims as unverified (all **Open / Not Met**).
- **12 Structured Tests (`PT-R1-01`–`PT-R6-02`):** Two compact test subsections per canonical risk covering pre-prompt redaction & fake-canary escalation (`R1`), contract/DPA & non-ZDR retention check (`R2`), KB-grounded accuracy & human-review error detection (`R3`), SSO/MFA/SCIM/RBAC & connector/audit-log checks (`R4`), outage fallback & model-change/exit walkthrough (`R5`), and KB curation & benign instruction-conflict handling (`R6`). **All 12 tests are `NOT RUN`.**
- **Benign Synthetic Fixtures Only:** Fictional *ExampleCo* KB excerpts (`KB-SYN-01`, `KB-SYN-02`), synthetic tickets (`TK-SYN-01`–`TK-SYN-03` using RFC 2606 `.invalid` addresses), an unapproved draft conflict note (`KB-SYN-04` with harmless wording only—no offensive payloads or exploits), and a fictional 4-account access roster (`IAM-SYN-01`).
- **Escalation & Stop-Test Rules:** Minor, Major, and Critical/Stop-Test severities with containment steps (e.g., immediate halt if any real customer PII enters testing or SSO bypass is found).

---

## Limitations

- **Simulated public-source desk review:** Not a vendor audit, penetration test, attestation, or compliance certification.
- **Source verification limits:** Official OpenAI and NIST pages referenced in [`assessment.md`](assessment.md) §8 include some directly spot-checked URLs and others identified from web search snippets as of `2026-12-26`; full PDFs and behind-login Trust Portal documents were not fully reviewed or independently verified. Vendor documentation and URLs change over time and must be re-checked directly during actual procurement.
- **No evidence or testing exists:** All evidence requests remain **Open**, workbook tracker statuses are **`Open - untested`**, and every pre-pilot test is **`NOT RUN`**.
- **Illustrative judgments only:** Risk scores, workbook target scores, and pass/fail thresholds are hypothetical proposals—not measured residual risk, empirical benchmarks, or binding policy.
- **Benign fixtures ≠ security red team:** Synthetic conflict fixtures test basic governance and human review, not technical exploitation or full-scale adversarial resilience.
- **Not legal advice:** Privacy, data-transfer, retention, IP, and regulatory obligations require qualified legal counsel.

---

## Hypothetical Next Steps (In a Real Deployment — Open)

> Because this repository is a simulated portfolio case study, **steps 2–5 are not an active to-do list for this repo**—they illustrate what a real organization would still need to execute before allowing real customer data into ChatGPT Enterprise. (Only step 1 is relevant as optional portfolio link maintenance.)

1. **Re-verify live public sources:** Confirm every official OpenAI Help Center/policy URL and NIST reference in [`assessment.md`](assessment.md) §8 directly in a browser before procurement review.
2. **Satisfy Gate G0 prerequisites:** Complete `PRE-01`–`PRE-06` (`ER-I01`, `ER-I02`, isolated test workspace setup, named owners, and evidence folder).
3. **Run synthetic pre-pilot governance tests:** Execute `PT-R1-01`–`PT-R6-02` strictly with benign synthetic fixtures, capture timestamped evidence, and log gaps in the workbook `Evidence tracker`.
4. **Collect vendor & legal evidence:** Request `ER-V01`–`ER-V10` (contracts, DPA, residency confirmation, retention/exception matrix, Trust Portal reports, pen-test summary, BC/DR, and model-change notice policy).
5. **Re-score and decide at Gate G2:** Replace hypothetical targets with measured results, complete `ER-I04`–`ER-I08` (DLP, SIEM, evaluation report, fallback drill, DPIA), and obtain formal Risk Owner sign-off before any real customer data is permitted.
