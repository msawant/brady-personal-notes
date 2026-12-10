# Phase 2 Executed Research Report & Zebra SGD Crosswalk: Leveraging Zebra PrintSecure Collateral & SGD/ZPL Provisioning Telemetry

**Objective:** Execute and document the comprehensive technical, architectural, and commercial teardown across the **Zebra Government Security E-Book (11/2025)**, **9 Measures PrintSecure Infographic**, **Enterprise Thermal Printer Security White Paper**, **Link-OS PrintSecure Printer Administration Guide**, and the **Raw ZPL / SGD (`! U1 setvar`/`getvar`) Configuration Script**—translating every finding into actionable Brady Benchtop Printer + Ezurio Wi-Fi Dongle engineering specifications and a complete **39-Command Zebra SGD $\leftrightarrow$ Brady Security Parameter Crosswalk**.  
**Status:** Phase 2 Research Complete (All 4 Tracks `P2-1` through `P2-4` Executed & Integrated into Master 40-Requirement MRD/PRD Spec)  
**Last Updated:** 2026-12-09  

---

## 1. Forensic Analysis: What the Zebra Artifacts & Raw Script Reveal

By inspecting both the **marketing collateral** and the **raw ZPL/SGD (`! U1 setvar` / `! U1 getvar`) script**, we uncover **how Zebra implements PrintSecure under the hood** and where architectural gaps exist that Brady can exploit to build a superior, defense-grade benchtop printer security architecture:

### A. Forensic Breakdown of the Raw ZPL & SGD (`! U1 setvar` / `getvar`) Script
The user-supplied capture is an automated **Zebra Setup Utilities (ZSU) / Printer Profile Manager Enterprise (PPME) Security Assessment & Hardening Script** executing three distinct phases (**Phase I: Baseline Lockdown & Factory Network Reset** $\rightarrow$ **Phase II: Live Posture Audit via `getvar`** $\rightarrow$ **Phase III: Selective Hardened Re-Enablement & Reboot**):

1. **In-Band Command-Stream Provisioning vs. Control-Plane Separation:**
   - `^XA ^KP9945 ^JUS ^XZ` sets the front-panel LCD password to `9945` (`^KP9945`) and saves current settings to non-volatile memory (`^JUS`), while `^XA ^JUF ^XZ` resets the network print server configuration to factory defaults (`^JUF`).
   - `! U1 setvar "..." "..."` and `! U1 getvar "..."` (Set-Get-Do) toggle and audit every network service (`http`, `https`, `ftp`, `lpd`, `udp`, `smtp`, `snmp`, `pop3`, `ntp`), radio (`bluetooth.enable`, `wlan.enable`, `wlan.8021x.enable`, `internal_wired.enable`), and TCP listener (`9100`, `6101`, `9200`, `9300`, `9143`, `9243`).
   - **Critical Architectural Vulnerability in Unprotected In-Band Scripting:** If administrative commands (`! U1 setvar`, `^KP`, `^JUF`) are accepted in-band over unauthenticated raw print ports (`TCP 9100` or `TCP 6101`), any user, compromised workstation, or rogue script with print permissions can silently disable HTTPS, re-enable Telnet/FTP, open wireless radios, or brick the printer—unless **Protected Mode (`device.protected_mode`)** is enforced to cryptographically separate the **Print Data Plane** from the **Security Control Plane**.
2. **Domain-Specific Printer Attack Surfaces Exposed in the Script:**
   - **Multi-Port Raw & JSON Listeners:** Beyond standard Raw Port `9100` (`ip.port`), Link-OS exposes an alternate raw print port `6101` (`ip.port_alternate`), a cleartext JSON configuration port `9200` (`ip.port_json_config`), a single-connection raw port `9300` (`ip.port_single_conn`), a TLS raw print port `9143` (`ip.tls.port`), and a TLS JSON configuration port `9243` (`ip.tls.port_json_config`). Notably, Link-OS requires setting unused port numbers explicitly to `"0"` (`! U1 setvar "ip.port_alternate" "0"`) to close the underlying TCP socket listener.
   - **USB Auto-Mirroring (`usb.mirror.enable`):** Allows a printer to automatically execute scripts, clone configurations, or flash firmware upon inserting a USB flash drive containing `/Zebra/commands` or `/Zebra/appl`. In an Aerospace & Defense (A&D) facility, an active auto-executing USB mirror daemon represents a severe Stuxnet/BadUSB insider threat vector.
   - **On-Printer Scripting & Diagnostic Capture (`zbi.enable`, `device.xml.enable`, `capture.channel1.port`):** Zebra Basic Interpreter (`zbi.enable`) executes custom BASIC code directly on the printer OS and can bind to raw TCP sockets (`capture.channel1.port` intercepts and mirrors incoming print streams—a major CUI exfiltration risk if enabled by an attacker).
   - **On-Device Ingress IP Whitelisting (`ip.firewall.whitelist_in`):** Host-based ingress firewall parameter accepting comma-separated IPs/CIDR ranges so only authorized MES/ERP or Brady Workstation print servers can connect.
   - **Outbound Cloud WebSocket Tunnels (`weblink.cloud_connect.enable`, `weblink.zebra_connector.enable`):** Persistent outbound HTTPS/WebSocket connections that bypass inbound enterprise firewalls—which must be strictly and deterministically disabled in **Mode 1 (Zero-Egress Air-Gapped A&D Mode)**.

### B. Synthesis of the 3 Zebra PrintSecure Collateral Documents
1. **NIST Cybersecurity Framework (CSF) Alignment:** Zebra maps its **9 PrintSecure Measures** directly to NIST CSF functions (`Identify`, `Protect`, `Detect`, `Respond`, `Recover`), giving federal and enterprise CISOs an immediately recognizable governance structure.
2. **Built-In "Security Assessment Wizard" (Automated Posture Scoring):** Included in *Zebra Setup Utilities* and *PPME*, this wizard executes the `! U1 getvar` queries seen in the script, grades the printer's live posture against security best practices, flags Red/Yellow/Green risks, and outputs the automated `! U1 setvar` remediation script.
3. **Onsite-Gated "Simplified Printer Decommissioning" (`~PM` Command):** Wipes user files, certificates, and network configs when relocating or retiring a printer, gated by physical USB connection and serial-number verification (`~PM<serial_number>,<wipe_passes>`) to prevent remote denial-of-service mass-wiping.
4. **Fleet Refresh & Contract Vehicle Strategy (Page 7 of Government E-Book):** Positions End-of-Service (EOS) legacy printers as unpatchable cyber liabilities to drive hardware refresh cycles into modern Link-OS v6.7+ FIPS/TAA models.

```mermaid
flowchart TD
    Input["New Reference Artifacts:<br>1. Zebra Gov Security E-Book (11/2025)<br>2. 9 Measures PrintSecure Infographic<br>3. Enterprise Printer Security White Paper<br>4. Raw ZPL & SGD (! U1 setvar/getvar) Script"]

    Input --> T1["Track P2-1: SGD Command & Protected Mode<br>Control-Plane Security Teardown"]
    Input --> T2["Track P2-2: 39-Command Zebra SGD to Brady<br>Security Parameter Crosswalk"]
    Input --> T3["Track P2-3: Security Assessment Wizard &<br>Secure Decommissioning (NIST 800-88) Design"]
    Input --> T4["Track P2-4: NIST CSF 2.0 Framing &<br>Brady Legacy-to-Modern Fleet Upgrade Matrix"]

    T1 --> Out["Completed Phase 2 Deliverables:<br>• Master MRD/PRD Spec Expanded (32 -> 40 Reqs)<br>• 39-Command Zebra SGD <-> Brady JSON Crosswalk<br>• Brady Security Assessment Wizard & NIST 800-88 Spec<br>• Brady Benchtop Legacy-to-Modern Upgrade Matrix"]
    T2 --> Out
    T3 --> Out
    T4 --> Out
```

---

## 2. Track P2-1 Deep-Dive: Protocol-Level Analysis of `Protected Mode`, `OS Download Control`, & Control-Plane Isolation

### 2.1 How Zebra Link-OS Implements `device.protected_mode` & `OS Download Control`
In historical thermal printers, the raw print channel (`TCP 9100`) serves as both the **Print Data Plane** (receiving label bitmaps/barcodes) and the **Management Control Plane** (processing in-band ZPL configuration commands like `^KP`, `^JUS`, `^JUF` and SGD `! U1 setvar` commands).

