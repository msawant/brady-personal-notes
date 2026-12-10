# Project YETI — Market & Product Requirements (MRD / PRD) Analysis

**Source Document:** *Systems Market Requirements Document (MRD) and Product Requirements Document (PRD) — Project Yeti (Rev 2.0)*  
**Document Template:** FORM-11234 Rev 1.0  
**Authors / Product Management:** Tom Bieseman, Eric Merz, Brien Christopherson, Gene Vena  
**Engineering Reviewer / Annotations:** Michael Krug (Brady GmbH)  
**Original Excel Spreadsheet:** [MRD-PRD-YETI.xlsx](file:///g:/My%20Drive/personal_notes/Project_Yeti/resources/MRD-PRD-YETI.xlsx)

---

## 1. Product Positioning & Commercial Targets

* **Product Family:** Automated Wire & Cable Print-and-Apply Systems.
* **Portfolio Fit:** Positions directly above the **Wraptor A6500** ($3\text{ mm} - 16\text{ mm}$).
* **Branding & Industrial Design:** Must align with Brady Automated Solutions industrial design language (Brady blue/grey aesthetic, durable sheet metal and injection-molded/formed covers, visible branding).
* **Duty Cycle & Life Expectancy:**
  * **Design Life:** 5 years at an average throughput of **100,000 labels/year** (500,000 labels total).
  * **Factory Service Interval:** Minimum **100,000 print-and-apply cycles** between factory service overhauls (excluding routine consumable wear items like printheads and drive rollers).

---

## 2. Detailed Requirements & Engineering Feedback Analysis

```mermaid
flowchart LR
    MRD[Market Requirements - MRD] --> PRD[Product Requirements - PRD]
    PRD --> EngReview[Engineering Feedback - Michael Krug]
    
    EngReview --> Diameters["Diameter Bounds: 15mm - 40mm (Avoid A6500 overlap)"]
    EngReview --> RFID["RFID Module: A8500 UHF/HF/NFC with Nordic ID"]
    EngReview --> Inline["Inline Integration: Side loading for Schleuniger/Komax"]
    EngReview --> Service["Serviceability: <=30 min Head/Board swaps"]
```

### 2.1 Mechanical & Wrapping Performance

| Item | Requirement Description | MRD / PRD Baseline | Engineering Commentary (Michael Krug) |
| :---: | :--- | :--- | :--- |
| **4.0** | **Minimum Diameter** | Preferred: $10\text{ mm}$ | **Hard boundary at $15\text{ mm}$:** Must not overlap or cannibalize the Wraptor A6500 ($3 - 16\text{ mm}$). |
| **5.0** | **Maximum Diameter** | Required: $35\text{ mm}$; Target: $40\text{ mm}$ ($1.57"$) | Approved for Variant 2 ($15 - 40\text{ mm}$ / $1.5" = 38.1\text{ mm}$). |
| **6.0** | **Wrap Quality** | Zero wrap defects: no spiraling, lifting, wrinkling, or bubbling. Equal to or better than A6500. | Benchmark tests must use calibrated ground round steel bars (ideal cylinder) to isolate machine repeatability from cable surface irregularities. |
| **12.0** | **Tight-Space / Inline Loading** | Side / fold-down access doors to allow ribbon/material replenishment in cramped inline cells. | Side loading designed specifically to clear Schleuniger and Komax wire processing line constraints. |
| **22.0** | **Inline Wire Guide Mounts** | Mechanical mounting accommodations for wire support brackets. | Integrated into frame structure; mounting dimensions to be documented in user manual. |

### 2.2 Electrical, Controls & Connectivity

| Item | Requirement Description | MRD / PRD Baseline | Engineering Commentary (Michael Krug) |
| :---: | :--- | :--- | :--- |
| **7.0** | **Warning / Error Indication** | 24VDC electrical interface for industrial stack light. | Standalone mode uses direct warning tower; Inline mode transmits error states over line controller PLC I/O. |
| **8.0** | **Internal Storage** | 32 GB Internal memory (SD card). | A8500 architecture streams print data dynamically or executes stored JSCRIPT formats; job caching differs from Wraptor A6500. |
| **9.0** | **RFID Smart Encoding** | Seamlessly encode HF, UHF, and NFC smart labels in one step. | Utilizes A8500 RFID module; multi-antenna/single-chip validation required with Nordic ID. |
| **10.0**| **Smart-Cell Verification** | Read smart-cell chip on ribbon and label cores to verify correct media pairing and block counterfeit rolls. | Integrated into A8500 print engine firmware; flags mismatch on HMI / printer LCD. |
| **11.0**| **One-Step Print, Encode & Apply** | Single trigger command executes print, encode, feed, and wrap. | Supported via JSCRIPT commands; voiding mechanism for failed RFID tags needs definition for peel-off mode. |

### 2.3 Environmental, Safety & Regulatory Compliance

* **Operating Environment:** $+10^\circ\text{C}$ to $+41^\circ\text{C}$ ($50^\circ\text{F} - 105^\circ\text{F}$), $20\% - 80\%$ RH non-condensing.
* **Storage / Transport:** $-18^\circ\text{C}$ to $+60^\circ\text{C}$ ($0^\circ\text{F} - 140^\circ\text{F}$), $10\% - 95\%$ RH non-condensing.
* **Directives & Standards:**
  * **CE Compliance:** Full declaration across EMEA (38+ countries).
  * **RoHS / REACH:** EU Directives 2011/65/EU and 2015/863.
  * **Machinery Directive:** 2006/42/EC risk assessment required for open-bearing automatic units.

### 2.4 Serviceability & Maintainability Benchmarks

* **Single-Person Installation:** Machine delivery and setup possible by one field technician.
* **Printhead Replacement:** $\le 30\text{ minutes}$ total downtime.
* **Main Control Board Replacement:** $\le 30\text{ minutes}$ total downtime.
* **Routine Inspection & Cleaning:** $\le 15\text{ minutes}$ per maintenance cycle.
* **Field Kit:** Comprehensive spare parts catalog, illustrated field service manual, and training modules.

### 2.5 Packaging & Deliverables

* **Packaging Concept:** Re-usable heavy-duty palletized shipping crate with base cardboard tray, custom molded bottom/top foam inserts, outer shroud, and pallet strapping.
* **In-the-Box Deliverables:**
  * YETI Machine
  * USB flash drive containing Windows drivers, user manual (multilingual), software tools, and CAD mounting templates
  * Industrial USB cable
  * Power cord
  * Thermal transfer printer cleaning kit
