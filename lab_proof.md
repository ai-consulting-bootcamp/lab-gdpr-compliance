# Lab Proof — Same Product, Privacy Lens

**Scenario:** QuickLend credit scoring · **Date:** 29 November 2026<br>
**Recommendation:** **STOP the current live deployment.** Synthetic development may proceed; a redesigned live service is conditional on evidenced legal and operational clearance.

## Reviewer route

1. Read the [GDPR Audit Pack](quicklend_gdpr_audit_pack.md): shared fact pattern, data flow, worksheet A–C and the 300–400-word client memo.
2. Review [privacy by design, DPIA outline and DPA clause](quicklend_privacy_design_and_dpia.md).
3. Inspect the reproducible workflow and evidence below; then use the [partner review rubric](quicklend_partner_review.md).
4. Consult [official legal sources](legal_sources.md) and the [README file map](README.md).

## Workflow export and one recorded run

The exported workflow is [audit_readiness.py](workflow/audit_readiness.py); input is [quicklend_synthetic_setup.json](workflow/quicklend_synthetic_setup.json). It assesses setup metadata against nine disclosed readiness controls. It never sends applicant information anywhere and never calculates a credit score.

```sh
python3 workflow/audit_readiness.py workflow/quicklend_synthetic_setup.json --output evidence/readiness_result.json
```

**Actual result:** `STOP_LIVE_PROCESSING: 9 unresolved controls`. Four controls fail against the training design and five are unknown; all nine block the proposed live rollout. See [machine-readable result](evidence/readiness_result.json) and [run record](evidence/run_record.md), including input SHA-256 and reproducibility checks.

## Evidence and final output

- **Input evidence:** explicitly labelled fictional company/vendor facts and true/false/null readiness declarations; no real contracts, certifications, personal data or live vendor records.
- **Produced evidence:** per-control status, legal reference, remediation and input hash in the JSON result. The finding is repeatable, but proves only that the workflow evaluates those declarations consistently.
- **Final advisory output:** the memo in the [audit pack](quicklend_gdpr_audit_pack.md#2-client-recommendation-memo): stop the baseline; settle vendor/transfer arrangements, complete the DPIA and legal routes, then test operating safeguards before a fresh launch decision.

## Failure encountered and limitation

The baseline failed the readiness gate: broad transaction inputs, training reuse, no evidenced Article 22 route and an incomplete DPIA prevent a supported launch recommendation. This is an actual output from synthetic inputs, **not a discovered production breach**. Unknown contracts, access, retention and response procedures cannot be treated as passed.

The workflow cannot validate model discrimination, detect sensitive bank inferences, prove deletion, interpret national lending law or certify a transfer mechanism. Even declaring every control true yields human evidence review only, not an automatic go decision. The DPIA outline and draft DPA clause are not substitutes for a completed assessment and executed contract.

## Completion and handoff

| Requirement | Status |
| --- | --- |
| Single scenario, transition, fact pattern, A–C worksheet | Prepared; training assumptions explicit |
| Client memo, three actions, residual risks | Prepared; 300–400 words |
| Design checklist, DPIA outline, DPA clause | Prepared; pass/fail/unknown separated |
| Workflow, input, one run, evidence and limitation | Executed locally; linked above |
| Partner fact-pattern confirmation, memo review, client response and debrief | **Pending real partner input**; blank rubric supplied, no invented scores |
| GitHub submission | [Course fork repository](https://github.com/Armin-Seyfi/lab-gdpr-compliance); original course instructions and rubric are preserved |

This package is ready for partner review; the real peer-review/debrief phase must be completed before claiming the full collaborative exercise is finished.
