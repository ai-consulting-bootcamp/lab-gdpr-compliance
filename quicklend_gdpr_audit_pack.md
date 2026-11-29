# GDPR Audit Pack — Armin Seyfi

**Client:** QuickLend · **Assessment date:** 29 November 2026 · **Status:** Desk audit of a single training scenario

## Transition from the AI Act lab

We carry forward QuickLend’s automated personal-loan credit scoring, classified as high-risk under Annex III 5(b). Financial profiling, possible sensitive inferences, US vendor access and loan refusals make this case the strongest candidate for the GDPR audit. The earlier AI Act review is context, not evidence of GDPR compliance. [S6–S7](legal_sources.md)

## 1. Audit worksheet

### Shared fact pattern

QuickLend offers personal loans up to €10,000 through a mobile app; **training assumption:** 80 employees and 5,000 applications monthly from adults in Germany and the Netherlands.<br>
It processes identity/contact details, income, employment, debts, repayment history and bank transactions; **training assumption:** transaction descriptions are included, creating potential sensitive inferences.<br>
**Training assumption:** applicants provide application information and connect bank accounts through fictional EU service AccountBridge EU, which supplies transaction histories.<br>
**Training assumption:** fictional US corporation ScoreCloud US is the contracted scoring supplier, hosts the service in Frankfurt and allows authorised US support staff to inspect identifiable records for incidents.<br>
The model returns a score and reasons; clear cases receive automatic loan approval or rejection, while officers review borderline applications.<br>
**Training assumption:** QuickLend retains rejected applications, scores, reasons and outcomes for 24 months; the justification and backup deletion rules are undocumented, and other retention schedules are unknown.<br>
**Training assumption:** vendor draft terms allow shared-model improvement unless QuickLend opts out; no opt-out is agreed, and actual training use, contracts and safeguards are unverified.

These assumptions define one baseline, not alternative scenarios. No vendor names denote a real supplier. Sharing this written fact pattern with the partner is pending; no agreement is claimed.

### Data flow and proposed reduction

```mermaid
flowchart TD
  A[EU applicants] -->|Identity and application data| Q[QuickLend controller]
  B[Applicant banks] --> C[AccountBridge EU role to verify]
  C -->|Transactions including descriptions| Q
  Q -->|Application ID and financial inputs| S[ScoreCloud US Frankfurt service]
  S -->|Score and reasons| L[QuickLend lending workflow]
  L -->|Borderline cases| H[Loan officer]
  L --> O[Applicant outcome and retained record]
  H --> O
  S -->|Remote support access| U[Staff in US]
  S -.->|Draft permission actual use unconfirmed| T[Shared-model training]
```

Application IDs are pseudonymous, not anonymous. The contracted recipient is a separate US entity: EU hosting alone does not resolve Chapter V, and US support access is part of the transfer map, not evidence of an additional independent recipient. Map host, legal importer, support employers and subprocessors before selecting a mechanism. Proposed design removes unnecessary transaction narratives at the earliest feasible intake point, uses justified financial aggregates, disables vendor reuse, and requires meaningful human review before a significant outcome unless a valid Article 22 exception is established.

### Section A — Data map

| Field | Audit finding |
| --- | --- |
| Personal data | Identity/contact and application ID; income/employment; balances/transactions, debts and repayment; score, reasons, refusal/approval, reviewer changes; support/access logs. Derived scores remain personal data. |
| Sources | Applicant declarations, bank records via AccountBridge, derived ScoreCloud output and QuickLend decisions; no credit bureau, biometrics or external scraping is assumed. |
| Volume and sensitivity | Assumed 5,000 applications/month, around 60,000/year; records/person and bank-history window unknown. Detailed finances are highly personal; not all financial data is Article 9 data. |
| Recipients | QuickLend underwriting, authorised rights/security teams; AccountBridge; ScoreCloud and authorised US support; actual host/subprocessor list unknown. A regulator receives data only under a separately established requirement. |
| Transfers and mechanism | German/Dutch data within the EEA do not by themselves require Chapter V safeguards. ScoreCloud’s US legal entity/access requires transfer analysis: verify eligible DPF participation/scope, or an applicable Article 46 tool and effective safeguards; SCC module/Article 3 fit and TIA are **TBD — legal review**. No signed mechanism is evidenced: block identifiable transfer until resolved. [S4–S5](legal_sources.md) |

#### Purpose-by-purpose basis and retention

