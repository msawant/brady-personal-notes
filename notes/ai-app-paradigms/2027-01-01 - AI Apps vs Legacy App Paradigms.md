---
created: 2027-01-01 08:05
last_updated: 2027-01-01
project: AI Apps vs Legacy App Paradigms
status: active-brainstorm
tags:
  - brainstorm
  - discovery
  - findings
  - research
  - insights
  - sw-pm
  - agentic-ai
---

# AI-Native & Agentic Apps vs. Legacy Software Paradigms — SW PM PoV & Research Log

> [!ABSTRACT] Purpose of This Living Note
> Build an evidence-backed, executive-ready **Software Product Management Point of View (PoV)** on how software applications, UX surfaces, system architectures, moats, monetization, and the PM craft itself evolve from **Legacy Deterministic Software** to **AI-Native & Agentic Paradigms**—stress-tested against real B2B enterprise and physical-world constraints.

## Executive Session Summary & Resume State (2027-01-01)

- **Core Thesis Locked So Far:**
  1. **3-Stage Evolutionary Horizon:** Manage the bridge from `Legacy Deterministic Apps` -> `Hybrid / Agent-Ready Bridge (2027–2028)` -> `AI-Native / Agent-First Systems (2029+)`. Full replacement of complex enterprise apps takes **5+ years** (Deloitte), *but* **35% of narrow point-SaaS tools** face absorption/replacement by 2030 (Gartner).
  2. **The Bimodal UX Surface:** Synthesizes **Nadella/Nielsen** (*intent-based outcome specification & headless multi-repo orchestration*) with **Karpathy** (*"Iron Man suits," high-bandwidth visual verification GUIs, and Autonomy Sliders*) and **Deloitte** (*Personalized, Conversational, and Diagnostic UI*). Products split into a **Human Visual Verification & Diagnostic Canvas** + a **Headless `MCP` / B2A Protocol** (proven by Figma, Stripe, and Cursor).
  3. **The Dual-Core Architectural Moat:** As code generation approaches zero cost, durable moats concentrate beneath the probabilistic AI layer in **Core 1 (`Proprietary System of Context`)** + **Core 2 (`Deterministic Domain & Physical Execution Engine`)**—demonstrated via **Brady Workstation (`Panel DC-04` / EPLAN -> Workspace Hub Fleet State + Deterministic Media Physics/Print Engine)**.
  4. **Post-Seat Monetization:** Countering the "Seat Apocalypse" via **Outcome Pricing** (`CAMP`-qualified, e.g., Intercom Fin at \$0.99/resolution), **Hybrid Base + Credits** (e.g., Salesforce Agentforce Flex Credits), **Headless B2A `MCP` Metering**, and **Ecosystem / Physical Consumables Pull-Through**.
- **Next Branches Ready to Resume (`/grill-me`):**
  - **Branch 4:** *Trust, Determinism & Enterprise Governance* (deterministic commit gates, Diagnostic UI audit trails, multi-vendor attribution, and Mode 1 Zero-Egress Air-Gap / `CMMC 2.0` sovereign runtimes).
  - **Branch 6:** *The Future SW PM Craft & Operating Model* (how discovery, PRDs, user stories, evals, and triad rituals evolve).

---

## Source Credibility Rubric

Every external citation and reviewed web link in this PoV is tagged with a 4-tier credibility indicator to distinguish boardroom-grade proof from directional commentary:

| Badge | Credibility Tier | Definition & When to Cite |
| :--- | :--- | :--- |
| `🟢 Tier 1` | **Primary / Canonical** | First-party technical/commercial documentation, foundational HCI research, or direct primary transcripts/talks from category-defining builders and executives. *Safe to cite directly in Level 1–3 business cases.* |
| `🔵 Tier 2` | **Empirical / Institutional** | Multi-company benchmark datasets, institutional venture research (Sequoia, Bessemer, OpenView), or enterprise analyst synthesis citing named primary sources. *Strong for TAM, pricing, and adoption trade-offs.* |
| `🟡 Tier 3` | **Practitioner / Trade Synthesis** | Secondary tech journalism, blog syntheses of primary talks, or single-vendor case studies without audited benchmarks. *Useful for directional framing; pair with Tier 1/2 proof.* |
| `⚪ Tier 4` | **Speculative / Opinion** | Unverified social commentary, vendor marketing claims, or early hypotheses lacking production validation. *Use only as contrarian thought-starters.* |

