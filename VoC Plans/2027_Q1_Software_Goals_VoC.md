---
date: 2026-11-20
type: voc-plan
tags: [voc, plan, software, hypotheses, 2027, q1]
aliases: [Software VoC Plan, 2027 Q1 Software VoC Plan]
---

# 2027 Q1 Software VoC Plan (Hypotheses-Driven)

> [!info] Plan Overview
> This Software Voice of Customer (VoC) plan has been restarted fresh in a structured **Hypotheses Format** to directly test, discover, and explore 8 strategic software initiatives. Each hypothesis defines the target persona, expected JTBD/value outcome, key field questions, validation signals, and recommended Brady field contacts.

## Hypotheses Summary Matrix

| # | Stage | Initiative | Primary Persona(s) |
| :-: | :--- | :--- | :--- |
| **1** | **Validate** | Schematic-to-Label Extraction (JTBD Savings) | Electrical & HVAC Contractors |
| **2** | **Validate** | SDS-to-GHS Label Extraction (JTBD Savings) | EHS & Compliance Officers |
| **3** | **Discovery** | Automated Arc Flash Label Generation Workflow | EHS & Compliance Officers; Electrical & HVAC Contractors |
| **4** | **Validate** | Shared Asset Sharing & License Management Simplification | IT Admins & Enterprise Operations; All Users |
| **5** | **Validate** | MCP and API Value | IT Admins & Enterprise Operations |
| **6** | **Discovery** | Integration as a Service (IaaS) | IT Admins & Enterprise Operations; Supply Chain & Traceability Managers |
| **7** | **Discovery** | Digital Twinning | Supply Chain & Traceability Managers; IT Admins & Enterprise Operations |
| **8** | **Explore** | DPP (Digital Product Passport) Integration | Supply Chain & Traceability Managers; EHS & Compliance Officers |

---

## Detailed VoC Hypotheses

### H1. Validate: Schematic-to-Label Extraction (JTBD Savings)
* **Stage:** Validate
* **Target Persona(s):** `Electrical & HVAC Contractors` (including Panel Builders)
* **Target Verticals:** Datacenters, Industrial Automation, ADM, Electronics
* **Hypothesis:** We believe `Electrical & HVAC Contractors` spend excessive time and introduce transcription errors manually extracting wire, terminal, and component IDs from electrical schematics (CAD/PDF) into labeling software. Automated Schematic-to-Label extraction will deliver significant, quantifiable JTBD time savings and reduce rework during panel build and field installation.
* **Key VoC Questions:**
  * Walk us through your current step-by-step workflow from receiving a schematic (PDF/CAD/EPLAN/AutoCAD) to printing labels—where do you lose the most time?
  * How many hours per panel/job are spent manually keying or formatting wire/component data, and what is the cost of a mislabeled wire?
  * What level of extraction accuracy (e.g., 85% with quick review vs. 99%+) is required for you to trust and adopt an automated tool?
* **Validation / Success Signal:** Quantified time savings benchmark (e.g., ≥50% reduction in data prep time per job), clear file-format priorities (PDF vs. native CAD), and confirmed willingness to adopt/pay.
* **Recommended Contacts:**
  * **Councils/Verticals:** PWID Automation Council (Emily Ralph, Dan Pfaller), Data Centers Council (Jon Giaimo)
  * **Field TMs (PWID):** Patrick Mahony / Louis Head (CA), Chris Bennett (PNW), Brent Cooper (NV/UT), Rodney Wagner (AZ)

---

### H2. Validate: SDS-to-GHS Label Extraction (JTBD Savings)
* **Stage:** Validate
* **Target Persona(s):** `EHS & Compliance Officers`
* **Target Verticals:** Manufacturing, Labs/Chemicals, Electronics, ADM
* **Hypothesis:** We believe `EHS & Compliance Officers` waste substantial time manually reading multi-page Safety Data Sheets (SDS) and re-keying pictograms, signal words, and H/P statements to create compliant secondary container labels. Automated SDS-to-GHS extraction will measurably reduce label creation time and eliminate compliance transcription errors.
* **Key VoC Questions:**
  * How often do you create or update GHS secondary container labels, and how long does it take to go from a raw SDS PDF to a printed label today?
  * Do you currently pull data from an SDS management system (e.g., VelocityEHS, SiteHawk, Chemwatch) or directly from supplier PDFs?
  * What compliance risks or audit findings have you experienced with manual GHS labeling?
* **Validation / Success Signal:** Baseline minutes-per-label vs. target automated time, identification of primary SDS sources (PDFs vs. third-party databases), and strong perceived value in compliance accuracy.
* **Recommended Contacts:**
  * **Councils:** VWS Services & Software Council (Ben Starke, Lucia Morales, Matt Goode)
  * **Field TMs (VWS):** Anthony Rodrigues / Whitney Moore (NorCal), Jason Cormier / Laura Bilek (PNW), Ryan Moore (NV/UT)