An Article 6 basis does not supply an Article 9 condition or an Article 22 exception. Proposed periods below are design targets, not statutory entitlements. [S1](legal_sources.md)

| Purpose | Data and recipients | Article 6 basis and one-line justification | Retention position |
| --- | --- | --- | --- |
| Receive and assess the requested loan | Necessary application and minimised financial features; QuickLend/contracted scoring processor | **Contract, 6(1)(b), proposed:** objectively necessary steps requested by the applicant to assess the loan; justify each field and bank-history window. This does not establish necessity of fully automated refusal. | Current rejected-file assumption 24 months is unsupported; necessity by field and a shorter schedule are **TBD — legal review**; no rollout until approved. Accepted-loan schedule also TBD. |
| Make a significant lending decision | Score, reasons, decision, officer review | **Contract, 6(1)(b), proposed** for necessary underwriting; Article 22 exception remains **TBD — legal review**. Redesign to meaningful pre-decision review if no exception exists. | Store decision/evidence only for the approved, purpose-specific period; no blanket 24-month justification. |
| Prevent fraud and secure service | Minimal technical/access events and relevant application indicators; security staff/processors | **Legitimate interests, 6(1)(f), proposed:** purpose—protect lending/service; necessity—limited indicators rather than all transaction narratives; balance—false positives, access and objection safeguards. Written LIA not yet completed. | Proposed security events 90 days with documented incident/legal-hold exceptions; validate necessity before adopting. |
| Resolve complaints, rights requests and potential claims | Request, response, relevant decision evidence; rights/legal team | **Legal obligation, 6(1)(c)** for GDPR rights duties (Articles 12–22); **legitimate interests, 6(1)(f), proposed** for claims: purpose—defend actual/potential claims; necessity—restricted evidence; balance—limited access/duration and objection assessment. | Request-case retention and applicable limitation periods **TBD — legal review**; retain only necessary evidence under an approved schedule. |
| Meet lending/AML records obligations, if applicable | Only records required by identified law | **TBD — legal review:** legal obligation cannot be asserted until the applicable German/Dutch provision, entity obligation and record scope are identified. | Statutory period and trigger TBD; do not invent an AML retention duration. |
| Vendor shared-model improvement | Potentially full applications and derived outputs; ScoreCloud | **TBD — legal review; blocked:** separate commercial purpose not necessary to deliver this applicant’s loan; processor instructions/DPA do not legalise own-purpose reuse. No consent or legitimate interest is presumed. | No permitted training retention; require opt-out and verified exclusion/deletion before data access. If historical reuse is discovered, investigate datasets, copies and any affected model. |

### Section B — Risk and rights

| Question | Finding (desk-audit conclusions) |
| --- | --- |
| Article 9 data | Transaction narratives may reveal health, religion, political opinions or union membership; an ordinary merchant payment does not automatically prove a special category. Treat deliberate extraction/use of those attributes as requiring a separate Article 9 condition, which is not established; exclude such features and justify any unavoidable intake rather than assuming consent. |
| Article 22 and safeguards | Clear-case automatic approval/refusal significantly affects access to credit, so Article 22 applies; borderline-only review does not cure it. Establish a valid exception plus safeguards, including human intervention, representations and contestation where required, or require meaningful review before every significant outcome; a reviewer must have time, evidence and authority, not rubber-stamp. |
| DPIA | **Required before live processing:** systematic and extensive personal evaluation supports Article 35(3)(a), with several screening criteria below. Complete a genuine DPIA, check German/Dutch supervisory lists and seek Article 36 consultation if high residual risk cannot be mitigated; the outline supplied is not a completed DPIA. |
| Rights friction | Access must cover inputs, derived scores and meaningful information about the automated logic/effects; establish correction, contested-decision review, restriction and applicable portability. Erasure is not absolute, Article 21 objections depend on the basis (not every contractual profile), and responses are due within **one month**, with a justified extension notified within that month—not a universal 30-day rule. |
| Controller/processor split | QuickLend determines lending purposes/essential means and is controller; ScoreCloud is proposed processor only for instructed scoring/support, while own-purpose shared training would require separate controller analysis. AccountBridge may be an independent controller for regulated account-information services and a processor for other instructed functions: determine by operation, not the vendor label; banks are separate controllers for their services. |
| DPA and governance | Execute Article 28 terms with ScoreCloud and with AccountBridge only for confirmed processor operations; independent-controller disclosures need their own lawful allocation, not a fictional DPA. Verify subprocessor identity/location, authorisation, security, rights assistance, audit, deletion and prompt breach notice; maintain the Article 30 record and assess DPO appointment under Article 37 because company headcount alone is not decisive. |

