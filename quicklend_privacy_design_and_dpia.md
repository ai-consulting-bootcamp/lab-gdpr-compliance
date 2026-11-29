# QuickLend — Privacy Design and DPIA Outline

## Half-page design checklist

Highest-risk activity: transaction-based profiling followed by automatic loan approval/refusal. Statuses describe the agreed baseline, not an inspected production system. **Fail** means the stated design conflicts with the proposed gate; **unknown** means no evidence, not an established breach.

| Item | Baseline | Required evidence / action |
| --- | --- | --- |
| Data minimisation | **Fail** | Full transaction descriptions are sent without field-level necessity. Test reduced features, exclude sensitive proxies, justify collection window and any intake of Article 9 material. |
| Purpose binding | **Fail** | Draft shared-model reuse remains permitted. Opt out contractually and technically; demonstrate tenant isolation, training exclusion and no own-purpose telemetry reuse. |
| Access controls | **Unknown** | Obtain role matrix, least-privilege settings, US support approvals, time-limited access, MFA and audited sessions; resolve transfer mechanism first. |
| Retention enforcement | **Unknown** | Justify 24 months or replace it; demonstrate expiry, backup ageing, legal holds and deletion/return at both vendors. |
| Subject rights workflow | **Unknown** | Test a synthetic access/correction/erasure/objection request across systems. Deadline is one month with lawful exceptions/extensions, not invariably 30 days; reason any refusal/retention. |
| Incident response | **Unknown** | Rehearse processor-to-controller escalation without undue delay and controller assessment/notification within 72 hours of awareness where required by Article 33; high-risk subject notice under Article 34 is separate. |

Basis: [GDPR Articles 12, 25, 28, 32–34](https://eur-lex.europa.eu/eli/reg/2016/679/oj). The 72-hour rule does not mean every incident must be notified or that processors can wait 72 hours.

## DPIA outline — not a completed DPIA

| Required section | QuickLend work to complete | Owner / proof |
| --- | --- | --- |
| Description | Record application/bank inputs, scores, significant decisions, recipients, access locations, training branch, retention and data volumes. | Privacy lead + engineering; signed data map and Article 30 record |
| Necessity and proportionality | Justify purpose-by-purpose Article 6 basis; resolve Articles 9/22; compare aggregate features and human-led underwriting; check notices, rights and bank-access permissions. | Counsel + lending lead; necessity comparison, LIAs and legal review |
| Risk identification | Assess incorrect refusal, sensitive inference, proxy discrimination, identity disclosure, vendor training, US access, over-retention and ineffective appeals. Rate likelihood/severity with affected-person perspective. | DPO/privacy adviser + risk lead; documented risk register and consultation where appropriate |
| Mitigation and approval | Disable reuse, minimise features, resolve transfers, implement genuine review and rights/deletion/breach tests; test mitigation and record remaining risk. | CTO + accountable controller owner; evidence register, DPO advice where applicable, and Article 36 consultation if high residual risk remains |

Source: [EDPB DPIA guidance summary](https://www.edpb.europa.eu/sme/be-compliant/be-compliant_en). AI Act FRIA is a related but separate deliverable.

## Proposed DPA clause — purpose and training restriction

> The Processor shall process Customer Personal Data, including derived scores, prompts, outputs and identifiable service logs, solely on the Controller’s documented instructions to provide the contracted scoring and support services. The Processor shall not use that data to train, fine-tune, evaluate or improve any shared or own-purpose model, or permit a subprocessor to do so. The Processor shall apply technical training-exclusion controls, maintain evidence of their operation, and provide that evidence on reasonable audit request. Any proposed new purpose requires prior written instruction and a separately completed lawfulness assessment; contract permission alone shall not establish a lawful basis.

Why: the baseline draft permits reuse unrelated to the loan application; this clause closes that permission and requires technical evidence. It supplements, not replaces, the full Article 28 agreement (security, subprocessors, rights support, incidents, audits and deletion/return), and cannot authorise otherwise unlawful processing.
