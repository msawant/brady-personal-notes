# Track 2B, Track 3A, & Package A: Aerospace & Defense Network Admission, DISA STIG Alignment, & Industrial Printer Competitive Security Benchmark

**Document Type:** Technical Architecture Reference, Competitive Cybersecurity Benchmark, DISA STIG / CMMC 2.0 Hardening Specification, and Customer Network Admission Package (Package A)  
**Workstream Alignment:** Waves 2 & 3 — Track 2B (US A&D / DoD Network Admission & DISA STIG Audit), Track 3A (Industrial Printer Security Benchmark), & Package A (A&D Customer InfoSec & Network Admission Kit)  
**Target System:** Brady Benchtop Thermal Printers (i7500, i5300, i4311, S3700, Next-Gen Platforms) + Ezurio USB Wi-Fi Dongle (`Sterling-LWB5+ 450-00137`, `Summit 60`, `Sona NX611/IF573`)  
**Target Personas:** `IT Admins & Enterprise Operations`, `EHS & Compliance Officers`, `Supply Chain & Traceability Managers`  
**Last Updated:** 2026-12-09  

---

## Executive Summary

When an Aerospace & Defense (A&D) prime contractor (**Lockheed Martin, RTX, Northrop Grumman, Boeing, General Dynamics, BAE Systems**) or a Department of Defense (DoD) manufacturing/depot enclave evaluates an industrial thermal label printer for wireless deployment on a factory floor, the procurement decision is gated by the **Information System Security Manager (ISSM)** and the **Enterprise Network Access Control (NAC) Engineering Board**.

Across the Defense Industrial Base (DIB), **Zebra PrintSecure (Link-OS)** is treated as the de facto security benchmark. If a competing printer cannot demonstrate parity with Zebra PrintSecure's 802.1X EAP-TLS mutual authentication, automated SCEP/EST PKI certificate enrollment, FIPS 140-2/140-3 validated cryptography, granular port/protocol lockdown, and DISA STIG compliance, **it is summarily blocked from wireless network admission**.

