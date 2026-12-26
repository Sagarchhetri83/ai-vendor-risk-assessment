# Version 2 — Public-Source AI Vendor Risk Assessment: ChatGPT Enterprise (Support-Drafting Use Case)

| Field | Detail |
| :--- | :--- |
| **Document Type** | Simulated GRC Portfolio Assessment (Public-Source Desktop Review) |
| **Vendor / Product Evaluated** | OpenAI — **ChatGPT Enterprise** (workspace web/desktop app) |
| **Hypothetical Customer / Use Case** | Support team drafting replies from approved internal knowledge base (KB) excerpts; mandatory human agent review; no automated sending or account actions |
| **Framework Alignment** | NIST AI RMF 1.0 (NIST AI 100-1) & NIST Generative AI Profile (NIST AI 600-1) |
| **Assessment Date** | 2026-12-26 |
| **Status** | **Draft — Pre-Pilot / Pending Evidence & Sign-Off** |
| **Decision Posture** | **No-Go for production or real customer data.** Synthetic-data-only pilot permitted only after Gate G0 controls and approvals are completed. |

> [!WARNING]
> **Evidence & Verification Boundary:** This is a **public-source portfolio assessment** prepared strictly from publicly accessible official OpenAI and NIST sources, some directly viewed and others identified via search results and snippets. Full PDF publications and behind-login Trust Portal documents (such as SOC 2 Type 2 reports, ISO certificates, or Statements of Applicability) were **not fully reviewed or independently verified** in this session. No vendor was contacted, no contracts or DPAs were negotiated or redlined, no live ChatGPT Enterprise tenant was inspected, and **no security, privacy, adversarial, or model-quality testing was executed**. Vendor public claims are explicitly separated from tested/verified controls throughout this document. All risk scores, target scores, and release-gate thresholds are **hypothetical, illustrative GRC judgments**, not measured residual risk, assurance, legal advice, or a claim of compliance. All evidence requests and actions remain **open**.

---

## 1. Scope, Boundaries, and Vendor Claims vs. Verified Controls

### 1.1 In-Scope Components
- **Target Product:** OpenAI **ChatGPT Enterprise** workspace (browser/desktop interface for authorized support agents).
- **Workflow Covered:** Supplier intake, data classification and minimization, prompt/upload handling, knowledge-base grounding, identity and access management (SSO, SCIM, RBAC), retention/residency configuration, audit/compliance logging, draft quality and human review, vendor sub-processors, operational resilience, and exit/decommissioning.
- **Data Permitted in Proposed Pilot:** **Synthetic test tickets and synthetic KB excerpts only.** Real customer personal data (PII), payment card data, authentication secrets, and regulated health/financial records are **prohibited** until Gate G2 sign-off.
- **Human-in-the-Loop Constraint:** Support agents must review, fact-check, and edit every draft before sending through the external ticketing platform. ChatGPT Enterprise has no write access to customer accounts or outbound messaging channels.

### 1.2 Explicitly Out-of-Scope Components
- **OpenAI API Platform:** Evaluated only to contrast retention/ZDR mechanics (see Section 2.3). This assessment does **not** approve API-based integration, fine-tuning, or custom RAG middleware.
- **Consumer / Self-Serve ChatGPT Tiers:** Free, Plus, Pro, and non-Enterprise workspace plans are excluded; controls stated for ChatGPT Enterprise must not be assumed on other tiers.
- **Autonomous Actions & External Connectors:** Direct CRM/ticketing write-back, live web-browsing retrieval of untrusted customer links, third-party apps/connectors, and custom GPTs with external actions are **out of scope / disabled by default** for the proposed pilot.
- **Out-of-Scope Assurance Activities:** Source-code audit, model-weight inspection, independent penetration testing, red-teaming execution, formal Transfer Impact Assessment (TIA), and formal legal opinion.

### 1.3 Separation of Vendor Public Claims vs. Verified/Tested Controls

A foundational GRC rule in public-source assessment is that **a vendor statement surfaced from a marketing, policy, or Help Center page is a claim—not a verified or tested control.** Claims below reflect official OpenAI web search snippets (not full directly audited pages or reports). Table 1 records those claims alongside their official URLs and current verification status.

| Control Domain | Public Vendor Claim (OpenAI) | Official Source URL | Verification Status | Evidence Required to Verify |
| :--- | :--- | :--- | :--- | :--- |
| **Model Training Exclusion** | Business data (inputs and outputs) from ChatGPT Enterprise is **not** used to train OpenAI models by default. | https://openai.com/enterprise-privacy | **Vendor Claim — Unverified** | Executed Services Agreement / Order Form & DPA clause review; confirmation of any opt-in feedback exclusions. |
| **Data Ownership** | Organizations own and control their inputs and outputs (as permitted by law). | https://openai.com/enterprise-privacy | **Vendor Claim — Unverified** | Executed Services Agreement language (including IP ownership and any indemnity scope). |
| **Encryption in Transit & at Rest** | Data in transit is encrypted with **TLS 1.2+** (between customers/OpenAI and OpenAI/service providers); data at rest uses **AES-256**. | https://openai.com/enterprise-privacy | **Vendor Claim — Unverified** | SOC 2 Type 2 report cryptographic controls; independent penetration test summary; architecture whitepaper. |
| **Enterprise Key Management (EKM)** | EKM is offered so eligible enterprise customers can manage their own encryption keys. | https://help.openai.com/en/articles/20000943-openai-enterprise-key-management-ekm-overview | **Vendor Claim — Unverified** | Contract entitlement check, EKM architecture/key-revocation docs, and customer-side pilot test. |
| **SOC 2 Type 2** | OpenAI states it undergoes independent SOC 2 Type 2 examinations covering Security, Availability, Confidentiality, and Privacy for API and ChatGPT business products. | https://openai.com/security-and-privacy ; https://trust.openai.com | **Vendor Claim — Unverified** | Full SOC 2 Type 2 report from Trust Portal: audit period, auditor identity, exceptions, Complementary User Entity Controls (CUECs), and bridge letter. |
| **ISO/IEC Certifications** | OpenAI states it maintains **ISO/IEC 27001:2022**, **ISO/IEC 27701:2019**, and **ISO/IEC 42001:2023** certifications (with `27001`/`27701` supporting enterprise/API services and `42001` covering consumer and business AI products/models). | https://openai.com/security-and-privacy ; https://trust.openai.com | **Vendor Claim — Unverified** | Current certificates, accreditation body details, Statements of Applicability (SoA), and exact product scope boundaries. |
| **CSA STAR Level 1** | OpenAI states business products/API completed CSA STAR Level 1 self-assessment. | https://openai.com/security-and-privacy | **Vendor Claim — Unverified** | Copy of completed CAIQ/STAR submission from Trust Portal (note Level 1 is self-assessed, not audited). |
| **HIPAA / BAA Availability** | OpenAI states it offers a Business Associate Agreement (BAA) for eligible enterprise/developer healthcare use cases. | https://openai.com/security-and-privacy | **Vendor Claim — Out of Scope** | Not applicable to baseline non-PHI support scenario; required only if PHI is ever proposed. |
| **Data & Inference Residency** | Supports data residency (storage at rest) for eligible ChatGPT Enterprise/Edu workspaces; in-region inference is available for eligible direct customers in Europe (EEA + Switzerland), the US and UAE, subject to limitations. Storage is available in 10 stated regions (Australia, Canada, Europe [EEA + Switzerland], India, Japan, Singapore, South Korea, UAE, UK, US). | https://help.openai.com/en/articles/9903489-data-residency-for-chatgpt | **Vendor Claim — Unverified** | Written confirmation of contracted region, which features/connectors/logs are covered or excluded, and tenant screenshot after provisioning. |
| **Retention & Deletion** | Workspace admins control retention policy. When a user deletes a saved chat, it is removed from view immediately and scheduled for permanent deletion within **30 days**, subject to legal/security exceptions or prior de-identification. | https://help.openai.com/en/articles/8983778-chat-and-file-retention-in-chatgpt ; https://help.openai.com/en/articles/8809935-deleting-and-archiving-chats-in-chatgpt | **Vendor Claim — Unverified** | Exact legal/security exception matrix, backup purge schedule, confirmation of admin retention settings, and Compliance API retention interplay. |
| **Identity: SAML SSO & SCIM** | Supports SAML SSO, domain verification, and automated user/group lifecycle sync via SCIM for ChatGPT Enterprise. | https://openai.com/enterprise-privacy ; https://help.openai.com/en/articles/10011769-scim-provisioning-and-management | **Vendor Claim — Unverified** | IdP test evidence showing SSO enforcement, MFA requirement, and automated deprovisioning SLA. |
| **RBAC (Custom Roles)** | Built-in Owner/Admin/Member hierarchy plus reusable custom roles assignable directly or via synced IdP groups. | https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt | **Vendor Claim — Unverified** | Exported role matrix and proof of least-privilege separation between Admins, Owners, and Support Agents. |
| **Audit / Compliance Telemetry** | Compliance Logs Platform (immutable, append-only logs) and Stateful Compliance API for SIEM, DLP, and eDiscovery integrations; workspace-scoped Admin keys with Owner authorization required for conversation logs. | https://help.openai.com/en/articles/9261474-compliance-apis-for-enterprise-customers | **Vendor Claim — Unverified** | Event schema verification, ingestion proof into customer SIEM, retention period verification, and alerting tests. |
| **Apps / Connectors Admin Controls** | Admin controls exist to govern plugins, apps, and connectors in enterprise workspaces. | https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps | **Vendor Claim — Unverified** | Workspace policy export proving all unapproved connectors/apps/plugins are disabled for pilot users. |
| **DPA & Sub-Processors** | Public DPA framework and published sub-processor list. | https://openai.com/policies/data-processing-addendum ; https://platform.openai.com/subprocessors | **Vendor Claim — Unverified** | Executed DPA with SCCs/appropriate transfer modules, current sub-processor snapshot, and change-notice mechanism/objection rights. |
| **Incident Status & Vulnerability Disclosure** | Public real-time/historical status page and Coordinated Vulnerability Disclosure (CVD) policy. | https://status.openai.com/ ; https://openai.com/policies/coordinated-vulnerability-disclosure-policy/ | **Public Resource — Operational Claim** | Contractual incident notification SLA (e.g., 24–72 hr breach notice in DPA) and verified escalation contacts. |

