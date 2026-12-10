# Datacenter Knowledge Library Index

Welcome to the local **Datacenter Knowledge Library**. This directory index organizes all technical standards, installation best practices, material specifications, engineering bulletins, and Voice of the Customer (VoC) field research related to data center infrastructure, hyperscale AI deployments, and data center lifecycle refresh initiatives.

---

## 🧭 Quick Navigation for Agents & Users

* [1. Standards, Best Practices & Technical Specifications](#1-standards-best-practices--technical-specifications)
* [2. Product Strategy, Materials & Engineering Specs](#2-product-strategy-materials--engineering-specs)
* [3. Voice of the Customer (VoC) & Contractor Supply Chain](#3-voice-of-the-customer-voc--contractor-supply-chain)
* [4. Technical Data Sheets (TDS) & Product Bulletins](#4-technical-data-sheets-tds--product-bulletins)
* [5. Agent Retrieval & Query Guide](#5-agent-retrieval--query-guide)

---

## 1. Standards, Best Practices & Technical Specifications

| Document / Asset | Location / Relative Path | Primary Focus | Target Personas | Direct Link |
| :--- | :--- | :--- | :--- | :--- |
| **Fiber Optic Labeling Workflows & Pain Points** | `Datacenter Refresh/Fiber Optic Labeling Workflows and Pain Points.md` | Research on how L11 rack builders, ODMs, and contractors label fiber cables/connectors (flag vs. wrap vs. Turn-Tell vs. heat-shrink), sub-2 mm adhesion/snagging/thermal pain points, AI cluster OSFP/QSFP density, and ideal solution requirements. | `Electrical & HVAC Contractors`, `IT Admins & Enterprise Operations`, `Supply Chain & Traceability Managers` | [Open Research](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Fiber%20Optic%20Labeling%20Workflows%20and%20Pain%20Points.md) |
| **Fiber Optic QA/QC Inspection & End-Face Criteria** | `Datacenter Refresh/Fiber Optic QA-QC Inspection and End-Face Criteria.md` | Quality criteria & testing thresholds (IEC 61300-3-35 Zone A–D core/cladding limits), Insertion Loss (IL), Optical Return Loss (ORL), Bit Error Rate (BER), cleaning chemistry rules, and field turnover checklist. | `IT Admins & Enterprise Operations`, `Electrical & HVAC Contractors` | [Open Guide](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Fiber%20Optic%20QA-QC%20Inspection%20and%20End-Face%20Criteria.md) |
| **Fiber Optic Cabling Installation Best Practices** | `Datacenter Refresh/Fiber Optic Cabling Installation Best Practices.md` | 15 industry best practices (CABLExpress / TIA-942 / TIA-606-C) covering port mapping, cardboard unboxing rules, furcation points, Velcro vs. zip ties, cleaning, bend radius, and Tier 1/2 testing. | `Electrical & HVAC Contractors`, `IT Admins & Enterprise Operations` | [Open Guide](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Fiber%20Optic%20Cabling%20Installation%20Best%20Practices.md) |
| **Datacenter TIA-606-C Compliance Guide** | `Datacenter Refresh/Datacenter TIA-606-C Compliance.md` | Complete TIA-606-C administration guide: Class 1–5 hierarchy, mandatory labeled components (cables, ports, racks, busbars, firestops), label materials (self-lams, flags, heat shrink), printing specs, and MTTR/ROI calculation ($9k/min downtime). | `IT Admins & Enterprise Operations`, `Electrical & HVAC Contractors` | [Open Guide](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Datacenter%20TIA-606-C%20Compliance.md) |
| **Global Datacenter Requests & Label Schemas** | `Datacenter Refresh/Global Datacenter requests.md` | Summary of TIA-606-C component placement rules, identifier formats (`B1-TR2-PP05-P12`), color-coding table (Orange, Green, Purple, White, Gray, Blue, Yellow, Red, Brown), and regional material comparison notes. | `Electrical & HVAC Contractors`, `IT Admins & Enterprise Operations` | [Open Reference](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Global%20Datacenter%20requests.md) |

---

## 2. Product Strategy, Materials & Engineering Specs

| Document / Asset | Location / Relative Path | Primary Focus | Target Personas | Direct Link |
| :--- | :--- | :--- | :--- | :--- |
| **Material Requirements (Low Cost Regional Datacenters)** | `Low Cost Regional Datacenters/2026-09-28 - Material Requirements.md` | Requirements for small diameter (SD: 0.8mm–2.0mm) and Halogen-Free (HF: S-3209, S-3470) self-laminating materials for Wraptor A6500 in Asian/China AI datacenters (Quanta/Meta CY27 mandate; HCl outgassing prevention; competitor benchmarks). | `Supply Chain & Traceability Managers`, `Electrical & HVAC Contractors` | [Open MRD](file:///g:/My%20Drive/personal_notes/notes/datacenter/Low%20Cost%20Regional%20Datacenters/2026-09-28%20-%20Material%20Requirements.md) |
| **China Request: Wraptor HF & SD Presentation (PDF)** | `Datacenter Refresh/China request_Wraptor HF & SD_2026_Aug.pptx.pdf` | Detailed engineering and business slide deck addressing competitive applicator pricing, cycle times (2–3s vs 5s), Penang plant localization, and halogen-free label evaluation. | `Supply Chain & Traceability Managers` | [Open Slide Deck PDF](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/China%20request_Wraptor%20HF%20%26%20SD_2026_Aug.pptx.pdf) |
| **Data Center Refresh Strategic Framework** | `Datacenter Refresh/Data Center Refresh.md` | Datacenter lifecycle model (Design, Build, Operate, Refresh), Uptime Institute downtime metrics (40% greater failure after 5–7 yrs), potential VoC partners (CompuDynamics, Salute), and JTBD alignment. | `IT Admins & Enterprise Operations`, `All Users` | [Open Strategy Note](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Data%20Center%20Refresh.md) |

---

## 3. Voice of the Customer (VoC) & Contractor Supply Chain

| Document / Asset | Location / Relative Path | Primary Focus | Target Personas | Direct Link |
| :--- | :--- | :--- | :--- | :--- |
| **SEA Datacenter Supply Chain Breakdown** | `Datacenter Refresh/SEA Datacenter.md` | Mapping the AWS datacenter contractor ecosystem: GPU rack builders, contract manufacturers (Jabil, Celestica), electrical panel builders, harness subcontractors, and AWS labeling specifications (B-427, 16-digit alphanumeric serials, SDK/API printing). | `Supply Chain & Traceability Managers`, `Electrical & HVAC Contractors` | [Open Supply Chain Note](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/SEA%20Datacenter.md) |
| **Datacenter VoC Discovery & Research Plan** | `Datacenter Refresh/2026-10-27 - Datacenter VoC.md` | Exploration plan identifying who actually marks and labels cables across rack builders, panel builders, and harness contractors during build-outs and refreshes. | `Electrical & HVAC Contractors`, `All Users` | [Open VoC Plan](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/2026-10-27%20-%20Datacenter%20VoC.md) |

---

## 4. Technical Data Sheets (TDS) & Product Bulletins

The `Datacenter Refresh/` folder contains official Brady product and material specification sheets:

* [China request_Wraptor HF & SD_2026_Aug.pptx](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/China%20request_Wraptor%20HF%20%26%20SD_2026_Aug.pptx) — Source presentation file for Wraptor Halogen-Free & Small Diameter requirements.
* [BWS707-EN-201111.pdf](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/BWS707-EN-201111.pdf) — Brady Workstation product bulletin / specifications.
* [MZ0470_EN_7-Dec-2018.pdf](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/MZ0470_EN_7-Dec-2018.pdf) — Technical bulletin on cable identification materials.
* [MZ2155-EN-202412-preliminary.pdf](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/MZ2155-EN-202412-preliminary.pdf) — Preliminary technical specification for high-performance data center labeling materials.
* [MZS1306 EN- 202607.pdf](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/MZS1306%20EN-%20202607.pdf) — Wire and cable material data sheet.
* [MZS1717-EN-202604.pdf](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/MZS1717-EN-202604.pdf) — Material compliance and performance data sheet.
* [MZS1812-EN-202511.pdf](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/MZS1812-EN-202511.pdf) — High-durability wire wrap data sheet.

---

## 5. Agent Retrieval & Query Guide

When an agent needs to retrieve information or draft recommendations on datacenter topics, use this cheat sheet to query the right file:

```
┌────────────────────────────────────────────────────────┬────────────────────────────────────────────────────────┐
│ If the task involves...                                │ Check this document first...                           │
├────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────┤
│ Rack builder/contractor labeling, flag vs wrap, AI GPU │ Datacenter Refresh/Fiber Optic Labeling Workflows...   │
│ End-face contamination, IEC 61300-3-35, QA/QC testing  │ Datacenter Refresh/Fiber Optic QA-QC Inspection...     │
│ TIA-606-C compliance, classes, ROI, MTTR, label types   │ Datacenter Refresh/Datacenter TIA-606-C Compliance.md   │
│ Fiber installation, bend radius, Velcro vs zip, testing│ Datacenter Refresh/Fiber Optic Cabling Installation... │
│ Halogen-Free (HF), Small Diameter (SD), Wraptor, China │ Low Cost Regional Datacenters/2026-09-28 - Material... │
│ AWS specs, Jabil/Celestica, rack/panel builder roles    │ Datacenter Refresh/SEA Datacenter.md                   │
│ Data center refresh lifecycle, Uptime Institute stats   │ Datacenter Refresh/Data Center Refresh.md              │
│ Color-coding standards, identifier naming schemes       │ Datacenter Refresh/Global Datacenter requests.md       │
└────────────────────────────────────────────────────────┴────────────────────────────────────────────────────────┘
```

---

*Last Updated: 2026-12-10*
