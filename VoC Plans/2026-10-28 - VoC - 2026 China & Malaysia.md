---
created: 2026-10-28 06:47
project: 
tags:
  - brainstorm
  - discovery
  - findings
  - research
  - insights
---
# VoC Plan

---

## 1. Research Objectives by Focus Area

### Wire & Cabling Solutions
* **Automated Marking & Cable Form Factors:**
  * Validate customer demand and use cases for automated labeling/marking on wide-diameter cables.
  * Uncover workflow limitations and innovation opportunities for thin-wire marking (e.g., fiber optics).
* **Workflow Gap Analysis:**
  * Map end-to-end identification processes for panel builders and networking contractors handling mixed-gauge cabling.
  * Isolate friction points across software, hardware handling, and field ergonomics.
* **Product Requirements:**
  * Establish technical requirements for cable ID systems: CAD/ERP software integration, data serialization, connectivity, and hardware form factors.
* **Low-Cost Automated Applicator Viability:**
  * Evaluate market appetite, cycle-time expectations, and acceptable feature trade-offs for an entry-level automated wrap-applicator (Wraptor alternative).
  * Scope build-versus-partner feasibility with regional OEM/development partners.

---

### Life Sciences & Lab Automation
* **Workflow Bottlenecks & Integration:**
  * Pressure-test identification automation in lab environments (target cycle times: $< 10$ seconds per container).
  * Assess container constraints: microcentrifuge tubes, cryovials, well plates, and glass versus polymer surfaces.
  * Detail marking performance standards: chemical resistance (DMSO, ethanol, xylene), cryogenic storage ($-196$°C), and autoclave compatibility.
* **Target System Profile & Economics:**
  * **Target throughput:** Mid-volume laboratories (peak volume: 200–500 samples/day, including intermittent/seasonal peaks).
  * **Target price window:** $20,000 – $25,000 capital expenditure.
  * **Technology evaluation:** Thermal Transfer (THT) vs. direct-to-vial Inkjet vs. UV/Fiber Laser.
  * **Handling mechanism:** Multi-axis articulated robotic arm vs. compact Cartesian gantry.
* **Commercialization & Consumables Strategy:**
  * Gauge lab willingness to purchase pre-labeled or Brady-branded consumables.
  * Identify OEM and private-label opportunities for both benchtop hardware and specialized consumables.

---

### Software & Digital Experience
* **Digital Workflow Optimization:** Uncover gaps between design/engineering software (BIM, CAD, EPLAN) and print execution on the factory floor or lab bench.
* **Feature Concept Testing:** Gather structured feedback on the **Intelligent Label Extraction** concept:
  * Ingestion accuracy across unstructured data formats (PDFs, schematics, CSVs).
  * Automated field mapping and user verification UX.

---

### Print & Verify Solutions
* **Core JTBD (Jobs-to-be-Done):** Map primary operational drivers for 1D/2D barcode inspection, optical character verification (OCV), and serialized compliance.
* **Verification Standards:** Determine customer expectations around grading standards (ISO/IEC 15415/15416, AIM DPM) versus basic pass/fail scans.
* **End-to-End Traceability:** Map upstream data handoffs (MES/LIMS/ERP) and downstream automated sorting, rejection handling, and audit logging.

---

## 2. Field Execution Itinerary

| Day     | Date       | Location / Site                                      | Core Focus & Key Objectives                                                                                                                    | Lead |
| :------ | :--------- | :--------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------- | :--- |
| **Sun** | 11/15/2026 | MSN --> Hong Kong(ideal Arrival before 8pm)          | Arrive HK before 8:00 PM; cross-border transit to Shenzhen                                                                                     |      |
| **Mon** | 11/16/2026 | Shenzhen                                             | **Molex, Amphenol & Shenzhen Factory Visit**<br>• High-density cable identification workflows<br>• Thin wire vs. wide-diameter labeling gaps   |      |
| **Tue** | 11/17/2026 | Shenzhen                                             | **Life Sciences & IPS Sessions**<br>• Lab automation pain points & cycle time requirements<br>• Benchtop sample container labeling feasibility |      |
| **Wed** | 11/18/2026 | Shenzhen                                             | **Life Sciences, Engraving & Print/Verify**<br>• Laser vs. THT marking evaluation<br>• Automated verification and LIMS integration             |      |
| **Thu** | 11/19/2026 | Shenzhen                                             | **OEM & Development Partners**<br>• Low-cost automated wrapper architecture<br>• Hardware manufacturing & private-label terms                  |      |
| **Fri** | 11/20/2026 | Shenzhen $\rightarrow$ Penang (arrival before Noon)  | Transit to Penang (arrive before 10:00 AM); customer site visits                                                                               |      |
| **Sat** | 11/21/2026 | Penang                                               | Weekend: Open to customer visits if working day                                                                                                |      |
| **Sun** | 11/22/2026 | Penang                                               | Weekend                                                                                                                                        |      |
| **Mon** | 11/23/2026 | Penang                                               | **Penang Factory & Customer Engagements**                                                                                                      |      |
| **Tue** | 11/24/2026 | Penang $\rightarrow$ MSN (ideal Arrival before 10pm) | Depart Penang (PEN) to Madison (MSN)                                                                                                           |      |

---

## 3. Targeted Customer Interview Guide

* **Cycle Times & Ergonomics:** *"What is your current touch time per wire or vial, and at what daily threshold does manual labeling break your workflow?"*
* **Total Cost of Ownership:** *"If a benchtop solution met your throughput needs at $20k–$25k, how would that capital cost be approved versus ongoing consumable spend?"*
* **Data Integration:** *"How many manual steps exist between your engineering schematic or LIMS database and the physical label coming out of the printer?"*
* **Print & Verify Failures:** *"When a barcode fails verification downstream, what is your cost of rework or compliance impact?"*