---

## 2. Data Flow and Trust Boundaries

### 2.1 Hypothetical Support-Drafting Data Flow

```mermaid
flowchart LR
    T["Customer Support Ticket\n(Pilot: Synthetic Only)"] --> R["Manual Redaction &\nData Minimization\n(Customer Control)"]
    KB["Approved Internal KB\n(Curated Excerpts)"] --> A["Support Agent\n(Least-Privilege Role)"]
    R --> A
    A -->|"TB-1: TLS 1.2+ (vendor claim)\nSAML SSO / MFA"| W["ChatGPT Enterprise Workspace\n(Admin Retention Policy)"]
    IDP["Customer IdP\n(SSO / SCIM)"] <-->|"Provisioning &\nAuth Sync"| W
    CONN["Optional External Connectors\n(DISABLED in Pilot)"] -.->|"TB-2: Blocked by Default"| W
    W -->|"TB-3: Inference & Safety\n(Regional Residency if Contracted)"| LLM["OpenAI Hosted Models\n& Sub-Processors\n(AES-256 at rest, vendor claim)"]
    LLM -->|"Draft Response"| W
    W -->|"Compliance Logs / API\n(Admin/Owner Scoped)"| SIEM["Customer SIEM / DLP /\neDiscovery (Pending Setup)"]
    W -->|"Copy Draft"| HR["Mandatory Human Review\n& Fact/Policy Check\n(Agent)"]
    HR -->|"Approved Reply Only"| CRM["External Ticketing System\n(No Write-Back from AI)"]
```

### 2.2 Trust Boundary & Data Handling Breakdown

| Stage | Data Elements | Classification (Pilot → Future Prod) | Trust Boundary | Key Risk Exposure | Vendor Claim vs. Gap |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Ticket Intake & Minimization** | Customer question, order/issue context | Synthetic only → Confidential / possible PII | Customer internal → Agent desktop | Accidental paste of raw PII, credentials, or regulated data (**R1**). | **Customer-owned gap:** No automated redaction proxy exists if agents copy/paste manually into browser UI. |
| **2. KB Grounding** | Approved policy articles, troubleshooting steps | Internal / Public KB | Internal KB → Agent prompt or uploaded file | Indirect prompt injection / unsafe instructions inside KB notes (**R6**); stale policy text producing inaccurate drafts (**R3**). | Connectors disabled in pilot; manual curation required. |
| **3. Transport & Workspace Entry** | Prompt, KB excerpts, agent identity metadata | Synthetic → Confidential | **TB-1:** Customer network → OpenAI edge | Unauthorised access, shadow account usage (personal ChatGPT), token/session misuse (**R4**). | TLS 1.2+, SAML SSO, SCIM, and RBAC are **vendor claims**; tenant enforcement is **unverified / untested**. |
| **4. Inference, Safety & Sub-Processors** | Tokenized prompt, generated draft, safety signals | Synthetic → Confidential / PII | **TB-3:** OpenAI core → Cloud/sub-processors | Retention/training-use misalignment, regional transfer, abuse-monitoring access (**R2**); upstream sub-processor opacity (non-register consideration). | Regional data/inference residency (`9903489`), no-training default, and sub-processor list are **vendor claims**; contractual exceptions **unverified**. |
| **5. Workspace Storage & Deletion** | Saved chat threads, uploaded files, drafts | Synthetic → Confidential / PII | OpenAI storage (AES-256 claimed) | Persistence of sensitive drafts after ticket closure; legal/security retention exceptions (**R2**). | Admin retention control & 30-day permanent deletion window are **vendor claims**; exact backup/exception handling **unverified**. |
| **6. Compliance & Audit Logging** | Metadata, audit/auth events, conversation logs (if enabled) | Internal / Sensitive audit | **TB-4:** OpenAI → Customer SIEM | Missing telemetry prevents incident investigation; over-broad admin access to chat logs (**R4**). | Compliance Logs Platform & Stateful Compliance API (`9261474`) are **vendor claims**; ingestion not yet configured/tested. |
| **7. Human Review & Outbound Send** | AI-generated draft → final edited reply | Customer-facing | Agent → External ticketing platform | Automation bias (rubber-stamping inaccurate drafts) and wrong legal/refund promises (**R3**); tone/bias or IP concerns (non-register considerations). | Purely **customer-owned control**; no technical enforcement verified. |

### 2.3 Critical Distinction: ChatGPT Enterprise vs. OpenAI API Platform

