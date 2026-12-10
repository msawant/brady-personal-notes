# Project YETI — Active Questions & Clarifications

This document tracks all open questions, design decisions, and commercial clarifications needed for **Project YETI (Wide Diameter)**.

---

## 1. Commercial & Pipeline Questions

* [ ] **Q-COMM-01: Commercial Model & Pricing Strategy**
  * *Context:* Manufacturing purchase prices are estimated at **€21,000** for the Inline-only variant (Variant 2) and **€23,000** for the Walk-up / Print variant (Variant 1).
  * *Question:* What is the target end-customer sales price / target gross margin (e.g., standard hardware margin of 40–50% placing list price around €35K–€45K)?
* [ ] **Q-COMM-02: HARTING Site Details & Regional Rollout**
  * *Context:* HARTING UK is scheduled for first unit delivery & installation in **Week 40**. Follow-on pipeline includes UK (3 units), Mexico (up to 10 units), Singapore (4 units), and India (4 units) — up to 21 units total.
  * *Question:* What are the exact contact persons, facility voltages, pneumatic supplies, and site readiness schedules for the Mexico, Singapore, and India facilities?
* [ ] **Q-COMM-03: Procurement Admin & Partner Order Target**
  * *Context:* Internal admin is planned to be finalized before end of September to place the manufacturing order with Barth Maschinen- und Anlagenbau GmbH.
  * *Question:* Are all internal Capex/vendor approvals, contracts, and payment milestones with Barth aligned for end-of-September sign-off to ensure the Week 40 UK delivery?

---

## 2. Product Management & Strategy Questions

* [ ] **Q-PM-01: Two-Variant Portfolio Positioning**
  * *Context:* Variant 1 (Walk-up + Auto, 15–32 mm, €23K purchase price) vs. Variant 2 (Inline Auto-only, 15–40 mm, €21K purchase price).
  * *Question:* Will both variants be marketed globally as standard catalog configurations, or will Variant 2 be the default automated flagship with Variant 1 positioned as a specialized high-mix option?
* [ ] **Q-PM-02: Minimum Diameter Hard Boundary**
  * *Context:* MRD originally listed 10 mm as preferred; engineering feedback recommended locking the lower bound at 15 mm to avoid overlapping and cannibalizing the Wraptor A6500 (3–16 mm).
  * *Question:* Confirm whether 15 mm is officially locked across all user documentation, data sheets, and firmware parameters.
* [ ] **Q-PM-03: International Compliance Beyond CE**
  * *Context:* The initial engineering spec targets CE compliance for 38+ European countries. HARTING has immediate demand in Mexico, Singapore, and India.
  * *Question:* What are the required compliance marks and timeline for North America (UL/cUL / OSHA for Mexico/US), Singapore, and India?

---

## 3. Engineering, Hardware & Tooling Questions

* [ ] **Q-ENG-01: Spring Force Variation across 15 mm – 40 mm (Variant 2)**
  * *Context:* Due to varying spring travel over the 15–40 mm range, label wrap pressure changes.
  * *Question:* Will Barth incorporate an adjustable spring preload, constant-force spring, or diameter range changeover kits to guarantee uniform wrap tension across all cable diameters?
* [ ] **Q-ENG-02: Mode Switching Feasibility on Variant 1**
  * *Context:* Target requirement is switching between manual front-feed and automatic side-feed without machine modification (at most installing/removing a safety cover).
  * *Question:* Has Barth confirmed technical feasibility and CE light barrier compliance for this tool-less changeover?
* [ ] **Q-ENG-03: Close-to-Connector Wrapping (<10 mm)**
  * *Context:* Customers require labeling within ~10 mm of pre-assembled connectors.
  * *Question:* Will custom soft-jaw clamping kits be released as standard catalog accessories or build-to-order specials?

---

## 4. Consumables & Material Qualification Questions

* [ ] **Q-MAT-01: B-472 vs. B-437 High-Temperature / Fire-Retardant Qualification**
  * *Context:* Material B-472 exhibited adhesive bleeding during 60°C aging tests. B-437 (Tedlar) was proposed as an alternative.
  * *Question:* Has material science finalized the testing of B-437 on the YETI prototypes, and is B-472 officially deprecated for this platform?
* [ ] **Q-MAT-02: Media Centering Spacers on 4-Inch A8500-34L Spindle**
  * *Context:* Media width is max 65 mm (carrier ~70 mm) running on a 4-inch (101.6 mm) printhead.
  * *Question:* Are dedicated core spacers finalized for both label and ribbon supply spindles to eliminate media walk?
* [ ] **Q-MAT-03: Partial Wrapping Software Safeguard**
  * *Context:* Partial wraps (labels that do not overlap by 5–8 mm) carry a risk of flagging and are excluded from standard warranty without Brady sign-off.
  * *Question:* Should Brady Workstation / printer firmware enforce a minimum label length warning based on entered cable diameter ($\ge \pi \times D + 5\text{ mm}$)?

---

## 5. Firmware, Software & RFID Integration Questions

* [ ] **Q-FW-01: Defective RFID Tag Handling**
  * *Context:* Smart RFID labels (HF/UHF/NFC) will be encoded in-line.
  * *Question:* If an RFID tag fails read/write verification during peel-off, does the unit halt and prompt the operator, print a VOID watermark, or reject the label?
* [ ] **Q-FW-02: Brady Workstation (BWS) & Third-Party Line Software**
  * *Context:* Units will operate standalone and in automated lines (Komax, Schleuniger).
  * *Question:* What Brady Workstation suite apps or direct line PLC communication protocols (e.g. REST API, OPC UA, digital I/O) are required for HARTING's initial Week 40 deployment?
