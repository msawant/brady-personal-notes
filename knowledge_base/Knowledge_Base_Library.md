# Knowledge Base Master Library Index

Welcome to the central Knowledge Base library. This directory serves as a structured repository for technical guides, hardware/firmware references, symbology specifications, engineering guidelines, and industry standards.

---

## 📚 Categorized Repositories

### 🏷️ 1. Barcodes & Identification Standards (`/knowledge_base/barcodes/`)

| Document / Asset | Format | Summary & Purpose | Direct Link |
| :--- | :--- | :--- | :--- |
| **Barcode Symbology Knowledgebase** | Markdown Table | Quick reference guide for 1D/linear symbologies (Codabar, Code 39/93, Code 128, EAN, HIBC, ITF, ITF-14, UPC-A/E) with standard use cases, industries, pros/cons, and reference links. | [Open Guide](file:///g:/My%20Drive/personal_notes/knowledge_base/barcodes/Barcode_Symbology_Knowledgebase.md) |
| **Keyence Barcode Handbook (Basic Knowledge)** | PDF Source (70 pages) | Comprehensive engineering and selection handbook covering barcode structure, quiet zones, narrow/wide element ratios, EAN/UPC, ITF-14, Code 39, Codabar, Code 128, GS1-128, length formulas, and check digit algorithms. | [Open Source PDF](file:///g:/My%20Drive/personal_notes/knowledge_base/barcodes/Keyence_Barcode_Handbook_Basic_Knowledge.pdf) |
| **Keyence Barcode Handbook Summary** | Markdown Summary | Executive chapter-by-chapter breakdown and reference formulas from the Keyence Barcode Handbook. | [Open Summary](file:///g:/My%20Drive/personal_notes/knowledge_base/barcodes/Keyence_Barcode_Handbook_Summary.md) |

### 🛡️ 2. Competitive Intelligence & Market Strategy (`/knowledge_base/competitive_intelligence/`)

| Document / Asset | Format | Summary & Purpose | Direct Link |
| :--- | :--- | :--- | :--- |
| **TEKLYNX Software Portfolio Analysis** | Markdown Report | Comprehensive technical, licensing, USD pricing, and competitive strategy analysis across all 6 TEKLYNX products (`LABEL MATRIX`, `LABELVIEW`, `CODESOFT`, `SENTINEL`, `LABEL ARCHIVE`, `TEKLYNX CENTRAL`) with Brady Workstation, Link360, Loftware/BarTender, and Eaton laser positioning. | [Open Report](file:///g:/My%20Drive/personal_notes/knowledge_base/competitive_intelligence/TEKLYNX_Portfolio_Analysis.md) |

### 🔒 3. Cybersecurity, Regulatory Compliance & A&D Standards (`/knowledge_base/cybersecurity/`)

| Document / Asset | Format | Summary & Purpose | Direct Link |
| :--- | :--- | :--- | :--- |
| **Brady Cybersecurity MRD & PRD Requirements Specification (Master 40-Req Table)** | Standalone MRD/PRD Spec + Glossary | Complete **40-requirement** Marketing Requirements (MRD) and Product/Technical Requirements (PRD) specification across 8 pillars mapped to **NIST CSF 2.0 (`Govern/Identify/Protect/Detect/Respond/Recover`)**, including Deployment Modes, 802.1X/WPA3-192, FIPS 140-3 & SCEP, STIG Hardening, CUI RAM Volatility, Secure Updates/SBOM/Syslog, NDAA/TAA/CRA Supply Chain, and Programmatic Security Provisioning / Posture Wizard / NIST 800-88 Onsite Decommissioning + Glossary. | [Open MRD/PRD Spec](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Brady_Cybersecurity_MRD_PRD_Requirements_Specification.md) |
| **Brady Cybersecurity MRD/PRD Framework & Autonomous Research Plan** | Master Framework & ADO Stories + Glossary | Master dual-deliverable cybersecurity framework, Ezurio USB Wi-Fi dongle architectural evaluation, NIST CSF 2.0 & Brady Legacy-to-Modern Fleet Refresh Matrix, 4-package Customer InfoSec & Lab Intake Dossier overview, standardized **Azure DevOps (ADO) Feature & 5 Step-Value User Stories (`1.1`–`1.5`)**, and Glossary. | [Open Master Framework](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Cybersecurity_MRD_PRD_Framework_and_Research_Plan.md) |
| **Phase 2 Executed Research Report: Zebra PrintSecure & SGD/ZPL Provisioning Telemetry** | Phase 2 Research Report & SGD Crosswalk + Glossary | Executed 4-track forensic teardown of Zebra's Government Security E-Book, 9 Measures Infographic, White Paper, and raw ZPL/SGD (`! U1 setvar`/`getvar`, `~PM`, `device.protected_mode`, `device.allow_firmware_downloads`) scripts; includes a **39-Command Zebra SGD $\leftrightarrow$ Brady JSON/REST Parameter Crosswalk**, Security Assessment Wizard & NIST 800-88 Onsite Decommissioning specs, Legacy-to-Modern Upgrade Matrix, and Glossary. | [Open Phase 2 Report](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Phase2_Zebra_PrintSecure_and_SGD_Research_Enhancement_Plan.md) |
| **Track 1: Ezurio USB Hardware & NIST FIPS 140-3 Architecture Deep-Dive** | Technical Dossier + Glossary | Complete SKU/silicon comparison (`Sterling-LWB5+ 450-00137`, `Summit 60 ST60-2230C-UU`, `Sona NX611/IF573`), active NIST CMVP FIPS 140-3 Level 1 certificates (`#5090`, `#5054`, `#4985`, `#5586`), `swcrypto=1` hardware crypto bypass, Yocto/Linux kernel & `udev` `VID:PID` whitelisting rules, Zebra SGD-to-Linux kernel enforcement crosswalk, SCIF hot-unplug teardown, NDAA 889 / TAA Taiwan COO audit, and 43-term Glossary. | [Open Track 1 Dossier](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track1_Ezurio_Hardware_and_FIPS_Architecture_Deep_Dive.md) |
| **Track 2A: EU RED Cyber (`EN 18031-1`), EU CRA, & UK PSTI Regulatory Workbook** | Regulatory Workbook & Lab Intake Kit + Glossary | Clause-by-clause mapping of all 11 mechanism families (`28 normative sub-clauses`) of `EN 18031-1:2024` (including Phase 2 Protected Mode, port zeroing, & NIST 800-88 alignment), OJEU `Decision (EU) 2025/138` Module A self-declaration rules, pre-completed Eurofins/Element Lab Intake Form & Asset Risk Analysis (`Package D`), EU CRA (`2024/2847`) 2026/2027 transition playbook, UK PSTI Statement of Compliance template, and 37-term Glossary. | [Open Track 2A Workbook](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track2A_EU_RED_Cyber_EN18031_and_CRA_Workbook.md) |
| **Track 2B: A&D Network Admission, DISA STIGs, & Competitor Security Benchmark** | 38-Point Benchmark & Network Admission Kit + Glossary | **38-point competitive teardown** against `Zebra PrintSecure`, `Honeywell PM45/PX940`, and `SATO CL4NX Plus`; forensic analysis of Zebra SGD scripts vs. Brady `TCP 9243` JSON-TLS provisioning payload; DISA MFD/Printer & Wireless STIG (Cat I/II/III) and CMMC 2.0 mappings; `Package A` Customer Network Admission Kit (DoDI 8551.01 PPSM table, Zero-Egress DFDs, and turnkey Cisco ISE 3.x / Aruba ClearPass 6.11+ 802.1X EAP-TLS + SCEP recipe), and 30-term Glossary. | [Open Track 2B Dossier](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track2B_AD_Network_Admission_STIG_and_Competitor_Benchmark.md) |
| **Track 3: Customer Gatekeeper Forms, Lockheed Exostar CCRA, SBOM/VEX, & Supply Chain Kit** | Customer Templates & 32-Q Answer Key + Glossary | **32-question pre-completed Lockheed Martin Exostar `CCRA` & ISSM Answer Key** (including NIST 800-88 Onsite Decommissioning & Ingress IP Firewall), valid **CycloneDX v1.5 JSON SBOM** & **OASIS CSAF 2.0 VEX** templates, **Brady PSIRT & EU CRA Article 14 Policy** (`Package B`), ready-to-sign **NDAA Section 889**, **TAA (`FAR 52.225-6`)**, and **NIST CMVP FIPS 140-3** customer attestation certificates (`Package C`), and 34-term Glossary. | [Open Track 3 Kit](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track3_Customer_Gatekeeper_Forms_Exostar_SBOM_and_Supply_Chain_Kit.md) |

### 🏢 4. Data Center Infrastructure, TIA-606-C & Fiber Optic Standards (`/notes/datacenter/`)

| Document / Asset | Format | Summary & Purpose | Direct Link |
| :--- | :--- | :--- | :--- |
| **Datacenter Knowledge Library (Dedicated Sub-Index)** | Local Master Index | Centralized directory organizing all data center standards, TIA-606-C compliance guides, CABLExpress 15 fiber best practices, Wraptor small-diameter/halogen-free material MRDs, and contractor VoC research. | [Open Datacenter Library](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter_Knowledge_Library.md) |
| **Fiber Optic Labeling Workflows & Pain Points** | Market & Technical Research | Research on how L11 rack builders, ODMs, and contractors label fiber cables/connectors (flag vs. wrap vs. Turn-Tell), sub-2 mm adhesion/snagging/thermal pain points, AI cluster density, and ideal solution specs. | [Open Research](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Fiber%20Optic%20Labeling%20Workflows%20and%20Pain%20Points.md) |
| **Fiber Optic QA/QC Inspection & End-Face Criteria** | Technical Spec & Checklist | QA/QC acceptance criteria, IEC 61300-3-35 Zone A–D inspection limits, Insertion Loss (IL), Optical Return Loss (ORL), Bit Error Rate (BER), cleaning chemistry rules, and field turnover checklist. | [Open Guide](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Fiber%20Optic%20QA-QC%20Inspection%20and%20End-Face%20Criteria.md) |
| **Fiber Optic Cabling Installation Best Practices** | Markdown Guide | 15 best practices based on CABLExpress / TIA-942 / TIA-606-C across planning, installation execution (Velcro vs zip ties, furcations, end-face inspection), and Tier 1/2 OTDR testing with Brady product positioning. | [Open Guide](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Fiber%20Optic%20Cabling%20Installation%20Best%20Practices.md) |
| **Datacenter TIA-606-C Compliance Guide** | Comprehensive Reference | Complete TIA-606-C administration guide: Class 1–5 hierarchy, mandatory labeled components (cables, ports, racks, busbars, firestops), label materials (self-lams, flags, heat shrink), printing specs, and MTTR/ROI calculation. | [Open Guide](file:///g:/My%20Drive/personal_notes/notes/datacenter/Datacenter%20Refresh/Datacenter%20TIA-606-C%20Compliance.md) |
| **Material Requirements (Low Cost Regional Datacenters)** | Markdown MRD | Small diameter (0.8–2.0mm) and Halogen-Free (S-3209, S-3470) self-lam material requirements for Wraptor A6500 targeting AI datacenter client mandates (Quanta/Meta CY27). | [Open MRD](file:///g:/My%20Drive/personal_notes/notes/datacenter/Low%20Cost%20Regional%20Datacenters/2026-09-28%20-%20Material%20Requirements.md) |

### 🖥️ 5. Brady Workstation Software Manuals (`/knowledge_base/bws_manual/`)

| Document / Asset | Format | Summary & Purpose | Direct Link |
| :--- | :--- | :--- | :--- |
| **Brady Workstation User Manual Master Index** | Master Index + 30 Extracted Markdown Manuals | Complete offline reference extracted from all 30 local Brady Workstation `en-US` manuals (29 `.chm` help files + BNC 2.0 installation PDF), organized into 30 per-app Markdown files under `bws_manual/apps/` with an Agent Lookup Routing table for verifying official workflows, caveats, and UI terminology. | [Open Master Index](file:///g:/My%20Drive/personal_notes/knowledge_base/bws_manual/BWS_User_Manual_Master_Index.md) |

### 🧠 6. Software Product Strategy & Agentic AI Paradigms (`/notes/ai-app-paradigms/`)

| Document / Asset | Format | Summary & Purpose | Direct Link |
| :--- | :--- | :--- | :--- |
| **AI-Native & Agentic Apps vs. Legacy Software Paradigms (SW PM PoV & Research Log)** | Living Markdown PoV & Citation Ledger | Evidence-backed SW PM framework across a 6-branch inquiry map: 3-stage app continuum, **Bimodal Surface** (`Iron Man` high-bandwidth verification/diagnostic GUI + headless `MCP` protocol), **Dual-Core Moat** (`System of Context` + `Deterministic Domain Engine` illustrated on Brady Workstation `Panel DC-04` / EPLAN), post-seat monetization (`CAMP`, hybrid credits, B2A metering, consumables pull-through), and 10 credibility-graded external citations. | [Open PoV & Log](file:///g:/My%20Drive/personal_notes/notes/ai-app-paradigms/2027-01-01%20-%20AI%20Apps%20vs%20Legacy%20App%20Paradigms.md) |

<details>
<summary><strong>Curated External Reference Links & Credibility Index (10 Sources in PoV)</strong></summary>

| Source & Direct Link | Author / Org | Credibility | Description & Strategic Takeaway |
| :--- | :--- | :--- | :--- |
| [Software Is Changing (Again)](https://www.ycombinator.com/library/MW-andrej-karpathy-software-is-changing-again) ([Video](https://www.youtube.com/watch?v=H3J3X7SphLs)) | Andrej Karpathy / YC | `🟢 Tier 1` | Defines Software 1.0/2.0/3.0, LLM "jagged intelligence," "Iron Man suit" high-bandwidth verification GUIs, and the Autonomy Slider. |
| [AI: First New UI Paradigm in 60 Years](https://www.nngroup.com/articles/ai-paradigm/) | Jakob Nielsen / NN/g | `🟢 Tier 1` | Establishes Computing's 3rd UI Paradigm (*Intent-Based Outcome Specification*) vs. Command-Based GUIs; user flips from operator to supervisor. |
| [Satya Nadella on BG2 Podcast](https://www.youtube.com/watch?v=9NtsnzRFJ_o) | Satya Nadella / BG2 Pod | `🟢 Tier 1` | Primary thesis that traditional SaaS apps are "CRUD + business logic" and logic is migrating into multi-repo AI agents. |
| [SaaS Meets AI Agents: TMT Predictions 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html) | Deloitte Center for TMT | `🔵 Tier 2` | Institutional benchmarks: ~75% of firms investing in agentic AI in 2026 (\$700M avg AI automation spend at \$13B firms); 5+ yr core SaaS horizon vs. Gartner's 35% point-SaaS replacement & 40% usage/outcome spend by 2030; Maxio 83% AI-SaaS usage pricing; Diagnostic UI & zero-cost code DIY threat. |
| [Will AI Agents Eat the SaaS Market?](https://www.cio.com/article/4028997/will-ai-agents-eat-the-saas-market-experts-are-split.html) | CIO.com | `🔵 Tier 2` | Enterprise CIO counter-analysis on where Nadella's SaaS collapse holds vs. where deterministic systems of record endure. |
| [Bret Taylor on Service-as-a-Software](https://sequoiacap.com/podcast/training-data-bret-taylor) | Bret Taylor / Sequoia | `🟢 Tier 1` | Commercial thesis for shifting from seat-based productivity tools (IT budget) to outcome-priced autonomous labor (operations budget). |
| [Fin AI Agent Outcomes & Pricing Rules](https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-outcomes) | Intercom | `🟢 Tier 1` | First-party contract mechanics for \$0.99/resolution (\$1.99 voice) outcome pricing, resolution criteria, and per-conversation caps. |
| [Get Started with the Figma MCP Server](https://help.figma.com/hc/en-us/articles/32132100833559-Get-started-with-the-Figma-MCP-server) | Figma | `🟢 Tier 1` | Production Bimodal Surface archetype: spatial canvas for humans + Dev Mode `MCP` server turning design tokens/components into agent contracts. |
| [Stripe Model Context Protocol (MCP)](https://docs.stripe.com/mcp) ([GitHub](https://github.com/mcp/com.stripe/mcp)) | Stripe | `🟢 Tier 1` | Production headless B2A commerce & usage metering (`https://mcp.stripe.com` with OAuth + Stripe Billing Meters). |
| [SaaS & AI Pricing Models Breakdown (CAMP)](https://userpilot.com/blog/saas-pricing-models/) | Userpilot (Kyle Poyar data) | `🟡 Tier 3` | Synthesizes the "Seat Apocalypse," rise of Hybrid base + credit tiers (Salesforce Agentforce), and Poyar's CAMP test for outcome pricing. |

</details>

---

*Last Updated: 2027-01-01*
