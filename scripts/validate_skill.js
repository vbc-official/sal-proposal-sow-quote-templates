#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
