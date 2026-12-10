# Project YETI (Wide Diameter) — Project Overview & Master Index

**Project Title:** Project YETI — Label Printing and Cable Wrapping Machine for Large Diameters (15 mm – 40 mm)  
**Client / Brand Owner:** Brady Europe (Poldergotestraat 99, 9240 Zele, Belgium)  
**Contractor / Manufacturing Partner:** Barth Maschinen- und Anlagenbau GmbH  
**Engineering Lead:** Michael Krug, Brady GmbH  
**Product Management:** Tom Bieseman, Eric Merz, Brien Christopherson, Gene Vena  
**Status:** Active Development & Prototype Validation (First Customer Unit Deployment: Week 40)

---

## 1. Live Cloud Resources & Shared Links

* **Live Market & Product Requirements (MRD-PRD):** [MRD-PRD-YETI Google Sheet](https://docs.google.com/spreadsheets/d/1MUAdBdlo1Cr-vjFrfFBE7Eu8JD-kPkhtAH6JX2u8jdk/edit?usp=sharing)
* **Distilled Engineering Specification Doc:** [Google Docs Specification](https://docs.google.com/document/d/1_b7kjwfE8EB01jsu0yOVipz--WW3rKTv/edit?usp=sharing&ouid=107842901147805069836&rtpof=true&sd=true)
* **Shared Visuals, Photos & Short Movies:** [Google Drive Multimedia Assets](https://drive.google.com/drive/folders/1NsGtDLP5VIx_n39ehay5-pghmaqhIEnY?usp=sharing)
* **Active Questions & Open Decisions Tracker:** [questions.md](file:///g:/My%20Drive/personal_notes/Project_Yeti/questions.md)

---

## 2. Commercial Overview, Machine Costing & Customer Pipeline

### 2.1 Hardware Costing (Purchase Price from Manufacturing Partner)

| Variant | Mechanics & Operation | Target Application | Purchase Cost (approx.) |
| :--- | :--- | :--- | :---: |
| **Variant 2 (Inline Only)** | Two-sided standard ball bearings, auto side-feed | High Volume / Automated Harness Lines (Komax / Schleuniger) | **~€21,000** |
| **Variant 1 (Walk-Up & Print)** | One-sided V-groove custom disc, front/side feed, safety light barriers | High Mix / Low Volume, Manual Benchtop & Semi-Auto Workstations | **~€23,000** |

> [!NOTE]
> Variant 1 carries a higher manufacturing cost (~€23K vs ~€21K) due to the custom V-groove disc tooling and active optoelectronic safety devices (light barriers and interlocks) required for open manual front feeding.

---

### 2.2 Customer Pipeline: HARTING Global Rollout

**First Commercial Deployment:**
* **Customer:** **HARTING (UK)**
* **Milestone:** Delivery and installation of **First Unit in Week 40**.
* **Order Timeline:** Target to finalize internal admin and place partner purchase order with Barth Maschinenbau **before end of September**.

**Harting Global Multi-Site Potential (Up to 21 Units):**
```mermaid
pie title Harting Global Machine Pipeline Potential (Total: 21 Units)
    "Mexico (Up to 10 Units)" : 10
    "Singapore (4 Units)" : 4
    "India (4 Units)" : 4
    "United Kingdom (3 Units)" : 3
```

| Region / Facility | Potential Quantity | Focus & Site Notes |
| :--- | :---: | :--- |
| **United Kingdom** | **3 units** | Pilot unit delivery scheduled for **Week 40** |
| **Mexico** | **Up to 10 units** | High-volume harness assembly; requires site electrical/pneumatic confirmation |
| **Singapore** | **4 units** | Regional automated assembly center; site details in progress |
| **India** | **4 units** | High-mix / expansion lines; site details to be retrieved |
| **Total Pipeline (Harting)** | **Up to 21 units** | Strong foundational volume for initial series production |

---

## 3. Machine Technical Variants & Specifications

```mermaid
flowchart TD
    Yeti[Project YETI Engine] --> V1["Variant 1: Walk-Up & Print (Manual + Auto)"]
    Yeti --> V2["Variant 2: Inline Only (Fully Automatic)"]
    
    V1 --> V1_Spec["Cable Dia: 15–32 mm | Max Label Width: 50 mm<br>Label Length: 50–150 mm<br>Cycle Time: ≤3s (Ready) / ≤5s (Print+Wrap)<br>Mechanics: Custom V-Groove Disc<br>Purchase Cost: ~€23,000"]
    V1 --> V1_Target[High Mix / Low Volume Manual Workstations]
    
    V2 --> V2_Spec["Cable Dia: 15–40 mm | Max Label Width: 65 mm<br>Label Length: 70–190 mm<br>Cycle Time: <4s (Ready) / ≤7s (Print+Wrap)<br>Mechanics: Standard Ball Bearings<br>Purchase Cost: ~€21,000"]
    V2 --> V2_Target[High Volume Inline Automated Lines]
```

### Technical Matrix

| Parameter / Feature | Variant 1: Walk-Up & Print | Variant 2: Inline Only |
| :--- | :--- | :--- |
| **Operating Modes** | Manual front insertion & automatic side feed | Strictly automatic side feed (inline harness processing) |
| **Cable Diameter Range** | **15 mm – 32 mm** | **15 mm – 40 mm** |
| **Max Label Width** | **50 mm** | **65 mm** |
| **Label Length (Min–Max)**| **50 mm – 150 mm** | **70 mm – 190 mm** |
| **Cycle Time (Label Ready)**| **$\le$ 3 seconds** | **$<$ 4 seconds** |
| **Cycle Time (With Print)** | **$\le$ 5 seconds** (at 150 mm length) | **$\le$ 7 seconds** (at 190 mm length) |
| **Print Module** | Brady A8500-34L (4-inch, 300 dpi, left-hand, RFID) | Brady A8500-34L (4-inch, 300 dpi, left-hand, RFID) |
| **Bearing / Guide Mechanism**| One-sided V-groove disc (custom-machined) | Two-sided standard ball bearings (stock catalog parts) |
| **Safety Integration** | Light curtains / optical barriers + safety covers | CE enclosure, E-Stop, constructive safety compliance |
| **Purchase Price (Barth)** | **~€23,000** | **~€21,000** |

---

## 4. Local Documentation Directory

1. **[Active Questions Tracker (questions.md)](file:///g:/My%20Drive/personal_notes/Project_Yeti/questions.md)** — Dedicated tracking sheet for pending engineering, commercial, materials, and software answers.
2. **[Engineering Requirements Specification Summary](file:///g:/My%20Drive/personal_notes/Project_Yeti/Yeti_Requirements_Specification_Engineering_Summary.md)** — Detailed synthesis of mechanics, A8500 printhead integration, clamping, cycle times, spring tension dynamics, and material qualification.
3. **[MRD & PRD Analysis](file:///g:/My%20Drive/personal_notes/Project_Yeti/Yeti_MRD_PRD_Analysis.md)** — Full breakdown of customer requirements, serviceability benchmarks, RFID encoding, and environmental specs.
4. **[Comprehensive Clarification Log](file:///g:/My%20Drive/personal_notes/Project_Yeti/Yeti_Open_Questions_and_Clarification_Tracker.md)** — Detailed historical decision log.

### Original Source Files
* **Local PRD/MRD Excel:** [MRD-PRD-YETI.xlsx](file:///g:/My%20Drive/personal_notes/Project_Yeti/resources/MRD-PRD-YETI.xlsx)
* **Local Engineering Spec PDF:** [YETI Requirements Specification v2.0 Draft](file:///g:/My%20Drive/personal_notes/Project_Yeti/resources/YETI_Requirements_Specification_Engineering_Document_v2.0_Draft.pdf)