According to the *Zebra Link-OS PrintSecure Printer Administration Guide*:
1. **Unprotected Mode (`device.protected_mode = "off"`):**
   - Any host capable of reaching TCP Port `9100`, `6101`, or `9200` (cleartext JSON) can execute `! U1 setvar` commands without authentication.
   - Even if an administrator sets an LCD front-panel password (`^XA ^KP9945 ^JUS ^XZ`), `^KP` only locks the physical keys on the printer screen—it does **not** authenticate network `! U1 setvar` commands! Furthermore, `^KP` transmits the 4-digit numeric PIN (`9945`) in **plaintext** inside the ZPL stream.
2. **Protected Mode (`device.protected_mode = "on"`):**
   - Once enabled, the printer blocks unauthenticated `! U1 setvar` and ZPL state-changing commands across all ports (`9100`, `6101`, `9200`, `9143`, `9243`, USB, Bluetooth).
   - **Read-Only Audit Exemption (`getvar`):** Critically, Protected Mode still allows `! U1 getvar` (and JSON read queries) to execute so monitoring tools (like the Security Assessment Wizard or SIEM collectors) can audit the printer's security posture without needing to embed high-privilege admin credentials in polling scripts.
   - **Authenticated JSON Wrapper for Authorized Changes:** To modify a protected setting or trigger a firmware update when `device.protected_mode` is `"on"`, the administrator must send a JSON-formatted `protect` wrapper containing administrative credentials (over TLS Port `9243` or `9143`):
     ```json
     {
       "protect": {
         "authentication": {
           "username": "admin",
           "password": "<admin_password>",
           "type": "basic"
         },
         "operation": "setup",
         "setup": {
           "ip.ftp.enable": "off",
           "ip.firewall.whitelist_in": "10.20.30.0/24"
         }
       }
     }
     ```
3. **OS Download Control (`device.allow_firmware_downloads`):**
   - Controls whether the printer accepts incoming OS/firmware files (`.zpl` firmware wrappers).
   - Setting `! U1 setvar "device.allow_firmware_downloads" "no"` blocks unauthorized firmware flashing over print ports.
   - When an administrator legitimately needs to patch the printer, they send a one-time authenticated JSON token (`"operation": "allow-next-firmware-download"`). The printer accepts **only the single next incoming signed firmware image** and automatically reverts `device.allow_firmware_downloads` back to `"no"` immediately after flashing—preventing a window of exposure if a script fails to re-lock the setting.

### 2.2 Brady's Architectural Superiority: Strict Data-Plane vs. Control-Plane Separation (`CYB-PRO-01` & `CYB-PRO-02`)
While Zebra had to bolt `device.protected_mode` onto legacy in-band ZPL/SGD streams for backward compatibility with 20-year-old warehouse scripts, **Brady Benchtop Printers (`i7500`, `i5300`, `i4311`, `S3700`)** enforce a clean, modern security architecture while supporting seamless programmatic fleet automation:

```mermaid
sequenceDiagram
    participant MES as Print Client / MES Server
    participant Admin as IT Admin / BWS Wizard / SIEM
    participant DataPlane as Print Data Plane<br>(IPPS 631 / Raw-TLS 9143 / Raw 9100)
    participant Parser as Strict Print Job Parser<br>(Volatile RAM Only)
    participant CtrlPlane as Authenticated Security Control Plane<br>(HTTPS REST 443 / TLS-JSON 9243)
    participant Crypto as Hardware Root of Trust &<br>Protected Config Store

    MES->>DataPlane: Send Print Job (BPL / ZPL / PDF / IJP)
    DataPlane->>Parser: Strip/Reject In-Band Admin Commands (^KP, ^JUF, setvar, FW flash)
    Parser-->>MES: Render Label in mlock() RAM & Zeroize Post-Job

    Admin->>CtrlPlane: Unauthenticated GET /api/v1/security/posture (or TLS 9243 getvar)
    CtrlPlane-->>Admin: Return Sanitized Read-Only Posture JSON (Zero Secrets/Keys)

    Admin->>CtrlPlane: Authenticated PATCH /api/v1/security/config (mTLS / Bearer Token)
    CtrlPlane->>Crypto: Verify Admin RBAC + One-Time Firmware Window ("allow_next_fw_update")
    Crypto-->>Admin: Apply Config & Emit RFC 5424 Syslog-TLS Audit Event
```

1. **Zero In-Band Unauthenticated State Mutation (`system.security.protected_mode = true` by Default):**
   - Unlike legacy printers where Protected Mode had to be manually turned on (`device.protected_mode`), Brady ships with **Protected Mode permanently active as the baseline architecture** (satisfying **EU RED `EN 18031-1 [ACM-1]`** and **`OJEU Decision (EU) 2025/138`**).
   - Unauthenticated print sockets (`TCP 9100`, `Raw-TLS 9143`, and `IPPS 631` print queues) operate in **Strict Data-Plane Mode**: the print parser renders label templates and barcodes in volatile DRAM (`mlock()`) and **drops/ignores all administrative configuration commands, password changes (`^KP`), factory resets (`^JUF`), and firmware payloads** sent inside a print job stream, logging an `RFC 5424 Syslog-TLS` security warning if an in-band admin command is attempted.
2. **Encrypted Control Plane with Ephemeral Firmware Unlock (`CYB-PRO-01` & `CYB-PRO-02`):**
   - All administrative state changes (`setvar` equivalents) and firmware updates must traverse the **Authenticated Security Control Plane** (`HTTPS REST API` on `TCP 443` or `TLS JSON Config Socket` on `TCP 9243`) authenticated via `Argon2id`-backed Admin Bearer Token, `RBAC`, or mutual X.509 certificate (`mTLS`), never plaintext ZPL PINs.
   - Brady implements `system.firmware.download_control = "locked_except_authenticated_window"`, requiring an explicit authenticated `allow-next-firmware-download` transaction (with a 15-minute auto-expiring timer) before the bootloader/updater will accept even a validly signed firmware bundle.

---

## 3. Track P2-2 Deep-Dive: Complete 39-Command Zebra SGD (`! U1 setvar`) $\leftrightarrow$ Brady Security Parameter Crosswalk

The table below provides a **100% complete forensic mapping** of all **36 ZPL & SGD commands** found in the user's attached Zebra configuration script—plus **3 essential PrintSecure lifecycle commands** (`device.protected_mode`, `device.allow_firmware_downloads`, and `~PM`)—cross-walked directly to **Brady's Standardized JSON/REST Configuration Schema**, **Tier 1 Commercial Default**, and **Tier 2 A&D (Mode 1 Hardened) Value**:

