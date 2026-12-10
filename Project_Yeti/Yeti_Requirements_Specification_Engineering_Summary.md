# Project YETI — Requirements Specification & Engineering Summary

**Source Document:** *Requirements Specification / Engineering Document — Label Printing and Cable Wrapping Machine, Project Name: YETI (Doc Version 2.0 Draft, March 2026)*  
**Author:** Michael Krug (Brady GmbH)  
**Contractor:** Barth Maschinen- und Anlagenbau GmbH  
**Client:** Brady Europe (Zele, Belgium)  
**Original PDF File:** [YETI_Requirements_Specification_Engineering_Document_v2.0_Draft.pdf](file:///g:/My%20Drive/personal_notes/Project_Yeti/resources/YETI_Requirements_Specification_Engineering_Document_v2.0_Draft.pdf)

---

## 1. Project Background & Evolution

* **Wraptor A6500 Baseline:** Brady distributes the Wraptor A6500 for small-to-medium wire diameters ($3\text{ mm} - 16\text{ mm}$).
* **Project "Loop" (2020):** Launched to address cable diameters from $15\text{ mm} - 32\text{ mm}$. Prototype S/N 20-119/100-1 delivered to customer **Igus GmbH** in March 2022.
* **Project "YETI" (2025/2026):** Development toward high-volume series production maturity, pushing diameter support up to **40 mm**, label widths up to **65 mm**, label lengths up to **190 mm**, and upgrading to a unified 4-inch print module (**Brady A8500-34L**).

---

## 2. Architecture & Subsystems (Both Variants)

### 2.1 Print Module: Brady A8500-34L
* **Printhead Configuration:** 4-inch printhead, 300 dpi resolution, left-hand orientation.
* **Decision Rationale:**
  1. **Single Unified Print Engine:** Eliminates splitting between 2-inch and 4-inch variants.
  2. **RFID Read/Write Capability:** The 4-inch engine natively supports integrated RFID encoder modules (HF/UHF/NFC).
  3. **Material Guiding & Dispense Clearance:** Since max label width is 65 mm (carrier liner ~70 mm), side-guiding with spacers centers the media, giving ample clearance at the dispensing peel edge for the vacuum pickup plate.
  4. **Margin for Variant 1:** A 2-inch printhead (~52 mm) would provide zero mechanical margin for 50 mm labels; the 4-inch printhead guarantees robust feeding.
* **Communication Interface:** Autonomous machine controller interfaces via printer digital I/O (signals for *Label Shortage*, *Ribbon Out*, *Print Done*, *Ready*).

### 2.2 Operating Modes & Process Sequences
The machine controller supports two selectable process sequences:
* **Mode A (Pre-Print Mode / High Speed):**
  $$\text{Pre-print label} \longrightarrow \text{Convey to wrapper suction plate} \longrightarrow \text{Wait for start signal (hand insertion / PLC)} \longrightarrow \text{Conform} \longrightarrow \text{Wrap} \longrightarrow \text{Release} \longrightarrow \text{Conveyor returns \& pre-prints next label}.$$
* **Mode B (Print-After-Start / On-Demand Data):**
  $$\text{Cable inserted / PLC trigger} \longrightarrow \text{Transfer dynamic data} \longrightarrow \text{Print} \longrightarrow \text{Convey to wrapper} \longrightarrow \text{Conform} \longrightarrow \text{Wrap} \longrightarrow \text{Release}.$$

### 2.3 Cable Clamping & Pre-Fabricated Connectors
* **Dual-Sided Clamping:** Clamps on both sides of the wrapping mechanism center the cable and force stiff cables/hoses into a cylindrical cross-section.
* **Connector Proximity:** Standard design requires sufficient clamping width. For wrapping within **~10 mm** of pre-mounted connectors, optional **replaceable soft jaws** with custom connector recesses are specified.

### 2.4 Control, HMI & Diagnostics
* **Touch HMI:** Integrated touch screen for recipe loading/saving, live operating status, and descriptive error diagnostics.
* **Vacuum Sensor:** Embedded vacuum sensor on suction plate detects missing/dropped labels or transfer failures.
* **Remote Maintenance:** Dedicated remote modem omitted to reduce cost/complexity; local HMI diagnostics cover troubleshooting.
* **Physical Frame:** Unified floor-standing unit with integrated steel control cabinet subframe housing PLC and power supplies. (Two-part separable frame concept was rejected as overly complex).

---

## 3. In-Depth Variant Breakdown

```mermaid
classDiagram
    class YetiBase {
        +Printer: Brady A8500-34L (4-inch, 300dpi)
        +Frame: Floor-standing with steel subframe
        +HMI: Recipe touch screen
        +Sensing: Vacuum suction plate sensor
    }
    class Variant1_Manual_Auto {
        +Cable Diameter: 15 mm - 32 mm
        +Max Label Width: 50 mm
        +Label Length: 50 mm - 150 mm
        +Mechanics: One-sided V-groove custom disc
        +Cycle Time (No Print): <= 3s
        +Cycle Time (With Print): <= 5s
        +Safety: Light curtains & active interlocks
        +Target: High Mix / Low Volume
    }
    class Variant2_Fully_Automatic {
        +Cable Diameter: 15 mm - 40 mm
        +Max Label Width: 65 mm
        +Label Length: 70 mm - 190 mm
        +Mechanics: Two-sided standard ball bearings
        +Cycle Time (No Print): < 4s
        +Cycle Time (With Print): <= 7s
        +Safety: Fully enclosed / CE risk assessment
        +Target: High Volume / Automation Lines
    }
    YetiBase <|-- Variant1_Manual_Auto
    YetiBase <|-- Variant2_Fully_Automatic
```

### Detailed Parameter Comparison

| Engineering Parameter | Variant 1: Manual + Automatic | Variant 2: Fully Automatic Only |
| :--- | :--- | :--- |
| **Mechanics Concept** | One-sided V-groove disc (custom-machined) | Two-sided standard ball bearings (off-the-shelf) |
| **Operating Modes** | Manual front insertion & Automatic side feed | Strictly automatic side feed (harness line inline) |
| **Cable Diameter** | **15 mm – 32 mm** | **15 mm – 40 mm** |
| **Max Label Width** | **50 mm** | **65 mm** |
| **Label Length** | **50 mm – 150 mm** | **70 mm – 190 mm** |
| **Cycle Time (Label Ready)**| **$\le$ 3 seconds** | **$<$ 4 seconds** |
| **Cycle Time (With Print)** | **$\le$ 5 seconds** (at 150 mm length) | **$\le$ 7 seconds** (at 190 mm length) |
| **Diameter Conversion** | None required (spring mechanism adapts) | TBD: Potential spring preload adjustment needed |
| **Manual $\leftrightarrow$ Auto Switch** | Tool-less or simple safety cover swap (TBC) | Not applicable |
| **Safety Devices** | Light curtains / optical barriers + safety covers | Standard CE enclosure / Emergency stop |
| **Relative Manufacturing Cost** | **Higher** (Custom parts + active optoelectronics) | **Lower** (Standard catalog components) |

---

## 4. Label Materials & Qualification Matrix

> [!WARNING]
> Suitability testing is ongoing. Final qualified material lists must be validated against prototype test logs.

### Material Compatibility Table

| Brady Material | Description / Substrate | Variant 1 Status | Variant 2 Status | Notes / Caveats |
| :--- | :--- | :---: | :---: | :--- |
| **B-427** | Self-laminating Vinyl | ✅ Proven (Igus prototype) | 🟡 Candidate | Standard wrap material; transparent tail |
| **B-499** | Nylon Cloth | ✅ Proven (Igus prototype) | 🟡 Candidate | High conformability on irregular bundles |
| **B-417** | Self-laminating Polyester | 🟡 Candidate | 🟡 Candidate | Subject to prototype validation |
| **B-425** | Polypropylene | 🟡 Candidate | 🟡 Candidate | Rigid film; requires curl test |
| **B-437** | Polyvinylfluoride (Tedlar) | 🟡 Candidate | 🟡 Recommended | **Recommended replacement for B-472** |
| **B-472** | Flame-retardant Polyimide | ⚠️ Conditional | ⚠️ Conditional | **Showed adhesive bleeding in 60°C aging test** |
| **B-439** | Colored Vinyl | 🟡 Candidate | 🟡 Candidate | General marking |
| **B-7425** | Chemical-resistant Polypropylene | 🟡 Candidate | 🟡 Candidate | Laboratory & harsh industrial |
| **B-7594** | Tamper-evident Polypropylene | 🟡 Candidate | 🟡 Candidate | Security wrap |
| **B-7604** | Direct Thermal / Special Synthetic | 🟡 Candidate | 🟡 Candidate | Specialty application |

### Label Sizing Rules of Thumb
1. **Self-Laminating Labels (B-427 / B-417):**
   $$\text{Minimum Label Length} \approx 1.5 \times \pi \times \text{Cable Diameter}$$
   * Printable white zone: $20\text{ mm}$ (for 70 mm label) up to $70\text{ mm}$ (for 190 mm label).
2. **General Wrap Overlap:**
   * All labels must provide **$5\text{ mm} - 8\text{ mm}$ overlap** to ensure adhesive-to-backing bonding.
3. **Partial Wrapping Disclaimer:**
   * Partial wrapping (label not fully encircling the cable) requires explicit Brady application engineering sign-off; standard warranty excludes partial wrap peeling.

---

## 5. Identified Technical Risks & Open Clarification Items

1. **Spring Pressure Force Variation (Variant 2):**
   * *Issue:* Over the 15 mm to 40 mm diameter range, passive spring compression travel increases significantly, leading to uneven pressure forces on labels.
   * *Mitigation Options:* Adjustable spring preload, constant-force coil springs, or discrete diameter changeover kits.
2. **CE Machinery Directive 2006/42/EC Compliance (Variant 2):**
   * Eliminating active light barriers in automatic mode requires a formal risk assessment demonstrating zero operator hazard point during standard line operation.
3. **Manual-to-Automatic Mode Switching (Variant 1):**
   * Barth Maschinenbau must validate whether switching between front-feed manual and side-feed automatic modes can be achieved with only a removable safety cover.