---

### H3. Discovery VoC: Automated Arc Flash Label Generation Workflow
* **Stage:** Discovery
* **Target Persona(s):** `EHS & Compliance Officers`, `Electrical & HVAC Contractors`
* **Target Verticals:** Datacenters, Heavy Manufacturing, Utilities, ADM
* **Hypothesis:** We believe `EHS & Compliance Officers` and `Electrical & HVAC Contractors` experience painful, manual handoffs between arc flash engineering studies (e.g., SKM, ETAP, EasyPower) and physical NFPA 70E / IEEE 1584 label printing, creating an opportunity for an automated end-to-end Arc Flash label generation workflow.
* **Key VoC Questions:**
  * Who performs your arc flash hazard analysis (in-house engineers vs. third-party electrical engineering firms), and in what format do you receive the study results?
  * How do you currently translate engineering study outputs into printed, compliant arc flash labels—and how do you handle 5-year study updates or equipment changes?
  * What breaks down most often between the engineering study, label printing, and field application?
* **Discovery Signal:** Clear map of the end-to-end Arc Flash workflow, dominant study software export formats (CSV/Excel/XML/PDF), and whether the primary buyer/user is the facility EHS team or the electrical contractor/engineering firm.
* **Recommended Contacts:**
  * **Councils/Verticals:** VWS Services & Software Council (Ben Starke, Matt Goode), Data Centers Council (Jon Giaimo, Ryan OG Moore)
  * **Field TMs:** VWS & PWID West/Southwest TMs covering Datacenter and industrial accounts

---

### H4. Validate: Shared Asset Sharing & License Management Simplification Value
* **Stage:** Validate
* **Target Persona(s):** `IT Admins & Enterprise Operations`, `All Users`
* **Target Verticals:** Multi-site Enterprise, Datacenters, ADM, Electronics
* **Hypothesis:** We believe `IT Admins & Enterprise Operations` and distributed labeling teams struggle with template version drift, manual file sharing across workstations, and burdensome per-seat license management. Simplifying shared asset repositories (templates, graphics, databases) and centralizing license administration will significantly reduce IT overhead and improve cross-site label standardization.
* **Key VoC Questions:**
  * How do you currently distribute approved label templates, logos, and data sources across multiple users or facilities—and how do you prevent outdated templates from being printed?
  * What are your biggest frustrations with provisioning, transferring, or auditing software licenses today?
  * Would centralized web/cloud-based asset sharing and license management remove barriers to expanding software seats across your organization?
* **Validation / Success Signal:** Confirmed IT/admin pain points around license activation/deactivation and template governance, plus clear enterprise requirements (e.g., SSO, role-based access, approval workflows).
* **Recommended Contacts:**
  * **Leadership/Global:** Sanjay Gupta (Global Accounts), Regional Managers (Ryan Sparks, Steve Sampson, Tommy Swartz)
  * **Councils:** VWS Services & Software Council, PWID Automation Council

---

### H5. Validate: MCP and API Value
* **Stage:** Validate
* **Target Persona(s):** `IT Admins & Enterprise Operations`
* **Target Verticals:** Electronics, ADM, Datacenters, High-Automation Manufacturing
* **Hypothesis:** We believe `IT Admins & Enterprise Operations` and internal developers need modern, standardized APIs—and increasingly Model Context Protocol (MCP) interfaces—to programmatically trigger label generation from existing enterprise systems and emerging AI/agentic workflows without maintaining brittle custom print scripts.
* **Key VoC Questions:**
  * Where in your organization are you currently trying to automate label creation or printing from another software system (ERP, MES, WMS, internal portals)?
  * Are your IT or engineering teams actively adopting AI agents or MCP-based tools for operational workflows, and where could an MCP server for labeling/compliance add value?
  * What technical capabilities (REST API, cloud print webhooks, SDKs, MCP tools, security/auth standards) are must-haves for your IT team to approve an integration?
* **Validation / Success Signal:** Concrete customer use cases for API-driven printing vs. MCP/AI-assisted workflows, clear technical requirements, and identification of early-adopter IT/engineering design partners.
* **Recommended Contacts:**
  * **Councils/Verticals:** PWID Automation Council (Emily Ralph, Dan Pfaller), Todd Kessel (Electronics), JT Strough (ADM), Sanjay Gupta (Global Accounts)

---

