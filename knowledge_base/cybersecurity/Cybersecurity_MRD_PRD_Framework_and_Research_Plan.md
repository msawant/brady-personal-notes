# Brady Cybersecurity Marketing Requirements (MRD/PRD) Framework & Autonomous Research Orchestration Plan

**Document Type:** Master Product Management Framework, Regulatory & A&D Reference Architecture, and Autonomous AI Desk-Research Plan  
**Reference Case Study:** Wireless USB Wi-Fi Dongle (Ezurio) for Brady Benchtop Printers targeting Aerospace & Defense (Lockheed Martin & DoD Primes)  
**Target Personas:** `IT Admins & Enterprise Operations`, `EHS & Compliance Officers`, `Supply Chain & Traceability Managers`, `Electrical & HVAC Contractors`  
**Last Updated:** 2026-12-09  

---

## Executive Summary & Architectural Reality Check

Bringing wireless connectivity (via an external or semi-integrated **Ezurio USB Wi-Fi Dongle**) to Brady benchtop printers for **Aerospace & Defense (A&D)** customers like **Lockheed Martin**, while simultaneously maintaining global market access in Europe and the UK, requires solving a fundamental **"Subcomponent vs. End-Product Boundary" paradox**:

1. **Regulatory & Cryptographic Boundaries Apply to the *System*, Not the Dongle Alone:**
   - **EU RED Cyber (EN 18031-1) & EU Cyber Resilience Act (CRA):** As confirmed in Ezurio's June 2025 Cybersecurity Update (Slides 10, 11, 15), Ezurio classifies **Radio Modules, SOMs, SBCs, and USB Dongles** as *subcomponents* ("Not applicable in DoC"). While Ezurio tests radio physics (RED 3.1a Safety, 3.1b EMC, 3.2 Spectrum) and provides **SBOMs, CVE reports, and Lab Intake Form assistance** for its radio stack/firmware, **Brady is legally responsible for the end-product cybersecurity assessment** of the combined **Benchtop Printer + USB Wi-Fi Dongle** system.
   - **US Defense FIPS 140-3 Validation:** Under NIST Cryptographic Module Validation Program (CMVP) rules, a standalone USB Wi-Fi dongle **cannot** hold an independent end-to-end FIPS 140-3 certificate by itself. Standard Wi-Fi silicon hardware encryption accelerators are typically bypassed in FIPS mode, routing all cryptographic operations through a **FIPS 140-3 Level 1 validated software cryptographic boundary on the host CPU/OS** (e.g., Linux kernel + FIPS-validated OpenSSL/WolfCrypt + Ezurio `Summit Supplicant`).
2. **Two-Tier Market Requirements Architecture:**
   - **Tier 1 — Global Commercial & Industrial Baseline (Mandatory Market Entry):** Satisfies statutory laws required to legally sell connected hardware in the EU, UK, and North America (**EU RED Cyber Articles 3.3 d/e/f via EN 18031-1/2/3**, **EU CRA Regulation 2024/2847**, **UK PSTI**, and **US NIST IR 8259 / FCC Cyber Trust**).
   - **Tier 2 — Aerospace & Defense (A&D) & Enterprise Infosec Overlay (Customer Procurement Gatekeeper):** Satisfies strict enterprise network admission and defense supply-chain mandates required by **Lockheed Martin, RTX, Northrop Grumman, Boeing, BAE Systems, and DoD enclaves** (**FIPS 140-3**, **WPA3-Enterprise / 802.1X EAP-TLS**, **SCEP/EST PKI Certificate Automation**, **DISA STIG Hardening**, **Zero-Egress / Air-Gapped Local Mode**, **Physical USB Removability/Port Lockout**, **NIST SP 800-171 / CMMC 2.0**, and **NDAA Section 889 / TAA Supply Chain Provenance**).
3. **Competitive Benchmark Parity (`Zebra PrintSecure` / `Print DNA`):**
   - A&D InfoSec teams benchmark every industrial label printer against **Zebra PrintSecure** (which natively advertises 802.1X EAP-TLS, SCEP automated certificate enrollment, downloadable FIPS 140-2/140-3 cryptographic firmware modules, DISA STIG hardening guides, and 30+ granular port/protocol lockouts). Our MRD/PRD framework is structured to achieve direct parity—and differentiate via **physical USB RF removability** for classified/SCIF-adjacent manufacturing bays.

---

## Part 1: Autonomous AI Desk-Research Orchestration Plan

This research plan is engineered for **100% autonomous execution via AI desk research** (web search, regulatory standard mapping, vendor datasheet/RIG/SBOM extraction, competitor teardown, and public defense procurement portal analysis) without requiring internal interviews or external supplier outreach to execute.

```mermaid
flowchart TD
    subgraph Wave1["Wave 1: Component & Architecture Deep-Dive (Ezurio + Host OS)"]
        W1A["Track 1A: Ezurio USB Hardware & Silicon Audit<br>(Sterling-LWB5+ 450-00137, Summit 60, Sona NX611/IF573)"]
        W1B["Track 1B: Host-Driven vs. Offloaded Stack Comparison<br>(Summit Supplicant sdcsupp vs. SmartBASIC/Canvas/AT)"]
        W1C["Track 1C: FIPS 140-3 CMVP Boundary Mapping<br>(NIST CMVP Database Search for Ezurio/Linux Crypto)"]
    end

    subgraph Wave2["Wave 2: Global Regulatory & A&D Standards Mapping"]
        W2A["Track 2A: EU RED Cyber (EN 18031-1) & EU CRA Clause Mapping<br>(ACM, AUM, SUM, SSM, SCM, CCK, GEC, CRY, RLM)"]
        W2B["Track 2B: US A&D & DoD Network Admission Mapping<br>(NIST 800-171r3, CMMC 2.0, DISA Printer/WLAN STIGs, 802.1X)"]
        W2C["Track 2C: Supply Chain & Provenance Audit<br>(NDAA Sec 889 Part A/B, TAA Country of Origin, Chipset Lineage)"]
    end

    subgraph Wave3["Wave 3: Competitive Teardown & Customer Gatekeeper Synthesis"]
        W3A["Track 3A: Industrial Printer Security Benchmark<br>(Zebra PrintSecure, Honeywell, Sato Enterprise Security Guides)"]
        W3B["Track 3B: A&D Customer Infosec & Exostar Artifact Synthesis<br>(Lockheed P2P/Exostar Cyber Controls, NAC Profiling, SBOM/VEX)"]
    end

    subgraph Output["Deliverable Synthesis"]
        OUT1["Tier 1 + Tier 2 MRD/PRD Requirements Matrix"]
        OUT2["Architecture Tradeoff Matrix (Host vs. Offloaded)"]
        OUT3["Pre-Built Customer Infosec & Lab Intake Dossier Templates"]
    end

    Wave1 --> Wave2
    Wave2 --> Wave3
    Wave3 --> Output
```

### Detailed Research Tracks, Autonomous Actions, & Completed Deep-Dive Dossiers

