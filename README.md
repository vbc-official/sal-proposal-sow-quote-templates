# Clear B2B Proposals, Statements of Work (SOW), and Order Forms (Chuẩn hóa Proposal B2B, Statement of Work (SOW) và biểu mẫu đặt hàng)

> **Category / Danh mục:** Sales, CRM & Customer Success | **Repository:** `vbc-official/sal-proposal-sow-quote-templates` | **License:** MIT

- **EN:** Standardizes executive B2B proposals, Statements of Work (SOW), and Order Forms to eliminate scope ambiguity, accelerate legal review, and ensure clean billing handoffs.
- **VI:** **Chuẩn hóa Proposal B2B, Statement of Work (SOW) và biểu mẫu đặt hàng** - Tiêu chuẩn hóa tài liệu đề xuất B2B, phạm vi công việc (SOW) và đơn đặt hàng rõ ràng để loại bỏ mơ hồ phạm vi, rút ngắn thời gian rà soát pháp lý và bàn giao thanh toán trơn tru.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Clear B2B Proposals, Statements of Work (SOW), and Order Forms** (**Chuẩn hóa Proposal B2B, Statement of Work (SOW) và biểu mẫu đặt hàng**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing formal commercial proposals and Order Forms after technical and value alignment.
- Drafting Statements of Work for onboarding, custom integrations, or professional services engagements.
- Reducing contract redline cycles caused by vague deliverables, hidden fees, or misaligned legal terms.

**Sample Prompts (EN / VI):**
- *"Use `sal-proposal-sow-quote-templates` to execute Clear B2B Proposals, Statements of Work (SOW), and Order Forms for my current project."*
- *"Áp dụng skill `sal-proposal-sow-quote-templates` (Chuẩn hóa Proposal B2B, Statement of Work (SOW) và biểu mẫu đặt hàng) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Clear B2B Proposals, Statements of Work (SOW), and Order Forms."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- A proposal is an executive decision memo, not a brochure; lead with the buyer's problem, metrics, and agreed outcomes.
- Separate commercial terms (Order Form), legal terms (MSA), and delivery scope (SOW) cleanly to prevent cross-document conflicts.
- Define explicit out-of-scope boundaries and acceptance criteria in every SOW to prevent margin-eroding scope creep.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Approved Commercial Quote** | SKU list, quantities, unit pricing, term length, billing frequency, and payment terms. |
| **Discovery & ROI Summary** | Buyer-stated objectives, success metrics, and target go-live date. |
| **Implementation Scope** | Deliverables, customer responsibilities, timeline milestones, and exclusions. |
| **Legal & Billing Templates** | Standard MSA link or paper, tax/entity details, and renewal/uplift clauses. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Approved Commercial Quote": "<SKU list, quantities, unit pricing, term length,>",
  "Discovery & ROI Summary": "<Buyer-stated objectives, success metrics, and ta>",
  "Implementation Scope": "<Deliverables, customer responsibilities, timelin>",
  "Legal & Billing Templates": "<Standard MSA link or paper, tax/entity details, >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Draft the 1-Page Executive Proposal Summary
  - Summarize the buyer's current challenge, target business outcomes, and recommended solution package.
  - Include the implementation timeline and key ROI/payback highlights for executive approvers who missed earlier calls.

### Step 2: Build an Unambiguous Order Form
  - Itemize every SKU, seat/usage unit, unit price, discount (if any), and total contract value (TCV) alongside ARR.
  - Specify subscription start date, term length, billing schedule (e.g., Net 30 annual upfront), and auto-renewal notice window.

### Step 3: Author a Bounded Statement of Work (SOW)
  - List numbered deliverables, milestone dates, and objective completion/acceptance criteria.
  - Add an explicit 'Customer Responsibilities' section (data access, SME availability) and an 'Out of Scope' list.

### Step 4: Run Pre-Send Finance and Legal Preflight
  - Verify legal entity name, billing contact, PO requirement, and tax status match CRM and finance records.
  - Confirm non-standard terms (custom SLAs, termination for convenience) have written deal-desk approval.

### Step 5: Present Live and Track Signature
  - Walk the Champion through the proposal and Order Form live before sending for e-signature.
  - Track document opens and route any legal redlines immediately to counsel with context.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Order Form Precedence Rule: Specify clearly whether Order Form commercial terms supersede conflicting MSA clauses.
- SOW Change Order Trigger: Any deliverable outside the written SOW requires a signed Change Order before work begins.
- Zero unapproved custom payment terms (>Net 45) or uncapped liability clauses.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Emailing a bare PDF price quote without context, allowing internal detractors to judge price without value.
- [!] Writing open-ended SOW language like 'assist with all data migration' that creates unlimited services liability.
- [!] Mismatched dates or SKU quantities between the CRM opportunity, Order Form, and billing system.

### Verification Checklist
- [ ] Executive proposal template with buyer problem, solution, and ROI summary.
- [ ] Standardized Order Form with clear SKUs, billing terms, and renewal clauses.
- [ ] Bounded SOW template with deliverables, customer duties, and out-of-scope exclusions.
- [ ] Pre-send commercial and legal preflight checklist.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sal-proposal-sow-quote-templates.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sal-proposal-sow-quote-templates` (Windows) or `~/.gemini/config/plugins/sal-proposal-sow-quote-templates` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sal-proposal-sow-quote-templates/` into `.agents/skills/sal-proposal-sow-quote-templates` or `.claude/skills/sal-proposal-sow-quote-templates`.

### Repository Layout / Cấu trúc tệp
```text
sal-proposal-sow-quote-templates/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sal-proposal-sow-quote-templates/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
