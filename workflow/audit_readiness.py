#!/usr/bin/env python3
"""Offline readiness workflow; no applicant records, model calls or legal certification."""
import argparse
import hashlib
import json
from pathlib import Path

CHECKS = {
    "minimised_financial_features": ("GDPR Articles 5(1)(c), 9", "Justify inputs and remove unnecessary narratives/sensitive features."),
    "vendor_training_disabled": ("GDPR Articles 5(1)(b), 6, 28", "Disable and evidence exclusion of own-purpose vendor training."),
    "article28_role_and_contracts_verified": ("GDPR Article 28", "Verify roles by operation and execute applicable DPAs."),
    "international_transfer_safeguards_verified": ("GDPR Chapter V", "Verify legal recipient, transfer tool and effective safeguards."),
    "article22_exception_or_meaningful_predecision_review": ("GDPR Article 22", "Establish valid exception/safeguards or meaningful review before significant decisions."),
    "dpia_completed": ("GDPR Articles 35–36", "Complete DPIA, test mitigation and resolve high residual risk."),
    "access_controls_verified": ("GDPR Articles 25, 32", "Evidence least privilege and controlled support access."),
    "retention_and_deletion_verified": ("GDPR Articles 5(1)(e), 17, 28", "Approve schedule and verify deletion/backup handling."),
    "rights_and_breach_workflows_tested": ("GDPR Articles 12–22, 33–34", "Exercise rights, reconsideration and incident workflows."),
}

def assess(raw):
    data = json.loads(raw)
    if data.get("synthetic") is not True:
        raise ValueError("Only explicitly synthetic setup metadata is permitted.")
    controls = data.get("controls")
    if not isinstance(controls, dict) or set(controls) != set(CHECKS):
        raise ValueError("Controls must contain exactly the documented control names.")
    results = []
    for name, (reference, action) in CHECKS.items():
        value = controls[name]
        if value is not None and type(value) is not bool:
            raise ValueError(f"Control {name} must be true, false or null.")
        status = "declared_ready_unverified" if value is True else "fail" if value is False else "unknown"
        results.append({"control": name, "status": status, "reference": reference, "required_action": action})
    blockers = sum(r["status"] != "declared_ready_unverified" for r in results)
    return {
        "workflow_version": "1.0", "scenario": data["scenario"],
        "input_sha256": hashlib.sha256(raw).hexdigest(), "synthetic": True,
        "recommendation": "STOP_LIVE_PROCESSING" if blockers else "READY_FOR_HUMAN_EVIDENCE_REVIEW_ONLY",
        "blocker_count": blockers, "checks": results,
        "limitation": "Checks declared metadata only; true is not verified compliance. No credit model, applicant decision or vendor evidence was tested."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = assess(args.input.read_bytes())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"{result['recommendation']}: {result['blocker_count']} unresolved controls")

if __name__ == "__main__":
    main()
