#!/usr/bin/env python3
"""Python runner and input validator for sal-proposal-sow-quote-templates."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "358",
  "slug": "sal-proposal-sow-quote-templates",
  "title": "Clear B2B Proposals, Statements of Work (SOW), and Order Forms",
  "description": "Standardizes executive B2B proposals, Statements of Work (SOW), and Order Forms to eliminate scope ambiguity, accelerate legal review, and ensure clean billing handoffs.",
  "category": "Sales, CRM & Customer Success",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Approved Commercial Quote",
      "detail": "SKU list, quantities, unit pricing, term length, billing frequency, and payment terms."
    },
    {
      "field": "Discovery & ROI Summary",
      "detail": "Buyer-stated objectives, success metrics, and target go-live date."
    },
    {
      "field": "Implementation Scope",
      "detail": "Deliverables, customer responsibilities, timeline milestones, and exclusions."
    },
    {
      "field": "Legal & Billing Templates",
      "detail": "Standard MSA link or paper, tax/entity details, and renewal/uplift clauses."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Draft the 1-Page Executive Proposal Summary",
      "actions": [
        "Summarize the buyer's current challenge, target business outcomes, and recommended solution package.",
        "Include the implementation timeline and key ROI/payback highlights for executive approvers who missed earlier calls."
      ]
    },
    {
      "stepTitle": "Build an Unambiguous Order Form",
      "actions": [
        "Itemize every SKU, seat/usage unit, unit price, discount (if any), and total contract value (TCV) alongside ARR.",
        "Specify subscription start date, term length, billing schedule (e.g., Net 30 annual upfront), and auto-renewal notice window."
      ]
    },
    {
      "stepTitle": "Author a Bounded Statement of Work (SOW)",
      "actions": [
        "List numbered deliverables, milestone dates, and objective completion/acceptance criteria.",
        "Add an explicit 'Customer Responsibilities' section (data access, SME availability) and an 'Out of Scope' list."
      ]
    },
    {
      "stepTitle": "Run Pre-Send Finance and Legal Preflight",
      "actions": [
        "Verify legal entity name, billing contact, PO requirement, and tax status match CRM and finance records.",
        "Confirm non-standard terms (custom SLAs, termination for convenience) have written deal-desk approval."
      ]
    },
    {
      "stepTitle": "Present Live and Track Signature",
      "actions": [
        "Walk the Champion through the proposal and Order Form live before sending for e-signature.",
        "Track document opens and route any legal redlines immediately to counsel with context."
      ]
    }
  ],
  "rules": [
    "Order Form Precedence Rule: Specify clearly whether Order Form commercial terms supersede conflicting MSA clauses.",
    "SOW Change Order Trigger: Any deliverable outside the written SOW requires a signed Change Order before work begins.",
    "Zero unapproved custom payment terms (>Net 45) or uncapped liability clauses."
  ],
  "pitfalls": [
    "Emailing a bare PDF price quote without context, allowing internal detractors to judge price without value.",
    "Writing open-ended SOW language like 'assist with all data migration' that creates unlimited services liability.",
    "Mismatched dates or SKU quantities between the CRM opportunity, Order Form, and billing system."
  ],
  "checklist": [
    "Executive proposal template with buyer problem, solution, and ROI summary.",
    "Standardized Order Form with clear SKUs, billing terms, and renewal clauses.",
    "Bounded SOW template with deliverables, customer duties, and out-of-scope exclusions.",
    "Pre-send commercial and legal preflight checklist."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
