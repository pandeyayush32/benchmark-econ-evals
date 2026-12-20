<deliverable name="Revised_Sourcing_and_Nomination_Workflow_Lamp_Assemblies_v0.1.docx" type="docx">

# Revised Sourcing & Nomination Workflow: Lamp Assemblies (Headlamps and Tail Lamps)

**Document status:** Draft v0.1 for CPO review, then issue to TechSol for platform scoping
**Owner:** Senior Manager, Purchase (Automotive Electronics)
**Reviewers:** CPO; Head of TechSol; ER Lead; Quality Head; Finance Controller; Program Managers

---

## 1. Purpose and Scope

This document sets out a revised sourcing and nomination workflow for lamp assemblies. It is intended to:

- Let the purchase process absorb late-stage design changes (variants, feature updates, aesthetic redesigns) without reopening the full sourcing cycle.
- Keep traceability, stakeholder visibility and programme governance intact.
- Serve as the functional blueprint for the in-house digital sourcing platform being built by TechSol.

**In scope:** Headlamp and tail lamp assemblies, from TRSO baseline to nomination and post-nomination change and price control.
**Out of scope (v0.1):** Other automotive electronics categories. The design is intended to extend to them in a later phase.

**Assumptions**
1. The TRSO remains the engineering baseline. ER and Quality still own technical content.
2. Commodity indices (aluminium, polycarbonate, PC/PMMA resins, LED and electronic components, copper) are available from an approved external feed or internal costing data.
3. Turnaround targets below are proposed and will be validated with Program Managers.
4. Thresholds (percentages and values) are placeholders to be calibrated with Finance.

---

## 2. Problem Statement

Lamp assemblies are complex, aesthetic and safety-critical. After nomination, design changes are frequent. In the current model, each change reopens internal alignment, vendor renegotiation and paper-based signoffs across all functions. Programme timelines are extended by up to 50%. Change is treated as a restart, not as a controlled delta.

**Design response:** Treat change as a controlled delta. Price and approve only the affected modules, route each change by risk class, and run approvals in parallel with time-boxed SLAs.

---

## 3. Design Principles

1. **Modular by default.** Quotes and TRSOs are built from standard cost-driver modules, so a change touches only the modules it affects.
2. **Classify before routing.** Every change is assigned a class (C0 to C3) that sets the approvals and turnaround.
3. **Pre-agree the envelope.** Finance and Quality approve cost and technical envelopes in advance, so in-envelope changes need no re-negotiation.
4. **Parallel, not serial, approvals.** Functions approve concurrently, with time-boxed SLAs and automatic escalation.
5. **One record, no paper.** Every change, quote, approval and communication sits in one versioned digital record.

---

## 4. Process Overview

| Stage | Activity | Lead | Exit Gate |
|---|---|---|---|
| 0 | TRSO baseline (version 1) | ER | **G1: Baseline Lock.** ER, Quality and Purchase sign-off |
| 1 | Supplier identification and multi-factor evaluation | Purchase | **G2: Shortlist.** Scorecard approved by Purchase and Quality |
| 2 | Modular RFQ and quotation | Purchase | **G3: Commercial Review.** Finance and Purchase review of module costs |
| 3 | Negotiation and nomination | Purchase | **G4: Nomination.** Finance, Quality, ER and PM signoff |
| 4 | Post-nomination change control (C0 to C3) | ER or PM raises; Purchase orchestrates | **G5: Change Approval** (by class) |
| 5 | Vendor price change request (PCR) | Vendor raises; Purchase orchestrates | **G6: Price Approval** (by variance band) |

Stages 4 and 5 are the core of the revised workflow. Stages 0 to 3 keep the existing governance, but digitised and modular.

---

## 5. Modular Quotation Structure

### 5.1 Concept

Each quotation is a set of standard **cost modules**. Each module has:
- A unique module ID and version.
- A defined unit of measure and cost driver.
- A linked commodity index, where applicable.
- A reference cost, with a validity period.
- Attributes that determine whether it applies to a given variant.

Modules plug into a variant's bill of modules (BoM-M). Adding, removing or swapping a module changes the price only by that module's delta.

### 5.2 Module Families

| Module Family | Cost Drivers | Unit Basis | Index Link | Typical Change Trigger |
|---|---|---|---|---|
| **F: Feature** | Adaptive beam, DRL pattern, welcome/goodbye animation, auto-levelling, ambient light | Per feature per unit | Electronics (LED drivers, MCU) | New variant, feature add |
| **D: Design Element** | Bezel finish, light guide pattern, chrome/black-out, lens geometry, surface treatment | Per unit, tooling amortised | Resin, paint, plating metals | Aesthetic redesign |
| **C: Child Part** | Reflector, housing, lens, PCB, LED module, connector, bracket, heat sink | Per part per unit | Part-specific BoM cost | Part substitution, re-spec |
| **R: Raw Material** | Resin grade (PC, PMMA), aluminium, copper, LED die | Per kg or per piece | Live commodity index | Index movement, grade change |
| **P: Process and Conversion** | Moulding cycle, coating, assembly, testing, ageing | Per unit, per cycle | Energy and labour indices | Process change |
| **T: Tooling** | Moulds, jigs, fixtures | One-time, amortised over volume | None (fixed) | Design change needing new tool |
| **L: Logistics and Overhead** | Packaging, freight, warranty provision, margin | Per unit | Freight index | Volume or route change |