---

## 6-Branch Inquisition Map (Brainstorm Structure)

1. **Branch 1: Lens & Evolutionary Horizon** *(Captured)* — Dual-lens framing across a 3-stage continuum (`Legacy Deterministic` -> `Hybrid / Agent-Ready Bridge` -> `AI-Native / Agent-First`).
2. **Branch 2: Interaction & UX Paradigm** *(Captured — Refining)* — From procedural menus/canvases to the **Bimodal Surface** (Human High-Bandwidth Verification GUI + Headless `MCP` Protocol).
3. **Branch 3: Architecture, State & Defensible Moats** *(Captured)* — The **Dual-Core Moat** (`System of Context` + `Deterministic Domain & Execution Engine`), countering Deloitte's "zero-cost code" & Gartner's 35% point-SaaS replacement risk; applied to **Brady Workstation (BWS)**.
4. **Branch 4: Trust, Determinism & Enterprise Governance** *(In Progress)* — Diagnostic UI, evals, autonomy sliders, multi-agent observability, air-gap/sovereign execution, and zero-defect physical constraints.
5. **Branch 5: Monetization & Value Capture** *(Core Models Captured — Refining)* — Post-seat economics: Outcome pricing, Hybrid credits, B2A protocol metering, and Ecosystem/Physical pull-through.
6. **Branch 6: The Future SW PM Craft & Operating Model** *(Pending)* — How discovery, PRDs/user stories, triad roles, and KPIs mutate from deterministic UI flows to agentic systems.

---

## Branch 1: Strategic Lens & 3-Stage Evolutionary Continuum

