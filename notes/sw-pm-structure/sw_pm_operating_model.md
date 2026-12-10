# Software Product Management Team: Operating Model & Organization Blueprint

This blueprint defines a scalable **Software Product Management (SW PM)** organization designed for a **multi-platform product portfolio** (Desktop, Cloud/Web, Mobile, and Hardware/Printer Ecosystem integration), focusing on:
1. **Team Topology & Pod Alignment**
2. **End-to-End Product Lifecycle & Operating Rituals**
3. **Backlog Hierarchy, Artifact Standardization & KPIs**

---

## 1. Multi-Platform PM Team Topology

When managing multiple software products that share underlying services, data formats, or hardware ecosystems (e.g., printers, scanners, cartridges/media), organizing strictly by app creates silos and duplicated effort. Conversely, organizing strictly by component loses sight of the end-user journey.

> [!TIP]
> **Recommended Topology: Experience Pods + Shared Platform/Ecosystem Spine**
> Align **Experience PMs** to core user/customer workflows across platforms (Desktop, Cloud, Mobile), supported by a **Platform & Ecosystem PM** function that owns shared core engines (e.g., print/rendering engine, device connectivity SDKs, identity/licensing, cloud sync).

```mermaid
flowchart TD
    HeadPM["Head of SW Product Management / Group PM"]

    subgraph ExperiencePods["Experience & Application Pods (Full-Stack PM = Strategy + PO)"]
        DesktopPM["Pod 1: Brady Workstation (BWS Desktop)<br/>(Desktop Authoring, Print Partner, Data Automation)"]
        CloudWebPM["Pod 2: Brady Link360 (Cloud / Web / Mobile)<br/>(LOTO, Safety Compliance, Cloud Asset Mgmt)"]
        MobilePM["Pod 3: Express Labels (Mobile)<br/>(iOS/Android Field Creation & Portable Printing)"]
    end

    subgraph PlatformSpine["Shared Platform & Ecosystem Spine"]
        EcosystemPM["Pod 4: Shared Platform, Print Engine & Printer SDKs<br/>(Unified Rendering, Connectivity SDKs, Media DB, Firmware Sync)"]
    end

    subgraph CrossFunctional["Cross-Functional Triad Partners (Per Pod)"]
        UX["Product Design (UX/UI)"]
        EngLead["Engineering Lead / Architect"]
        QA["Quality / Release Lead"]
    end

    HeadPM --> DesktopPM
    HeadPM --> CloudWebPM
    HeadPM --> MobilePM
    HeadPM --> EcosystemPM

    DesktopPM -. "Core Triad" .- CrossFunctional
    CloudWebPM -. "Core Triad" .- CrossFunctional
    MobilePM -. "Core Triad" .- CrossFunctional
    EcosystemPM ==>|"Enables & Standardizes"| ExperiencePods
```

### Role Boundaries & Accountabilities (Full-Stack "Both Hats" PM Model)

Each Pod PM operates as a **Full-Stack Product Manager**, wearing both the **Strategic PM Hat (~50%)** and the **Product Owner (PO) Execution Hat (~50%)**:

