# Same product, privacy lens

**Track:** Module 7 — GDPR · **When:** Week 7, Day 3 · **Status:** Required

This repository contains everything you need for this lab.

## Files

- [`instructions.md`](./instructions.md) — the lab instructions
- [`rubric.md`](./rubric.md) — how your submission is graded; this is what the AI reviewer checks your PR against

## How to complete this lab

1. **Fork** this repository.
2. Do the work described in `instructions.md`, committing to your fork.
3. Open a **pull request** back into this repository.
4. You'll receive **AI feedback** on your PR based on `rubric.md`. Address any blocking feedback and push updates to the same PR.

## Submission hygiene

- Keep this repository scoped to this lab only — no unrelated projects or personal files.
- Use clear, descriptive filenames.
- Remove secrets, API keys, and tokens before committing.

## QuickLend submission

Start with [lab_proof.md](lab_proof.md). The submission contains only this GDPR lab and its synthetic evidence; the course instructions and grading rubric are preserved.

| File | Contents |
| --- | --- |
| [.gitignore](.gitignore) | Excludes Python cache and local OS metadata |
| [lab_proof.md](lab_proof.md) | Reviewer entry point: scope, reproducible run, evidence, conclusion, limitations and completion status |
| [quicklend_gdpr_audit_pack.md](quicklend_gdpr_audit_pack.md) | Transition, shared facts, audit worksheet A–C and 300–400-word client recommendation memo |
| [quicklend_privacy_design_and_dpia.md](quicklend_privacy_design_and_dpia.md) | Six-item design checklist, DPIA outline and proposed vendor DPA clause |
| [quicklend_partner_review.md](quicklend_partner_review.md) | Partner rubric and debrief worksheet; actual feedback is pending |
| [legal_sources.md](legal_sources.md) | Official sources, provisions and research date |
| [workflow/audit_readiness.py](workflow/audit_readiness.py) | Offline, standard-library workflow checking declared readiness controls; not a credit model or legal certification |
| [workflow/quicklend_synthetic_setup.json](workflow/quicklend_synthetic_setup.json) | Synthetic baseline input with known gaps and unverified controls |
| [evidence/readiness_result.json](evidence/readiness_result.json) | Actual workflow output: blockers, evidence labels, input hash and launch status |
| [evidence/run_record.md](evidence/run_record.md) | Command, result and reproducibility checks |

## Reproduce

Use Python 3.10+; no downloads, credentials, dependencies or network calls are needed:

```sh
python3 workflow/audit_readiness.py workflow/quicklend_synthetic_setup.json --output evidence/readiness_result.json
```

An exit code of 0 means the workflow executed; read `recommendation` for the readiness result. It does not mean the product passed.

## Status

The document and reproducible evidence are complete. No real company system, vendor contract or applicant data was inspected. Partner sharing, peer scoring and the actual client response are not complete and must not be presented as performed.

Submission repository: [Armin-Seyfi/lab-gdpr-compliance](https://github.com/Armin-Seyfi/lab-gdpr-compliance).