| Track ID | Research Domain | Autonomous Desk-Research Actions & Target Sources | Completed Deep-Dive Dossier Link |
| :--- | :--- | :--- | :--- |
| **Track 1A / 1B / 1C** | **Ezurio USB Hardware, Host/Offloaded Architecture & NIST FIPS 140-3 CMVP Audit** | Audited `ezurio.com` datasheets/RIGs for `450-00137` (`Sterling-LWB5+`), `ST60-2230C-UU` (`Summit 60`), `Sona NX611` (`453-00155C`), and `Sona IF573` (`453-00119`/`00120`), NIST CMVP active FIPS 140-3 Level 1 certificates (**#5090**, **#5054**, **#4985**, **#5586**), `swcrypto=1` hardware crypto bypass, and NDAA 889 / TAA COO lineage. | **[Track1_Ezurio_Hardware_and_FIPS_Architecture_Deep_Dive.md](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track1_Ezurio_Hardware_and_FIPS_Architecture_Deep_Dive.md)** |
| **Track 2A & Package D** | **EU RED Cyber (`EN 18031-1`), EU CRA, & UK PSTI Regulatory Intake Workbook** | Mapped all 11 mechanism families (`28 normative sub-clauses`) of `EN 18031-1:2024`, OJEU `Decision (EU) 2025/138` Module A self-declaration rules, pre-completed Eurofins/Element Lab Intake Form & Asset Risk Analysis, EU CRA (`2024/2847`) 2026/2027 transition, and UK PSTI SoC. | **[Track2A_EU_RED_Cyber_EN18031_and_CRA_Workbook.md](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track2A_EU_RED_Cyber_EN18031_and_CRA_Workbook.md)** |
| **Track 2B, Track 3A & Package A** | **US A&D Network Admission, DISA STIGs, & Competitor Security Benchmark** | Benchmarked **38 security controls** (including Phase 2 Zebra PrintSecure E-Book, 9 Measures, & SGD `! U1 setvar`/`getvar` script analysis) against `Zebra PrintSecure`, `Honeywell PM45/PX940`, and `SATO CL4NX Plus`; mapped DISA MFD/Printer & Wireless STIGs; built turnkey **Cisco ISE 3.x & Aruba ClearPass 6.11+ 802.1X EAP-TLS + SCEP Recipe** and DoDI 8551.01 PPSM table. | **[Track2B_AD_Network_Admission_STIG_and_Competitor_Benchmark.md](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track2B_AD_Network_Admission_STIG_and_Competitor_Benchmark.md)** |
| **Track 3B & Packages B/C** | **Lockheed Martin Exostar CCRA Questionnaire, SBOM/VEX, & Supply Chain Kit** | Authored a 30-question pre-completed **Lockheed Martin Exostar `CCRA` & ISSM Answer Key**, valid **CycloneDX v1.5 JSON SBOM** & **OASIS CSAF 2.0 VEX** templates, **PSIRT & CRA Article 14 Policy**, and ready-to-sign **NDAA Sec 889**, **TAA (`FAR 52.225-6`)**, and **FIPS 140-3** certificates. | **[Track3_Customer_Gatekeeper_Forms_Exostar_SBOM_and_Supply_Chain_Kit.md](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Track3_Customer_Gatekeeper_Forms_Exostar_SBOM_and_Supply_Chain_Kit.md)** |

---

## Part 2: Architectural Evaluation — Host-Driven vs. Offloaded Dongle Integration

During our discovery alignment, we established that the research plan must evaluate **both** integration architectures across existing Brady benchtop printers (e.g., i7500, i5300, i4311, S3700) and next-gen platforms (e.g., Project Radius / Yeti).

### 2.1 Candidate Ezurio Hardware Portfolio (Verified Deep-Dive SKU & CMVP Audit)

| Ezurio Product Family | Verified SKU / Part # & USB `VID:PID` | Form Factor | Core Silicon | Wi-Fi / BT Spec | Security & Enterprise Stack Support | Best Fit Architecture |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Sterling-LWB5+ USB Adapter** | **`450-00137`** (Single)<br>**`450-00137B`** (Bulk)<br>**`453-00049`** (M.2 USB)<br>`VID 0x04b4`: Hub `0xbd30`, WLAN `0xbd29`, BT `0x640c` | Ready-made Pluggable USB Type-A Dongle (47 × 17.5 × 11.7 mm, internal chip antenna, $-40^\circ\text{C}$ to $+85^\circ\text{C}$) | **Infineon CYW4373E** | Wi-Fi 5 (802.11ac 1x1 SISO) + BT 5.2 | Supports Linux Backports + **Ezurio Summit Supplicant (`sdcsupp`)** (WPA2/WPA3-Enterprise, 802.1X EAP-TLS, PEAP, TTLS). Requires host FIPS 140-3 crypto boundary (`swcrypto=1`) + Taiwan (`TW`) COO lot lock for standalone TAA sales. | **Architecture A (Host-Driven)** — Fastest time-to-market COTS mechanical USB dongle. |
| **Summit 60 / Sterling 60 Series** | **`ST60-2230C-UU`** / **`SU60-2230C-UU`** (M.2 2230 USB Wi-Fi+BT)<br>**`453-00012C/R`** (`60-SIPT`)<br>`VID 0x1286`: Boot `0x2052`, Active `0x204e` | M.2 2230 Key E or SiP placed inside a Brady-branded USB enclosure | **NXP / Marvell 88W8997** (2x2 MU-MIMO) | Wi-Fi 5 (802.11ac Wave 2 2x2) + BT 5.1 | Flagship **Ezurio Summit Linux FIPS Core Crypto Module** (**NIST CMVP FIPS 140-3 Level 1 Certs `#5090` & `#5054`**) when paired with Linux host + Summit FIPS Supplicant (`swcrypto=1`). Supports WPA3-Enterprise 192-bit (Suite B). | **Architecture A (Host-Driven A&D Grade)** — Highest defense assurance when host OS integrates Summit FIPS package. |
| **Sona NX611 / Sona IF573 Series** | **`453-00155C`–`00180C`** (NX611)<br>**`453-00119`** / **`453-00120`** (IF573) *(SDIO 3.0 / PCIe Gen2 only—no native USB PHY)* | Next-Gen SMT / M.2 Module (Requires companion MCU bridge if external USB) | **NXP IW611** or **Infineon AIROC CYW55573** | **Wi-Fi 6 / 6E** (802.11ax) + BT 5.4 | Native WPA3-Enterprise (including 192-bit CNSA mode), modern long-lifecycle silicon for EU CRA (post-2027) longevity; requires embedded SDIO/PCIe host or Arch B USB bridge. | **Next-Gen Embedded Benchtops or Arch B Bridge** — Future-proof Wi-Fi 6/6E for 2027+ EU CRA. |
| **Co-Processor / Hosted MCU Modules (Canvas / AT Command)** | Custom Carrier (Ezurio Module + STM32H5/NXP RT MCU + Microchip ATECC608B/TPM 2.0 over USB CDC/RNDIS) | Smart USB Dongle with onboard MCU + Hardware Secure Element | Ezurio Radio + Dedicated MCU + Hardware Crypto | Wi-Fi 5 / Wi-Fi 6 | Runs TCP/IP, TLS 1.3, 802.1X EAP-TLS supplicant, and hardware key storage *inside* the USB dongle, presenting a restricted USB Ethernet/Serial interface to the printer. | **Architecture B (Offloaded Smart Dongle)** — Best only if a legacy printer OS is frozen and cannot be upgraded. |

---

### 2.2 Architecture Tradeoff Matrix: Host-Driven (Arch A) vs. Offloaded Smart Dongle (Arch B)

```mermaid
flowchart LR
    subgraph ArchA["Architecture A: Host-Driven Smart Benchtop + Ezurio USB Radio"]
        P_A["Benchtop Printer Linux OS<br>• IP Stack & Firewall (nftables)<br>• Ezurio Summit Supplicant (sdcsupp)<br>• FIPS 140-3 Software Crypto Module<br>• X.509 Cert Store / SCEP Client<br>• Signed Firmware Update Engine"] <-->|"USB 2.0 Bus<br>(Raw 802.11 Frames / SDIO-USB)"| D_A["Ezurio USB Dongle<br>(e.g., Sterling-LWB5+ 450-00137)<br>• Wi-Fi PHY / MAC Silicon<br>• Radio Firmware Binary"]
    end

    subgraph ArchB["Architecture B: Offloaded Smart USB Dongle + Legacy/Host Printer"]
        P_B["Benchtop Printer OS<br>• Print Engine & Local UI<br>• Minimal USB RNDIS/CDC Driver<br>• Pass-Through Config API"] <-->|"USB 2.0 Bus<br>(Filtered IP / Print Stream Only)"| D_B["Smart USB Dongle<br>(Ezurio Radio + MCU + Secure Element)<br>• Onboard WPA3 / 802.1X EAP-TLS<br>• Onboard FIPS Crypto / Secure Element<br>• Onboard Firewall & Signed OTA"]
    end
```

| Evaluation Criterion | Architecture A: Host-Driven USB Dongle (e.g., `Sterling-LWB5+ 450-00137` + Printer Linux OS) | Architecture B: Offloaded / Self-Contained Smart Dongle (Radio + Onboard MCU/Secure Element) | Strategic Recommendation for Brady |
| :--- | :--- | :--- | :--- |
| **Hardware BOM & NRE** | **Low NRE / COTS Ready:** Uses off-the-shelf Ezurio `450-00137` USB adapter (or semi-custom `Summit 60` USB stick). Zero custom MCU hardware design. | **High NRE / Custom Hardware:** Requires designing or contracting a custom USB dongle containing an MCU, flash, hardware Secure Element, and Ezurio radio module. | **Arch A** wins on hardware cost and speed for modern Linux benchtops (i7500, i5300, i4311). |
| **Host Printer OS Impact** | **High Firmware Coupling:** Printer Linux OS must integrate Ezurio Linux Backports driver, `Summit Supplicant`, OpenSSL FIPS 140-3 provider, SCEP client, and firewall rules. | **Minimal Host OS Impact:** Isolates the wireless security boundary inside the dongle; shields legacy printer OS from complex supplicant/crypto upgrades. | **Arch B** is only justified if a legacy printer OS kernel is frozen and cannot run modern `wpa_supplicant`/`sdcsupp` or TLS 1.3. |
| **EU RED Cyber (`EN 18031-1`) Assessment** | **End-Product Assessment Required Either Way:** Lab tests the printer + dongle together. Arch A leverages the printer's existing touchscreen UI, RBAC, and signed firmware update mechanism (`SUM-1`/`SUM-2`). | **Dual Update & UI Complexity:** Requires a dedicated mechanism to securely update the dongle's own MCU firmware (`SUM-1`/`SUM-2`) and configure 802.1X certs through the printer or a companion PC tool. | **Arch A** provides a unified single-firmware update package and unified CVE/SBOM lifecycle. |
| **FIPS 140-3 & 802.1X EAP-TLS Compliance** | **Proven Path via Ezurio Summit Suite:** Ezurio's FIPS 140-3 Level 1 validation architecture is specifically designed for Linux host CPUs running the Summit software crypto boundary with hardware radio crypto bypassed. | **Requires Standalone CMVP / Cavp Validation:** A custom MCU-based dongle must either embed a pre-validated FIPS 140-3 hardware cryptographic module or undergo a costly 12–18 month NIST CMVP lab validation. | **Arch A** (using Ezurio's Linux Summit Supplicant + FIPS 140-3 crypto module) is vastly faster and more credible for Lockheed Martin / DoD audits. |

---

## Part 3: Reusable Two-Tier Cybersecurity MRD/PRD Requirements Framework

This framework is structured so Product Managers can drop it directly into any Brady MRD/PRD and decompose it into **Azure DevOps (ADO) Features and modular Step-Value User Stories** following Brady's Global Product Management Rules.

### 3.1 Deployment Modes Required by Target Markets

Every connected Brady benchtop printer + Wi-Fi dongle system must support **two selectable operational profiles** enforced via administrative policy:

1. **Mode 1: Zero-Egress Enterprise / Air-Gapped OT Mode (A&D Factory Default)**
   - **Network Behavior:** Strictly local-subnet communication only (accepts print jobs over TLS/IPP-S/Raw-TLS from on-prem **Brady Workstation Desktop** or local MES/ERP; authenticates to local RADIUS/NAC and optional local SCEP/NTP/Syslog servers).
   - **Guaranteed Zero Cloud Egress:** All external internet call-homes, cloud telemetry, automatic cloud firmware polling, and mDNS/UPnP/Bonjour broadcasts are **cryptographically and firewall-disabled** at the OS level (`nftables`/`iptables` egress drop).
   - **Physical RF Kill / Removability Control:** Supports (a) physical removal of the USB Wi-Fi dongle when rolling the printer cart into classified/SCIF-adjacent areas, with instant OS wireless stack teardown and zero fault lockups, AND (b) an administrative **"USB Wireless Port Lockout / Whitelist"** setting that either disables USB wireless adapters completely in firmware or restricts the USB port exclusively to Brady/Ezurio signed vendor/product IDs (`VID/PID`) while blocking unauthorized USB mass storage (thumb drives) to satisfy DISA STIG physical port controls.
2. **Mode 2: Connected Enterprise IT & Cloud Management Mode (BWS Online / Project Nimbus Ready)**
   - **Network Behavior:** Connects to corporate Wi-Fi (WPA2/WPA3-Enterprise) with outbound HTTPS/TLS 1.3 egress to authorized Brady cloud endpoints for signed OTA firmware updates, fleet health telemetry, and **Brady Workstation Online (Project Nimbus)** cloud print queues.

---

### 3.2 Master Cybersecurity Requirements Matrix (Tier 1 Global Baseline + Tier 2 A&D Overlay + Phase 2 PrintSecure/SGD Enhancements)

To align Brady's engineering specification with how U.S. federal/defense agencies, Lockheed Martin ISSMs, and enterprise CISOs evaluate connected operational technology (OT), every requirement below is mapped to the six pillars of the **NIST Cybersecurity Framework (CSF) 2.0**: **`Govern (GV)`**, **`Identify (ID)`**, **`Protect (PR)`**, **`Detect (DE)`**, **`Respond (RS)`**, and **`Recover (RC)`**.

#### Pillar 1: Wireless Authentication & Network Admission Control (NAC)