Sources: [S1, S3 and S4](legal_sources.md). Counsel must confirm the legal bases, Article 9/22 routes and local financial-sector rules.

#### DPIA screening against all nine EDPB criteria

| Criterion | Application to this baseline |
| --- | --- |
| Evaluation/scoring | Yes: personal credit scores. |
| Automated decisions with significant effect | Yes: automatic loan refusals/approvals. |
| Systematic monitoring | Possible: repeated transaction analysis; ongoing monitoring after application is not established. |
| Sensitive/highly personal data | Yes: detailed financial history; possible Article 9 inferences. |
| Large scale | Likely at 60,000 applications/year across two states; duration, transaction depth and unique-subject count still need verification. |
| Matching/combining datasets | Yes: applicant, bank, repayment and derived score records. |
| Vulnerable subjects | Possible financial vulnerability; not assumed for all adult borrowers. |
| Innovative technology | ML scoring is used; novelty in context must be established, not assumed merely from the AI label. |
| Preventing access to a service/contract | Yes: score-driven denial can exclude an applicant from a loan. |

This is applied analysis, not a mechanical count or a claim that two criteria are an absolute legal rule. [EDPB screening criteria](https://www.edpb.europa.eu/sme/be-compliant/be-compliant_en)

### Section C — Law stacking

- **AI Act:** Annex III 5(b) high-risk creditworthiness; provider conformity/documentation and deployer FRIA add obligations beyond GDPR DPIA, with current Annex III duties scheduled for 2 December 2027; no postponement of GDPR. [S6–S7](legal_sources.md)
- **ePrivacy:** App storage, SDKs and tracking are unverified; inventory them, and require consent for non-essential terminal access/storage under national Article 5(3) implementation—GDPR legitimate interests cannot replace required consent, while strictly necessary functions may qualify for an exception. [S8](legal_sources.md)
- **Data Act:** No connected-product/IoT data is assumed, but ScoreCloud’s hosted service warrants checking data-processing-service switching/export terms and scope; mark that review TBD rather than treating all cloud use as N/A. [S9](legal_sources.md)

## 2. Client recommendation memo

**To:** QuickLend CTO and Legal Team<br>
**Subject:** Conditions for launching the credit-scoring service<br>
**Date:** 29 November 2026

Stop the proposed live deployment for now: we cannot evidence lawful automated lending decisions, permitted vendor reuse or a valid arrangement for US access. Development using synthetic data can continue. A revised service may proceed only after the three actions below are evidenced and approved by your accountable business owner with legal and privacy input.

First, settle the vendor arrangements before any identifiable applicant data flows. Confirm each entity’s role, execute the necessary processor agreements and prohibit shared-model training on your applications. Map the US legal recipient, support access and subprocessors, then verify an applicable transfer mechanism and safeguards. Frankfurt hosting alone is insufficient. Replace unnecessary transaction descriptions with justified financial features, while separately resolving any sensitive information received during intake.

Second, complete a DPIA and document the basis for each purpose. Necessary application assessment may rely on steps requested before a loan contract, but that does not automatically justify fully automated refusal. Counsel must establish an Article 22 exception and safeguards or redesign the workflow so an authorised officer genuinely reviews significant outcomes before they take effect. Do not use inferred health, religion or similar attributes without establishing the separate legal conditions. Replace the unsupported 24-month retention assumption with an approved, enforceable schedule.

Third, prove the operating controls before production. Validate errors and discriminatory outcomes on the intended applicant population; test decision explanations, meaningful human reconsideration and correction. Publish the revised privacy information, restrict access, verify deletion across vendors and backups, and rehearse rights requests and breach handling. Assess mobile tracking before enabling optional SDKs. Keep an evidence register identifying the owner, test result and unresolved gap for each condition.

Residual risks remain even after these steps. Historical financial data can carry disadvantage through apparently neutral features; support access and onward processing create disclosure risk; and deletion may be difficult if data has entered shared training. Monitor those risks rather than describing them as eliminated. The accompanying workflow checks declared readiness only: it does not certify the model, vendor or legal basis. Reassess after material data, model or vendor changes, and consult the supervisory authority if the completed DPIA leaves high residual risk.

*Legal references and application dates: [legal_sources.md](legal_sources.md). Partner feedback has not yet been received.*