### H6. Discovery: Integration as a Service (IaaS)
* **Stage:** Discovery
* **Target Persona(s):** `IT Admins & Enterprise Operations`, `Supply Chain & Traceability Managers`
* **Target Verticals:** Manufacturing, Electronics, ADM, Logistics/Supply Chain
* **Hypothesis:** We believe many mid-market and enterprise organizations want automated labeling integrated with their ERP/MES/WMS/PLM systems (e.g., SAP, Oracle, NetSuite, Ignition) but lack the internal IT resources to build and maintain custom connectors—creating a viable opportunity for a productized "Integration as a Service" offering.
* **Key VoC Questions:**
  * When you need to connect labeling to an upstream system (ERP, MES, PLM, CAD), do you prefer building it in-house, hiring a system integrator, or buying a managed connector from the vendor?
  * Which specific upstream systems represent your highest-priority integration bottlenecks today?
  * How would you expect a vendor-managed Integration as a Service offering to be priced, deployed (cloud vs. on-prem agent), and supported?
* **Discovery Signal:** Top 3–5 target upstream enterprise systems, buyer preference between self-serve connectors vs. managed services, and commercial appetite (subscription/service willingness to pay).
* **Recommended Contacts:**
  * **Leadership/Verticals:** Andy Crook (Global Biz Dev), Sanjay Gupta (Global Accounts), PWID Automation Council (Emily Ralph, Dan Pfaller)

---

### H7. Discovery: Digital Twinning
* **Stage:** Discovery
* **Target Persona(s):** `Supply Chain & Traceability Managers`, `IT Admins & Enterprise Operations`
* **Target Verticals:** Datacenters, ADM, Electronics, Smart Manufacturing
* **Hypothesis:** We believe `Supply Chain & Traceability Managers` and operations leaders in high-value verticals are investing in Digital Twin initiatives where physical identification (serialized labels, 2D barcodes, RFID) serves as the essential physical-to-digital link for lifecycle tracking, maintenance, and operational telemetry.
* **Key VoC Questions:**
  * How is your organization defining and deploying "Digital Twins" today (e.g., asset/equipment twins, datacenter rack/cable twins, product lifecycle twins)?
  * How are physical components currently linked to their digital twin records, and what breaks down when labels degrade, change, or are scanned in the field?
  * What role do you expect your identification/labeling software to play in creating, updating, or querying digital twin records?
* **Discovery Signal:** Concrete customer definitions of Digital Twinning, identification of the physical-to-digital data bridge (QR/RFID/serialization), and target platforms (e.g., Siemens, Autodesk, Bentley, DCIM tools).
* **Recommended Contacts:**
  * **Verticals:** Jon Giaimo (Data Centers), JT Strough (Aerospace & Defense), Todd Kessel (Electronics)
  * **EMEA:** Hilde De Swerdt, Tom Bieseman (for Industry 4.0 / European manufacturing perspectives)

---

### H8. Explore: DPP (Digital Product Passport) Integration
* **Stage:** Explore
* **Target Persona(s):** `Supply Chain & Traceability Managers`, `EHS & Compliance Officers`
* **Target Verticals:** Electronics, Batteries/Energy, Industrial Equipment, Global Manufacturers exporting to EU
* **Hypothesis:** We believe manufacturers selling regulated products into the European market face upcoming EU Digital Product Passport (DPP / ESPR) mandates and will require labeling software that seamlessly generates compliant serialized data carriers (QR, GS1 Digital Link, RFID) connected to DPP compliance repositories.
* **Key VoC Questions:**
  * How is your organization preparing for EU Digital Product Passport (DPP) regulations, and which product lines are impacted first?
  * Where will your DPP product/sustainability data live (internal PLM/ERP vs. third-party DPP platform), and how do you plan to generate and manage the physical data carriers on products and packaging?
  * What timeline are you working against, and what capabilities would you expect from a labeling software vendor vs. a dedicated DPP platform?
* **Exploration Signal:** Maturity level of customer DPP readiness (awareness vs. active pilots), preferred data carrier standards (GS1 Digital Link, QR, RFID), and potential DPP platform ecosystem partners.
* **Recommended Contacts:**
  * **EMEA Leadership & PMMs:** Paul Ingleby (Dir PM & NPD), Hilde De Swerdt, Tom Bieseman, Louis-Emile Lammertyn, Ilse Strobbe
  * **Global:** Sanjay Gupta (Global Accounts), Todd Kessel (Electronics)

---

## Execution Next Steps
- [ ] Review and prioritize which of the 8 hypotheses require immediate Q1 field interviews vs. Q2 scheduling.
- [ ] Coordinate with Council Champions and Regional/EMEA leads to source 2–3 target customers per high-priority hypothesis.
- [ ] Generate tailored TM/customer interview guides for each scheduled session (linking relevant ADO Features/Stories where applicable).
- [ ] Log individual interview syntheses in `g:\My Drive\Personal Notes\VoC Plans\` using the standard `voc-interview` template and update hypothesis status (`Validated`, `Invalidated`, `In Progress`).