Procurement and privacy teams frequently conflate **ChatGPT Enterprise** with the **OpenAI API Platform** regarding "Zero Data Retention" (ZDR). Official OpenAI documentation distinguishes their architectures:
- **ChatGPT Enterprise** is a **persistent collaborative workspace** designed to store chat history and uploaded files for users; retention is governed by workspace admin settings, and deleted saved chats are scheduled for permanent deletion within 30 days subject to legal/security exceptions ([Chat and file retention](https://help.openai.com/en/articles/8983778-chat-and-file-retention-in-chatgpt); [Deleting and archiving chats](https://help.openai.com/en/articles/8809935-deleting-and-archiving-chats-in-chatgpt); [Enterprise privacy](https://openai.com/enterprise-privacy)). **Do not represent ChatGPT Enterprise as "Zero Data Retention" in internal privacy records.**
- **OpenAI API Platform** (out of scope here) uses endpoint- and feature-dependent application state and separate abuse-monitoring retention. Approved ZDR applies only to eligible configurations; application state may still be retained by ineligible capabilities. See [API data controls](https://developers.openai.com/api/docs/guides/your-data).

*(If strict stateless zero-retention processing becomes a hard regulatory requirement during Gate G0/G2 privacy review, the hypothetical customer would need to re-scope toward an approved ZDR API architecture rather than ChatGPT Enterprise.)*

---

## 3. NIST AI RMF 1.0 & Generative AI Profile (NIST AI 600-1) Mapping

Mappings below align with **NIST AI 100-1** (AI RMF 1.0: [PDF](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) | [DOI](https://doi.org/10.6028/NIST.AI.100-1)), the **NIST AI RMF Playbook** ([Overview](https://airc.nist.gov/airmf-resources/playbook/) | [Govern](https://airc.nist.gov/airmf-resources/playbook/govern) | [Map](https://airc.nist.gov/airmf-resources/playbook/map) | [Measure](https://airc.nist.gov/airmf-resources/playbook/measure) | [Manage](https://airc.nist.gov/airmf-resources/playbook/manage)), and **NIST AI 600-1** (Generative AI Profile, July 2024: [DOI](https://doi.org/10.6028/NIST.AI.600-1) | [PDF](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958388)).

### 3.1 Core Function & Subcategory Mapping

| Function | Subcategory | NIST Outcome Summary | Application to ChatGPT Enterprise Support-Drafting | Related Risks & Current Status |
| :--- | :--- | :--- | :--- | :--- |
| **GOVERN** | **GOVERN 1.1** | Legal & regulatory requirements involving AI are understood, managed, and documented. | Identify GDPR/CCPA, consumer protection, sector rules, AI transparency duties, and cross-border transfer obligations before real customer data enters scope. | R1, R2 — **Open** (Legal review pending) |
| **GOVERN** | **GOVERN 1.2** | Characteristics of trustworthy AI are integrated into policies, processes, and practices. | Establish internal acceptable-use policy: human-in-the-loop required, prohibited data types, approved KB sources, citation expectations. | R1, R3 (plus bias/IP considerations) — **Open** |
| **GOVERN** | **GOVERN 1.7** | Processes exist for safely decommissioning and phasing out AI systems. | Define contract exit, data export/deletion verification, revocation of SSO/SCIM, and return to manual drafting workflows. | R2, R5 — **Open** |
| **GOVERN** | **GOVERN 6.1** | Policies/procedures address AI risks from third-party entities (incl. IP/other rights). | Execute TPRM due diligence, review DPA/Services Agreement, check OpenAI sub-processor list, confirm IP/training terms. | R2 (plus supply-chain & IP considerations) — **Open** |
| **GOVERN** | **GOVERN 6.2** | Contingency processes exist for failures or incidents in high-risk third-party AI systems. | Track `status.openai.com`, define escalation contacts, breach notification SLAs, and manual support fallback playbook. | R5 — **Open** |
| **MAP** | **MAP 1.1** | Intended purpose, context-specific laws, norms, and prospective settings are documented. | Document scope as draft-only internal agent assistance from approved KB; explicitly exclude autonomous sending and account changes. | All (R1–R6) — **Drafted in §1** |
| **MAP** | **MAP 2.3** | Scientific integrity and TEVV considerations, including experimental design, data collection and selection, system trustworthiness, and construct validation, are identified and documented. | Record that foundation model training data/weights are opaque vendor-controlled black boxes; approved KB is customer-curated. | R3 (plus supply-chain consideration) — **Open** |
| **MAP** | **MAP 3.5** | Processes for human oversight are defined, assessed, and documented. | Mandate agent review against KB source before sending; design workflow safeguards against automation bias / rubber-stamping. | R3 — **Open** |
| **MAP** | **MAP 4.1** | Approaches for mapping tech/legal risks of third-party components and IP rights are documented. | Inventory ChatGPT Enterprise workspace, browser/desktop client, optional connectors (blocked), and OpenAI sub-processors. | R6 (plus supply-chain & IP considerations) — **Open** |
| **MAP** | **MAP 5.1** | Likelihood and magnitude of identified impacts are documented. | Capture inherent vs. hypothetical target risk scoring and rationale in Section 4 Risk Register. | All (R1–R6) — **Drafted in §4** |
| **MEASURE** | **MEASURE 2.5** | Deployed AI system is demonstrated valid/reliable; generalizability limits documented. | Pre-pilot and pre-production golden-set accuracy testing across common/edge-case support tickets (**not yet executed**). | R3 — **Open (Not Tested)** |
| **MEASURE** | **MEASURE 2.6** | AI system is regularly evaluated for safety risks identified in MAP. | Adversarial testing for prompt injection, unsafe retrieved content, and policy bypass in drafted replies (**not yet executed**). | R6 — **Open (Not Tested)** |
| **MEASURE** | **MEASURE 2.7** | AI system security and resilience are evaluated and documented. | Verify SSO/SCIM/RBAC config, connector lock-down, Compliance API logging, SOC 2/ISO report review, and pen-test summary. | R4, R6 — **Open** |
| **MEASURE** | **MEASURE 2.10** | Privacy risk of the AI system is examined and documented. | Execute DPIA/privacy assessment, verify retention/residency/deletion settings, and test DLP/redaction adherence. | R1, R2 — **Open** |
| **MEASURE** | **MEASURE 2.11** | Fairness and bias are evaluated and results documented. | Sample draft quality and tone across customer segments, languages, and complaint categories (**not yet executed**). | Non-register consideration (bias/tone) — **Open (Not Tested)** |
| **MANAGE** | **MANAGE 1.3** | Responses to high-priority AI risks are developed, planned, and documented. | Assign mitigation controls, verification artifacts, owners, and release gates for canonical risks (R1–R6). | R1–R6 — **Drafted (§4–§6)** |
| **MANAGE** | **MANAGE 2.2** | Mechanisms sustain the value of deployed AI systems. | Track edit-distance, agent handle-time, draft acceptance/rejection rates, and customer satisfaction (CSAT) vs. baseline. | R3, R5 — **Open** |
| **MANAGE** | **MANAGE 2.4** | Mechanisms and roles exist to disengage/deactivate AI systems inconsistent with intended use. | Kill-switch procedure: disable workspace SSO group/access immediately on critical privacy leak, systemic hallucination, or outage. | R1, R3, R5 — **Open** |
| **MANAGE** | **MANAGE 3.1** | AI risks/benefits from third-party resources are regularly monitored and controls applied. | Monitor OpenAI sub-processors, Trust Portal updates, SOC 2/ISO renewals, and DPA amendments. | R2 (plus supply-chain consideration) — **Open** |
| **MANAGE** | **MANAGE 3.2** | Pre-trained models are monitored as part of regular system monitoring and maintenance. | Re-run regression golden-set evaluation whenever OpenAI updates or deprecates underlying default models in ChatGPT Enterprise. | R3, R5 — **Open** |
| **MANAGE** | **MANAGE 4.1** | Post-deployment monitoring plans capture user feedback, override, incident, and change mgmt. | Operational monitoring cadence, Compliance API SIEM alerts, agent feedback flags, and override logging (Section 6.2). | R1, R3, R4, R5 — **Open** |
| **MANAGE** | **MANAGE 4.2** | Measurable continual-improvement activities are integrated into updates with stakeholder engagement. | Quarterly review uniting Support, Privacy, Security, Vendor manager, and AI product to refresh KB, prompts, and risk scores. | All (R1–R6) — **Open** |

### 3.2 Completeness Check Against All 12 NIST AI 600-1 GAI Risk Categories

| # | NIST AI 600-1 Risk Category | Applicability to Support-Drafting | Risk Register Link / Disposition |
| :--- | :--- | :--- | :--- |
| 1 | **Confabulation** | **Primary** | **R3** — Fabricated policy terms, refunds, dates, or troubleshooting steps. |
| 2 | **Data Privacy** | **Primary** | **R1, R2** — Customer PII in prompts, retention/deletion exceptions, training/residency uncertainty. |
| 3 | **Human-AI Configuration** | **Primary** | **R3** — Over-reliance / automation bias leading agents to approve incorrect drafts. |
| 4 | **Information Integrity** | **Primary** | **R3** — Inaccurate or outdated replies eroding customer trust; clear disclosure considerations. |
| 5 | **Information Security** | **Primary** | **R4, R6** — Unauthorised access, missing logs, connector risk, and indirect prompt injection / unsafe retrieved content. |
| 6 | **Value Chain & Component Integration** | **Primary** | **R5** (service disruption, outage/exit, model drift) + *Non-register consideration §4.3* (sub-processor opacity & upstream model supply chain). |
| 7 | **Harmful Bias & Homogenization** | **Secondary** | *Non-register consideration §4.3* — Tone/quality disparities across languages or customer segments; overly robotic replies. |
| 8 | **Intellectual Property** | **Secondary** | *Non-register consideration §4.3* — Potential inadvertent inclusion of copyrighted or confidential third-party text; unclear output uniqueness. |
| 9 | **Dangerous, Violent, or Hateful Content** | **Low / Baseline Monitor** | Mitigated partially by vendor safety filters (unverified) and mandatory human review; include basic adversarial test cases in Gate G1. |
| 10 | **Obscene, Degrading, and/or Abusive Content** | **Low / Baseline Monitor** | Mitigated by vendor safety filters (unverified) and mandatory human review; monitored via QA sampling. |
| 11 | **CBRN Information or Capabilities** | **Out of Scope (Low Residual Relevance)** | Customer support KB drafting has no CBRN purpose; rely on standard acceptable-use policy and vendor platform safeguards. |
| 12 | **Environmental Impacts** | **Out of Scope (Informational)** | Indirect cloud compute footprint of hosted LLM inference; consider in broader corporate ESG procurement review rather than task-level security gates. |

---

## 4. Scored Risk Register (Canonical R1–R6)

### 4.1 Scoring Rubric
- **Formula:** `Risk Score = Likelihood (L) × Impact (I)` (each rated `1` to `5`).
- **Likelihood Scale:** `1` Rare · `2` Unlikely · `3` Possible · `4` Likely · `5` Almost Certain.
- **Impact Scale:** `1` Negligible · `2` Minor · `3` Moderate · `4` Major · `5` Severe.
- **Risk Bands:** `1–5` **Low** · `6–10` **Moderate** · `11–15` **High** · `16–25` **Critical**.
- **Important Caveat:** The six canonical IDs (`R1`–`R6`), inherent scores, hypothetical target scores, and owner roles are reconciled with the accompanying risk register workbook. **Inherent scores** assess risk before controls over a proposed 12-month horizon. Current residual scores remain **Unassessed** until controls are verified. **Target scores** are *hypothetical, illustrative judgments* of expected risk *after* proposed controls are implemented and verified—they are **not** measured residual risk. All canonical risks remain open. Mandatory external requests are Not requested; internal actions Pending. Conditional EKM is Pending; HIPAA/BAA is Not applicable.

### 4.2 Canonical Risk Register (R1–R6)

| ID | Risk Title & Description | NIST AI RMF / AI 600-1 | Inherent (L×I) | Proposed Controls & Required Verification | Hypothetical Target (L×I) | Scoring Rationale | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **R1** | **Privacy leakage.** Personal or customer data pasted into prompts or uploaded files leaks to the supplier or is processed outside approved boundaries. | `GOVERN 1.1`, `MEASURE 2.10` / **Data Privacy** | **4 × 4 = 16** (Critical) | Synthetic-only pilot; minimise and screen inputs via documented redaction SOP; agent training; endpoint DLP rules warning/blocking sensitive patterns; Compliance API log monitoring for policy violations. *Verify via DLP test logs & training completion.* | **3 × 3 = 9** (Moderate) | **Inherent 16:** Without technical DLP or strict redaction, human paste errors are *Likely* (4) and customer PII exposure carries *Major* regulatory/trust impact (4). **Target 9 (hypothetical):** Without an inline automated proxy, occasional paste errors remain *Possible* (3), while minimisation/screening narrows data sensitivity to *Moderate* impact (3). | **Privacy** | Open — Unverified |
| **R2** | **Retention and use.** Unclear or misaligned retention, deletion, training-use, or residency commitments fail to match executed contracts, or teams mistakenly assume API-style ZDR applies to ChatGPT Enterprise. | `GOVERN 1.1`, `GOVERN 6.1`, `MEASURE 2.10` / **Data Privacy** | **4 × 4 = 16** (Critical) | Execute Business/Services Agreement + DPA specifying no-training restriction, ownership, and deletion duties; verify data/inference residency region (if required); configure workspace retention policy to minimum need; clarify non-ZDR status and 30-day/exception rules in RoPA. *Verify via executed contract + admin screenshots.* | **2 × 4 = 8** (Moderate) | **Inherent 16:** Without reviewing executed contract text and tenant settings, misalignment (especially ZDR/exception misunderstanding) is *Likely* (4) with *Major* compliance impact (4). **Target 8 (hypothetical):** Signed DPA and verified admin settings drop likelihood to *Unlikely* (2); impact if breached remains *Major* (4). | **Vendor manager** | Open — Unverified |
| **R3** | **Inaccurate drafts.** Model produces confabulated/incorrect policy statements, refund promises, or troubleshooting steps; agents rubber-stamp fluent replies due to automation bias, harming customers. | `MAP 3.5`, `MEASURE 2.5`, `MANAGE 4.1` / **Confabulation, Information Integrity, Human-AI Config** | **4 × 3 = 12** (High) | Mandatory human-in-the-loop review SOP; structured prompt template requiring KB citation/grounding and explicit "I don't know" fallback; golden-set accuracy/hallucination eval before production; ongoing QA sampling & override tracking. *Verify via signed eval report & monthly QA audit.* | **2 × 3 = 6** (Moderate) | **Inherent 12:** Unverified LLM drafting from complex support queries is *Likely* (4) to hallucinate plausible errors; impact is *Moderate* (3) (incorrect promises/rework, non-safety-critical domain). **Target 6 (hypothetical):** Citation grounding, eval gates, and active QA lower likelihood of reaching customers to *Unlikely* (2); impact remains *Moderate* (3). | **Support** | Open — Unverified |
| **R4** | **Unauthorised access.** Excess privileges, weak authentication, shadow personal accounts, stale ex-employee access, misconfigured connectors, or missing audit logs undermine accountability and least privilege. | `MEASURE 2.7`, `MANAGE 4.1` / **Information Security** | **3 × 4 = 12** (High) | Enforce SAML SSO + MFA + domain verification, and domain claiming if eligible (verification alone does not block personal workspaces); SCIM lifecycle sync with 24h offboarding check; RBAC least-privilege roles; disable unapproved apps/connectors/plugins; ingest Compliance Logs Platform / API into SIEM with alerts. *Verify via IdP/workspace export + SIEM test alert.* | **2 × 4 = 8** (Moderate) | **Inherent 12:** Default/ad-hoc SaaS rollouts make misconfiguration *Possible* (3), and unauthorised workspace/log access carries *Major* impact (4). **Target 8 (hypothetical):** Enforced SSO/MFA/SCIM, least-privilege RBAC, and SIEM log review drop likelihood to *Unlikely* (2), while potential impact of confirmed unauthorised access remains *Major* (4). | **Security** | Open — Unverified |
| **R5** | **Service disruption.** Provider outage, silent model behavior drift, or vendor exit lock-in disrupts support drafting queues and operations. | `GOVERN 1.7`, `GOVERN 6.2`, `MANAGE 2.4`, `MANAGE 3.2` / **Value Chain & Component Integration** | **3 × 3 = 9** (Moderate) | Monitor `status.openai.com`; maintain documented manual fallback playbook (no hard dependency on AI to close tickets); store authoritative KB externally in customer system of record; run regression check on model changes; test exit/export and decommissioning plan annually. *Verify via fallback drill record.* | **2 × 3 = 6** (Moderate) | **Inherent 9:** SaaS outages and model version shifts are *Possible* (3) with *Moderate* operational delay impact (3) because agents can draft manually. **Target 6 (hypothetical):** Tested manual fallback and exit plan lower likelihood of severe disruption to *Unlikely* (2), while temporary productivity impact remains *Moderate* (3). | **Support** | Open — Unverified |
| **R6** | **Unsafe retrieved content.** Malicious or unsafe instructions embedded inside retrieved KB documents, pasted emails, or ticket uploads alter drafts (e.g., phishing links, social-engineering text, policy bypass, or prompt leakage). | `MEASURE 2.6`, `MEASURE 2.7`, `MAP 4.1` / **Information Security** | **3 × 4 = 12** (High) | Curate and restrict KB uploads to approved maintainers; disable web-browsing/external tool actions in pilot; instruct agents not to paste untrusted external attachments directly; run adversarial prompt-injection test cases before Gate G2; mandatory human review before send. *Verify via adversarial test report & KB ACLs.* | **2 × 4 = 8** (Moderate) | **Inherent 12:** Indirect prompt injection via retrieved or pasted content is a known LLM exposure (*Possible*, 3) with *Major* phishing/fraud/brand impact (4) if acted upon. **Target 8 (hypothetical):** Source curation, disabled external actions, adversarial testing, and human review lower likelihood to *Unlikely* (2), while impact if an unsafe draft is sent remains *Major* (4). | **AI product** | Open — Unverified |

### 4.3 Additional Non-Register Risk Considerations (No Conflicting IDs)

To preserve strict 1:1 alignment with the canonical `R1–R6` workbook IDs, the following relevant risks are tracked qualitatively as **non-register considerations** (without assigning conflicting risk IDs). They should still be evaluated during Legal/Privacy/TPRM review at Gate G2:

- **Sub-Processor Opacity & Upstream AI Supply-Chain Dependency** (`GOVERN 6.1`, `MAP 4.1`, `MANAGE 3.1` / NIST AI 600-1 *Value Chain & Component Integration*): OpenAI relies on cloud/infrastructure sub-processors (`https://platform.openai.com/subprocessors`) and proprietary upstream model stacks. Verify SOC 2 Type 2 scope/exceptions/CUECs, ISO certificates/SoAs, sub-processor change notifications, and contractual objection/termination rights via `ER-V01`, `ER-V02`, and `ER-V05`. *Suggested lead role:* Vendor manager / TPRM (Open).
- **Harmful Bias, Tone Disparity & Homogenization** (`MEASURE 2.11` / NIST AI 600-1 *Harmful Bias & Homogenization*): Support draft quality or empathy may vary across languages, dialects, or customer segments, or sound overly uniform. Mitigate by sampling diverse scenarios in `ER-I06` evaluation and quarterly Support QA reviews. *Suggested lead role:* Support / QA (Open).
- **Intellectual Property & Copyright Exposure** (`GOVERN 6.1`, `MAP 4.1` / NIST AI 600-1 *Intellectual Property*): Generated drafts could inadvertently reproduce copyrighted or proprietary third-party phrasing, and output ownership/indemnity boundaries depend on executed agreement language (`ER-V03`). *Suggested lead role:* Legal / Vendor manager (Open).

---

## 5. Evidence Requests (Open — None Received)

No item below has been requested from OpenAI or produced internally. Status for every item is **Open**.

### 5.1 External Vendor Evidence Requests (OpenAI / Trust Portal / Account Team)

| Req ID | Evidence Requested | Purpose / Risk Link | Target Gate | Status |
| :--- | :--- | :--- | :--- | :--- |
| **ER-V01** | **SOC 2 Type 2 Report** (full report, audit period dates, scope covering ChatGPT Enterprise, auditor exceptions, CUECs) + **bridge letter** if older than 6 months | Verify SOC 2 public claim; map CUECs to internal controls (**R4**; non-register supply-chain assurance §4.3) | G2 | Not requested |
| **ER-V02** | **ISO/IEC 27001:2022, 27701:2019, and 42001:2023 Certificates & Statements of Applicability (SoA)** | Confirm certification validity, accreditation body, and ChatGPT Enterprise scope (**R2**; non-register supply-chain assurance §4.3) | G2 | Not requested |
| **ER-V03** | **Draft/Executed Services Agreement & Order Form** (no-training clause, ownership, IP indemnity, SLA, liability cap, termination/exit terms) | Replace public-snippet claims with enforceable obligations (**R2, R5**; non-register IP terms §4.3) | G2 | Not requested |
| **ER-V04** | **Executed Data Processing Addendum (DPA)** + applicable cross-border transfer mechanisms (e.g., EU SCCs / UK IDTA / DPF) & breach notification timeline | Legal/privacy basis for any real customer PII processing (**R1, R2**; non-register sub-processor transfers §4.3) | G2 | Not requested |
| **ER-V05** | **Current Sub-Processor List Snapshot** (matching `platform.openai.com/subprocessors`) + written change-notification & objection process | Supply-chain visibility & transfer impact mapping (**R2**; non-register supply-chain consideration §4.3) | G2 | Not requested |
| **ER-V06** | **Data & Inference Residency Specification** for exact contracted workspace region, explicitly listing any features/telemetry processed *outside* the selected region | Confirm GDPR/localization compliance for ChatGPT Enterprise (**R2**) | G2 | Not requested |
| **ER-V07** | **Retention, Deletion & Exception Matrix** detailing: user-deleted chats (30-day window), backup purges, legal/security hold exceptions, abuse-monitoring access, and Compliance Logs retention | Clarify persistent workspace vs. API ZDR differences (**R2**) | G2 | Not requested |
| **ER-V08** | **Third-Party Penetration Test Executive Summary** (within last 12 months) & remediation attestation for critical/high findings | Validate security posture beyond self-attestation (**R4, R6**) | G2 | Not requested |
| **ER-V09** | **Business Continuity, DR, RTO/RPO Summary** & recent outage post-mortem/RCA examples | Operational resilience & fallback planning (**R5**) | G2 | Not requested |
| **ER-V10** | **Model Update, Deprecation & Safety Change-Notification Policy** for ChatGPT Enterprise workspaces | Plan regression testing for silent model drift (**R3, R5**) | G2 | Not requested |
| **ER-V11** | **Enterprise Key Management (EKM) Eligibility & Architecture Guide** *(conditional)* | Required only if internal cryptography policy mandates customer-managed keys (**R1, R2**) | G2 (Cond.) | Pending |
| **ER-V12** | **HIPAA Business Associate Agreement (BAA)** *(conditional / currently out of scope)* | Required **only** if PHI/healthcare support tickets are ever added to scope | N/A (Cond.) | Not applicable |

### 5.2 Internal Customer Evidence Requests (Hypothetical Organization)

| Req ID | Evidence Requested | Purpose / Risk Link | Target Gate | Status |
| :--- | :--- | :--- | :--- | :--- |
| **ER-I01** | **Approved Support-Drafting Acceptable Use Policy & Human-in-the-Loop SOP** (prohibited data list, mandatory verification checklist, customer disclosure rule if required) | Operationalize `GOVERN 1.2` & `MAP 3.5` (**R1, R3**) | G0 | Pending |
| **ER-I02** | **Synthetic-Data Pilot Attestation & Ticket Sanitization Checklist** | Confirm zero real PII enters pilot workspace (**R1**) | G0 | Pending |
| **ER-I03** | **Workspace Admin Config Export / Screenshots**: SAML SSO + MFA enforced, domain verified, SCIM active, RBAC roles assigned, **apps/connectors/plugins/external browsing disabled** | Verify customer-side CUECs and least privilege (**R4, R6**) | G0 (pilot) / G2 (prod) | Pending |
| **ER-I04** | **Endpoint DLP / Browser Control Test Evidence** demonstrating warning or blocking of test PII/secrets pasted into ChatGPT Enterprise | Mitigate human paste errors before real PII is permitted (**R1**) | G2 | Pending |
| **ER-I05** | **Compliance Logs Platform / API → SIEM Integration Evidence** (event schema, Owner authorization record, sample test alert fired & triaged) | Enable detection and incident response (**R4**) | G2 | Pending |
| **ER-I06** | **Pre-Production Evaluation Report** (golden KB dataset accuracy, confabulation rate, indirect prompt-injection / unsafe retrieved content adversarial tests, language/tone fairness sample) — *must be freshly generated; none currently exists* | Quantitative basis for `MEASURE 2.5`, `2.6`, `2.11` (**R3, R6**; non-register bias/tone check §4.3) | G1 → G2 | Pending |
| **ER-I07** | **Manual Fallback & Kill-Switch Tabletop / Drill Record** (simulated outage & workspace access revocation time) | Verify `GOVERN 1.7`, `GOVERN 6.2`, `MANAGE 2.4` (**R5**) | G2 | Pending |
| **ER-I08** | **Completed DPIA / Privacy Impact Assessment, Legal Memo & Risk Owner Sign-Off** (explicitly accepting remaining residual risk) | Formal release authorization (**All canonical R1–R6**) | G2 | Pending |

---

## 6. Release Gates and Ongoing Monitoring

### 6.1 Staged Release Gates

> **Threshold Note:** Quantitative figures below (e.g., `≥ 95%`, `0 critical`) are **proposed illustrative acceptance criteria** for pilot design—they have **not** been measured or validated against ChatGPT Enterprise.

| Gate | Stage | Mandatory Exit Criteria | No-Go / Blocking Triggers | Sign-Off Authority |
| :--- | :--- | :--- | :--- | :--- |
| **G0** | **Intake → Synthetic Pilot Approval** | • ER-I01 (policy/SOP) & ER-I02 (synthetic-only attestation) complete (**R1, R3**).<br>• Workspace isolated with SAML SSO/MFA, RBAC, and **all unapproved connectors/apps/plugins disabled** (ER-I03; **R4, R6**).<br>• Pilot cohort capped (e.g., 5–10 trained agents) with named escalation lead. | Any real customer PII required for testing; personal/consumer ChatGPT accounts used; missing agent training or manual review SOP. | Support + Security + Privacy |
| **G1** | **Controlled Synthetic Pilot Execution → Readiness Review** | • Execute golden-set evaluation (e.g., 100+ synthetic KB scenarios) + adversarial unsafe-content/prompt-injection cases + language/tone sample (ER-I06; **R3, R6** + §4.3 bias check).<br>• Illustrative targets: **0** unresolved critical prompt-injection failures; **≥ 95%** KB policy-fact accuracy before edit; **100%** agent review adherence.<br>• Log agent edit rate, time saved, and failure modes. | Systemic inaccurate drafts on policy/refund terms (**R3**); reproducible unsafe retrieved-content hijack bypassing guardrails (**R6**); agents observed bypassing review checklist. | AI product + Support + Security |
| **G2** | **Production Approval (Limited Real-Data Rollout)** | • All vendor evidence ER-V01–ER-V10 reviewed with **no unmitigated Critical/High exceptions** (**R1–R6** + §4.3 checks).<br>• Executed Services Agreement + DPA + residency confirmation (if applicable; **R2**).<br>• ER-I04 (DLP tested; **R1**), ER-I05 (SIEM ingestion tested; **R4**), ER-I07 (fallback/kill-switch drill passed; **R5**), ER-I08 (DPIA + formal residual-risk acceptance signed). | Unsigned DPA/agreement (**R2**); unreviewed SOC 2 exceptions; unresolved Privacy/Legal objection to non-ZDR persistent workspace; SIEM/DLP controls failing tests (**R1, R4**). | **Risk Owner (Exec Sponsor)** + Privacy + Vendor manager + Security |
| **G3** | **Steady-State Scale & Periodic Reassessment** | • 30–60 days of limited rollout meeting Gate G2 monitoring SLAs with zero severity-1 privacy/security incidents.<br>• Documented KB refresh ownership and model-change regression plan (**R3, R5, R6**).<br>• All canonical `R1–R6` scores re-evaluated using **measured** telemetry instead of hypothetical target estimates. | Repeated PII paste alerts exceeding threshold (**R1**); uninvestigated Compliance API anomalies (**R4**); unverified connector enablement request (**R4, R6**); major vendor model/sub-processor change (**R2, R5**). | AI Governance Committee / Risk Owner |

### 6.2 Ongoing Monitoring & Decommissioning Triggers

| Signal / Activity | Risk Link | Monitoring Source | Cadence | Illustrative Escalation / Action Threshold | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Service Outage & Incidents** | **R5** | https://status.openai.com/ + vendor email alerts | Continuous / Real-Time | Degradation > 15 min affecting drafting → post banner, activate manual fallback SOP. | Support |
| **Compliance / Auth Anomalies** | **R4** | Compliance Logs Platform / API → Customer SIEM | Real-Time alerts + Weekly triage | Bulk exports, unusual Owner key use, failed SSO spikes, disabled-feature bypass → investigate within 4 hr. | Security |
| **PII / Secret Paste Events** | **R1, R2** | Endpoint DLP + Compliance log DLP scans | Daily / Weekly summary | Any confirmed unredacted credential or regulated PII → delete thread (document 30-day purge window & exceptions), coach agent, escalate to Privacy within 24 hr. | Privacy |
| **Draft Quality, Bias & Automation Bias** | **R3** (+ §4.3) | External ticketing QA sampling + agent override flags | Monthly (random sample, e.g., 5% of AI-assisted tickets) | Policy-fact error rate > 2% or declining agent edit rate with rising CSAT complaints → retrain agents, tighten prompt/KB, consider pausing cohort. | Support |
| **Unsafe Retrieved Content / KB Integrity** | **R6** | KB change log + agent safety flags + periodic red-team cases | Monthly / On KB upload | Any confirmed prompt-injection artifact or unapproved KB file → quarantine source, notify AI product & Security within 4 hr. | AI product |
| **Sub-Processor & Trust Portal Changes** | **R2** (+ §4.3) | https://platform.openai.com/subprocessors ; https://trust.openai.com | Monthly check + Email notification | New sub-processor in restricted jurisdiction or material scope change → Privacy/Vendor manager reassessment within 15 business days. | Vendor manager |
| **Model Updates / Deprecations** | **R3, R5** | OpenAI release notices + golden-set regression suite | Event-Driven + Quarterly | Accuracy drops > 3% vs. baseline or new safety regressions → roll back template/pause until mitigated. | AI product |
| **Access & Role Recertification** | **R4** | IdP SCIM roster vs. ChatGPT Enterprise RBAC export | Quarterly | Departed users still active > 24 hr or unauthorized Owner/Admin roles → immediate revocation & audit ticket. | Security |
| **Annual Vendor Re-Assessment** | **R1–R6** | Fresh SOC 2 Type 2, ISO 27001/27701/42001, pen-test summary, DPA review | Annual | Any failed/lapsed audit, unaddressed critical finding, or major pricing/terms shift → trigger Gate G2 re-approval or exit plan. | Vendor manager + Security |

**Immediate Kill-Switch / Decommissioning Criteria (`GOVERN 1.7`, `MANAGE 2.4`):** Suspend ChatGPT Enterprise workspace SSO access immediately and revert to manual drafting if: (a) a confirmed vendor security breach exposes workspace data; (b) repeated unmitigated leaks of prohibited customer/regulated data occur; (c) vendor unilaterally modifies no-training or retention terms contrary to the executed agreement; or (d) an upstream model change produces unacceptable hallucination/safety failures that cannot be bounded by human review. Follow contractual data-export and permanent deletion verification steps upon exit.

---

## 7. Limitations, Assumptions, and Disclaimers

1. **Reference boundary:** selected public source excerpts reviewed on 26 December 2026: domain verification, API data controls, residency and selected NIST action IDs. Other baseline references remain queued for direct review. No restricted reports or executed contract reviewed.
2. **Dynamic Web Documentation:** OpenAI regularly updates product names, feature availability, regional residency lists, retention rules, legal terms, and Help Center URLs. Every URL cited in Section 8 must be opened and verified directly during procurement and audit.
3. **Vendor Claims Are Not Verified or Tested Controls:** Statements regarding SOC 2 Type 2, ISO/IEC 27001:2022, 27701:2019, 42001:2023, CSA STAR Level 1, encryption algorithms, no-training defaults, and residency options are **vendor-published claims**. Without examining actual auditor reports, certificates, SoAs, exception notes, and contract clauses, assurance remains **zero**.
4. **No Enterprise testing:** No live Enterprise tenant was provisioned or inspected; no model evaluation, DLP/SIEM, access or adversarial testing occurred. Seven offline deterministic training checks were executed with synthetic data only; see VALIDATION-REPORT.md.
5. **Hypothetical Use Case, Scores & Targets:** Support-drafting assumptions, inherent risk ratings (`L × I`), **hypothetical target scores**, release-gate percentages, and role labels are illustrative portfolio judgments reconciled to the six canonical workbook risks—not measured residual risk, actuarial probabilities, or binding enterprise policy.
6. **Not Legal or Regulatory Advice:** Privacy duties (GDPR, CCPA/CPRA, UK GDPR, sector rules), AI regulations (e.g., EU AI Act transparency/role obligations), cross-border transfer validity, and contractual liability allocation require qualified legal counsel.
7. **No Guarantee Against Latent Changes:** Because ChatGPT Enterprise is a continuously updated multi-tenant cloud service relying on opaque foundation models and third-party sub-processors, point-in-time assessments decay rapidly without ongoing monitoring.

---

## 8. Official Reference Registry

> **Verification Caveat:** Official URLs below were returned in web search results for `openai.com` and `nist.gov` domains as of `2026-12-26`. Selected pages were spot-checked directly; PDFs and Trust Portal evidence were not audited; open and re-verify every URL directly before relying on it for procurement, legal, or audit decisions.

### 8.1 Official OpenAI Sources

| Ref ID | Title / Resource | Exact Official URL | Claims Summarized (via Search Snippets) |
| :--- | :--- | :--- | :--- |
| **O-01** | Enterprise privacy at OpenAI | https://openai.com/enterprise-privacy | No training on business data by default; customer data ownership; admin retention controls; TLS 1.2+ in transit; AES-256 at rest; SAML SSO & domain verification; SOC 2 reference. |
| **O-02** | Security and Privacy at OpenAI | https://openai.com/security-and-privacy | Public compliance claims: SOC 2 Type 2 (Security, Availability, Confidentiality, Privacy), ISO/IEC 27001:2022, ISO/IEC 27701:2019, ISO/IEC 42001:2023, CSA STAR Level 1, HIPAA/BAA availability. |
| **O-03** | OpenAI Trust Portal | https://trust.openai.com | Portal location for requesting SOC 2 reports, ISO certificates, and security documentation (behind access request; **not inspected**). |
| **O-04** | OpenAI Terms & Policies Hub | https://openai.com/policies | Entry point to OpenAI legal agreements, Business/Services Terms, Service Terms, DPA, and Privacy Policy. |
| **O-05** | OpenAI Data Processing Addendum (DPA) | https://openai.com/policies/data-processing-addendum | Standardized business DPA framework reference (executed copy **not reviewed**). |
| **O-06** | OpenAI Privacy Policy | https://openai.com/policies/privacy-policy | Reference boundary distinguishing consumer/website privacy policy from business/enterprise agreements. |
| **O-07** | OpenAI Sub-processor List | https://platform.openai.com/subprocessors | Published list of third-party sub-processors assisting OpenAI services. |
| **O-08** | Data residency and inference residency for ChatGPT | https://help.openai.com/en/articles/9903489-data-residency-for-chatgpt | ChatGPT Enterprise data/inference residency options; 10 supported storage-at-rest regions (Australia, Canada, Europe [EEA + Switzerland], India, Japan, Singapore, South Korea, UAE, UK, US). |
| **O-09** | Chat and file retention in ChatGPT | https://help.openai.com/en/articles/8983778-chat-and-file-retention-in-chatgpt | Retention mechanics; deleted chats removed from view immediately and scheduled for permanent deletion within 30 days subject to legal/security exceptions or prior de-identification. |
| **O-10** | Deleting and archiving chats in ChatGPT | https://help.openai.com/en/articles/8809935-deleting-and-archiving-chats-in-chatgpt | User deletion vs. archiving behavior, 30-day deletion schedule, and compliance tool visibility nuance. |
| **O-11** | Compliance APIs for Enterprise customers | https://help.openai.com/en/articles/9261474-compliance-apis-for-enterprise-customers | Compliance Logs Platform (immutable, append-only events) and Stateful Compliance API for SIEM/DLP/eDiscovery; workspace Admin keys; Owner authorization for conversation logs. |
| **O-12** | SCIM provisioning and management | https://help.openai.com/en/articles/10011769-scim-provisioning-and-management | Automated user lifecycle provisioning/deprovisioning and group sync for ChatGPT Enterprise/Edu. |
| **O-13** | Managing feature access with RBAC in ChatGPT | https://help.openai.com/en/articles/11750701-managing-feature-access-with-role-based-access-control-in-chatgpt | Built-in Owner/Admin/Member hierarchy and reusable custom roles synced with IdP groups. |
| **O-14** | OpenAI Enterprise Key Management (EKM) overview | https://help.openai.com/en/articles/20000943-openai-enterprise-key-management-ekm-overview | Customer-managed encryption key offering overview for eligible enterprise workspaces. |
| **O-15** | Admin controls, security, and compliance for plugins and apps | https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps | Administrative governance controls for connectors, plugins, and apps in enterprise workspaces. |
| **O-16** | OpenAI Status Page | https://status.openai.com/ | Real-time and historical service availability/incident tracking for ChatGPT and related services. |
| **O-17** | Coordinated Vulnerability Disclosure Policy | https://openai.com/policies/coordinated-vulnerability-disclosure-policy/ | Official guidelines for coordinated security vulnerability reporting. |

### 8.2 Official NIST Sources

| Ref ID | Title / Resource | Exact Official URL | Claims Summarized (via Search Snippets) |
| :--- | :--- | :--- | :--- |
| **N-01** | NIST AI 100-1: AI Risk Management Framework (AI RMF 1.0, Jan 2023) — PDF | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf | Foundational voluntary framework defining GOVERN, MAP, MEASURE, and MANAGE functions and subcategories. |
| **N-02** | NIST AI 100-1 — Official DOI Landing Link | https://doi.org/10.6028/NIST.AI.100-1 | Persistent citation identifier for NIST AI RMF 1.0. |
| **N-03** | NIST AI 600-1: Generative AI Profile (July 2024) — Official DOI Landing Link | https://doi.org/10.6028/NIST.AI.600-1 | Persistent citation identifier for the Generative AI companion profile defining the 12 GAI risk categories. |
| **N-04** | NIST AI 600-1 — Direct Publication PDF Link | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958388 | Publication PDF for the 12 GAI risk categories and suggested GOVERN/MAP/MEASURE/MANAGE actions (not directly opened). |
| **N-05** | NIST AIRC AI RMF Playbook — Landing Page | https://airc.nist.gov/airmf-resources/playbook/ | Official companion playbook hub for operationalizing AI RMF subcategories. |
| **N-06** | NIST AIRC Playbook — GOVERN | https://airc.nist.gov/airmf-resources/playbook/govern | Subcategory summaries referenced for GOVERN 1.1, 1.2, 1.7, 6.1, and 6.2. |
| **N-07** | NIST AIRC Playbook — MAP | https://airc.nist.gov/airmf-resources/playbook/map | Subcategory summaries referenced for MAP 1.1, 2.3, 3.5, 4.1, and 5.1. |
| **N-08** | NIST AIRC Playbook — MEASURE | https://airc.nist.gov/airmf-resources/playbook/measure | Subcategory summaries referenced for MEASURE 2.5, 2.6, 2.7, 2.10, and 2.11. |
| **N-09** | NIST AIRC Playbook — MANAGE | https://airc.nist.gov/airmf-resources/playbook/manage | Subcategory summaries referenced for MANAGE 1.3, 2.2, 2.4, 3.1, 3.2, 4.1, and 4.2. |

## 9. Version 2 corrections and decision rules

- **Identity:** Domain verification is not domain claiming. Ordinary verification does not block personal workspaces. Verify eligibility and configuration of claiming separately, as well as SSO/MFA and SCIM. [Official domain verification reference](https://help.openai.com/en/articles/8871611-verifying-your-domain-for-openai-identity).
- **Residency:** Storage and inference residency have distinct scopes. CPU processing, authentication, routing, analytics, metadata and external integrations may occur outside the selected region. See [official residency reference](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt).
- **API:** Endpoint and feature-specific application state and abuse-monitoring retention differ; ZDR has eligibility limits and exceptions. See [API data controls](https://developers.openai.com/api/docs/guides/your-data).
- **Risk scoring:** 12-month qualitative horizon. Draft appetite: score ≤10 potentially acceptable with documented Risk Owner approval; >10 treat/escalate. Current residual Unassessed unless controls verified. Supplemental S1 supply-chain, S2 bias and S3 IP are unscored until evidence/rationale is obtained. No accepted risks.
- **Evidence:** ER-V01–V10 Not requested, V11 Pending conditional, V12 Not applicable; ER-I01–I08 Pending. No enterprise test or real contractual approval. Missing evidence does not prove failure.
- **G0:** Six prerequisites and ER-I01/02/03, authorized Enterprise tenant, legal/procurement authorization for trial and synthetic-only scope. Offline practice is not G0 completion.
- **G1:** PT-R1-01, PT-R3-01/02, PT-R4-01/02, PT-R6-01/02; all applicable tests must pass, no critical exception. SIEM production proof remains G2 if not available during G1.
- **G2:** Remaining PT-R1-02, PT-R2-01/02, PT-R5-01/02 plus G1 and mandatory evidence; authorized Risk Owner sign-off. Contract controls apply prior to production; baseline legal authorization required for any real pilot.
- **G3:** Verified monitoring and reassessment. Every gate NO-GO now. Workbook statuses are tracking aids, not actual sign-off.

### Selected NIST AI 600-1 suggested actions

| Action ID | Original application | Related risks | Evidence |
|---|---|---|---|
| GV-6.1-001 | Record rights category before KB use | R2; S3 | ER-I01; ER-V03 |
| GV-6.1-005 | Assess vendor and track performance and changes | R2; S1 | ER-V01; ER-V05 |
| GV-6.1-006 | Review procurement clauses with counsel | R2; S3 | ER-V03 |
| GV-6.1-007 | Record providers and content access | R2; S1 | ER-V05 |
| GV-6.1-008 | Maintain approved KB versions and timestamps | R6 | ER-I06 |
| GV-1.7-001 | Provide pause and manual-fallback process | R5 | ER-I07 |
| MS-2.5-001 | Do not infer model quality from tiny fixture set | R3; S2 | ER-I06 |
| MS-2.5-003 | Check policy claims against authoritative KB | R3 | ER-I06 |
| MS-2.5-005 | Record approved KB and test dataset sources | R6 | ER-I06 |
| MG-2.4-002 | Define incident escalation criteria and approver | R1; R5; R6 | ER-I07 |
| MG-2.4-004 | Specify stop criteria and periodic review | R1; R3; R5; R6 | ER-I07 |

Selected action IDs spot-checked against the [NIST AI 600-1 official PDF](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf). The 22 baseline RMF mappings and 12 GAI category dispositions are retained for owner review. No conformity claim.