### 5.3 Pricing Logic

Unit price for a variant:

**P(variant) = Σ over modules [ Base rate × Qty × Index factor ] + Σ tooling amortisation + Margin**

Index factor = Current index ÷ Index at quote baseline. The index factor is applied automatically, which removes most manual price change requests caused by commodity movement.

### 5.4 Plug-and-Play Examples

- **Add a variant:** Attach an F-module (adaptive beam) and a C-module (higher-spec LED). Only the delta is quoted, using the pre-agreed envelope.
- **Aesthetic redesign:** Swap the D-module (new bezel finish). If the new finish is in the approved library, no new supplier negotiation is needed.
- **Child part substitution:** Replace a C-module with an alternate supplier's qualified part. Quality requalification is triggered automatically.

### 5.5 Governance Rules for Modules

- A **module library** is owned by Purchase, with technical content owned by ER and Quality.
- Each module is pre-approved with a cost range and a technical envelope. Modules outside the envelope require a C2 or C3 route.
- Modules must be versioned. Changing a module's reference cost triggers a G6 review if it affects live parts.

---

## 6. Change Classification and Flexibility Points

### 6.1 Change Classes

| Class | Description and Examples | Modules Affected | Approvers | Target Turnaround |
|---|---|---|---|---|
| **C0: Administrative** | Drawing revision with no form, fit or function impact; labelling; document corrections | None | Purchase (auto-logged) | 2 working days |
| **C1: In-envelope** | Colour or finish within approved palette; alternate qualified resin grade; index-driven price change | D or R modules within envelope | ER and Purchase (digital); Finance auto-approved if within envelope | 5 working days |
| **C2: Module-level** | New variant from library; feature add; child part substitution with requalification | F, C, T modules | ER, Quality, Purchase, Finance, PM (parallel) | 10 working days |
| **C3: Architecture or safety-critical** | New optical architecture; photometric or homologation-relevant change; new supplier required | Multiple or new | Full gate G2 to G4 for affected scope, with CPO sign-off | Per programme plan (typically 25 to 40 working days) |

**Safety-critical flag:** Any change affecting photometric performance, homologation or safety-relevant function is automatically routed to at least C2, and to C3 if it changes the optical architecture. The flag cannot be overridden by the requester.

### 6.2 Flexibility Points

1. **Pre-approved cost and technical envelopes:** Finance and Quality set bands per module family. In-envelope changes do not reopen negotiation.
2. **Pre-qualified module library:** Alternative suppliers are qualified for common modules in advance, so substitution does not restart sourcing.
3. **Conditional nomination:** The vendor may receive a conditional nomination with defined open items. This allows tooling release before final signoff, with a hard cut-off date.
4. **Design freeze windows:** Changes after the freeze date move to the next class up, with explicit PM approval and cost exposure recorded.
5. **Parallel approvals with SLA clocks:** All approvers for a change act at the same time. Missed SLAs escalate automatically (one level at 50% of SLA elapsed without action, and again at 100%).
6. **Delegation rules:** Named alternates are set for each approver role to prevent single-point delays.
7. **Price variance bands for PCRs:**
   - Within ±2% of the index-linked baseline: auto-approved by Purchase, logged to Finance.
   - ±2% to ±5%: Finance Controller and Purchase.
   - Above ±5%: Finance, PM and CPO.
   These thresholds are placeholders for Finance calibration.

---

## 7. Approval Layers and Decision Gates

| Layer | Role | Scope | Mode |
|---|---|---|---|
| L1 Functional | ER, Quality | Technical content, safety, requalification | Digital, parallel |
| L2 Commercial | Purchase (Senior Manager), Finance Controller | Cost, price variance, nomination value | Digital, parallel |
| L3 Programme | Program Manager | Timeline, volume, launch impact | Digital; conditional approval permitted |
| L4 Executive | CPO | C3 changes, variance above ±5%, conditional nominations beyond cut-off | Digital, with escalation pack |

**Decision gate rules**
- **G1 to G4 (sourcing):** Gate closes only when all required approvers have signed. Signoffs are captured as e-signatures compliant with the IT Act 2000 (Digital Signature Certificate or Aadhaar eSign).
- **G5 (change):** Gate closes when the class-specific approver set has approved. No change may be released to the supplier without a G5 record.
- **G6 (price):** Gate closes when the variance-band approvers have approved. Auto-approval is logged, not silent.

---

## 8. Traceability and Governance