| # | Zebra ZPL / SGD Command in Script | Script Value(s) Observed | What It Does in Zebra Link-OS | Security Risk if Misconfigured | Target Brady JSON / REST Config Parameter | Brady Tier 1 Default (EU RED / Commercial) | Brady Tier 2 A&D Hardened (Mode 1 Air-Gapped) | Mapped Brady Req ID |
| :-: | :--- | :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **1** | `^XA ^KP9945 ^XZ` | `9945` | Sets the 4-digit numeric password (`9945`) for the physical front-panel LCD menu. | **High:** Transmits a weak 4-digit PIN in **cleartext** inside the ZPL stream; does not lock network `setvar` access unless Protected Mode is enabled. | `auth.local_ui.operator_lock_policy` & `auth.admin.password_hash` | Unique $\ge 12$-char factory password (`Argon2id`) | RBAC Operator Lock + Admin Password / Badge Auth | `CYB-ACC-01` / `CYB-ACC-03` |
| **2** | `^XA ^JUS ^XZ` | N/A | Saves current ZPL parser and printer settings to non-volatile flash memory. | **Medium:** If allowed in-band on Port `9100`, an attacker can persist malicious parser modifications across reboots. | `system.config.commit` (Authenticated `POST /api/v1/config/commit`) | Blocked on Port `9100`; Admin Auth Required | Blocked on Port `9100`; Admin Auth Required | `CYB-PRO-01` |
| **3** | `^XA ^JUF ^XZ` | N/A | Resets the printer's network configuration to factory defaults. | **Critical (DoS / Security Bypass):** If accepted over Port `9100`, any network host can wipe the printer's static IP, VLAN, and firewall settings remotely. | `network.config.factory_reset` (Blocked on print ports) | Blocked on print ports; Admin Auth Required | Blocked on print ports; Admin + Physical Confirm | `CYB-PRO-01` |
| **4** | `ip.http.enable` | `"off"` $\rightarrow$ `"on"` | Enables/disables the unencrypted HTTP (`TCP 80`) administrative web server. | **Critical (`STIG V-6801`):** Cleartext HTTP exposes admin credentials and session cookies to passive network sniffing. *(Note: The sample script re-enabled `"on"` at the end, which is a STIG violation!)* | `network.services.http.enabled` | `false` (`"off"` — Redirects to HTTPS `443`) | `false` (`"off"` — Socket closed permanently) | `CYB-ACC-04` |
| **5** | `ip.https.enable` | `"off"` $\rightarrow$ `"on"` | Enables/disables the TLS-encrypted HTTPS (`TCP 443`) administrative web server. | **Medium:** If enabled with weak TLS 1.0/1.1 ciphers or untrusted self-signed certs without SCEP, scanners flag TLS vulnerabilities. | `network.services.https.enabled` | `true` (`TLS 1.3 / 1.2 AEAD only`) | `true` (`TLS 1.3 / FIPS 140-3` + Enterprise X.509) | `CYB-ACC-04` / `CYB-CRY-01` |
| **6** | `ip.ftp.enable` | `"off"` | Enables/disables the legacy File Transfer Protocol (`TCP 21`) server for file/firmware uploads. | **Critical (`STIG V-6777`):** FTP transmits usernames, passwords, and label files in cleartext. | `network.services.ftp.enabled` | `false` (Removed from production build) | `false` (Removed from production build) | `CYB-ACC-04` |
| **7** | `ip.lpd.enable` | `"off"` | Enables/disables the legacy Line Printer Daemon (`TCP 515`) spooler service. | **High (`STIG V-6777`):** Unauthenticated, unencrypted legacy UNIX print protocol prone to buffer overflows and job spoofing. | `network.services.lpd.enabled` | `false` (`"off"` by default) | `false` (`"off"` — Permanently disabled) | `CYB-ACC-04` |
| **8** | `ip.udp.enable` | `"off"` $\rightarrow$ `"on"` | Enables/disables Zebra's proprietary UDP discovery and status query listener (`UDP 4201`). | **High:** Allows unauthenticated network discovery sweeps and reflection/amplification reconnaissance across factory subnets. | `network.discovery.udp_broadcast.enabled` | `false` (Local subnet discovery optional) | `false` (`"off"` in Zero-Egress Mode 1) | `CYB-MOD-01` / `CYB-ACC-04` |
| **9** | `ip.smtp.enable` | `"off"` | Enables/disables the Simple Mail Transfer Protocol (`TCP 25`) client for emailing printer alerts. | **Medium:** Legacy SMTP lacks TLS enforcement and can be abused as an internal spam/phishing relay if compromised. | `network.services.smtp_client.enabled` | `false` (`"off"`) | `false` (`"off"` — Use `Syslog-TLS 6514` instead) | `CYB-ACC-04` |
| **10** | `ip.snmp.enable` | `"off"` $\rightarrow$ `"on"` | Enables/disables the Simple Network Management Protocol (`UDP 161`) agent. | **Critical (`STIG V-6805`):** In Link-OS, enabling `ip.snmp.enable` defaults to `SNMPv1/v2c` with public/private community strings unless v3 is explicitly hardened. | `network.services.snmp.mode` (`"off"`, `"v3_authpriv"`) | `"off"` (No `v1/v2c` default strings) | `"v3_authpriv"` (`SHA-256` + `AES-128` only) or `"off"` | `CYB-ACC-04` / `CYB-LOG-01` |
| **11** | `ip.pop3.enable` | `"off"` | Enables/disables POP3 (`TCP 110`) polling for fetching print jobs via email. | **High:** Polls external/internal mail servers in cleartext; creates an unauthorized command-and-control channel. | `network.services.pop3_client.enabled` | `false` (Not supported / removed) | `false` (Not supported / removed) | `CYB-ACC-04` |
| **12** | `ip.ntp.enable` | `"off"` | Enables/disables Network Time Protocol (`UDP 123`) clock synchronization. | **High (`STIG V-6799`):** *Disabling* NTP (`"off"` in the sample script!) causes RTC drift, breaking `802.1X EAP-TLS` certificate validation and invalidating SIEM `Syslog-TLS` timestamps! | `network.time.ntp.enabled` & `network.time.ntp.servers` | `true` (Local DHCP / Configured NTP) | `true` (Local Subnet Authenticated NTP / NTS Required) | `CYB-LOG-02` |
| **13** | `device.prompted_network_reset` | `"yes"` | Reinitializes the wired and wireless network stack (equivalent to ZPL `~WR`) so staged IP/port changes take effect without a full mechanical reboot. | **Medium:** If executable without auth, an attacker can repeatedly bounce `wlan0`/`eth0` in a loop (network DoS). | `network.stack.restart` (`POST /api/v1/network/restart`) | Admin Auth Required | Admin Auth Required | `CYB-PRO-01` |
| **14** | `ip.port` | `"9100"` | Sets the primary raw TCP print listener port (standard JetDirect/Raw ZPL port `9100`). | **High (`STIG V-97711`):** Transmits CUI label data in cleartext and historically accepts unauthenticated in-band `setvar` commands. | `network.ports.raw_print_primary` | `9100` (Strict Data-Plane Only; zero admin commands) | `0` (Disabled in Mode 1; use `IPPS 631` or `Raw-TLS 9143`) | `CYB-DAT-01` / `CYB-SRF-01` |
| **15** | `ip.port_alternate` | `"6101"` | Sets Zebra's secondary/alternate raw TCP print listener port (`6101`). | **High:** Forgotten secondary raw port (`6101`) frequently missed by IT firewall admins who only block Port `9100`. | `network.ports.raw_print_alternate` | `0` (Disabled by default) | `0` (Disabled permanently; socket closed) | `CYB-SRF-01` |
| **16** | `ip.port_json_config` | `"9200"` | Sets the TCP port (`9200`) for **unencrypted (cleartext)** JSON configuration queries and updates. | **Critical:** Exposes a cleartext programmatic management socket on `TCP 9200`; if Protected Mode is used with Basic Auth over `9200`, credentials are sent in plaintext! | `network.ports.cleartext_json_config` | `0` (Disabled — Cleartext JSON config prohibited) | `0` (Disabled — Only TLS Port `9243` / `443` permitted) | `CYB-PRO-02` / `CYB-SRF-01` |
| **17** | `ip.port_single_conn` | `"9300"` | Sets the single-connection raw TCP print listener port (`9300`). | **Medium:** Third redundant unencrypted raw print port (`9300`) expanding the `nmap` attack surface unnecessarily. | `network.ports.raw_print_single_conn` | `0` (Disabled by default) | `0` (Disabled permanently) | `CYB-SRF-01` |
| **18** | `ip.tls.port` | `"9143"` | Sets the TCP port (`9143`) for **Raw Print Language over TLS** (encrypted raw printing). | **Low (Positive Control):** Must enforce TLS 1.2/1.3 AEAD ciphers and valid X.509 server certificates. | `network.ports.raw_tls_print` | `9143` (Enabled with TLS 1.2/1.3) | `9143` (Enabled with FIPS 140-3 TLS + IP Allowlist) | `CYB-DAT-01` |
| **19** | `ip.tls.port_json_config` | `"9243"` | Sets the TCP port (`9243`) for **TLS-Encrypted JSON Configuration & Posture Auditing**. | **Low (Positive Control):** Primary secure programmatic control channel; must enforce strong auth for writes (`setvar`) and rate limiting. | `network.ports.tls_json_config` | `9243` (Enabled — TLS 1.2/1.3 Authenticated API) | `9243` (Enabled — mTLS / Admin Token + IP Allowlist) | `CYB-PRO-02` |
| **20** | `ip.tls.enable` | `"on"` | Master toggle enabling TLS encryption for Raw-TLS (`9143`) and TLS-JSON (`9243`) sockets. | **Critical:** If set to `"off"`, encrypted raw printing (`9143`) and encrypted JSON management (`9243`) shut down. | `network.tls.enabled` | `true` (`"on"` — Mandatory) | `true` (`"on"` — Locked in FIPS 140-3 Mode) | `CYB-CRY-01` / `CYB-DAT-01` |
| **21** | `bluetooth.enable` | `"off"` | Master toggle enabling/disabling the Bluetooth radio controller. | **High (`STIG` / `DoDI 8420.01`):** Active Bluetooth in an A&D facility violates RF emission policies and exposes short-range pairing vectors. | `radio.bluetooth.enabled` | `false` (`btusb` module blacklisted by default) | `false` (Hardware/Kernel `udev` & `btusb` lockout) | `CYB-MOD-05` |
| **22** | `bluetooth.discoverable` | `"off"` | Controls whether the printer broadcasts its Bluetooth name/MAC in inquiry scan mode. | **High:** Discoverable Bluetooth allows unauthorized smartphones/laptops to enumerate and attempt pairing with shop-floor printers. | `radio.bluetooth.discoverable` | `false` (`"off"`) | `false` (`"off"`) | `CYB-MOD-05` |
| **23** | `bluetooth.le.contoller_mode` *(and `controller_mode`)* |Queried in `getvar` *(Note Zebra typo in ZSU script)* | Selects Bluetooth stack mode: `"both"`, `"classic"`, or `"le"` (Bluetooth Low Energy). *(Note: Zebra's own ZSU script contains a spelling typo `contoller_mode` missing the 'r'!)* | **Medium:** Even if Classic Bluetooth is off, an active BLE controller (`"le"` or `"both"`) can emit BLE beacons prohibited in classified bays. | `radio.bluetooth.controller_mode` | `"disabled"` (Both BR/EDR and BLE off) | `"disabled"` (USB interface `04b4:640c` deauthorized) | `CYB-MOD-05` |
| **24** | `usb.host.lock_out` | Queried in `getvar` | Disables the physical USB Host (Type-A) port to block USB thumb drives, keyboards, and scanners. | **Critical:** A binary `"on"`/`"off"` lockout in Zebra breaks USB accessories if enabled, or leaves mass storage wide open if `"off"`. Brady's `VID:PID` whitelist is far superior! | `hardware.usb_host.policy` (`"strict_vid_pid_whitelist"`) | `"allow_hid_and_dongle_no_autorun"` | `"strict_vid_pid_whitelist"` (Only Ezurio Wi-Fi `VID:PID` allowed; `usb-storage` blocked) | `CYB-MOD-04` |
| **25** | `internal_wired.enable` | Queried in `getvar` | Enables/disables the internal RJ-45 Ethernet (`eth0`) network interface. | **Medium:** Dual-homed printers (`eth0` + `wlan0` active simultaneously) risk bridging VLANs unless IP forwarding is disabled in the kernel. | `network.interfaces.eth0.enabled` & `net.ipv4.ip_forward=0` | `true` (`ip_forward=0` enforced in kernel) | Configurable per interface (`ip_forward=0` locked) | `CYB-NET-06` |
| **26** | `wlan.enable` | `"off"` $\rightarrow$ `"on"` | Master toggle enabling/disabling the Wi-Fi (`wlan0`) wireless interface. | **Medium:** Must automatically de-initialize if the external Ezurio USB Wi-Fi dongle is unplugged for SCIF admission. | `radio.wlan.enabled` | `true` (When Ezurio USB Dongle inserted) | `true` (Or `false` / Physically unplugged in SCIF bays) | `CYB-MOD-03` |
| **27** | `wlan.8021x.enable` | `"off"` | Enables/disables IEEE 802.1X Enterprise authentication (`EAP-TLS`, `PEAP`, `EAP-TTLS`) on Wi-Fi. | **Critical (`DISA WLAN STIG`):** If `"off"`, the printer cannot authenticate to Cisco ISE / Aruba ClearPass using X.509 certificates. | `radio.wlan.security.ieee8021x.enabled` | Configurable (`WPA2/WPA3-Personal` or `Enterprise`) | `true` (`EAP-TLS` / `WPA3-Enterprise 192-bit` Mandatory) | `CYB-NET-02` / `CYB-NET-03` |
| **28** | `wlan.rts_cts_enabled` | `"off"` | Enables/disables IEEE 802.11 Request-to-Send / Clear-to-Send (RTS/CTS) frame handshaking. | **Low (Availability):** In high-density RF factories, tuning RTS/CTS prevents hidden-node collisions and print stream drops. | `radio.wlan.phy.rts_cts.enabled` | `false` (Auto/Adaptive) | Configurable per factory RF engineering survey | `CYB-NET-04` |
| **29** | `ip.firewall.whitelist_in` | Queried in `getvar` | Defines a comma-separated list of source IPv4 addresses or CIDR subnets permitted to connect to the printer. | **High (`Lateral Movement`):** Without an ingress IP allowlist, any infected laptop on the VLAN can scan or send jobs to the printer. | `network.firewall.ingress_allowlist_cidrs` | `[]` (Allow local subnet; rate-limited) | `["<MES_Server_IP>/32", "<BWS_Server_Subnet>/24"]` (Strict `nftables` ingress drop for all other IPs) | `CYB-FWL-01` |
| **30** | `weblink.cloud_connect.enable` | `"off"` | Enables/disables outbound WebSocket connections to Zebra Cloud Connect / Savanna cloud services. | **Critical (`Mode 1 Air-Gap Violation`):** If `"on"`, the printer constantly attempts outbound internet connections, triggering SOC alerts in A&D enclaves. | `cloud.connector.nimbus_weblink.enabled` | `false` (Opt-in for Mode 2 Connected Cloud) | `false` (Permanently locked `"off"` by Mode 1 `nftables`) | `CYB-CLD-01` / `CYB-MOD-01` |
| **31** | `weblink.zebra_connector.enable` | `"off"` | Enables/disables the secondary Zebra Enterprise Connector outbound cloud agent. | **Critical (`Mode 1 Air-Gap Violation`):** Secondary outbound cloud beacon that violates zero-egress CUI enclave rules if left active. | `cloud.connector.telemetry_agent.enabled` | `false` (Opt-in only) | `false` (Permanently locked `"off"` in Mode 1) | `CYB-CLD-01` |
| **32** | `capture.channel1.port` | Queried in `getvar` | Binds a diagnostic data-capture channel to intercept/mirror raw incoming print data streams. | **Critical (`CUI Exfiltration`):** Can be abused by an attacker to silently copy/mirror sensitive CUI label streams to an external socket or flash file! | `system.diagnostics.port_capture.enabled` | `false` (`"off"` — Disabled in production firmware) | `false` (Permanently compiled out / blocked in Mode 1) | `CYB-SRF-01` / `CYB-DAT-02` |
| **33** | `device.xml.enable` | Queried in `getvar` | Enables/disables the built-in XML data-stream parser (for Oracle/SAP XML label streams). | **High (`XXE / Parser Exploits`):** Unvalidated XML parsers are classic vectors for XML External Entity (XXE) and memory-corruption exploits. | `parser.xml_stream.enabled` | `false` (Disabled unless explicitly required) | `false` (`"off"` by default; DTD/XXE external entities strictly disabled if turned on) | `CYB-SRF-01` |
| **34** | `usb.mirror.enable` | Queried in `getvar` | Enables/disables automatic execution of scripts, config cloning, and firmware updates from a plugged-in USB drive. | **Critical (`BadUSB / Stuxnet Vector`):** If `"on"`, anyone walking past the printer can insert a thumb drive that auto-executes rogue scripts or flashes firmware without login. | `hardware.usb_host.auto_mirror_provisioning.enabled` | `false` (`"off"` — Auto-execution prohibited) | `false` (`"off"` — Signed Admin-authenticated manual import only) | `CYB-SRF-01` / `CYB-MOD-04` |
| **35** | `device.syslog.enable` | Queried in `getvar` | Enables/disables local and remote RFC syslog event generation. | **High (`STIG V-6797`):** If `"off"`, SOC teams have zero visibility into failed logins, USB insertions, or config changes. Also, legacy Link-OS defaults to unencrypted UDP `514`. | `logging.syslog.enabled` & `logging.syslog.transport` | `true` (Local circular log; remote optional) | `true` (`RFC 5424 Syslog-over-TLS TCP 6514` with mutual X.509 auth) | `CYB-LOG-01` |
| **36** | `zbi.enable` | Queried in `getvar` | Enables/disables the **Zebra Basic Interpreter (ZBI)** on-printer custom scripting engine. | **Critical (`Arbitrary Code Execution`):** Allows arbitrary custom scripts to run directly on the printer OS and open raw network sockets. | `parser.custom_script_interpreter.enabled` | `false` (`"off"` by default) | `false` (`"off"` — On-printer arbitrary script execution blocked) | `CYB-SRF-01` |
| **37** | `device.reset` | `""` | Triggers an immediate full reboot of the printer OS. | **High (DoS):** If accepted unauthenticated over Port `9100`, an attacker can continuously reboot the printer mid-print job. | `system.power.reboot` (`POST /api/v1/system/reboot`) | Admin Auth Required (Blocked on Port `9100`) | Admin Auth Required (Blocked on Port `9100`) | `CYB-PRO-01` |
| **38** | `device.protected_mode` *(PrintSecure Guide)* | `"on"` / `"off"` | Locks configuration settings (`setvar`) so modifications require a JSON `protect` authentication block. | **Critical:** Off by default on non-EU RED Zebra models; if `"off"`, all 37 settings above can be changed by anyone on Port `9100`! | `system.security.protected_mode` | `true` (**Always `"on"` out of the box**) | `true` (**Permanently locked `"on"`**) | `CYB-PRO-01` |
| **39** | `device.allow_firmware_downloads` & `~PM<SN>,<passes>` *(PrintSecure Guide)* | `"no"` & `~PM...,3` | Controls whether firmware downloads are accepted (`"no"` blocks unplanned flashes) and executes USB-only decommissioning (`~PM`). | **Critical:** Without OS download lock and serial-gated USB decommissioning, printers are vulnerable to rogue firmware or remote DoS wiping. | `system.firmware.download_control` & `system.lifecycle.decommission` | `"locked_except_auth_window"` & Admin/USB Decommission | `"locked_except_auth_window"` & `NIST 800-88` Crypto-Erase + 3-Pass Wipe | `CYB-PRO-01` / `CYB-DEC-01` |

---

## 4. Track P2-3 Deep-Dive: Brady Security Assessment & STIG Posture Wizard (`CYB-WIZ-01`) + Onsite Secure Decommissioning (`CYB-DEC-01`)

### 4.1 Architectural Specification: Brady Security Assessment & STIG Posture Wizard (`CYB-WIZ-01`)
Why did the user's attached script execute 30+ `! U1 getvar` commands in the middle of the file? Because **Zebra Setup Utilities (ZSU)** and **PPME** include a built-in **Security Assessment Wizard** (`NIST CSF: Identify`) that polls the live printer, scores every variable against a rules engine, highlights vulnerabilities in Red/Yellow/Green, and exports a single-click hardening script.

To surpass Zebra, **Brady Workstation Desktop (BWS)** and the **Printer Local HTTPS Web UI** shall embed a native **Brady Security Assessment & STIG Posture Wizard**:

```mermaid
flowchart LR
    Step1["1. Live Posture Poll<br>GET /api/v1/security/posture<br>(or TLS 9243 JSON getvar)"] --> Step2["2. Multi-Baseline Scoring Engine<br>• Profile A: EU RED EN 18031-1<br>• Profile B: Tier 2 A&D DISA STIG<br>• Profile C: Connected Enterprise"]
    Step2 --> Step3["3. Risk Visualization<br>• RED (Critical STIG / Cleartext)<br>• YELLOW (Hardening Recommended)<br>• GREEN (Compliant)"]
    Step3 --> Step4["4. One-Click Remediation<br>Generate & Apply Signed JSON<br>Hardening Profile + PDF Audit Report"]
```

#### Scoring Rules Engine (Red / Yellow / Green Thresholds):
| Audit Check Category | Parameter Audited | GREEN (Compliant / Hardened) | YELLOW (Medium Risk / Warning) | RED (Critical Risk / STIG Failure) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Control-Plane & Admin Auth** | `protected_mode`, `password_state`, `rbac`, `login_banner` | Unique Admin password set, Protected Mode `true`, RBAC Operator Lock active, Login Banner enabled. | Default session timeout $>15\text{ min}$ or Login Banner blank (in commercial mode). | Unconfigured/blank admin password (impossible under `EN 18031-1` rule) or Protected Mode disabled. |
| **2. Network Services & Ports** | `http`, `ftp`, `lpd`, `snmp`, `raw_ports` (`9100`, `6101`, `9200`, `9300`) | Only `HTTPS (443)`, `IPPS (631)`, `Raw-TLS (9143)`, `TLS-JSON (9243)` open; all secondary raw ports = `0`. | Primary `Raw 9100` open (Data-Plane only) for legacy ERP compatibility; `SNMP` off. | Cleartext `HTTP (80)`, `FTP (21)`, `Telnet (23)`, `Cleartext JSON (9200)`, or `SNMPv1/v2c` enabled! |
| **3. Wireless & FIPS 140-3 Crypto** | `wlan.security`, `8021x`, `pmf_80211w`, `fips_mode`, `btusb` | `WPA3-Enterprise 192-bit` or `WPA2/3 EAP-TLS`, `802.11w=Required`, `FIPS 140-3 (swcrypto=1)`, `btusb` off. | `WPA2/WPA3-Personal (PSK/SAE)` with `802.11w=Capable` (acceptable for Tier 1, warning for Tier 2). | Open SSID, `WEP`, `WPA1-TKIP`, expired X.509 client cert, or active discoverable Bluetooth in A&D profile. |
| **4. Host Firewall & Egress Mode** | `deployment_mode`, `ingress_allowlist_cidrs`, `cloud_connect` | **Mode 1 (Zero-Egress)** active + non-empty `ingress_allowlist_cidrs` configured. | **Mode 2 (Connected Cloud)** active with empty ingress IP allowlist (any local subnet host can print). | Outbound cloud connectors active while printer is tagged as an Air-Gapped CUI asset. |
| **5. Physical USB & Parser Surface** | `usb_host.policy`, `auto_mirror`, `xml_stream`, `custom_script` | Strict `VID:PID` USB whitelist (`04b4:bd30` / `1286:2052`), `auto_mirror=false`, scripting/XML off. | HID Barcode Scanner permitted via USB whitelist; `usb-storage` blocked. | Unrestricted USB mass storage (`usb-storage` active) or USB auto-mirroring enabled! |
| **6. SIEM Logging & Clock Sync** | `syslog.enabled`, `syslog.transport`, `ntp.enabled` | `RFC 5424 Syslog-TLS (6514)` active + authenticated local `NTP` synchronized. | Local circular audit log active, but remote SIEM `Syslog-TLS` server not configured. | `NTP` disabled (`ip.ntp.enable = "off"`, causing cert validation failure) or audit logging disabled. |

### 4.2 Architectural Specification: Onsite-Gated Simplified Printer Decommissioning (`CYB-DEC-01` & `NIST SP 800-88 Rev 1`)
When a printer in a Lockheed Martin, DoD, or industrial plant is **relocated from a classified/restricted area to an unclassified area**, **sent to an RMA repair depot**, or **retired at End-of-Life**, it contains sensitive cybersecurity assets:
- 802.1X EAP-TLS private keys and enterprise CA certificates
- WPA2/WPA3 PSKs, IP/VLAN configurations, and firewall allowlists
- Custom stored label templates, fonts, graphics, and audit logs

#### How Zebra Implements Decommissioning (`~PM` Command) & Why It Is Restricted to Physical USB:
In the *Link-OS PrintSecure Administration Guide*, Zebra implements the ZPL command:
```text
~PM<printer_serial_number>,<flash_wipe_passes>
```
- **Why Zebra Blocks `~PM` Over Ethernet and Wi-Fi (Physical USB Client Only):** If a single decommissioning command could be sent remotely over the network, a compromised admin account or rogue script could broadcast `~PM` across an entire manufacturing plant—destroying every printer's 802.1X certificates and bricking factory production for days! Requiring a **physical USB cable connection onsite** (plus matching `<printer_serial_number>`) ensures human physical presence ("proof of physical possession").
- **EU RED Compliance Nuance:** On EU RED-compliant printers, after `~PM` finishes wiping data, the printer does **not** revert to an unprotected state—it keeps `Protected Mode` active and forces mandatory password setup upon reboot.

#### How Brady's `NIST SP 800-88 Rev 1` Secure Decommissioning Surpasses Zebra (`CYB-DEC-01`):
1. **Dual-Factor Physical Presence Gate (Anti-Remote-Brick Safeguard):**
   - Decommissioning **cannot** be triggered by a silent remote network command alone. It requires **either**:
     1. **Direct Physical USB Client Command** carrying the matching hardware serial number (`{"operation": "decommission", "serial_number": "<SN>", "nist_800_88_level": "purge_crypto_erase", "overwrite_passes": 3}`), **OR**
     2. **Authenticated Local Touchscreen Confirmation** (an Admin initiates decommissioning via the Web UI/BWS, which generates a 6-digit physical confirmation code that an onsite technician must physically tap on the printer's LCD screen within 60 seconds).
2. **Instant `NIST SP 800-88 Rev 1` "Purge" via Cryptographic Erase + Multi-Pass Flash Overwrite:**
   - **Step 1 (Cryptographic Erase — $< 1\text{ second}$):** Destroys and zeroizes the hardware-anchored Master Storage Encryption Key (`AES-256-GCM` key in SoC OTP/TrustZone/TPM wrapper), immediately rendering all encrypted 802.1X private keys, TLS keys, and PSKs cryptographically unrecoverable (`NIST SP 800-88 Rev 1` *Cryptographic Erase Purge*).
   - **Step 2 (User Partition Sanitization — Configurable `1` or `3` Passes):** Unmounts the user `/data` eMMC partition (containing custom templates, graphics, fonts, network configs, and logs) and executes `blkdiscard` + configurable `1-pass (0x00)` or `3-pass (DoD 5220.22-M: 0x00, 0xFF, CSPRNG)` block overwrite + `mlock()` DRAM zeroization.
   - **Step 3 (Signed Certificate of Sanitization & EU RED Reboot State):** Outputs a digitally signed **JSON/PDF Certificate of Sanitization** (recording Printer Model, Serial Number, MAC Address, Timestamp, `NIST SP 800-88 Rev 1 Purge` method, and Verification Hash) over USB/HTTPS for the customer's ISSM compliance binder, then reboots directly into the **EU RED `EN 18031-1` Mandatory First-Boot Password Onboarding Screen**.

---

## 5. Track P2-4 Deep-Dive: NIST CSF 2.0 (`Govern`–`Recover`) Mapping & Brady Legacy-to-Modern Fleet Upgrade Matrix

### 5.1 Mapping Brady's 8 Cybersecurity Pillars to NIST Cybersecurity Framework (CSF) 2.0
While Zebra's 9 Measures Infographic maps to the older 5-function NIST CSF 1.1, federal agencies and defense primes now evaluate suppliers against **NIST CSF 2.0** (which adds the overarching **6th Function: `GOVERN (GV)`** covering Supply Chain Risk Management, SBOM/VEX, NDAA/TAA, and Regulatory Governance):

| NIST CSF 2.0 Function | Core Objective for Connected Industrial Printers | Zebra PrintSecure Equivalent ("9 Measures") | Brady Benchtop + Ezurio Wi-Fi Dongle Capabilities & Mapped Requirements |
| :--- | :--- | :--- | :--- |
| **1. GOVERN (`GV`)**<br>*(New in CSF 2.0 — Brady Advantage)* | Supply chain provenance, SBOM/VEX transparency, statutory vulnerability disclosure, and turnkey InfoSec approval packages. | *Not explicitly mapped as a CSF pillar in Zebra's 9 Measures diagram (handled ad-hoc in e-book text).* | • **NDAA Sec 889 & TAA Taiwan (`TW`) Lot Lock** (`CYB-SUP-01`, `CYB-SUP-02`)<br>• **Merged CycloneDX v1.5 SBOM & CSAF 2.0 VEX** (`CYB-VUL-01`)<br>• **5-Yr Support Window & 24h/72h ENISA CRA SLA** (`CYB-SUP-03`, `CYB-SUP-04`)<br>• **Turnkey InfoSec Approval Kit (`Packages A–D`) & Fleet Matrix** (`CYB-SUP-05`, `CYB-LFC-01`) |
| **2. IDENTIFY (`ID`)** | Asset discovery, deterministic NAC profiling, and automated live configuration risk scoring. | • **Measure #1:** *Assess Printer Security Settings (Security Assessment Wizard)* | • **Built-In Brady Security Assessment & STIG Posture Wizard** (`CYB-WIZ-01`)<br>• **Read-Only Posture Audit API (`TLS 9243` / `REST`)** (`CYB-PRO-02`)<br>• **Deterministic Burned-In MAC & DHCP Option 60 NAC Profiling** (`CYB-NET-05`) |
| **3. PROTECT (`PR`)** | Zero-egress segmentation, 802.1X EAP-TLS, FIPS 140-3 crypto, Protected Mode control-plane lock, port/host firewalling, and volatile CUI RAM buffers. | • **Measure #2:** *Certificates*<br>• **Measure #3:** *Protected Mode*<br>• **Measure #4:** *Default Improvements*<br>• **Measure #5:** *OS Download Control*<br>• **Measure #8:** *Encrypt Connections* | • **Mode 1 Zero-Egress Air-Gap & Cloud Lockout** (`CYB-MOD-01`, `CYB-CLD-01`)<br>• **Zero-Tool RF Dongle Unplug (`<2s`) & `VID:PID` USB Lock** (`CYB-MOD-03..05`)<br>• **802.1X EAP-TLS, WPA3-192 CNSA, & PMF `802.11w`** (`CYB-NET-01..06`)<br>• **FIPS 140-3 (`#5090`/`#5054`) & Native `PEM`/`SCEP`/`EST`** (`CYB-CRY-01..04`)<br>• **Zero Default Passwords, RBAC, Port Lock, & IP Allowlist** (`CYB-ACC-01..05`, `CYB-FWL-01`)<br>• **Protected Mode, OS Download Lock, & Parser Lockdown** (`CYB-PRO-01`, `CYB-SRF-01`)<br>• **Encrypted `IPPS`/`Raw-TLS` & Volatile `mlock()` RAM Zeroization** (`CYB-DAT-01..02`) |
| **4. DETECT (`DE`)** | Real-time SIEM security event streaming, tamper-evident audit logs, and authenticated clock synchronization. | • **Measure #7:** *Real-Time Visibility (SNMPv3 / Connectors)* | • **Real-Time `RFC 5424 Syslog-over-TLS (TCP 6514)` & `SNMPv3 AuthPriv`** (`CYB-LOG-01`)<br>• **Authenticated Local NTP Sync & RTC Drift Detection** (`CYB-LOG-02`)<br>• **Immediate `udev` Alerting on Unauthorized USB Insertion** (`CYB-MOD-04`) |
| **5. RESPOND (`RS`)** | Rapid physical RF isolation, incident quarantine, and secure media sanitization upon relocation or retirement. | • **Measure #6:** *Safely Relocate or Retire Printers (Simplified Decommissioning)* | • **Onsite-Gated `NIST SP 800-88 Rev 1` Cryptographic Erase & Decommissioning (`CYB-DEC-01`)**<br>• **Instant Physical RF Air-Gap via External USB Dongle Removal (`CYB-MOD-03`)** |
| **6. RECOVER (`RC`)** | Tamper-proof signed firmware restoration, anti-rollback enforcement, and golden configuration profile recovery. | • **Measure #9:** *Maintain Lifecycle Security* | • **Atomic Signed Firmware Updates & Monotonic `SVN` Anti-Rollback (`CYB-SUM-01`)**<br>• **100% Offline Local Recovery + Signed Golden Profile Restore (`CYB-SUM-02`, `CYB-WIZ-01`)** |

### 5.2 Commercial Sales Playbook: Brady Legacy (End-of-Service / Non-Cyber) $\rightarrow$ Current Protection-Ready Fleet Upgrade Matrix (`CYB-LFC-01`)
Mirroring **Page 7 of Zebra's Government Security E-Book** (*"Why Upgrading Legacy Printers Matters"*), Brady Sales and Account Managers can use the following **Fleet Upgrade Matrix** to convert aging, non-compliant legacy printers sitting inside Lockheed Martin, RTX, Boeing, and industrial facilities into high-margin **Modern Protection-Ready Benchtop + Ezurio Wi-Fi Dongle** upgrades:

| Legacy Brady Printer Model | Lifecycle Status | Key Cybersecurity & Compliance Gaps in Legacy Hardware | Recommended Protection-Ready Modern Brady Upgrade | Key Security & Operational Value Drivers Unlocked by Upgrading |
| :--- | :---: | :--- | :--- | :--- |
| **`BBP33`**<br>*(Legacy Benchtop Wire, Product, & Lab ID Printer)* | **Discontinued / End-of-Service (EOS)** | • Legacy embedded OS with no `802.1X EAP-TLS` or `WPA3` support<br>• No `FIPS 140-3` validated cryptography<br>• Cannot meet EU RED `EN 18031-1` or DISA STIG `Syslog-TLS` rules<br>• Unpatchable against modern network CVEs | **`BradyPrinter i5300`** *(High-Precision / Zero-Waste)*<br>or<br>**`BradyPrinter i3300`** *(Standard Industrial)*<br>**+ Ezurio Wi-Fi Dongle** | • **100% Media Cross-Compatibility:** Uses existing B30-series smart-cell rolls/ribbons with zero setup waste.<br>• **Full A&D Cyber Stack (on `i5300`):** Unlocks `802.1X EAP-TLS`, `FIPS 140-3`, `Mode 1 Zero-Egress`, and `VID:PID` USB lockdown.<br>• **Zero-Tool SCIF Conversion:** External Ezurio USB Wi-Fi dongle unplugs in $<2\text{ s}$ for classified areas. |
| **`BradyPrinter i5100`**<br>*(Legacy Mid-to-High Volume Industrial Roll Printer)* | **Legacy Platform (Transitioning to Next-Gen Core)** | • Older network print server stack lacking `WPA3-Enterprise 192-bit CNSA` and `IEEE 802.11w (PMF)`<br>• Lacks automated on-device `SCEP`/`EST` certificate renewal and `NIST 800-88` crypto-erase wizard | **`BradyPrinter i7500`**<br>*(Heavy-Duty 24/7 High-Precision Open-Core / Smart-Core Workhorse + Optional RFID)*<br>**+ Ezurio Wi-Fi Dongle** | • **Flagship A&D & Enterprise Platform:** Full support for `FIPS 140-3 (#5090/#5054)`, `802.1X EAP-TLS`, `SCEP/EST`, `Syslog-TLS (6514)`, and volatile `mlock()` CUI RAM zeroization.<br>• **40-Requirement DISA STIG & `EN 18031-1` Compliance:** Ships with turnkey Exostar `CCRA` & Eurofins compliance packages. |
| **`BBP85`**<br>*(Legacy Large-Format Sign & Label Printer)* | **Discontinued / Phased Out** | • Legacy network interface limited to basic cleartext/legacy protocols<br>• Lacks modern RBAC, Protected Mode control-plane isolation, and enterprise Wi-Fi supplicant | **`BradyPrinter S3700`** *(Multi-Color + XY Shape Cutter)*<br>or<br>**`BradyPrinter i4311`** *(4-in Transportable Industrial)*<br>**+ Ezurio Wi-Fi Dongle** | • **Modernized Facility & Safety Identification:** Replaces discontinued `BBP85` with precision XY shape-cutting (`S3700`) or rugged transportable 4-inch printing (`i4311`).<br>• **Enterprise NAC Ready:** Admits cleanly onto segmented corporate/factory VLANs without InfoSec waiver exceptions. |
| **`BMP71`**<br>*(Legacy Portable / Field Industrial Printer)* | **Discontinued / Replaced** | • Legacy wireless/USB stack without modern `EU RED EN 18031-1` mandatory password onboarding, signed SBOM/VEX, or `WPA3` security | **`BradyPrinter M611` / `M710`** *(Portable)*<br>or<br>**`BradyPrinter i4311`** *(Transportable Benchtop)* | • **Field-to-Benchtop Consolidation:** Upgrades legacy portable users to modern Li-Ion & Protected Mode firmware while maintaining TLS-encrypted print job workflows with Brady Workstation. |
| **`BradyPrinter i3300`** *(Early Gen Firmware / Non-FIPS Deployments)* | **Active (Entry Industrial)** | • Standard commercial deployments running legacy firmware or unauthenticated raw port `9100` without host IP whitelisting or `802.1X` | **`BradyPrinter i5300` / `i7500`** *(for Tier 2 A&D CUI Enclaves)* or **Signed Security Firmware + Ezurio Dongle Upgrade** | • **Tiered Portfolio Alignment:** Positions `i5300` and `i7500` as the dedicated **Tier 2 A&D STIG / FIPS 140-3** workhorses while upgrading existing commercial fleets via the **Brady Security Assessment Wizard**. |

---

## 6. Summary of the 8 New Phase 2 MRD/PRD Requirements Integrated into Master Specification

All 4 Phase 2 research tracks have been codified into **Pillar 8 (`CYB-WIZ-01` through `CYB-LFC-01`)** of [Brady_Cybersecurity_MRD_PRD_Requirements_Specification.md](file:///g:/My%20Drive/personal_notes/knowledge_base/cybersecurity/Brady_Cybersecurity_MRD_PRD_Requirements_Specification.md), expanding the Master Specification from **32 to 40 concrete requirements**:

1. **`CYB-WIZ-01` (`Identify`):** Built-In **Brady Security Assessment & STIG Posture Wizard** (automated live config query via TLS `9243`/`443`, Red/Yellow/Green scoring against `EN 18031-1` and `DISA STIG`, and one-click signed hardening profile export/apply).
2. **`CYB-PRO-01` (`Protect`):** **Protected Mode & OS Download Control (`device.protected_mode` & `device.allow_firmware_downloads` Parity)** (cryptographic separation of unauthenticated print data plane `9100`/`631`/`9143` from the authenticated security control plane, plus one-time authenticated firmware download windows).
3. **`CYB-PRO-02` (`Protect` / `Identify`):** **Programmatic TLS Configuration & Read-Only Posture Audit API (`TCP 9243` & `HTTPS REST`)** (enabling bulk enterprise automation and read-only `getvar` compliance polling while permanently closing cleartext JSON port `9200`).
4. **`CYB-FWL-01` (`Protect`):** **On-Printer Source-IP / CIDR Ingress Allowlist (`ip.firewall.whitelist_in` Parity)** (host-level `nftables` ingress filter restricting print and management connections strictly to authorized MES/ERP and admin subnets).
5. **`CYB-SRF-01` (`Protect`):** **Printer-Specific Execution, Parser, & Mirroring Lockdown** (disabling USB auto-mirroring `usb.mirror`, on-printer scripting interpreters `zbi`, port stream capture `capture.channel1`, unvalidated XML parsers `device.xml`, and secondary raw ports `6101`/`9200`/`9300` by default).
6. **`CYB-CLD-01` (`Protect`):** **Granular Outbound Cloud Connector Governance (`weblink.cloud_connect` Parity)** (binding Project Nimbus / WebSocket cloud agents deterministically to Mode 1 Air-Gapped vs. Mode 2 Connected Enterprise policy).
7. **`CYB-DEC-01` (`Respond`):** **Onsite-Gated Simplified Printer Decommissioning & Relocation (`NIST SP 800-88 Rev 1` Cryptographic Erase)** (requiring physical USB serial match or local touchscreen confirmation to execute instant key destruction + 1/3-pass flash overwrite and emit a signed Certificate of Sanitization).
8. **`CYB-LFC-01` (`Govern` / `Recover`):** **NIST CSF 2.0 (`Govern`–`Recover`) Executive Mapping & Legacy-to-Modern Benchtop Fleet Upgrade Matrix** (commercial and lifecycle sales enablement toolkit converting EOS `BBP33`/`i5100`/`BBP85`/`BMP71` installed base to `i7500`/`i5300`/`i4311`/`S3700`).

---

## Glossary of Terms, Acronyms, & Commands

| Term / Acronym / Command | Full Name / Syntax | Technical & Operational Definition |
| :--- | :--- | :--- |
| **`! U1 setvar "var" "val"`** | Zebra Set-Get-Do (`SGD`) Set Variable Command | In-band command syntax used by Zebra Link-OS printers to modify configuration parameters (`"var"`) to a specified value (`"val"`). |
| **`! U1 getvar "var"`** | Zebra Set-Get-Do (`SGD`) Get Variable Command | Read-only query command that returns the current value of a Link-OS configuration variable (`"var"`). Allowed even when `device.protected_mode` is `"on"`. |
| **`^XA` / `^XZ`** | ZPL Start / End Format Delimiters | Zebra Programming Language (ZPL II) opening (`^XA`) and closing (`^XZ`) command block markers. |
| **`^KP<pin>`** | ZPL Define Password Command | Sets the 4-digit numeric PIN (`^KP9945`) required to access the physical LCD front-panel setup menu on a Zebra printer. |
| **`^JUS`** | ZPL Configuration Update Save | Saves the current ZPL configuration settings into non-volatile flash memory. |
| **`^JUF`** | ZPL Network Configuration Factory Reset | Resets the printer's network print server parameters back to factory default values. |
| **`~PM<serial>,<passes>`** | ZPL Simplified Printer Decommissioning Command | Physical USB-only command that verifies the printer's `<serial>` number, wipes all user settings, files, and certificates, and optionally performs `0–3` flash overwrite `<passes>`. |
| **A&D** | Aerospace & Defense | High-security industrial market vertical including defense primes (Lockheed Martin, RTX, Northrop Grumman, Boeing) and military agencies (DoD). |
| **AEAD** | Authenticated Encryption with Associated Data | Modern symmetric cipher mode (such as `AES-GCM` or `ChaCha20-Poly1305`) that simultaneously guarantees confidentiality and integrity. |
| **BPL / ZPL** | Brady Print Language / Zebra Programming Language | Page description and command languages used to format industrial labels and control thermal printers. |
| **BWS** | Brady Workstation | Brady's flagship desktop and cloud (`Project Nimbus`) label design, print management, and printer configuration software suite. |
| **CMMC 2.0** | Cybersecurity Maturity Model Certification 2.0 | US Department of Defense (DoD) verification framework enforcing `NIST SP 800-171` controls across the Defense Industrial Base (DIB). |
| **CNSA (192-Bit)** | Commercial National Security Algorithm Suite | NSA cryptographic suite requiring `ECDSA P-384`, `SHA-384`, and `AES-256-GCM` / `GCMP-256` (`WPA3-Enterprise 192-bit mode`). |
| **Control Plane vs. Data Plane** | Architectural Traffic Separation | Separation of administrative configuration/firmware traffic (**Control Plane**, e.g., `HTTPS 443`, `TLS-JSON 9243`) from print job rendering traffic (**Data Plane**, e.g., `IPPS 631`, `Raw-TLS 9143`, `Raw 9100`). |
| **CRA (EU 2024/2847)** | European Union Cyber Resilience Act | Comprehensive EU regulation mandating lifecycle cybersecurity, 5-year vulnerability support, SBOMs, and 24h/72h ENISA incident reporting (effective Sept 11, 2026 / Dec 11, 2027). |
| **Cryptographic Erase (CE)** | `NIST SP 800-88 Rev 1` Sanitization Technique | Instantaneous media sanitization method that destroys the cryptographic wrapping/master key (`AES-256-GCM`), rendering all encrypted data on flash permanently unrecoverable. |
| **CSAF 2.0 / VEX** | Common Security Advisory Framework / Vulnerability Exploitability eXchange | Machine-readable security advisory standard used alongside an SBOM to attest whether known CVEs are exploitable (`not_affected`, `fixed`) in a specific product build. |
| **CUI / FCI** | Controlled Unclassified Information / Federal Contract Information | Sensitive non-classified government/defense technical data (including defense part numbers and `MIL-STD-130` UID labels) protected under `DFARS 252.204-7012` and `NIST SP 800-171`. |
| **CycloneDX / SPDX** | Software Bill of Materials (SBOM) Standards | Standard machine-readable JSON/XML schemas (`CycloneDX v1.5`, `SPDX v2.3`) enumerating all open-source and commercial software components in firmware. |
| **`device.allow_firmware_downloads`** | Zebra OS Download Control SGD | Link-OS setting (`"yes"` / `"no"`) that blocks unauthorized or accidental firmware updates unless temporarily unlocked via an authenticated JSON operation. |
| **`device.protected_mode`** | Zebra Protected Mode SGD | Link-OS security mode (`"on"` / `"off"`) that blocks unauthenticated `! U1 setvar` configuration edits over print ports unless wrapped in an authenticated JSON `protect` block. |
| **DISA STIG** | Defense Information Systems Agency Security Technical Implementation Guide | Mandatory DoD configuration hardening checklists for network printers (`Printer STIG`) and wireless endpoints (`WLAN STIG`). |
| **EAP-TLS (IEEE 802.1X)** | Extensible Authentication Protocol – Transport Layer Security | Mutual certificate-based network port admission protocol required by enterprise NAC platforms (`Cisco ISE`, `Aruba ClearPass`). |
| **`EN 18031-1:2024`** | Harmonized EU RED Cybersecurity Standard (Article 3(3)(d)) | European standard governing network protection, access control (`ACM`), authentication (`AUM`), cryptography (`CRY`), and secure updates (`SUM`) for radio equipment. |
| **FIPS 140-3** | Federal Information Processing Standard 140-3 | US/Canadian government standard (verified by NIST CMVP) for validating cryptographic modules (e.g., Ezurio Certs `#5090` and `#5054`). |
| **`ip.firewall.whitelist_in`** | Zebra Host Ingress Firewall SGD | Comma-separated list of IPv4 addresses or CIDR blocks permitted to initiate network connections to the printer. |
| **IPPS (`TCP 631`)** | Internet Printing Protocol over TLS | Standard IETF encrypted printing protocol supporting TLS 1.2/1.3 encryption and mutual/server certificate verification. |
| **NAC** | Network Access Control | Enterprise security enforcement systems (`Cisco Identity Services Engine [ISE]`, `HPE Aruba ClearPass`) that gate wired/wireless port access via `802.1X` and device profiling. |
| **NDAA Section 889** | National Defense Authorization Act Section 889 (`FAR 52.204-24/25/26`) | US federal law prohibiting government agencies and contractors from using telecommunications or video/IoT silicon from covered PRC entities (Huawei, ZTE, Hikvision, Dahua, Hytera). |
| **NIST CSF 2.0** | NIST Cybersecurity Framework Version 2.0 | Six-pillar cybersecurity governance framework: **Govern (`GV`), Identify (`ID`), Protect (`PR`), Detect (`DE`), Respond (`RS`), and Recover (`RC`)**. |
| **NIST SP 800-88 Rev 1** | Guidelines for Media Sanitization | NIST standard defining **Clear**, **Purge** (including Cryptographic Erase), and **Destroy** methods for sanitizing storage media prior to reuse, repair, or disposal. |
| **PMF (`IEEE 802.11w`)** | Protected Management Frames | Wi-Fi standard that cryptographically signs management frames (deauth/disassoc) to prevent Evil-Twin and wireless denial-of-service attacks. |
| **PPME / ZSU** | Printer Profile Manager Enterprise / Zebra Setup Utilities | Zebra's fleet management and desktop configuration tools that run the **Security Assessment Wizard** and generate `! U1 setvar` scripts. |
| **SCEP / EST** | Simple Certificate Enrollment Protocol (`RFC 8894`) / Enrollment over Secure Transport (`RFC 7030`) | Automated PKI protocols enabling network devices to enroll and auto-renew X.509 client/server certificates against enterprise CAs (`Microsoft NDES`, `Cisco ISE`). |
| **SCIF** | Sensitive Compartmented Information Facility | Accredited classified defense room or manufacturing bay where unauthorized RF transmitters (`Wi-Fi`, `Bluetooth`) are strictly prohibited (`DoDI 8420.01`). |
| **TAA (`FAR 52.225-5`)** | Trade Agreements Act | US federal procurement law requiring products sold on government schedules to be manufactured or substantially transformed in the US or a TAA-designated country (e.g., **Taiwan `TW`**, Mexico, EU—excluding China/Vietnam). |
| **`usb.mirror.enable`** | Zebra USB Auto-Mirror SGD | Setting (`"on"` / `"off"`) controlling whether the printer automatically executes scripts and updates from an inserted USB flash drive. |
| **`weblink.cloud_connect.enable`** | Zebra WebLink Cloud Connect SGD | Setting (`"on"` / `"off"`) controlling persistent outbound WebSocket connections from the printer to cloud management platforms. |
| **`zbi.enable`** | Zebra Basic Interpreter SGD | Setting (`"on"` / `"off"`) enabling or disabling Zebra's on-printer BASIC scripting interpreter. |
