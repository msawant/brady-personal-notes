# Track 3B & Packages B & C: Customer Procurement & InfoSec Gatekeeper Forms, Lockheed Martin Exostar Questionnaire, SBOM/VEX, & Defense Supply Chain Compliance Kit

**Document Type:** Master Customer Gatekeeper Dossier, Pre-Completed A&D Security Questionnaire Answer Key, SBOM/VEX/PSIRT Templates, & Defense Supply Chain Certifications  
**Parent Framework:** [Cybersecurity_MRD_PRD_Framework_and_Research_Plan.md](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Cybersecurity_MRD_PRD_Framework_and_Research_Plan.md)  
**Target Products:** Brady Benchtop Thermal Printers (`i7500`, `i5300`, `i4311`, `S3700`, and Next-Gen `Project Radius / Yeti`) + **Ezurio USB Wi-Fi Dongle** (`Sterling-LWB5+ 450-00137`, `Summit 60 Series`, `Sona NX611 / IF573`)  
**Target Personas:** `IT Admins & Enterprise Operations`, `EHS & Compliance Officers`, `Supply Chain & Traceability Managers`  
**Last Updated:** 2026-12-09  

---

## Executive Overview: Navigating the Dual A&D Gatekeeper Process

When an Aerospace & Defense (A&D) manufacturing engineer or supply chain manager at **Lockheed Martin, RTX (Raytheon), Northrop Grumman, Boeing, General Dynamics, BAE Systems, or a U.S. Department of Defense (DoD) depot** requests to purchase and connect a wireless Brady benchtop printer to a factory network, the purchase order and network admission must clear **two distinct organizational gatekeepers**:

```mermaid
flowchart LR
    subgraph Gate1["Gatekeeper 1: Defense Procurement & Supply Chain Compliance"]
        G1A["Exostar MAG / PIM Portal<br>• Lockheed Martin CCRA<br>  (Compliance & Risk)<br>• DFARS 252.204-7012 / 7020"]
        G1B["Statutory Flow-Downs<br>• NDAA Sec 889 (FAR 52.204-24/25/26)<br>• NDAA Sec 5949 (Chip Provenance)<br>• TAA (FAR 52.225-5 / 52.225-6)"]
    end

    subgraph Gate2["Gatekeeper 2: Plant ISSM & Enterprise InfoSec / NAC Board"]
        G2A["Endpoint & Network Security<br>• Mode 1 Zero-Egress vs. Mode 2<br>• 802.1X EAP-TLS & WPA3-192<br>• Cisco ISE / ClearPass NAC<br>• DISA STIG & PPSM Port Matrix"]
        G2B["Crypto & Software Assurance<br>• NIST CMVP FIPS 140-3 Level 1<br>• CycloneDX v1.5 / SPDX v2.3 SBOM<br>• CSAF / CycloneDX VEX Report<br>• PSIRT & EU CRA 24h/72h SLA"]
    end

    PO["A&D Plant Request:<br>Brady Benchtop Printer +<br>Ezurio USB Wi-Fi Dongle"] --> Gate1
    Gate1 -->|"Approved Vendor &<br>Hardware Provenance"| Gate2
    Gate2 -->|"ATO / Wireless<br>Network Admission"| Deploy["Factory Floor Deployment<br>(Mode 1 Air-Gapped OT or<br>Mode 2 Connected Enterprise)"]
```

### Critical Architectural Distinction for A&D Evaluators: *Supplier Corporate IT* vs. *Device-on-Customer-Network*

The #1 cause of delayed purchase orders in Exostar and defense InfoSec reviews is conflating **Supplier Corporate Information Systems** with **On-Premise Embedded OT/IoT Hardware**:

1. **Supplier Corporate IT Boundary (`DFARS 252.204-7012` / `Lockheed Martin Exostar CCRA – Compliance`):**
   - **DFARS 252.204-7012**, **DFARS 252.204-7019/7020**, and **CMMC 2.0 Level 2** govern whether the *supplier's corporate IT network* receives, stores, processes, or transmits **Controlled Unclassified Information (CUI)** or **Covered Defense Information (CDI)** during contract performance.
   - Furthermore, under **DFARS 252.204-7012(m)** and **FAR 52.204-21(c)**, Commercially Available Off-The-Shelf (**COTS**) hardware products are statutorily exempt from CUI corporate IT flow-down mandates when no custom CUI engineering blueprints are transferred to the vendor.
   - When a customer deploys a Brady Benchtop Printer + Ezurio USB Wi-Fi Dongle in **Mode 1 (Zero-Egress On-Premise / Air-Gapped OT Mode)**, **zero customer data, print payloads, UID barcodes (`MIL-STD-130`), or network telemetry ever leave the customer's facility or touch Brady Corporation's IT infrastructure.**
2. **Embedded Device-on-Customer-Network Boundary (`Plant ISSM ATO` / `DISA STIG` / `NIST SP 800-171 Enclave Endpoint`):**
   - Once the Brady printer is placed inside a Lockheed Martin or DoD manufacturing enclave that processes CUI, the printer becomes an **OT/IoT endpoint inside the customer's own CMMC / NIST SP 800-171 assessment boundary**.
   - Therefore, the customer's **Information System Security Manager (ISSM)** needs proof that the *printer + USB Wi-Fi dongle itself* enforces **FIPS 140-3 Level 1 validated cryptography** (`NIST SP 800-171 3.13.11`), **IEEE 802.1X EAP-TLS mutual authentication** (`3.5.2`), **Volatile RAM zeroization of printed CUI labels** (`3.8.3`), **Physical USB host port whitelisting** (`3.1.21`), and **Syslog-TLS audit logging** (`3.3.1`).

This kit provides **copy-paste-ready templates, certificates, and standard answers** to clear both gatekeepers on the first submission.

---

## Section 1: Pre-Completed Lockheed Martin / Exostar & Defense Prime IoT/Hardware Cybersecurity Questionnaire (32-Question Master Answer Key)

### 1.1 Background on Defense Prime Portals & Questionnaires
- **Lockheed Martin (`Exostar MAG` / `CCRA`):** Lockheed Martin uses the **Exostar Managed Access Gateway (MAG)** and **Trading Partner Manager (TPM)** to administer the **Cybersecurity Compliance and Risk Assessment (CCRA)**—split into *CCRA-Compliance* (DFARS 252.204-7012 / NIST SP 800-171 / SPRS score verification) and *CCRA-Risk*—alongside internal corporate procurement policies (e.g., *CPS* series governance and Plant ISSM Networked Equipment Onboarding forms).
- **RTX, Northrop Grumman, Boeing, & BAE Systems:** Use the same **Exostar Onboarding Module**, **Shared Assessments SIG Lite (Standardized Information Gathering)**, and internal **ISSM Authority-to-Operate (ATO) / NAC Admission Questionnaires** aligned with **NIST SP 800-171 Rev 2/Rev 3**, **NIST SP 800-213 (IoT Device Cybersecurity Guidance for the Federal Government)**, and **DISA Network Printer / Wireless LAN STIGs**.

### 1.2 Master Pre-Approved Questionnaire Answer Key (Mode 1 vs. Mode 2)

> [!TIP]
> **How Sales Engineers & Compliance Teams Should Use This Table:**  
> Copy the response column matching the customer's intended operational profile (**Mode 1: Zero-Egress On-Premise** for classified/CUI defense manufacturing floors, or **Mode 2: Connected Enterprise** for commercial/IT cloud-managed facilities), or provide both columns to demonstrate full architectural flexibility.

#### Domain A: Supplier Corporate IT Scope, DFARS 252.204-7012, CMMC 2.0, & CUI Boundary

| Q# | Standard Assessment Question (Exostar CCRA / Prime ISSM / SIG Lite) | Compliance Status | Brady Standard Response — Mode 1: Zero-Egress On-Premise / Air-Gapped OT Mode (A&D Default) | Brady Standard Response — Mode 2: Connected Enterprise IT & Cloud Management Mode | Supporting Artifact / Reference |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Q01** | **Does the Supplier receive, store, process, or transmit Controlled Unclassified Information (CUI) or Covered Defense Information (CDI) on Supplier-owned IT systems in the performance of this order (`DFARS 252.204-7012`)?** | **Compliant (No CUI on Brady IT)** | **No.** This procurement supplies Commercially Available Off-The-Shelf (COTS) industrial thermal printing hardware and an enterprise wireless adapter (`DFARS 252.204-7012(m)` COTS context). In **Mode 1 (Zero-Egress On-Premise)**, the printer and Ezurio USB Wi-Fi dongle operate 100% locally within the Customer's on-premise network enclave. Zero print data, CUI part numbers, or device telemetry ever leave the Customer's facility or traverse Brady Corporation IT systems. | **No CUI Required.** In **Mode 2 (Connected Enterprise)**, the printer communicates outbound over TLS 1.3 to Brady cloud services for signed firmware updates and fleet health telemetry (device status, ribbon/media remaining, odometer counts). If the Customer utilizes cloud print queues (`Brady Workstation Online / Project Nimbus`), label templates are encrypted in transit (TLS 1.3) and at rest (AES-256); however, Defense customers printing CUI/ITAR/EAR markings are instructed to enforce **Mode 1 (Zero-Egress On-Premise)** so CUI never leaves the Customer's enclave. | Architecture & Zero-Egress Data Flow Diagram (DFD) |
| **Q02** | **How does the product support the Customer's internal `NIST SP 800-171 Rev 2/Rev 3` and `CMMC 2.0 Level 2` compliance when installed on a CUI manufacturing network?** | **Compliant / Supported** | When deployed as an OT endpoint inside the Customer's CUI enclave, **Mode 1** directly satisfies technical NIST SP 800-171 / CMMC Level 2 endpoint controls: **Access Control (`3.1.1`, `3.1.5`, `3.1.21`)** via RBAC and USB `VID/PID` port locking; **Audit (`3.3.1`)** via RFC 5424 Syslog over TLS; **Configuration Management (`3.4.6`)** via Least Functionality port lockdown; **Identification & Authentication (`3.5.2`)** via 802.1X EAP-TLS mutual X.509 certificates; **Media Sanitization (`3.8.3`)** via immediate volatile RAM zeroization of printed labels; and **System & Communications Protection (`3.13.8`, `3.13.11`)** via IPPS/TLS 1.3 print encryption and NIST CMVP **FIPS 140-3 Level 1** validated cryptography. | Identical endpoint hardening controls apply in **Mode 2** (`802.1X EAP-TLS`, `FIPS 140-3 Level 1`, `RBAC`, `USB Port Lockout`, `Volatile RAM Sanitization`, and `Syslog-TLS`), with the addition of authenticated outbound HTTPS (TCP 443) TLS 1.3 sessions to customer-whitelisted Brady cloud FQDNs. | Brady Benchtop Security Hardening & DISA STIG Guide |
| **Q03** | **Does the device require an active internet connection, vendor cloud account, or external license activation server to boot, authenticate, or print?** | **Compliant (Zero Cloud Dependency)** | **No.** In **Mode 1**, the printer, local touchscreen UI, Ezurio Wi-Fi interface, 802.1X supplicant, PKI certificate store, and **Brady Workstation Desktop** software operate with **100% offline autonomy** inside air-gapped or restricted enclaves. No internet access, cloud registration, or external license call-home is required at any point in the product lifecycle. | **No mandatory dependency.** Even when configured for **Mode 2**, local printing and 802.1X wireless network operation continue uninterrupted if internet egress is blocked or unavailable. Cloud connectivity is strictly opt-in for automated OTA firmware delivery and cloud fleet management. | MRD Requirement `CYB-SUM-02` |
| **Q04** | **Are all software/firmware updates, configuration tools, and security patches available for 100% offline air-gapped installation?** | **Compliant** | **Yes.** All cryptographically signed firmware bundles (covering both the Benchtop Printer Linux OS and the integrated Ezurio Wi-Fi radio firmware/supplicant), X.509 certificates, and security configuration profiles can be deployed locally via: (1) **HTTPS Web Admin UI / REST API** over the local LAN/WLAN, (2) **Brady Workstation Desktop** on a local engineering PC, or (3) **Admin-Authenticated USB Flash Drive** (temporarily unlocked via Admin RBAC). | **Yes.** Customers in **Mode 2** may choose either automated **Cloud OTA signed firmware updates** over HTTPS/TLS 1.3 or any of the local/offline deployment methods used in Mode 1. | MRD Requirement `CYB-SUM-02` |
| **Q05** | **Does the Supplier maintain a documented Product Security Incident Response Team (PSIRT) and vulnerability reporting SLA?** | **Compliant** | **Yes.** Brady maintains a dedicated PSIRT (`security@bradycorp.com`) adhering to **ISO/IEC 29147** and **ISO/IEC 30111**, backed by a minimum **5-year security support period**, machine-readable **CycloneDX/SPDX SBOMs**, **CSAF VEX advisories**, and **EU CRA Article 14** 24-hour/72-hour regulatory incident reporting procedures. Offline signed patches are published for air-gapped Mode 1 customers. | **Yes.** Identical PSIRT governance and SLAs apply, with signed security patches pushed directly via the Connected Enterprise OTA channel in addition to downloadable offline bundles. | Package B Template B.3 (Brady PSIRT Policy) |

---

#### Domain B: Network Architecture, Egress Control, & Port/Protocol Hardening

