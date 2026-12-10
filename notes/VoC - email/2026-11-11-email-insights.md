# Voice of Customer (VoC), Bottleneck & Strategic Product Insights Report

- **Date Generated:** November 11, 2026
- **Coverage Window:** Last 24 Hours (`2026-11-10 09:00 CST` to `2026-11-11 09:00 CST` / `15:00 UTC`), supplemented by active multi-day thread context and linked Google Workspace artifacts
- **Sources Analyzed:** 64+ Read & Unread Email Threads, 6 Gemini Meeting Notes/Transcripts, 8 Inspected Google Docs, Slides, and Sheets, and Active Azure DevOps PBIs

---

## 1. Executive Summary (Top Takeaways)

1. **Automation Supply Chain & Penang Capacity Crisis Threatening FY27 Revenue ($1.2M Push):**
   Penang manufacturing slashed planned production capacity for February and March 2027 from **130 units/month down to 60 units/month** to accommodate regional vacation schedules ([Email: Automation Supply Chain update](https://mail.google.com/mail/u/0/#all/1a1ca947f4a94451)). This capacity cut pushes **`$1.2M` in hardware revenue out of FY27 Q3 and into Q4**, severely compounding the existing order backlog across the Americas (which represents 70% of total demand). In parallel, clutch supplier **Dynatect** faces a hard capacity ceiling of **800 (±200) clutches/month** with 13-week outside coating lead times, constraining critical shafts (`Y362235`, `Y362230`) and demanding 6–12 month blanket POs plus an inventory liability MSA ([Email: Fwd: Notes: Dynatect Mfg./ Brady touchpoint](https://mail.google.com/mail/u/0/#all/1a1c5e645320c377)). Furthermore, Sr. Product Manager Emily Ralph warned that this line congestion directly collides with the upcoming **Clutch platform launch in October 2027**, which requires immediate production line allocations for engineering builds and dual inventory ramp-up (`xx00` and `xx11` units) ([Email: Re: Automation Supply Chain update](https://mail.google.com/mail/u/0/#all/1a1cafa50e6e28a5)).
   
2. **Critical Customer Wire Defect & Adhesion Blocker at Aachen SV Vietnam (QN 200519132):**
   A critical customer quality claim at **Aachen SV Technology Development** in Vietnam has halted deployment and put an **11-unit Wraptor A6500-FO deal** ([SFDC Opp 006UK00000qptPWYAY](https://brady.lightning.force.com/lightning/r/Opportunity/006UK00000qptPWYAY/view)) and **custom B-417 cartridge contract** ([SFDC Opp 006UK00000rH11BYAS](https://brady.lightning.force.com/lightning/r/Opportunity/006UK00000rH11BYAS/view)) at immediate risk ([Email: Re: QN 200519132](https://mail.google.com/mail/u/0/#all/1a1c9c6777a1799d)). Delivered B-417 wrap labels for small-diameter fiber optic cables (`1.6 mm`, `2.0 mm`, `2.2 mm`, `3.0 mm`) exhibited **severe tail lifting after 24 hours at room temperature**, accompanied by faint print quality and barcode dropouts ([Doc: Wraptor B-417 Issue Notes by Gemini](https://docs.google.com/document/d/1OzgUiM7HksvuZ6efrjle_P5bZvmRanbexh1E6Gae1Uk/edit)). While a smart cell code discrepancy (`Y8838704`) was patched, engineering confirmed that standard B-417 material is inherently too stiff and thick for small-gauge cables, directly contradicting public website claims of compatibility down to `0.047"` (`1.2 mm`). Aachen SV has demanded an official **8D root-cause investigation**, while Brady QA and R&D (Terri Stange, Jenny Gaskell, Vu Nguyen) rush customer cable samples to Good Hope for testing and evaluate softer Chinese S-material alternatives ahead of an early 2027 rollout.

3. **BWS Monetization Friction vs. Strategic High-Value Growth Catalysts:**
   - **Internal Friction over BWS Tiering & Packaging:** Product Management's proposed 3-tier structure—**Design & Print Essentials (Free)**, **DPE + Maintenance Plan ($99/yr)**, and **Design & Print Pro ($319.99)**—sparked sharp internal pushback from Commercial PM Brian Gmach ([Sheet: BWS Feb Release Feature updates](https://docs.google.com/spreadsheets/d/111BLmgO40GYU-l7YFhCKVYPvma_Po_UIhJmdhDRsstc/edit), [Email: BWS Feb Release Feature updates](https://mail.google.com/mail/u/0/#all/1a1c5be694c55023)). Gmach challenged why high-priced standalone apps (e.g., GHS, Lockout) are bundled into free tiers, why template editing is permitted without Prompt-at-Print capability (*"it is useless"*), and noted that Lite lacks basic multi-symbology barcodes, questioning whether the release adds genuine customer value or simply repackages existing features.
   - **Major Commercial Catalysts Moving Forward:**
     - **Molex Turnable/Sliding Fiber Automation & Life Sciences:** Molex formally engaged Brady for an automated rotating/sliding fiber optic labeling solution (competing against Panduit Turn-Tell) with on-site visits scheduled at Molex Dongguan and Zhuhai on Nov 16–17 ([Email: Re: Turnable / Sliding Fiber Optic Label Automation](https://mail.google.com/mail/u/0/#all/1a1c651ba6f518cd)).
     - **Genus PLC / ABS Global Cryo Vial Automation:** Confirmed executive alignment meeting for Nov 20 on automated vial label application, extending Brady's high-margin cold-chain presence ([Email: Re: Brady Corporation - Vial Application](https://mail.google.com/mail/u/0/#all/1a1c621a9c266545)).
     - **EPLAN Automation Summit 2026:** EPLAN leadership (Krunoslav Kutnohorski) invited Brady to co-present automated schematic-to-label workflows at the Pinnacle Automation Community Summit in Houston ([Email: Re: Eplan Technology Summit](https://mail.google.com/mail/u/0/#all/1a1c618de96b47da)).
     - **Fujikura Wraptor Production Audit:** On-site shop-floor audit locked for Nov 23 in Ho Chi Minh City to assess operator ergonomics, cycle speeds, and feeder jams ([Email: Agenda for Fujikura Visitation in Ho Chi Minh](https://mail.google.com/mail/u/0/#all/1a1c975ca2a8da73)).

---

## 2. Triage Matrix / Prioritized Insights Table

| Signal / Bottleneck | Source Links | Impact (High/Med/Low) | Category | Root Cause | Proposed Action / Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Penang Capacity Cut (130 to 60/mo) & Dynatect Clutch Supply Bottleneck** | [Email: Automation Supply Chain update](https://mail.google.com/mail/u/0/#all/1a1ca947f4a94451); [Email: Re: Automation Supply Chain](https://mail.google.com/mail/u/0/#all/1a1cafa50e6e28a5); [Email: Fwd: Notes: Dynatect Mfg./ Brady touchpoint](https://mail.google.com/mail/u/0/#all/1a1c5e645320c377) | **High** (`$1.2M` revenue pushed from FY27 Q3 to Q4; Dynatect capped at 800/mo; Clutch launch risk) | Internal Supply Chain & Operational Bottleneck | Regional holiday schedule cut Penang capacity; 13-week clutch coating delays; line congestion threatens Oct 2027 Clutch pre-builds. | Execute 6–12 mo blanket PO & MSA with Dynatect for dedicated cell; negotiate Penang staffing/overtime during on-site visit Nov 19 (Manas Sawant / Emily Ralph / Wes Block / Yama Ng). |
| **Aachen SV Vietnam: B-417 Adhesion Tail-Lifting & Defect Claim (QN 200519132)** | [Email: Re: QN 200519132](https://mail.google.com/mail/u/0/#all/1a1c9c6777a1799d); [Doc: Wraptor B-417 Issue Notes by Gemini](https://docs.google.com/document/d/1OzgUiM7HksvuZ6efrjle_P5bZvmRanbexh1E6Gae1Uk/edit); [SFDC Opp 006UK00000qptPWYAY](https://brady.lightning.force.com/lightning/r/Opportunity/006UK00000qptPWYAY/view) | **High** (11x Wraptor A6500-FO units + custom B-417 cartridges at risk; 8D report demanded) | Customer Quality & Material Specification Blocker | B-417 material too thick/stiff for small cables (1.6–2.2 mm); inaccurate website spec claims down to 0.047". | Expedite customer cable samples to Good Hope; publish 8D report; qualify softer Chinese S-material alternative for small diameters (Vu Nguyen / Terri Stange / Jenny Gaskell / Emily Ralph). |
| **BWS Feb Packaging & Freemium Tiering Commercial Alignment** | [Sheet: BWS Feb Release Feature updates](https://docs.google.com/spreadsheets/d/111BLmgO40GYU-l7YFhCKVYPvma_Po_UIhJmdhDRsstc/edit); [Email: BWS Feb Release Feature updates](https://mail.google.com/mail/u/0/#all/1a1c5be694c55023) | **High** (Impacts desktop monetization, customer migration, and sales enablement) | Business Model & Commercial Strategy | Commercial pushback regarding feature gating, absence of Prompt-at-Print in Lite, and pricing parity across standalone suites. | Schedule alignment workshop between Software PM and Commercial Sales to resolve feature gating matrix and sales enablement narrative (Manas Sawant / Brian Gmach / Brad Buchholtz). |
| **Molex Rotating/Sliding Fiber Optic Label Automation Opportunity** | [Email: Re: Turnable / Sliding Fiber Optic Label Automation](https://mail.google.com/mail/u/0/#all/1a1c651ba6f518cd); [Email: Fwd: Turnable / Sliding Fiber Optic Label Automation](https://mail.google.com/mail/u/0/#all/1a1c63784e42401f) | **High** (High-volume enterprise datacom automation; direct defense against Panduit Turn-Tell) | Voice of Customer & High-Impact Opportunity | Customer needs automated applicator for sliding/rotating fiber optic labels; evaluating competitor and custom Mexico solutions. | Execute NDA with Molex; convene technical discovery with Tonelli and Steve Mess; review life science applications during Nov 16–17 visit (Joe Ysasi / Krista Turnage / Manas Sawant). |
| **APAC Hardware Deployment Delays: Rio Tinto, Western Power, and Austal** | [Slides: Systems & Software Monthly - Nov 2026](https://docs.google.com/presentation/d/1WwxUmK8dti1qQJaZ2zDQv2bbs3idtay4NZ6i88GrqBw/edit#slide=id.p28) | **Medium-High** (20+ i7500s, 150+ M710s, 30+ i3300s delayed to Jan/Feb 2027) | Commercial Delivery & Software Dependency | Customer deployments stalled pending next BWS software release and battery/hardware supply readiness. | Accelerate BWS release candidate testing; coordinate battery and printer staging with SEA regional commercial teams (Wei Zhong Low / Manas Sawant / Regional Sales). |
| **i7500 High-Speed Durasleeve "Out of Ribbon" Errors & Ribbon Core Variance** | [Slides: Systems & Software Monthly - Nov 2026](https://docs.google.com/presentation/d/1WwxUmK8dti1qQJaZ2zDQv2bbs3idtay4NZ6i88GrqBw/edit#slide=id.p29) | **Medium-High** (Affecting core high-volume Durasleeve industrial customers) | Technical / Firmware & Consumable Failure | High print speeds trigger false out-of-ribbon sensor faults; ribbon core physical dimensions out of spec. | Issue firmware update to adjust sensor polling at maximum speed; audit ribbon manufacturing dimensional tolerances (Firmware Engineering / Consumables QA). |
| **BWS & Data Automation Bug Backlog (Black Custom Labels & Unprintable Offsets)** | [Doc: Weekly Salesforce Review - BWS Notes by Gemini](https://docs.google.com/document/d/1g2LI5oXz3Ta9U97XKXSFuz2lAwNO_OSeUl_B0HxTlBo/edit); [Doc: BWS Backlog Refinement Notes by Gemini](https://docs.google.com/document/d/19HuRhFdhS1ao2l1PlQSEv6ypKWWZoUVH1r-RccgZJqk/edit) | **Medium** (Customer friction in DA automated printing; M511 visual clipping) | Product Quality & Usability Defect | DA template renders black background on custom parts; M511 has unprintable margin differences between standalone & BWS. | Ship 0.5-point DA cut-off patch; implement Cloud Notification Center update for OCR; stabilize trunk build for regression (Svetlana Barilova / Manas Sawant / Jeff). |
| **WinLase 7 Soft Launch Gaps & Cambria Font Fill Defect** | [Doc: WinLase 7 Software Training Notes by Gemini](https://docs.google.com/document/d/1FBT5r10JCV1z9WTAv8Nq523nzmOFrIi6rL_ZCk78nZo/edit); [Email: WinLase 7 Training Session Recording](https://mail.google.com/mail/u/0/#all/1a1c65269750ab30) | **Medium** (Soft launch restricted to Light Rider ID customers; legacy migration delayed) | Product Usability & Release Readiness | Cambria font fails fill/hatch rendering during laser marking; software strictly requires physical hard lock dongle. | Jason Fitch to patch Cambria font fill algorithm; plan WinLase 7.3 for Feb 2027 and develop legacy customer migration tools for FY-end (Elaine Wang / Jason Fitch). |

---

## 3. Detailed Findings

### 3A. Voice of the Customer (VoC) & Field Quality Feedback

1. **Aachen SV Technology Development (Vietnam) — Wraptor A6500-FO & B-417 Adhesion Defect (QN 200519132)**
   - *Source Context:* [Email: Re: QN 200519132](https://mail.google.com/mail/u/0/#all/1a1c9c6777a1799d); [Doc: Wraptor B-417 Issue Notes by Gemini](https://docs.google.com/document/d/1OzgUiM7HksvuZ6efrjle_P5bZvmRanbexh1E6Gae1Uk/edit) (Participants: Vu Nguyen / Anthony, Terri Stange, Jenny Gaskell, Chee Hoe Kheoh, Emily Ralph, Manas Sawant).
   - *Revenue at Risk:* **11 units of Wraptor A6500-FO** ([SFDC Opp 006UK00000qptPWYAY](https://brady.lightning.force.com/lightning/r/Opportunity/006UK00000qptPWYAY/view)) plus ongoing customized **B-417 label cartridge** orders ([SFDC Opp 006UK00000rH11BYAS](https://brady.lightning.force.com/lightning/r/Opportunity/006UK00000rH11BYAS/view)).
   - *Customer Failure Mode:* Aachen SV placed a production PO for 4 rows of B-417 self-laminating labels for wire harnesses and fiber cables ranging from `1.6 mm` to `2.2 mm` (and up to `3.0 mm`). Delivered labels demonstrated **faint print quality, missing barcode scan lines, and severe tail adhesion lifting after just 24 hours at room temperature**.
   - *Root Cause & Discrepancies:*
     - A smart cell programming error (`Y8838704`) was initially detected and corrected, but physical adhesion failures persisted.
     - Testing by the Singapore R&D team and product management confirmed that **B-417 material is inherently too thick and stiff to conform to cables under 2.2 mm diameter**, causing elastic recoil and tail peel.
     - **Specification Gap:** Brady’s official website and technical collaterals inaccurately advertise B-417 compatibility down to `0.047"` (`1.2 mm`), setting unrealistic customer expectations.
   - *Customer Demands & Next Steps:* Aachen SV has formally demanded an **8D corrective/preventive action report** and an immediate replacement shipment. Anthony Vu Nguyen is collecting physical cable samples (`1.6 mm`, `2.0 mm`, `2.2 mm`, `3.0 mm`) in Vietnam to dispatch to Terri Stange and Jenny Gaskell at Good Hope QA for bench testing. Meanwhile, the team is evaluating flexible Chinese "S-material" alternatives (`S-3209`, `S-3470`) for a permanent fix targeted for early calendar year 2027.

2. **Molex — Automated Rotating / Sliding Fiber Optic Labeling & Life Sciences Collaboration**
   - *Source Context:* [Email: Re: Turnable / Sliding Fiber Optic Label Automation](https://mail.google.com/mail/u/0/#all/1a1c651ba6f518cd); [Email: Fwd: Turnable / Sliding Fiber Optic Label Automation](https://mail.google.com/mail/u/0/#all/1a1c63784e42401f) (Participants: Joe Ysasi, Krista Turnage, Jeff, Emily Ralph, Shawn Zhang, Manas Sawant).
   - *Core JTBD:* Automate the high-speed printing and application of **turnable/sliding labels** onto high-density fiber optic cable assemblies. Operators require labels that rotate 360° and slide along the fiber for clear visibility in crowded optical patch bays without snagging adjacent fibers.
   - *Competitive Pressure:* Molex is evaluating existing market alternatives (notably **Panduit Turn-Tell**) and is actively collaborating with an automation integrator in Mexico on a sliding label mechanism.
   - *Commercial Action:* Brady is executing an NDA with Molex to inspect physical samples of their existing rotating label. A technical discovery sync is being convened with engineering specialists (Tonelli, Steve Mess, Alan Suva's team). Furthermore, Manas Sawant and Joe Ysasi will conduct an on-site visit to **Molex Dongguan on Nov 16–17** to inspect Life Sciences applications and solidify the partnership ([Sheet: Manas China Itinerary](https://docs.google.com/spreadsheets/d/11daygFA6F72KWi6gRlODWJ_Dr52GsFmWwP-zCu01gMw/edit)).

3. **Genus PLC / ABS Global — Automated Vial Labeling & Cryo LN2 Traceability**
   - *Source Context:* [Email: Re: Brady Corporation - Vial Application of Labels and Materials](https://mail.google.com/mail/u/0/#all/1a1c621a9c266545); [Email: Invitation: Vial Application of Labels and Materials](https://mail.google.com/mail/u/0/#all/1a1c655a9bef8a62) (Participants: Mitchell Brien, Distribution Supervisor; Christopher Bertrand, Sr. Territory Manager; Steve Sampson; Manas Sawant).
   - *Status & Alignment:* Following earlier VoC feedback where Genus reported manual cane-tab printing took 45–60 minutes per 20 units and requested liquid nitrogen-surviving RFID solutions, Mitchell Brien formally confirmed an executive/technical working session for **Friday, November 20, 2026, at 10:00 AM CST**.
   - *Strategic Scope:* The session focuses on automated vial application of specialized cryogenic materials, advancing Brady's **i7100 Vial Applicator** roadmap and addressing high-throughput bovine genetics sample preservation.

4. **Fujikura (Vietnam) — Shop-Floor Wraptor Ergonomics & Reliability Audit**
   - *Source Context:* [Email: Agenda for Fujikura Visitation in Ho Chi Minh. 23rd November 2026](https://mail.google.com/mail/u/0/#all/1a1c975ca2a8da73) (Participants: Wei Zhong Low, Anthony Vu Nguyen, Manas Sawant).
   - *Audit Objective:* Scheduled on-site manufacturing audit on **November 23, 2026**, at Fujikura's Ho Chi Minh City plant.
   - *Investigation Focus:* Directly observe Wraptor machines under high-volume production; analyze cycle speeds, operator ergonomics, touch-screen responsiveness, cleaning intervals, and root causes of feeding jams to guide Wraptor next-generation hardware enhancements.

5. **EPLAN LLC — Strategic Industry Summit & Schematic-to-Label Keynote**
   - *Source Context:* [Email: Re: Eplan Technology Summit](https://mail.google.com/mail/u/0/#all/1a1c618de96b47da); [Email: Eplan Technology Summit](https://mail.google.com/mail/u/0/#all/1a1c614662472f92) (Participants: Krunoslav Kutnohorski, Head of Value Chain at EPLAN LLC; Daniel Pfaller; Manas Sawant).
   - *Event:* **Pinnacle Automation Community 2026** hosted by EPLAN and Rittal in Houston, TX.
   - *Opportunity:* EPLAN invited Brady to participate and present during the morning general sessions (Thursday or Friday). Brady will showcase automated AI schematic wire label extraction and auto-pairing, embedding Brady Workstation workflows directly into EPLAN customer control panel environments.

6. **Key Account Hardware Upgrades Delayed in SE Asia & Australia**
   - *Source Context:* [Slides: Systems & Software Monthly - Nov 2026 (Slide 28)](https://docs.google.com/presentation/d/1WwxUmK8dti1qQJaZ2zDQv2bbs3idtay4NZ6i88GrqBw/edit#slide=id.p28).
   - **Rio Tinto:** 20+ unit replacement of legacy i7100s with **i7500** printers and adoption of new **i4311** mobile units are completely stalled, pending the upcoming BWS software release.
   - **Western Power:** Rollout of **150+ M710 units**, 30+ i3300 units, and 100+ M710 replacement batteries has been delayed to January/February 2027 due to supply readiness.

---

### 3B. Product, Engineering & Usability Bottlenecks

1. **Penang Production Capacity Slump & Dynatect Clutch Supply Chain Bottleneck**
   - *Source Context:* [Email: Automation Supply Chain update](https://mail.google.com/mail/u/0/#all/1a1ca947f4a94451); [Email: Re: Automation Supply Chain update](https://mail.google.com/mail/u/0/#all/1a1cafa50e6e28a5); [Email: Fwd: Notes: Dynatect Mfg./ Brady touchpoint](https://mail.google.com/mail/u/0/#all/1a1c5e645320c377); [Email: Re: Wraptor allocation request](https://mail.google.com/mail/u/0/#all/1a1caf42fc4bbde9).
   - *Operational Metrics & Revenue Impact:*
     - Penang assembly plant lowered planned production throughput for **February and March 2027 from 130 down to 60 units/month** to accommodate holiday schedules.
     - With the Americas driving 70% of total demand, this reduction delays **`$1.2M` in hardware revenue out of Q3 FY27 into Q4 FY27**.
     - Penang plans to build **43 Wraptor subassemblies in December** while awaiting motor deliveries from vendor **Ametek** ([Email: Re: Wraptor allocation request](https://mail.google.com/mail/u/0/#all/1a1c9cbbe37dc405)).
   - *Component Shortages at Dynatect:*
     - Clutch production capacity is capped at **800 (±200) clutches/month**.
     - Critical raw materials suffer lead times up to **13 weeks** due to outsourced coating bottlenecks.
     - Immediate shortages: **long and short shaft extensions** (constraining parts `Y362235` and `Y362230`), sole-sourced friction pads, and collars (4k units received last week).
     - Dynatect has requested a **6- or 12-month blanket purchase order** with monthly scheduled releases and a signed short-form **Master Services Agreement (MSA)** to underwrite inventory liability in exchange for dedicating an exclusive manufacturing cell.
   - *Collision with Clutch Platform Launch:*
     - Sr. Product Manager Emily Ralph emphasized that if the **Clutch platform launches in October 2027**, manufacturing requires dedicated line time in mid-2027 for engineering builds and dual safety inventory (both final `xx00` series and new `xx11` series). The current line congestion threatens the entire Clutch launch timeline.

2. **BWS Freemium / Tiering Restructuring & Internal Commercial Alignment Pushback**
   - *Source Context:* [Sheet: BWS Feb Release Feature updates](https://docs.google.com/spreadsheets/d/111BLmgO40GYU-l7YFhCKVYPvma_Po_UIhJmdhDRsstc/edit); [Email: BWS Feb Release Feature updates](https://mail.google.com/mail/u/0/#all/1a1c5be694c55023).
   - *Proposed Packaging Structure:*
     - **Design & Print Essentials (DPE):** Free bundled version. Includes basic layout tools, text/linear barcodes (Code 39, Code 128), and select specialized apps (Terminal Block, Patch Panel, Flip Flop, Custom Designer Lite).
     - **DPE + Maintenance Plan:** `$99/year` subscription providing continuous feature updates, security patches, and non-critical bug fixes.
     - **Design & Print Pro (PWID / VWS):** `$319.99` perpetual license. Unlocks 2D barcodes (DataMatrix, QR, Aztec, PDF417), advanced template prompting at print time, non-Brady printer drivers, 10,000 labels/file (vs. 200 in Lite), and upcoming OCR image extraction.
     - **Standalone Specialty Suites:** GHS Labels (`$657.99`), Lockout Writer (`$1,291.00`), Data Automation (`$1,379.00`).
   - *Commercial Friction (Brian Gmach Feedback):*
     - *Cannibalization Risk:* Questioned why the free tier would include high-priced apps that Brady currently sells standalone, while restricting apps that are bundled free with Pro.
     - *Template Usability:* Noted that allowing template creation/editing in Lite while disabling **Prompt at Print Time** renders templates practically useless for production line operators (*"If you are going to allow template creation and editing, but not allow Prompting at Print time it is useless"*).
     - *Symbology Gaps:* Highlighted that restricting Lite to Code 39 and Code 128 is overly restrictive for modern datacom/industrial users who expect standard symbologies.
     - *Value Proposition:* Challenged whether the Feb release delivers sufficient new customer-facing functionality versus merely rearranging paywalls.

3. **Software & Driver Quality Triage (Weekly Salesforce Review & Sprint Backlog)**
   - *Source Context:* [Doc: Weekly Salesforce Review - BWS Notes by Gemini](https://docs.google.com/document/d/1g2LI5oXz3Ta9U97XKXSFuz2lAwNO_OSeUl_B0HxTlBo/edit); [Doc: BWS Backlog Refinement Notes by Gemini](https://docs.google.com/document/d/19HuRhFdhS1ao2l1PlQSEv6ypKWWZoUVH1r-RccgZJqk/edit).
   - *Active Defects & Bug Fixes:*
     - **Data Automation (DA) Black Background Bug:** Svetlana Barilova logged a severe defect where printing custom labels through DA templates results in solid black label output.
     - **M511 Visual Clipping:** Unprintable margin/offset discrepancies between the standalone mobile editor and BWS cause truncated print output on M511 jobs.
     - **QR Sequence Preview Errors:** Support logged preview calculation bugs during sequential QR code generation.
     - **DA Label Cut-Off:** Manas Sawant scoped a 0.5-point fix to resolve automated label clipping.
     - **Slow BWS Startup:** Marked as "Resolution Planned" for the upcoming release candidate.
     - **Flash Printer Driver:** Katie Himes following up with the driver team on lingering driver spooling crashes.
   - *Release Scope Adjustments:*
     - The **M310J** is the sole printer launching in the immediate cycle (delayed to January).
     - The **M811J** printer support is deferred to February 2027.
     - Development on the **C430** printer is paused, with branches hidden from the main trunk to protect regression stability.
     - Katie Himes deferred the migration of Data Automation from **32-bit to 64-bit service architecture** to the February release.
     - Help documentation translations (CHM format) are targeted for November 23 via Argos.

4. **i7500 High-Speed Durasleeve "Out of Ribbon" Faults & Consumable Core Defects**
   - *Source Context:* [Slides: Systems & Software Monthly - Nov 2026 (Slide 29)](https://docs.google.com/presentation/d/1WwxUmK8dti1qQJaZ2zDQv2bbs3idtay4NZ6i88GrqBw/edit#slide=id.p29).
   - *Field Issue:* High-throughput wire-marking customers utilizing the flagship **i7500** for **Durasleeve (B-390)** markers are reporting persistent, false **"Out of Ribbon" errors** when operating at high print speeds.
   - *Root Cause:* Caused by an out-of-spec ribbon core manufacturing variance combined with overly sensitive firmware optical sensor thresholds. Field teams have had to resort to interim non-i7500 printer replacements.

5. **WinLase 7 Soft Launch & Font Fill Bug**
   - *Source Context:* [Doc: WinLase 7 Software Training Notes by Gemini](https://docs.google.com/document/d/1FBT5r10JCV1z9WTAv8Nq523nzmOFrIi6rL_ZCk78nZo/edit); [Email: WinLase 7 Training Session Recording](https://mail.google.com/mail/u/0/#all/1a1c65269750ab30).
   - *Release Status:* WinLase 7.2 soft-launched with Windows 11 support and a ribbon UI, but access is currently restricted to **Light Rider ID** customers. WinLase 7.3 is targeted for February 2027, with legacy migration tools slated for FY27 year-end.
   - *Defects & Friction:* Demonstration revealed a defect where **Cambria font fill/hatch routines fail during laser marking** (assigned to Jason Fitch). In addition, customers continue to encounter friction due to the mandatory physical USB hard-lock dongle required to edit job files.

---

### 3C. Cross-Functional Operations, NPIs & Talent Pipeline

1. **Executive Asia VoC & SIOP Operations Tour (Nov 15 – Nov 24, 2026)**
   - *Source Context:* [Sheet: Manas China Itinerary](https://docs.google.com/spreadsheets/d/11daygFA6F72KWi6gRlODWJ_Dr52GsFmWwP-zCu01gMw/edit); [Email: Finalized Itinerary](https://mail.google.com/mail/u/0/#all/1a1ca2e8232c3ece); [Email: Flights from Ho Chi Minh](https://mail.google.com/mail/u/0/#all/1a1caca3e4aa37f8).
   - *Logistics & Key Milestones:*
     - **Nov 15–17 (Hong Kong & Shenzhen):** Arrive HKG; travel to Shenzhen. Conduct on-site customer discovery with **Amphenol** and **Molex** (focusing on wire harness and Life Sciences automation); tour Shenzhen manufacturing facility with Shawn Zhang and Joe Ysasi.
     - **Nov 18–20 (Penang, Malaysia):** Arrive Penang (Junyao Airlines HO1306). Tour Penang factory; meet with Yama Ng and operations leadership to address the **130-to-60 unit capacity drop** and secure build allocations for the 43 December Wraptor assemblies; conduct local customer visits with Wei Zhong Low.
     - **Nov 21–24 (Ho Chi Minh City & Hanoi, Vietnam):** Fly to Vietnam. Conduct on-site manufacturing audit at **Fujikura** (Nov 23) to evaluate Wraptor cycle speeds and operator ergonomics; meet local automation/ODM development partners; gather GHS/VWS user feedback before departing SGN to MSN on Nov 24.

2. **AI Schematic-to-Label (Schemex) Sprint Progress & Architecture**
   - *Source Context:* [Doc: Strategy and Planning for Sprint Deliverables Notes by Gemini](https://docs.google.com/document/d/1CvVLM6D5599KweT2DJ4TMajK_OZrS3sxCyTbDuALaDI/edit); [Email: Sending repo.](https://mail.google.com/mail/u/0/#all/1a1c746e1127a7db); [Azure DevOps PBI 421237](https://dev.azure.com/BradyCorp1/Product%20Management).
   - *Development Status:* The core codebase has been established at [https://github.com/msawant/schemex](https://github.com/msawant/schemex) and transferred to Kamith. Kamith has completed **~30% of the AI violation and class digitization logic**.
   - *Current Sprint Focus:* Setting up wire pairing repository structures, provisioning Azure cloud hosting environments, and refining UX/UI workflows for contractor beta testing.
   - *Cloud Notification Center Integration:* Cloud-driven Notification Center updates ([Azure DevOps PBI 421237](https://mail.google.com/mail/u/0/#all/1a1c5f45585a5aac)) will feature the new OCR Schematic-to-Label capability dynamically without requiring client-side code deployments.

3. **New Product Introductions (NPI) & Operational Obsolescence (ACO)**
   - *Source Context:* [Emails: NPI Notifications](https://mail.google.com/mail/u/0/#all/1a1c781c72666a2c); [Emails: Operations Change Management ACO](https://mail.google.com/mail/u/0/#all/1a1c5dfccc7ed9e4).
   - *Commercial SAP Launches:*
     - **J7300 B-2439 Continuous & Die-Cut Datacomm Labels** (`NN_0906_4a06111b`, PM Nicole Nelson).
     - **Area Marking Parking Extensions — Speed Bumps & Curbs** (`BJ_0901_4dc85928` / `BJ_0903_bf4d203f` / `BJ_0923_e78e1ea4`, PM Brian Jaszewski).
     - **Wire ID B-312 Material Expansion:** 42 parts launched in Phase 1 & 2; 21 B33 and 32 open-core benchtop parts scheduled for Nov/Dec ([Slides: Systems & Software Monthly](https://docs.google.com/presentation/d/1WwxUmK8dti1qQJaZ2zDQv2bbs3idtay4NZ6i88GrqBw/edit#slide=id.p23)).
   - *Product Lines Obsoleted (No Replacement):*
     - **Cable Guards SKUs** (`ACO 15552`, Requestor Paul Schneeberger).
     - **Low-Selling Non-Core Products** (`ACO 15546`, Requestor Paul Schneeberger).

4. **Product Management Talent Pipeline & Organizational Requisitions**
   - *Source Context:* [Sheet: R. Pinney - Weekly Executive Summary FY27](https://docs.google.com/spreadsheets/d/1iN7Iar6SFeU_4JhXuGMiCBXSBNbvovClYlxQjPtAKN4/edit); [Email: New Applicant(s) for Global Product Manager - Software](https://mail.google.com/mail/u/0/#all/1a1c646c45cfb062); [Doc: mabruk-sheikh-resume](https://docs.google.com/document/d/13LW7ef4QOYkl2b9WYDBSDUYGjREpLZdkrTvMMnhjudo/edit).
   - *Software PM Hiring:* Recruiter Ryan Pinney submitted top applicant profiles for the open **Global Product Manager – Software** requisition, including Mabruk Sheikh (extensive enterprise SaaS, cloud platform, and telemetry experience). Interview debrief held with Emily Ralph on candidate Jenna ([Email: Accepted: Jenna Interview feedback](https://mail.google.com/mail/u/0/#all/1a1caf4050c4cd96)).
   - *Critical Requisition Status:* 14 active open positions across Camden, Good Hope, and Boston, including **GPM Engraving** (Req 3911, final round scheduled), **Director of GPM VWS** (Req 4519, 27 screened), and **Lead Firmware Engineer** (Req 4493, pending offer).

---

## 4. Strategic Recommendations & Action Plan

### Horizon 1: Immediate Execution (Next 0–30 Days)

1. **Penang SIOP Capacity Realignment & Wraptor Allocation:**
   - *Action:* During the November 19 on-site review in Penang, align with Yama Ng, Jack Poon, and plant management to establish shift balancing or partial overtime during Feb/March 2027. Objective: recover the **130 units/month throughput target** and prevent pushing **`$1.2M` in hardware revenue into Q4**.
   - *Owner:* Manas Sawant / Yama Ng / Emily Ralph.
2. **Execute Dynatect Clutch Blanket PO & MSA:**
   - *Action:* Finalize Brady Legal and Procurement review of Dynatect’s short-form inventory MSA. Issue a **6- or 12-month blanket PO** with monthly call-offs to secure a dedicated clutch manufacturing cell, protecting supply for both the current Wraptor line and the October 2027 Clutch program.
   - *Owner:* Wes Block / Julie McMahon / Manas Sawant.
3. **Resolve Aachen SV Defect & Publish 8D Report (QN 200519132):**
   - *Action:* Receive customer cable samples (`1.6–3.0 mm`) at Good Hope QA; benchmark adhesion against Chinese S-materials (`S-3209`, `S-3470`); issue the official 8D containment report to protect the **11-unit Wraptor-A6500-FO deal** and update public website collateral regarding small-diameter wrap limits.
   - *Owner:* Vu Nguyen / Terri Stange / Jenny Gaskell / Emily Ralph.
4. **BWS Feb Release Commercial Alignment Workshop:**
   - *Action:* Convene a commercial alignment session with Brian Gmach, Brad Buchholtz, and Amanda Dansby to finalize feature gating between **Essentials (Free)**, **Maintenance ($99/yr)**, and **Pro ($319.99)**. Specifically address the template Prompt-at-Print requirement, expanded barcode symbologies in Lite, and sales compensation incentives.
   - *Owner:* Manas Sawant / Brian Gmach / Brad Buchholtz.

### Horizon 2: Medium-Term Scaled Rollout (30–90 Days)

1. **Execute Molex Rotating/Sliding Label Co-Development:**
   - *Action:* Execute mutual NDA; inspect customer samples; coordinate joint prototype evaluation with Tonelli and Steve Mess to establish a turnkey applicator solution ahead of Panduit Turn-Tell market expansion.
   - *Owner:* Joe Ysasi / Krista Turnage / Manas Sawant.
2. **Advance AI Schematic-to-Label (Schemex) Beta & EPLAN Integration:**
   - *Action:* Support Kamith in completing AI wire pairing and cloud UI workflows in GitHub/Azure; present live capability at the **EPLAN Pinnacle Automation Community Summit** in Houston to capture initial contractor pre-orders.
   - *Owner:* Manas Sawant / Daniel Pfaller / Kamith.
3. **Deploy Firmware Sensor Fix for i7500 Durasleeve Printing:**
   - *Action:* Release updated i7500 firmware with recalibrated optical sensor polling to eliminate false "Out of Ribbon" faults at high print speeds; enforce tighter dimensional QC on incoming ribbon cores.
   - *Owner:* Firmware Team / Consumables QA / Kaene Connington.

### Horizon 3: Long-Term Strategic Initiatives (90+ Days)

1. **Life Sciences Cryo LN2 & Automated Vial Application Platform:**
   - *Action:* Leverage the November 20 Genus / ABS Global technical session to finalize MRD requirements for the **i7100 Vial Applicator** and evaluate LN2-survivable RFID smart-lab solutions for biorepositories and genetics centers.
   - *Owner:* Manas Sawant / Steve Sampson / Christopher Bertrand.
2. **Unified Cloud Notification & Telemetry Center:**
   - *Action:* Establish an end-to-end cloud notification pipeline in Brady Workstation to dynamically announce application updates, drive SaaS trial conversions, and systematically collect customer workflow telemetry without requiring desktop client reinstallations.
   - *Owner:* Manas Sawant / Svetlana Barilova / Devin Martens.
