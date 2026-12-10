# Voice of Customer (VoC), Bottleneck & Strategic Product Insights Report

- **Date Generated:** November 17, 2026 (09:00 CST / 15:00 UTC)
- **Coverage Window:** Exact Last 24 Hours (`2026-11-16 09:00 CST` to `2026-11-17 09:00 CST` / `15:00 UTC`), supplemented by active cross-functional thread context, sprint reviews, and newly inspected Google Workspace artifacts
- **Sources Analyzed:**
  - **47 Last-24-Hour Email Messages & Calendar Threads** (out of 86 trailing messages across the 48-hour window)
  - **3 Gemini Meeting Notes & Technical Sprint Reviews:**
    - [Software Sprint Review: Onboard Editor for Nova/Nebula - Nov 17, 2026 07:27 CST](https://docs.google.com/document/d/1e5RK3lcSPcs4yfj9anzdFhGvH-JB8sm5NHiCPIHyaQw/edit)
    - [Software Sprint Review: BWS, ELM, BradyScan, Drivers, SDKs - Nov 16, 2026 08:57 CST](https://docs.google.com/document/d/1Ckjs2kTGNpmvxqS81ch1FtSmH7XxYp6uO9Eoent0h0w/edit)
    - [Gemini Export November 16, 2026 (PWID TM Territorial Map Analysis)](https://docs.google.com/document/d/1YtFceMA-FJKeko5pfXO6B-k7vlD9nEBFQQGowlhQSlE/edit)
  - **6 Executive Presentations & Portfolio Decks:**
    - [Gate 1 - i4311 + Full Onboard Editor (Kaene Connington - Nov 17, 2026)](https://docs.google.com/presentation/d/1hLJS9CwmkcIZsIATeiIQmUxAdoJyUiGBV3DAoyrLe34/edit)
    - [BWS CLI PoC | Gate 1 (Ben Caccese - Nov 17, 2026)](https://docs.google.com/presentation/d/1cdSvVFHiFpsQe1NeahmHcSwvBJRo-vzo0emMGj7mqCU/edit)
    - [Automated HH Portable Wrapper (R&D / GPM Estimates)](https://docs.google.com/presentation/d/1lSaPaD83NKs9tyQ4JmGOV3IA6vCWcbMqikW98p0tHj4/edit)
    - [Systems (Hardware) Monthly Portfolio Review - Nov 2026 (52 Slides)](https://docs.google.com/presentation/d/1zl6FpuTVZA6Pm_f0EqxiwD8LdXBTCKRCL6RDqYihWoo/edit)
    - [Unified Product Registration Strategy (Robb Smith - Nov 16, 2026)](https://docs.google.com/presentation/d/1qStkgcNXxWIHMKWnN6aqmvAKBzzYcQR_h8E44bNpjh0/edit)
    - [Strategic Pricing Roadmap (Annual & Mid-Year Cycles)](https://docs.google.com/presentation/d/13ieq5qAx0NxXMT_h8mjbRgD6ly8t141dSsUNwXwmabc/edit)
  - **3 Inspected Google Docs:** [VoC Doc (817K+ chars)](https://docs.google.com/document/d/1yq5tuNbyuPsyTDCXjIih2aD7OEpiDgFpt-u-Tn3Sk4M/edit), [Brady TMs Coverage Map 2026 EN](https://docs.google.com/document/d/1Q_dUsK-soozxlLqCz0MsGlG_qKiXKpk4unCGXWbga-I/edit), [MK Sheikh Resume](https://docs.google.com/document/d/13LW7ef4QOYkl2b9WYDBSDUYGjREpLZdkrTvMMnhjudo/edit)
  - **3 Inspected Google Sheets:** [EMEA Product NEEDS TRACKER (11 Tabs)](https://docs.google.com/spreadsheets/d/1_mKyP5DDUEFMFQJxWQmCNPHBjsrJoPOrWIE6egkHtdw/edit), [VoC Repository](https://docs.google.com/spreadsheets/d/1sQjhlaED-OdsvZtF5EwhS3j3UJS2h4gXaI4F8PxM0U8/edit), [R. Pinney Executive Summary FY27](https://docs.google.com/spreadsheets/d/1iN7Iar6SFeU_4JhXuGMiCBXSBNbvovClYlxQjPtAKN4/edit)
  - **Escalated Technical Support Tickets & Tracking Sheets:** [Salesforce Case #02813616 (i7500 Backfeed Escalation)](https://mail.google.com/mail/u/0/#all/1a1ea06e63165302), [SEA TS Tracking Sheet](https://docs.google.com/spreadsheets/d/1acDOWMyQUniMdYrAhGBKxf5ZguTLeS3nqrYOnf1trVI/edit?usp=sharing)

---

## 1. Executive Summary (Top Takeaways)

1. **Severe Customer Escalation: i7500 Firmware Backfeed Architecture Penalizes High-Volume Lines:**
   - Southeast Asia Technical Support escalated Salesforce Case #02813616 to Product Management ([Email: Re: Brady Technical Support Case #02813616](https://mail.google.com/mail/u/0/#all/1a1ea06e63165302)). Impacted enterprise customers (**UMC Vietnam** and **Brady Penang THT Printing**) report severe throughput collapse: **printing takes 3 full seconds per label** because the i7500 firmware executes an un-bypassable feed/backfeed movement prior to every single print job.
   - **Root Cause & Roadblock:** GPM and SQA previously closed the escalation without resolution, classifying it as foundational printer initialization architecture rather than a bug, and deferring any architectural overhaul to a long-term, uncommitted "i7511" concept. SEA TS is demanding an immediate firmware toggle: **Continuous Mode**, **Improved Tear-Off Mode**, and **Disable Print Preview**.

2. **Asia Field Intelligence: BBP12 Clamshell Obsolescence & Jabil/CIGtech Competitor Benchmarks:**
   - In detailed executive debriefs following Dustin Stumpf's Asia roadshow ([Email: Re: Asia Trip - Systems & Software Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203)), Rendy Fu delivered major intelligence:
     - **BBP12 OEM Obsolescence Threat:** TSC Tianjin plant (Key Account Manager Fred Bian) confirmed TSC will obsolete the base printer Brady private-labels for BBP12 once their next-gen clamshell is ready. Brady China was advised to spare BBP12 inventory immediately.
     - **CIGtech Rejects i7500 / i7100 for Cisco BPS Labels:** CIGtech tested the i7500 and i7100 to print tiny 1D barcodes on customer-supplied Cisco BPS third-party open-core materials. The i7500 was completely unable to center the barcode, and i7100 qualification rates fell far below the China industrial standard of **99.5%**. The incumbent **Zebra ZT-610 achieved ~99%**, blocking Brady from replacing dozens of competitive printers.
     - **Jabil MES Driver Conflict with Loftware:** Jabil's MES system uses custom Loftware code. Because Brady lacks native Loftware NiceLabel drivers (unlike Teklynx CodeSoft), falling back to standard Windows drivers causes label shifting, jagged barcodes, missing print, and data latency.

3. **Project Hal Free (Halogen Free Wraptor) Ramping for Meta AI Data Centers at Quanta Taiwan:**
   - Quanta Taiwan and EMS partners have consumed **1,100+ Wrap B427 cartridges ($259K YTD in F27)** for confidential Meta AI server builds ([Email: Re: 11/9: Halogen Free Wraptor](https://mail.google.com/mail/u/0/#all/1a1e71171b3e09f2)).
   - The business case projects rapid scaling to **2,514 cartridges ($659K) in F27**, **3,268 cartridges ($831K) in F28**, and **4,249 cartridges ($1.048M) in F29** at 46–50% margins.
   - **Operational Gating:** Good Hope Road (GHO) converting trials are backed up **>1 month out** (trials pushed to mid-January 2027). Scope is locked to material **S-3209 in WRAP-4** (white only; S-3470 failed due to folding). Emily Ralph is releasing the new B-number, and sample rolls are being rushed to Shanghai for pre-testing prior to Quanta qualification.

4. **Gate 1 Opportunity: i4311 + Nova/Nebula Onboard Editor ($4.5M NPV):**
   - Kaene Connington unveiled the Gate 1 review deck: [Gate 1 - i4311 + Full Onboard Editor](https://docs.google.com/presentation/d/1hLJS9CwmkcIZsIATeiIQmUxAdoJyUiGBV3DAoyrLe34/edit).
   - **Value Proposition:** Porting the full Nebula/Nova label creation app onto the i4311 via firmware update unlocks standalone touchscreen editing (7" display) with zero PC/mobile dependency.
   - **Financials:** **$4.5M NPV**, **$1.3M Year 3 Revenue**, **0.35-year payback**, lifting printer sales by >$400K. Keeps BOM at $990 with MSRP at $2,499, directly undercutting the DuraLabel Toro Max ($2,695). Gate 2 target: January 2027; Launch: October 2027.

5. **AI Automation Ecosystem Acceleration — BWS CLI PoC & PWID Sales Leadership:**
   - Ben Caccese scheduled an executive prototype review ([Meeting: BWS CLI Prototype](https://mail.google.com/mail/u/0/#all/1a1e9c0f9f531871); [Presentation: BWS CLI PoC | Gate 1](https://docs.google.com/presentation/d/1cdSvVFHiFpsQe1NeahmHcSwvBJRo-vzo0emMGj7mqCU/edit)), demonstrating an AI-powered headless engine capable of generating thousands of native `.bws` label files from raw JSON payloads. The system directly integrates the **SDS-to-GHS conversion tool created by Manas Sawant**.
   - With the Asia travel cancelled by the FAA ground stop, Manas was invited by Kevin Doyle (Director of Sales, US/CA) to present the **AI Schematic OCR Extraction Tool** to the national commercial team during the **PWID Leadership Call on Monday, Nov 23, 2026** ([Email: Re: Present OCR feature to your team](https://mail.google.com/mail/u/0/#all/1a1e97ce2888e248)).

6. **Software Architecture Sprints (Gemini Notes — Nov 16 & 17, 2026):**
   - **Nova/Nebula Onboard Editor ([Sprint Notes](https://docs.google.com/document/d/1e5RK3lcSPcs4yfj9anzdFhGvH-JB8sm5NHiCPIHyaQw/edit)):** Susan Burns completed migration of the barcode symbology library to a **WebAssembly (WASM)** C++ wrapper for cross-platform fidelity. Printer communication plumbing PoC completed; architecture review scheduled for Nov 18. Memory footprint inside printer firmware remains a gating risk.
   - **BWS & Platform Drivers ([Sprint Notes](https://docs.google.com/document/d/1Ckjs2kTGNpmvxqS81ch1FtSmH7XxYp6uO9Eoent0h0w/edit)):** BWS release locked for **December 16, 2026** (regression testing underway). S3700 driver refresh adds ribbon color toggles and automated substrate background transparency. Driver installer overhauled to **Wix 7** (CRA compliant) and switches network discovery from Bonjour to **MDNS** to stop enterprise IT network blocking.

---

## 2. Prioritized Triage Matrix

| Signal / Bottleneck | Source Links | Impact | Category | Root Cause | Proposed Action / Owner |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **i7500 Feed/Backfeed Print Delay Escalation** | [Support Case #02813616](https://mail.google.com/mail/u/0/#all/1a1ea06e63165302); [SEA TS Tracker](https://docs.google.com/spreadsheets/d/1acDOWMyQUniMdYrAhGBKxf5ZguTLeS3nqrYOnf1trVI/edit?usp=sharing) | **Critical** | Customer VoC & Industrial Firmware | Every print job triggers a physical backfeed cycle, causing a 3-second delay per label at UMC Vietnam & Penang. SQA dropped the ticket. | Reopen ticket with Firmware/R&D; evaluate adding a "Continuous Print Mode" toggle in i7500 firmware v2.3 to disable backfeed between streamed jobs (Matt Luger / Firmware Team / Manas Sawant). |
| **BBP12 OEM Supplier Obsolescence Risk** | [Email: Asia Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203); [Presentation: Systems Monthly](https://docs.google.com/presentation/d/1zl6FpuTVZA6Pm_f0EqxiwD8LdXBTCKRCL6RDqYihWoo/edit#slide=id.p8) | **High** | Hardware Supply Chain & Sourcing | TSC Tianjin (OEM) planning to phase out the BBP12 base clamshell engine in favor of next-gen mechanism. | Audit global BBP12 inventory and run-out forecast with Fred Bian (TSC); accelerate private-label next-gen clamshell evaluation with IPS/IDS teams (Dustin Stumpf / Rendy Fu / Omer Adisen). |
| **CIGtech / Cisco BPS Tiny Label Misalignment** | [Email: Asia Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203) | **High** | Competitive Gaps & Print Accuracy | i7500 and i7100 cannot meet 99.5% barcode centering qualification on Cisco BPS 3rd-party open core media; Zebra ZT-610 wins. | Deploy and test Brady E68 pre-sales unit at CIGtech; validate micro-step motor registration and open-core sensor calibration (Rendy Fu / Pre-Sales Engineering). |
| **Jabil Loftware Driver Incompatibility** | [Email: Asia Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203) | **High** | Enterprise Software Interoperability | Brady lacks native Loftware NiceLabel embedded drivers; Windows driver causes data truncation and barcode distortion in Jabil's MES. | Engage Loftware partner integration engineering; request sample Jabil MES print streams; provide NA software engineering support to unblock Jabil accounts (Dustin Stumpf / Software Team). |
| **Project Hal Free Quanta AI Server Delay** | [Email: Hal Free Summary](https://mail.google.com/mail/u/0/#all/1a1e77891017b7b7); [Email: Halogen Free Wraptor](https://mail.google.com/mail/u/0/#all/1a1e71171b3e09f2) | **High** | Materials Manufacturing & AI Pipeline | GHO converting line backed up >1 month (trials delayed to mid-Jan 2027), risking Quanta qualification for Meta AI data center servers. | Issue formal B-number for S-3209; expedite Shanghai pre-test sample rolls (WRAP-4); lock in GHO mid-January converting trial run (Emily Ralph / Jessica Arenz / Rendy Fu). |
| **i4311 + Onboard Editor Gate 1 Approval** | [Gate 1 Presentation](https://docs.google.com/presentation/d/1hLJS9CwmkcIZsIATeiIQmUxAdoJyUiGBV3DAoyrLe34/edit); [Calendar Acceptance](https://mail.google.com/mail/u/0/#all/1a1e5c2b0999fc2d) | **Medium-High** | Strategic Roadmap & Firmware NPI | Standalone benchtop users lack full on-device editing, conceding market share to DuraLabel Toro Max ($2,695). | Align on Gate 1 business case ($4.5M NPV, $990 BOM); approve R&D proof-of-concept testing for 7" touchscreen battery/memory impacts ahead of Gate 2 Jan 2027 (Kaene Connington / GPM). |
| **Corning Reynosa Plant VoC Engagement** | [Email: Confirming Corning Trip](https://mail.google.com/mail/u/0/#all/1a1e76f3e93f5e7f) | **Medium** | VoC Field Research & Key Accounts | Corning agreed to host Brady on Dec 9 in Reynosa, Mexico, but requires specific meeting objectives and Mexican visitor permits. | Finalize agenda and objective statement (high-volume wire marking automation & fiber identification); confirm visitor roster with Marte De Alejandro (Daniel Pfaller / Ryan Shortt). |
| **Eplan Summit Agenda & Registration** | [Email: Eplan Summit](https://mail.google.com/mail/u/0/#all/1a1e623ef4b049bd); [Email: Confirmation](https://mail.google.com/mail/u/0/#all/1a1e5f053b5b3161) | **Medium** | Partner Integration & Industry Events | EPLAN Technology Summit in Houston (Dec 3-4) agenda pending finalization; travel arrangements require lock-in. | Confirm finalized Eplan agenda with Krunoslav Kutnohorski; book travel for Houston Dec 3-4; align on joint software demo scope (Manas Sawant / Daniel Pfaller). |
| **DevOps & Internal Automation Outages** | [Email: GPM Scenarios](https://mail.google.com/mail/u/0/#all/1a1e83e5deaf48c5); [Email: Fabric Alert](https://mail.google.com/mail/u/0/#all/1a1e8b9297a9d076) | **Low-Med** | Internal IT & Cloud Infrastructure | GPM Scenarios Apps Script timing out; Fabric Activator rule blocked from posting to Teams channels by M365 tenant policy. | Optimize script execution limits; open IT ticket for Microsoft Fabric Teams webhook whitelist (Manas Sawant / IT Admin). |

---

## 3. Detailed Findings

### 3A. Voice of the Customer (VoC) & Field Quality Feedback

1. **i7500 Feed/Backfeed Print Delay Escalation (Salesforce Case #02813616):**
   - *Source Context:* [Email: Re: Brady Technical Support Case #02813616](https://mail.google.com/mail/u/0/#all/1a1ea06e63165302); [SEA TS Escalation Log](https://docs.google.com/spreadsheets/d/1acDOWMyQUniMdYrAhGBKxf5ZguTLeS3nqrYOnf1trVI/edit?usp=sharing).
   - *Affected Enterprise Accounts:* **UMC Vietnam** (Printers `PGi752600946001`, `PGi752502309001`, `PGi752527240002`) and **Brady Penang THT Printing Division**.
   - *Voice of the Customer:* Production operators report that printing a single label takes **3 full seconds**. In high-speed automated production lines, the printer feeds forward, initiates printing, and then executes an automatic mechanical backfeed between every single serialized label. When a customer's ERP or MES streams 500 labels as individual print transactions, the printer executes 500 successive mechanical backfeeds, completely crippling manufacturing throughput.
   - *Support & Engineering Disconnect:* SEA Technical Support Manager Kevin Dominic has pursued this ticket with US Technical Support and GPM since **May 14, 2026**. In September, SQA (Shah Mansoor) and GPM (Matt Luger) communicated that:
     > *"There is no near-term change to the forward-backward movement in i7500... We are currently scoping a future project to address several requests from the market for i7500 functionality changes, and we do not have timing, nor do we yet know if this is an i7500 enhancement or a totally different printer [i7511 concept]."*
   - *Customer Request:* Kevin Dominic and Low Wei Zhong re-escalated the issue on Nov 17, requesting three concrete firmware features:
     1. **Add Continuous Mode:** Allow jobs to stream without mechanical backfeed between labels.
     2. **Improve Tear-Off Mode:** Delay the backfeed until the entire batch is completed or the tear bar sensor is cleared.
     3. **Disable Print Preview:** Eliminate processing overhead on the printer display.
   - *Action:* Manas Sawant engaged Wei Zhong Low and Matt Luger to determine whether a firmware toggle can be patched into the upcoming i7500 maintenance build.

2. **CIGtech Benchmark: i7500/i7100 vs. Zebra ZT-610 on Cisco BPS Labels:**
   - *Source Context:* [Email: Re: Asia Trip - Systems & Software Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203) (Rendy Fu to Dustin Stumpf).
   - *Customer Operational Environment:* At CIGtech’s manufacturing facility, labels are customer-mandated, specifically Cisco-supplied BPS labels on 3rd-party open-core rolls. Proprietary smart-cell Brady media cannot be used.
   - *Precision Printing Gap:* The Cisco specification requires printing a high-density 1D barcode within a miniature target area with zero tolerance for horizontal or vertical drift. 
   - *Benchmarking Results:*
     - **Zebra ZT-610:** Reached a **~99% qualification rate**, which CIGtech considers marginally acceptable.
     - **Brady i7100:** Recorded a significantly lower qualified rate due to registration drift.
     - **Brady i7500:** *Totally unable to handle the job* due to sensor tracking limitations and missing ZPL micro-positioning commands.
     - **Market Requirement:** CIGtech requires **≥99.5% qualified rate**, which is the mandatory baseline for Tier-1 electronics contract manufacturing in China.
   - *Opportunity:* Rendy Fu is coordinating with pre-sales engineering to test the **Brady E68** industrial engine. Solving this micro-registration issue will displace a fleet of more than 12 Zebra ZT-610 units.

3. **Jabil MES Driver Conflict with Loftware Enterprise Software:**
   - *Source Context:* [Email: Re: Asia Trip - Systems & Software Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203).
   - *Customer Problem:* Jabil’s global Manufacturing Execution System (MES) is hard-coded to **Loftware**. In enterprise label printing, two driver integration models exist:
     1. *Built-in Native Drivers:* Embedded directly in Loftware NiceLabel (zero-configuration, high reliability). Brady has collaborated with Teklynx to embed i7500 into CodeSoft, but has **zero active initiatives with Loftware or Seagull Scientific (BarTender)**.
     2. *Generic Windows Spooler Drivers:* When forced to route through Windows drivers, Loftware print parameters conflict with the Windows printer subsystem, causing severe defects: vertical content displacement, incomplete print, spurious blank labels, jagged 1D/2D barcodes, garbled text, and severe latency during streaming.
   - *Commercial Implication:* Jabil's customized MES code exacerbates these conflicts. Without direct engineering collaboration between Brady NA software and Loftware, Brady printers risk disqualification across Jabil facilities.

4. **Corning Reynosa Manufacturing Plant VoC (Dec 9, 2026):**
   - *Source Context:* [Email: RE: Confirming Corning Reynosa Trip](https://mail.google.com/mail/u/0/#all/1a1e76f3e93f5e7f) (Marte De Alejandro, R.S. Hughes to Daniel Pfaller).
   - *Engagement Confirmed:* Corning has formally accepted an on-site technical visit at their Reynosa, Mexico facility for **Wednesday, December 9, 2026**.
   - *Field Focus:* Daniel Pfaller confirmed that the engagement will focus strictly on Corning (excluding Vertiv) to evaluate high-volume fiber optic cable labeling, wire wrap automation (Wraptor A6500), and custom benchtop material specs. R.S. Hughes is drafting Mexican visitor sponsorship permits.

5. **EMEA Product Needs Tracker Audit (Voice of European Channel & Product Managers):**
   - *Source Context:* [Google Sheet: EMEA Product NEEDS TRACKER](https://docs.google.com/spreadsheets/d/1_mKyP5DDUEFMFQJxWQmCNPHBjsrJoPOrWIE6egkHtdw/edit).
   - *Historical & Ongoing Gaps Highlighted by EMEA Field Teams:*
     - **BBP12 Successor Urgency:** Omer Adisen (EMEA PMM) logged repeated requests for a "New Gen BBP12 Clamshell Printer", corroborating the OEM phase-out intel surfaced from China.
     - **QR Code Routing Failure on Portables:** Ilse Strobbe reported: *"QR code labels on printers are not linking to the correct websites. I scanned the M511 QR code today and ended up on the BradyID.com home page, where the initial idea of the QR label was to link to a dedicated printer support page."* This real-world field defect strongly validates Robb Smith's Unified Product Registration initiative.
     - **E-Plan Integration Demand:** Tom Bieseman highlighted that E-Plan is the dominant global platform for electrical CAD schematics, and that Phoenix Contact and Weidmüller already provide seamless bidirectional export into their labeling tools, leaving Brady at a competitive disadvantage.

---

### 3B. Product, Engineering & Usability Bottlenecks

1. **BBP12 OEM Clamshell Obsolescence (TSC Tianjin Plant):**
   - *Source Context:* [Email: Re: Asia Trip - Systems & Software Follow Ups](https://mail.google.com/mail/u/0/#all/1a1e8fe5df563203).
   - *Root Cause Analysis:* Brady’s entry-level benchtop workhorse, the BBP12, is manufactured under a private-label OEM agreement with TSC at their Tianjin facility. TSC Key Account Manager Fred Bian notified Brady China that TSC plans to obsolete the current BBP12 hardware platform once their new-generation clamshell printer is released.
   - *Strategic Risk:* Brady China has already been advised to spare BBP12 units. If Brady US and global product management do not synchronize the launch of the private-label replacement unit, a critical product void will open in entry-level benchtop labeling (sub-$1,000 category), threatening high-margin B33 consumable pull-through.

2. **Project Hal Free (Halogen-Free Wraptor Material) Manufacturing Delay:**
   - *Source Context:* [Email: WID - Project Hal Free - Summary of Activities](https://mail.google.com/mail/u/0/#all/1a1e77891017b7b7); [Email: Halogen Free Wraptor](https://mail.google.com/mail/u/0/#all/1a1e71171b3e09f2).
   - *Customer Urgency:* Hyperscale AI data centers (Meta AI server infrastructure) require strict halogen-free compliance for all cable wrappers. Quanta Taiwan has driven **$259K YTD** in Wrap B427 purchases and is preparing to transition to Halogen-Free (Wrap HF) cartridges.
   - *Material Selection:* R&D evaluated two candidate formulations: **S-3209** and **S-3470**. S-3470 failed due to severe material folding and wrinkling during automatic wire wrapping. Product Management (Emily Ralph) officially accepted R&D’s recommendation to proceed exclusively with **S-3209 in White**. Scope is locked to **WRAP-4** (with WRAP-5 as secondary).
   - *Plant Bottleneck:* Good Hope Road (GHO) converting operations are running at full capacity and are **>1 month out from scheduling any new trials**. Operations trials have been postponed by ~2 weeks into **mid-January 2027**. 
   - *Mitigation:* Emily Ralph is expediting pre-test sample rolls directly to Rendy Fu in Shanghai so Brady China can validate the mechanical performance before submitting samples to Quanta's qualification lab.

3. **Nova & Nebula Onboard Editor Architecture & Memory Constraints:**
   - *Source Context:* [Gemini Notes: Sprint Review - Onboard Editor for Nova/Nebula (Nov 17, 2026)](https://docs.google.com/document/d/1e5RK3lcSPcs4yfj9anzdFhGvH-JB8sm5NHiCPIHyaQw/edit).
   - *Engineering Progress:*
     - *UI Enhancements:* Keith Ulrich added object positioning, vertical text rendering, reverse-color inversion, and improved auto-fit behavior (word wrap is initially disabled, activating automatically upon box resizing).
     - *WASM Symbology Migration:* Susan Burns successfully ported barcode encoding into a **WebAssembly (WASM)** module wrapping native C++ logic, achieving feature parity with Auto-Print (AP), including GS1 barcodes and QR error correction controls.
     - *Line Mode:* Tim McCarthy completed the first-run experience, enabling multi-line text input across portrait and landscape orientations.
   - *Critical Bottlenecks:*
     - **Firmware Memory Footprint:** The team is struggling with package size and RAM constraints when embedding the Chromium/WASM editor bundle inside the printer's embedded Linux OS.
     - **Plumbing Review:** Susan Burns built a PoC for printer-to-editor IPC, with the formal architecture review scheduled for Wednesday, Nov 18. Unauthorized package build errors were flagged by Adam McMahon.

4. **Driver Infrastructure & Network Blocking Overhaul:**
   - *Source Context:* [Gemini Notes: Sprint Review - BWS, ELM, Drivers, SDKs (Nov 16, 2026)](https://docs.google.com/document/d/1Ckjs2kTGNpmvxqS81ch1FtSmH7XxYp6uO9Eoent0h0w/edit).
   - *Installer Modernization:* Brady is overhauling its Windows driver installer to **Wix 7** to meet mandatory EU Cyber Resilience Act (CRA) compliance standards. The new package bundles Visual C++ redistributables and modularizes Brady Communication Services (BCS).
   - *Network Discovery IT Blocking:* Historically, Brady drivers relied on Apple Bonjour for LAN printer discovery, resulting in widespread blocking by enterprise corporate firewalls. Engineering has officially replaced Bonjour with native **Multicast DNS (MDNS)** to eliminate IT deployment friction.
   - *S3700 Multicolor Driver Refresh:* Introduces intelligent substrate background transparency. When printing on colored media, the driver auto-detects substrate color and disables white base layers, preventing unnecessary white ribbon prompts.

5. **Automated Handheld Portable Wrapper Trade-Offs:**
   - *Source Context:* [Presentation: Automated HH Portable Wrapper](https://docs.google.com/presentation/d/1lSaPaD83NKs9tyQ4JmGOV3IA6vCWcbMqikW98p0tHj4/edit).
   - *Engineering Feasibility & BOM Analysis:*
     - *Option 4 (Ground-up portable wrapper):* Heavy R&D investment; requires high label volume (750 vs 250 labels/charge).
     - *Option 5 (M611 Platform Extension):* 5a requires new plastic housings; 5b integrates wrapping mechanism natively.
     - *Option 6 / 7 (A6211 w/ Battery Pack):* Adds an external battery accessory to Clutch A6211. Projected BOM is **$1,600** ($1,367 base A6200 cost + $70 i4311 battery + $50 EE + $100 ME/burdens).
     - *Option 9 (M611 Bolt-on Wrap Accessory):* Customer-removable wrap module bolting to M611 magnet feature, powered via USB. Adds **~$700–$800 BOM** on top of the $534 M611 base printer.

6. **FAA Civil Aviation Disruption — Travel Agency Lockout:**
   - *Source Context:* [Email: HONG KONG AIR Thread](https://mail.google.com/mail/u/0/#all/1a1e59f355fd748b) (Mac Castillo, Direct2U Travel to Manas Sawant).
   - *Operational Impasse:* Following the nationwide FAA ground stop on Nov 13 that stranded Manas Sawant's Asia discovery trip, corporate travel agency Direct2U admitted they have no API or backend GDS access to Hong Kong Express Air bookings made online, preventing them from modifying or refunding airline tickets directly. Manas is forced to resolve ticket credits manually through consumer web portals.

---

### 3C. Strategic Go-to-Market (GTM) & Commercial Pipeline

1. **i4311 + Full Onboard Editor Gate 1 Business Case:**
   - *Source Context:* [Presentation: Gate 1 - i4311 + Full Onboard Editor](https://docs.google.com/presentation/d/1hLJS9CwmkcIZsIATeiIQmUxAdoJyUiGBV3DAoyrLe34/edit) (Product Management Lead: Kaene Connington).
   - *Strategic Objective:* Upgrade the i4311 industrial benchtop printer by embedding the Nova/Nebula full touchscreen label designer into firmware.
   - *Key Financial Metrics:*
     - **Net Present Value (NPV):** **$4.5 Million**
     - **Year 3 Incremental Revenue:** **$1.3 Million**
     - **Payback Period:** **0.35 Years** (4.2 months)
     - **Incremental Printer Sales Lift:** **>$400,000 annually**
     - **Target MSRP:** **$2,499** | **Target BOM:** **$990** (maintains existing hardware gross margins)
   - *Target Vertical Markets:* Industrial Manufacturing, Electrical & Datacom, Warehousing & Logistics.
   - *Competitive Benchmark:*
     - *Brady i4311 + Onboard Editor:* $2,499 MSRP | 7" Touchscreen | Battery transportable | USB, Ethernet, WiFi, BLE | Full on-device designer.
     - *DuraLabel Toro Max:* $2,695 MSRP | 9" Screen | Transportable w/ battery | USB, Ethernet only | Bulky industrial chassis.
     - *Graphic Products LabelTac Pro X:* $1,299 MSRP | 3.5" Screen | Stationary AC only | USB, Ethernet only | Requires external PC software.
     - *VnM4 Pro:* $1,670 MSRP | 3.5" Screen | Stationary AC only | USB only | Limited standalone keyboard entry.
   - *Project Schedule:* Gate 1: Dec 3, 2026 | Gate 2: Jan 2027 | Gate 3: April 2027 | Commercial Launch: October 2027.

2. **Quanta Taiwan & Meta AI Hyperscale Data Center Pipeline:**
   - *Source Context:* [Email: Re: 11/9: Halogen Free Wraptor](https://mail.google.com/mail/u/0/#all/1a1e71171b3e09f2).
   - *Market Traction:* Cable labeling in AI server racks requires stringent zero-halogen specifications to meet corporate ESG and fire safety regulations.
   - *Consumables Commercial Forecast (Wrap HF):*
     - **F26 Actuals:** 2,095 rolls | $566K revenue | 50% margin
     - **F27 Forecast:** 2,514 rolls | $659K revenue | 49% margin
     - **F28 Forecast:** 3,268 rolls | $831K revenue | 47% margin
     - **F29 Forecast:** 4,249 rolls | $1,048K revenue | 46% margin
   - *Strategic Moat:* Passing Quanta Taiwan’s qualification lab with S-3209 material locks Brady as the exclusive factory-specified wire marking vendor for Meta’s AI hardware infrastructure.

3. **Global Hardware Monthly Portfolio Review — Project Status Updates:**
   - *Source Context:* [Presentation: Systems (Hardware) Monthly Portfolio Review - Nov 2026](https://docs.google.com/presentation/d/1zl6FpuTVZA6Pm_f0EqxiwD8LdXBTCKRCL6RDqYihWoo/edit).
   - *Key Project Milestones:*
     - **Project 11 / Radius (i3311, i4311, i5311):** Passed Gate 7 (Full Launch)! MP build complete, PP units distributed to sales.
     - **Project Falcon (i7500 RFID):** Post-launch Phase 7; APAC firmware v3.2 released; Landed cost: $2,450 US / $2,650 EU.
     - **Project Nebula (S3100 Replacement):** Phase 4; 10.1" LCD screen; EM2 build complete; EM3 tooling RFQ underway; Landed cost: $1,056 US / $1,138 EU; Gate 7 BNA/EU targeted Q1 FY28.
     - **Project Nova (BBP85 Wide Format Replacement):** Phase 4; 10.1" LCD screen; XY Cutting feature with Hydra platform; Landed cost: $3,372 US / $3,266 EU.
     - **Project Clutch (A6211, A5511, A6511):** Phase 4; Out of Bounds meeting completed; A55/A65 EM2 units built; Landed cost: A6211 $1,500, A6511 $7,000, A5511 $8,000.
     - **Project Portable Inkjet (M811J):** Phase 5; UL/EMC complete; Beta feedback Nov 2026; Gate 5 review Dec 2026; PP1 manufacturing readiness Jan 2027; Landed cost: $790 US / $861 EU.
     - **Project Skyline (M310J Handheld Inkjet):** Phase 6/7; Rynan handheld base with Microfluidic 1" cartridge; Landed cost: $689; Commercial launch Q2 FY27.
     - **Project Nomad (PA45 Mobile Printer):** Phase 3; DVT2 testing completed; Thailand control run completed; Wi-Fi 6, BT 5.4, 5G.
     - **Project Rooster (Healthcare Scanner):** Rescoped to IPS Suzhou manufacturing facility; dual-core iMX9352 processor; Gate 3-4 target Nov 2026; HIMSS April 2027 launch.
     - **Project Orca (P6300/P6000 Card Printer & Laminator):** Delayed; Phase 5 validation build testing underway.
     - **Project Tiger (C4-30 Printer):** **Placed ON HOLD**; tooling being stored, Out of Bounds review scheduled.
     - **Engraving & Lasers:** Minilase retail laser passed Gate 3 (L’Oréal demo); LightSpeed 1200 large-format laser passed Gate 3 (€27K US / €24K EU).
     - **Microfluidics:** Project Batuu (Lotus food-grade cartridge for Primera, e.g. cookie printing; Mecco laser buy-off Nov 19); Project Grogu (Zion long-throw bulk-only for Leibinger; meeting Dec 9).

---

### 3D. Product Operations, Systems Architecture & Platform Initiatives

1. **BWS CLI Engine & SDS-to-GHS Integration (Ben Caccese PoC):**
   - *Source Context:* [Meeting: BWS CLI Prototype](https://mail.google.com/mail/u/0/#all/1a1e9c0f9f531871); [Presentation: BWS CLI PoC | Gate 1](https://docs.google.com/presentation/d/1cdSvVFHiFpsQe1NeahmHcSwvBJRo-vzo0emMGj7mqCU/edit).
   - *Architectural Innovation:* Ben Caccese developed a headless command-line interface (CLI) engine capable of ingesting raw structured JSON payloads and compiling them directly into native `.bws` label files with embedded bidirectional printer media information.
   - *Core Workflows:*
     1. *Cloud SDS-to-BWS Workflow:* Converts unstructured chemical Safety Data Sheets into compliant GHS label files utilizing the **SDS-to-GHS converter created by Manas Sawant**.
     2. *AI Image-to-Label Workflow:* Ingests mobile camera snapshots or raster images and outputs formatted label templates.
     3. *Onboard Sign Creator:* Enables walk-up, zero-design printing on touchscreen printers via a pre-compiled vector sign database.
   - *Cross-Platform Target:* Investigating deployment across Cloud, Mobile (Express Labels), Windows (BWS), and Onboard printer firmware.

2. **AI Schematic-to-Label UI Cleanup & PWID National Sales Presentation:**
   - *Source Context:* [Email: Re: Present OCR feature to your team](https://mail.google.com/mail/u/0/#all/1a1e97ce2888e248); [Calendar: Wire Label UI and Cleanup](https://mail.google.com/mail/u/0/#all/1a1e5e64ccdcf15d).
   - *Engineering Refinement:* Manas Sawant and Kamith Mirissage held a UI refinement session to clean up the front-end workflow of the AI Blueprint/Schematic wire marker extraction pipeline.
   - *Commercial Rollout:* Kevin Doyle (Director of Sales, US and Canada) invited Manas to present the working AI OCR tool directly to regional sales leadership during the **PWID Leadership Call on Monday, Nov 23, 2026 (11:00 AM – 1:00 PM CST)**. This directly arms North American Territory Managers with high-differentiating AI technology for electrical contractor accounts.

3. **Software Release Schedule Alignment (Gemini Sprint Notes — Nov 16, 2026):**
   - *Source Context:* [Gemini Sprint Notes: BWS, ELM, Drivers, SDKs](https://docs.google.com/document/d/1Ckjs2kTGNpmvxqS81ch1FtSmH7XxYp6uO9Eoent0h0w/edit).
   - *Key Release Gates:*
     - **December 16, 2026:** Brady Workstation (BWS) major release. Regression testing began Nov 16.
     - **Late January 2027:** Express Labels Mobile (ELM) release featuring initial M811J PI support.
     - **February 2027:** BWS release adding official M811J PI color printing support.
     - **January 2027:** SDK team integration for M811J early developer access.

4. **Internal DevOps Automation Failures & Security Restrictions:**
   - *Source Context:* [Email: GPM Scenarios Failures](https://mail.google.com/mail/u/0/#all/1a1e83e5deaf48c5); [Email: Intelligence URL Generator](https://mail.google.com/mail/u/0/#all/1a1e4f41abd3907f); [Email: Fabric Activator Alert](https://mail.google.com/mail/u/0/#all/1a1e8b9297a9d076).
   - *Status of Outages:*
     - **GPM Scenarios:** Repeated execution timeouts on automated trigger executions of `doGet`.
     - **Intelligence URL Generator:** Apps Script execution halted due to missing function handler `monitorDriveAndLog`.
     - **Microsoft Fabric Activator:** Real-time business alerts failed with `Actions.TeamsAppBlockedInTenant` due to IT M365 security restrictions preventing external bot webhooks from posting into Teams channels.

---

## 4. Recommended Action Items & Strategic Follow-ups

| Priority | Strategic Initiative | Action Items | Direct Owner | Target Date |
| :---: | :--- | :--- | :--- | :---: |
| **P1** | **i7500 Backfeed Firmware Fix** | Reopen Case #02813616 with Matt Luger and Firmware R&D; scope a "Continuous Mode" toggle in i7500 firmware v2.3 to eliminate 3s/label delay for UMC Vietnam and Penang. | Matt Luger / Manas Sawant / Firmware Team | **Nov 20, 2026** |
| **P1** | **BBP12 OEM Sparing & Successor Plan** | Align with Fred Bian (TSC Tianjin) and Dustin Stumpf on BBP12 run-out schedules; accelerate evaluation of the next-gen clamshell private-label platform with IPS/IDS. | Dustin Stumpf / Rendy Fu / Omer Adisen | **Nov 25, 2026** |
| **P1** | **Project Hal Free Quanta AI Server Ramping** | Emily Ralph to issue S-3209 B-number; ship WRAP-4 sample rolls to Rendy Fu in Shanghai for pre-testing; lock in GHO mid-January converting trial booking. | Emily Ralph / Jessica Arenz / Rendy Fu | **Nov 23, 2026** |
| **P1** | **AI Schematic OCR Sales Presentation** | Finalize UI cleanup with Kamith Mirissage; prepare customer demo slides and live blueprint extraction flow for Kevin Doyle’s PWID Leadership Call. | Manas Sawant / Kamith Mirissage / Kevin Doyle | **Nov 23, 2026** (11am CST) |
| **P2** | **BWS CLI Engine Collaboration** | Attend Ben Caccese’s BWS CLI PoC session; review architecture for embedding Manas’s SDS-to-GHS tool into Cloud and Onboard firmware engines. | Ben Caccese / Manas Sawant / Devin Martens | **Nov 17, 2026** (1pm CST) |
| **P2** | **i4311 + Onboard Editor Gate 1 Alignment** | Review Gate 1 financial and product models ($4.5M NPV, $990 BOM) with Kaene Connington; approve R&D PoC testing for touchscreen battery/memory trade-offs. | Kaene Connington / Manas Sawant / GPM Team | **Nov 18, 2026** |
| **P2** | **Corning Reynosa Visit Finalization** | Transmit formal meeting objectives (high-speed wire marking & fiber ID automation) to Marte De Alejandro (R.S. Hughes); submit US visitor documentation for Dec 9 plant visit. | Daniel Pfaller / Ryan Shortt | **Nov 20, 2026** |
| **P2** | **CIGtech / Cisco BPS Print Qualification** | Ship Brady E68 pre-sales unit to CIGtech; optimize micro-step motor tension and open-core calibration to meet 99.5% barcode centering threshold against Zebra ZT-610. | Rendy Fu / Pre-Sales Engineering | **Dec 04, 2026** |
| **P2** | **Loftware Integration for Jabil MES** | Initiate direct engineering dialogue with Loftware to explore native i7500 NiceLabel driver integration, eliminating Windows spooler data corruption at Jabil. | Dustin Stumpf / Software Engineering | **Dec 08, 2026** |
| **P3** | **Eplan Summit Registration & Travel** | Confirm finalized technical agenda with Krunoslav Kutnohorski; book Houston travel for Dec 3-4; align on joint software demo scope with Daniel Pfaller. | Manas Sawant / Daniel Pfaller | **Nov 20, 2026** |
| **P3** | **DevOps & IT Security Remediation** | Restore `monitorDriveAndLog` in Intelligence URL script; open IT Helpdesk ticket to whitelist Microsoft Fabric Activator bot in M365 Teams channels. | Manas Sawant / Help Desk | **Nov 24, 2026** |

---

*Report compiled and validated via Google Workspace CLI (`gws`) and integrated workspace data pipelines.*