| Q# | Standard Assessment Question (Exostar CCRA / Prime ISSM / SIG Lite) | Compliance Status | Brady Standard Response — Mode 1: Zero-Egress On-Premise / Air-Gapped OT Mode (A&D Default) | Brady Standard Response — Mode 2: Connected Enterprise IT & Cloud Management Mode | Supporting Artifact / Reference |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Q06** | **Does the device initiate any outbound internet connections, telemetry transmissions, automatic update polling, or DNS queries to external domains?** | **Compliant** | **Zero External Egress.** When **Zero-Egress Mode (Mode 1)** is enabled, OS-level firewall rules (`nftables`/`iptables`) and daemon configurations cryptographically and logically disable all cloud telemetry agents, OTA update pollers, external DNS lookups, and cloud print connectors. Outbound packets are strictly restricted to Customer-configured local infrastructure (local RADIUS/NAC, local NTP, local SCEP/EST PKI, and local Syslog-TLS SIEM). | **Controlled Egress Only.** In **Mode 2**, outbound connections are restricted to documented Brady Cloud FQDNs over **TCP Port 443 (HTTPS / TLS 1.3 with mutual X.509 certificate pinning)** for OTA firmware checks and fleet status telemetry. Customer firewall admins can restrict egress strictly to the published FQDN allowlist. | Template 2 (PPSM Matrix) & `CYB-ACC-03` |
| **Q07** | **Provide a complete list of TCP and UDP Ports, Protocols, and Services (PPSM) exposed by the device, their default state, and whether legacy cleartext protocols can be permanently disabled.** | **Compliant** | All insecure/legacy protocols—including **Telnet (TCP 23)**, **FTP (TCP 21)**, **TFTP (UDP 69)**, **Unencrypted HTTP (TCP 80)**, **SNMPv1/v2c (UDP 161)**, **mDNS/Bonjour (UDP 5353)**, **LLMNR (UDP 5355)**, **UPnP/SSDP (UDP 1900)**, and **WSD**—are **disabled by default** in factory firmware (`EN 18031-1 [GEC-1]` & DISA STIG). In **Mode 1 (A&D Hardened Profile)**, even Raw Print **TCP 9100** is disabled in favor of **IPPS (TCP 631 over TLS 1.2/1.3)** and **HTTPS Web Admin/API (TCP 443)**. Admins have granular per-service toggles. | Same secure-by-default port posture (`Telnet`, `FTP`, `HTTP`, `SNMPv1/v2c`, `mDNS`, `UPnP` disabled by default). In **Mode 2**, outbound **TCP 443 (HTTPS/TLS 1.3)** is enabled for cloud management alongside local **TCP 631 (IPPS)** and **TCP 443 (Local Admin)**. | Master PPSM Table (`Cybersecurity_MRD_PRD_Framework_and_Research_Plan.md` Part 6) |
| **Q08** | **Can the device bridge, route, or forward traffic between its wired Ethernet (RJ45) interface and the Ezurio USB Wi-Fi interface?** | **Compliant (Bridging Blocked)** | **No.** To prevent unauthorized network bridging across segmented factory VLANs (a critical DISA STIG violation), IP forwarding (`net.ipv4.ip_forward=0` and `net.ipv6.conf.all.forwarding=0`) and L2 bridging between `eth0` and `wlan0` are permanently disabled in the Linux kernel. Furthermore, admins can configure **Mutual Interface Exclusivity** (automatically disabling Wi-Fi when Ethernet link is active, or vice versa). | **No.** Kernel IP forwarding and L2 bridging between wired Ethernet and USB Wi-Fi are permanently disabled in **Mode 2** as well, ensuring the printer can never act as a rogue wireless bridge or dual-homed pivot point. | DISA Network Printer & WLAN STIG |
| **Q09** | **Does the device broadcast an unconfigured Wi-Fi SoftAP / Ad-Hoc SSID, Wi-Fi Direct group, or open Bluetooth pairing beacon on the factory floor?** | **Compliant** | **No.** In **Mode 1**, Wi-Fi SoftAP, Ad-Hoc (IBSS), Wi-Fi Direct (P2P), WPS (Wi-Fi Protected Setup), and Bluetooth/BLE advertising are **disabled** (`CYB-NET-01`). The Ezurio USB Wi-Fi adapter operates strictly as an **802.11 Infrastructure Client (STA)** authenticating to authorized Customer enterprise SSIDs. | In **Mode 2**, WPS and Ad-Hoc (IBSS) remain permanently disabled. Any provisioning BLE/SoftAP wizard (if supported on specific SKUs) requires physical touchscreen Admin authentication, uses unique per-device WPA3-SAE/PIN credentials, and automatically shuts off permanently once connected or after a 5-minute timeout. | MRD Requirement `CYB-NET-01` & DISA WLAN STIG |
| **Q10** | **Does the device support IPv6 and can IPv6 or IPv4 be selectively disabled if required by plant network policy?** | **Compliant** | **Yes.** The printer network stack supports dual-stack IPv4/IPv6 (with DHCPv6, SLAAC, and Neighbor Discovery safeguards) and allows the Security Administrator to completely disable IPv6 (or IPv4) on `wlan0` and `eth0` independently to match plant network segmentation policies. | **Yes.** Identical dual-stack IPv4/IPv6 granular enable/disable controls apply in **Mode 2**. | MRD Requirement `CYB-ACC-03` |

---

#### Domain C: Wireless Authentication, 802.1X NAC, & PKI Certificate Management