| Role / Focus | Primary Horizon | Core Accountabilities | Key Counterparts |
| :--- | :--- | :--- | :--- |
| **Head of SW PM / Group PM** | 12–36 Months | Portfolio vision, cross-platform synergy across BWS/Link360/Express, resource allocation, executive & hardware-division alignment. | VP Eng, UX Director, Commercial/GTM Leads, Hardware PMs |
| **Pod 1 PM: Brady Workstation (`BWS Desktop`)** | Now–12 Months | **PM Hat (50%)**: Desktop VoC, authoring/automation roadmap, Standardized Features.<br/>**PO Hat (50%)**: Step-value User Stories, sprint refinement, AC validation. | BWS Eng Lead, UX Designer, Tech Support, PMM |
| **Pod 2 PM: Brady Link360 (`Link360`)** | Now–12 Months | **PM Hat (50%)**: EHS/LOTO compliance discovery, enterprise SaaS roadmap, Features.<br/>**PO Hat (50%)**: Web/Mobile story decomposition, sprint execution, AC sign-off. | Link360 Eng Lead, UX Designer, Enterprise Sales/CSM |
| **Pod 3 PM: Express Labels (`Express Labels`)** | Now–12 Months | **PM Hat (50%)**: Field installer VoC, mobile wizard workflows, portable printer synergy.<br/>**PO Hat (50%)**: iOS/Android vertical story slicing, sprint backlog, AC validation. | Mobile Eng Lead, UX Designer, Portable Printer PMs |
| **Pod 4 PM: Shared Platform & SDKs (`Print Engine SDK`)** | Now–18 Months | **PM Hat (50%)**: Unified rendering, printer SDK roadmap, media DB & firmware launch sync.<br/>**PO Hat (50%)**: SDK/engine story slicing (1 sprint ahead of Experience Pods) & AC validation. | Principal Architects, Firmware/Hardware Teams, Pods 1–3 PMs |

> [!TIP]
> **Full-Stack PM Capacity Guardrail (50% Discovery / 50% Delivery):** To prevent daily sprint ceremonies from crowding out customer discovery and roadmap strategy, institute protected **"No-Meeting Discovery Blocks"** twice a week (e.g., Tuesday & Thursday mornings) and ensure Engineering Leads own technical task breakdown and sprint velocity tracking.

---

## 2. End-to-End Product Lifecycle & Operating Rituals

A high-performing SW PM team operates on a **Dual-Track Agile** model: **Continuous Discovery** (validating *what* to build) runs one to two cycles ahead of **Continuous Delivery** (executing *how* to build and ship).

```mermaid
flowchart LR
    S1["1. Intake & VoC<br/>(Continuous)"] --> S2["2. Problem Discovery<br/>& Triage (Bi-Weekly)"]
    S2 --> S3["3. Solution Definition<br/>& Feature Spec (Rolling)"]
    S3 --> S4["4. Modular Story<br/>Decomposition (Sprint -1)"]
    S4 --> S5["5. Sprint Execution<br/>& Validation (2-Wk Sprints)"]
    S5 --> S6["6. Release Readiness<br/>& Outcome Review (Per Release)"]
    S6 -. "Telemetry & Feedback" .-> S1
```

### Stage-by-Stage Gate Criteria & Ownership

| Lifecycle Stage | Objective | Entry Criteria | Exit Artifacts ("Definition of Ready / Done") |
| :--- | :--- | :--- | :--- |
| **1. Intake & VoC** | Capture raw customer pain points, field requests, support escalations, and hardware dependencies in one funnel. | Raw feedback from customers, Sales, Tech Support, Telemetry, or Hardware teams. | Tagged Backlog Idea / Feedback item linked to product area and customer segment. |
| **2. Discovery & Triage** | Separate symptoms from root user pain points; size business value vs. strategic fit. | Triage review by PM. | Approved **Feature Candidate** with articulated **User Pain Point** and **User Value** (or explicitly declined/parked). |
| **3. Feature Definition** | Align the Product Triad (PM + UX + Eng Lead) on scope, UX flows, and rollup acceptance criteria. | Validated problem statement & priority score. | **Standardized Feature** (Pain Point, Value, Feature Summary, Rollup AC, Target Iteration, Product Tag, Priority 1–4) + UX Prototype. |
| **4. Story Decomposition** | Break Features into **modular, independently deployable "step-value" User Stories**. | Feature approved by Triad. | **Standardized User Stories** ready at least 1–2 sprints ahead (`Sprint -1` readiness). |
| **5. Delivery & Validation** | Build, test, and accept stories continuously within the sprint. | Stories meet Definition of Ready (DoR). | PM/PO validates every criterion in the **Acceptance Criteria** field before closing. |
| **6. Release & Outcome Review** | Ensure commercial, support, and hardware ecosystem readiness; measure post-launch adoption. | All release stories closed & regression passed. | Release Notes, Support Enablement, GTM handoff, and 30/60-day KPI check-in. |

