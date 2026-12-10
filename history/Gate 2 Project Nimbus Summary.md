# Project Nimbus – Gate 2 Business Case Summary

- **Product Management Lead:** Dan Vick
- **Gate 2 Date:** October 10, 2025
- **Gate 2 Decision / Recommendation:** **PASS** (Move forward, with a requirement that Gate 3 include a finalized fee structure plan based on additional customer feedback)
- **Recommended Business Priority:** **2** (Critical Component of a Major Global Strategy)
- **Source Document:** [(Dan Vick) Gate 2 Project Nimbus.pdf](file:///g:/My%20Drive/personal_notes/business_repository/(Dan%20Vick)%20Gate%202%20Project%20Nimbus.pdf)

---

## Executive Summary

- **What it is:** The next generation of Brady Workstation (BWS) label design and print software — **"BWS Online"**.
- **Strategic Intent:** **Defend and Differentiate**.
- **Customer Value Proposition:** A modern design and print interface that is always up to date, requires no installation, and provides accessibility to non-Windows users (e.g., macOS, Linux).
- **Brady Value Proposition:** Quicker deployment and reduced release overhead, improved access to analytics and usage data, more visibility into end-user information, and direct support for corporate strategy around customer ease of use.
- **Key Research Takeaways:**
  - An **"offline mode"** (on-premise local installation) is a definitive requirement for certain customers, notably aerospace and defense.
  - Major 3rd-party labeling software providers are actively transitioning into cloud-based solutions and subscription models.
  - Customer surveys alone have not been effective due to limited participation (~50 interactions, only 5 complete responses from the 15-question survey).

---

## Project History

| Phase | Timeframe | Key Activities |
| :--- | :--- | :--- |
| **Discovery** | CY 2024 | Identified internal pain points (10-year-old dated/large BWS codebase, MacOS inquiries, licensing support volume, slow release response) and 3rd-party cloud migration trends. |
| **Ideation** | Late CY '24 – Early '25 | Evolved concept toward connected platforms, competitor trend research, UX/UI concepts, and R&D discussions. |
| **Concepting** | June – October 2025 | Created 15-question customer survey with marketing (UX/UI, IT requirements, pricing receptiveness, current BWS feedback, ease-of-use vs. depth) and requested global feedback. |
| **Sizing** | August – October 2025 | Collected BWS user base, sales, and print activity data via SOLO server licensing reports, QlikView sales data, and BWS user analytics. |

---

## User Needs, Market Context & Desirability

### Current BWS Baseline
- **Installation Base:** ~150k users (SOLO server data); ~115k active users seen in FY25 analytics; ~2/3 (~76k) actively print; estimated 4–5% annual user growth.
- **Supports:** ~75%+ of all active Brady customer printers.
- **License Sales:** Averaged ~$1.65M over the past 3 fiscal years.
  - *Automation Suite* grew 21% (FY23–24) and 40% (FY24–25).
  - *Design and Print Pro* suite and core components drive most sales.
  - Bundled printer kits accounted for **30,104 licenses** (~58% of licenses sold over the 3-year period).

### Primary Markets & Needs
- **PWID / Lab Users** (*"Data to label speed and accuracy"*): Asset Tags, Specification & Rating Labels, Wire & Cable Labels, Terminal Blocks, Patch Panels.
- **VWS Users** (*"Ease of design and compliance"*): Safety Signage, Arc Flash Labels, Pipe Marking, Lean Visuals.

### Core Competitive Advantages to Carry Forward
1. **LabelSense technology** (bidirectional communication)
2. **Direct print functionality** (driverless printing)
3. **Printer setting management** (integrated firmware and PLL updates)

### Proposed New Features
- **AI Help & Design Assistant:** Evolved BradyVoice framework for creating compliant labels and signage via natural language commands.
- **Cloud-Based Storage:** Easy organization-wide file sharing and collaboration (cloud deployments only).
- **User Permissions:** New permissions-level controls for users.
- **Single Design Home Screen Interface:** Unified entry point (integrated into the **"Brady Hub" / SSO** concept).
- **Plugins / Connectors:** Integration tools for ERP and MES systems (e.g., SAP, Oracle, Epicor, Ignition, EPLAN, Plex, Labguru, EHS Insight, Storeroom Logix).

---

## Preliminary Technical Assessment

- **Likely Technical Path** *(blending Brady existing tech with external tech)*:
  - **Frontend:** MagicardHub JavaScript editor (built on the open-source **Konva** library), with backwards compatibility for BWS files.
  - **Printing:** Drivers (Windows, plus CUPS for Linux/Mac in the future) and Direct Print via **Brady Print WebSDK** (WebBLE and WebUSB).
  - **Offline Support:** Flexible architecture for offline/on-premise customers via a Windows installer.
- **Technical Risks & Gaps:**
  - **Network printing** is currently only available via driver (future options: Internet Printing Protocol [IPP] or a locally installed background service for a direct/driverless experience).
  - **Fully integrated LabelSense** on the web editor with legacy printers and OEMs may require driver updates or a local background service.

---

## Roadmap & Project Plan

- **Current BWS Releases Leading to Nimbus:**
  - **F26 Q1 (Oct):** Data Automation / ePlan Integration.
  - **F26 Q2 (Dec):** RFID & GS1 Wizard/Infrastructure, Pi Beta, i4311 launch, customer feedback tool.
  - **F26 Q3 (Spring):** RFID & GS1 Wizards, Installer updates, Graphic pick lists, Pipemarker consolidation & ISO 20560 support.
  - **F27 Q1 (Fall):** Scan and Print & Data Automation enhancements, scanner settings management, Layout pack reviews, SAP plugin evaluation, Anchor point & Variable kickoff; Project Radius/11 first printer launches.
  - **F27 Q4:** Nimbus Announcement.
  - **F28 Q2:** **Nimbus Launch Target**, followed by a 2–3 year BWS dev & support wind-down and **F29 & Beyond** integration into the Brady SSO Hub.
- **Phase 3 (Gate 3 Prep) Testing Overview:**
  - **Budget Request:** **$50,000** internal spend.
  - **Duration / Milestone:** Deliver prototype in **April**.
  - **Key Activities:** Develop PRD(s), Project Budget, WBS & resource plan, Prepare Gate 3 review, International Coordination, complete all invention & platform elements before Gate 3, high-risk requirement development, and Proof of Concept Web Editor for customer feedback.
- **Expected Full Project Costs (for future NPV):**
  - **Development:** 12-month development, team of 4 — **~$1.3M** (internal resource cost).
  - **Ongoing Hosting (once live):** **$1,500/month** (external spend).
  - **Additional External Spend:** None currently planned (subject to MRD/PRD certification requirements).

---

## Product Pricing Models (Subject to Customer Feedback)

- **New Concept – Software Maintenance:** Provides access to software updates and creates a recurring revenue stream to offset ongoing development costs.
- **Cloud Subscription (includes maintenance):**
  - `$150/year`: 1–4 users
  - `$250/year`: 5–10 users
  - `$325/year`: 11–15 users
  - `$375/year`: 16–20 users
  - `$500/year`: Unlimited users
  - *(Could be bundled with printer kits)*
- **Perpetual License – On-Prem (per PC):**
  - `$400/license` (or `$450/license` + 1 year maintenance; standalone maintenance `$100/year`).
- **Free Version:** Needs validation; likely an on-prem variation with an "MVP" core feature set (text, barcodes, shapes, graphics) while premium features (import, wizards) are paid.
- **Migration Plan:**
  - Customers purchasing/receiving BWS "Pro" within 1 year of Nimbus launch get a choice of 2 years free subscription OR 1 Perpetual license + 1 year maintenance.
  - Existing customers receive 50% off Perpetual license + 1 year maintenance, OR 2-year subscription for the price of 1 year.

---

## Opportunities & Risks

- **Competition:** Many printer OEM tools are dated, whereas BWS's ease of use and regular updates differentiate it; however, competitors like DuraLabel (*LabelForge Pro*) offer free compliance-focused software (OSHA, ANSI/ASME, NFPA, Arc Flash, GHS).
- **Distribution:** Subscriptions create recurring revenue for distributors and Brady, but require careful incentive design without overly complex revenue sharing (leveraging Link360 best practices). Customer self-service account creation is preferred to avoid OPS bottlenecks.
- **Target Market:** First-to-market opportunity for AI design assistant and expansion into macOS/Linux (lab and education verticals). Risks include negative customer reaction to new pricing and slow cloud adoption.
- **Gov / Regulatory:** Cloud deployments may require specific security certifications that could be difficult to obtain for regulated customers.