However, our competitive teardown reveals that legacy industrial printers (including Zebra, Honeywell, and SATO) suffer from critical operational and architectural pain points in high-security defense facilities:
1. **Fixed Internal Radio Liability in Classified/SCIF-Adjacent Zones:** Traditional industrial printers use internal PCIe/SDIO Wi-Fi cards inside the printer chassis. Rolling a printer cart with an internal radio into a collateral classified area, Tempest/SCIF-adjacent manufacturing bay, or secure final-assembly hangar triggers severe compliance violations under **DoDI 8420.01** because security officers cannot visually verify that an internal RF transceiver is physically unpowered.
2. **All-or-Nothing USB Host Port Lockouts:** Competitors offer coarse USB host port lockouts (e.g., Zebra's `usb.host.lock_out`), which disable the entire USB port rather than enforcing cryptographic Vendor/Product ID (`VID/PID`) device whitelisting.
3. **Archaic Certificate & Configuration Workflows:** Zebra requires proprietary `.NRD` certificate file wrappers and Set-Get-Do (SGD) scripts that frequently break during firmware updates, while SATO and Honeywell require add-on MDM licenses (SOTI Connect / Operational Intelligence) for automated PKI lifecycle management.

By pairing Brady's Linux-based benchtop printer architecture with an external or semi-integrated **Ezurio Enterprise USB Wi-Fi Dongle** (running the **Ezurio Summit Supplicant** and **FIPS 140-3 Level 1 Software Cryptographic Module**), Brady achieves **100% feature parity with Zebra PrintSecure** while introducing a decisive A&D competitive moat: **Physical RF Removability ("Zero-Tool Air-Gap Conversion") combined with Cryptographic USB VID/PID Port Whitelisting and Zero-Egress Enforcement**.

---

## Section 1: Competitive Industrial Printer Cybersecurity Teardown Matrix (Track 3A)

### 1.1 Architectural Comparison of Industrial Printer Security Stacks

* **Zebra Technologies (`Link-OS` + `PrintSecure`):**
  * **Strengths:** Market benchmark for enterprise IT familiarity. Offers 30+ granular port/service toggles via Set-Get-Do (`SGD`) commands and JSON configuration payloads, `device.protected_mode` to lock out unauthenticated config changes, wired/wireless 802.1X (`EAP-TLS`, `PEAP`, `EAP-TTLS`, `EAP-FAST`), SCEP automation via *Printer Profile Manager Enterprise (PPME)*, FIPS 140-2/140-3 cryptographic module options, and a multi-pass flash decommissioning wipe.
  * **Weaknesses / A&D Friction Points:** Requires renaming standard X.509 PEM certificates into proprietary Zebra file extensions (`WIFI_CERT.NRD`, `WIFI_KEY.NRD`, `WIFI_CA.NRD`, `WIRED_CERT.NRD`); SCEP automation requires deploying Zebra's separate PPME server infrastructure rather than running a native standards-based SCEP/EST client directly on the printer; internal Wi-Fi cards cannot be physically removed by shop-floor operators without disassembling the chassis.
* **Honeywell (`PM45` / `PX940` + `Cyber Security / Operational Intelligence`):**
  * **Strengths:** Modern hardware options on the PM45/PX940 support IEEE 802.11a/b/g/n/ac/ax (Wi-Fi 6), WPA3-Personal/Enterprise, 802.1X (`EAP-TLS`, `PEAP`, `TTLS`, `LEAP`, `EAP-FAST`), HTTPS, SSH, SFTP, and SNMPv3.
  * **Weaknesses / A&D Friction Points:** Fragmented OS heritage (legacy Intermec Fingerprint/Direct Protocol vs. Datamax-O'Neil vs. Honeywell Smart Printing); enterprise certificate rotation and fleet hardening rely heavily on cloud-tethered *Honeywell Operational Intelligence*, which is rejected by air-gapped A&D enclaves requiring zero external cloud egress.
* **SATO (`CL4NX Plus` / `CL6NX Plus` + `SOTI Connect` / `SOS`):**
  * **Strengths:** Strong physical industrial build; supports wired and wireless 802.1X (`EAP-TLS`, `PEAP`, `EAP-TTLS`, `EAP-FAST`), HTTPS, SNMPv3, and Application Enabled Printing (AEP).
  * **Weaknesses / A&D Friction Points:** Standard WLAN kits (`802.11ac`) historically lagged on WPA3-Enterprise 192-bit (CNSA Suite B) and native FIPS 140-3 CMVP validation; automated certificate lifecycle management relies on third-party MDM integration (*SOTI Connect*) or cloud-based *SATO Online Services (SOS)*.
* **Brady Target Tier 2 Architecture (`Benchtop Linux OS` + `Ezurio USB Dongle` + `Summit FIPS Stack`):**
  * **Architectural Advantage:** Combines a hardened embedded Linux host OS (`nftables` firewall, OpenSSL 3.x / WolfCrypt FIPS 140-3 Level 1 module, native on-device SCEP/EST client, standard PEM/PKCS#12 REST API & Web UI) with Ezurio's defense-grade **Summit Supplicant (`sdcsupp`)** and pluggable USB hardware (`Sterling-LWB5+ 450-00137`, `Summit 60`, or `Sona NX611/IF573`).

---

### 1.2 38-Point Enterprise & A&D Cybersecurity Teardown Matrix

| # | Security Capability / Feature | Zebra (`Link-OS` / `PrintSecure`) | Honeywell (`PM45` / `PX940`) | SATO (`CL4NX Plus` Series) | Brady Target Tier 2 Architecture (Benchtop + Ezurio USB) | A&D / DoD Gatekeeper Impact & Differentiation |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **802.1X `EAP-TLS` (Mutual X.509 Certificate Auth)** | **Supported** (Requires proprietary `.NRD` cert files via SGD/PPME) | **Supported** (TLS 1.2/1.3 via Web UI / XML config) | **Supported** (Wired & Wireless 802.1X EAP-TLS) | **Supported Native** (Standard PEM / PKCS#12 / DER via Web UI, REST API, BWS, or SCEP/EST) | **Mandatory Cat I Gatekeeper:** Only EAP-TLS is permitted on DoD/Lockheed CUI wireless networks. Brady eliminates Zebra's `.NRD` file conversion friction. |
| **2** | **802.1X `PEAP` (`MSCHAPv2` / `EAP-GTC`)** | **Supported** (`wlan.8021x.peap`) | **Supported** | **Supported** | **Supported Native** (`sdcsupp` / `wpa_supplicant`) | Required for commercial Tier 1/Tier 2 enterprise IT networks using Active Directory credentials. |
| **3** | **802.1X `EAP-TTLS` (Tunneled TLS)** | **Supported** | **Supported** | **Supported** | **Supported Native** (PAP, CHAP, MSCHAPv2, EAP inner methods) | Used in heterogeneous enterprise RADIUS deployments (FreeRADIUS / ClearPass). |
| **4** | **802.1X `EAP-FAST` (Cisco Flexible Auth)** | **Supported** (PAC provisioning supported) | **Supported** | **Supported** | **Supported Native** (via Ezurio Summit Supplicant) | Legacy Cisco ISE compatibility for factories migrating from EAP-FAST to EAP-TLS. |
| **5** | **Wired Ethernet IEEE 802.1X Authentication** | **Supported** (`WIRED_CERT.NRD` on Ethernet port) | **Supported** | **Supported** | **Supported Native** (Shared PKI cert store across `eth0` and `wlan0`) | Ensures identical NAC admission posture whether printer is plugged into a wall jack or running on Wi-Fi. |
| **6** | **WPA3-Personal (SAE) & WPA3-Enterprise (128-bit)** | **Supported** (Wi-Fi 6 / 802.11ac Wave 2 modules, Link-OS 6.x+) | **Supported** (PM45 Wi-Fi 6 WLAN option) | **Partial / Model-Dependent** (Primarily WPA2-Enterprise on standard 802.11ac kit) | **Supported Native** (Ezurio `Sterling-LWB5+`, `Summit 60`, `Sona NX611/IF573`) | Mandatory baseline for modern enterprise WLAN controllers (Cisco Catalyst 9800 / Aruba Mobility Conductor). |
| **7** | **WPA3-Enterprise 192-Bit Mode (NSA CNSA / Suite B)** | **Limited** (Select government-configured SKUs only) | **Limited** (Custom government firmware inquiry) | **Not Supported** | **Supported Native (Tier 2)** (`ECDSA-384`, `ECDHE-384`, `AES-256-GCMP`, `BIP-GMAC-256`) | **High-Assurance DoD Differentiator:** Directly satisfies DISA WLAN STIG & DoDI 8420.01 CNSA 192-bit requirements. |
| **8** | **IEEE 802.11w Protected Management Frames (PMF)** | **Supported** (Capable / Required modes) | **Supported** (With WPA3 module) | **Partial** (WPA2 optional PMF) | **Supported & Enforced (`ieee80211w=2` in A&D Mode)** | Prevents deauthentication/disassociation DoS and Evil Twin AP attacks on the factory floor (`EN 18031-1 [RLM-1]`). |
| **9** | **FIPS 140-2 / FIPS 140-3 Validated Cryptographic Module** | **Supported** (Downloadable FIPS firmware activation / Link-OS CMVP module) | **Partial** (Select FIPS 140-2 modules on government SKUs) | **Limited** (FIPS 140-2 via wireless module vendor only) | **Supported Native (FIPS 140-3 Level 1)** (Host Linux OpenSSL 3.x / WolfCrypt + Ezurio Summit FIPS boundary) | **Mandatory for CMMC Level 2 (`3.13.11`):** Must cite an active NIST CMVP FIPS 140-3 certificate with hardware radio crypto bypassed to the validated host boundary. |
| **10** | **On-Device SCEP / EST Automated Certificate Lifecycle** | **Requires External Server** (Needs Zebra *PPME* server middleware to broker SCEP) | **Requires MDM** (Via *Operational Intelligence* or SOTI) | **Requires MDM** (Via *SOTI Connect*) | **Supported Native On-Device** (Built-in RFC 8894 SCEP & RFC 7030 EST daemon on printer OS) | **Major IT Admin Win:** Enrolls and auto-renews certs directly against Microsoft AD CS (NDES) or Cisco ISE without buying proprietary printer middleware! |
| **11** | **Hardware-Backed Private Key Storage (TPM / Secure Element)** | **Supported** (Secure flash partition; non-exportable `.NRD` keys) | **Supported** (Internal flash permissions) | **Supported** (Protected flash store) | **Supported Native** (Hardware Root of Trust / TPM 2.0 / OTP-encrypted key vault; non-exportable) | Satisfies `EN 18031-1 [SSM-1]/[CCK-1]` and DISA Printer STIG private key protection rules. |
| **12** | **Raw TCP Port 9100 Lockdown & Custom Port Rebinding** | **Supported** (`ip.port`, disabled `"0"` or rebound via PrintSecure) | **Supported** (Port toggle in Web UI) | **Supported** (Port toggle in Web UI) | **Supported Native** (Disabled `"0"` by default in A&D Mode; toggleable per interface `eth0` vs `wlan0`) | Eliminates unauthenticated cleartext raw socket injection on wireless subnets. |
| **13** | **Raw Print over TLS (Encrypted ZPL/BPL Port 9143)** | **Supported** (`ip.tls.port` `9143` raw socket encryption) | **Supported** | **Supported** | **Supported Native** (TLS 1.2/1.3 wrapper on TCP `9143` over raw BPL/ZPL socket from BWS Desktop) | Encrypts legacy raw print streams without requiring ERP/MES rewrite. |
| **14** | **IPPS (Secure Internet Printing Protocol - TCP 631)** | **Supported** (Link-OS v6+ IPP over HTTPS) | **Supported** | **Supported** | **Supported Native** (IPP 2.0 over TLS 1.2/1.3 on TCP 631 with mutual or server auth) | Standard encrypted print transport for modern enterprise print servers and CUI label jobs. |
| **15** | **HTTPS Web UI & REST API (TLS 1.2 / TLS 1.3 Only)** | **Supported** (`ip.https.enable`, weak ciphers purged in Link-OS 6.8+) | **Supported** (TLS 1.2/1.3) | **Supported** (TLS 1.2/1.3) | **Supported Native** (TLS 1.3 primary, TLS 1.2 AEAD-only fallback; custom X.509 server cert upload) | Satisfies DISA STIG `V-6783` (HTTPS-only web management) and `EN 18031-1 [CRY-1]`. |
| **16** | **Legacy Cleartext Protocol Purge (Telnet 23, FTP 21, HTTP 80, TFTP 69)** | **Supported** (`ip.telnet.enable` removed in Link-OS 6+; `ip.ftp.enable` `"off"`, `ip.http.enable` `"off"`) | **Supported** (Disabled in hardened profile) | **Supported** (Configurable via Web UI) | **Permanently Removed / Disabled by Default Out-of-Box** (`[GEC-1]` compliant factory state) | Passes Nessus/ACAS vulnerability scans out of the box with zero open cleartext ports. |
| **17** | **Legacy Print & Discovery Lockdown (LPD 515, mDNS 5353, LLMNR, WSD)** | **Supported** (`ip.lpd.enable` `"off"`, `ip.discovery.enable` `"off"`) | **Supported** | **Supported** | **Supported Native** (All multicast/broadcast discovery protocols disabled in A&D Mode) | Prevents lateral reconnaissance and responder spoofing on defense VLANs (`V-97711`). |
| **18** | **SNMPv1/v2c Lockout & SNMPv3 (`AuthPriv` SHA-2/AES) Enforcement** | **Supported** (`ip.snmp.enable`, SNMPv3 `authPriv` support) | **Supported** (SNMPv3 SHA-256/AES) | **Supported** (SNMPv3) | **Supported Native** (SNMPv1/v2c disabled by default; SNMPv3 `usmHMACSHA256AuthProtocol` + `usmAesCfb256Protocol`) | Directly satisfies DISA STIG **CAT I `V-6781`** and **CAT II `V-6783`**. |
| **19** | **Bluetooth / BLE & NFC Physical/Logical Radio Kill Switch** | **Supported** (`bluetooth.enable` `"off"`) | **Supported** | **Supported** | **Supported Native** (BT/BLE disabled in firmware in A&D Mode; physically absent when USB dongle unplugged) | Eliminates unauthorized short-range wireless vectors in defense facilities. |
| **20** | **Centralized Audit Logging via RFC 5424 Syslog over TLS (TCP 6514)** | **Partial** (`device.syslog.enable` supports UDP/TCP RFC 3164/5424; TLS syslog limited on older Link-OS) | **Partial** (Local logs + Operational Intelligence cloud export) | **Partial** (Local syslog export) | **Supported Native** (**RFC 5424 Syslog over TLS 1.2/1.3** on TCP 6514 with mutual cert auth to Splunk/QRadar/Sentinel) | **Critical CMMC 2.0 (`3.3.1`–`3.3.9`) & DISA STIG (`V-6797`) Differentiator:** Encrypts audit logs in transit across factory subnets. |
| **21** | **Volatile RAM Print Buffer Zeroization (CUI Sanitization)** | **Partial** (RAM clears on reboot; requires explicit command or power cycle) | **Partial** (RAM clears on reboot) | **Partial** (RAM clears on reboot) | **Supported Native (Per-Job Cryptographic Zeroization)** (`explicit_bzero` overwrites label bitmap RAM buffer immediately after every print job) | Guarantees `MIL-STD-130` UID / defense part numbers cannot be extracted from memory after printing (**DISA STIG `V-6801`**). |
| **22** | **Non-Volatile Flash Decommissioning Sanitization Wipe** | **Supported** (PrintSecure Decommissioning Mode multi-pass wipe via USB) | **Supported** (Factory reset / flash wipe) | **Supported** (Clear user memory) | **Supported Native** (NIST SP 800-88 Rev 1 "Purge" cryptographic erase + multi-pass flash wipe for retirement) | Enables compliant printer transfer or retirement out of classified/CUI enclaves (**NIST 800-171 `3.8.3`**). |
| **23** | **Role-Based Access Control (RBAC) & Protected Admin Mode** | **Supported** (`device.protected_mode` locks config behind admin password) | **Supported** (Admin vs. User menu PINs) | **Supported** (Multi-level password lock) | **Supported Native** (Granular RBAC: `Operator`, `Maintenance`, `Security/IT Admin` + LDAP/RADIUS/TACACS+ auth) | Satisfies Least Privilege (**NIST 800-171 `3.1.5`**, **DISA STIG `V-6806`**) so operators can calibrate media without seeing network/cert settings. |
| **24** | **Customizable DoD / Enterprise Legal Consent Login Banner** | **Limited** (Static web header; no mandatory pre-auth click-through banner on all interfaces) | **Limited** | **Limited** | **Supported Native** (Configurable pre-authentication DoD Warning Banner on Web UI, SSH/CLI, and Touchscreen Admin login) | Directly satisfies **DISA STIG DoD Standard Mandatory Notice and Consent Banner** requirement (`NIST 800-171 3.1.9`). |
| **25** | **Zero Universal Default Passwords (UK PSTI / EN 18031-1)** | **Supported** (Recent Link-OS enforces setup wizard / unique password) | **Supported** | **Supported** | **Supported Native** (Per-device cryptographic factory password on serial label + mandatory first-boot password change) | Satisfies **DISA STIG CAT I `V-6781`**, UK PSTI, and EU RED `EN 18031-1 [ACM-1]/[AUM-1]`. |
| **26** | **Cryptographically Signed Firmware & Monotonic Anti-Rollback** | **Supported** (Signed Link-OS images + `device.allow_firmware_downloads`) | **Supported** | **Supported** | **Supported Native** (RSA-4096 / ECDSA-P384 signed unified bundle covering Printer OS + Ezurio Wi-Fi firmware + eFUSE anti-rollback) | Satisfies EU RED `EN 18031-1 [SUM-1]/[SUM-2]` and prevents downgrade attacks to vulnerable radio/OS versions. |
| **27** | **Zero-Egress / Air-Gapped OT Mode (Kernel Firewall Lockdown)** | **Partial** (Must manually disable `weblink`, discovery, and cloud connectors separately) | **Partial** (Must disable cloud agent) | **Partial** (Must disable SOS cloud agent) | **Supported Native (Single-Toggle "Mode 1: Zero-Egress A&D Mode")** (Enforces kernel `nftables` drop on all non-local-subnet egress & DNS) | Provides provable, single-switch mathematical assurance to Lockheed/DoD ISSMs that the printer will never "call home" to the internet. |
| **28** | **Deterministic Static MAC & Anti-Randomization for NAC Profiling** | **Supported** (Static IEEE OUI MAC) | **Supported** | **Supported** | **Supported Native** (MAC randomization permanently disabled in Enterprise/A&D modes; exposes deterministic Ezurio IEEE OUI + DHCP Option 60 VCI) | Prevents Cisco ISE / Aruba ClearPass from quarantining the printer due to MAC spoofing/randomization alerts. |
| **29** | **Physical RF Transceiver Removability ("Zero-Tool Air-Gap Conversion")** | **Not Supported** (Internal Wi-Fi card soldered or screwed inside chassis) | **Not Supported** (Internal WLAN board inside chassis) | **Not Supported** (Internal WLAN kit inside chassis) | **UNIQUE BRADY ADVANTAGE** (External/pluggable Ezurio USB Wi-Fi Dongle; unplugging physically removes all RF hardware in $< 2\text{ seconds}$ with clean OS teardown) | **Game-Changing SCIF / Classified Bay Differentiator:** Allows shop-floor compliance officers to physically pull and lock up the USB Wi-Fi dongle before rolling a printer cart into a classified assembly zone! |
| **30** | **Cryptographic USB Host Port `VID/PID` Whitelisting (Anti-Thumb-Drive / Anti-BADUSB)** | **Coarse Lockout Only** (`usb.host.lock_out` `"on"` kills the entire USB port) | **Coarse Lockout Only** | **Coarse Lockout Only** | **UNIQUE BRADY ADVANTAGE** (Linux `udev` + kernel USB authorization allows *only* the approved Ezurio Wi-Fi Dongle `VID/PID` + driver handshake while blocking all USB mass storage `usb-storage` and rogue HID keyboards) | Solves the "USB Dongle Dilemma": permits the external Ezurio USB Wi-Fi adapter to function while strictly blocking rogue USB flash drives and Rubber Ducky HID attacks (**NIST 800-171 `3.1.21`**, **DISA STIG `V-97711`**). |
| **31** | **Built-In Security Assessment & Risk Scoring Wizard (`Identify`)** | **Supported** (Free *Security Assessment Wizard* in Zebra Setup Utilities & PPME queries live `! U1 getvar` settings, flags High/Med/Low risks, and builds remediation script) | **Partial** (Requires cloud-hosted *Operational Intelligence* dashboard) | **Limited** (Manual check or SOTI Connect rules) | **Supported Native (On-Printer Web UI + BWS Desktop Offline Wizard)** (Executes live read-only posture audit on TCP `9243`/`443`, scores against **DISA STIG**, **CMMC 2.0**, & **EU RED `EN 18031-1`**, and exports signed one-click JSON remediation profile) | **Direct NIST CSF `Identify` Parity + A&D Upgrade:** Unlike Zebra's generic commercial scoring, Brady's wizard natively grades against **DISA Printer/WLAN STIGs** and **Lockheed Martin Mode 1** baselines completely offline. |
| **32** | **Control-Plane `Protected Mode` & `OS Download Control` (`setvar` vs. `getvar` separation)** | **Supported** (`device.protected_mode "on"` blocks unauthenticated `! U1 setvar` & `^KP`/`^JUF` ZPL config changes while permitting read-only `getvar`; `device.allow_firmware_downloads` gates OS updates) | **Partial** (Admin password lock on web/menu; command stream parser filtering varies) | **Partial** (Command stream lock configurable) | **Supported Native (Strict Data-Plane / Control-Plane Isolation)** (Print ports `631`/`9143`/`9100` physically and logically reject all administrative state modifications, password changes, factory resets, and firmware flashes; read-only posture queries separated from authenticated TLS control plane) | **Eliminates In-Band Print-Stream Hijacking:** Prevents a compromised shop-floor PC or malicious label file with print access from injecting configuration changes or resetting network security settings (`EN 18031-1 [ACM-1]`, **DISA STIG `V-6806`**). |
| **33** | **Programmatic TLS JSON Configuration & Audit Port (`TCP 9243` vs. Cleartext `9200`)** | **Supported** (`ip.tls.port_json_config` `9243` for encrypted JSON SGD config/audit; `ip.port_json_config` `9200` set to `"0"` to close cleartext JSON listener) | **Partial** (HTTPS REST/XML API on TCP 443) | **Partial** (HTTPS REST API on TCP 443) | **Supported Native (`TCP 9243` Mutual-TLS JSON Config & Audit Port + `TCP 443` REST API)** (Provides drop-in encrypted JSON configuration & read-only `getvar`-equivalent posture auditing on `TCP 9243`, with cleartext `TCP 9200` permanently removed/zeroed `"0"`) | **Seamless Zebra Fleet Migration for A&D IT:** Allows defense IT automation scripts migrating from Zebra Link-OS to query and harden Brady printers over `TCP 9243` JSON-TLS using standard bearer/mTLS authentication. |
| **34** | **Secondary Raw Print Port Zeroing (`TCP 6101` Alternate & `TCP 9300` Single-Conn Lockdown)** | **Supported** (Requires explicitly setting `ip.port` `"0"`, `ip.port_alternate` `6101` $\rightarrow$ `"0"`, `ip.port_single_conn` `9300` $\rightarrow$ `"0"`, and `capture.channel1.port` `""`) | **Supported** (Single raw port toggle) | **Supported** (Raw port toggle) | **Supported Native (Zero Secondary Raw Listeners by Default in Mode 1)** (All legacy/alternate raw sockets `9100`, `6101`, `9300`, and raw channel capture ports are bound to `"0"` [closed] in Mode 1; only `TCP 631` IPPS and `TCP 9143` Raw-TLS remain open) | **Prevents Hidden Backdoor Port Findings on ACAS/Nessus Scans:** Many admins disable Port `9100` on competitor printers while forgetting `6101` or `9300`, failing DISA STIG `V-97711` port audits. |
| **35** | **On-Printer Ingress Source-IP/CIDR Firewall Allowlist (`ip.firewall.whitelist_in`)** | **Supported** (`ip.firewall.whitelist_in` restricts inbound printer connections to specified host IPs/ranges) | **Supported** (IP filtering table in Web UI) | **Supported** (IPv4/IPv6 address filter) | **Supported Native (Kernel `nftables` Source-IP/CIDR Ingress & Per-Port Allowlist)** (`firewall.ingress_allowlist` restricts `TCP 631`/`9143` strictly to authorized BWS/MES print server IPs and `TCP 443`/`9243` strictly to authorized IT Admin jump hosts) | **Microsegmentation on the Endpoint (`NIST 800-171 3.13.6`):** Even if a rogue device bypasses switch ACLs on the local VLAN, the printer's own kernel firewall drops packets from unauthorized source IPs. |
| **36** | **USB Auto-Mirroring (`usb.mirror`) & On-Printer Scripting (`zbi` / `device.xml`) Lockdown** | **Requires Manual Hardening** (`usb.mirror.enable` `"off"`, `zbi.enable` `"off"`, `device.xml.enable` `"off"` must be explicitly scripted to prevent USB auto-provisioning and on-printer BASIC code execution) | **Requires Manual Hardening** (Disable USB auto-load & Fingerprint/Smart Printing runtime) | **Requires Manual Hardening** (Disable USB auto-clone & AEP Lua scripting engine) | **Supported Native (Permanently Disabled in Mode 1 A&D Baseline)** (No unauthenticated USB auto-execution/mirroring daemon; no arbitrary on-printer BASIC/Lua code interpreter; XML/JSON parsers run in memory-safe sandboxed processes with schema validation) | **Neutralizes Stuxnet-Style USB & Living-off-the-Land Printer Malware:** Eliminates two of the highest-risk industrial printer attack vectors (auto-executing USB thumb drives and persistent on-printer script interpreters). |
| **37** | **Granular Cloud Connector Kill-Switch (`weblink.cloud_connect` / `zebra_connector` parity)** | **Supported** (`weblink.enable` `"off"`, `weblink.cloud_connect.enable` `"off"`, `weblink.zebra_connector.enable` `"off"`) | **Supported** (Operational Intelligence agent toggle) | **Supported** (SATO Online Services SOS toggle) | **Supported Native (Deterministic Mode 1 Kill-Switch + Kernel Egress Drop)** (`cloud.nimbus_connect.enable = false` & `cloud.weblink.enable = false` automatically locked `OFF` in Mode 1, backed by kernel `nftables` `OUTPUT` drop on all non-local routes) | **Dual-Layer Air-Gap Assurance:** Combines application-layer cloud connector daemon termination with a kernel-level network egress block so no firmware bug can ever initiate an outbound WebSocket tunnel in Mode 1. |
| **38** | **Onsite-Gated Simplified Printer Decommissioning (`NIST SP 800-88` Cryptographic Erase)** | **Supported** (*PrintSecure Simplified Decommissioning* wipes user settings, certs, and files; **restricted to physical onsite USB port** to prevent accidental/malicious remote bricking) | **Partial** (Remote/local factory reset; lacks onsite USB physical gate) | **Partial** (Menu factory reset) | **Supported Native (Onsite-Gated `NIST SP 800-88 Rev 1 Purge` Workflow)** (Destroys TPM/OTP Key Encryption Keys, wipes all 802.1X private keys, CA certs, Wi-Fi profiles, templates, and logs, and prints/exports a **Signed Sanitization Certificate**; requires **physical onsite confirmation** via USB maintenance token or two-factor Touchscreen Admin PIN) | **NIST CSF `Respond` & DISA STIG `V-6805` Excellence:** Prevents remote Denial-of-Service (DoS) mass-wiping over the network while giving A&D compliance officers a verifiable `NIST SP 800-88` audit record when relocating or retiring printers. |

---

### 1.3 Forensic Teardown: Zebra SGD (`! U1 setvar` / `getvar`) Provisioning Script vs. Brady Hardened JSON-over-TLS (`TCP 9243`) Architecture

#### A. How Zebra's Raw ZPL & SGD (`! U1 setvar` / `getvar`) Hardening Script Works Under the Hood
A forensic inspection of an enterprise **Zebra Setup Utilities / PrintSecure Security Assessment & Hardening Script** reveals a three-stage operational lifecycle executed over raw printer sockets:

1. **Stage 1 — Full Lockdown & Factory Network Reset (`! U1 setvar` + ZPL `^JUF` / `^KP`):**
   - The script first disables all wireless/wired radios (`bluetooth.enable "off"`, `wlan.enable "off"`), disables every legacy and cloud protocol (`ip.http.enable "off"`, `ip.https.enable "off"`, `ip.ftp.enable "off"`, `ip.lpd.enable "off"`, `ip.udp.enable "off"`, `ip.smtp.enable "off"`, `ip.snmp.enable "off"`, `ip.pop3.enable "off"`, `ip.ntp.enable "off"`, `weblink.enable "off"`, `weblink.cloud_connect.enable "off"`, `weblink.zebra_connector.enable "off"`), locks out the USB host port (`usb.host.lock_out "on"`), disables USB auto-mirroring (`usb.mirror.enable "off"`), disables on-printer scripting (`zbi.enable "off"`, `device.xml.enable "off"`), zeroes all raw/JSON ports (`ip.port "0"`, `ip.port_alternate "0"`, `ip.port_json_config "0"`, `ip.port_single_conn "0"`, `ip.tls.port "0"`, `ip.tls.port_json_config "0"`), clears the host firewall allowlist (`ip.firewall.whitelist_in ""`), and enables Protected Mode (`device.protected_mode "on"`) with an LCD password (`^XA ^KP9945 ^JUS ^XZ`) followed by a network factory reset (`^XA ^JUF ^XZ`) and device reset (`! U1 setvar "device.reset" ""`).
2. **Stage 2 — Live Security Posture Audit (`! U1 getvar` Polling):**
   - The **Security Assessment Wizard** sends 35+ sequential `! U1 getvar "<parameter>"` queries across the command channel to inspect the live state of every port, protocol, radio, 802.1X setting (`wlan.8021x.enable`), firmware download lock (`device.allow_firmware_downloads`), and syslog forwarder (`device.syslog.enable`), calculating a risk score ("Spot risks in settings").
3. **Stage 3 — Selective Hardened Profile Re-Enablement:**
   - Finally, the script selectively turns on only the customer's authorized encrypted channels (e.g., `ip.tls.port "9143"`, `ip.tls.port_json_config "9243"`, `ip.https.enable "on"`, `wlan.enable "on"`, `wlan.8021x.enable "on"`, `ip.ntp.enable "on"`, `device.syslog.enable "on"`, and `ip.firewall.whitelist_in "<MES_SUBNET>"`).

#### B. Architectural Vulnerabilities in Legacy In-Band Command Scripting & How Brady Solves Them
While Zebra's SGD architecture is comprehensive, relying on raw in-band command streams (`! U1 setvar` and ZPL `^KP`/`^JUF`) introduces three major operational risks for Aerospace & Defense IT administrators:
1. **In-Band Print Stream Command Injection Risk:** By default (prior to enabling `device.protected_mode "on"`), configuration commands (`! U1 setvar`) and destructive ZPL control instructions (`^JUF` network reset, `^KP` PIN change) are parsed on the same unauthenticated raw ports (`9100`, `6101`, `9300`) used for printing labels. If `Protected Mode` is ever toggled off during maintenance, any user or malware with print queue access can silently reconfigure the printer's firewall or exfiltrate settings.
   - **Brady Architectural Superiority:** Brady enforces **strict permanent separation between the Print Data Plane (`TCP 631` IPPS / `TCP 9143` Raw-TLS) and the Security Control Plane (`TCP 443` HTTPS REST / `TCP 9243` JSON-TLS)**. The Brady print parser (`bpld`/`zpld`) **never** executes network, firewall, PKI, or password modification commands from a print stream under any circumstance.
2. **Cleartext Password Exposure in Legacy ZPL Scripts (`^KP9945`):** Passing the front-panel admin PIN in plaintext (`^KP9945`) inside an unencrypted ZPL script violates **DISA STIG `V-6781`/`V-6783`** and **EU RED `EN 18031-1 [AUM-1]/[CRY-1]`**.
   - **Brady Architectural Superiority:** All administrative mutations on `TCP 9243` (JSON-TLS) and `TCP 443` (HTTPS REST) require **TLS 1.3 / 1.2 AEAD encryption** plus **Mutual TLS (mTLS) client certificate authentication** or **RBAC Bearer Token authentication**, and passwords/PINs are stored strictly as salted **Argon2id / PBKDF2-HMAC-SHA512** hashes.
3. **Stateful Multi-Reboot Script Fragility vs. Atomic Declarative Transactions:** Sending 40 individual `! U1 setvar` lines followed by `^JUF` and `device.reset` over a raw socket can leave a printer in a half-configured "bricked" state if the wireless connection drops mid-script.
   - **Brady Architectural Superiority:** Brady's `TCP 9243` JSON-TLS API processes the entire hardening profile as a **single cryptographically signed, schema-validated atomic transaction** with automatic rollback if network connectivity fails during commit.

#### C. Complete Crosswalk: Zebra SGD (`! U1 setvar`/`getvar`) $\leftrightarrow$ Brady Security Configuration Schema (`TCP 9243` / `TCP 443`)

| Zebra SGD / ZPL Command in Script | Purpose & Attack Surface Controlled | Brady JSON-TLS (`TCP 9243`) / REST Schema Equivalent | Brady Mode 1 (A&D Zero-Egress) Hardened Value |
| :--- | :--- | :--- | :--- |
| `^XA ^KP9945 ^JUS ^XZ` | Sets front-panel UI password (`^KP`) and saves to NVRAM (`^JUS`). | `security.rbac.localTouchscreenAdminPinHash` *(Argon2id hash; never plaintext in print stream)* | **Mandatory Unique Password / Admin PIN** (`[ACM-1]`) |
| `^XA ^JUF ^XZ` & `device.reset` | Resets network configuration (`^JUF`) and reboots printer. | `POST /api/v1/system/network-reset` *(Requires `Security/IT Admin` auth)* | **Blocked on Print Ports; Admin-Gated Only** |
| `device.protected_mode` (`"on"` / `"off"`) | Blocks unauthenticated `setvar` changes while allowing read-only `getvar`. | `security.controlPlane.protectedMode` | **`true` (Permanently Enforced in Mode 1)** |
| `device.allow_firmware_downloads` | Controls whether OS/firmware updates are accepted (`"on"` / `"off"` / `"admin"`). | `security.firmware.osDownloadControl` | **`"SIGNED_ADMIN_AUTHENTICATED_ONLY"`** (`[SUM-1]`/`[SUM-2]`) |
| `bluetooth.enable` | Enables/disables Bluetooth / BLE radio transceiver. | `interfaces.bluetooth.enabled` | **`false` (Disabled in Firmware; Absent when USB Unplugged)** |
| `wlan.enable` & `wlan.8021x.enable` | Enables Wi-Fi radio and IEEE 802.1X port-based authentication. | `interfaces.wlan0.enabled` & `interfaces.wlan0.eap8021x.enabled` | **`true` (`EAP-TLS` + `WPA3-192Bit` / `PMF=Required`)** |
| `internal_wired.enable` | Enables/disables RJ45 wired Ethernet interface (`eth0`). | `interfaces.eth0.enabled` & `interfaces.eth0.eap8021x.enabled` | **Configurable (`true` with Wired 802.1X or `false` if Wi-Fi only)** |
| `usb.host.lock_out` | Coarse lockout of physical USB Type-A host port (`"on"` / `"off"`). | `security.usbHost.policyMode` & `security.usbHost.allowedVidPid` | **`"WHITELIST_EZURIO_WIFI_ONLY"`** *(Allows Wi-Fi Dongle; blocks USB storage/HID)* |
| `usb.mirror.enable` | Auto-fetches firmware/config/files from inserted USB thumb drives. | `security.usbHost.autoMirroringEnabled` | **`false` (Permanently Disabled in Mode 1)** |
| `zbi.enable` & `capture.channel1.port` | Enables Zebra Basic Interpreter (`zbi`) & raw port capture binding. | `security.execution.onPrinterScriptingEnabled` & `rawCapturePort` | **`false` & `0` (Removed from Production RootFS)** |
| `device.xml.enable` | Enables Oracle/SAP XML data stream parsing on raw ports. | `printServices.xmlParserEnabled` | **`false` (Disabled by Default in Mode 1)** |
| `ip.port` (`9100`) & `ip.port_alternate` (`6101`) | Primary (`9100`) and Alternate (`6101`) cleartext raw print ports. | `printServices.rawPortPrimary` & `printServices.rawPortAlternate` | **`0` & `0` (Closed / Disabled in Mode 1)** |
| `ip.port_single_conn` (`9300`) | Single-connection cleartext raw print listener (`TCP 9300`). | `printServices.rawPortSingleConn` | **`0` (Closed / Disabled in Mode 1)** |
| `ip.tls.port` (`9143`) | Encrypted Raw Print over TLS socket (`TCP 9143`). | `printServices.rawTlsPort` | **`9143` (Enabled with FIPS 140-3 TLS 1.3 / 1.2 AEAD)** |
| `ip.port_json_config` (`9200`) | Cleartext JSON SGD configuration port (`TCP 9200`). | `managementServices.jsonCleartextPort` | **`0` (Permanently Disabled / Closed)** |
| `ip.tls.port_json_config` (`9243`) | Encrypted JSON-over-TLS configuration & posture audit port (`TCP 9243`). | `managementServices.jsonTlsPort` | **`9243` (Enabled — Mutual TLS / RBAC Token Required for `set`)** |
| `ip.http.enable` & `ip.https.enable` | Cleartext HTTP (`TCP 80`) vs. Encrypted HTTPS (`TCP 443`) Web UI. | `managementServices.httpEnabled` & `managementServices.httpsEnabled` | **`http: false` (`0`), `https: true` (`443` with DoD Banner)** |
| `ip.ftp.enable`, `ip.lpd.enable`, `ip.udp.enable`, `ip.smtp.enable`, `ip.pop3.enable` | Legacy cleartext file transfer, line printer, UDP print, and mail daemons. | `legacyServices.{ftp, lpd, udpPrint, smtp, pop3}` | **All `false` (Daemons Excluded from Production Image)** |
| `ip.snmp.enable` | SNMP agent toggle (must restrict to SNMPv3 `authPriv` for STIG `V-6781`). | `managementServices.snmp.{v1v2cEnabled, v3AuthPrivEnabled}` | **`v1v2c: false`, `v3AuthPriv: true` (`SHA-256` + `AES-256`)** |
| `ip.ntp.enable` | Network Time Protocol client synchronization (`UDP 123`). | `systemServices.ntp.enabled` | **`true` (Restricted to Local Stratum NTP IP)** |
| `device.syslog.enable` | Remote Syslog audit event forwarding. | `security.auditLogging.syslogTlsEnabled` (`TCP 6514`) | **`true` (RFC 5424 over TLS 1.3/1.2 to Enterprise SIEM)** |
| `ip.firewall.whitelist_in` | Host firewall inbound source IP/subnet allowlist. | `security.firewall.ingressAllowlistCidrs` | **`["10.42.100.0/24", "10.42.200.0/24"]` (Kernel `nftables` Enforced)** |
| `weblink.enable`, `weblink.cloud_connect.enable`, `weblink.zebra_connector.enable` | Outbound persistent WebSocket tunnels to cloud management portals. | `cloudServices.{weblinkEnabled, nimbusCloudConnectEnabled}` | **All `false` + Kernel `nftables` Non-Local Egress Drop** |

#### D. Reference Payload: Brady Hardened JSON-over-TLS (`TCP 9243`) Provisioning & Posture Audit API
To give A&D IT administrators a modern, human-readable, and cryptographically authenticated replacement for legacy `! U1 setvar`/`getvar` scripts, Brady benchtop printers expose a dedicated **JSON-over-TLS Configuration & Posture Audit API on `TCP 9243`** (as well as `HTTPS POST /api/v1/security/posture` on `TCP 443`).

- **Read-Only Posture Query (`getvar` / Security Assessment Wizard Equivalent):** Any authorized scanner or the **Brady Security Assessment Wizard** can send `"action": "GET_SECURITY_POSTURE"` over `TCP 9243` TLS to retrieve all 38 security controls and a live **DISA STIG / EN 18031-1 Compliance Score** without mutating device state.
- **Authenticated Atomic Hardening (`setvar` Equivalent):** Mutating any setting via `"action": "APPLY_HARDENING_PROFILE"` requires a valid `Security/IT Admin` mTLS client certificate or signed JWT bearer token.

```json
{
  "bradySecurityApiVersion": "2.1",
  "transport": "TLS_1_3_PORT_9243",
  "action": "APPLY_AND_AUDIT_HARDENING_PROFILE",
  "authentication": {
    "method": "MUTUAL_TLS_OR_ADMIN_BEARER",
    "role": "SECURITY_IT_ADMIN",
    "auditCorrelationId": "LMCO-STIG-AUDIT-2026-12-09-001"
  },
  "securityProfile": "MODE_1_AD_ZERO_EGRESS_STIG",
  "controlPlaneProtection": {
    "protectedMode": true,
    "rejectInBandPrintStreamConfigCommands": true,
    "osDownloadControl": "SIGNED_ADMIN_AUTHENTICATED_ONLY",
    "fips140_3Mode": true
  },
  "portAndListenerLockdown": {
    "rawPortPrimary_9100": 0,
    "rawPortAlternate_6101": 0,
    "rawPortSingleConn_9300": 0,
    "jsonCleartextPort_9200": 0,
    "rawCaptureChannelPort": 0,
    "rawTlsPort_9143": 9143,
    "jsonTlsPort_9243": 9243,
    "ippsTlsPort_631": 631,
    "httpsWebApiPort_443": 443
  },
  "protocolAndDaemonState": {
    "httpCleartext": false,
    "ftp": false,
    "telnet": false,
    "tftp": false,
    "lpd": false,
    "udpPrint": false,
    "smtp": false,
    "pop3": false,
    "mdnsBonjour": false,
    "llmnr": false,
    "wsd": false,
    "snmpV1V2c": false,
    "snmpV3AuthPriv": true,
    "ntpClient": true,
    "syslogTls6514": true
  },
  "printerSpecificAttackSurface": {
    "usbHostPolicy": "WHITELIST_EZURIO_WIFI_ONLY",
    "allowedUsbVidPid": ["04B4:BD29", "1286:204E"],
    "usbAutoMirroring": false,
    "onPrinterScriptingInterpreter": false,
    "unvalidatedXmlParser": false,
    "postJobVolatileRamZeroization": true
  },
  "cloudAndEgressGovernance": {
    "weblinkCloudConnect": false,
    "projectNimbusConnector": false,
    "kernelNonLocalEgressDrop": true,
    "ingressFirewallAllowlistCidrs": [
      "10.42.100.0/24",
      "10.42.200.0/24"
    ]
  },
  "expectedAuditResponse": {
    "postureGrade": "PASS_STIG_CAT_I_II_III",
    "en18031_1_Compliant": true,
    "openCleartextPortsCount": 0,
    "unmitigatedRisksCount": 0
  }
}
```

---

## Section 2: DISA STIG, NIST SP 800-171 Rev 3, & CMMC 2.0 Hardening Checklist (Track 2B)

### 2.1 Why Label Printers Are Classified as "CUI Assets" in Defense Manufacturing

Under **CMMC 2.0 Level 2** (which enforces **NIST SP 800-171 Rev 2** today and transitions toward **NIST SP 800-171 Rev 3**) and **DFARS 252.204-7012**, any network-connected manufacturing device that receives, processes, buffers, or prints **Controlled Unclassified Information (CUI)** or **Federal Contract Information (FCI)** falls inside the contractor's CMMC Assessment Scope as a **CUI Asset** or **Specialized Asset**.

For Brady benchtop printers deployed at Lockheed Martin, RTX, Northrop Grumman, or DoD depots, the label payload frequently contains:
- **`MIL-STD-130` Unique Item Identifiers (UII / IUID):** Data Matrix ECC 200 barcodes encoding Enterprise Identifiers (EID / CAGE Code), Original Part Numbers, Lot/Batch Numbers, and Serial Numbers for weapon system assemblies.
- **Export-Controlled Technical Data (ITAR / EAR):** Wiring harness identifiers, avionics bay routing labels, and defence sub-assembly traceability tags.
- **Federal Supply Classification (FSC) & National Stock Numbers (NSN):** Logistics and NATO Stock Number barcoding (`MIL-STD-129`).

Consequently, the combined **Brady Benchtop Printer + Ezurio USB Wi-Fi Dongle** must satisfy three overlapping defense compliance baselines:
1. **DISA Multifunction Device (MFD) and Network Printer STIG** (Endpoint hardening, memory sanitization, RBAC, SNMPv3/TLS, Syslog).
2. **DISA Wireless LAN (WLAN) STIG & DoDI 8420.01** (802.1X EAP-TLS mutual auth, WPA3-Enterprise 192-bit CNSA Suite B, 802.11w PMF, FIPS 140-3 crypto).
3. **NIST SP 800-171 Rev 2 / Rev 3 & CMMC 2.0 Level 2** (14 control families governing CUI confidentiality in transit, at rest in volatile/non-volatile memory, access control, and audit accountability).

---

### 2.2 Comprehensive DISA STIG & NIST 800-171 / CMMC 2.0 Control-to-Firmware Mapping

| STIG / Rule ID | Severity | Standard & Control Reference | Vulnerability / Mandate Description | Concrete Brady Benchtop + Ezurio Firmware Requirement | Verification & Audit Method |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`V-6781`** | **CAT I (High)** | DISA Printer STIG<br>NIST 800-171 `3.5.2`, `3.5.7`<br>EN 18031-1 `[AUM-1]` | Default passwords and default SNMP community strings (`public`/`private`) must be changed or disabled. | 1. Ship with **zero universal default passwords** (unique per-printer factory cryptographic password printed on serial tag + mandatory change on first login).<br>2. Disable SNMPv1/v2c completely by default; require minimum 15-character complexity for local admin and SNMPv3 passphrases. | Attempt login with default credentials (`admin`/`admin`) and run `snmpwalk -v2c -c public <IP>`; verify connection refusal / timeout. |
| **`V-6782`** | **CAT I (High)** | DISA Printer STIG<br>NIST 800-171 `3.4.1`, `3.4.2` | The device must reliably maintain its secure configuration state across power cycles or system restarts. | Store all security policies (FIPS mode, Zero-Egress firewall rules, port toggles, RBAC, USB lockout state) in signed, integrity-checked non-volatile configuration partitions (`dm-verity` / HMAC-protected NVRAM). If tampering is detected on boot, fail-safe into network-isolated lockdown mode. | Power-cycle printer (cold boot) and run automated SCAP/Nmap scan to verify zero regression of disabled ports or firewall rules. |
| **`WLAN-EAP-01`** | **CAT I (High)** | DISA WLAN STIG<br>DoDI 8420.01<br>NIST 800-171 `3.1.16`, `3.5.2` | Wireless clients connecting to DoD/DIB networks must authenticate using IEEE 802.1X with **EAP-TLS** mutual certificate authentication. PSK and weak EAP types are prohibited. | Enforce **802.1X `EAP-TLS`** in the Ezurio `sdcsupp` / `wpa_supplicant` stack when A&D Hardened Mode is enabled: validate RADIUS server certificate chain against pinned Root CA, verify server FQDN/SAN, and authenticate printer via hardware-protected X.509 client certificate. | Inspect Cisco ISE / ClearPass RADIUS Live Logs to verify `EAP-TLS` mutual handshake completion and reject unsigned/untrusted RADIUS servers. |
| **`WLAN-FIPS-01`** | **CAT I (High)** | DISA WLAN STIG<br>NIST 800-171 `3.13.11`<br>CMMC `SC.L2-3.13.11` | Wireless clients must use **FIPS 140-2 / 140-3 validated** cryptographic modules for all 802.1X, WPA2/WPA3, and TLS operations. | Provide an explicit **"FIPS 140-3 Mode"** (`fips=1`). Route all TLS, SSH, HTTPS, SCEP/EST, and 802.1X cryptographic operations through the **NIST CMVP FIPS 140-3 Level 1 validated host cryptographic module** (OpenSSL 3.x FIPS Provider / Ezurio Summit FIPS module), executing mandatory Power-On Self-Tests (POST) on boot. | Verify FIPS POST success in boot audit log (`SYSLOG: FIPS-140-3 POST PASSED [Cert #XXXX]`) and confirm non-FIPS ciphers are rejected. |
| **`V-6783`** | **CAT II (Med)** | DISA Printer STIG<br>NIST 800-171 `3.1.12`, `3.13.8` | Management protocols other than **HTTPS (TLS)** and **SNMPv3** must be disabled. | Disable HTTP (Port 80), Telnet (Port 23), FTP (Port 21), TFTP (Port 69), and SNMPv1/v2c. Restrict remote management exclusively to **HTTPS (TLS 1.2 AEAD / TLS 1.3)** on TCP 443 and optional **SNMPv3 (`AuthPriv` SHA-256/AES-256)** on UDP 161. | Run `nmap -sV -sU -p 21,23,69,80,161,443 <IP>` and `testssl.sh` against TCP 443 to confirm only TLS 1.2/1.3 FIPS ciphers respond. |
| **`V-6777` / `V-97711`** | **CAT II (Med)** | DISA Printer STIG<br>NIST 800-171 `3.4.6`, `3.4.7`<br>CMMC `CM.L2-3.4.6` | Prohibit all unnecessary or non-secure physical and logical ports, protocols, and services (Least Functionality). | 1. **Logical:** Disable Raw Port 9100 (or require TLS wrapper), LPD (515), mDNS (5353), LLMNR (5355), WS-Discovery (3702), UPnP/SSDP (1900), and IPP cleartext in A&D Mode.<br>2. **Physical:** Lock out unauthorized USB device classes (`usb-storage`, `usbhid`) via kernel `udev` VID/PID whitelisting. | Verify PPSM port matrix via full 65,535 TCP/UDP port scan and attempt to insert a FAT32/NTFS USB flash drive into the USB host port. |
| **`V-6801` / `V-6805`** | **CAT II (Med)** | DISA Printer STIG<br>NIST 800-171 `3.8.3`, `3.13.16`<br>CMMC `MP.L2-3.8.3` | Cached print job data must be automatically cleared/purged between jobs to prevent CUI data remanence; non-volatile storage must be protected. | 1. **Zero Non-Volatile Label Caching:** Never write rendered label bitmaps, `MIL-STD-130` UID strings, or BPL/ZPL job payloads to eMMC/NAND flash.<br>2. **Immediate Volatile RAM Sanitization:** Invoke `explicit_bzero()` / `memset_s()` on the print engine's RAM frame buffer immediately after each label finishes printing, is canceled, or faults. | Trigger a print job containing a canary CUI string (`CUI-TEST-UID-998877`), allow completion, dump `/dev/mem` or user-space heap, and verify zero occurrences of the canary string. |
| **`WLAN-CNSA-01`** | **CAT II (Med)** | DISA WLAN STIG<br>NSA CNSA 1.0/2.0<br>DoDI 8420.01 | Support **WPA3-Enterprise 192-bit security mode** (CNSA Suite B) and **IEEE 802.11w Protected Management Frames (PMF)**. | Configure Ezurio wireless stack (`sdcsupp` / `wpa_supplicant`) to support `WPA-EAP-SUITE-B-192` with `GCMP-256` pairwise/group encryption, `ECDSA-P384` / `ECDHE-P384`, `SHA-384`, and mandatory Management Frame Protection (`ieee80211w=2`). | Capture 802.11 association/EAPOL frames via wireless sniffer to verify RSN Information Element advertises `GCMP-256`, `AKM Suite 00-0F-AC:12`, and `MFPR=1` (PMF Required). |
| **`V-6797` / `V-6799`** | **CAT II (Med)** | DISA Printer STIG<br>NIST 800-171 `3.3.1`–`3.3.9`<br>CMMC `AU.L2-3.3.1` | Audit logging must be active on the device and forwarded securely to a central log server / SIEM with synchronized NTP time. | Generate structured **RFC 5424** audit records for all auth successes/failures, RBAC changes, config edits, firmware updates, 802.1X events, and USB hotplug events. Synchronize clock via authenticated **NTP (UDP 123)** and stream logs over **Syslog-TLS (TCP 6514)** to the enterprise SIEM. | Trigger failed admin login and USB unplug event; verify real-time arrival of TLS-encrypted RFC 5424 syslog messages in Splunk / QRadar. |
| **`V-6806`** | **CAT II (Med)** | DISA Printer STIG<br>NIST 800-171 `3.1.5`, `3.1.6`<br>EN 18031-1 `[ACM-1]` | Global device configurations must be locked so general operators cannot modify network, security, or baseline settings. | Enforce strict Role-Based Access Control (RBAC) across Touchscreen UI, Web UI, and REST API: `Operator` role can load media, calibrate sensors, and reprint/pause jobs (if permitted), while `Security/IT Admin` role is required for network, PKI, firewall, USB, and firmware settings. | Log in as `Operator` on local touchscreen and Web UI; verify all Wi-Fi, IP, Certificate, and Security menus are locked/hidden. |
| **`STIG-BANNER-01`** | **CAT II (Med)** | DISA Network Infrastructure STIG<br>NIST 800-171 `3.1.9`<br>CMMC `AC.L2-3.1.9` | Display the Standard Mandatory DoD Notice and Consent Banner before granting access to administrative interfaces. | Provide a customizable Pre-Logon Consent Banner modal on the Web UI, REST API auth endpoint, SSH/CLI (if enabled for debug), and Touchscreen Admin login screen, pre-loaded with the official DoD Consent Banner template. | Navigate to `https://<printer-ip>/login` and verify full DoD warning banner text requires explicit acknowledgment prior to credential submission. |
| **`STIG-SESS-01`** | **CAT II (Med)** | DISA Network Infrastructure STIG<br>NIST 800-171 `3.1.10`, `3.1.11` | Terminate administrative sessions automatically after an organizationally defined period of inactivity ($\le 10$–$15\text{ minutes}$) and limit concurrent sessions. | Enforce an admin-configurable idle session timeout (default **10 minutes** in A&D Mode) on both the Web UI (invalidating JWT/session cookie) and the local Touchscreen Admin menu (reverting to Operator screen), plus brute-force lockout (5 failed attempts $\rightarrow$ 15-minute lockout). | Leave Web UI and Touchscreen Admin session idle for 10 minutes; verify automatic session termination and re-authentication prompt. |
| **`STIG-USB-01`** | **CAT II (Med)** | NIST 800-171 `3.1.21`<br>CMMC `AC.L2-3.1.21`<br>DoDI 8420.01 | Limit use of portable storage devices on external systems and prohibit unauthorized RF transmitters in restricted areas. | 1. Support **Hot-Unplug RF Kill**: Removing the Ezurio USB Wi-Fi dongle tears down `wlan0` and flushes ephemeral keys within $\le 2\text{ seconds}$.<br>2. Enforce **USB Host Port VID/PID Whitelist**: Block all `usb-storage` and unauthorized HID devices in kernel space while permitting the Ezurio dongle. | Unplug Ezurio USB dongle during operation; verify clean `wlan0` teardown and Syslog alert. Plug in USB thumb drive; verify block and Syslog alert. |
| **`V-6789` (Firmware)** | **CAT III (Low / Med)** | DISA Printer STIG<br>NIST 800-171 `3.14.1`<br>EN 18031-1 `[SUM-1]` | Firmware must be kept up to date and verified for cryptographic authenticity before installation. | Require **RSA-4096 or ECDSA-P384 digital signature verification** on all firmware bundles (covering both Printer OS and Ezurio Wi-Fi radio firmware) prior to flash write, with hardware monotonic counter anti-rollback protection. | Attempt to upload a modified or downgraded firmware `.bin` file via Web UI or BWS Desktop; verify signature rejection and audit log alert. |

---

### 2.3 Deep-Dive Technical Implementation Specifications for A&D Hardening

#### A. CUI Protection in Print Streams & Volatile RAM Buffer Zeroization (`MIL-STD-130` Compliance)
When a defense contractor prints `MIL-STD-130` UID labels, the label data traverses two states on the printer: **Data-in-Transit** across the factory WLAN and **Data-in-Use / Data-at-Rest** inside printer memory.
1. **Encrypted Print Data-in-Transit:**
   - In **Mode 1 (A&D Hardened Mode)**, cleartext TCP Port 9100 and LPD Port 515 are disabled by default.
   - Print jobs from **Brady Workstation (BWS) Desktop**, SAP, Oracle, or Rockwell FactoryTalk MES must traverse **IPPS (IPP over TLS 1.2/1.3 on TCP Port 631)** or **Raw-over-TLS (TCP Port 9143)** using FIPS 140-3 validated cipher suites (`TLS_AES_256_GCM_SHA384` or `TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384`).
2. **Volatile RAM Only & Immediate Post-Job Cryptographic Zeroization (`V-6801`):**
   - The printer's print-parsing daemon (`bpld` / `zpld`) and raster image processor (RIP) must allocate incoming print job buffers and rasterized bitmap buffers strictly in **non-swappable volatile RAM** (`mlock()` to prevent paging to flash/swap, with swap permanently disabled in kernel).
   - Immediately upon receipt of the print-head completion interrupt (or upon job cancellation, media fault abort, or connection drop), the print daemon must execute a compiler-barrier-safe zeroization call (`explicit_bzero(buffer, size)` or `memset_s(buffer, size, 0, size)`) across both the raw job input buffer and the rasterized frame buffer before freeing heap memory.
   - **Reprint Function Lockdown:** In A&D Hardened Mode, the local touchscreen "Reprint Last Label" button is **automatically disabled** (since zeroizing the buffer immediately after print means zero residual label data remains in RAM).

#### B. Role-Based Access Control (RBAC), DoD Warning Banner, & RFC 5424 Syslog-TLS Schema
1. **Three-Tier RBAC Matrix:**
   - **`Operator` (Unauthenticated or PIN-authenticated Shop Floor User):** Permitted to view printer status, load/feed labels, run media calibration, and clear paper/ribbon jams. Blocked from viewing IP/MAC details (optional toggle), Wi-Fi SSIDs, certificates, USB settings, and security logs, and blocked from triggering factory resets.
   - **`Maintenance / Print Engineer`:** Permitted to adjust printhead darkness, print speed, label offsets, and run printhead self-tests. Blocked from modifying 802.1X PKI certificates, firewall modes, or security audit settings.
   - **`Security / IT Administrator` (Local Strong Password or Enterprise RADIUS/TACACS+/LDAP):** Full access to network interfaces, 802.1X/PKI certificates, SCEP/EST client, FIPS 140-3 mode, Zero-Egress firewall policy, USB `VID/PID` lockout, Syslog-TLS, and signed firmware updates.
2. **Pre-Authentication DoD Warning Banner (`NIST 800-171 3.1.9`):**
   - When A&D Mode is active, the Web UI, REST API, and Touchscreen Admin Login screen display a configurable modal pre-populated with the standard DoD text:
     > *"You are accessing a U.S. Government / Defense Contractor (CUI) information system that is provided for authorized use only. By using this information system (which includes any device attached to this information system), you consent to the following conditions: The organization routinely intercepts and monitors communications on this information system for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations..."*
3. **RFC 5424 Syslog over TLS (TCP Port 6514) Event Catalog:**
   - All security events are formatted per **RFC 5424** and transmitted over **TLS 1.2/1.3 (TCP 6514)** with mutual X.509 authentication:
     ```text
     <134>1 2026-12-09T14:22:01.412Z BRADY-I7500-A4F2 sec-auditd 1042 AUTH-001 [bradySecurity@12345 eventType="ADMIN_LOGIN_SUCCESS" user="secadmin" srcIP="10.42.18.99" interface="wlan0" fipsMode="enabled"] Administrator login succeeded via HTTPS Web UI.
     <131>1 2026-12-09T14:25:19.008Z BRADY-I7500-A4F2 usb-guard 418 USB-004 [bradySecurity@12345 eventType="UNAUTHORIZED_USB_BLOCKED" vid="0781" pid="5581" class="08-MassStorage" action="REJECTED"] Unauthorized USB Mass Storage device blocked by VID/PID whitelist policy.
     <133>1 2026-12-09T14:30:00.115Z BRADY-I7500-A4F2 usb-guard 418 RF-002 [bradySecurity@12345 eventType="WIFI_DONGLE_REMOVED" vid="2548" pid="1002" interface="wlan0" teardownMs="420"] Ezurio USB Wi-Fi Dongle physically unplugged; wlan0 interface and ephemeral keys purged.
     ```

#### C. Dual Operational Modes: Mode 1 (Zero-Egress Air-Gapped A&D Mode) vs. Mode 2 (Connected Enterprise Mode)

| Architectural Dimension | Mode 1: Zero-Egress Air-Gapped A&D Mode (Lockheed / DoD Default) | Mode 2: Connected Enterprise & Cloud Mode (Project Nimbus / BWS Online) |
| :--- | :--- | :--- |
| **Target Environment** | Classified-adjacent defense manufacturing bays, CMMC Level 2 CUI enclaves, air-gapped OT networks. | Commercial & industrial enterprises using cloud print management, automatic OTA updates, and fleet telemetry. |
| **Outbound Network Egress (`nftables` Firewall)** | **Strictly Local Subnet / Authorized On-Prem IP Whitelist Only:** Kernel `nftables` `OUTPUT` chain drops all packets destined for external/internet routes (`0.0.0.0/0` default gateway egress blocked except explicitly whitelisted on-prem RADIUS, SCEP, NTP, and Syslog-TLS IPs). Zero DNS queries for external domains (`*.bradyid.com`). | **Controlled Cloud Egress Allowed:** Permits outbound TLS 1.3 (TCP 443) connections to authorized Brady Cloud / Project Nimbus endpoints for signed OTA firmware checks, cloud print queues, and fleet health telemetry. |
| **Wireless Security Minimums** | **WPA3-Enterprise (128-bit or 192-bit CNSA) / WPA2-Enterprise with 802.1X `EAP-TLS` Only.** WEP, WPA-TKIP, Open SSIDs, and PSK modes are disabled in UI/API. `ieee80211w=2` (PMF Required). | Supports **WPA2/WPA3-Enterprise (`EAP-TLS`, `PEAP`, `TTLS`)** and **WPA2/WPA3-Personal (SAE/PSK)** for standard industrial sites. |
| **Cryptographic Boundary** | **FIPS 140-3 Level 1 Mode Locked `ON`:** Enforces NIST CMVP-validated module algorithms; disables Wi-Fi silicon hardware encryption acceleration if outside the FIPS boundary. | **Modern Best-Practice Crypto (`EN 18031-1 [CRY-1]`):** TLS 1.3 / 1.2 AEAD ciphers; FIPS Mode optional. |
| **Print Job Transport & RAM Handling** | **IPPS (TCP 631) or Raw-over-TLS (TCP 9143) Only.** Cleartext Port 9100 disabled by default. Immediate post-job RAM buffer zeroization (`explicit_bzero`); "Reprint Last Label" disabled. | Supports IPPS (TCP 631), Raw-over-TLS (TCP 9143), Raw Port 9100, and BWS Online cloud print queues. |
| **Physical USB Host Port Policy** | **Strict `VID/PID` Whitelist (`Ezurio Wi-Fi Dongle Only`):** Blocks all USB flash drives (`usb-storage`) and rogue HID keyboards unless temporarily unlocked by an authenticated `Security/IT Admin` for a 15-minute maintenance window. | Configurable: Supports Ezurio Wi-Fi Dongle + optional barcode scanner / keyboard input or USB label file import based on admin policy. |
| **Firmware Update Mechanism** | **100% Offline Signed Update Only:** Pushed via local BWS Desktop over HTTPS/TLS, local Web UI upload, or admin-unlocked USB maintenance session (`[SUM-1]`/`[SUM-2]`). | Supports both **Connected Cloud OTA Signed Updates** and **Offline Local Signed Updates**. |

#### D. Reference Linux Supplicant Configuration (`sdcsupp` / `wpa_supplicant.conf`) for DISA WLAN STIG & CNSA 192-Bit Mode
When an A&D Administrator selects **WPA3-Enterprise 192-Bit Mode (CNSA Suite B)** in the Brady Printer Web UI or REST API, the printer's backend configuration daemon generates the following hardened `sdcsupp` / `wpa_supplicant` configuration bound to the FIPS 140-3 cryptographic module:

```ini
# /etc/wpa_supplicant/wpa_supplicant-wlan0.conf
# Generated by Brady Security Manager — Mode 1 (A&D Hardened / DISA WLAN STIG CNSA 192-Bit)
ctrl_interface=/run/wpa_supplicant
ctrl_interface_group=brady-secadmin
ap_scan=1
fips=1
pmf=2
mac_addr=0  # 0 = Use permanent burned-in Ezurio IEEE OUI MAC (Randomization Strictly Disabled)

network={
    ssid="LMCO-AERO-CUI-PROD"
    scan_ssid=1
    
    # Enforce WPA3-Enterprise 192-bit CNSA Suite B Key Management & Ciphers
    proto=RSN
    key_mgmt=WPA-EAP-SUITE-B-192
    pairwise=GCMP-256
    group=GCMP-256
    group_mgmt=BIP-GMAC-256
    ieee80211w=2              # 802.11w Protected Management Frames REQUIRED
    
    # Enforce 802.1X EAP-TLS Mutual Certificate Authentication
    eap=TLS
    identity="host/BRADY-I7500-SN004921.aero.lockheed.internal"
    
    # Pinned Enterprise Root/Intermediate CA & Server Validation
    ca_cert="/etc/brady/pki/ca/Customer_Enterprise_Root_CA.pem"
    altsubject_match="DNS:ise-psn01.aero.lockheed.internal;DNS:ise-psn02.aero.lockheed.internal"
    domain_suffix_match="aero.lockheed.internal"
    
    # Hardware-Backed / TPM-Protected Client Certificate & Private Key
    client_cert="/etc/brady/pki/certs/device_identity.pem"
    private_key="engine:tpm2tss:/etc/brady/pki/keys/device_identity.tss"
    
    # Enforce TLS 1.2/1.3 CNSA P-384 / SHA-384 Cipher Suite
    tls_disable_tlsv1_0=1
    tls_disable_tlsv1_1=1
    openssl_ciphers="SUITEB192"
    eapol_flags=3
}
```

---

## Section 3: Ready-to-Publish A&D Customer Network Admission Package (Package A)

> [!IMPORTANT]
> **Purpose of Package A:** This section is structured as a turnkey **Customer InfoSec & Network Admission Dossier** that Brady Sales Engineers and Product Managers can hand directly to an A&D customer's **Information System Security Manager (ISSM)**, **Cyber Risk Assessor**, and **Wireless Network Engineering Team** during procurement and onboarding.

---

### 3.1 Complete Ports, Protocols, and Services Management (PPSM) Table

In accordance with **DoD Instruction 8551.01 (Ports, Protocols, and Services Management - PPSM)** and A&D prime firewall governance, the table below enumerates **every** network port, protocol, and service supported by the Brady Benchtop Printer + Ezurio USB Wi-Fi Dongle system across all operational modes:

| Port / Protocol | Layer | Service / Protocol Name | Traffic Direction | Factory Default State (Tier 1) | Mode 1: A&D Hardened Zero-Egress State | Mode 2: Connected Enterprise State | Cryptographic & Auth Enforcement (FIPS 140-3 Mode) | Operational Justification & Security Controls |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **EtherType `0x888E` (EAPOL)** | L2 | **IEEE 802.1X / WPA2 & WPA3-Enterprise** | Bidirectional (Printer $\leftrightarrow$ AP / Switch) | Configurable | **Enabled (Mandatory)** | **Enabled** | **EAP-TLS** (X.509 Mutual Auth, ECDSA-P384 / RSA-3072+), **AES-GCMP-256** or **AES-CCMP-128**, **802.11w PMF** | Mandatory Layer-2 network admission handshake with enterprise RADIUS/NAC (Cisco ISE / Aruba ClearPass). |
| **UDP 68 $\rightarrow$ 67** | L4 | **DHCPv4 Client** *(or DHCPv6 UDP 546 $\rightarrow$ 547)* | Outbound / Inbound (Local VLAN) | **Enabled** (or Static IP) | **Enabled** *(or Static IP)* | **Enabled** | Layer-2 WPA3/802.1X encrypted wireless link | Dynamic IP assignment and deterministic NAC profiling via DHCP Option 60 (`Brady-Benchtop-Printer`) and Option 55. |
| **TCP 443** | L4 | **HTTPS Web UI & REST Configuration API** | **Inbound** (From Admin Subnet) | **Enabled** | **Enabled (RBAC & Banner Locked)** | **Enabled** | **TLS 1.3** (`TLS_AES_256_GCM_SHA384`) / **TLS 1.2** (`ECDHE-ECDSA/RSA-AES256-GCM-SHA384`) | Secure local administration, security policy configuration, PKI certificate upload, and signed firmware installation. |
| **TCP 631** | L4 | **IPPS (Internet Printing Protocol over TLS)** | **Inbound** (From Print Server / BWS / MES) | **Enabled** | **Enabled (Primary CUI Print Channel)** | **Enabled** | **TLS 1.3 / TLS 1.2** (FIPS 140-3 Validated Module) + Optional Client Cert / HTTP Basic/Token Auth | Encrypted transmission of CUI label print jobs (`MIL-STD-130` UID barcodes, defense part markings) with post-job RAM wipe. |
| **TCP 9143** *(Configurable)* | L4 | **Raw Print over TLS (`ip.tls.port` — Secure BPL/ZPL Socket)** | **Inbound** (From BWS Desktop / ERP / MES) | **Enabled** | **Enabled (`"9143"` — Ingress IP Allowlisted)** | **Enabled** | **TLS 1.3 / TLS 1.2** (FIPS 140-3 Validated Module; Control-Plane `setvar` Blocked) | Provides drop-in TLS encryption for legacy raw socket print streams without requiring IPPS formatting; strictly isolated from admin control plane. |
| **TCP 9243** *(Configurable)* | L4 | **Encrypted JSON Configuration & Posture Audit API (`ip.tls.port_json_config`)** | **Inbound** (From Admin Subnet / BWS Security Wizard) | **Enabled** | **Enabled (`"9243"` — mTLS / RBAC Admin Locked)** | **Enabled** | **TLS 1.3 / TLS 1.2** (FIPS 140-3 Module) + Mutual TLS or `Security/IT Admin` Bearer Token for `set` | Encrypted programmatic JSON configuration and read-only live security posture auditing (`getvar` equivalent) for automated STIG compliance checks. |
| **TCP 9100** | L4 | **Primary Legacy Raw JetDirect Print Socket (`ip.port`)** | **Inbound** | Disabled (`"0"` or Local Opt-In) | **DISABLED (`"0"` — Port Zeroed)** | Optional (Admin Toggle) | None (Cleartext) — **Blocked in Mode 1 FIPS Profile** | Legacy unencrypted raw print port; explicitly zeroed (`"0"`) in Mode 1 to prevent cleartext CUI interception or in-band command injection. |
| **TCP 6101** | L4 | **Alternate Legacy Raw Print Socket (`ip.port_alternate`)** | **Inbound** | **Disabled (`"0"`)** | **DISABLED (`"0"` — Port Zeroed)** | **Disabled (`"0"`)** | None (Cleartext) — **Permanently Zeroed in Mode 1** | Secondary raw print listener frequently overlooked during manual hardening; explicitly set to `"0"` (closed) so only `TCP 631` (IPPS) and `TCP 9143` (Raw-TLS) accept jobs. |
| **TCP 9200** | L4 | **Cleartext JSON Configuration Listener (`ip.port_json_config`)** | **Inbound** | **Disabled (`"0"`)** | **DISABLED (`"0"` — Port Zeroed)** | **Disabled (`"0"`)** | None (Cleartext) — **Superseded by `TCP 9243` (JSON-TLS)** | Unencrypted JSON configuration port; permanently set to `"0"` (closed) in favor of TLS-encrypted `TCP 9243` and `TCP 443`. |
| **TCP 9300** | L4 | **Single-Connection Raw Print Listener (`ip.port_single_conn`)** | **Inbound** | **Disabled (`"0"`)** | **DISABLED (`"0"` — Port Zeroed)** | **Disabled (`"0"`)** | None (Cleartext) — **Permanently Zeroed in Mode 1** | Legacy single-session raw print socket; explicitly set to `"0"` (closed) in Mode 1 to satisfy **DISA STIG `V-97711`** Least Functionality. |
| **TCP 443 / TCP 8080** *(Configurable)* | L4 | **SCEP (RFC 8894) / EST (RFC 7030) PKI Client** | **Outbound** (To Local PKI / NDES / ISE Only) | Disabled (Until Configured) | **Enabled (Restricted to Local PKI IP)** | **Enabled** | **HTTPS / TLS 1.2/1.3** + CMS/PKCS#7 signed SCEP envelope or EST mutual TLS | Automated X.509 device identity certificate enrollment and renewal against on-prem Microsoft AD CS (NDES) or Cisco ISE. |
| **TCP 6514** | L4 | **Syslog over TLS (RFC 5424 / RFC 5425)** | **Outbound** (To Local SIEM / Collector Only) | Disabled (Until Configured) | **Enabled (Mandatory for STIG `V-6797`)** | Optional | **TLS 1.3 / TLS 1.2** with Mutual Certificate Auth | Real-time encrypted streaming of security audit events (logins, RBAC, 802.1X, USB hotplug, firmware) to Splunk/QRadar/Sentinel. |
| **UDP 123** | L4 | **NTP Client (Network Time Protocol)** | **Outbound** (To Local Stratum Server Only) | **Enabled** | **Enabled (Restricted to Local NTP IP)** | **Enabled** | **NTPv4 Symmetric Key Auth** or **NTS (Network Time Security - RFC 8915)** | Maintains accurate cryptographic clock required for X.509 certificate validity checks and RFC 5424 audit log timestamps. |
| **UDP 161** | L4 | **SNMPv3 Agent** | **Inbound** (From NAC / NMS Only) | **Disabled** | **Optional (`SNMPv3 AuthPriv` Only)** | Optional (`SNMPv3 AuthPriv`) | **SNMPv3 USM:** `SHA-256` / `SHA-384` Auth + `AES-256` Privacy (`authPriv`) | Allows Cisco ISE / Aruba ClearPass NAC profiling and enterprise NMS health polling. **SNMPv1 and SNMPv2c are permanently disabled.** |
| **UDP 162** | L4 | **SNMPv3 Traps** | **Outbound** (To Local NMS Only) | **Disabled** | **Disabled** *(or SNMPv3 AuthPriv Only)* | Optional | **SNMPv3 USM `authPriv`** (`SHA-256` + `AES-256`) | Optional encrypted alert traps to local network management system. |
| **TCP 443 (Cloud Egress)** | L4 | **Brady Cloud / Project Nimbus Telemetry & OTA** | **Outbound** (To Internet `*.bradyid.com`) | Disabled (Opt-In) | **PERMANENTLY BLOCKED (`nftables` Drop)** | **Enabled** | **TLS 1.3** with Server Certificate Pinning | Cloud print queue & OTA firmware service for commercial customers; **100% blocked at kernel firewall in Mode 1 (Zero-Egress)**. |
| **UDP 53** | L4 | **DNS Client** | **Outbound** | **Enabled** | **Restricted (Local Internal DNS Only or Disabled)** | **Enabled** | Local VLAN / DNSSEC validation | Resolves internal PKI (`scep.aero.internal`), RADIUS, and SIEM hostnames. External recursive queries blocked in Mode 1. |
| **TCP 21 (FTP), TCP 23 (Telnet), UDP 69 (TFTP), TCP 80 (HTTP), TCP 515 (LPD)** | L4 | **Legacy Cleartext Management & Print Protocols** | Inbound | **DISABLED** | **PERMANENTLY REMOVED / BLOCKED** | **DISABLED** | N/A — Daemons excluded from production rootfs | Eliminates cleartext credential exposure and legacy protocol vulnerabilities (`DISA STIG V-6783`, `V-97711`, `EN 18031-1 [GEC-1]`). |
| **UDP 5353 (mDNS), UDP 5355 (LLMNR), UDP 3702 (WSD), UDP 1900 (UPnP/SSDP)** | L4 | **Zero-Config Multicast / Broadcast Discovery** | Bidirectional / Multicast | **Disabled** | **PERMANENTLY BLOCKED** | Configurable (Local Discovery) | N/A — Blocked by `nftables` in Mode 1 | Prevents multicast poisoning, Responder credential harvesting, and unauthorized device enumeration on defense subnets. |

---

### 3.2 System Architecture & Zero-Egress Data Flow Diagrams (DFD)

#### Diagram 1: Mode 1 — Zero-Egress Air-Gapped A&D Factory Architecture (with SCIF-Adjacent USB RF Removal)

```mermaid
flowchart TB
    subgraph PlantEnclave["Lockheed Martin / DoD CUI Manufacturing Enclave (Local Air-Gapped VLAN)"]
        direction TB
        
        subgraph OnPremInfra["Customer On-Premises Security & Print Infrastructure"]
            ISE["Cisco ISE / Aruba ClearPass NAC<br>• 802.1X EAP-TLS Verification<br>• DHCP / SNMPv3 Endpoint Profiler<br>• TrustSec SGT / DACL Enforcement"]
            PKI["Internal Enterprise PKI (AD CS / NDES)<br>• SCEP / EST Auto-Enrollment (TCP 443)<br>• Issues X.509 Device Certs (ECDSA P-384)"]
            SIEM["Enterprise SIEM (Splunk / QRadar)<br>• RFC 5424 Syslog-TLS Collector (TCP 6514)<br>• Local Stratum-1 NTP Server (UDP 123)"]
            BWS["Brady Workstation Desktop / Local MES<br>• Generates MIL-STD-130 UID Labels<br>• Transmits via IPPS (TCP 631) or Raw-TLS (9143)"]
        end

        AP["Defense Factory Enterprise Wi-Fi AP<br>• WPA3-Enterprise 192-Bit (GCMP-256)<br>• IEEE 802.11w PMF Required"]

        subgraph PrinterBoundary["Brady Benchtop Printer + Ezurio USB Dongle (Cryptographic Boundary)"]
            direction LR
            Dongle["Pluggable Ezurio USB Wi-Fi Dongle<br>(Sterling-LWB5+ / Summit 60)<br>• Burned-in Static IEEE OUI MAC<br>• Hardware Crypto Bypassed in FIPS Mode"]
            
            USBGuard["Kernel USB Port Guard (udev)<br>• Whitelists Ezurio VID/PID Only<br>• BLOCKS USB Flash Drives (usb-storage)<br>• BLOCKS Rogue HID Keyboards"]
            
            subgraph HostOS["Hardened Benchtop Linux OS (Mode 1: Zero-Egress Active)"]
                FIPS["FIPS 140-3 Level 1 Crypto Module<br>• OpenSSL 3.x / Summit FIPS Boundary<br>• Runs 802.1X EAP-TLS, TLS 1.3, SCEP<br>• Hardware TPM 2.0 / OTP Key Store"]
                FW["Kernel Firewall (nftables)<br>• ALLOW Inbound TCP 631 (IPPS), 443 (HTTPS)<br>• ALLOW Outbound to Local SCEP, NTP, Syslog-TLS<br>• DROP ALL Non-Local / Internet Egress (0.0.0.0/0)<br>• DROP ALL Telnet, FTP, HTTP, mDNS, SNMPv1/v2c"]
                RAM["Volatile RAM Print Buffer (mlock)<br>• Zero eMMC/Flash Label Caching<br>• Immediate Post-Job explicit_bzero() Wipe"]
            end

            Dongle <-->|"USB 2.0 Bus"| USBGuard
            USBGuard <-->|"Authorized Interface (wlan0)"| FIPS
            FIPS <--> FW
            FW <--> RAM
        end

        SCIF["SCIF / Classified Assembly Bay Protocol:<br>1. Operator unplugs Ezurio USB Dongle (0 tools required)<br>2. OS tears down wlan0 & purges keys in < 2 sec<br>3. Syslog-TLS logs RF-002 Removal Event<br>4. Vacated USB port remains locked against thumb drives"]
    end

    Internet(("External Internet /<br>Brady Cloud"))

    AP <==>|"1. 802.1X EAP-TLS + WPA3-192Bit<br>+ 802.11w PMF"| Dongle
    AP <-->|"RADIUS / EAPOL"| ISE
    FIPS -.->|"2. SCEP/EST Cert Renewal (TCP 443)"| PKI
    BWS ==>|"3. Encrypted CUI Print Stream<br>(IPPS TCP 631 / Raw-TLS 9143)"| FW
    FW -.->|"4. Audit Logs (Syslog-TLS TCP 6514)<br>& Time Sync (NTP UDP 123)"| SIEM
    Dongle -.->|"Physical Hot-Unplug"| SCIF
    FW -.-x|"5. HARD KERNEL DROP<br>Zero External Egress / Zero DNS"| Internet
```

---

#### Diagram 2: Mode 2 — Connected Enterprise IT & Cloud Management Mode (Project Nimbus / BWS Online)

```mermaid
flowchart LR
    subgraph CorpLAN["Enterprise Corporate Wireless LAN (WPA2/WPA3-Enterprise)"]
        NAC["Corporate RADIUS / NAC<br>(EAP-TLS / PEAP / TTLS)"]
        LocalPC["Local BWS Desktop / ERP<br>(IPPS TCP 631 / HTTPS 443)"]
        PrinterM2["Brady Benchtop Printer + Ezurio USB Dongle<br>(Mode 2: Connected Enterprise Mode)<br>• Signed Firmware Verification (SUM-1/SUM-2)<br>• Unique Admin Password & RBAC (ACM-1)<br>• Legacy Ports (Telnet/FTP/HTTP) Disabled"]
        CorpFW["Corporate Perimeter Firewall<br>(Allows Outbound TCP 443 to *.bradyid.com)"]
    end

    subgraph BradyCloud["Authorized Brady Cloud / Project Nimbus (TLS 1.3 Mutual Auth)"]
        Nimbus["Brady Workstation Online (Project Nimbus)<br>• Cloud Print Job Queues<br>• Template & Asset Synchronization"]
        OTA["Brady Signed OTA Firmware & Fleet Service<br>• RSA-4096 / ECDSA-P384 Signed Bundles<br>• Fleet Health & Supplies Telemetry"]
    end

    PrinterM2 <-->|"802.1X Auth"| NAC
    LocalPC ==>|"Encrypted Local Print"| PrinterM2
    PrinterM2 ==>|"Outbound TLS 1.3 (TCP 443)"| CorpFW
    CorpFW ==>|"Pinned TLS 1.3 Connection"| Nimbus
    CorpFW ==>|"Signed OTA Pull (TCP 443)"| OTA
```

---

### 3.3 Cisco ISE & Aruba ClearPass 802.1X EAP-TLS + SCEP Deployment Recipe

This step-by-step engineering recipe allows an Aerospace & Defense Network Engineer to onboard Brady benchtop printers (with the Ezurio USB Wi-Fi Dongle) onto a defense factory WLAN using **802.1X EAP-TLS** and **SCEP/EST** without encountering captive-portal deadlocks, MAC randomization quarantines, or manual certificate re-keying outages.

---

#### Phase 1: Enterprise PKI & Microsoft AD CS (NDES) SCEP / EST Certificate Template Setup

Because industrial printers are headless/semi-headless devices that cannot complete interactive user browser logons, certificate provisioning must use **Machine/Device Authentication** with deterministic Subject and Subject Alternative Name (SAN) attributes that bind the printer's **Burned-In Ezurio IEEE MAC Address** and **Asset Hostname** to its X.509 identity.

1. **Create the Printer Identity Certificate Template on Microsoft Active Directory Certificate Services (AD CS):**
   - Duplicate the **Workstation Authentication** or **RAS and IAS Server** template and name it `Brady-Industrial-Printer-8021X`.
   - **Compatibility:** Certificate Authority `Windows Server 2016+`, Certificate recipient `Windows 10 / Windows Server 2016+`.
   - **Cryptography (DISA STIG / CNSA Alignment):**
     - *Standard Tier 2 Mode:* `RSA` (`2048-bit` minimum; `3072-bit` or `4096-bit` recommended) with `SHA-256` or `SHA-384`.
     - *CNSA 192-Bit Suite B Mode:* Key Storage Provider (KSP), Algorithm name **`ECDH_P384` / `ECDSA_P384`** (`secp384r1`, 384-bit key size), Request hash **`SHA384`**.
   - **Extensions:**
     - **Key Usage:** `Digital Signature` (and `Key Encipherment` if using RSA). Mark as **Critical**.
     - **Application Policies (Extended Key Usage - EKU):** **`Client Authentication` (`1.3.6.1.5.5.7.3.2`)** (and optionally `Server Authentication` `1.3.6.1.5.5.7.3.1` if using the same cert for HTTPS/IPPS).
   - **Subject Name:** Select **`Supply in the request`** (required for NDES/SCEP enrollment where the printer supplies its Hostname and MAC address in the CSR).
   - **Validity Period:** `1 Year` (365 days) with automatic SCEP/EST renewal triggered by the printer at **80% lifetime (Day 292)**.

2. **Required X.509 CSR Attributes Generated by the Brady Printer SCEP/EST Client:**
   When configured via initial staging (USB provisioning profile, local Ethernet staging VLAN, or Brady Workstation Desktop setup utility), the Brady printer automatically constructs its PKCS#10 Certificate Signing Request (CSR) with:
   - **`Subject (CN)`:** `host/<Printer-Hostname>.<Domain>` (e.g., `host/BRADY-I7500-SN004921.aero.lockheed.internal`)
   - **`Subject Alternative Name (SAN) - DNS Name`:** `BRADY-I7500-SN004921.aero.lockheed.internal`
   - **`Subject Alternative Name (SAN) - URI / OtherName (MAC Address)`:** `00:25:CA:XX:XX:XX` *(or `E4:95:6E:XX:XX:XX` matching the Ezurio IEEE OUI burned into the USB dongle)*

---

#### Phase 2: Staging & Enrolling the Brady Benchtop Printer (Zero-Touch / Low-Touch Provisioning)

To enroll the printer onto the defense WLAN without any captive portal:
1. **Verify Physical Dongle & Disable Consumer Randomization:**
   - Insert the approved **Ezurio USB Wi-Fi Dongle** into the Brady benchtop printer USB host port.
   - Enable **Mode 1 (A&D Hardened Mode)** via the local touchscreen or initial staging file. This automatically sets:
     - `wlan.mac_randomization = disabled` (exposes the burned-in IEEE OUI MAC).
     - `fips.mode = enabled` (activates the FIPS 140-3 Level 1 cryptographic module).
     - `usb.host.policy = whitelist_ezurio_only` (locks the USB port to the Ezurio `VID/PID`).
2. **Apply the Signed JSON Provisioning Profile (`brady-ad-onboarding.json`):**
   - Push the signed onboarding configuration via **Wired Staging VLAN (HTTPS REST API `POST /api/v1/security/onboarding`)**, **Brady Workstation Desktop over USB Client**, or **Admin-Unlocked USB Provisioning Stick**:
     ```json
     {
       "schemaVersion": "2.0",
       "securityProfile": "MODE_1_AD_ZERO_EGRESS",
       "fips140_3": true,
       "usbHostPolicy": {
         "mode": "WHITELIST_EZURIO_WIFI_ONLY",
         "allowedVidPid": ["2548:1002", "1286:204E"]
       },
       "pkiEnrollment": {
         "protocol": "SCEP",
         "scepUrl": "https://ndes01.aero.lockheed.internal/certsrv/mscep/mscep.dll",
         "rootCaThumbprintSha384": "8F:3A:19:4C:...",
         "challengePassword": "${ENCRYPTED_ONE_TIME_NDES_CHALLENGE}",
         "keyAlgorithm": "ECDSA_P384",
         "keyStorage": "TPM2_HARDWARE_VAULT",
         "subjectCn": "host/BRADY-I7500-SN004921.aero.lockheed.internal",
         "includeMacInSan": true,
         "autoRenewThresholdPercent": 80
       },
       "wlan8021x": {
         "ssid": "LMCO-AERO-CUI-PROD",
         "securityMode": "WPA3_ENTERPRISE_192BIT_CNSA",
         "pmf80211w": "REQUIRED",
         "eapMethod": "EAP_TLS",
         "identity": "host/BRADY-I7500-SN004921.aero.lockheed.internal",
         "radiusServerDomains": ["ise-psn01.aero.lockheed.internal", "ise-psn02.aero.lockheed.internal"]
       },
       "auditLogging": {
         "syslogTlsEnabled": true,
         "syslogServer": "siem-collector.aero.lockheed.internal:6514",
         "ntpServers": ["10.42.1.10", "10.42.1.11"]
       }
     }
     ```

---

#### Phase 3: Cisco Identity Services Engine (ISE 3.x) Configuration Recipe

##### Step 3.1: Import Trust Chain & Configure Certificate Authentication Profile
1. Navigate to **Administration > System > Certificates > Trusted Certificates** and import the internal Issuing CA and Root CA certificates with *"Trust for client authentication and Syslog"* enabled.
2. Navigate to **Administration > Identity Management > External Identity Sources > Certificate Authentication Profile**:
   - **Name:** `Brady_Printer_Cert_Auth_Profile`
   - **Identity Store:** `[Not Applicable]` (or map to Active Directory computer object if printer hostnames are pre-staged in AD).
   - **Certificate Attribute used for Identity:** `Subject - Common Name` (or `Subject Alternative Name - DNS`).
   - **Binary Comparison:** `Only to resolve identity ambiguity` (or enabled if AD computer object exists).

##### Step 3.2: Create Custom Endpoint Profiling Policy for Brady Printers + Ezurio USB Dongle
To ensure a rogue laptop cannot export or spoof a printer certificate (and to provide defense-in-depth profiling alongside EAP-TLS), configure a **Cisco ISE Endpoint Profile** (`Work Centers > Profiler > Endpoint Classification > Profiling Policies`):
- **Profile Name:** `Brady-Industrial-Benchtop-Printer`
- **Minimum Certainty Factor:** `30`
- **Profiling Conditions (NetFlow / DHCP / RADIUS / SNMPv3 Probes):**
  1. **Condition 1 (DHCP Vendor Class Identifier - Option 60):** `DHCP:dhcp-class-identifier CONTAINS "Brady-Benchtop-Printer"` (*Certainty: +20*)
  2. **Condition 2 (MAC OUI Match):** `RADIUS:Calling-Station-ID STARTS_WITH` Ezurio / Laird IEEE OUIs (`00:25:CA`, `C0:EE:40`, `E4:95:6E`) or Brady Corp IEEE OUI (*Certainty: +10*)
  3. **Condition 3 (SNMPv3 `sysDescr` Probe - Optional):** `SNMPQuery:sysDescr CONTAINS "Brady Corporation Benchtop Printer"` (*Certainty: +20*)

##### Step 3.3: Configure Cisco ISE Policy Set (Authentication & Authorization Rules)
Navigate to **Policy > Policy Sets > [Factory_WLAN_Policy_Set]**:

1. **Authentication Policy Rule (`802.1X_EAP_TLS_Printers`):**
   - **If:** `Wireless_802.1X` AND `EAP-TLS`
   - **Allowed Protocols:** Allow **ONLY** `EAP-TLS` (Disable PEAP, EAP-MSCHAPv2, EAP-FAST, EAP-MD5).
   - **Use:** `Brady_Printer_Cert_Auth_Profile`

2. **Authorization Policy Rule (`AuthZ_Brady_CUI_Printers`):**
   - **Rule Name:** `Permit_Brady_Benchtop_Printers_CUI_VLAN`
   - **Conditions:**
     - `Network Access:EapAuthentication EQUALS EAP-TLS`
     - **AND** `CERTIFICATE:Subject Alternative Name - URI CONTAINS Radius:Calling-Station-ID` *(Cryptographically binds the X.509 certificate SAN to the physical Ezurio Wi-Fi MAC address—preventing certificate theft!)*
     - **AND** `EndPoints:EndPointPolicy EQUALS Brady-Industrial-Benchtop-Printer`
   - **Results:**
     - **Authorization Profile:** `Brady_Printer_ZeroEgress_VLAN_Profile`
     - **Security Group Tag (TrustSec SGT):** `SGT_Industrial_Printers (Tag 18)`

3. **Downloadable ACL (`DACL_Brady_Printer_Microsegmentation`) Assigned by Cisco ISE:**
   Even though the printer enforces its own internal `nftables` Zero-Egress firewall, Cisco ISE pushes a matching perimeter DACL to the Wireless LAN Controller (WLC):
   ```text
   ! Cisco ISE Downloadable ACL for Brady Benchtop Printers (Mode 1 CUI Enclave)
   permit udp any eq bootpc any eq bootps
   permit udp any host 10.42.1.10 eq ntp
   permit udp any host 10.42.1.11 eq ntp
   permit tcp any host 10.42.2.50 eq 6514
   permit tcp any host 10.42.3.20 eq 443
   permit tcp 10.42.100.0 0.0.0.255 any eq 631
   permit tcp 10.42.100.0 0.0.0.255 any eq 9143
   permit tcp 10.42.200.0 0.0.0.255 any eq 443
   deny   ip any any log
   ```
   *(Where `10.42.1.10/11` = Local NTP, `10.42.2.50` = SIEM Syslog-TLS, `10.42.3.20` = NDES SCEP Server, `10.42.100.0/24` = Authorized BWS/MES Print Servers, and `10.42.200.0/24` = Authorized IT Admin Jump Hosts).*

---

#### Phase 4: HPE Aruba ClearPass Policy Manager (CPPM 6.11+) Configuration Recipe

##### Step 4.1: Configure ClearPass Endpoint Profiler & Custom Fingerprint
1. Navigate to **Configuration > Identity > Endpoints** and **Administration > Dictionaries > Fingerprints**.
2. Define a custom ClearPass Endpoint Fingerprint rule:
   - **Category:** `Printer`
   - **Family:** `Brady Industrial Printer`
   - **Name:** `Brady Benchtop Thermal Printer (Ezurio WLAN)`
   - **DHCP Option 60 Match:** `Brady-Benchtop-Printer`
   - **MAC OUI Prefixes:** `0025CA`, `C0EE40`, `E4956E`

##### Step 4.2: Create ClearPass 802.1X Wireless Service & Enforcement Policy
1. Navigate to **Configuration > Services > Add**:
   - **Type:** `802.1X Wireless`
   - **Name:** `A&D-Factory-WLAN-802.1X-Printers`
   - **Service Rule:** `Connection:SSID EQUALS LMCO-AERO-CUI-PROD`
   - **Authentication Methods:** `[EAP TLS]` **ONLY** (Enforce Client Certificate verification + OCSP/CRL check if deployed).
   - **Authentication Sources:** `[Endpoints Repository]`, `[Active Directory / Certificate Store]`.
   - **Profiler:** Enable **Endpoint Classification** with CoA (Change of Authorization) on first DHCP fingerprint match.

2. **Configure ClearPass Enforcement Policy Rules:**
   - **Rule 1 (Full CUI Print VLAN Admission):**
     - `(Authentication:Method EQUALS EAP-TLS)`
     - **AND** `(Endpoint:Family EQUALS Brady Industrial Printer)`
     - **AND** `(Certificate:SAN-URI EQUALS Connection:Client-Mac-Address-Colon)`
     - $\rightarrow$ **Enforcement Profile:** `Aruba_Role_Industrial_Printer_CUI` (Assigns Printer VLAN + Aruba Gateway/Controller Role `industrial-printer-cui-role` restricting traffic to TCP 631/9143/443 inbound and NTP/Syslog-TLS/SCEP outbound).

---

#### Phase 5: Operational Troubleshooting & Common A&D NAC Pitfalls Solved by Brady's Design

| # | Common A&D Factory WLAN / NAC Failure Mode | Why Legacy Printers Fail | How Brady Benchtop + Ezurio Tier 2 Architecture Prevents It |
| :-: | :--- | :--- | :--- |
| **1** | **EAPOL / MTU Fragmentation Drops During EAP-TLS Handshake** | P-384 / RSA-4096 certificate chains exceed 1,500 bytes; switches/WLCs drop fragmented EAP-TLS packets if `fragment_size` is too high. | Brady sets default `fragment_size=1020` in `sdcsupp`/`wpa_supplicant`, guaranteeing clean EAP-TLS multi-round fragmentation across all Cisco/Aruba WLCs and WAN links. |
| **2** | **Clock Skew Rejects Valid X.509 Certificates After Power Outage** | Printers stored unplugged on a shelf for 60 days lose RTC time, causing EAP-TLS to reject the RADIUS server certificate as "Not Yet Valid." | Brady includes a long-life coin-cell RTC backup AND a secure bootstrap fallback: if RTC is lost, the printer permits pre-auth NTP sync on the staging/remediation VLAN or validates against the firmware's monotonic build timestamp floor before completing full NTP sync. |
| **3** | **MAC Randomization Triggers Cisco ISE Quarantine** | Modern Linux NetworkManager stacks enable Wi-Fi MAC randomization by default, breaking ISE `Calling-Station-ID` to Certificate SAN bindings. | `mac_addr=0` is hard-enforced in Mode 1 and Mode 2 Enterprise profiles, guaranteeing that only the burned-in Ezurio IEEE OUI MAC is ever transmitted. |
| **4** | **Silent Certificate Expiration Halts the Production Line** | Printers fail silently on Day 366 when their 1-year EAP-TLS certificate expires. | Brady's on-device SCEP/EST daemon automatically attempts renewal at **80% lifetime (Day 292)** with exponential backoff, and emits `RFC 5424 Syslog-TLS` + `SNMPv3` + Touchscreen warnings at **30, 14, and 7 days** prior to expiration if the SCEP server is unreachable. |
| **5** | **Captive Portal / WebAuth Deadlock** | If a printer is accidentally placed on a Guest/BYOD SSID or fails 802.1X into a WebAuth VLAN, it hangs forever waiting for a browser click. | Brady disables HTTP captive-portal auto-detection probes (`ConnectivityCheck` off in Mode 1) and raises an immediate local Touchscreen diagnostic code (`ERR-NAC-8021X-REJECT: Check RADIUS / Cert`) plus a Syslog event. |

---

## Glossary of A&D, Network Admission, STIG, & Printer Security Terms

| Term / Acronym | Full Name | Technical & Regulatory Definition in the Context of Brady Benchtop Printers |
| :--- | :--- | :--- |
| **802.11w (PMF)** | **IEEE 802.11w Protected Management Frames** | Wi-Fi standard that cryptographically protects unicast and broadcast 802.11 management frames (such as Deauthentication and Disassociation) using BIP-GMAC/CMAC, preventing Evil Twin AP spoofing and wireless Denial-of-Service (DoS) attacks (`EN 18031-1 [RLM-1]`, DISA WLAN STIG). |
| **802.1X (`EAPOL`)** | **IEEE 802.1X Port-Based Network Access Control** | Layer-2 authentication framework (using EtherType `0x888E` EAP over LAN) that blocks all IP network traffic on a wired switch port (`eth0`) or wireless SSID (`wlan0`) until the printer's identity is mutually verified by an enterprise RADIUS server. |
| **ACAS / Nessus** | **Assured Compliance Assessment Solution** | The DoD-mandated vulnerability scanning suite (built on Tenable Nessus) used by A&D ISSMs to probe endpoints across all 65,535 TCP/UDP ports for open cleartext services, weak TLS ciphers, default SNMP strings, and known CVEs. |
| **AEAD** | **Authenticated Encryption with Associated Data** | Modern cipher modes (such as `AES-256-GCM` and `CHACHA20-POLY1305`) that simultaneously guarantee confidentiality and integrity, required under `EN 18031-1 [CRY-1]` and FIPS 140-3 TLS 1.2/1.3 profiles. |
| **BPL / ZPL** | **Brady Print Language / Zebra Programming Language** | Page description and command languages used to render industrial barcode labels. In hardened Mode 1, print streams are strictly isolated from administrative control-plane commands. |
| **CAT I / CAT II / CAT III** | **DISA STIG Severity Categories** | Defense Information Systems Agency vulnerability classifications: **CAT I (High)** = immediate network admission blocker allowing direct compromise (e.g., default passwords `V-6781`, missing EAP-TLS/FIPS); **CAT II (Medium)** = significant exposure (e.g., open legacy ports `V-97711`, unencrypted logs `V-6797`); **CAT III (Low)** = defense-in-depth finding. |
| **CMMC 2.0** | **Cybersecurity Maturity Model Certification 2.0** | DoD verification framework (codified in `32 CFR Part 170` and `DFARS 252.204-7012/7021`) requiring defense contractors at **Level 2** to implement all 110 security controls in **NIST SP 800-171** across any asset that processes Controlled Unclassified Information (CUI). |
| **CMVP** | **Cryptographic Module Validation Program** | Joint NIST and CSEC program that validates cryptographic software/hardware modules against **FIPS 140-3** standards (e.g., Ezurio Summit Linux FIPS Core Crypto Module Certificates `#5090` and `#5054`). |
| **CNSA (Suite B 192-Bit)** | **Commercial National Security Algorithm Suite** | NSA high-assurance cryptographic suite embedded in **WPA3-Enterprise 192-bit mode**, mandating `ECDSA-P384`, `ECDHE-P384`, `SHA-384`, `AES-256-GCMP`, and `BIP-GMAC-256`. |
| **CUI** | **Controlled Unclassified Information** | Sensitive federal/defense technical data—including `MIL-STD-130` Unique Item Identifiers (UID), weapon system serial numbers, and ITAR/EAR assembly labels—that requires FIPS-validated encryption in transit and immediate volatile RAM sanitization (`explicit_bzero`) after printing. |
| **DACL & TrustSec SGT** | **Downloadable Access Control List & Security Group Tag** | Cisco ISE microsegmentation controls pushed dynamically to wireless controllers/switches upon successful 802.1X authentication to restrict a printer strictly to authorized print (`631`/`9143`) and management (`443`/`9243`) ports. |
| **DISA STIG** | **Defense Information Systems Agency Security Technical Implementation Guide** | Configuration hardening standards mandated for DoD and defense contractor networks, specifically the **DISA Multifunction Device (MFD) & Network Printer STIG** and the **DISA Wireless LAN (WLAN) STIG**. |
| **DoDI 8420.01** | **DoD Instruction 8420.01 (Commercial Wireless Devices, Services, and Technologies)** | DoD policy governing wireless transmitters in defense facilities; prohibits unauthorized RF transmitters inside collateral classified or SCIF-adjacent areas—directly motivating Brady's **pluggable, zero-tool removable Ezurio USB Wi-Fi Dongle**. |
| **DoDI 8551.01 (PPSM)** | **Ports, Protocols, and Services Management** | DoD instruction requiring every network-connected device to document and justify all open TCP/UDP ports and protocols (`TCP 443`, `631`, `9143`, `9243`, `6514`, `UDP 123`) while explicitly closing/zeroing unused listeners (`9100`, `6101`, `9200`, `9300`). |
| **EAP-TLS** | **Extensible Authentication Protocol — Transport Layer Security (RFC 5216)** | The gold-standard 802.1X authentication method required by DoD and Lockheed Martin wireless networks, using mutual X.509 digital certificates on both the printer client and the RADIUS server rather than passwords. |
| **IPPS (`TCP 631`)** | **Internet Printing Protocol over HTTPS/TLS** | Modern standard for encrypted, authenticated print job transmission over `TCP 631`, replacing cleartext JetDirect (`TCP 9100`) and Line Printer Daemon (`TCP 515`) in CUI manufacturing enclaves. |
| **ISSM / ISSO** | **Information System Security Manager / Officer** | The designated defense cybersecurity authority at a prime contractor (e.g., Lockheed Martin, RTX, Northrop Grumman) who must sign off on the printer's PPSM table, STIG checklist, and FIPS 140-3 posture before granting an Authority to Operate (ATO) or network admission. |
| **MIL-STD-130 (IUID / UII)** | **DoD Standard Practice: Identification Marking of U.S. Military Property** | Defense standard governing permanent Data Matrix ECC 200 barcode labels applied to military hardware and components, frequently containing CUI traceability payloads printed on Brady benchtop systems. |
| **NAC** | **Network Access Control** | Enterprise security enforcement platforms—primarily **Cisco Identity Services Engine (ISE)**, **HPE Aruba ClearPass Policy Manager (CPPM)**, and **Forescout**—that authenticate 802.1X credentials, profile endpoint identity (DHCP Option 60 / MAC OUI), and assign VLANs/DACLs. |
| **NDES / SCEP / EST** | **Network Device Enrollment Service / Simple Certificate Enrollment Protocol (RFC 8894) / Enrollment over Secure Transport (RFC 7030)** | Automated PKI protocols that allow the Brady benchtop printer to enroll and auto-renew its 802.1X X.509 client certificate directly against Microsoft Active Directory Certificate Services (AD CS) or Cisco ISE without manual USB certificate swaps. |
| **NIST CSF 2.0** | **NIST Cybersecurity Framework 2.0** | Six-pillar enterprise cybersecurity governance model (**`Govern`**, **`Identify`**, **`Protect`**, **`Detect`**, **`Respond`**, **`Recover`**) used by federal agencies and industrial enterprises to evaluate endpoint security capabilities from posture assessment (`Identify`) to secure decommissioning (`Respond`). |
| **NIST SP 800-88 Rev 1** | **Guidelines for Media Sanitization** | Federal standard defining **Clear**, **Purge** (including Cryptographic Erase of encryption keys), and **Destroy** methods for sanitizing non-volatile flash memory prior to relocating, servicing, or retiring an industrial printer. |
| **`NRD` Files** | **Zebra Proprietary Certificate File Format (`.NRD`)** | Proprietary wrapper format (`WIFI_CERT.NRD`, `WIFI_KEY.NRD`, `WIFI_CA.NRD`) required by Zebra Link-OS printers for 802.1X certificates; eliminated by Brady's native support for standard X.509 `.PEM`, `.DER`, and `.P12`/`.PFX` files. |
| **PPME** | **Zebra Printer Profile Manager Enterprise** | Add-on Windows server software required by Zebra to automate SCEP certificate renewals and bulk PrintSecure profiling; superseded in Brady's architecture by an on-device SCEP/EST client and standard `TCP 9243` JSON-TLS API. |
| **Protected Mode (`device.protected_mode`)** | **Control-Plane Configuration Lock** | Security state that blocks unauthenticated in-band command streams (`! U1 setvar`, password modifications, factory resets) from altering printer settings while still permitting read-only posture auditing (`getvar` / `GET_SECURITY_POSTURE`). |
| **`sdcsupp` (Summit Supplicant)** | **Ezurio Summit 802.1X Wireless Supplicant** | Defense-grade wireless authentication daemon developed by Ezurio for `Sterling-LWB5+` and `Summit 60` radios, supporting FIPS 140-3 Level 1 host cryptography (`swcrypto=1`), EAP-TLS, PEAP, EAP-TTLS, EAP-FAST, and WPA3-Enterprise 192-bit mode. |
| **SGD (`! U1 setvar` / `getvar`)** | **Zebra Set-Get-Do Printer Administration Commands** | Line-oriented command syntax used by Zebra printers to set (`setvar`), query (`getvar`), or execute (`do`) device parameters over raw or TLS sockets (`TCP 9100`, `9143`, `9200`, `9243`). |
| **Syslog-TLS (`TCP 6514`)** | **RFC 5424 / RFC 5425 Syslog over Transport Layer Security** | Standardized encrypted audit logging protocol that streams real-time printer security events (logins, RBAC changes, 802.1X handshakes, USB hotplugs, firmware updates) over mutual TLS (`TCP 6514`) to enterprise SIEMs (Splunk, QRadar, Microsoft Sentinel). |
| **USB `VID:PID` Whitelisting** | **USB Vendor ID & Product ID Kernel Authorization** | Linux kernel (`udev` / USBGuard) defense control that permits only cryptographically verified Ezurio Wi-Fi Dongle hardware IDs (`04B4:BD29`, `1286:204E`) to bind to the USB host bus while blocking unauthorized USB flash drives (`usb-storage`) and rogue HID keyboards (BadUSB). |
| **ZBI (`zbi.enable`)** | **Zebra Basic Interpreter** | On-printer scripting runtime that executes custom BASIC programs directly on the printer OS and can bind to raw network ports (`capture.channel1.port`); disabled/excluded in hardened A&D environments to prevent living-off-the-land persistence. |