### Core PM Operating Cadence (Rituals)

| Cadence | Ritual | Participants | Purpose & Output |
| :--- | :--- | :--- | :--- |
| **Weekly** | **PM Team Sync & Cross-Platform Alignment** (45m) | All SW PMs + Head of PM | Resolve cross-platform dependencies (e.g., template compatibility across Desktop/Cloud/Mobile, new printer launches), share VoC insights, review blockers. |
| **Bi-Weekly** | **VoC & Intake Triage** (45m) | Experience PM + Support/Field Rep + UX | Review incoming customer requests, top support drivers, and field feedback; convert validated pain points into backlog Features. |
| **Weekly / Bi-Weekly** | **Triad Discovery & Backlog Refinement** (60m) | PM + UX Designer + Eng Lead | Review upcoming Features (`N+1` / `N+2` sprints), align on *Possible Implementation Solutions*, and decompose Features into modular User Stories. |
| **Per Sprint (2 Wks)** | **Sprint Planning & Sprint Review/Demo** | PM/PO + Scrum Team (+ Stakeholders at Review) | Commit to sprint goals; demonstrate working software increment and validate Acceptance Criteria. |
| **Monthly** | **Roadmap & Release Health Check** (60m) | PMs + Eng Leadership + QA + PMM | Review target release burn-up, scope trade-offs, hardware firmware/driver sync dates, and GTM readiness. |
| **Quarterly** | **Portfolio Roadmap & OKR Planning** (Half-Day) | PM Leadership + Execs + Commercial + Hardware PMs | Lock `Now` (current quarter committed), refine `Next` (next quarter directional), and align `Later` (6–12 mo strategic themes). |

---

## 3. Backlog Hierarchy, Artifact Standards & KPIs

To keep a multi-platform backlog clean, searchable, and traceable in **Azure DevOps (`Product Management`)**, every work item must follow a strict hierarchy and standardized template.

### 3.1 Standardized Backlog Hierarchy

```mermaid
flowchart TD
    Theme["Strategic Initiative / Portfolio Theme<br/>(Horizon: 6–12 Months | Owner: Head of PM)"]
    Feature["Feature (Deliverable Capability)<br/>(Horizon: 1–3 Months / Release | Owner: Product Manager)"]
    Story1["User Story 1: Modular Step-Value Increment<br/>(Horizon: 1 Sprint | Owner: PM / PO)"]
    Story2["User Story 2: Modular Step-Value Increment<br/>(Horizon: 1 Sprint | Owner: PM / PO)"]
    Story3["User Story 3: Modular Step-Value Increment<br/>(Horizon: 1 Sprint | Owner: PM / PO)"]

    Theme --> Feature
    Feature --> Story1
    Feature --> Story2
    Feature --> Story3
```

### 3.2 Mandatory Planning Attributes (Every Feature & User Story)

Before any Feature or User Story enters active refinement or sprint planning, three planning attributes must be populated:
1. **Target Iteration / Release Version (`System.IterationPath`)**: Maps the item to a specific release vehicle or sprint (or `Backlog` if unscheduled).
2. **Application / Product Tag (`System.Tags`)**: Explicitly identifies the platform/product (e.g., `BWS Desktop`, `Link360 Cloud`, `Express Labels Mobile`, `Print Engine SDK`).
3. **Priority (`Microsoft.VSTS.Common.Priority`, `1–4`)**:
   - `1`: **Critical / Must-Have** for the target release (blocking launch, revenue, or hardware compatibility).
   - `2`: **High Value** committed target for the release cycle.
   - `3`: **Medium Value** opportunistic / stretch goal if capacity allows.
   - `4`: **Low / Future Consideration** parked in backlog.

---

### 3.3 Standardized Feature Structure