| Req ID | Tier | NIST CSF 2.0 Pillar | Requirement Title | Technical & Marketing Specification (MRD/PRD Standard) | Regulatory / Customer Mapping |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **CYB-NET-01** | **Tier 1** | **Protect (`PR.AA`)** | **Modern WPA2 / WPA3 Personal & Enterprise Support** | System shall support WPA2-Personal (AES-CCMP), WPA3-Personal (SAE), WPA2-Enterprise, and **WPA3-Enterprise** across 2.4 GHz and 5 GHz (and 6 GHz if Wi-Fi 6E SKU). Legacy WEP, TKIP, and Open/Unencrypted SSIDs shall be disabled by default (or blocked entirely when Security Hardening Mode is active). | EU RED `EN 18031-1 [SCM-1]`, `[CRY-1]`; EU CRA Annex I |
| **CYB-NET-02** | **Tier 2 (A&D)** | **Protect (`PR.AA`)** | **IEEE 802.1X Port-Based NAC & EAP Suite** | System shall support **IEEE 802.1X** authentication via **EAP-TLS** (mandatory primary for A&D mutual certificate authentication), **PEAPv0/v1 (EAP-MSCHAPv2 / EAP-GTC)**, and **EAP-TTLS**, with full interoperability against **Cisco ISE**, **Aruba ClearPass**, and **Forescout** RADIUS/NAC appliances. | NIST SP 800-171 `3.1.1`/`3.5.2`; DISA WLAN STIG; Lockheed Martin Factory WLAN Policy |
| **CYB-NET-03** | **Tier 2 (A&D)** | **Protect (`PR.DS`)** | **WPA3-Enterprise 192-Bit Mode (CNSA / Suite B)** | System shall support **WPA3-Enterprise 192-bit security mode** utilizing CNSA-aligned algorithms (ECDSA-384, ECDHE-384, AES-256-GCMP, BIP-GMAC-256) for high-assurance defense enclaves. | NSA Commercial National Security Algorithm (CNSA) Suite; DoD Wireless STIG |
| **CYB-NET-04** | **Tier 2 (A&D)** | **Protect (`PR.IR`)** | **802.11w Protected Management Frames (PMF)** | System shall support and enforce **IEEE 802.11w (Management Frame Protection / PMF)** (Required in WPA3, Optional/Capable in WPA2) to prevent deauthentication, disassociation, and rogue AP spoofing attacks on the factory floor. | EN 18031-1 `[RLM-1]` (Network Resilience); DISA WLAN STIG |
| **CYB-NET-05** | **Tier 2 (A&D)** | **Identify (`ID.AM`)** | **Static MAC Address & NAC Profiling Stability** | System shall disable Consumer "MAC Address Randomization" by default (or make it strictly opt-in) and expose a deterministic IEEE OUI MAC address so enterprise NAC systems (Cisco ISE / ClearPass) can bind the device's MAC address to its X.509 identity certificate without triggering rogue-device quarantine. | Enterprise IT / NAC Operations (`IT Admins & Enterprise Operations`) |

#### Pillar 2: Cryptography, PKI Certificate Lifecycle, & Secret Storage