- **Anchor Lens:** First-principles SW PM thesis across the software industry, stress-tested against B2B enterprise, compliance, and physical-hardware constraints.
- **Engineering Baseline (Google / ADK Shift) vs. Strategic PM Elevation:**
  - *UI-First -> Intent-First* (elevated to **Bimodal Surfaces** so spatial/precision verification isn't lost in chat).
  - *Hardcoded `if/else` Flows -> Tool Calling* (elevated to **Programmatic Domain Contracts & Headless `MCP` Distribution**).
  - *Exact Outputs -> Guardrails & Evals* (elevated to **Autonomy Sliders, Pre-Flight Sandboxes & Enterprise Auditability**).
  - *Single Monolith -> Multi-Agent Routing* (elevated to **Cross-Repo Orchestration vs. System-of-Record Ownership**).
- **3-Stage Horizon:**
  1. **Stage 1 — Legacy Deterministic App:** Human-operated GUI + hardcoded workflows + siloed CRUD database.
  2. **Stage 2 — Hybrid / Agent-Ready Bridge (2027–2028):** Embedded copilot workflows + headless `MCP`/API exposure + human-in-the-loop visual verification over existing engines.
  3. **Stage 3 — AI-Native / Agent-First System (2029+):** Intent-specified orchestration, generative/ephemeral review surfaces, autonomous background execution, and deterministic safety/compliance cores.
  - **Enterprise Adoption Velocity Check (Deloitte 2026 TMT Predictions):** While up to 75% of enterprises are projected to invest in agentic AI in 2026 (and up to 50% will allocate >50% of digital transformation budgets to AI automation), full replacement of complex enterprise apps will take **5+ years** due to workflow depth and operating-model inertia—even as **Gartner predicts 35% of narrow point-product SaaS tools will be replaced or absorbed into larger agent ecosystems by 2030** ([Deloitte TMT 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html) `🔵 Tier 2`).

---

## Branch 2: Interaction & UX Paradigm — The "Bimodal Surface" Synthesis

### The KOL Dialectic: Why Neither "Pure CRUD" Nor "Pure Chat" Wins

1. **Thesis A — Collapse of Procedural UI & Siloed CRUD:**
   - **Jakob Nielsen (*NN/g*):** Identifies AI as computing's **3rd UI Paradigm — *Intent-Based Outcome Specification*** (following Batch Processing and 60 years of Command-Based GUIs). The user flips from procedural *operator* to outcome *supervisor* ([NN/g](https://www.nngroup.com/articles/ai-paradigm/) `🟢 Tier 1`).
   - **Satya Nadella (*BG2 Podcast*):** Argues traditional business applications are *"essentially CRUD databases with a bunch of business logic,"* predicting app silos will collapse as logic migrates into **multi-repo AI agents** operating across backends directly ([BG2 Primary Interview](https://www.youtube.com/watch?v=9NtsnzRFJ_o) `🟢 Tier 1`; [CIO Analysis](https://www.cio.com/article/4028997/will-ai-agents-eat-the-saas-market-experts-are-split.html) `🔵 Tier 2`).
2. **Thesis B — Software 3.0, Visual Bandwidth & Partial Autonomy:**
   - **Andrej Karpathy (*YC AI Startup School*):** Defines **Software 3.0** (natural-language prompts programming LLMs alongside Software 1.0 code and 2.0 weights), but warns that LLMs exhibit **"jagged intelligence."** Advocates building **"Iron Man suits, not autonomous robots"** around two UX primitives ([YC Library](https://www.ycombinator.com/library/MW-andrej-karpathy-software-is-changing-again) `🟢 Tier 1`; [Keynote Video](https://www.youtube.com/watch?v=H3J3X7SphLs) `🟢 Tier 1`):
     - **High-Bandwidth Application GUIs:** Text chat is low-bandwidth for human review; visual diffs, spatial canvases, and pre-flight overlays drastically compress the **Generation–Verification Loop**.
     - **The Autonomy Slider:** Allowing users to dial agency dynamically from inline assist to scoped batch drafts to background execution.

> [!IMPORTANT] Core SW PM PoV — The Bimodal Surface
> Nadella is right about **upstream machine-to-machine execution** (agents don't click menus; they call headless tools). Karpathy is right about **human verification** (humans cannot safely audit complex spatial, financial, or physical outputs in text chat). **Deloitte (2026)** reinforces this by predicting agent UIs must become **Personalized/Proactive, Conversational, and Diagnostic** (*transparency, explainability, reversibility, and auditability*) alongside multi-vendor **"Control Centers"** ([Deloitte TMT 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html) `🔵 Tier 2`). Future category leaders split into **two synchronized surfaces over one deterministic domain engine**:
> 1. **Human Surface:** High-bandwidth visual verification, diagnostic & exception-handling GUI ("Iron Man suit").
> 2. **Agent Surface:** Zero-UI headless protocol (`MCP` / SDKs) where third-party orchestrators invoke your domain engine directly (**B2A — Business-to-Agent**).

### Production Examples of the Bimodal Surface

| Product / Domain | Surface 1: Human High-Bandwidth GUI | Surface 2: Headless Agent Surface (`MCP` / API) | Strategic Moat Created |
| :--- | :--- | :--- | :--- |
| **Figma** | Infinite direct-manipulation vector canvas for spatial design and visual critique. | **Dev Mode MCP Server** (`mcp.figma.com`) exposes tokens, auto-layout, and `Code Connect` rules to `Claude Code`/`Cursor`, plus canvas write-back ([Figma Docs](https://help.figma.com/hc/en-us/articles/32132100833559-Get-started-with-the-Figma-MCP-server) `🟢 Tier 1`). | Evolves design systems from human reference guides into **enforceable programmatic contracts**. |
| **Stripe** | CFO/Ops console for disputes, risk policies, audit logs, and revenue analytics. | **Hosted Stripe MCP Server** (`https://mcp.stripe.com`) with OAuth lets agents manage products, checkout links, and billing meters headlessly ([Stripe Docs](https://docs.stripe.com/mcp) `🟢 Tier 1`). | Captures agent-driven transactions headlessly while remaining the governed financial system of record. |
| **Cursor / AI IDEs** | Multi-file AST visual diffs, inline `Tab` completion, and explicit **Autonomy Slider**. | CLI/webhook background agents triggered from Slack, Linear, or GitHub PRs that run tests and return review-ready diffs. | Compresses human verification time while offloading multi-file mechanical execution. |
| **Industrial / Physical Analog** *(CAD/SDS-to-Print)* | **Visual Pre-Flight & Compliance Canvas:** Shows physical geometry, truncation alerts, `GHS`/`MIL-STD-130` badges, and print/laser preview for rapid batch approval. | **Headless Design/Print MCP Server:** Upstream EPLAN, ERP, or PLM agents submit BOMs/SDS files and receive validated print jobs with zero desktop app launch. | Eliminates manual data re-entry without risking physical scrap, rework, or compliance violations. |

---

## Branch 5 (Early Deep-Dive): Post-Seat Monetization Models

When 10 humans + agents do the work of 50—or external agents invoke capabilities headlessly via `MCP`—pure seat licensing hits the **"Seat Apocalypse"** (Kyle Poyar). **Maxio (2025)** reports **83% of AI-native SaaS vendors** already use usage-based models, and **Gartner** projects **at least 40% of enterprise SaaS spend will shift to usage-, agent-, or outcome-based pricing by 2030**—though **Deloitte** warns that **multi-vendor attribution** (proving which vendor's agent drove an outcome in a multi-agent chain) makes pure outcome contracts legally and operationally complex ([Deloitte TMT 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html) `🔵 Tier 2`). Four commercial models replace pure seats:

1. **Outcome-Based Pricing ("Service-as-a-Software"):**
   - **Mechanism:** Charge per verified completed job rather than software logins, shifting TAM from the **IT Software Budget** into the **Labor / Operations Budget**.
   - **Benchmarks:** **Bret Taylor (Sierra)** & **Sequoia Capital** ([Sequoia Podcast](https://sequoiacap.com/podcast/training-data-bret-taylor) `🟢 Tier 1`); **Intercom Fin** at **\$0.99 per resolved conversation** (\$0 if escalated to a human, capped once per conversation; \$1.99 for voice) ([Intercom Official Spec](https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-outcomes) `🟢 Tier 1`).
   - **Constraint (CAMP Test):** Requires outcomes that are **C**onsistent, **A**ttributable, **M**easurable, and **P**redictable ([Pricing Synthesis](https://userpilot.com/blog/saas-pricing-models/) `🟡 Tier 3`).
2. **Hybrid Pricing (System-of-Trust Base + Metered Credits):**
   - **Mechanism:** Base platform subscription (identity/SSO, RBAC, governance, audit logs, shared asset hub) + metered action/workflow credits to protect gross margins against variable LLM inference.
   - **Benchmark:** **Salesforce Agentforce** evolving from flat \$2/conversation fees to **Flex Credits + Enterprise Tiers** to give CFOs budget predictability ([Pricing Synthesis](https://userpilot.com/blog/saas-pricing-models/) `🟡 Tier 3`).
3. **Headless B2A ("Business-to-Agent") Protocol Metering:**
   - **Mechanism:** Meter OAuth-authenticated `MCP`/API tool executions at the gateway (per schematic/SDS parsed, per compliance check, per compiled job) via infrastructure like Stripe Billing Meters ([Stripe MCP Docs](https://docs.stripe.com/mcp) `🟢 Tier 1`).
4. **Ecosystem & Physical Pull-Through ("Frictionless Agent Wedge -> Paid Endpoint"):**
   - **Mechanism:** Price the intent/`MCP` layer for maximum adoption so third-party orchestrators default to your domain engine, monetizing downstream via **proprietary consumables/media specification, certified hardware/laser execution, and air-gapped enterprise governance**.

---

## Branch 3: Architecture, State & The "Dual-Core Moat"

### The Existential Threat: Zero-Cost Code & Point-SaaS Absorption
Deloitte's 2026 TMT report highlights two acute architectural threats to software vendors ([Deloitte TMT 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html) `🔵 Tier 2`):
1. **Zero-Cost Code Competition:** As GenAI pushes the cost of writing application code and CRUD UIs toward zero, vendors compete not only against AI-native startups, **but against enterprise customers building their own internal workflows**.
2. **Point-Tool Absorption (Gartner 35% Rule):** Standalone tools that only wrap forms/menus around simple logic will be absorbed into upstream orchestrators by 2030.

### The Architectural Answer: The Dual-Core Moat
When frontier LLMs (`Claude`, `Gemini`, `GPT`) are rented commodities and UI code is cheap, durable software defensibility concentrates in **two non-commoditizable cores** beneath the probabilistic AI orchestration layer:

```mermaid
flowchart TD
    subgraph Surfaces["Bimodal Consumption Surfaces"]
        H["Human Surface: High-Bandwidth Diagnostic & Pre-Flight GUI"]
        A["Headless Agent Surface: MCP Server / B2A SDKs (EPLAN, ERP, Claude)"]
    end

    subgraph AI["Probabilistic Intelligence & Orchestration Layer"]
        O["Intent Parsing, Multimodal Extraction (CAD/PDF/SDS) & Sub-Agent Routing"]
    end

    subgraph Moat["THE DUAL-CORE MOAT (Non-Commoditizable Value)"]
        C1["CORE 1: Proprietary System of Context\nAsset Hierarchy, Live Fleet/Media State,\nOrg Standards, Audit & Digital Twin Lineage"]
        C2["CORE 2: Deterministic Domain & Execution Engine\nMaterial Physics, Regulatory Math (GHS/MIL-STD),\nSub-mm Rendering, Bi-Directional Hardware/Laser Control"]
    end

    H --> O
    A --> O
    O <--> C1
    O <--> C2
    C1 <--> C2
```

- **Core 1 — Proprietary System of Context ("What Generic Agents Don't Know"):** Dynamic, domain-specific state, asset hierarchies, live device/environment telemetry, tacit organizational standards, and historical human overrides.
- **Core 2 — Deterministic Domain & Execution Engine ("What Probabilistic LLMs Cannot Safely Guess"):** Exact physics, geometry, regulatory compliance rules, cryptographic/InfoSec enforcement, and physical hardware/API actuation where a 95% probabilistic guess causes real-world failure.

### Concrete Application: The Dual-Core Moat in Brady Workstation (BWS)
*Question: If code approaches zero cost, why wouldn't an electrical panel builder or EPLAN AI agent just ask an LLM to read a schematic PDF and generate a printable PDF of wire labels—bypassing BWS completely?*

Consider a panel shop generating **240 paired source/destination wire labels** from an EPLAN schematic (`Panel DC-04`):
- **Why a Generic LLM / DIY Script Fails:** An LLM can extract wire IDs from a PDF, *but* in the physical shop floor, "95% right" means clipped text across die-cut perforations, picking vinyl that fails `UL`/`MIL-STD-130` heat ratings, un-scannable barcodes on curved heat-shrink sleeves (`ISO 29158` failure), or wasted \$120 media rolls because the wrong cartridge is loaded in Bay 3.
- **How BWS's Dual-Core Moat Captures & Compounds Value:**
  1. **Probabilistic AI Layer (Commodity Accelerator):** Parses messy PDF schematics, handwritten safety notes, or SDS sheets and maps unstructured fields into structured job intent (replacing manual Watch Folder / WebSocket field mapping in legacy LMDA).
  2. **Core 1 — BWS System of Context (Workspace Hub + Fleet State):**
     - **Asset Graph:** Knows `Panel DC-04` belongs to Customer X, Project Y, and tracks which wire revisions were already printed vs. modified.
     - **Live Fleet & Smart-Cell Telemetry:** Knows via bi-directional printer telemetry that Shop Bay 3's `i7500` currently holds a `B-427` 1.0"x2.5" self-laminating vinyl roll with 310 labels remaining (while Bay 1's `M611` has `B-342` PermaSleeve loaded).
     - **Tacit Customer Standards:** Applies the shop's locked `ANSI/TIA-606-D` wrap formatting and logs serialized `IUID` / Digital Product Passport (`DPP`) lineage automatically.
  3. **Core 2 — BWS Deterministic Print, Physics & Compliance Engine:**
     - **Material Physics & SKU Math:** Deterministically calculates wire outer diameter (`14 AWG` vs `6 AWG`) against self-laminating tail wrap length and shrink ratios—flagging 3 oversized wires *before* printing and recommending the exact Brady part number.
     - **Sub-Millimeter Rendering & Regulatory Validation:** Enforces exact printable-zone geometry, `GHS` pictogram proportion rules, and `MIL-STD-130` syntax with 100.00% determinism.
     - **Governed Physical Actuation:** Executes smart-cell cartridge calibration, cutter/peeler sequencing, inline laser trajectories, and `IPPS (631)` / `Mode 1 Zero-Egress Air-Gap` InfoSec controls.
- **Strategic Payoff:** Having **Core 2 alone** (legacy BWS) risks getting commoditized into a dumb Windows print driver behind someone else's workflow tool. Having **AI alone** (a startup wrapper) fails physical shop-floor reality. Locking **Core 1 + Core 2** together behind an open **BWS MCP Server + Visual Pre-Flight GUI** turns every external AI agent (`EPLAN`, `Claude`, `SAP Joule`) into an automated funnel that specs Brady consumables and printers.

---

## Open Branches to Resolve Next

### Branch 4: Trust, Determinism & Enterprise Governance
- *To be populated via `/grill-me` inquiry and link reviews.*

### Branch 6: The Future SW PM Craft & Operating Model
- *To be populated via `/grill-me` inquiry and link reviews.*

---

## Master Citation & Link Review Ledger

| # | Source & Link | Author / Org | Credibility | Core Thesis & Business-Case Utility | Added Via |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [Software Is Changing (Again)](https://www.ycombinator.com/library/MW-andrej-karpathy-software-is-changing-again) ([Video](https://www.youtube.com/watch?v=H3J3X7SphLs)) | Andrej Karpathy / Y Combinator | `🟢 Tier 1` | Defines Software 1.0/2.0/3.0, "jagged intelligence," "Iron Man suits," high-bandwidth verification GUIs, and the Autonomy Slider. | Agent Research |
| 2 | [AI: First New UI Paradigm in 60 Years](https://www.nngroup.com/articles/ai-paradigm/) | Jakob Nielsen / NN/g | `🟢 Tier 1` | Establishes Computing's 3rd UI Paradigm (*Intent-Based Outcome Specification*) vs. Command-Based GUIs; user shifts from operator to supervisor. | Agent Research |
| 3 | [Satya Nadella on BG2 Podcast](https://www.youtube.com/watch?v=9NtsnzRFJ_o) | Satya Nadella / BG2 Pod | `🟢 Tier 1` | Primary thesis that SaaS apps are "CRUD + business logic" and business logic is migrating up into multi-repo AI agents. | Agent Research |
| 4 | [Will AI Agents Eat the SaaS Market?](https://www.cio.com/article/4028997/will-ai-agents-eat-the-saas-market-experts-are-split.html) | CIO.com | `🔵 Tier 2` | Balanced enterprise CIO counter-analysis on where Nadella's "collapse of SaaS" holds vs. where deterministic systems of record endure. | Agent Research |
| 5 | [Bret Taylor on Service-as-a-Software](https://sequoiacap.com/podcast/training-data-bret-taylor) | Bret Taylor / Sequoia Capital | `🟢 Tier 1` | Primary commercial thesis for shifting from per-seat productivity tools (IT budget) to outcome-priced autonomous labor (operations budget). | Agent Research |
| 6 | [Fin AI Agent Outcomes & Pricing Rules](https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-outcomes) | Intercom | `🟢 Tier 1` | Concrete commercial contract spec for \$0.99/resolution (\$1.99 voice) outcome pricing, resolution criteria, and per-conversation billing caps. | Agent Research |
| 7 | [Get Started with the Figma MCP Server](https://help.figma.com/hc/en-us/articles/32132100833559-Get-started-with-the-Figma-MCP-server) | Figma | `🟢 Tier 1` | Archetype of a Bimodal Surface: visual canvas for humans + Dev Mode `MCP` server turning design tokens/components into agent contracts. | Agent Research |
| 8 | [Stripe Model Context Protocol (MCP)](https://docs.stripe.com/mcp) ([GitHub](https://github.com/mcp/com.stripe/mcp)) | Stripe | `🟢 Tier 1` | Archetype of headless B2A commerce & usage metering (`https://mcp.stripe.com` with OAuth + Stripe Billing Meters). | Agent Research |
| 9 | [SaaS & AI Pricing Models Breakdown (Kyle Poyar / CAMP)](https://userpilot.com/blog/saas-pricing-models/) | Userpilot (citing Kyle Poyar / OpenView) | `🟡 Tier 3` | Synthesizes the "Seat Apocalypse," rise of Hybrid base + credit models (Salesforce Agentforce), and Poyar's CAMP test for outcome pricing. | Agent Research |
| 10 | [SaaS Meets AI Agents: TMT Predictions 2026](https://www.deloitte.com/us/en/insights/industry/technology/technology-media-and-telecom-predictions/2026/saas-ai-agents.html) | Deloitte Center for TMT (citing Gartner & Maxio) | `🔵 Tier 2` | Institutional benchmarks: up to 75% of firms investing in agentic AI in 2026 (\$700M avg AI automation spend at \$13B firms); 5+ yr horizon to replace core SaaS vs. Gartner's 35% point-SaaS replacement & 40% outcome/usage spend by 2030; Maxio 83% AI-SaaS usage pricing; Diagnostic UI & zero-cost code DIY threat. | User Link |