> [!IMPORTANT]
> **Consolidation Rule:** Before creating a new Feature, check for overlapping Features across the backlog. Consolidate overlapping items into a single well-structured Feature rather than scattering fragmented Features across the board.

#### Feature `Description` Field Template
* **User Pain Point**: What specific friction, limitation, or broken workflow is the user experiencing today? What happens if we don't solve it?
* **User Value**: How does solving this measurably improve the user's speed, accuracy, compliance, or experience?
* **Feature Summary**: High-level scope of the capability being delivered, key user personas, and cross-platform boundaries.

#### Feature `Acceptance Criteria` Field Template (Dedicated Field)
* Rollup end-to-end criteria that must be true for the entire Feature to be considered complete across its child User Stories (never duplicated in `Description`).

---

### 3.4 Standardized User Story Structure & "Step-Value" Decomposition

> [!IMPORTANT]
> **Modular "Step-Value" Decomposition Rule:**
> Never split User Stories by technical layer alone (e.g., *"Story 1: Build Database Table"*, *"Story 2: Build API"*, *"Story 3: Build UI"*). Instead, slice Features into **vertical, independently deployable steps** where each story delivers standalone, testable value to the user. Technical implementation ideas belong inside the story's **Possible Implementation Solution** section—not as separate implementation-only stories.

#### Example of Modular Step-Value Slicing
* *Anti-Pattern (Horizontal/Technical Slicing)*:
  * ❌ Story A: Create backend parser for printer status XML.
  * ❌ Story B: Add frontend dialog for printer errors.
* *Best Practice (Vertical Step-Value Slicing)*:
  * ✅ **Story 1 (Core Value - Local USB)**: User receives real-time out-of-media and cover-open alerts for USB-connected printers so they can resolve print halts immediately.
  * ✅ **Story 2 (Incremental Value - Networked)**: User receives real-time status alerts for Wi-Fi/Ethernet networked printers with actionable retry/cancel controls.
  * ✅ **Story 3 (Incremental Value - Proactive Mismatch)**: User is warned before printing when the loaded label/cartridge size does not match the template dimensions.

#### User Story `Description` Field Template
* **User Pain Point**: The specific friction addressed by this incremental step.
* **User Value**: The standalone value unlocked for the user once this specific story ships.
* **User Story**:
  > *As a* `[specific user persona]`,
  > *I want to* `[perform a specific action / workflow]`,
  > *So that* `[measurable benefit / outcome achieved]`.
* **Possible Implementation Solution** *(Optional)*: Candidate engineering approaches, API/SDK references, architectural heuristics, or technical edge cases discussed during Triad refinement.

#### User Story `Acceptance Criteria` Field Template (Dedicated Field)
* Testable, unambiguous criteria (`Given / When / Then` or checklist format) placed strictly in `Microsoft.VSTS.Common.AcceptanceCriteria` where every criterion directly validates the User Story and User Value.

---

### 3.5 PM Team & Product Health KPIs

To measure both **Product Outcomes** and **PM Operating Hygiene**, track two balanced scorecards:

| Category | Metric | Target / Benchmark |
| :--- | :--- | :--- |
| **Product Value Outcomes** | **Feature Adoption Rate** (30/60 days post-release) | >30–50% of target persona active usage |
| **Product Value Outcomes** | **Task Completion Time / Workflow Friction** | Measurable reduction in clicks/time-to-print or time-to-design |
| **Product Value Outcomes** | **Cross-Platform Retention & Crash-Free Sessions** | >99.5% crash-free; rising multi-platform usage |
| **Backlog & PM Hygiene** | **Refinement Readiness Coverage (`Sprint +1` / `+2`)** | ≥1.5–2 sprints of standardized, estimated stories ready |
| **Backlog & PM Hygiene** | **Attribute & Template Compliance** | 100% of active Features/Stories have Pain Point, Value, dedicated AC, Iteration, Tag, and Priority |
| **Backlog & PM Hygiene** | **Say/Do Release Predictability** | ≥85% of Priority 1–2 committed Features shipped on target iteration |