| Req ID | Tier | NIST CSF 2.0 Pillar | Requirement Title | Technical & Marketing Specification (MRD/PRD Standard) | Regulatory / Customer Mapping |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **CYB-CRY-01** | **Tier 1** | **Protect (`PR.DS`)** | **Best-Practice Modern Cryptography (TLS 1.3 / Minimum 112-Bit Security)** | All network management, configuration, and encrypted print channels shall enforce **TLS 1.2 (with strong AEAD ciphers only) or TLS 1.3**, SSHv2, and HTTPS. SSLv2/v3, TLS 1.0/1.1, RC4, 3DES, MD5, and SHA-1 shall be completely removed from the cipher suite. | EN 18031-1 `[CRY-1]`, `[CCK-1]`; EU CRA Annex I |
| **CYB-CRY-02** | **Tier 2 (A&D)** | **Protect (`PR.DS`) / Govern (`GV.OC`)** | **FIPS 140-3 Level 1 Validated Cryptographic Mode** | System shall provide an administrator-selectable **"FIPS Mode"** (enabled via UI/CLI/Config) where all cryptographic operations for data-in-transit (WPA2/WPA3 802.1X handshakes, TLS 1.2/1.3, SSH, HTTPS, and firmware signature verification) execute strictly within a **NIST CMVP FIPS 140-3 Level 1 validated cryptographic module** (bypassing unvalidated Wi-Fi silicon hardware crypto accelerators when required by the FIPS Security Policy). | NIST FIPS 140-3; NIST SP 800-171 `3.13.11`; CMMC Level 2 `SC.L2-3.13.11`; Zebra PrintSecure Parity |
| **CYB-CRY-03** | **Tier 1 / 2** | **Protect (`PR.DS`)** | **Hardware-Backed Secure Key & Certificate Storage** | Private keys for 802.1X EAP-TLS client certificates, HTTPS server certificates, and root CA bundles shall be stored in encrypted, non-exportable secure storage (`SSM-1`/`SSM-2`—ideally backed by a host TPM 2.0 / Secure Element or hardware-fused OTP key) and shall never be readable in plaintext via USB, web UI, or configuration backup files. | EN 18031-1 `[SSM-1]`, `[CCK-1]`; DISA Printer STIG |
| **CYB-CRY-04** | **Tier 2 (A&D)** | **Protect (`PR.AA`)** | **Enterprise PKI Certificate Provisioning & SCEP/EST Automation** | System shall allow IT Admins to install custom Root/Intermediate CAs and X.509 device identity certificates (PEM/PKCS#12) via local Web UI/USB/BWS AND support automated certificate enrollment and renewal via **SCEP (Simple Certificate Enrollment Protocol)** or **EST (Enrollment over Secure Transport - RFC 7030)** against Microsoft AD CS, Cisco ISE, or DigiCert/Prime PKI. | A&D Enterprise PKI (`IT Admins & Enterprise Operations`); Zebra PrintSecure Parity |

#### Pillar 3: Identity, Access Control, & Attack Surface Hardening (STIG & SGD Parity)

| Req ID | Tier | NIST CSF 2.0 Pillar | Requirement Title | Technical & Marketing Specification (MRD/PRD Standard) | Regulatory / Customer Mapping |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **CYB-ACC-01** | **Tier 1** | **Protect (`PR.AA`)** | **Zero Default Universal Passwords & Forced First-Boot Auth** | System shall ship with **no universal default passwords** (`admin`/`admin` or `1234` strictly prohibited). Admin interfaces (Web UI, REST API, Network Config, USB Config) shall require either a per-device unique factory-printed cryptographic password (e.g., on the serial/MAC label) or mandatory password creation on first interactive setup, with brute-force rate limiting and account lockout. | UK PSTI Mandate; EU RED `EN 18031-1 [ACM-1]`, `[AUM-1]`; EU CRA Annex I; DISA STIG `V-6781` |
| **CYB-ACC-02** | **Tier 2 (A&D)** | **Protect (`PR.AA`)** | **Role-Based Access Control (RBAC) & Print-Operator Separation** | System shall enforce distinct roles on both the local touchscreen and network interface: **Operator** (can load media, calibrate, and print, but *cannot* view/modify Wi-Fi credentials, IP settings, certificates, or USB lockout rules) and **Security/IT Administrator** (authenticated via strong password or enterprise LDAP/RADIUS/TACACS+). | NIST SP 800-171 `3.1.5` (Least Privilege); EN 18031-1 `[ACM-1]`; DISA STIG `V-6806` |
| **CYB-ACC-03** | **Tier 1 / 2** | **Protect (`PR.PS`)** | **Secure-by-Default Port & Protocol Lockdown (Granular Toggle Matrix)** | All non-essential network services (Telnet, FTP, unencrypted HTTP, TFTP, SNMPv1/v2c, mDNS/Bonjour, LLMNR, UPnP, WSD) shall be **disabled by default** in factory firmware (`GEC-1`). Admins shall have granular controls (matching or exceeding Zebra PrintSecure's 38 controls) to enable/disable individual ports and bind services separately to Ethernet vs. Wi-Fi interfaces. | EN 18031-1 `[GEC-1]`; DISA Network Printer STIG `V-97711`; NIST SP 800-171 `3.4.6` (Least Functionality) |
| **CYB-ACC-04** | **Tier 2 (A&D)** | **Protect (`PR.DS`)** | **Encrypted Print Data-in-Transit & Volatile RAM Sanitization** | System shall support encrypted print job transmission (**IPP over TLS [IPPS TCP 631]** or **Raw Print over TLS [TCP 9143]**) so sensitive CUI/defense part numbers and UID barcodes (`MIL-STD-130`) are never sent in cleartext over Wi-Fi/LAN. Upon print job completion or power cycle, all label bitmap/buffer data shall be purged from volatile RAM (`explicit_bzero`) with zero non-volatile caching. | CMMC Level 2 (CUI Protection); DISA Printer STIG `V-6801` (Memory Sanitization) |
| **CYB-ACC-05** | **Tier 2 (A&D)** | **Protect (`PR.AA` / `PR.PS`)** | **Physical USB Port Access Control & VID/PID Whitelisting** | System shall allow IT Admins to configure USB Host Port security modes: (1) **Disabled**, (2) **Approved Brady/Ezurio Wireless Dongle Only** (enforced via USB Vendor/Product ID + cryptographic driver handshake, blocking USB mass storage / rubber-ducky HID attacks), or (3) **Admin-Authenticated USB Firmware/Cert Load Only**. | NIST SP 800-171 `3.1.21` (Portable Storage / Physical Port Control); DISA STIG `V-97711` |
| **CYB-FWL-01** *(Phase 2)* | **Tier 2 (A&D)** | **Protect (`PR.IR`)** | **On-Printer Source-IP / CIDR Ingress Allowlist (`ip.firewall.whitelist_in` Parity)** | System shall include a built-in host firewall (`nftables` ingress filter) allowing IT Admins to specify an explicit **Source-IP / CIDR Subnet Allowlist** (`security.firewall.ingressAllowlistCidrs`) so the printer accepts incoming print (`TCP 631`/`9143`) and management (`TCP 443`/`9243`) connections *strictly* from authorized MES/ERP/BWS print servers and admin jump hosts, dropping all lateral traffic on the same VLAN. | NIST SP 800-171 `3.13.6` (Network Communications by Exception); Zebra `ip.firewall.whitelist_in` Parity |
| **CYB-SRF-01** *(Phase 2)* | **Tier 1 / 2** | **Protect (`PR.PS`)** | **Printer-Specific Execution, Mirroring, & Secondary Port Lockdown** | In Mode 1 (A&D Hardened Mode) and secure factory state, the system shall permanently disable **USB Auto-Mirroring / Auto-Provisioning** (`usb.mirror` equivalent), exclude arbitrary **On-Printer Scripting Interpreters** (`zbi` BASIC / Lua equivalents) and unvalidated XML command parsers (`device.xml`), and explicitly zero (`"0"`) all secondary cleartext print/config ports (`TCP 6101` Alternate Raw, `TCP 9200` Cleartext JSON, `TCP 9300` Single-Conn, and raw channel capture ports). | DISA Printer STIG `V-97711`; EN 18031-1 `[GEC-1]`; Zebra SGD Hardening Script Parity |
| **CYB-CLD-01** *(Phase 2)* | **Tier 1 / 2** | **Govern (`GV.PO`) / Protect (`PR.IR`)** | **Granular Cloud Connector Kill-Switch (`weblink` / `nimbus_connect` Governance)** | System shall provide explicit administrative toggles to disable all persistent outbound WebSocket/cloud connectors (`cloud.weblinkEnabled = false`, `cloud.nimbusCloudConnectEnabled = false`), which shall be automatically locked `OFF` in **Mode 1 (Zero-Egress A&D Mode)** and reinforced by a kernel `nftables` `OUTPUT` drop on all non-local subnet routes. | Lockheed Martin Air-Gapped Enclave Policy; Zebra `weblink.cloud_connect.enable` Parity |

#### Pillar 4: Secure Software Updates, Vulnerability Management (SBOM/VEX), & Audit Logging

| Req ID | Tier | NIST CSF 2.0 Pillar | Requirement Title | Technical & Marketing Specification (MRD/PRD Standard) | Regulatory / Customer Mapping |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **CYB-SUM-01** | **Tier 1 / 2** | **Protect (`PR.PS`)** | **Cryptographically Signed Firmware Updates & Anti-Rollback (`SUM-1`/`SUM-2`)** | Every firmware update package (covering both the Benchtop Printer OS and the bundled Ezurio Wi-Fi radio firmware/supplicant) shall be digitally signed using **RSA-3072/4096 or ECDSA P-384** verified by a hardware-anchored Secure Boot / Root of Trust before installation (`SUM-2`), with hardware/monotonic anti-rollback protection to prevent downgrade attacks to vulnerable versions. | EU RED `EN 18031-1 [SUM-1]`, `[SUM-2]`; EU CRA Annex I; NIST SP 800-171 `3.14.1`; DISA STIG `V-6789` |
| **CYB-SUM-02** | **Tier 1 / 2** | **Protect (`PR.PS`) / Recover (`RC.RP`)** | **Dual-Path Update Mechanism (Offline Air-Gapped + Connected OTA)** | To satisfy both Mode 1 (Zero-Egress A&D) and Mode 2 (Connected Enterprise), signed firmware updates shall be deployable via **100% Offline Local Methods** (signed package pushed via local Brady Workstation Desktop, local HTTPS Web UI, or admin-unlocked USB) as well as **Connected Cloud OTA**. | EN 18031-1 `[SUM-1]`; Project Nimbus / BWS Offline A&D Mandate |
| **CYB-VUL-01** | **Tier 1 / 2** | **Identify (`ID.RA`) / Govern (`GV.SC`)** | **Automated Machine-Readable SBOM & VEX/CVE Attestation (`GEC-1`)** | Every firmware release (including the integrated Ezurio Wi-Fi stack) shall generate a machine-readable **Software Bill of Materials (SBOM)** in **CycloneDX (v1.5+)** and **SPDX (v2.3+)** formats meeting CISA minimum elements, accompanied by a **CVE Scan Report & VEX (Vulnerability Exploitability eXchange)** statement proving zero unmitigated publicly known exploitable vulnerabilities at release (`GEC-1`). | EN 18031-1 `[GEC-1]`; EU CRA Annex I; US Executive Order 14028 / CISA SBOM |
| **CYB-LOG-01** | **Tier 2 (A&D)** | **Detect (`DE.CM` / `DE.AE`)** | **Enterprise Security Audit Logging & SIEM Integration (Syslog-TLS / SNMPv3)** | System shall log security-relevant events (admin logins, failed auth attempts, 802.1X connection/failure events, certificate expiration warnings, firmware updates, USB dongle insertion/removal, configuration changes) locally and support forwarding via **RFC 5424 Syslog over TLS (`TCP 6514`)** and **SNMPv3 (`AuthPriv` - SHA-2 / AES)** to enterprise SIEMs (Splunk, QRadar, Sentinel). | DISA Printer STIG `V-6797`; NIST SP 800-171 `3.3.1`/`3.3.2` (Audit & Accountability) |

#### Pillar 5: Programmatic Control-Plane Security, Posture Assessment Wizard, & Lifecycle Decommissioning (Phase 2 Additions)

| Req ID | Tier | NIST CSF 2.0 Pillar | Requirement Title | Technical & Marketing Specification (MRD/PRD Standard) | Regulatory / Customer Mapping |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **CYB-WIZ-01** *(Phase 2)* | **Tier 1 / 2** | **Identify (`ID.RA` / `ID.IM`)** | **Built-In Security Assessment & STIG Posture Wizard (`Identify`)** | System (via local HTTPS Web UI and **Brady Workstation Desktop**) shall include an interactive **Security Assessment & Hardening Wizard** that queries all 38 live printer security parameters over `TCP 9243`/`443`, scores the printer's real-time compliance posture (High/Medium/Low risk flags) against **EU RED `EN 18031-1`**, **DISA Printer/WLAN STIG**, and **CMMC 2.0 Level 2** baselines, and generates/applies a one-click signed JSON hardening profile. | NIST CSF 2.0 `Identify`; Zebra *Security Assessment Wizard* Parity + Native Defense STIG Grading |
| **CYB-PRO-01** *(Phase 2)* | **Tier 1 / 2** | **Protect (`PR.AA` / `PR.PS`)** | **Control-Plane `Protected Mode` & `OS Download Control` Isolation** | System shall enforce strict cryptographic separation between the **Print Data Plane (`TCP 631`/`9143`/`9100`)** and the **Security Control Plane (`TCP 443`/`9243`)**. Unauthenticated print channels shall strictly reject all administrative state modifications (`setvar` equivalents, password/PIN changes like `^KP`, factory resets like `^JUF`, and unsigned/unauthenticated firmware downloads), while still permitting authenticated or read-only posture auditing. | EN 18031-1 `[ACM-1]`; DISA STIG `V-6806`; Zebra `device.protected_mode` & `OS Download Control` Upgrade |
| **CYB-PRO-02** *(Phase 2)* | **Tier 2 (A&D)** | **Protect (`PR.PS`) / Identify (`ID.AM`)** | **Programmatic TLS JSON Configuration & Read-Only Posture Audit API (`TCP 9243`)** | System shall provide a dedicated **JSON-over-TLS 1.3/1.2 Configuration & Audit Listener on `TCP 9243`** (alongside REST API on `TCP 443`), with cleartext `TCP 9200` permanently disabled (`"0"`). Read-only posture queries (`GET_SECURITY_POSTURE`, equivalent to `! U1 getvar`) shall allow rapid NAC/compliance verification, while state mutations (`APPLY_HARDENING_PROFILE`, equivalent to `! U1 setvar`) shall require `Security/IT Admin` mTLS or Bearer Token authentication and execute as atomic transactions. | DISA STIG `V-6783`; Zebra `ip.tls.port_json_config` (`9243`) Migration Compatibility |
| **CYB-DEC-01** *(Phase 2)* | **Tier 2 (A&D)** | **Respond (`RS.MI`) / Protect (`PR.DS`)** | **Onsite-Gated Simplified Printer Decommissioning (`NIST SP 800-88 Rev 1 Purge`)** | System shall provide a single-workflow **Secure Printer Decommissioning & Relocation Command** that executes a **NIST SP 800-88 Rev 1 Cryptographic Erase & Flash Purge** (destroying TPM/OTP Key Encryption Keys and wiping all 802.1X private keys, CA certificates, Wi-Fi configurations, user templates, and logs) and prints/exports a **Signed Sanitization Certificate**. To prevent accidental or malicious remote network bricking (DoS), execution **shall require physical onsite presence** (confirmed via physical Touchscreen Admin PIN + hardware button hold or signed USB Decommissioning Token). | NIST CSF 2.0 `Respond`; NIST SP 800-88 Rev 1; NIST SP 800-171 `3.8.3`; DISA STIG `V-6805`; Zebra Measure #6/#9 Parity |
| **CYB-LFC-01** *(Phase 2)* | **Tier 1 / 2** | **Govern (`GV.SC`) / Recover (`RC.RP`)** | **NIST CSF 2.0 Executive Framing & Legacy-to-Modern Benchtop Fleet Upgrade Matrix** | Product Management & Sales Enablement shall publish a standardized **Brady Benchtop Security Lifecycle & Fleet Refresh Matrix** mapping legacy end-of-security-support models (`BBP33`, `i3300`, `i5100`, `BMP71`) to modern EU RED / CMMC 2.0 / FIPS 140-3 protection-ready platforms (`i7500`, `i5300`, `i4311`, `S3700` + Ezurio USB Wi-Fi Dongle) aligned with NIST CSF 2.0 pillars and federal contract vehicles (GSA / TAA / SEWP). | NIST CSF 2.0 (`Govern` / `Recover`); EU CRA Support Period Mandate; Defense Installed-Base Refresh |

---

### 3.3 NIST CSF 2.0 Executive Crosswalk & Brady Legacy-to-Modern Fleet Refresh Matrix (`CYB-LFC-01`)

#### A. How Brady's 38 Security Controls Map to the NIST Cybersecurity Framework (CSF) 2.0
Government and defense buyers (guided by Zebra's *Government Security E-Book* and federal zero-trust mandates) evaluate printer fleets across the **6 NIST CSF 2.0 Functions**:

| NIST CSF 2.0 Function | Executive Value Driver for A&D / Enterprise CISOs | Mapped Brady Requirements & Capabilities |
| :--- | :--- | :--- |
| **1. `Govern (GV)`** | Establish cryptographic, supply-chain, and air-gapped policy governance across the manufacturing print fleet. | **`CYB-CRY-02`** (FIPS 140-3 Mode), **`CYB-CLD-01`** (Mode 1 Zero-Egress & Cloud Kill-Switch), **`CYB-VUL-01`** (CycloneDX SBOM/VEX), **`CYB-LFC-01`** (NDAA 889 / TAA / CRA Governance). |
| **2. `Identify (ID)`** | Continuously discover printer assets, profile NAC identity, and spot configuration risks before auditors do. | **`CYB-WIZ-01`** (Built-In Security Assessment & STIG Posture Wizard), **`CYB-PRO-02`** (`TCP 9243` Read-Only JSON-TLS Audit API), **`CYB-NET-05`** (Static IEEE OUI MAC + DHCP Option 60 NAC Profiling). |
| **3. `Protect (PR)`** | Enforce mutual 802.1X PKI auth, isolate the control plane (`Protected Mode`), encrypt CUI print jobs, lock ports/USB, and verify signed firmware. | **`CYB-NET-01`–`04`** (WPA3-192Bit, EAP-TLS, 802.11w PMF), **`CYB-CRY-01`–`04`** (TLS 1.3, TPM Keys, On-Device SCEP/EST), **`CYB-ACC-01`–`05`** (Zero Default Passwords, RBAC, Port Lockdown, RAM Zeroization, USB `VID/PID` Whitelist), **`CYB-PRO-01`** (`Protected Mode` & `OS Download Control`), **`CYB-FWL-01`** (Ingress IP Allowlist), **`CYB-SRF-01`** (`usb.mirror`/`zbi` Lockdown), **`CYB-SUM-01`** (Signed Firmware). |
| **4. `Detect (DE)`** | Achieve real-time visibility into authentication failures, unauthorized USB attempts, and RF dongle removal in the enterprise SIEM. | **`CYB-LOG-01`** (RFC 5424 Syslog over TLS `TCP 6514` with mutual cert auth + `SNMPv3 AuthPriv` traps + NTP clock sync). |
| **5. `Respond (RS)`** | Rapidly isolate wireless RF in classified bays or sanitize printers prior to relocation, maintenance, or retirement. | **`CYB-DEC-01`** (Onsite-Gated `NIST SP 800-88 Rev 1` Cryptographic Erase & Decommissioning Certificate) + **Zero-Tool Physical Ezurio USB Dongle Removal** (`< 2 sec` RF teardown). |
| **6. `Recover (RC)`** | Restore verified factory-hardened configurations and deploy offline signed firmware patches without internet access. | **`CYB-SUM-02`** (100% Offline Air-Gapped Signed Firmware Updates via BWS Desktop / HTTPS) + Atomic Signed JSON Configuration Rollback & Restore (`TCP 9243` / `V-6782`). |

#### B. Brady Benchtop Portfolio Fleet Upgrade Matrix (Legacy Models $\rightarrow$ Current Protection-Ready Models)
Just as competitors use federal cybersecurity compliance to drive hardware refresh cycles across legacy thermal printers, Brady Sales and Product Management can use the matrix below to transition defense and industrial accounts from legacy benchtop/portable models to modern **EU RED Cyber (`EN 18031-1`) & CMMC 2.0 / DISA STIG Ready** platforms:

| Legacy Brady Printer Model | Legacy Security Limitations (Why A&D ISSMs Block Network Admission) | Recommended Modern Brady Replacement + Wireless SKU | Key Cybersecurity & Operational Upgrades Delivered |
| :--- | :--- | :--- | :--- |
| **`BBP33` / `i3300`** *(Legacy Mid-Range Industrial Benchtops)* | Legacy wireless/network stack lacks WPA3-Enterprise 192-bit CNSA, FIPS 140-3 Level 1 host boundary, on-device SCEP/EST auto-renewal, `TCP 9243` JSON-TLS posture auditing, and EU RED `EN 18031-1` (`2025/2027` CRA) long-term crypto agility. | **`BradyPrinter i5300` or `i7500`** + **Ezurio Enterprise USB Wi-Fi Dongle (`450-00137` / `Summit 60`)** | Full Tier 1 (`EN 18031-1`) + Tier 2 A&D Hardened Mode (`802.1X EAP-TLS`, `FIPS 140-3`, `SCEP/EST`, `Mode 1 Zero-Egress`, `Syslog-TLS 6514`, and **Zero-Tool SCIF USB RF Removability**). |
| **`BradyPrinter i5100` / `IP Series`** *(Legacy High-Volume Benchtops)* | Static legacy network services; lacks modern TLS 1.3 AEAD cipher enforcement, kernel `nftables` ingress IP allowlisting (`CYB-FWL-01`), per-job volatile RAM CUI zeroization (`V-6801`), and cryptographic USB `VID/PID` whitelisting. | **`BradyPrinter i7500` (Flagship Smart Industrial Benchtop)** + **Ezurio USB Wi-Fi Dongle** | Smart-core high-precision benchtop with full 38-point Zebra PrintSecure parity, `TCP 9243` JSON-TLS API, built-in Security Assessment Wizard, and onsite-gated `NIST SP 800-88` decommissioning. |
| **`BBP35` / `BBP37`** *(Legacy Multicolor & Cut Safety/Facility Printers)* | Older network interface architecture not designed for CMMC 2.0 Level 2 `802.1X EAP-TLS` + `SNMPv3 AuthPriv` + `Syslog-TLS` SIEM telemetry. | **`BradyJet / S3700` Multicolor & Cut Sign/Label Printer** + **Ezurio USB Wi-Fi Dongle** | Brings enterprise 802.1X wireless admission, RBAC operator separation, and EU RED `EN 18031-1` compliance to facility EHS & pipe-marking workflows. |
| **`BMP71` / Legacy Portable Printers** *(Used on Defense Assembly Carts)* | Non-upgradable legacy wireless or USB-only connectivity; no centralized PKI certificate lifecycle or SIEM audit trail. | **`M611` / `M710` or Cart-Mounted `i4311` / `i5300`** + **Ezurio USB Wi-Fi Dongle** | Enables mobile defense cart deployments where operators can physically unplug the Ezurio USB Wi-Fi Dongle before entering a classified SCIF bay (`DoDI 8420.01`). |

---

## Part 4: Certifications, Forms, & Customer Gatekeeper Documentation Dossier

To "easily sell into Aerospace & Defense markets like Lockheed Martin" while passing European/UK regulatory gates, Brady Product Management, Compliance, and Sales Enablement must prepare **four standardized documentation & certification packages**.

```mermaid
flowchart TD
    Root["Brady Connected Benchtop + Wi-Fi Dongle<br>Master Compliance & Sales Enablement Dossier"]
    
    Root --> CatA["Package A: A&D Customer InfoSec<br>& Network Admission Kit"]
    Root --> CatB["Package B: Software Transparency<br>& Vulnerability (SBOM/PSIRT) Kit"]
    Root --> CatC["Package C: Defense Supply Chain<br>& Cryptographic Provenance Kit"]
    Root --> CatD["Package D: Accredited Lab<br>Regulatory Intake & Test Kit"]

    CatA --> A1["1. Enterprise Security & STIG Hardening Guide"]
    CatA --> A2["2. Port, Protocol, & Service Matrix (PPSM)"]
    CatA --> A3["3. Architecture & Zero-Egress Data Flow Diagram"]
    CatA --> A4["4. 802.1X EAP-TLS & NAC (Cisco ISE/ClearPass) Integration Guide"]

    CatB --> B1["1. CycloneDX / SPDX Machine-Readable SBOM (Printer + Ezurio)"]
    CatB --> B2["2. VEX / CVE Clean-Release Attestation Report"]
    CatB --> B3["3. Brady PSIRT Policy & EU CRA 24hr/72hr Incident SLA"]

    CatC --> C1["1. NIST CMVP FIPS 140-3 Certificate Mapping Letter"]
    CatC --> C2["2. NDAA Section 889 Part A & B Compliance Representation"]
    CatC --> C3["3. TAA (Trade Agreements Act) Country-of-Origin Certificate"]
    CatC --> C4["4. Pre-Completed Exostar / SIG Lite / NIST 800-171 Vendor Questionnaire"]

    CatD --> D1["1. EU RED Cyber (EN 18031-1) Lab Intake Form & Asset Risk Analysis"]
    CatD --> D2["2. EU CRA Technical Documentation File & EU DoC"]
    CatD --> D3["3. UK PSTI Statement of Compliance (SoC)"]
```

### 4.1 Comprehensive Catalog of Required Certifications, Forms, and Templates

#### Category A: A&D Customer InfoSec & Network Admission Kit (For Lockheed Martin IT / Cyber Risk)
When a Lockheed Martin or Northrop Grumman manufacturing engineer wants to connect a Brady benchtop printer to the plant wireless network, the request goes through an internal **Information System Security Manager (ISSM) / Network Access Control Board**. They require:

1. **Ports, Protocols, and Services Management (PPSM) Matrix (Spreadsheet / PDF Form):**
   - **What it is:** A mandatory DoD/A&D table listing every single TCP/UDP port the device listens on or initiates outbound connections to, the protocol (e.g., TCP 631 IPPS, TCP 443 HTTPS, UDP 123 NTP, TCP 6514 Syslog-TLS), default state (Enabled/Disabled), encryption method, and business justification.
2. **System Architecture & Zero-Egress Data Flow Diagram (DFD):**
   - **What it is:** A visual network boundary diagram showing: (a) USB boundary between Ezurio dongle and Benchtop Printer, (b) 802.1X EAP-TLS handshake to Customer RADIUS/NAC, (c) Local print stream from BWS Desktop / MES, and (d) explicit attestation of **Zero External Internet/Cloud Egress** when operating in Offline/A&D Mode, plus **Zero Non-Volatile Storage of Label Print Data (CUI)**.
3. **Brady Benchtop Printer Security Hardening & DISA STIG Alignment Guide:**
   - **What it is:** A step-by-step checklist mapping the printer's security controls against the **DISA Network Printer / Multifunction Device STIG** and **DISA Wireless STIG** (showing how to enable FIPS Mode, disable Port 9100/HTTP/SNMPv1-v2, configure 802.1X EAP-TLS, lock USB ports, and point Syslog-TLS to the customer SIEM).
4. **802.1X & NAC Interoperability Application Note (Cisco ISE & Aruba ClearPass):**
   - **What it is:** Exact step-by-step recipe for Customer Network Admins showing how to load a PKCS#12 / SCEP certificate onto the printer and configure the device profile in Cisco ISE / Aruba ClearPass.

#### Category B: Software Transparency & Vulnerability Management Kit (SBOM / CVE / PSIRT)
1. **Combined End-Product SBOM (`CycloneDX JSON/XML` + `SPDX`):**
   - **What it is:** Combines **Ezurio's upstream SBOM** (Slide 13: Wi-Fi/BT Radio Stack, `sdcsupp` Summit Supplicant, Linux Backports driver) with **Brady's Host Printer OS SBOM** into a single CISA-compliant SBOM package delivered upon customer request under NDA or via Brady's Security Center.
2. **CVE Vulnerability Scan & VEX (Vulnerability Exploitability eXchange) Attestation Report:**
   - **What it is:** Required both by **EU RED Cyber `EN 18031-1 [GEC-1]`** (Slide 8: *"Up-to-date software with no publicly known exploitable vulnerabilities — Requires inspection of SBOM for known CVEs"*) and A&D InfoSec teams. Lists any known CVEs in third-party libraries and provides a formal VEX justification (`not_affected` / `fixed`) prior to shipment.
3. **Coordinated Vulnerability Disclosure (CVD) & PSIRT SLA Policy Statement:**
   - **What it is:** Documents Brady's public vulnerability reporting channel (`security@bradycorp.com`), remediation SLAs (e.g., Critical CVEs patched within 30 days), defined **Support Period** (mandatory under **EU CRA** and **UK PSTI**), and **EU CRA Article 11/14 mandatory 24-hour early warning / 72-hour vulnerability notification process** (effective **Sept 11, 2026**, Slide 16).

#### Category C: Defense Supply Chain & Cryptographic Certifications (Procurement Gatekeepers)
1. **NIST CMVP FIPS 140-3 Cryptographic Module Validation Mapping Letter:**
   - **What it is:** Formal engineering declaration citing the exact **NIST CMVP Certificate Number(s)** for the cryptographic module used by the printer/dongle system (e.g., Ezurio Summit FIPS 140-3 Level 1 module / Linux OpenSSL FIPS 140-3 Provider), explaining how to place the printer into validated FIPS Mode.
2. **NDAA Section 889 (FAR 52.204-24 / 52.204-25 / 52.204-26) Representation Form:**
   - **What it is:** Mandatory U.S. defense flow-down certification signed by Brady certifying that neither the benchtop printer nor the Ezurio USB Wi-Fi dongle contains "covered telecommunications equipment or services" from Huawei, ZTE, Hytera, Hikvision, Dahua, or their affiliates. *(Verified via Track 1A/2C silicon lineage: Infineon CYW4373E / NXP 88W8997/IW611).*
3. **Trade Agreements Act (TAA - FAR 52.225-5) Country-of-Origin Certificate:**
   - **What it is:** Certifies that the USB Wi-Fi dongle and printer are manufactured/substantially transformed in the United States or a TAA-designated country (critical for GSA Schedules, DoD contracts, and Lockheed Martin direct government program purchases).
4. **Pre-Completed Defense Vendor Cyber Questionnaires (Exostar / SIG Lite / HECVAT / CAIQ):**
   - **What it is:** Standard pre-answered questionnaire responses for **Lockheed Martin's Exostar P2P / Cyber Risk Portal**, **DFARS 252.204-7012**, and **NIST SP 800-171 / CMMC Level 2** device-level applicability (explicitly clarifying that the printer operates on-premise with zero Brady cloud storage of customer CUI when deployed in Mode 1).

#### Category D: Accredited Test Lab Regulatory Intake & Conformity Kit (Eurofins / Element)
As highlighted on **Slide 12 & 13 of the Ezurio presentation**, the **RED Cybersecurity Assessment Process takes 7–14 weeks end-to-end** (`1 wk RFQ -> 2-6 wks Intake Forms -> 1 wk Conceptual Assessment -> 2-4 wks Functional Assessment -> 1 wk Test Report -> 1 wk NB Certificate`). The biggest bottleneck (2–6 weeks!) is completing the **Lab Intake Forms**:

1. **EN 18031-1 Lab Intake Form & Asset Identification Dossier:**
   - **What it is:** The structured intake submission for **Eurofins (Thami Elldrissi)** or **Element (Alexander Toohie)** (Slide 17) detailing:
     - **Product Architecture & Interfaces:** Physical & logical interfaces (Wi-Fi 802.11ac/ax, Bluetooth, USB 2.0 Host/Device, Ethernet, Touchscreen UI).
     - **Security Assets:** Admin credentials, 802.1X EAP-TLS private keys, firmware signing public keys, TLS session keys, configuration settings.
     - **Network Assets:** Wi-Fi interface, IP stack, bandwidth/connection handling (`Article 3.3(d)` protection against botnet/DoS abuse).
     - **Privacy & Financial Assets (`Articles 3.3(e)` & `3.3(f)` Applicability Risk Analysis):** Formal **"Not Applicable" Risk Assessment Rationale** demonstrating that an industrial B2B benchtop thermal printer + Wi-Fi dongle does *not* process consumer personal/location/wearable/child data (`Article 3.3(e)` / `EN 18031-2`) and does *not* process monetary/virtual currency transactions (`Article 3.3(f)` / `EN 18031-3`), scoping the mandatory functional testing strictly to **`Article 3.3(d)` (`EN 18031-1`)**!
   - **How Ezurio Helps (Slide 13):** Ezurio provides **on-demand support for Intake Forms** scoped to their radio stack, plus the radio stack SBOM & CVE report.

---

## Part 5: Standardized ADO Feature & Step-Value User Story Decomposition

In accordance with **Brady Global Product Management Rules**, below is the ready-to-use **Azure DevOps (ADO) Feature & Modular Step-Value User Story** structure for implementing this capability in the `Product Management` backlog.

### Proactive Planning Attributes
- **Target Iteration / Release Version (`System.IterationPath`):** `Product Management\FY27\Q2` *(or aligned with target Benchtop Firmware / Dongle release)*
- **Application / Product Tag (`System.Tags`):** `Benchtop Printers; Wi-Fi Dongle; Cybersecurity; A&D; RED Cyber`
- **Priority:** `1` (Regulatory & Tier-1 A&D Market Blocker)
- **Standardized Target Personas:** `IT Admins & Enterprise Operations`, `EHS & Compliance Officers`, `Supply Chain & Traceability Managers`

---

### Feature 1: Enterprise & A&D Secure Wireless Connectivity (Ezurio USB Wi-Fi Dongle Integration)

- **User Pain Point:** `IT Admins & Enterprise Operations` at Aerospace & Defense primes (such as Lockheed Martin) and regulated European industrial facilities cannot deploy Brady benchtop printers onto wireless factory networks because consumer-grade Wi-Fi dongles lack enterprise 802.1X certificate authentication, FIPS 140-3 validated encryption, zero-egress air-gapped enforcement, and EU RED Cyber (`EN 18031-1`) / CRA end-product compliance.
- **User Value:** Enables `IT Admins & Enterprise Operations` and `Supply Chain & Traceability Managers` to rapidly pass Defense InfoSec / NAC audits (Cisco ISE, Aruba ClearPass, DISA STIGs) and EU regulatory gates, allowing flexible wireless placement of benchtop printers across dynamic manufacturing cells without running Ethernet drops.
- **Feature Summary:** Integrate an enterprise-grade Ezurio USB Wi-Fi module (`Sterling-LWB5+ 450-00137` or `Summit 60`) with the Brady benchtop printer OS (`Summit Supplicant` + FIPS 140-3 cryptographic module), delivering Tier 1 Global Regulatory Compliance (EU RED Cyber `EN 18031-1`, EU CRA, UK PSTI) and Tier 2 A&D Enterprise Overlay capabilities (WPA3-Enterprise, 802.1X EAP-TLS, SCEP PKI, Zero-Egress Mode, USB VID/PID Port Locking, and a complete Customer InfoSec Readiness Dossier).
- **Feature Rollup Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`):**
  1. Benchtop printer + Ezurio USB Wi-Fi dongle passes full **EN 18031-1 (RED Article 3.3d)** functional testing at an accredited lab (Eurofins/Element) with zero unmitigated exploitable CVEs in the combined SBOM (`[GEC-1]`).
  2. System authenticates successfully to **WPA2/WPA3-Enterprise ( including 192-bit Suite B)** wireless networks via **802.1X EAP-TLS** against Cisco ISE and Aruba ClearPass RADIUS servers.
  3. System supports an administrator-enforced **FIPS 140-3 Validated Cryptographic Mode** and **Zero-Egress Air-Gapped OT Mode** (blocking all external internet call-homes and unencrypted legacy protocols by default).
  4. Physical removal of the USB Wi-Fi dongle cleanly tears down the wireless interface within $\le$ 2 seconds without printer errors, and USB Host Port Whitelisting blocks unauthorized USB storage/HID devices.
  5. Complete Customer InfoSec & Regulatory Dossier (SBOM, VEX, PPSM Port Matrix, STIG Hardening Guide, NDAA 889/TAA declarations, and FIPS certificate mapping) is published for Sales/Customer onboarding.
  6. Programmatic JSON-over-TLS (`TCP 9243`) configuration & read-only posture auditing API, Control-Plane `Protected Mode`, built-in **Security Assessment Wizard**, and onsite-gated **NIST SP 800-88 Cryptographic Erase Decommissioning** are verified across both local Web UI and Brady Workstation Desktop.

---

### Modular "Step-Value" Child User Stories

#### User Story 1.1: Baseline Secure-by-Default Wireless Stack & EU RED Cyber (`EN 18031-1`) Hardening (Tier 1 MVP)
- **Target Persona:** `IT Admins & Enterprise Operations`
- **User Pain Point:** `IT Admins & Enterprise Operations` and European compliance officers cannot legally import or connect wireless benchtop printers after the August 1, 2025 EU RED Cyber (`EN 18031-1`) mandate if the printer ships with default universal passwords, open legacy ports, or unsigned wireless firmware updates.
- **User Value:** Provides immediate legal market entry across the EU/UK and baseline network protection by ensuring the printer + Ezurio USB dongle ships secure-by-default with signed firmware updates and zero universal default passwords.
- **User Story:** As an `IT Admin & Enterprise Operations` manager, I want the benchtop printer and Ezurio USB Wi-Fi dongle to enforce unique admin credentials, disable insecure legacy network ports by default, and verify cryptographic signatures on all firmware updates so that the device complies with EU RED Cyber (`EN 18031-1`), UK PSTI, and baseline enterprise security policies out of the box.
- **Possible Implementation Solution:**
  - Integrate Ezurio Linux Backports driver and radio firmware for the `Sterling-LWB5+ USB Adapter (450-00137)` into the host printer Linux BSP.
  - Enforce unique per-printer default admin password (or mandatory first-boot password setup) with brute-force backoff (`[ACM-1]`, `[AUM-1]`).
  - Disable Telnet, FTP, HTTP, SNMPv1/v2c, and unencrypted Wi-Fi modes by default (`[GEC-1]`).
  - Wrap the Ezurio radio firmware binary inside the printer's RSA-3072/ECDSA-384 signed firmware update bundle with anti-rollback verification (`[SUM-1]`, `[SUM-2]`).
- **Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`):**
  1. Attempted admin login over Web UI or network API without setting or entering the unique device password is rejected (`[ACM-1]`, `[AUM-1]`).
  2. Nmap/Nessus scan against the printer's Wi-Fi IP in factory-default state confirms zero open cleartext management ports (Telnet 23, FTP 21, HTTP 80, SNMP 161 v1/v2c closed) (`[GEC-1]`).
  3. Tampered or unsigned firmware update images (for either host OS or Ezurio Wi-Fi firmware) are rejected during both offline (BWS/USB) and connected OTA update flows (`[SUM-1]`, `[SUM-2]`).
  4. Combined CycloneDX/SPDX SBOM and CVE/VEX report shows zero unmitigated high/critical exploitable CVEs (`[GEC-1]`).

#### User Story 1.2: 802.1X EAP-TLS, WPA3-Enterprise, & Automated PKI Certificate Management (Tier 2 A&D Network Admission)
- **Target Persona:** `IT Admins & Enterprise Operations`
- **User Pain Point:** `IT Admins & Enterprise Operations` at Aerospace & Defense facilities (e.g., Lockheed Martin) prohibit Pre-Shared Key (PSK) Wi-Fi on manufacturing floors and require every wireless endpoint to authenticate via IEEE 802.1X with X.509 digital certificates and NAC profiling.
- **User Value:** Allows the benchtop printer to seamlessly join high-security 802.1X enterprise wireless networks and automate certificate renewals without manual IT touchpoints at every printer cart.
- **User Story:** As an `IT Admin & Enterprise Operations` engineer at an Aerospace & Defense plant, I want to configure the benchtop printer's Ezurio Wi-Fi connection with WPA3-Enterprise (including 192-bit mode), 802.1X EAP-TLS mutual certificate authentication, and SCEP/EST automated certificate enrollment so that the printer is admitted by Cisco ISE / Aruba ClearPass NAC policies.
- **Possible Implementation Solution:**
  - Integrate **Ezurio Summit Supplicant (`sdcsupp`)** (or enterprise `wpa_supplicant` compiled with Suite-B 192-bit & TLS 1.3 support) on the host printer OS.
  - Provide Web UI / REST API / BWS configuration workflows to upload Root CA, Intermediate CA, and Client X.509 certificates (PEM/PKCS#12) into hardware-backed encrypted storage (`[SSM-1]`, `[CCK-1]`), plus SCEP/EST auto-enrollment client.
  - Enforce deterministic MAC address behavior (MAC randomization off) and IEEE 802.11w Protected Management Frames (PMF).
- **Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`):**
  1. Printer successfully associates and authenticates to WPA2-Enterprise and WPA3-Enterprise (128-bit and 192-bit Suite B) WLANs using 802.1X EAP-TLS, PEAP-MSCHAPv2, and EAP-TTLS.
  2. Private keys for installed X.509 client certificates cannot be exported or read in plaintext via any UI, API, or configuration backup export (`[SSM-1]`, `[CCK-1]`).
  3. Printer automatically enrolls and renews its 802.1X client certificate via SCEP/EST against a Microsoft AD CS / Cisco ISE test server.

#### User Story 1.3: FIPS 140-3 Validated Cryptographic Mode & Encrypted Print Channels (Tier 2 Defense Data-in-Transit)
- **Target Persona:** `EHS & Compliance Officers` / `IT Admins & Enterprise Operations`
- **User Pain Point:** Defense contractors operating under NIST SP 800-171 / CMMC Level 2 cannot transmit Controlled Unclassified Information (CUI)—such as defense part markings and UID barcodes—over wireless links unless the cryptographic module is FIPS 140-3 validated and print streams are encrypted.
- **User Value:** Guarantees that wireless authentication and label print data in transit meet federal/DoD cryptographic mandates and volatile memory is sanitized after printing.
- **User Story:** As an `IT Admin & Enterprise Operations` compliance lead, I want to enable a FIPS 140-3 validated cryptographic mode on the printer and send print jobs over TLS-encrypted channels (IPPS / Raw-TLS) with automatic volatile RAM sanitization so that CUI label data is protected in transit and at rest.
- **Possible Implementation Solution:**
  - Integrate Ezurio's Summit FIPS 140-3 Level 1 validated software cryptographic boundary (or OpenSSL 3.x FIPS 140-3 Provider on the host Linux OS with Wi-Fi chip hardware crypto offloaded to the validated host boundary as required by the FIPS Security Policy).
  - Support IPP over TLS (Port 631) and Raw Print over TLS from Brady Workstation Desktop.
  - Zeroize print job bitmap buffers in RAM immediately upon job completion or cancellation.
- **Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`):**
  1. Enabling "FIPS 140-3 Mode" restricts all TLS, SSH, HTTPS, and 802.1X cryptographic operations strictly to the NIST CMVP-validated module algorithms and executes power-on self-tests (POST) on boot.
  2. Print jobs sent from Brady Workstation Desktop over Wi-Fi use TLS 1.2/1.3 encryption, verified via packet capture showing zero cleartext ZPL/BPL/label payload data.
  3. Memory dump after print job completion confirms zero residual label payload data in volatile or non-volatile memory.

#### User Story 1.4: Zero-Egress Air-Gapped Mode, Physical USB RF Removability, & SIEM Audit Logging (Tier 2 A&D Shop-Floor Operations)
- **Target Persona:** `IT Admins & Enterprise Operations`
- **User Pain Point:** A&D facilities often operate air-gapped or zero-internet-egress manufacturing enclaves and require the ability to physically remove RF transmitters when moving equipment near classified/SCIF bays while preventing rogue USB thumb drives from being plugged into the vacated USB port.
- **User Value:** Gives A&D security officers total confidence that the printer will never attempt unauthorized cloud call-homes, can be physically converted to a non-RF printer in seconds by unplugging the Ezurio dongle, and blocks unauthorized USB devices.
- **User Story:** As an `IT Admin & Enterprise Operations` security officer, I want to lock the printer into a "Zero-Egress Local Mode," restrict the USB host port strictly to the approved Ezurio Wi-Fi dongle (`VID/PID` whitelist), and stream security events over Syslog-TLS so that the printer complies with air-gapped shop-floor and DISA STIG physical/audit controls.
- **Possible Implementation Solution:**
  - Implement an OS-level `Zero-Egress Mode` toggle that drops all outbound traffic to non-local subnets (blocking cloud telemetry/updates) while permitting local subnet print, RADIUS, SCEP, NTP, and Syslog-TLS.
  - Implement Linux `udev` / USB authorization rules allowing only the approved Ezurio USB Wi-Fi dongle `VID/PID` while rejecting USB mass storage (`usb-storage`) and unauthorized HID devices.
  - Stream RFC 5424 Syslog over TLS for auth, config, firmware, and USB hotplug events.
- **Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`):**
  1. In Zero-Egress Mode, packet capture over 24 hours confirms zero DNS queries or outbound packets to external/internet IP addresses.
  2. Unplugging the Ezurio USB dongle cleanly disables the Wi-Fi stack within $\le$ 2 seconds; plugging an unauthorized USB flash drive or keyboard into the port is blocked and generates a Syslog-TLS security alert.

#### User Story 1.5: Programmatic Security Provisioning, Posture Assessment Wizard, & Onsite NIST 800-88 Decommissioning (Phase 2 PrintSecure & SGD Parity)
- **Target Persona:** `IT Admins & Enterprise Operations`
- **User Pain Point:** `IT Admins & Enterprise Operations` managing hundreds of industrial printers across defense and enterprise plants face three operational bottlenecks: (1) manually auditing 38+ individual port, firewall, and protocol settings per printer is slow and error-prone without an automated posture scoring wizard; (2) legacy printers that accept unauthenticated configuration commands (`! U1 setvar` or `^KP`/`^JUF`) over raw print sockets (`9100`/`6101`/`9300`) allow any compromised PC with print access to alter security policies; and (3) retiring or relocating a printer out of a classified/CUI area requires a provable **NIST SP 800-88** cryptographic sanitize wipe that cannot be triggered maliciously over the remote network.
- **User Value:** Enables `IT Admins & Enterprise Operations` to automatically audit live printer compliance against **DISA STIG**, **CMMC 2.0**, and **EU RED `EN 18031-1`** baselines in seconds, push atomic JSON-over-TLS (`TCP 9243`) hardening profiles with full control-plane isolation (`Protected Mode`), and safely decommission or relocate printers onsite with a verifiable `NIST SP 800-88 Rev 1` sanitization record.
- **User Story:** As an `IT Admin & Enterprise Operations` security engineer, I want to run an automated **Security Assessment & STIG Posture Wizard**, manage printer hardening via an authenticated **JSON-over-TLS (`TCP 9243`) API** isolated from raw print ports (`Protected Mode`), and execute an **onsite-gated `NIST SP 800-88` Cryptographic Erase** when retiring or relocating a printer so that I can maintain continuous compliance across the entire printer lifecycle without risking in-band command injection or remote denial-of-service wiping.
- **Possible Implementation Solution:**
  - **Control-Plane `Protected Mode` & Port Zeroing (`CYB-PRO-01`, `CYB-SRF-01`):** Permanently isolate the print parser (`bpld`/`zpld` on `TCP 631`/`9143`/`9100`) from administrative state mutations; explicitly bind secondary cleartext raw/JSON listeners (`TCP 6101`, `TCP 9200`, `TCP 9300`, and raw capture channels) to `"0"` (closed) in Mode 1, and disable USB auto-mirroring (`usb.mirror`) and on-printer scripting (`zbi`).
  - **Programmatic JSON-over-TLS Configuration & Read-Only Audit API (`CYB-PRO-02`, `CYB-FWL-01`):** Expose a TLS 1.3/1.2 JSON endpoint on `TCP 9243` (and HTTPS `TCP 443`) supporting unmutating `GET_SECURITY_POSTURE` queries (`! U1 getvar` parity) and mTLS/RBAC-authenticated `APPLY_HARDENING_PROFILE` atomic transactions (`! U1 setvar` parity), including kernel `nftables` source-IP/CIDR ingress allowlisting (`security.firewall.ingressAllowlistCidrs`).
  - **Built-In Security Assessment & Hardening Wizard (`CYB-WIZ-01`):** Integrate a compliance scoring engine into the Printer HTTPS Web UI and **Brady Workstation Desktop** that queries all 38 security controls, flags High/Medium/Low deviations against **DISA Printer/WLAN STIGs** and **EN 18031-1**, and exports/applies a one-click remediation profile.
  - **Onsite-Gated `NIST SP 800-88 Rev 1` Decommissioning (`CYB-DEC-01`):** Implement a cryptographic purge routine that destroys TPM 2.0 / OTP Key Encryption Keys (KEKs) and overwrites all 802.1X private keys, CA certs, Wi-Fi profiles, templates, and logs—strictly gated by physical onsite confirmation (local Touchscreen Admin PIN + physical button hold or signed USB Decommissioning Token) and generating a signed **NIST SP 800-88 Sanitization Certificate**.
- **Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`):**
  1. Sending in-band configuration commands (`! U1 setvar`, password change `^KP`, or factory reset `^JUF` equivalents) over any print channel (`TCP 631`, `9143`, `9100`) is rejected and logged as a security alert in `Protected Mode`, while read-only posture queries over `TCP 9243` TLS succeed (`CYB-PRO-01`, `CYB-PRO-02`).
  2. Port scan in Mode 1 confirms `TCP 9100`, `TCP 6101` (Alternate Raw), `TCP 9200` (Cleartext JSON), and `TCP 9300` (Single-Conn) are set to `"0"` (closed), and packets from source IPs outside `security.firewall.ingressAllowlistCidrs` are dropped by the printer's kernel firewall (`CYB-SRF-01`, `CYB-FWL-01`).
  3. Running the **Brady Security Assessment Wizard** against a factory-default printer accurately identifies all unhardened settings, assigns a risk score mapped to **DISA STIG / EN 18031-1**, and brings the printer to 100% STIG compliance in a single atomic `TCP 9243` JSON-TLS transaction (`CYB-WIZ-01`).
  4. Attempting to trigger the **Printer Decommissioning (`NIST SP 800-88 Purge`)** command remotely over Wi-Fi/Ethernet without physical onsite confirmation (Touchscreen Admin PIN / physicalUSB token) is rejected; executing it onsite wipes all PKI private keys, certificates, and network configs in $< 30\text{ seconds}$ and outputs a verifiable Sanitization Certificate (`CYB-DEC-01`).

---

## Part 6: Ready-to-Use Research & Compliance Templates

### Template 1: EU RED Cyber (`EN 18031-1`) Lab Intake & Asset Applicability Matrix
*(Prepared for submission to Eurofins / Element during the Week 2–6 Intake Phase shown on Ezurio Slide 12)*

| RED Cyber Article / Standard | Scope & Applicability to Brady Benchtop Printer + Ezurio USB Dongle | Formal Risk Assessment / Declaration for Lab Intake Form |
| :--- | :--- | :--- |
| **Article 3.3(d) — `EN 18031-1`**<br>*(Protection of Network & Prevention of Harm/Misuse)* | **APPLICABLE (MANDATORY)**<br>The benchtop printer + Ezurio USB Wi-Fi dongle connects to IP networks and can communicate directly or indirectly over the internet. | Full conceptual and functional assessment against `EN 18031-1` mechanisms (`ACM`, `AUM`, `SUM`, `SSM`, `SCM`, `CCK`, `GEC`, `CRY`, `RLM`). Supported by Ezurio radio stack SBOM/CVE report + Brady host OS SBOM/CVE report. |
| **Article 3.3(e) — `EN 18031-2`**<br>*(Protection of Personal Data, Location Data, & Childcare/Wearables)* | **NOT APPLICABLE (EXEMPT VIA RISK ANALYSIS)**<br>Industrial B2B thermal label printer used for wire markers, asset tags, and safety signage. Does not process consumer PII, GPS location tracking, or wearable/child data. | Submit formal **"Not Applicable" Asset Risk Analysis** in the Lab Intake Form documenting that no personal/location privacy assets exist on the device. |
| **Article 3.3(f) — `EN 18031-3`**<br>*(Protection Against Fraud / Financial & Virtual Currency Data)* | **NOT APPLICABLE (EXEMPT VIA RISK ANALYSIS)**<br>Device does not process payment cards, banking transactions, or cryptocurrency. | Submit formal **"Not Applicable" Asset Risk Analysis** in the Lab Intake Form documenting that no financial/monetary assets exist on the device. |

---

### Template 2: A&D Customer Ports, Protocols, and Services Matrix (PPSM)
*(Standard template required by Lockheed Martin / DoD ISSMs prior to approving wireless network admission)*

| Port & Protocol | Service Name | Direction | Default Factory State | Tier 2 A&D Hardened State | Encryption / Auth Method | Business Justification |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **UDP/TCP (EAPOL)** | IEEE 802.1X / WPA3-Enterprise | Bidirectional (L2) | Configurable | **Enabled** | EAP-TLS (X.509 Mutual Auth) + AES-CCMP / GCMP-256 | Mandatory wireless network admission & NAC authentication (Cisco ISE / ClearPass). |
| **TCP 443** | HTTPS Web Admin / REST API / SCEP | Inbound / Outbound | **Enabled** | **Enabled (RBAC Locked)** | TLS 1.3 / TLS 1.2 (FIPS 140-3 Ciphers) | Local security administration, PKI certificate enrollment, and signed firmware upload. |
| **TCP 631** | IPPS (Secure Internet Printing Protocol) | Inbound | **Enabled** | **Enabled (Ingress IP Allowlisted)** | TLS 1.3 / TLS 1.2 | Encrypted label print job submission from Brady Workstation / ERP / MES. |
| **TCP 9143** | Raw Print over TLS (`ip.tls.port` Socket) | Inbound | **Enabled** | **Enabled (Ingress IP Allowlisted)** | TLS 1.3 / TLS 1.2 (FIPS 140-3 Module) | Encrypted raw BPL/ZPL socket printing; strictly isolated from admin control plane (`Protected Mode`). |
| **TCP 9243** | Encrypted JSON Config & Posture Audit API (`ip.tls.port_json_config`) | Inbound | **Enabled** | **Enabled (mTLS / RBAC Admin Locked)** | TLS 1.3 / TLS 1.2 + Admin Auth for `set` | Programmatic JSON configuration (`setvar` parity) and read-only live STIG posture auditing (`getvar` parity). |
| **TCP 9100 / 6101 / 9200 / 9300** | Primary Raw (`9100`), Alternate Raw (`6101`), Cleartext JSON (`9200`), Single-Conn (`9300`) | Inbound | Disabled (`"0"`) | **DISABLED (`"0"` — All Zeroed)** | Cleartext (Blocked in Mode 1 FIPS Profile) | Legacy unencrypted print and JSON config listeners; explicitly set to `"0"` (closed) in Mode 1 (`DISA STIG V-97711`). |
| **TCP 6514** | Syslog over TLS (RFC 5424) | Outbound (Local Subnet) | Disabled | **Enabled** | TLS 1.2 / 1.3 Mutual Auth | Forwarding security audit logs to customer SIEM. |
| **UDP 123** | NTP (Network Time Protocol) | Outbound (Local Subnet) | Enabled | **Enabled (Local NTP Only)** | NTP Symmetric Auth / NTS | Accurate system clock required for X.509 certificate validity and audit log timestamps. |
| **TCP 21 / 23 / 80, UDP 161 (v1/v2c), UDP 5353** | FTP, Telnet, HTTP, SNMPv1/v2c, mDNS/Bonjour | Inbound / Broadcast | **Disabled** | **Permanently Disabled** | N/A (Removed / Blocked) | Eliminates cleartext protocols and lateral movement attack surface (`EN 18031-1 [GEC-1]` & DISA STIG). |

---

## Glossary of Cybersecurity, Regulatory, & Product Management Terms

| Term / Acronym | Full Name | Definition & Relevance to Brady Connected Benchtop Printers |
| :--- | :--- | :--- |
| **802.1X (`EAP-TLS` / `PEAP` / `TTLS`)** | **IEEE 802.1X Port-Based Network Access Control** | Enterprise Layer-2 authentication standard required by Aerospace & Defense (A&D) wireless networks. **EAP-TLS** performs mutual X.509 certificate authentication between the printer and the RADIUS server (`CYB-NET-02`). |
| **ADO** | **Azure DevOps** | Brady's Product Management work-item tracking platform (`https://dev.azure.com/BradyCorp1/Product%20Management`) used to manage standardized **Features** and modular **Step-Value User Stories**. |
| **CMMC 2.0** | **Cybersecurity Maturity Model Certification 2.0** | U.S. Department of Defense (DoD) program (`32 CFR Part 170` / `DFARS 252.204-7012`) requiring defense contractors at **Level 2** to enforce all 110 controls in **NIST SP 800-171** across any asset handling Controlled Unclassified Information (CUI). |
| **CMVP & FIPS 140-3** | **Cryptographic Module Validation Program / Federal Information Processing Standard 140-3** | U.S./Canadian federal standard for validating cryptographic modules. In Architecture A, the host Linux CPU executes the **Ezurio Summit FIPS 140-3 Level 1 Software Cryptographic Module** (`Certs #5090 / #5054`) with Wi-Fi silicon hardware encryption bypassed (`swcrypto=1`). |
| **CNSA (Suite B 192-Bit)** | **Commercial National Security Algorithm Suite** | NSA cryptographic baseline enforced in **WPA3-Enterprise 192-bit mode** (`ECDSA-P384`, `ECDHE-P384`, `AES-256-GCMP`, `BIP-GMAC-256`) for high-assurance defense wireless networks (`CYB-NET-03`). |
| **CUI** | **Controlled Unclassified Information** | Federal/defense non-classified technical data requiring safeguarding—such as `MIL-STD-130` Unique Item Identifiers (UID), defense part numbers, and ITAR/EAR markings sent to a label printer (`CYB-ACC-04`). |
| **CVD & PSIRT** | **Coordinated Vulnerability Disclosure & Product Security Incident Response Team** | Brady's formal vulnerability intake, triage, and patching function (`security@bradycorp.com`), required under **EU CRA Article 14** (24-hour early warning / 72-hour notification) and **UK PSTI**. |
| **CycloneDX & SPDX (SBOM)** | **Software Bill of Materials Standards** | Machine-readable inventory formats (JSON/XML) listing all open-source and third-party software components in the combined **Brady Printer OS + Ezurio Radio Stack** (`CYB-VUL-01`). |
| **DISA STIG** | **Defense Information Systems Agency Security Technical Implementation Guide** | Mandatory DoD configuration hardening checklists—specifically the **DISA MFD & Network Printer STIG** and **DISA WLAN STIG**—categorizing findings into **CAT I (High)**, **CAT II (Medium)**, and **CAT III (Low)**. |
| **EN 18031-1 / -2 / -3** | **Harmonized European Standards for EU RED Cybersecurity** | Harmonized standards published in the Official Journal of the EU (`Decision (EU) 2025/138`) for Radio Equipment Directive Articles `3.3(d)` (Network Protection — `EN 18031-1`), `3.3(e)` (Privacy — `EN 18031-2`), and `3.3(f)` (Fraud — `EN 18031-3`). Mandatory **August 1, 2025**. |
| **EU CRA** | **European Union Cyber Resilience Act (`Regulation (EU) 2024/2847`)** | Horizontal EU law mandating secure-by-default design, 5-year+ security support periods, SBOMs, and 24-hour active-exploit reporting (`Sept 11, 2026`), with full CE marking enforcement on **December 11, 2027**. |
| **EU RED (`2014/53/EU`)** | **EU Radio Equipment Directive** | European framework governing wireless devices; **Delegated Regulation (EU) 2022/30** activated cybersecurity requirements under Articles `3.3(d/e/f)` effective August 1, 2025. |
| **Exostar (`CCRA`)** | **Exostar Corporate Cyber Risk Assessment / P2P Portal** | The third-party supply-chain and cybersecurity onboarding portal used by **Lockheed Martin**, **RTX**, **Northrop Grumman**, and **Boeing** to vet vendor compliance with NIST 800-171, NDAA 889, and TAA. |
| **MRD / PRD** | **Marketing Requirements Document / Product Requirements Document** | Core Product Management specifications defining market problems, target personas, commercial value drivers (MRD), and testable engineering requirements and acceptance criteria (PRD). |
| **NAC (`Cisco ISE` / `ClearPass`)** | **Network Access Control** | Enterprise security policy servers (**Cisco Identity Services Engine** and **HPE Aruba ClearPass**) that authenticate 802.1X endpoints, verify X.509 certificates, profile DHCP/MAC attributes, and enforce microsegmentation DACLs. |
| **NDAA Section 889** | **National Defense Authorization Act FY2019 Section 889 (`FAR 52.204-24/25/26`)** | U.S. federal law prohibiting government agencies and defense contractors from procuring equipment containing telecommunications or video surveillance silicon from covered entities (Huawei, ZTE, Hytera, Hikvision, Dahua). |
| **NIST CSF 2.0** | **NIST Cybersecurity Framework Version 2.0** | Federal and enterprise risk-management framework organized around six core functions: **`Govern`**, **`Identify`**, **`Protect`**, **`Detect`**, **`Respond`**, and **`Recover`** (`CYB-LFC-01`). |
| **NIST SP 800-88 Rev 1** | **Guidelines for Media Sanitization** | NIST standard defining **Clear**, **Purge** (Cryptographic Erase), and **Destroy** sanitization procedures for non-volatile memory when relocating or retiring hardware (`CYB-DEC-01`). |
| **NIST SP 800-171 (Rev 2 / Rev 3)** | **Protecting Controlled Unclassified Information in Nonfederal Systems and Organizations** | The 14-family security standard (Access Control, Audit & Accountability, Configuration Management, Identification & Authentication, Media Protection, System & Communications Protection) enforced by **CMMC 2.0 Level 2**. |
| **PPSM (`DoDI 8551.01`)** | **Ports, Protocols, and Services Management** | DoD mandate requiring a complete registry of all listening and outbound TCP/UDP ports (`443`, `631`, `9143`, `9243`, `6514`, `123`) and proof that unused/cleartext ports (`9100`, `6101`, `9200`, `9300`, `21`, `23`, `80`) are zeroed or removed. |
| **Protected Mode (`CYB-PRO-01`)** | **Control-Plane vs. Data-Plane Isolation** | Security architecture that blocks unauthenticated print streams (`TCP 631`/`9143`/`9100`) from executing administrative configuration changes (`! U1 setvar` / `^KP` / `^JUF`), restricting mutations strictly to authenticated TLS control channels (`TCP 443`/`9243`). |
| **SCEP / EST** | **Simple Certificate Enrollment Protocol (`RFC 8894`) / Enrollment over Secure Transport (`RFC 7030`)** | Automated PKI protocols enabling the Brady printer to enroll and renew its 802.1X X.509 device certificate directly with Microsoft AD CS (NDES) or Cisco ISE (`CYB-CRY-04`). |
| **SGD (`! U1 setvar` / `getvar`)** | **Zebra Set-Get-Do Command Language** | Proprietary command-stream syntax used by Zebra Link-OS printers to configure and query security parameters; superseded in Brady's architecture by an authenticated **JSON-over-TLS (`TCP 9243`) & REST (`TCP 443`) API** (`CYB-PRO-02`). |
| **Step-Value Decomposition** | **Brady Modular User Story Methodology** | Product Management rule requiring child User Stories to be structured into independently deployable increments where each story delivers standalone, verifiable value to the target persona. |
| **TAA (`FAR 52.225-5/6`)** | **Trade Agreements Act of 1979** | U.S. procurement law requiring products sold on GSA Schedules and DoD contracts to be manufactured or "substantially transformed" in the United States or a designated TAA country (e.g., Taiwan `TW` for standalone dongles). |
| **UK PSTI** | **UK Product Security and Telecommunications Infrastructure Act** | UK law (effective April 29, 2024, aligned with `ETSI EN 303 645`) banning universal default passwords, mandating a public vulnerability disclosure policy, and requiring a published minimum security support period. |
| **VEX (`OASIS CSAF 2.0`)** | **Vulnerability Exploitability eXchange** | Machine-readable security advisory accompanying an SBOM that attests whether a known CVE in an upstream library is `not_affected` (e.g., unreachable code or disabled compilation flag) or `fixed` (`CYB-VUL-01`). |
| **Zero-Egress Mode (Mode 1)** | **Air-Gapped OT / Defense Enclave Operating Profile** | Kernel-enforced firewall mode (`nftables` `OUTPUT` drop + `CYB-CLD-01` cloud connector kill-switch) that mathematically guarantees the printer initiates zero external internet traffic or public DNS queries. |