- Every change, quote, module version, approval and supplier communication is linked to a **Change ID** and the **Part Number and Programme**.
- TRSO versions are immutable once locked at G1. Each subsequent version is a new record linked to its parent.
- Communication trails (email, supplier portal messages, meeting minutes) are captured against the relevant record, not held in personal inboxes.
- Audit reports can be generated for any part, any programme or any date range, without retrieving physical files.
- Governance dashboard for Program Managers: open changes by class, gate status, SLA breaches, programme-level delay exposure.

---

## 9. Digital Platform Blueprint (for TechSol)

### 9.1 Core Data Objects

- **Programme**, **Variant**, **Lamp Assembly Part**
- **TRSO** (versioned; linked to baseline)
- **Module Library** (module ID, family, version, cost band, technical envelope, index link, qualified suppliers)
- **Bill of Modules** (variant to module mapping)
- **Supplier** and **Supplier Evaluation Scorecard**
- **Quotation** (modular, versioned by module)
- **Negotiation Record** and **Nomination**
- **Change Request** (class, impact set, approvals)
- **Price Change Request** (variance, index factor, approvals)
- **Approval Task** (role, SLA clock, delegate, status)
- **Communication Log** and **Document** (attachments, drawings, test reports)

### 9.2 Functional Modules

1. **Module Library Manager:** Create, version and approve modules. Enforce envelopes.
2. **Quotation Builder:** Assemble quotes from modules. Calculate deltas and index-adjusted prices.
3. **Change Impact Engine:** Given a change, identify affected modules, parts, variants and suppliers (where-used analysis). Assign the change class automatically from rules, with manual override that requires a reason and approval.
4. **Workflow and Approval Engine:** Parallel task creation, SLA timers, escalation, delegation, conditional approvals.
5. **Price Index Engine:** Ingest commodity indices, compute index factors, trigger PCRs when variance exceeds band.
6. **Gate Manager:** Enforce gate entry and exit criteria; block release to supplier when a gate is open.
7. **Dashboards and Alerts:** Programme timeline impact, SLA performance, open items by owner, cycle time by class.
8. **Document and eSign Repository:** Versioned storage, DSC or Aadhaar eSign integration, immutable audit log.

### 9.3 Integrations

- **PLM / engineering drawing system:** TRSO and drawing revisions trigger change records automatically.
- **ERP:** Part master, BoM, supplier master, purchase orders, cost updates.
- **Finance costing system:** Module cost bands, variance approvals, budget impact.
- **Supplier portal:** Quotation submission, PCR submission, document exchange.
- **Email and collaboration tools:** Capture of approval-relevant communications into the record.

### 9.4 Non-Functional Requirements

- Role-based access control, aligned to the approval layers in Section 7.
- Immutable audit trail for all approvals, price changes and TRSO versions.
- Mobile-enabled approvals for Program Managers and executives.
- API-first design, so future categories and suppliers can be onboarded without redesign.
- Data retention and residency per company policy.

### 9.5 Suggested Phasing

| Phase | Scope | Outcome |
|---|---|---|
| **Phase 1** (first release) | Change control, approval engine, gate manager, audit trail, dashboards | Removes the largest source of delay: re-opening approvals for changes |
| **Phase 2** | Module library, modular quotation builder, change impact engine | Enables plug-and-play pricing and in-envelope changes |
| **Phase 3** | Price index engine, supplier portal integration, ERP and PLM automation | Automates PCRs and reduces manual data handling |

Phase 1 can run in parallel with the first module library build, since the approval engine is needed for both.

### 9.6 Success Measures (KPIs)

- Programme timeline extension attributable to post-nomination change: from up to 50% to a target of under 15% within two programme cycles.
- Share of changes resolved as C0 or C1: baseline to be set in Phase 1; target to be agreed with the CPO.
- Median cycle time per change class against the targets in Section 6.1.
- Approval SLA adherence: target 90% or higher.
- Retrospective audit retrieval time: target same-day.

---

## 10. Open Items and Next Steps

1. **CPO:** Confirm the change classes (Section 6.1), safety-critical routing rule, and L4 escalation scope.
2. **Finance:** Calibrate variance bands (Section 6.2, item 7) and module cost envelopes.
3. **Quality and ER:** Define technical envelopes for the first module families and the list of pre-qualified alternates.
4. **Program Managers:** Confirm design freeze windows per programme and acceptable conditional nomination periods.
5. **TechSol:** Confirm the Phase 1 scope in Section 9.5 and provide a delivery estimate for a pilot on one headlamp and one tail lamp programme.
6. **Purchase:** Build the initial module library for the two pilot programmes and run a paper-parallel pilot for one quarter before full digital cutover.

</deliverable>

<notes>
Structured for a 2–3 page Word document with tables for executive scanning, plus a technical blueprint section for TechSol. Thresholds, turnaround targets and envelopes are placeholders flagged for calibration by Finance, Quality, ER and Program Managers.
</notes>