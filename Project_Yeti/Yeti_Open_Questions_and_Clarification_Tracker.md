# Project YETI — Open Questions & Clarification Tracker

This document catalogs open engineering, product management, commercial, and technical questions identified during the analysis of the **MRD-PRD** spreadsheet and the **Barth / Brady Engineering Requirements Specification v2.0**.

---

## 1. Product Strategy & Commercial Positioning

| ID | Topic / Requirement | Context / Background | Key Questions / Clarifications Needed | Status |
| :---: | :--- | :--- | :--- | :---: |
| **Q-PM-01** | **Two-Variant Strategy vs. Unified Product** | Variant 1 (Manual + Auto, 15–32mm) uses a custom V-disc and safety light curtains (higher cost). Variant 2 (Auto-Only, 15–40mm) uses standard ball bearings (lower cost). | **Is the long-term commercial intent to launch BOTH variants concurrently, or will Variant 2 serve as the primary automated flagship with Variant 1 strictly for niche benchtop accounts?** | Open |
| **Q-PM-02** | **Minimum Cable Diameter Boundary** | The original MRD proposed wrapping down to 10 mm. Engineering feedback set a hard lower bound at 15 mm to protect Wraptor A6500 sales (3–16 mm). | **Should we officially lock the lower bound at 15 mm across all marketing collaterals and firmware interlocks?** | Clarified (Locked to 15mm) |
| **Q-PM-03** | **Regional Launch Scope & Power Standards** | MRD specifies CE compliance for 38+ European countries. | **What are the target launch phases for North America (UL/cUL compliance, 120V 60Hz) and APAC (China RoHS, CCC, etc.)?** | Open |

---

## 2. Engineering & Hardware Design

| ID | Topic / Requirement | Context / Background | Key Questions / Clarifications Needed | Status |
| :---: | :--- | :--- | :--- | :---: |
| **Q-ENG-01** | **Spring Pressure Variation across 15–40 mm (Variant 2)** | Large diameter cables cause greater spring compression, potentially applying excessive pressure or uneven wrapping tension. | **What is Barth's prototype test plan to evaluate constant-force springs vs. adjustable pre-load mechanisms vs. diameter changeover tooling?** | Open (Barth Action) |
| **Q-ENG-02** | **Mode Switching on Variant 1** | The spec desires switching between front manual feed and side automatic feed without machine modification (other than removing a safety cover). | **Can this be achieved without violating safety interlocks or requiring recalibration of light curtains?** | Open (Barth Feasibility) |
| **Q-ENG-03** | **Wrapping Close to Connectors (<10 mm)** | Customers frequently demand labeling pre-terminated harness assemblies within 10 mm of bulky connectors. | **Will soft-jaw connector clamping kits be offered as standard accessories or customer-engineered specials?** | Open |
| **Q-ENG-04** | **Height Adjustment for Standing Workstations** | Deferred in v2.0 draft for prototype phase. | **Will the series production subframe include motorized or gas-assist height adjustment for ergonomics?** | Deferred |

---

## 3. Consumables & Material Qualification

| ID | Topic / Requirement | Context / Background | Key Questions / Clarifications Needed | Status |
| :---: | :--- | :--- | :--- | :---: |
| **Q-MAT-01** | **B-472 Adhesive Bleeding at 60°C** | B-472 showed adhesive ooze/bleeding during 60°C aging tests. B-437 (Tedlar) was proposed as an alternative. | **Has material science formally qualified B-437 to replace B-472 for aerospace/military fire-retardant applications on YETI?** | In Testing |
| **Q-MAT-02** | **Liner Width & Spacer Standardization** | Maximum label width is 65 mm on a ~70 mm carrier liner, guided on a 4-inch (101.6 mm) A8500 print engine. | **Are standardized core spacer rings finalized for the ribbon and label supply spindles to prevent lateral media walk?** | Open |
| **Q-MAT-03** | **Partial Wrapping Policy** | Partial wraps (non-overlapping) on large hoses/pipes have high risk of edge flagging. | **Should firmware / software display a warning if the operator enters a label length less than $(\pi \times D + 5\text{ mm})$?** | Open |

---

## 4. Firmware, Software & RFID Integration

| ID | Topic / Requirement | Context / Background | Key Questions / Clarifications Needed | Status |
| :---: | :--- | :--- | :--- | :---: |
| **Q-FW-01** | **RFID Encoding & Bad-Tag Handling** | If an RFID tag fails read/write verification during peel-and-apply, how is the defective label handled? | **In peel-off mode, can the vacuum plate discard a bad tag, or does it apply a VOID overprint / stop the machine?** | Open |
| **Q-FW-02** | **Software Suite & Driver Integration** | The machine needs tight integration with Brady Workstation (BWS) and third-party automated line software. | **Is custom BWS app support (e.g. Wire Marking Suite / Custom Designer integration) planned for YETI recipe presets?** | Open |
| **Q-FW-03** | **Internal Storage vs. Dynamic Streaming** | MRD requested 32 GB internal storage. A8500 processes dynamic print streams or SD-stored JSCRIPT formats. | **Is on-device job storage required for offline standalone operation, or will jobs always be initiated from PC / PLC?** | Open |