| Q# | Standard Assessment Question (Exostar CCRA / Prime ISSM / SIG Lite) | Compliance Status | Brady Standard Response — Mode 1: Zero-Egress On-Premise / Air-Gapped OT Mode (A&D Default) | Brady Standard Response — Mode 2: Connected Enterprise IT & Cloud Management Mode | Supporting Artifact / Reference |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Q11** | **Which Wi-Fi security protocols and IEEE 802.1X Extensible Authentication Protocol (EAP) methods are supported by the printer and Ezurio USB Wi-Fi dongle?** | **Compliant** | Powered by the **Ezurio `Summit Supplicant (sdcsupp)`** and enterprise radio stack (`Sterling-LWB5+ 450-00137`, `Summit 60`, or `Sona NX611/IF573`), the system supports **WPA2-Enterprise (AES-CCMP)**, **WPA3-Enterprise (AES-CCMP / GCMP-256)**, and **WPA3-Enterprise 192-Bit Mode (CNSA / Suite B)**. Supported 802.1X methods include **EAP-TLS** (mutual X.509 certificate authentication — recommended for A&D), **PEAPv0/v1 (EAP-MSCHAPv2 / EAP-GTC)**, and **EAP-TTLS**. WEP, WPA1-TKIP, and Open SSIDs are blocked in A&D Hardened Mode. | Identical support for **WPA2-Enterprise**, **WPA3-Enterprise (including 192-bit CNSA mode)**, and **802.1X (EAP-TLS, PEAP, EAP-TTLS)**, plus optional **WPA3-Personal (SAE)** for non-802.1X commercial deployments. | MRD Requirements `CYB-NET-01`, `CYB-NET-02`, `CYB-NET-03` |
| **Q12** | **Has the wireless stack been validated for interoperability with Enterprise Network Access Control (NAC) and RADIUS platforms (`Cisco ISE`, `Aruba ClearPass`, `Forescout`)?** | **Compliant** | **Yes.** The Ezurio `Summit Supplicant` and Brady network stack support full mutual authentication, RFC 3579 RADIUS attributes, Server Certificate Chain & SAN/CN validation, and deterministic MAC address presentation required by **Cisco Identity Services Engine (ISE)**, **HPE Aruba ClearPass Policy Manager**, **Forescout CounterACT**, and **Microsoft NPS**. | **Yes.** Full interoperability with **Cisco ISE**, **Aruba ClearPass**, **Forescout**, and cloud-backed RADIUS/NAC providers in **Mode 2**. | MRD Requirement `CYB-NET-02` |
| **Q13** | **Does the device use MAC Address Randomization, or does it expose a persistent IEEE OUI MAC address for NAC profiling and MAB/802.1X binding?** | **Compliant** | **Persistent IEEE OUI MAC Address.** Consumer "MAC Address Randomization" is **disabled by default** (`CYB-NET-05`). Each Ezurio USB Wi-Fi dongle exposes its factory-fused, globally unique IEEE-registered Ezurio/Laird OUI MAC address, enabling Cisco ISE and Aruba ClearPass to bind the device's hardware MAC address to its X.509 identity certificate without false-positive rogue-device quarantines. | **Persistent IEEE OUI MAC Address** by default, ensuring stable NAC profiling and DHCP IP reservations across enterprise wireless controllers. | MRD Requirement `CYB-NET-05` |
| **Q14** | **How are X.509 digital certificates (Root CA, Intermediate CA, 802.1X Client Identity Certificate, and HTTPS Server Certificate) provisioned and renewed?** | **Compliant** | Supports both **Offline/Local Provisioning** (upload of PEM, DER, or password-protected PKCS#12 `.p12`/`.pfx` bundles via local HTTPS Web UI, REST API, or Brady Workstation Desktop) AND automated **On-Premise PKI Enrollment via SCEP (Simple Certificate Enrollment Protocol) and EST (RFC 7030)** directly against the Customer's internal Microsoft Active Directory Certificate Services (AD CS), Cisco ISE, or Prime PKI CA. Supports local OCSP/CRL validation. | Supports all **Mode 1** local and SCEP/EST automated enrollment methods, plus cloud-assisted zero-touch certificate lifecycle management via DigiCert / enterprise cloud PKI connectors. | MRD Requirement `CYB-CRY-04` |
| **Q15** | **Does the wireless interface enforce IEEE 802.11w Protected Management Frames (PMF) to prevent deauthentication and rogue AP spoofing attacks?** | **Compliant** | **Yes.** The Ezurio radio firmware and `Summit Supplicant` fully support **IEEE 802.11w (Management Frame Protection / PMF)** (`pmf=2` Required in WPA3-Enterprise; `pmf=1/2` Capable/Required in WPA2-Enterprise), neutralizing layer-2 deauthentication floods, disassociation DoS attacks, and evil-twin AP spoofing on the factory floor (`EN 18031-1 [RLM-1]` & DISA WLAN STIG). | **Yes.** Full IEEE 802.11w Protected Management Frames (PMF) support is active across both WPA2-Enterprise and WPA3-Enterprise networks. | MRD Requirement `CYB-NET-04` |

---

#### Domain D: Cryptographic Assurance (FIPS 140-3) & CUI Data-at-Rest / Volatile Memory Sanitization

| Q# | Standard Assessment Question (Exostar CCRA / Prime ISSM / SIG Lite) | Compliance Status | Brady Standard Response — Mode 1: Zero-Egress On-Premise / Air-Gapped OT Mode (A&D Default) | Brady Standard Response — Mode 2: Connected Enterprise IT & Cloud Management Mode | Supporting Artifact / Reference |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Q16** | **Does the system utilize NIST CMVP FIPS 140-3 (or FIPS 140-2) validated cryptographic modules for wireless data-in-transit and management channels (`NIST SP 800-171 3.13.11`)?** | **Compliant (FIPS 140-3 Level 1)** | **Yes.** When the administrator enables **FIPS 140-3 Mode**, all cryptographic operations—including 802.1X EAP-TLS handshakes, WPA2/WPA3 data-in-transit encryption, TLS 1.2/1.3 print & management sessions, SSHv2, and RSA/ECDSA firmware signature verification—execute inside a **NIST CMVP FIPS 140-3 Level 1 validated software cryptographic boundary** on the host CPU (**Ezurio Summit Linux FIPS Core Crypto Module — Certs `#5054` / `#5090`** and/or **OpenSSL 3.1.2 FIPS Provider — Cert `#4985`**). Unvalidated Wi-Fi silicon hardware encryption accelerators are bypassed (`hwcrypto=0`) to maintain strict CMVP boundary compliance. | **Yes.** **FIPS 140-3 Mode** remains fully available in **Mode 2**, ensuring all local wireless traffic and outbound TLS 1.3 cloud sessions use exclusively NIST CMVP FIPS 140-3 Level 1 validated cryptographic algorithms and DRBGs. | Package C Template C.3 (FIPS 140-3 Customer Attestation Letter) |
| **Q17** | **Which TLS versions and cipher suites are supported, and are deprecated protocols (`SSLv2/v3`, `TLS 1.0`, `TLS 1.1`, `RC4`, `3DES`, `MD5`, `SHA-1`) disabled?** | **Compliant** | Only **TLS 1.3** and **TLS 1.2** (restricted to FIPS-approved AEAD cipher suites such as `TLS_AES_256_GCM_SHA384`, `TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384`, and `TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384` providing $\ge$ 128-bit to 256-bit security strength) are permitted. `SSLv2`, `SSLv3`, `TLS 1.0`, `TLS 1.1`, `RC4`, `DES/3DES`, `MD5`, `SHA-1`, and anonymous Diffie-Hellman are **permanently removed** from the cipher list (`EN 18031-1 [CRY-1]`). | Identical cryptographic enforcement (**TLS 1.3 / strong TLS 1.2 AEAD only**; zero legacy SSL/TLS 1.0/1.1 or weak ciphers). | MRD Requirement `CYB-CRY-01` |
| **Q18** | **Are print jobs containing sensitive markings (e.g., CUI part numbers, `MIL-STD-130` UID barcodes, defense serial numbers) encrypted in transit over the wireless network?** | **Compliant** | **Yes.** In **Mode 1**, unencrypted Raw Port 9100 is disabled and all print jobs from **Brady Workstation Desktop** or enterprise MES/ERP systems are transmitted over **IPPS (IPP over TLS 1.2/1.3 on TCP 631)** or **Raw Print over TLS**, providing double-layer encryption (L2 WPA3-Enterprise AES-CCMP/GCMP-256 + L4/L7 TLS 1.3). | **Yes.** Local print jobs use **IPPS (TCP 631)** or **Raw-over-TLS**, and cloud-queued print jobs in **Mode 2** are delivered via mutually authenticated **HTTPS/WSS over TLS 1.3**. | MRD Requirement `CYB-ACC-04` |
| **Q19** | **Does the printer or the Ezurio USB Wi-Fi dongle store printed label content (CUI) in non-volatile memory (Flash/EEPROM/SD card), and how is memory sanitized?** | **Compliant (Zero Non-Volatile CUI Storage)** | **Zero Non-Volatile Label Storage.** Label print jobs and rasterized bitmaps are processed **exclusively in volatile DRAM**. Immediately upon print job completion, cancellation, or error—and upon power loss—the print buffer in volatile RAM is **cryptographically zeroized (`memset_s` / explicit overwrite)** (`CYB-ACC-04`). Neither the printer's flash filesystem nor the Ezurio USB Wi-Fi dongle ever stores printed label payloads. If a printer is removed from a classified/CUI area, zero residual label data exists on any non-volatile chip. | **Zero Non-Volatile Label Storage on Device.** Identical volatile RAM processing and post-job buffer zeroization apply on the printer hardware in **Mode 2** (unless the Admin explicitly creates a saved local template library, which can be policy-disabled via Admin RBAC). | MRD Requirement `CYB-ACC-04` & DISA Printer STIG |
| **Q20** | **How are private cryptographic keys (e.g., 802.1X EAP-TLS client private keys, HTTPS private keys) protected at rest on the device?** | **Compliant** | All private keys and sensitive credentials are stored inside an **encrypted, hardware-backed secure storage partition** (`EN 18031-1 [SSM-1]`, `[CCK-1]`) protected by a hardware Root of Trust (TPM 2.0 / Secure Element or SoC OTP eFuse-derived AES-256-GCM key). Private keys are marked **non-exportable**: they cannot be read in plaintext via the Web UI, REST API, USB port, or exported configuration backup files. | Identical hardware-backed non-exportable key storage (`[SSM-1]`, `[CCK-1]`) protects both local 802.1X/HTTPS private keys and cloud device identity keys. | MRD Requirement `CYB-CRY-03` |

---

#### Domain E: Identity, RBAC, Physical USB Port Security, & SIEM Audit Logging

| Q# | Standard Assessment Question (Exostar CCRA / Prime ISSM / SIG Lite) | Compliance Status | Brady Standard Response — Mode 1: Zero-Egress On-Premise / Air-Gapped OT Mode (A&D Default) | Brady Standard Response — Mode 2: Connected Enterprise IT & Cloud Management Mode | Supporting Artifact / Reference |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Q21** | **Does the device ship with default universal passwords (e.g., `admin`/`admin` or `1234`), and how are brute-force attacks mitigated?** | **Compliant (Zero Default Passwords)** | **No universal default passwords exist** (`UK PSTI` & `EN 18031-1 [ACM-1]/[AUM-1]`). Each printer requires either a unique per-device factory-generated cryptographic password (printed on the device security label) or mandatory strong password creation during initial commissioning. Authentication interfaces enforce complexity rules (minimum 12+ characters), configurable session idle timeouts, and exponential brute-force rate limiting / account lockout after 5 failed attempts. | Identical zero-default-password architecture, complexity enforcement, idle session termination, and brute-force lockout controls apply in **Mode 2**. | MRD Requirement `CYB-ACC-01` |
| **Q22** | **Does the device enforce Role-Based Access Control (RBAC) separating shop-floor Print Operators from Security/IT Administrators?** | **Compliant** | **Yes.** The printer enforces strict RBAC across the local touchscreen UI, Web UI, and REST API (`CYB-ACC-02`): **Print Operators** can load media, calibrate sensors, and run print jobs, but are **locked out** from viewing or altering Wi-Fi SSIDs, 802.1X settings, PKI certificates, IP/firewall rules, FIPS mode, or USB port policies. **Security/IT Administrators** authenticate via strong local credentials or enterprise **RADIUS / TACACS+ / LDAP-TLS**. | **Yes.** Full RBAC separation between Print Operators and Security/IT Administrators is enforced locally and within **Brady Workstation Online** role permissions. | MRD Requirement `CYB-ACC-02` |
| **Q23** | **Can the wireless RF transmitter be physically removed when moving the printer into classified / SCIF-adjacent areas without breaking printer operation?** | **Compliant (Key Differentiator)** | **Yes — Modular USB RF Removability.** Because the wireless radio is housed in an external pluggable **Ezurio USB Wi-Fi Dongle** rather than soldered onto the printer mainboard, security personnel can **physically unplug and lock up the USB Wi-Fi dongle in seconds** before rolling the printer cart into a classified/NO-RF manufacturing bay. The printer OS cleanly tears down the wireless interface within $\le 2$ seconds with zero fault lockups and continues operating via local USB-Device or Ethernet. | **Yes.** The Ezurio USB Wi-Fi dongle can be physically removed or disabled via software toggle at any time without impacting local printing. | Executive Summary & `User Story 1.4` |
| **Q24** | **If the external USB host port is used for the Wi-Fi dongle, how do you prevent a rogue actor from unplugging the dongle and inserting an unauthorized USB thumb drive or "Rubber Ducky" HID keyboard (`NIST SP 800-171 3.1.21`)?** | **Compliant** | The printer OS enforces **Granular USB Host Port Access Control & `VID/PID` Whitelisting** (`CYB-ACC-05`). When configured to **"Approved Brady/Ezurio Wireless Dongle Only"**, the Linux kernel `udev` and USB authorization subsystem strictly permit only the authorized Ezurio USB Vendor/Product IDs (`VID/PID`) + verified driver binding, while **kernel-blocking all USB Mass Storage (`usb-storage`), unauthorized HID keyboards (`usbhid`), and rogue network adapters**. Any unauthorized USB insertion is blocked at enumeration and triggers an immediate **Syslog-TLS security alert**. | Identical USB Host Port security modes (**Disabled**, **Approved Ezurio Wireless Dongle Only**, or **Admin-Authenticated Maintenance Only**) are available in **Mode 2**. | MRD Requirement `CYB-ACC-05` & DISA STIG |
| **Q25** | **Does the device generate security audit logs and support encrypted forwarding to enterprise SIEMs (`Splunk`, `IBM QRadar`, `Microsoft Sentinel`)?** | **Compliant** | **Yes.** The printer records timestamped (NTP-synchronized) security events—including successful/failed admin logins, RBAC privilege changes, 802.1X authentication events, X.509 certificate expiration warnings, firmware update verification results, and physical USB dongle hotplug/unauthorized device rejections—and forwards them in real time via **RFC 5424 Syslog over TLS (TCP 6514 with mutual X.509 auth)** and **SNMPv3 (`AuthPriv` — SHA-256 / AES-128/256)** to the Customer's on-premise SIEM. | **Yes.** Supports local **RFC 5424 Syslog over TLS (TCP 6514)** and **SNMPv3 (`AuthPriv`)** to on-premise SIEMs, plus optional cloud security log streaming in **Mode 2**. | MRD Requirement `CYB-LOG-01` |

---

#### Domain F: Firmware Integrity, SBOM/VEX Transparency, & Supply Chain Provenance

| Q# | Standard Assessment Question (Exostar CCRA / Prime ISSM / SIG Lite) | Compliance Status | Brady Standard Response — Mode 1: Zero-Egress On-Premise / Air-Gapped OT Mode (A&D Default) | Brady Standard Response — Mode 2: Connected Enterprise IT & Cloud Management Mode | Supporting Artifact / Reference |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Q26** | **How does the device verify the authenticity and integrity of firmware updates, and does it prevent downgrade/rollback attacks?** | **Compliant** | Every unified firmware update bundle (containing both the Brady Host Printer OS and the Ezurio Wi-Fi radio firmware/supplicant) is **cryptographically signed using RSA-3072/4096 or ECDSA P-384** (`EN 18031-1 [SUM-1]`, `[SUM-2]`). Before flashing, the printer's **Hardware Root of Trust / Secure Boot** verifies the digital signature against hardware-fused public key hashes and enforces **monotonic anti-rollback counters** to block downgrade attacks to older vulnerable firmware versions. | Identical hardware-anchored **Secure Boot**, **RSA-3072/4096 or ECDSA P-384 signature verification**, and **anti-rollback enforcement** govern all Cloud OTA and local firmware updates in **Mode 2**. | MRD Requirement `CYB-SUM-01` |
| **Q27** | **Can the Supplier provide a machine-readable Software Bill of Materials (SBOM) covering both the printer OS and the wireless dongle software stack?** | **Compliant** | **Yes.** For every production firmware release, Brady generates a combined, machine-readable **SBOM in CycloneDX (v1.5+ JSON/XML) and SPDX (v2.3+ JSON)** formats meeting **CISA Minimum Elements**. The combined SBOM merges Brady's Host Printer Linux OS packages with **Ezurio's upstream radio stack SBOM** (`Summit Supplicant sdcsupp`, Linux Backports driver, and Infineon/NXP radio firmware). | **Yes.** Identical combined **CycloneDX v1.5 / SPDX v2.3 SBOM** artifacts are maintained for every firmware release in **Mode 2**. | Package B Template B.1 (Combined CycloneDX v1.5 SBOM) |
| **Q28** | **How does the Supplier manage third-party open-source vulnerabilities (CVEs) and communicate exploitability status (`VEX`) to Defense customers?** | **Compliant** | Prior to every release, the combined Printer + Ezurio SBOM undergoes automated static/binary composition analysis and CVE scanning (`EN 18031-1 [GEC-1]`). Brady provides a **CVE Clean-Release Attestation Report** and a machine-readable **OASIS CSAF 2.0 / CycloneDX VEX (Vulnerability Exploitability eXchange)** document using the **5 CISA standard `not_affected` justifications** so Customer InfoSec teams can immediately disposition false-positive scanner hits. | Identical continuous CVE monitoring, **CVE Clean-Release Attestation**, and **CSAF 2.0 / CycloneDX VEX** feeds are provided in **Mode 2**. | Package B Template B.2 (VEX & CVE Attestation Report) |
| **Q29** | **Is the complete hardware system (Printer + Ezurio USB Wi-Fi Dongle) compliant with `NDAA Section 889 Part A & Part B` (`FAR 52.204-24 / 25 / 26`)?** | **Compliant (Zero Covered Entities)** | **Yes — 100% NDAA Section 889 Compliant.** Neither the Brady benchtop printer nor the Ezurio USB Wi-Fi dongle contains any "covered telecommunications equipment or services" from **Huawei, ZTE, Hytera, Hikvision, Dahua**, or their subsidiaries/affiliates. The wireless silicon is sourced strictly from trusted Western semiconductor manufacturers (**Infineon Technologies AG [Germany/USA] `CYW4373E` / `CYW55573`** and **NXP Semiconductors [Netherlands/USA] `88W8997` / `IW611`**). | **Yes — 100% NDAA Section 889 Compliant** across both hardware and Brady cloud infrastructure. | Package C Template C.1 (NDAA Section 889 Certificate) |
| **Q30** | **Is the hardware compliant with the `Trade Agreements Act (TAA)` (`FAR 52.225-5 / 52.225-6`) for U.S. Government and Defense Prime contracts?** | **Compliant (With TAA Lot / Bundle Control)** | **Yes.** Brady benchtop printers and TAA-designated wireless configurations undergo final assembly, firmware programming, and substantial transformation in the **United States or TAA Designated Countries** (e.g., Mexico, European Union, Malaysia, Taiwan — WTO GPA). When ordering the Ezurio USB Wi-Fi Dongle as a standalone CLIN for a TAA-governed contract, Brady supplies **Taiwan (WTO GPA Designated Country)** or **U.S./TAA substantially transformed** inventory lots. | **Yes.** Identical **FAR 52.225-5 / 52.225-6 TAA compliance** and Country-of-Origin certification apply. | Package C Template C.2 (TAA Certificate & Checklist) |
| **Q31** | **Device Decommissioning, Relocation, & Media Sanitization (`NIST SP 800-88 Rev 1` & `NIST SP 800-171 3.8.3`): How is the printer sanitized before leaving a restricted A&D manufacturing bay, relocating between security enclaves, or returning for Depot RMA?** | **Compliant (`NIST SP 800-88` Cryptographic Erase)** | **Onsite-Gated Simplified Printer Decommissioning (`CYB-DEC-01`):** In addition to zeroizing volatile print RAM after every label (`Q19`) and supporting instant physical removal of the Ezurio USB Wi-Fi Dongle (`Q23`), the printer implements a single-command **NIST SP 800-88 Rev 1 Cryptographic Erase & Factory Sanitization** workflow. It cryptographically destroys the hardware-backed master storage encryption key (`AES-256-GCM`) and overwrites/purges all **802.1X EAP-TLS private keys, Root/Intermediate CA certificates, Wi-Fi SSIDs/profiles, saved user label templates, and local logs**, generating a signed **Sanitization Completion Record**. To prevent remote Denial-of-Service (DoS) wiping over the network, execution **requires physical onsite confirmation** via the printer's local USB port or Admin-authenticated touchscreen UI. | Identical **NIST SP 800-88 Rev 1 Cryptographic Erase & Simplified Printer Decommissioning (`CYB-DEC-01`)** workflow with physical onsite USB/Touchscreen confirmation safeguard, plus automated de-registration of the device identity token from **Brady Workstation Online / Project Nimbus** upon retirement. | MRD Requirement `CYB-DEC-01` & `EN 18031-1 [SSM-1]/[SSM-3]` |
| **Q32** | **Host-Based Ingress Firewall, Control-Plane Protected Mode, & Automated Posture Auditing: How does the printer prevent lateral shop-floor print injection, unauthenticated in-band command tampering, and configuration drift?** | **Compliant** | Enforces four defense-in-depth controls (**Zebra PrintSecure SGD Parity + Brady Enhancements**):<br>1. **Source-IP / CIDR Ingress Allowlist (`CYB-FWL-01`, `ip.firewall.whitelist_in` parity):** On-printer `nftables` host firewall restricts inbound print (`631`/`9143`) and management (`443`/`9243`) connections strictly to authorized MES / BWS print server IP addresses/subnets.<br>2. **Control-Plane Protected Mode & OS Download Control (`CYB-PRO-01`):** Cryptographically blocks unauthenticated in-band print-stream configuration commands (`! U1 setvar`, `^KP` password change, `^JUF` factory reset) and unauthorized firmware flashes over raw print channels (`9100`/`6101`).<br>3. **Execution & Mirroring Lockdown (`CYB-SRF-01`):** Disables USB mass-storage auto-mirroring (`usb.mirror.enable "off"`), on-printer scripting interpreters (`zbi.enable "off"`), unvalidated XML parsers (`device.xml.enable "off"`), and zeroes secondary raw/JSON ports (`6101`, `9200`, `9300` set to `"0"`).<br>4. **Built-In Brady Security Assessment & STIG Posture Wizard (`CYB-WIZ-01`):** Queries live printer settings via the authenticated Read-Only Audit API (`Port 9243` / `CYB-PRO-02`), scores the device against **DISA STIG**, **Lockheed Martin Exostar**, and **EU RED `EN 18031-1`** baselines, flags drift risks, and exports/applies a one-click signed hardening profile. | Identical **Source-IP/CIDR Ingress Allowlist (`CYB-FWL-01`)**, **Protected Mode & OS Download Control (`CYB-PRO-01`)**, **USB Mirroring/Interpreter Lockdown (`CYB-SRF-01`)**, and **Built-In Security Assessment & STIG Posture Wizard (`CYB-WIZ-01`)**, plus fleet-wide posture scoring and drift alerts in **Brady Workstation** and **Project Nimbus (`CYB-CLD-01`)**. | MRD Requirements `CYB-WIZ-01`, `CYB-PRO-01`, `CYB-PRO-02`, `CYB-FWL-01`, `CYB-SRF-01` |

---

## Section 2 (Package B): Software Transparency & Vulnerability Management Templates

### Template B.1: Combined CycloneDX v1.5 JSON SBOM Structure & Component Hierarchy

#### 1. Architectural SBOM Merge Model (Brady Host OS + Ezurio Radio Stack)
As documented in Ezurio's June 2025 Cybersecurity Update (Slide 13), Ezurio provides the upstream **Radio Module / Dongle Software Stack SBOM** (`Summit Supplicant`, Linux Backports driver, and radio firmware binary), while **Brady is responsible for generating the unified End-Product SBOM** combining the Host Printer OS and the integrated Ezurio wireless stack:

```mermaid
flowchart TD
    Root["Root SBOM Metadata: Brady Benchtop Printer Firmware Bundle<br>(CycloneDX v1.5 JSON / SPDX v2.3 JSON — CISA Minimum Elements)"]
    
    Root --> HostOS["Sub-Assembly 1: Brady Host Printer Linux BSP & Print Engine<br>(Supplier: Brady Corporation)"]
    Root --> Crypto["Sub-Assembly 2: FIPS 140-3 Cryptographic Boundary<br>(Supplier: Ezurio / OpenSSL Software Services)"]
    Root --> Wireless["Sub-Assembly 3: Ezurio Wireless Stack & Radio Firmware<br>(Upstream SBOM Supplier: Ezurio LLC)"]

    HostOS --> C1["brady-print-engine v4.2.0<br>(IPPS / ZPL / BPL / Volatile RAM Sanitizer)"]
    HostOS --> C2["linux-kernel-lts v6.6.52<br>(udev USB VID/PID Guard + nftables Zero-Egress)"]
    HostOS --> C3["libcurl / net-snmp (SNMPv3 AuthPriv) / rsyslog-tls"]

    Crypto --> C4["Ezurio Summit Linux FIPS Core Crypto Module v1.0<br>(NIST CMVP Cert #5054 / #5090)"]
    Crypto --> C5["OpenSSL FIPS Provider v3.1.2<br>(NIST CMVP Cert #4985) + libcrypto v3.1.7"]

    Wireless --> C6["ezurio-summit-supplicant (sdcsupp) v12.40.0.12<br>(802.1X EAP-TLS, WPA3-Enterprise 192-Bit, PMF)"]
    Wireless --> C7["ezurio-laird-backports-driver v11.171.0.24<br>(USB 802.11ac/ax MAC80211/CFG80211 Driver)"]
    Wireless --> C8["infineon-cyw4373e-usb-fw v13.10.271.297<br>(Sterling-LWB5+ 450-00137 Radio PHY/MAC Binary)"]
```

#### 2. CISA Minimum Elements Crosswalk (CycloneDX v1.5 vs. SPDX v2.3)

| CISA Minimum Element | CycloneDX v1.5 JSON Field Path | SPDX v2.3 JSON Field Path | Brady + Ezurio Implementation Standard |
| :--- | :--- | :--- | :--- |
| **Author Name** | `metadata.authors[].name` / `metadata.authors[].email` | `creationInfo.creators[]` (`Organization: Brady Corporation PSIRT`) | Automated CI/CD build pipeline + `security@bradycorp.com` |
| **Timestamp** | `metadata.timestamp` (ISO 8601 UTC) | `creationInfo.created` (ISO 8601 UTC) | Generated automatically at signed firmware build time |
| **Supplier Name** | `components[].supplier.name` / `components[].publisher` | `packages[].supplier` | Explicitly attributes `Brady Corporation`, `Ezurio LLC`, `Infineon`, `OpenSSL`, etc. |
| **Component Name** | `components[].name` | `packages[].name` | Upstream canonical package/binary name |
| **Version of Component** | `components[].version` | `packages[].versionInfo` | Exact semantic version / build tag |
| **Other Unique Identifiers** | `components[].purl` & `components[].cpe` & `components[].bom-ref` | `packages[].externalRefs[]` (`SECURITY` / `cpe23Type`, `PACKAGE-MANAGER` / `purl`) | Every component carries both a valid **PURL** and **CPE 2.3** string for NVD CVE matching |
| **Dependency Relationship** | `dependencies[]` (`ref` -> `dependsOn[]`) | `relationships[]` (`DEPENDS_ON`, `CONTAINS`, `DESCRIBES`) | Full parent-child dependency graph from Root Firmware down to USB Radio Firmware |
| **Cryptographic Hash** | `components[].hashes[]` (`alg: SHA-256`) | `packages[].checksums[]` (`algorithm: SHA256`) | SHA-256 digest of every compiled binary, library, and radio firmware blob |

#### 3. Copy-Paste Ready CycloneDX v1.5 JSON Combined SBOM Template (`brady-benchtop-wifi-sbom.cdx.json`)

```json
{
  "bomFormat": "CycloneDX",
  "specVersion": "1.5",
  "serialNumber": "urn:uuid:7b91e840-8b2f-4e92-a3d1-90451c2e8a01",
  "version": 1,
  "metadata": {
    "timestamp": "2026-12-09T18:00:00Z",
    "lifecycles": [
      {
        "phase": "build"
      }
    ],
    "tools": {
      "components": [
        {
          "type": "application",
          "supplier": {
            "name": "Brady Corporation"
          },
          "name": "brady-yocto-sbom-merger",
          "version": "2.4.0"
        }
      ]
    },
    "authors": [
      {
        "name": "Brady Corporation Product Security Incident Response Team (PSIRT)",
        "email": "security@bradycorp.com"
      }
    ],
    "component": {
      "type": "device",
      "bom-ref": "pkg:generic/brady/benchtop-printer-system@4.2.0",
      "supplier": {
        "name": "Brady Corporation",
        "url": [
          "https://www.bradyid.com"
        ]
      },
      "name": "Brady Benchtop Printer Firmware with Integrated Ezurio Wi-Fi Stack",
      "version": "4.2.0",
      "description": "Unified signed firmware image for Brady Benchtop Printers (i7500/i5300/i4311) and Ezurio Sterling-LWB5+ (450-00137) / Summit 60 USB Wi-Fi Adapter",
      "cpe": "cpe:2.3:o:bradycorp:benchtop_printer_firmware:4.2.0:*:*:*:*:*:*:*",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        }
      ]
    }
  },
  "components": [
    {
      "type": "application",
      "bom-ref": "pkg:generic/brady/brady-print-engine@4.2.0",
      "supplier": {
        "name": "Brady Corporation"
      },
      "name": "brady-print-engine",
      "version": "4.2.0",
      "description": "Core thermal print processor, IPPS (TCP 631) TLS listener, USB VID/PID policy daemon, and volatile RAM zeroization engine",
      "purl": "pkg:generic/brady/brady-print-engine@4.2.0",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "4a7d1ed414474e4033ac29ccb8653d9b4a7d1ed414474e4033ac29ccb8653d9b"
        }
      ]
    },
    {
      "type": "operating-system",
      "bom-ref": "pkg:generic/linux/linux-kernel@6.6.52-brady-hardened",
      "supplier": {
        "name": "Linux Foundation / Brady Corporation"
      },
      "name": "linux-kernel",
      "version": "6.6.52-brady-hardened",
      "cpe": "cpe:2.3:o:linux:linux_kernel:6.6.52:*:*:*:*:*:*:*",
      "purl": "pkg:generic/linux/linux-kernel@6.6.52-brady-hardened",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "8f14e45fceea167a5a36dedd4bea25438f14e45fceea167a5a36dedd4bea2543"
        }
      ]
    },
    {
      "type": "cryptographic-asset",
      "bom-ref": "pkg:generic/ezurio/summit-linux-fips-core-crypto@1.0.0",
      "supplier": {
        "name": "Ezurio LLC (formerly Laird Connectivity)",
        "url": [
          "https://www.ezurio.com"
        ]
      },
      "name": "Summit Linux FIPS Core Crypto Module",
      "version": "1.0.0",
      "description": "NIST CMVP FIPS 140-3 Level 1 Validated Cryptographic Module (Certificates #5054 / #5090)",
      "cpe": "cpe:2.3:a:ezurio:summit_linux_fips_core_crypto_module:1.0.0:*:*:*:*:*:*:*",
      "purl": "pkg:generic/ezurio/summit-linux-fips-core-crypto@1.0.0",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "c9f0f895fb98ab9159f51fd0297e236dc9f0f895fb98ab9159f51fd0297e236d"
        }
      ]
    },
    {
      "type": "library",
      "bom-ref": "pkg:generic/openssl/openssl-fips-provider@3.1.2",
      "supplier": {
        "name": "OpenSSL Software Services"
      },
      "name": "openssl-fips-provider",
      "version": "3.1.2",
      "description": "NIST CMVP FIPS 140-3 Level 1 Validated Cryptographic Provider (Certificate #4985)",
      "cpe": "cpe:2.3:a:openssl:openssl:3.1.2:*:*:*:*:*:*:*",
      "purl": "pkg:generic/openssl/openssl-fips-provider@3.1.2",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "a01c584e9024998f888d5942994a2161a01c584e9024998f888d5942994a2161"
        }
      ]
    },
    {
      "type": "application",
      "bom-ref": "pkg:generic/ezurio/summit-supplicant-sdcsupp@12.40.0.12",
      "supplier": {
        "name": "Ezurio LLC (formerly Laird Connectivity)",
        "url": [
          "https://www.ezurio.com"
        ]
      },
      "name": "ezurio-summit-supplicant-sdcsupp",
      "version": "12.40.0.12",
      "description": "Ezurio Enterprise 802.1X Supplicant (EAP-TLS, PEAP, EAP-TTLS, WPA3-Enterprise 192-bit CNSA, 802.11w PMF)",
      "cpe": "cpe:2.3:a:ezurio:summit_supplicant:12.40.0.12:*:*:*:*:*:*:*",
      "purl": "pkg:generic/ezurio/summit-supplicant-sdcsupp@12.40.0.12",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "6512bd43d9caa6e02c990b0a82652dca6512bd43d9caa6e02c990b0a82652dca"
        }
      ]
    },
    {
      "type": "library",
      "bom-ref": "pkg:generic/ezurio/laird-linux-backports@11.171.0.24",
      "supplier": {
        "name": "Ezurio LLC (formerly Laird Connectivity)"
      },
      "name": "ezurio-laird-linux-backports",
      "version": "11.171.0.24",
      "description": "Ezurio Linux Backports wireless kernel driver (brcmfmac / mwifiex with hwcrypto=0 FIPS bypass support)",
      "purl": "pkg:generic/ezurio/laird-linux-backports@11.171.0.24",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "c20ad4d76fe97759aa27a0c99bff6710c20ad4d76fe97759aa27a0c99bff6710"
        }
      ]
    },
    {
      "type": "firmware",
      "bom-ref": "pkg:generic/infineon/cyw4373e-usb-firmware@13.10.271.297",
      "supplier": {
        "name": "Infineon Technologies AG / Ezurio LLC"
      },
      "name": "infineon-cyw4373e-usb-firmware",
      "version": "13.10.271.297",
      "description": "Signed Wi-Fi 5 (802.11ac) PHY/MAC radio firmware binary for Ezurio Sterling-LWB5+ USB Adapter (Part # 450-00137)",
      "cpe": "cpe:2.3:o:infineon:cyw4373e_firmware:13.10.271.297:*:*:*:*:*:*:*",
      "purl": "pkg:generic/infineon/cyw4373e-usb-firmware@13.10.271.297",
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "c51ce410c124a10e0db5e4b97fc2af39c51ce410c124a10e0db5e4b97fc2af39"
        }
      ]
    }
  ],
  "dependencies": [
    {
      "ref": "pkg:generic/brady/benchtop-printer-system@4.2.0",
      "dependsOn": [
        "pkg:generic/brady/brady-print-engine@4.2.0",
        "pkg:generic/linux/linux-kernel@6.6.52-brady-hardened",
        "pkg:generic/ezurio/summit-supplicant-sdcsupp@12.40.0.12"
      ]
    },
    {
      "ref": "pkg:generic/brady/brady-print-engine@4.2.0",
      "dependsOn": [
        "pkg:generic/openssl/openssl-fips-provider@3.1.2"
      ]
    },
    {
      "ref": "pkg:generic/ezurio/summit-supplicant-sdcsupp@12.40.0.12",
      "dependsOn": [
        "pkg:generic/ezurio/summit-linux-fips-core-crypto@1.0.0",
        "pkg:generic/ezurio/laird-linux-backports@11.171.0.24"
      ]
    },
    {
      "ref": "pkg:generic/ezurio/laird-linux-backports@11.171.0.24",
      "dependsOn": [
        "pkg:generic/linux/linux-kernel@6.6.52-brady-hardened",
        "pkg:generic/infineon/cyw4373e-usb-firmware@13.10.271.297"
      ]
    }
  ]
}
```

---

### Template B.2: CISA-Compliant VEX (Vulnerability Exploitability eXchange) & CVE Clean-Release Attestation Report Template

#### 1. Dual Regulatory Purpose of This Artifact
1. **EU RED Cyber (`EN 18031-1:2024` Mechanism `[GEC-1]`):** As highlighted in Ezurio's June 2025 Cybersecurity Update (Slide 8 & Slide 13), `EN 18031-1 [GEC-1]` mandates *"Up-to-date software with no publicly known exploitable vulnerabilities"* and explicitly requires accredited Notified Bodies (Eurofins / Element) to inspect the combined SBOM and CVE/VEX scan report prior to issuing a Type Examination Certificate.
2. **A&D Customer InfoSec Gatekeepers (Lockheed Martin / DoD ISSMs):** Defense customers run automated NVD/CVE matches against submitted SBOMs. Without a companion **VEX (Vulnerability Exploitability eXchange)** statement, any unexploitable upstream Linux kernel or OpenSSL CVE will freeze the ATO approval.

#### 2. Reference Mapping: CISA's 5 Standard "Not Affected" Justifications Across Standards
Whenever an upstream open-source library in the SBOM has an NVD CVE entry that is **not exploitable** in the Brady Benchtop Printer + Ezurio USB Dongle architecture, Brady's VEX statement MUST use one of CISA's 5 standardized justification codes:

| CISA Standard Justification Code | OASIS CSAF 2.0 `flags[].label` | CycloneDX v1.5 `analysis.justification` | SPDX v2.3 / v3.0 `VexJustificationType` | Engineering Meaning in Brady Printer + Ezurio Context |
| :--- | :--- | :--- | :--- | :--- |
| **`component_not_present`** | `component_not_present` | `code_not_present` | `componentNotPresent` | Sub-package flagged by broad CPE match is excluded from the Yocto image. |
| **`vulnerable_code_not_present`** | `vulnerable_code_not_present` | `code_not_present` | `vulnerableCodeNotPresent` | Vulnerable source file or compile-time `#ifdef` option (e.g., `CONFIG_NFSD`, `SSLv3`) was stripped out during compilation. |
| **`vulnerable_code_not_in_execute_path`** | `vulnerable_code_not_in_execute_path` | `code_not_reachable` | `vulnerableCodeNotInExecutePath` | Code exists in a shared library (e.g., `libcrypto` X.400 ASN.1 parser), but no printer or supplicant daemon ever invokes the function. |
| **`vulnerable_code_cannot_be_controlled_by_adversary`** | `vulnerable_code_cannot_be_controlled_by_adversary` | `requires_environment` / `requires_configuration` | `vulnerableCodeCannotBeControlledByAdversary` | Code path only processes trusted, cryptographically signed inputs or local loopback parameters inaccessible to network attackers. |
| **`inline_mitigations_already_exist`** | `inline_mitigations_already_exist` | `protected_by_mitigating_control` | `inlineMitigationsAlreadyExist` | Built-in OS/hardware controls (e.g., `nftables` drop, USB `VID/PID` kernel block, or `hwcrypto=0` bypass) prevent exploitation. |

---

#### 3. Copy-Paste Template: Brady CVE Clean-Release Attestation & VEX Triage Report

```markdown
# BRADY CORPORATION — CVE CLEAN-RELEASE ATTESTATION & VEX REPORT
**Document ID:** BRADY-VEX-2026-0420  
**Product Scope:** Brady Benchtop Printer Firmware v[4.2.0] + Ezurio USB Wi-Fi Dongle (`Sterling-LWB5+ 450-00137` / `Summit 60`)  
**Companion SBOM Serial Number:** `urn:uuid:7b91e840-8b2f-4e92-a3d1-90451c2e8a01`  
**Regulatory Alignment:** EU RED `EN 18031-1:2024 [GEC-1]`, EU CRA Annex I Part I(2)(a), US EO 14028 / CISA VEX Minimum Elements  
**Scan Date & NVD Feed Timestamp:** [YYYY-MM-DDTHH:MM:SSZ]  

## 1. Executive Clean-Release Attestation (`EN 18031-1 [GEC-1]`)
Brady Corporation hereby attests that the combined Software Bill of Materials (SBOM) for **Brady Benchtop Printer Firmware v[4.2.0]** and the integrated **Ezurio Wireless Software Stack (`sdcsupp` v12.40.0.12, Linux Backports v11.171.0.24, and Infineon/NXP Radio Firmware)** has been analyzed against the NIST National Vulnerability Database (NVD), CISA Known Exploited Vulnerabilities (KEV) catalog, and Ezurio Upstream Security Advisories.

As of the release date above:
1. **Zero (0) Unmitigated Critical or High Exploitable Vulnerabilities:** The product contains **zero** publicly known exploitable vulnerabilities (`vex_status = affected`) across its network, wireless, USB, or local interfaces.
2. **CISA KEV Verification:** Zero components contain unpatched vulnerabilities listed in the CISA Known Exploited Vulnerabilities (KEV) catalog.
3. **VEX Disposition of Upstream Scanner Matches:** All historical or non-reachable CVEs flagged by automated CPE version scanners against upstream packages (Linux Kernel, OpenSSL FIPS Module, wpa_supplicant/sdcsupp) have been either patched (`fixed`) or formally verified as unexploitable (`not_affected`) per CISA VEX guidelines below.

## 2. VEX Disposition Table for Common Customer Scanner Matches

| CVE ID | Component & Version | CVSS v3.1 | VEX Status | CISA Standard Justification | Technical Engineering Rationale (Host OS + Ezurio Dongle) |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **CVE-2023-52424** | `wpa_supplicant` / Wi-Fi SSID Confusion (`Framing Frames`) | 7.5 (High) | **`fixed`** | N/A (Patched in Release) | Patched in Ezurio `Summit Supplicant (sdcsupp)` v12.40.0.12 and radio firmware via authenticated beacon protection and SSID binding verification. |
| **CVE-2024-0727** | `openssl` v3.1.2 (PKCS#12 null dereference) | 5.5 (Med) | **`not_affected`** | `vulnerable_code_cannot_be_controlled_by_adversary` | To preserve the unalterable NIST CMVP FIPS 140-3 Level 1 binary hash of the OpenSSL 3.1.2 FIPS Provider (`Cert #4985`), the FIPS module binary is untouched; however, PKCS#12 parsing occurs outside the FIPS boundary in the patched `libcrypto` v3.1.7 wrapper and is restricted strictly to RBAC-authenticated Security Administrators. |
| **CVE-2024-26642** | `linux-kernel` v6.6.x (`netfilter: nf_tables`) | 7.8 (High) | **`fixed`** | N/A (Patched in Release) | Fixed upstream in Linux Kernel LTS `v6.6.52-brady-hardened`. Unprivileged user namespaces (`CONFIG_USER_NS`) are also disabled in the printer kernel config. |
| **CVE-2024-3596** | RADIUS Protocol (`Blast-RADIUS` MD5 collision) | 9.0 (Crit) | **`not_affected`** | `vulnerable_code_not_in_execute_path` | The Brady Benchtop Printer + Ezurio USB Dongle operates strictly as an **802.1X EAP Supplicant (Client)** communicating over Layer-2 EAPOL to the Wireless AP. It does **not** run a RADIUS server or RADIUS client over UDP 1812, and uses mutual X.509 EAP-TLS inside an encrypted TLS 1.2/1.3 tunnel. |
| **CVE-2022-47622** | Broadcom/Infineon Wi-Fi Chipset Hardware Crypto | 6.5 (Med) | **`not_affected`** | `inline_mitigations_already_exist` | Patched in Infineon `CYW4373E` firmware `v13.10.271.297`. Furthermore, when **FIPS 140-3 Mode** is enabled, on-chip hardware crypto acceleration is disabled (`hwcrypto=0`), routing all frame encryption through the host FIPS 140-3 software boundary. |

**Authorized Signatory:**  
_________________________________________  
**[Name / Title], Director of Product Security & Firmware Engineering**  
**Brady Corporation** | `security@bradycorp.com`
```

---

#### 4. Copy-Paste Machine-Readable OASIS CSAF 2.0 VEX JSON Template (`brady-benchtop-vex.csaf.json`)

```json
{
  "document": {
    "category": "csaf_vex",
    "csaf_version": "2.0",
    "publisher": {
      "category": "vendor",
      "name": "Brady Corporation PSIRT",
      "namespace": "https://www.bradyid.com/security",
      "contact_details": "security@bradycorp.com"
    },
    "title": "Brady Benchtop Printer Firmware v4.2.0 & Ezurio Wi-Fi Dongle VEX Advisory",
    "tracking": {
      "current_release_date": "2026-12-09T18:00:00Z",
      "id": "BRADY-VEX-2026-0420",
      "initial_release_date": "2026-12-09T18:00:00Z",
      "revision_history": [
        {
          "date": "2026-12-09T18:00:00Z",
          "number": "1.0.0",
          "summary": "Initial clean-release VEX attestation for Firmware v4.2.0 + Ezurio Wi-Fi stack"
        }
      ],
      "status": "final",
      "version": "1.0.0"
    }
  },
  "product_tree": {
    "branches": [
      {
        "category": "vendor",
        "name": "Brady Corporation",
        "branches": [
          {
            "category": "product_name",
            "name": "Brady Benchtop Printer Firmware with Ezurio Wi-Fi Stack",
            "branches": [
              {
                "category": "product_version",
                "name": "4.2.0",
                "product": {
                  "name": "Brady Benchtop Printer Firmware v4.2.0 (with Ezurio Sterling-LWB5+ 450-00137 / Summit 60)",
                  "product_id": "BRADY-FW-4.2.0",
                  "product_identification_helper": {
                    "cpe": "cpe:2.3:o:bradycorp:benchtop_printer_firmware:4.2.0:*:*:*:*:*:*:*",
                    "purl": "pkg:generic/brady/benchtop-printer-system@4.2.0"
                  }
                }
              }
            ]
          }
        ]
      }
    ]
  },
  "vulnerabilities": [
    {
      "cve": "CVE-2024-3596",
      "notes": [
        {
          "category": "description",
          "text": "Blast-RADIUS protocol vulnerability in UDP RADIUS packets without Message-Authenticator."
        }
      ],
      "product_status": {
        "known_not_affected": [
          "BRADY-FW-4.2.0"
        ]
      },
      "flags": [
        {
          "label": "vulnerable_code_not_in_execute_path",
          "product_ids": [
            "BRADY-FW-4.2.0"
          ]
        }
      ],
      "threats": [
        {
          "category": "impact",
          "details": "Not Affected: The printer and Ezurio Summit Supplicant operate strictly as a Layer-2 802.1X EAP-TLS supplicant and do not execute RADIUS UDP client/server code.",
          "product_ids": [
            "BRADY-FW-4.2.0"
          ]
        }
      ]
    }
  ]
}
```

---

### Template B.3: Brady PSIRT Coordinated Vulnerability Disclosure (CVD) & SLA Policy Template
*(Incorporating ISO/IEC 29147, ISO/IEC 30111, UK PSTI Support Period, and Mandatory EU Cyber Resilience Act Article 14 24-Hour / 72-Hour ENISA Reporting Effective September 11, 2026)*

```markdown
# BRADY CORPORATION — PRODUCT SECURITY INCIDENT RESPONSE TEAM (PSIRT) & COORDINATED VULNERABILITY DISCLOSURE (CVD) POLICY

**Policy Version:** 2.0 (EU CRA Article 14 & A&D Defense Ready)  
**Effective Date:** September 11, 2026  
**Applicable Products:** All Connected Brady Benchtop Printers (`i7500`, `i5300`, `i4311`, `S3700`, `Project Radius`), Wireless Accessories (`Ezurio USB Wi-Fi Dongles`), and `Brady Workstation` Software  
**Standards Alignment:** ISO/IEC 29147:2018, ISO/IEC 30111:2019, EU Cyber Resilience Act (Regulation (EU) 2024/2847 Articles 13 & 14), UK Product Security and Telecommunications Infrastructure (PSTI) Act 2022, NIST SP 800-171 `3.14.1`  

---

## 1. Public Vulnerability Reporting Intake Channels (`ISO/IEC 29147`)
Security researchers, enterprise customers, defense ISSMs, and national CSIRTs can report suspected security vulnerabilities in any Brady hardware, firmware, wireless module, or software product via:
- **Primary Encrypted Email:** `security@bradycorp.com` (PGP Key Fingerprint: `[XXXX-XXXX-XXXX-XXXX-XXXX]`)
- **Web Submission Portal:** `https://www.bradyid.com/support/security-advisories`
- **RFC 9116 `/.well-known/security.txt` (Hosted on Printer HTTPS UI & Corporate Web):**
  ```text
  Contact: mailto:security@bradycorp.com
  Encryption: https://www.bradyid.com/.well-known/pgp-key.txt
  Policy: https://www.bradyid.com/support/psirt-cvd-policy
  Preferred-Languages: en, de, fr
  Expires: 2027-12-31T23:59:59Z
  ```

### Safe Harbor Statement
Brady Corporation pledges not to initiate legal action against security researchers or customer red teams who discover and report vulnerabilities in good faith in accordance with this policy, without disrupting customer production systems or exfiltrating third-party data.

---

## 2. Vulnerability Triage & Remediation SLA Matrix (`ISO/IEC 30111`)
Brady PSIRT continuously monitors the NVD, CISA KEV, Linux Kernel Security, OpenSSL advisories, and **Ezurio Upstream Security Bulletins**. Upon receipt of an external report or upstream component CVE match, Brady enforces the following binding SLAs:

| Severity Rating (CVSS v3.1 / v4.0) | Initial Receipt Acknowledgment | Technical Triage & VEX Publication (`CSAF` / `CycloneDX`) | Remediation Target (Signed Firmware Patch Available — Offline & OTA) |
| :--- | :---: | :---: | :---: |
| **Actively Exploited / Zero-Day (`CISA KEV` / `EU CRA Art. 14`)** | **$\le$ 12 Hours** | **$\le$ 24 Hours** (Early Warning) / **$\le$ 72 Hours** (Detailed Mitigation) | **$\le$ 7 – 14 Calendar Days** (Emergency Out-of-Band Signed Patch) |
| **Critical (`CVSS 9.0 – 10.0`)** | **$\le$ 24 Hours** | **$\le$ 5 Business Days** | **$\le$ 30 Calendar Days** |
| **High (`CVSS 7.0 – 8.9`)** | **$\le$ 48 Hours** | **$\le$ 10 Business Days** | **$\le$ 60 Calendar Days** |
| **Medium (`CVSS 4.0 – 6.9`)** | **$\le$ 5 Business Days** | **$\le$ 15 Business Days** | **$\le$ 90 Calendar Days** (or Next Scheduled Quarterly Firmware Maintenance Release) |
| **Low (`CVSS 0.1 – 3.9`)** | **$\le$ 5 Business Days** | **$\le$ 30 Business Days** | Next Scheduled Firmware Maintenance Release |

*Note on Dual-Mode Patch Delivery:* Every security firmware update is published simultaneously as (1) a **100% Offline Cryptographically Signed Update Bundle** (for Mode 1 Air-Gapped Aerospace & Defense customers using local Web UI / Brady Workstation Desktop / USB) and (2) an **Automated Cloud OTA Update** (for Mode 2 Connected Enterprise customers), distributed free of charge with security patches separated from commercial feature upgrades per **EU CRA Annex I Part II(2)**.

---

## 3. Mandatory EU Cyber Resilience Act (`Article 14`) ENISA & CSIRT Notification Runbook
*(Legally Binding as of September 11, 2026 across all products placed on the EU Market)*

Whenever Brady PSIRT becomes aware of an **actively exploited vulnerability** contained in the benchtop printer or its integrated Ezurio wireless stack, or a **severe incident** having an impact on the security of the product, Brady PSIRT executes the mandatory 3-stage notification chain via the **ENISA Single Reporting Platform (SRP)** to both the **CSIRT Designated as Coordinator (CDaC)** and **ENISA**:

```mermaid
sequenceDiagram
    autonumber
    participant Sub as Ezurio Upstream / Researcher / SIEM
    participant PSIRT as Brady PSIRT (security@bradycorp.com)
    participant SRP as ENISA Single Reporting Platform & CSIRT
    participant Cust as A&D ISSMs & Enterprise Customers

    Sub->>PSIRT: T=0h: Report of Actively Exploited Vulnerability or Severe Incident
    Note over PSIRT,SRP: Stage 1: Within 24 Hours of Awareness (Article 14(2)(a) / 14(4)(a))
    PSIRT->>SRP: T ≤ 24h: Submit Early Warning Notification<br>(Affected product SKUs, EU Member States, suspected unlawful/malicious nature)
    Note over PSIRT,SRP: Stage 2: Within 72 Hours of Awareness (Article 14(2)(b) / 14(4)(b))
    PSIRT->>SRP: T ≤ 72h: Submit Detailed Vulnerability / Incident Notification<br>(Technical nature of exploit, sensitivity, initial corrective/mitigating controls)
    PSIRT->>Cust: T ≤ 72h: Issue Customer Security Advisory + CSAF VEX + Temporary Workaround<br>(e.g., Mode 1 Port Lockdown or USB Dongle Removal if RF-related)
    Note over PSIRT,SRP: Stage 3: Final Report (Article 14(2)(c) / 14(4)(c))
    PSIRT->>Cust: Release Signed Firmware Patch (RSA-3072/ECDSA-384) via Offline & OTA Channels
    PSIRT->>SRP: T ≤ 14 Days after Patch (Vulnerability) OR T ≤ 1 Month (Incident):<br>Submit Final Report (Root cause analysis, CVE ID, patch verification)
```

---

## 4. Defined Minimum Security Support Period (`EU CRA Article 13(8)` & `UK PSTI`)
Brady Corporation formally guarantees a minimum **Five (5) Year Security Support Period** following the commercial release or until the published **End-of-Support (EOS) Date** (whichever is longer), specifically:
- **Guaranteed Minimum Support Window:** **At least 5 years** from the date of product placement on the market (e.g., for devices shipped in `2026`, guaranteed continuous vulnerability monitoring, SBOM/VEX updates, and free signed security patches through at least **`December 31, 2031`**).
- **Upstream Subcomponent Alignment:** Brady maintains active LTS support agreements and silicon lifecycle alignment with **Ezurio** (`Sterling-LWB5+`, `Summit 60`, and `Sona NX611/IF573` series) and Linux LTS kernels to ensure wireless supplicant and radio firmware patches remain supported throughout the full 5-year+ window.
```

---

## Section 3 (Package C): Defense Supply Chain & Cryptographic Certifications

### Template C.1: FAR 52.204-24 / 52.204-25 / 52.204-26 (NDAA Section 889 Part A & Part B) Representation Certificate Template

#### 1. Sub-Tier Silicon & Hardware Provenance Audit (Track 1A / 2C Verification)
Before signing an **NDAA FY2019 Section 889** (or **NDAA FY2023 Section 5949** semiconductor prohibition) representation for a Defense Prime in Exostar, Brady Compliance relies on the verified sub-tier bill-of-materials lineage below:

| Hardware Subsystem | Manufacturer & Corporate HQ | Core Semiconductor / Chipset Part # | Silicon Vendor & Corporate HQ | Covered Entity Check (`Huawei`, `ZTE`, `Hytera`, `Hikvision`, `Dahua`, `Kaspersky`, `SMIC`, `CXMT`, `YMTC`) |
| :--- | :--- | :--- | :--- | :--- |
| **Brady Benchtop Printer Mainboard** (`i7500`, `i5300`, `i4311`, `S3700`) | **Brady Corporation** (Milwaukee, Wisconsin, USA) | Industrial ARM Cortex-A / SoC, Ethernet PHY, Flash, Secure Element | **NXP Semiconductors** (Netherlands/USA), **Microchip / TI** (USA), **Micron / Winbond** (USA/Taiwan) | **PASS — Zero Covered Entities** |
| **Ezurio Sterling-LWB5+ USB Wi-Fi Dongle** (`450-00137` / `450-00137B`) | **Ezurio LLC** *(formerly Laird Connectivity)* (Akron, Ohio, USA) | **CYW4373E** (Wi-Fi 5 802.11ac + BT 5.2 USB Combo Silicon) | **Infineon Technologies AG** *(formerly Cypress Semiconductor)* (Munich, Germany / San Jose, CA, USA) | **PASS — Zero Covered Entities** |
| **Ezurio Summit 60 / Sterling 60 Series** (`453-00010` / `453-00011`) | **Ezurio LLC** (Akron, Ohio, USA) | **88W8997** (2x2 MU-MIMO Wi-Fi 5 + BT 5.1 Silicon) | **NXP Semiconductors N.V.** *(formerly Marvell Wireless)* (Eindhoven, Netherlands / Austin, TX, USA) | **PASS — Zero Covered Entities** |
| **Ezurio Sona NX611 / Sona IF573 Series** (`453-00139` / `453-00120`) | **Ezurio LLC** (Akron, Ohio, USA) | **NXP IW611** or **Infineon AIROC CYW55573** (Wi-Fi 6 / 6E) | **NXP Semiconductors** (Netherlands/USA) or **Infineon Technologies AG** (Germany/USA) | **PASS — Zero Covered Entities** |

---

#### 2. Copy-Paste Ready Certificate: NDAA Section 889 Part A & Part B Representation (`FAR 52.204-24 / 52.204-25 / 52.204-26`)

```markdown
# CERTIFICATE OF COMPLIANCE & REPRESENTATION: SECTION 889 OF THE FY2019 NATIONAL DEFENSE AUTHORIZATION ACT (NDAA)
**(FAR 52.204-24, FAR 52.204-25, FAR 52.204-26, & DFARS 252.204-7016/7017/7018)**

**Supplier Legal Name:** Brady Corporation (and wholly owned operating subsidiaries)  
**Corporate Headquarters:** 6555 West Good Hope Road, Milwaukee, WI 53223, USA  
**Unique Entity ID (SAM.gov UEI):** `[Insert Brady SAM UEI]` | **CAGE Code:** `[Insert Brady CAGE Code]`  
**Covered Product Scope:**  
1. Brady Industrial Benchtop Thermal Printers (`i7500`, `i5300`, `i4311`, `S3700`, and associated accessories)  
2. Brady / Ezurio Enterprise USB Wi-Fi Adapters (`Sterling-LWB5+ Part # 450-00137 / 450-00137B`, `Summit 60 Series`, `Sona NX611 / IF573 Series`)  
3. Embedded Printer Firmware, Ezurio `Summit Supplicant (sdcsupp)`, and `Brady Workstation` Software  

---

## 1. Definitions & Statutory Scope
In accordance with **Section 889(a)(1)(A) (Part A)** and **Section 889(a)(1)(B) (Part B)** of the John S. McCain National Defense Authorization Act for Fiscal Year 2019 (Pub. L. 115-232) and **FAR 52.204-25(a)**, *"Covered telecommunications equipment or services"* means:
1. Telecommunications equipment produced by **Huawei Technologies Company** or **ZTE Corporation** (or any subsidiary or affiliate of such entities);
2. For the purpose of public safety, security of Government facilities, physical security surveillance of critical infrastructure, and other national security purposes, video surveillance and telecommunications equipment produced by **Hytera Communications Corporation**, **Hangzhou Hikvision Digital Technology Company**, or **Zhejiang Dahua Technology Company** (or any subsidiary or affiliate of such entities);
3. Telecommunications or video surveillance services provided by such entities or using such equipment; or
4. Telecommunications or video surveillance equipment or services produced or provided by an entity that the Secretary of Defense, in consultation with the Director of National Intelligence or the Director of the Federal Bureau of Investigation, reasonably believes to be an entity owned or controlled by, or otherwise connected to, the government of a covered foreign country.

*(Note: This representation also encompasses compliance with **FAR 52.204-23** prohibiting hardware, software, and services developed or provided by **Kaspersky Lab** and **NDAA FY2023 Section 5949** regarding covered semiconductor products/services from **SMIC**, **CXMT**, and **YMTC**).*

---

## 2. Formal Representations (`FAR 52.204-26` & `FAR 52.204-24`)

### A. Representation Regarding Provision of Equipment or Services — Part A (`FAR 52.204-26(c)(1)` & `FAR 52.204-24(d)(1)`)
The Offeror (**Brady Corporation**) represents that it:
- [ ] **does**
- [X] **DOES NOT** provide covered telecommunications equipment or services as a part of its offered products or services to the Government (or Prime Contractor) in the performance of any contract, subcontract, or other contractual instrument.

**Technical Supply-Chain Verification:**  
Brady Corporation has audited the complete hardware Bill of Materials (BOM) and firmware lineage for both the Brady Benchtop Printer and the integrated **Ezurio LLC (U.S.-headquartered) USB Wi-Fi Dongle**. All wireless baseband, RF transceiver, and host microcontroller silicon is designed and supplied exclusively by trusted Western semiconductor manufacturers (**Infineon Technologies AG [Germany/USA]** and **NXP Semiconductors N.V. [Netherlands/USA]**). Zero components, sub-assemblies, or firmware routines originate from Huawei, ZTE, Hytera, Hikvision, Dahua, or their affiliates.

### B. Representation Regarding Use of Equipment or Services — Part B (`FAR 52.204-26(c)(2)` & `FAR 52.204-24(d)(2)`)
After conducting a reasonable inquiry, for purposes of this representation, the Offeror (**Brady Corporation**) represents that it:
- [ ] **does**
- [X] **DOES NOT** use covered telecommunications equipment or services, or any equipment, system, or service that uses covered telecommunications equipment or services as a substantial or essential component of any system, or as critical technology as part of any system.

---

## 3. Contractual Flow-Down & Reporting Undertaking (`FAR 52.204-25`)
Brady Corporation certifies that it complies with the prohibition requirements of **FAR 52.204-25** and **DFARS 252.204-7018**, flows down these requirements to sub-tier component suppliers (including Ezurio LLC), and will notify the Contracting Officer / Prime Contractor within **one (1) business day** per `FAR 52.204-25(d)` in the event any covered telecommunications equipment or services are ever identified during contract performance.

---

**CERTIFIED BY AUTHORIZED CORPORATE REPRESENTATIVE:**

**Signature:** _________________________________________________  
**Printed Name:** `[Authorized Trade / Regulatory Compliance Officer]`  
**Title:** `[VP / Director of Global Trade Compliance & Regulatory Affairs]`  
**Company:** Brady Corporation  
**Date:** `[YYYY-MM-DD]`
```

---

### Template C.2: FAR 52.225-5 / FAR 52.225-6 Trade Agreements Act (TAA) Country-of-Origin Certificate Template & Substantial Transformation Checklist

#### 1. Critical Procurement Engineering Analysis: Ezurio Dongle Country of Origin (`Taiwan` vs. `China`)
Under the **Trade Agreements Act (19 U.S.C. § 2501 et seq.)**, implemented via **FAR 52.225-5 (Trade Agreements)** and **FAR 52.225-6 (Trade Agreements Certificate)**, products acquired under U.S. Government contracts above the TAA threshold (and GSA Multiple Award Schedule contracts at *any* dollar value) must be **"U.S.-made or designated country end products."**

> [!WARNING]
> **Critical Finding from Track 1A / 2C Supply Chain Audit:**  
> - **Taiwan (`TW`), Mexico (`MX`), Malaysia (`MY` - Free Trade / Designated rules depending on agreement), European Union (`DE`/`NL`), United Kingdom (`GB`), Japan (`JP`), and South Korea (`KR`)** are **TAA Designated Countries** (WTO GPA or Free Trade Agreement countries under `FAR 25.003`).  
> - **China (`CN`)** is **NOT** a TAA Designated Country.  
> - As verified in Ezurio's distributor/PCN data, Ezurio manufactures wireless modules and the `Sterling-LWB5+ USB Adapter (450-00137)` across contract manufacturing lines in **both Taiwan (`TW` — TAA Compliant) and China (`CN` — Non-TAA)**.  
> - Therefore, how Brady bundles, transforms, or specifies the SKU on a defense quote determines TAA compliance!

#### 2. Three-Path TAA Compliance & Substantial Transformation Engineering Checklist (`19 CFR § 177.22` & `FAR 25.003`)

Use this checklist before issuing a TAA Certificate for a customer quote:

| Procurement Scenario | TAA Legal Rule (`FAR 25.003` & U.S. Customs Rulings) | Mandatory Brady Engineering & Supply Chain Action | TAA Status |
| :--- | :--- | :--- | :---: |
| **Path 1: Bundled System SKU**<br>*(Brady Benchtop Printer + Ezurio USB Wi-Fi Dongle sold together as a single integrated Printer System SKU / Single Contract Line Item [CLIN])* | Under `FAR 25.003`, the "end product" is the **complete Benchtop Printer System**. Under U.S. Customs and Border Protection (CBP) **Substantial Transformation** doctrine (`19 CFR § 177.22`), subcomponents lose their separate identity when integrated into a complex printing system whose PCBA assembly, mechanical integration, calibration, and signed OS/cryptographic firmware programming occur in the **United States or a TAA Designated Country** (e.g., USA / Mexico / EU). | 1. Quote and invoice the Wireless Benchtop Printer as a **single unified End-Product SKU / single CLIN** (do not break out a Chinese-origin dongle as a separate standalone line item on a GSA/TAA order).<br>2. Perform final system integration, unified firmware flashing (`Printer OS + Ezurio Supplicant`), and QC testing in Brady's U.S. or TAA-designated manufacturing plant. | **100% TAA COMPLIANT**<br>*(Certify under `FAR 52.225-6(a)` as U.S.-Made or Designated Country End Product)* |
| **Path 2: Standalone Accessory SKU (TAA-Locked Lot)**<br>*(Ezurio USB Wi-Fi Dongle ordered by itself as a standalone Spare/Upgrade CLIN on a GSA Schedule or TAA Contract)* | When the USB Wi-Fi Dongle is sold as a **standalone CLIN**, the dongle *itself* is the "end product" under `FAR 52.225-5` and cannot claim substantial transformation from a printer it was shipped separately from. Simply flashing software onto a finished COTS USB stick generally does *not* satisfy physical substantial transformation by itself unless combined with PCBA/module assembly. | **Option 2A (TAA Country Lot Lock):** Procure Ezurio `450-00137` (or `Summit 60` / `Sona NX611` modules) strictly from Ezurio's **Taiwan (`TW` — WTO GPA Designated Country)** manufacturing line with a dedicated Brady **"-TAA" SKU** (e.g., `BRADY-WIFI-USB-TAA`) verified by Ezurio Certificate of Origin.<br>**Option 2B (U.S./Mexico Carrier Assembly):** Purchase the bare SMT radio module (`Sterling-LWB5+` / `Summit 60` / `Sona NX611`) and perform **SMT reflow onto a Brady USB carrier PCB + housing assembly + cryptographic provisioning** in the **USA or Mexico**. | **100% TAA COMPLIANT**<br>*(Certify under `FAR 52.225-6(a)` — Country of Origin: `US`, `MX`, or `TW`)* |
| **Path 3: Standalone Non-TAA COTS Lot (`CN` Origin)**<br>*(Standard commercial inventory lot originating from China quoted as a standalone CLIN)* | If a standalone accessory lot has `Country of Origin: China (CN)`, it cannot be certified under paragraph `(a)` of `FAR 52.225-6` and must be disclosed under paragraph `(b)` (or supplied only on commercial/sub-threshold orders where TAA `FAR 52.225-5` is not applicable). | Disclose the standalone accessory line item in the **`FAR 52.225-6(b)` Other End Products table** or substitute the **`BRADY-WIFI-USB-TAA` (Taiwan/US)** SKU prior to bid submission. | **Requires `52.225-6(b)` Disclosure or Swap to `-TAA` SKU** |

---

#### 3. Copy-Paste Ready Certificate: Trade Agreements Certificate (`FAR 52.225-5` & `FAR 52.225-6`)

```markdown
# TRADE AGREEMENTS ACT (TAA) CERTIFICATE OF COUNTRY OF ORIGIN
**(Pursuant to FAR 52.225-5 "Trade Agreements" & FAR 52.225-6 "Trade Agreements Certificate")**

**Offeror / Manufacturer:** Brady Corporation, 6555 West Good Hope Road, Milwaukee, WI 53223, USA  
**Solicitation / Purchase Order / Contract Number:** `[Insert Prime PO or Solicitation #]`  
**Customer / Prime Contractor:** `[e.g., Lockheed Martin Corporation / U.S. Department of Defense]`  

---

## 1. FAR 52.225-6 Representation
**(a) U.S.-Made or Designated Country End Products:**  
The Offeror (**Brady Corporation**) hereby certifies that each end product listed below, except those listed in paragraph (b) of this provision, is a **U.S.-made or designated country end product**, as defined in the clause of this solicitation entitled **"Trade Agreements" (`FAR 52.225-5` / `FAR 25.003`)**, having been wholly manufactured or substantially transformed in the United States or an approved World Trade Organization Government Procurement Agreement (WTO GPA) / Free Trade Agreement (FTA) designated country:

| Contract Line Item No. (CLIN) | Brady Part Number / SKU | Product Description | Harmonized Tariff Schedule (HTS) Code | Country of Origin (Substantial Transformation) | TAA Qualification Basis (`FAR 25.003`) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **0001** | `[e.g., i7500-WIFI-TAA]` | Brady Benchtop Thermal Printer System with Integrated Enterprise Wi-Fi Module | `8443.32.10` | **United States (`US`)** *(or `MX` / `DE` per model)* | **U.S.-Made / FTA Designated Country End Product** |
| **0002** | `[e.g., BRADY-WIFI-USB-TAA]` | Brady / Ezurio Enterprise USB Wi-Fi Adapter (`Sterling-LWB5+` / `Summit 60` TAA Series) | `8517.62.00` | **Taiwan (`TW`)** *(or `US` / `MX` Carrier Assembly)* | **WTO GPA Designated Country End Product (`Taiwan`)** |

**(b) Other End Products (If Applicable):**  
The Offeror lists as other end products those supplies that are *not* U.S.-made or designated country end products:

| Other End Products — Line Item No. (CLIN) | Brady Part Number / SKU | Country of Origin |
| :---: | :--- | :---: |
| **None (`N/A`)** *(All offered CLINs qualify under Paragraph (a) above)* | `N/A` | `N/A` |

**(c) Evaluation Notice:**  
Brady Corporation acknowledges that the Government / Prime Contractor evaluates offers in accordance with the policies and procedures of Part 25 of the Federal Acquisition Regulation (`FAR Part 25` / `DFARS Part 225`).

---

**CERTIFIED BY AUTHORIZED CORPORATE REPRESENTATIVE:**

**Signature:** _________________________________________________  
**Printed Name:** `[Authorized Global Trade Compliance Officer]`  
**Title:** `[Director of Global Trade Compliance / Customs Counsel]`  
**Company:** Brady Corporation  
**Date:** `[YYYY-MM-DD]`
```

---

### Template C.3: NIST CMVP FIPS 140-3 Level 1 Cryptographic Module Customer Attestation Letter Template

#### 1. Verified NIST CMVP Certificate Numbers (Live Research Findings)
Defense ISSMs and CMMC Level 2 assessors (`SC.L2-3.13.11`) **reject** generic marketing claims like *"uses AES-256 FIPS compliant encryption."* They require the **exact 4-digit NIST Cryptographic Module Validation Program (CMVP) Certificate Number** so they can look it up on `csrc.nist.gov` and record it in their System Security Plan (SSP).

Our live audit of the NIST CMVP database confirms the exact active **FIPS 140-3 Level 1** certificates governing the Brady Benchtop Printer + Ezurio architecture:

| Cryptographic Module Name | Vendor | Standard & Overall Level | Exact NIST CMVP Certificate # | Accredited CST Lab | Role in Brady Benchtop + Ezurio USB Wi-Fi Architecture |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Summit Linux FIPS Core Crypto Module** | **Ezurio LLC** *(formerly Laird Connectivity)* | **FIPS 140-3 Level 1** | **Certificate `#5054`** (Firmware)<br>**Certificate `#5090`** (Firmware-Hybrid)<br>*(Supersedes FIPS 140-2 Cert `#3806`)* | atsec information security corp | Provides the NIST-validated cryptographic engine for **Ezurio `Summit Supplicant (sdcsupp)`** (WPA2/WPA3-Enterprise, 802.1X EAP-TLS, CCMP/GCMP data-in-transit) on Linux hosts. |
| **OpenSSL FIPS Provider (v3.1.2)** | **OpenSSL Software Services** | **FIPS 140-3 Level 1** | **Certificate `#4985`**<br>*(Supersedes OpenSSL 3.0.9 FIPS 140-2 Certs `#4282` / `#4811`)* | atsec information security corp | Provides the Host Linux OS cryptographic boundary for **IPPS (TCP 631)**, **HTTPS Web UI / REST API (TCP 443)**, **Syslog-TLS (TCP 6514)**, **SSHv2**, and **RSA/ECDSA Firmware Signature Verification**. |
| **wolfCrypt Cryptographic Module (v5.x)** *(Alternative Host/MCU Option)* | **wolfSSL Inc.** | **FIPS 140-3 Level 1** | **Certificate `#4718`** / **Certificate `#5041`** | atsec / Lightship Security | Validated lightweight FIPS 140-3 Level 1 option for constrained embedded Linux or Architecture B (Offloaded MCU Dongle). |

---

#### 2. Copy-Paste Ready Template: Customer Attestation Letter for NIST CMVP FIPS 140-3 Level 1 Validation

```markdown
# BRADY CORPORATION — ENGINEERING LETTER OF ATTESTATION
## NIST CMVP FIPS 140-3 Level 1 Cryptographic Module Validation & Boundary Architecture

**Date:** `[YYYY-MM-DD]`  
**To:** Information System Security Manager (ISSM) / Cybersecurity Compliance & Risk Assessment (CCRA) Board  
**Customer Organization:** `[e.g., Lockheed Martin Aeronautics / Missiles and Fire Control / Space]`  
**Subject:** Formal NIST CMVP FIPS 140-3 Level 1 Cryptographic Validation Mapping for Brady Benchtop Printers (`[i7500 / i5300 / i4311]`) Equipped with Ezurio Enterprise USB Wi-Fi Adapter (`[450-00137 / Summit 60]`)  
**Reference Standards:** FIPS PUB 140-3, ISO/IEC 19790:2012, NIST SP 800-171 Rev 2/Rev 3 Control `3.13.11`, CMMC 2.0 Level 2 Practice `SC.L2-3.13.11`, DISA Wireless LAN & Network Printer STIGs  

---

Dear Information System Security Manager / Compliance Assessor,

**Brady Corporation** hereby provides this formal Letter of Attestation confirming that the **Brady Benchtop Thermal Printer (`[Model i7500 / i5300 / i4311]`, Firmware v`[4.2.0]` or later)**, when equipped with the approved **Ezurio Enterprise USB Wi-Fi Adapter** and configured in **FIPS 140-3 Mode**, utilizes **NIST Cryptographic Module Validation Program (CMVP) FIPS 140-3 Level 1 validated cryptographic modules** to protect all wireless and wired data-in-transit, authentication exchanges, and firmware integrity operations.

---

## 1. Referenced NIST CMVP FIPS 140-3 Validation Certificates
For inclusion in your facility's **System Security Plan (SSP)**, **Authority to Operate (ATO)** package, or **Exostar CCRA** compliance dossier, the cryptographic operations of the combined Printer + Wireless Adapter system are executed strictly within the following NIST CMVP validated cryptographic boundaries:

1. **Wireless 802.1X EAP-TLS & Wi-Fi Data-in-Transit Cryptographic Module:**
   - **Module Name:** `Summit Linux FIPS Core Crypto Module`
   - **Vendor:** Ezurio LLC *(formerly Laird Connectivity)*
   - **Validation Standard:** **FIPS 140-3 Overall Level 1**
   - **NIST CMVP Certificate Numbers:** **Certificate `#5054`** (Firmware) and **Certificate `#5090`** (Firmware-Hybrid) *(succeeding legacy FIPS 140-2 Certificate `#3806`)*
   - **CMVP Verification URL:** `https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5054` and `https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5090`

2. **Host OS TLS 1.2/1.3 (IPPS Print, HTTPS Admin, Syslog-TLS), SSHv2, & Firmware Signature Cryptographic Module:**
   - **Module Name:** `OpenSSL FIPS Provider` (v3.1.2) *(or `wolfCrypt` FIPS 140-3 Module where applicable)*
   - **Validation Standard:** **FIPS 140-3 Overall Level 1**
   - **NIST CMVP Certificate Number:** **Certificate `#4985`** *(or wolfCrypt Certificates **`#4718`** / **`#5041`**)*
   - **CMVP Verification URL:** `https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4985`

---

## 2. Cryptographic Boundary Architecture: How the USB Wi-Fi Dongle Achieves End-to-End FIPS 140-3 Compliance
Under NIST CMVP rules, a commercial Wi-Fi baseband/radio transceiver IC inside a USB adapter (`Infineon CYW4373E` or `NXP 88W8997/IW611`) is a physical/MAC radio peripheral and does not hold a standalone end-to-end CMVP certificate for its internal hardware encryption offload engine.

To guarantee strict, unbroken **FIPS 140-3 Level 1** compliance from the Host Printer CPU across the USB bus and over the air:
1. **Hardware Crypto Offload Bypass (`hwcrypto=0`):** When the administrator enables **FIPS 140-3 Mode** on the Brady Benchtop Printer, the Ezurio Linux wireless driver disables unvalidated on-chip Wi-Fi hardware encryption acceleration on the USB dongle.
2. **Host-Executed Validated Crypto Boundary:** All IEEE 802.1X EAP-TLS mutual certificate handshakes, PRF/HKDF key derivations, and IEEE 802.11i/802.11ax **AES-CCMP-128 / AES-GCMP-256** frame encryption and decryption are executed in software **inside the NIST CMVP FIPS 140-3 Level 1 validated `Summit Linux FIPS Core Crypto Module` (`#5054` / `#5090`)** running on the printer's host processor before encrypted 802.11 frames are passed over the USB 2.0 bus to the Ezurio radio for RF transmission.
3. **Double-Layer Encryption of CUI Print Streams:** In addition to Layer-2 WPA2/WPA3-Enterprise FIPS encryption, print jobs submitted over **IPPS (TCP 631)** are encrypted at Layer-4/7 using **TLS 1.2 or TLS 1.3** via the **OpenSSL FIPS 140-3 Provider (`#4985`)**, ensuring printed CUI markings remain cryptographically protected even across internal routing hops.
4. **Power-On Self-Tests (POST) & Conditional Algorithm Self-Tests (CAST):** On every printer boot, both FIPS 140-3 modules execute mandatory HMAC-SHA-256 integrity verification and Known Answer Tests (KATs) before any network interface (`wlan0` or `eth0`) is permitted to pass traffic. If any self-test fails, the module enters a hard error state and disables all network interfaces.

---

## 3. Approved FIPS 140-3 Algorithms Enforced in FIPS Mode

| Cryptographic Function | Approved FIPS 140-3 Algorithms Enforced | Prohibited / Disabled Non-Approved Algorithms |
| :--- | :--- | :--- |
| **Symmetric Encryption (Wi-Fi & TLS)** | `AES-128-CBC/GCM/CCM`, `AES-256-CBC/GCM/CCM/GCMP` (FIPS 197 / SP 800-38A/C/D) | `RC4`, `DES`, `3DES`, `TKIP`, `WEP`, `ChaCha20-Poly1305` (disabled in strict FIPS profile) |
| **Asymmetric Auth & Key Exchange (`802.1X`, `TLS`, `SSH`, `SCEP`)** | `RSA` (2048/3072/4096-bit, FIPS 186-5), `ECDSA` & `ECDH` (`P-256`, `P-384`, `P-521`, SP 800-56A Rev 3) | `RSA < 2048-bit`, `DSA`, non-NIST curves (unless approved under SP 800-186), anonymous DH |
| **Cryptographic Hashing & MAC** | `SHA-256`, `SHA-384`, `SHA-512` (FIPS 180-4); `HMAC-SHA-256/384/512` (FIPS 198-1); `CMAC-AES` | `MD5`, `SHA-1` (completely blocked for certificate and firmware signatures) |
| **Random Bit Generation** | `CTR_DRBG` / `HMAC_DRBG` (NIST SP 800-90A Rev 1) seeded via SP 800-90B entropy source | Non-validated PRNGs (`rand()`, `/dev/urandom` without SP 800-90A DRBG conditioning) |

---

## 4. Customer ISSM Verification Procedure (How to Confirm FIPS Mode on the Printer)
Your security assessment team can verify that the printer is operating inside its validated FIPS 140-3 mode via any of the following three methods:
1. **Local Touchscreen / HTTPS Web UI:** Navigate to `Settings -> Security -> Cryptographic Policy -> FIPS 140-3 Mode` and verify status reads **`ENABLED (POST Passed — Certs #5054 / #5090 / #4985)`**.
2. **REST API Verification:** Query `GET https://<printer-ip>/api/v1/security/fips-status` -> returns:
   ```json
   {
     "fips_mode_enabled": true,
     "post_self_test_status": "PASSED",
     "wifi_hw_crypto_bypass": true,
     "validated_modules": [
       { "name": "Summit Linux FIPS Core Crypto Module", "cmvp_cert": "5054 / 5090", "standard": "FIPS 140-3 Level 1" },
       { "name": "OpenSSL FIPS Provider", "cmvp_cert": "4985", "standard": "FIPS 140-3 Level 1" }
     ]
   }
   ```
3. **Syslog-TLS Boot Audit Event (`RFC 5424`):** Verify receipt of event ID `BRADY-SEC-1403`:  
   `FIPS 140-3 POST Integrity & KAT Check PASSED [Modules: Summit-FIPS #5054/#5090, OpenSSL-FIPS #4985; wlan0 hwcrypto=0 enforced]`.

---

**ATTESTED BY AUTHORIZED ENGINEERING OFFICER:**

**Signature:** _________________________________________________  
**Printed Name:** `[Authorized VP / Director of Engineering or Product Security]`  
**Title:** `[VP of Global R&D / Director of Embedded Systems & Security]`  
**Company:** Brady Corporation | 6555 W. Good Hope Rd, Milwaukee, WI 53223  
**Contact:** `security@bradycorp.com`
```

---

## Glossary of Defense Procurement, Exostar, SBOM/VEX, & Supply Chain Terms

| Term / Acronym | Full Statutory / Technical Name | Definition & Relevance to Brady A&D Sales, Legal, & Customer ISSMs |
| :--- | :--- | :--- |
| **ATO** | Authority to Operate | Formal authorization granted by a Defense Prime **ISSM** or DoD **Authorizing Official (AO)** permitting a specific hardware/software system (such as a wireless Brady Benchtop Printer) to connect to and operate inside an accredited manufacturing network enclave. |
| **CAGE Code / SAM.gov UEI** | Commercial and Government Entity Code / Unique Entity Identifier | Five-character alphanumeric identifier assigned by the Defense Logistics Agency (DLA) and 12-character SAM.gov identifier required on all US Government and Defense Prime supply chain certifications (NDAA Sec 889, TAA). |
| **CCRA (`Exostar CCRA`)** | Cybersecurity Compliance and Risk Assessment | Lockheed Martin's mandatory supplier cybersecurity evaluation module hosted inside the **Exostar** portal, divided into **CCRA-Compliance** (verifying `DFARS 252.204-7012` / `NIST SP 800-171` / `SPRS` status) and **CCRA-Risk** (assessing operational and product risk). |
| **CDI** | Covered Defense Information | Term defined in **DFARS 252.204-7012** encompassing unclassified controlled technical information (CTI) or other CUI marked or identified in a DoD contract and collected, developed, received, transmitted, used, or stored by or on behalf of the contractor. |
| **CISA KEV** | CISA Known Exploited Vulnerabilities Catalog | Authoritative catalog maintained by the US Cybersecurity and Infrastructure Security Agency listing CVEs actively exploited in the wild; zero unpatched CISA KEV vulnerabilities are permitted in Brady firmware releases (`Template B.2`). |
| **CLIN** | Contract Line Item Number | A distinct, separately priced line item on a US Government or Defense Prime purchase order. Under **TAA (`FAR 52.225-5`)**, whether the Ezurio USB Wi-Fi Dongle is bundled into the Printer System CLIN (`Path 1`) or sold as a standalone accessory CLIN (`Path 2`) determines Country-of-Origin certification rules. |
| **CMMC 2.0 (Level 1 / 2 / 3)** | Cybersecurity Maturity Model Certification 2.0 (`32 CFR Part 170` / `DFARS 252.204-7021`) | DoD framework verifying defense contractor implementation of **FAR 52.204-21** (`Level 1` — 15 FCI controls), **NIST SP 800-171 Rev 2** (`Level 2` — 110 CUI practices), and **NIST SP 800-172** (`Level 3`). When placed on a customer's CUI floor, the Brady printer operates as an OT endpoint supporting the customer's CMMC Level 2 enclave (`SC.L2-3.13.11`). |
| **CPE 2.3 & PURL** | Common Platform Enumeration v2.3 & Package URL | Standardized software naming identifiers embedded in every component entry of Brady's **CycloneDX v1.5** and **SPDX v2.3 SBOMs** so customer vulnerability scanners can deterministically match package versions against the NIST NVD. |
| **CSAF 2.0 (`csaf_vex`)** | OASIS Common Security Advisory Framework v2.0 | Machine-readable JSON standard pushed by CISA and BSI for publishing automated security advisories and **VEX (Vulnerability Exploitability eXchange)** documents (`Template B.2`). |
| **CUI vs. FCI** | Controlled Unclassified Information vs. Federal Contract Information | **FCI** (`FAR 52.204-21`) is non-public contract information; **CUI** (`32 CFR Part 2002` / `NIST SP 800-171`) is sensitive unclassified government/defense technical data (such as defense part drawings, ITAR/EAR markings, or `MIL-STD-130` UID serial records printed on labels). |
| **CVD (`ISO/IEC 29147`)** | Coordinated Vulnerability Disclosure | International standard governing how Brady's **PSIRT** receives external vulnerability reports (`security@bradycorp.com` / `/.well-known/security.txt`) and coordinates remediation prior to public disclosure (`Template B.3`). |
| **CycloneDX v1.5 / v1.6** | OWASP CycloneDX Software Bill of Materials Standard | Lightweight, security-focused machine-readable **SBOM** and **VEX** specification (JSON/XML) recognized by CISA, DoD, and EU CRA for documenting software, firmware, and cryptographic asset (`cryptographic-asset`) hierarchies (`Template B.1`). |
| **DFARS `252.204-7012`** | Safeguarding Covered Defense Information and Cyber Incident Reporting | Core DoD contract clause requiring contractors whose corporate IT systems process CDI/CUI to implement **NIST SP 800-171** and report cyber incidents within 72 hours; paragraph `(m)` provides a statutory exemption for COTS items, and **Mode 1 Zero-Egress** ensures zero customer CUI ever touches Brady IT systems (`Q01`). |
| **DFARS `252.204-7019` & `7020`** | Notice of NIST SP 800-171 DoD Assessment Requirements | DoD contract clauses requiring contractors subject to `DFARS 252.204-7012` to maintain a current Basic, Medium, or High **NIST SP 800-171 DoD Assessment score** (ranging from $-203$ to $+110$) in the DoD **SPRS** database. |
| **DISA STIG** | Defense Information Systems Agency — Security Technical Implementation Guide | Mandatory DoD configuration hardening checklists (specifically the **DISA Network Printer STIG** and **DISA Wireless LAN STIG**) audited by plant ISSMs prior to granting an **ATO**. |
| **EST (`RFC 7030`) & SCEP** | Enrollment over Secure Transport & Simple Certificate Enrollment Protocol | Automated PKI protocols allowing the Brady Benchtop Printer to autonomously request, enroll, and renew its **802.1X EAP-TLS** and **HTTPS** X.509 certificates against an on-premise enterprise CA (`Microsoft AD CS`, `Cisco ISE`) without manual USB key handling (`Q14`, `CYB-CRY-04`). |
| **Exostar MAG / TPM / PIM** | Exostar Managed Access Gateway / Trading Partner Manager / Partner Information Manager | The cloud identity, supply chain, and compliance portal used by **Lockheed Martin, RTX, Northrop Grumman, Boeing, and BAE Systems** to onboard suppliers and collect **CCRA**, **NDAA Section 889**, and **TAA** certifications. |
| **ISSM / ISSO** | Information System Security Manager / Information System Security Officer | The accredited cybersecurity official at a defense manufacturing plant or DoD facility responsible for reviewing endpoint security questionnaires (`Section 1`), verifying **FIPS 140-3 CMVP** certificates (`Template C.3`), and approving wireless network admission. |
| **`MIL-STD-130` (IUID / UID)** | Department of Defense Standard Practice: Identification Marking of U.S. Military Property | DoD standard mandating permanent DataMatrix 2D Item Unique Identification (**IUID/UID**) barcode labels on military assets—a primary application for Brady Benchtop Printers in A&D facilities where label payloads often constitute **CUI** (`Q18`, `Q19`). |
| **Mode 1 vs. Mode 2** | Zero-Egress On-Premise Air-Gapped OT Mode vs. Connected Enterprise Mode | Brady's dual operational security profiles: **Mode 1 (A&D Default)** enforces a 100% air-gapped zero-egress firewall (`nftables` outbound drop, cloud connectors disabled) so zero data leaves the customer enclave; **Mode 2** enables authenticated TLS 1.3 outbound connections for Cloud OTA updates and **Project Nimbus** fleet management. |
| **NAC (`Cisco ISE` / `ClearPass`)** | Network Access Control | Enterprise security platforms (**Cisco Identity Services Engine**, **HPE Aruba ClearPass**, **Forescout**) that enforce **IEEE 802.1X EAP-TLS** mutual certificate authentication and hardware OUI MAC binding before placing the printer onto a production VLAN (`Q12`, `Q13`). |
| **NDAA Section 889 (`FAR 52.204-24/25/26`)** | National Defense Authorization Act FY2019 Section 889 (Part A & Part B) | Statutory prohibition barring US Government agencies and prime contractors from buying (**Part A**) or using in their supply chain (**Part B**) telecommunications/video equipment from **Huawei, ZTE, Hytera, Hikvision, or Dahua** (`Template C.1`). |
| **NDAA Section 5949** | National Defense Authorization Act FY2023 Section 5949 | Statutory prohibition restricting federal procurement of covered semiconductor products and services from Chinese foundries/memory makers **SMIC, CXMT, and YMTC** (effective Dec 2027); verified clear across Brady's Infineon/NXP/TSMC silicon lineage (`Template C.1`). |
| **NIST SP 800-88 Rev 1** | Guidelines for Media Sanitization (*Clear, Purge, Destroy*) | Authoritative NIST standard governing how data storage media must be sanitized before reuse, relocation, or disposal—implemented in Brady's **Onsite-Gated Simplified Printer Decommissioning (`CYB-DEC-01`, `Q31`)** via **Cryptographic Erase (CE)** of all keys, certs, and configs. |
| **NIST SP 800-171 Rev 2 / Rev 3** | Protecting Controlled Unclassified Information in Nonfederal Systems and Organizations | The 110-requirement federal standard governing CUI protection in defense contractor environments, including **Control `3.13.11`** (FIPS-validated cryptography), **`3.5.2`** (device authentication), **`3.8.3`** (media sanitization), and **`3.1.21`** (portable storage/USB restrictions). |
| **PPSM** | Ports, Protocols, and Services Management Matrix | Formal DoD/DISA table listing every TCP/UDP port, protocol, direction, default state, and security justification required for firewall rules and ISSM ATO packages (`Q07`). |
| **Protected Mode (`CYB-PRO-01`)** | Control-Plane vs. Data-Plane Isolation (`device.protected_mode` parity) | Security enforcement mode that rejects unauthenticated administrative configuration commands (`! U1 setvar`, `^KP` password changes, `^JUF` factory resets, and unsigned OS downloads) sent in-band over raw print ports (`9100`, `6101`), requiring authenticated TLS admin sessions (`Q32`). |
| **PSIRT (`ISO/IEC 30111`)** | Product Security Incident Response Team | Brady Corporation's dedicated engineering and security team (`security@bradycorp.com`) responsible for continuous CVE monitoring, VEX publication, signed patch releases, and mandatory **EU CRA Article 14** 24h/72h ENISA reporting (`Template B.3`). |
| **SBOM** | Software Bill of Materials | Formal, machine-readable nested inventory (`CycloneDX v1.5` / `SPDX v2.3`) of all open-source, commercial, and proprietary software/firmware components, hashes, and dependencies making up the Brady Benchtop Printer OS and Ezurio wireless stack (`Template B.1`). |
| **SIG Lite** | Standardized Information Gathering (Lite) Questionnaire | Industry-standard third-party vendor cyber risk questionnaire maintained by Shared Assessments and frequently used by Aerospace & Defense primes alongside Exostar CCRA (`Section 1`). |
| **SPDX v2.3 / v3.0** | Software Package Data Exchange (`ISO/IEC 5962:2021`) | Linux Foundation / ISO international standard format for machine-readable SBOMs, natively generated alongside CycloneDX by Brady's Yocto Linux build pipeline (`Template B.1`). |
| **SPRS** | Supplier Performance Risk System | The official US Department of Defense procurement database where defense suppliers post their **NIST SP 800-171 Assessment Scores** and SSP completion dates pursuant to **DFARS 252.204-7019/7020**. |
| **Substantial Transformation (`19 CFR § 177.22`)** | U.S. Customs & FAR 25.003 Country-of-Origin Doctrine | Legal test whereby imported subcomponents lose their individual country of origin when integrated via complex manufacturing, PCBA assembly, and system firmware provisioning into a new article of commerce with a distinct name, character, and use in the US or a **TAA Designated Country** (`Template C.2`). |
| **TAA (`FAR 52.225-5` / `52.225-6`)** | Trade Agreements Act of 1979 | US procurement statute requiring end products supplied on covered federal/defense contracts to be wholly manufactured or substantially transformed in the **United States** or a **WTO GPA / FTA Designated Country** (such as **Taiwan [`TW`]**, **Mexico [`MX`]**, or the **EU**, and excluding **China [`CN`]**) (`Template C.2`). |
| **VEX (`not_affected`)** | Vulnerability Exploitability eXchange | Machine-readable security attestation (`OASIS CSAF 2.0` / `CycloneDX VEX`) that accompanies an SBOM to formally document—using CISA's **5 standard justification codes**—why a CVE flagged by a version scanner in an upstream library is **not exploitable** in the deployed printer firmware (`Template B.2`). |

