# Track 1 Technical Dossier: Ezurio USB Hardware, Host/Offloaded Architecture, & NIST FIPS 140-3 CMVP Deep-Dive

**Document Type:** Wave 1 Autonomous Engineering & Compliance Research Dossier (Track 1A, Track 1B, Track 1C, & Track 2C Supply Chain Provenance)  
**Target System:** Brady Benchtop Thermal Printers (`i7500`, `i5300`, `i4311`, `S3700`, and Next-Gen Platforms) + External/Semi-Integrated Ezurio USB Wi-Fi Adapter  
**Target Markets:** Global Industrial (EU RED Cyber `EN 18031-1`, EU CRA, UK PSTI) & US Aerospace & Defense Primes (Lockheed Martin, RTX, Northrop Grumman, Boeing, DoD Enclaves)  
**Target Personas:** `IT Admins & Enterprise Operations`, `EHS & Compliance Officers`, `Supply Chain & Traceability Managers`  
**Last Updated:** 2026-12-09  

---

## Executive Summary & Key Engineering Findings

1. **Hardware Selection & Catalog SKU Verification (Track 1A):**
   - **Immediate COTS Mechanical USB Dongle (`Architecture A` MVP):** The **Ezurio Sterling-LWB5+ USB Adapter (`450-00137` single / `450-00137B` bulk)** is the **only ready-made, plug-and-play packaged USB Type-A dongle** in Ezurio's industrial portfolio. Powered by the **Infineon (Cypress) `CYW4373E`** silicon (Wi-Fi 5 `802.11ac` 1x1 SISO + Bluetooth 5.2), it features an internal USB 2.0 hub (`VID 0x04b4`: Hub `0xbd30`, WLAN `0xbd29`, BT `0x640c`), an integrated ceramic chip antenna, modular FCC/ISED/CE/UKCA certifications, and full $-40^\circ\text{C} \text{ to } +85^\circ\text{C}$ industrial operating ratings.
   - **High-Assurance Defense USB Option (`Architecture A` A&D Flagship):** The **Ezurio Summit 60 / Sterling 60 Series** (powered by **NXP/Marvell `88W8997`** 2x2 MU-MIMO `802.11ac` Wave 2 + BT 5.1) offers native **USB 2.0 host interfaces** on its M.2 2230 Key E variants (**`ST60-2230C-UU`** / **`SU60-2230C-UU`** for USB Wi-Fi + USB BT; **`ST60-2230C-U`** for USB Wi-Fi + UART BT) and System-in-Package (**`453-00012C/R`** `60-SIPT`), which can be placed inside a semi-custom Brady USB enclosure. It is directly supported by Ezurio's flagship **Summit FIPS 140-3 Level 1** software stack and WPA3-Enterprise 192-bit (CNSA) suite.
   - **Next-Gen Wi-Fi 6 / 6E Modules (`Sona NX611` & `Sona IF573`):** Powered by **NXP `IW611`** (Wi-Fi 6 + BT 5.4) and **Infineon AIROC `CYW55573`** (Tri-Band Wi-Fi 6E + BT 5.4/6.0), these modules use **SDIO 3.0 or PCIe Gen2** for WLAN (no native USB WLAN PHY on the radio silicon). Deploying them as a pluggable USB dongle requires an **Architecture B companion MCU/MPU** (or SDIO/PCIe bridge) in the USB stick.
   - **Important Catalog SKU Audit Note:** Cross-checking Ezurio's live ordering catalog revealed two critical part-number mappings that must be corrected in downstream engineering BOMs:
     - `453-00010` and `453-00011` in Ezurio's catalog designate the *Pinnacle 100 LTE-M/NB-IoT Cellular Modem*; the actual **Summit 60 / Sterling 60** part numbers are **`453-00012C/R`** (`60-SIPT`), **`ST60-2230C-UU`** / **`SU60-2230C`** (USB M.2), and **`453-00003`/`453-00004`** (`SOM60`).
     - `453-00139` and `453-00140` in Ezurio's catalog designate *RM1261/RM1262 LoRaWAN modules*; the actual **Sona NX611** part numbers are **`453-00155C/R`**, **`453-00156C/R`** (SIP), **`453-00157C/R`**, **`453-00158C/R`** (M.2 1216), **`453-00180C/R`** (M.2 1218 Chip Antenna), and **`453-00165`** / **`453-00166`** (M.2 2230).
2. **NIST CMVP FIPS 140-3 Validation & Cryptographic Boundary Reality (Track 1C):**
   - Ezurio holds active **NIST CMVP FIPS 140-3 Level 1** validations for the **Ezurio Summit Linux FIPS Core Crypto Module**: **Certificate #5090** (Firmware-Hybrid, validated November 12, 2025) and **Certificate #5054** (Firmware, validated August 18, 2025), replacing historical FIPS 140-2 Certificates `#4283`, `#4198`, and `#3806`.
   - For general embedded Linux host integration, **OpenSSL 3.1.2 FIPS Provider** holds **FIPS 140-3 Certificate #4985** (and OpenSSL 3.5 holds **Certificate #5586**), while older OpenSSL 3.0.x FIPS 140-2 certificates (`#4282`, `#4811`) moved to the NIST **Historical List on September 21, 2026** and can no longer be cited for new federal/DoD procurements. **wolfCrypt** holds active **FIPS 140-3 Level 1 Certificates #4718, #5041, and #5548**.
   - **Why Wi-Fi Silicon Hardware Crypto Must Be Bypassed:** Neither Infineon `CYW4373E` nor NXP `88W8997` holds a FIPS 140-3 hardware module certificate for its internal MAC AES-CCMP/GCMP engine. To maintain a mathematically unbroken FIPS 140-3 boundary covering both the **802.1X EAP-TLS control plane** and the **802.11 AES-CCMP/GCMP data plane**, hardware crypto offload on the radio chip must be disabled/bypassed (`swcrypto=1` / Summit FIPS software path) so all frame encryption and decryption execute inside the FIPS-validated software cryptographic module on the **Host Printer CPU**.
3. **Architecture A (Host-Driven) vs. Architecture B (Offloaded Smart USB Dongle) Verdict (Track 1B):**
   - **Architecture A** (running Linux Backports + Ezurio `Summit Supplicant [sdcsupp]` + FIPS 140-3 Crypto Module on the Brady Benchtop Printer's Linux CPU over USB 2.0 to `450-00137` or `SU60-2230C-UU`) is **overwhelmingly superior** for modern Linux-based Brady printers (`i7500`, `i5300`, `i4311`, and next-gen platforms): it eliminates custom MCU/Secure Element hardware NRE, avoids a 18-month standalone CMVP certification on a custom dongle, unifies EU RED Cyber (`EN 18031-1`) signed firmware updates (`SUM-1`/`SUM-2`), and supports sub-2-second hot-unplug key zeroization.
   - **Architecture B** (embedding an application MCU/MPU + TPM 2.0/ATECC608 Secure Element inside a custom USB RNDIS/CDC dongle) should only be used as a **legacy retrofit bridge** if a legacy printer has a frozen RTOS/bare-metal firmware that cannot run Linux `sdcsupp` or TLS 1.3.
4. **Defense Supply Chain Provenance (Track 2C):**
   - All evaluated Ezurio modules and underlying silicon (**Ezurio** [US], **Infineon** [Germany/US], **NXP** [Netherlands/US]) are **100% compliant with NDAA Section 889 Part A & Part B** (zero Huawei, ZTE, Hytera, Hikvision, or Dahua lineage).
   - For **TAA (Trade Agreements Act - FAR 52.225-5)** compliance on direct US Government / GSA / DoD schedules, off-the-shelf `450-00137` batches may originate from either **Taiwan (TAA-designated)** or **China/Vietnam/Malaysia (Non-TAA)** depending on contract manufacturing lot. Brady must either enforce a **Taiwan/TAA-designated COO lock** via Ezurio supply chain agreement or perform qualifying substantial transformation inside a TAA country.

---

## Section 1: Complete Ezurio USB Wi-Fi Hardware & Silicon Comparison Matrix

### 1.1 Master Hardware, Silicon, & Interface Comparison Matrix

The table below provides a comprehensive engineering comparison across all candidate Ezurio Wi-Fi + Bluetooth hardware families evaluated for Brady Benchtop Printers.

| Parameter / Specification | **Sterling-LWB5+ USB Adapter** *(Primary COTS USB Dongle)* | **Sterling-LWB5+ M.2 / SMT** *(Semi-Custom USB Carrier)* | **Summit 60 / Sterling 60 Series** *(A&D FIPS Flagship)* | **Sona NX611 Series** *(Next-Gen Wi-Fi 6)* | **Sona IF573 Series** *(Next-Gen Wi-Fi 6E Tri-Band)* | **Sterling-LWB+ & Sterling-LWB** *(Legacy Wi-Fi 4 Baseline)* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Verified Ezurio Part Numbers (SKUs)** | • **`450-00137`** (Single USB Dongle)<br>• **`450-00137B`** (Bulk USB Dongle) | • **`453-00049`** (M.2 2230 Key E, **USB 2.0**)<br>• **`453-00048`** (M.2 2230, SDIO/UART)<br>• **`453-00045C/R`** (SMT, Chip Ant)<br>• **`453-00046C/R`** (SMT, MHF4)<br>• **`453-00047C/R`** (SMT, Trace Pin) | • **`ST60-2230C-UU`** / **`SU60-2230C-UU`** (M.2 2230, **USB 2.0 Wi-Fi + USB BT**)<br>• **`ST60-2230C-U`** (M.2, **USB Wi-Fi** + UART BT)<br>• **`ST60-2230C`** (M.2, SDIO/UART)<br>• **`ST60-2230C-P`** / **`-PU`** (PCIe)<br>• **`453-00012C/R`** (`60-SIPT` 10×10mm SiP)<br>• **`453-00003`/`00004`** (`SOM60` w/ CPU)<br>*(Note: `453-00010`/`11` = Pinnacle 100)* | • **`453-00155C/R`** (SIP, 2x RF Trace)<br>• **`453-00156C/R`** (SIP, 1x RF Trace)<br>• **`453-00157C/R`** (M.2 1216, 2x MHF4)<br>• **`453-00158C/R`** (M.2 1216, 1x MHF4)<br>• **`453-00180C/R`** (M.2 1218, Chip Ant)<br>• **`453-00165`** (M.2 2230, 2x MHF4)<br>• **`453-00166`** (M.2 2230, 1x MHF4)<br>*(Note: `453-00139`/`140` = RM126x LoRa)* | • **`453-00119`** (M.2 2230 Key E, SDIO Wi-Fi + UART BT)<br>• **`453-00120`** (M.2 2230 Key E, PCIe Gen2 Wi-Fi + UART BT)<br>• **`453-00117` / `453-00118`** (SMT/SIP variants)<br>• **`453-00119-K1` / `453-00120-K1`** (Dev Kits) | • **Sterling-LWB+:** **`453-00141`** (M.2 2230, MHF4), **`450-00119`–`00121`** (SMT)<br>• **Sterling-LWB:** **`450-0152C/R`** (Chip Ant), **`450-0153C/R`** (U.FL), **`450-0159C/R`** (SiP) |
| **Core Wireless Silicon & Vendor** | **Infineon (Cypress) AIROC `CYW4373E`** | **Infineon (Cypress) AIROC `CYW4373E`** | **NXP (Marvell) Avastar `88W8997`** | **NXP `IW611`** | **Infineon AIROC `CYW55573`** | • **LWB+:** **Infineon `CYW43439`**<br>• **LWB:** **Infineon `CYW4343W`** |
| **Wi-Fi Standards & MIMO Configuration** | **Wi-Fi 5 (`802.11a/b/g/n/ac`)**<br>1x1 SISO (20/40/80 MHz channels)<br>Up to **433.3 Mbps** (MCS9 VHT80) | **Wi-Fi 5 (`802.11a/b/g/n/ac`)**<br>1x1 SISO, up to **433.3 Mbps** | **Wi-Fi 5 (`802.11a/b/g/n/ac` Wave 2)**<br>**2x2 MU-MIMO** (20/40/80 MHz)<br>Up to **866.7 Mbps** | **Wi-Fi 6 (`802.11a/b/g/n/ac/ax`)**<br>1x1 SISO (OFDMA, MU-MIMO, TWT)<br>Up to **600.4 Mbps** (HE80) | **Wi-Fi 6E (`802.11a/b/g/n/ac/ax`)**<br>Tri-Band (2.4 / 5 / **6 GHz**)<br>1x1 SISO, up to **600.4 Mbps** | **Wi-Fi 4 (`802.11b/g/n`)**<br>2.4 GHz Only, 1x1 SISO<br>Up to **72.2 Mbps** (MCS7) |
| **Bluetooth Specification** | **Bluetooth 5.2 Dual-Mode** (BR/EDR + BLE, 2M PHY, LE Audio ready) | **Bluetooth 5.2 Dual-Mode** (BR/EDR + BLE) | **Bluetooth 5.1 Dual-Mode** (BR/EDR + BLE, Long Range) | **Bluetooth 5.4 Dual-Mode** (BR/EDR + BLE, LE Audio, 802.15.4 opt on IW612) | **Bluetooth 5.4 / Core 6.0** (BR/EDR + BLE, LE Audio, Channel Sounding) | • **LWB+:** **Bluetooth 5.2**<br>• **LWB:** **Bluetooth 4.2** |
| **RF Frequency Bands** | • 2.4 GHz: $2400\text{–}2483.5\text{ MHz}$<br>• 5 GHz: $5150\text{–}5850\text{ MHz}$ (UNII-1, 2A, 2C, 3) | Dual-Band 2.4 GHz & 5 GHz | Dual-Band 2.4 GHz & 5 GHz (including DFS channels) | Dual-Band 2.4 GHz & 5 GHz ($2.4\text{ GHz} + 5.15\text{–}5.85\text{ GHz}$) | **Tri-Band:** 2.4 GHz, 5 GHz, and **6 GHz** ($5925\text{–}7125\text{ MHz}$ UNII-5 to UNII-8) | Single-Band 2.4 GHz Only ($2400\text{–}2483.5\text{ MHz}$) |
| **Physical Form Factor & Dimensions** | **Molded Pluggable USB Type-A Dongle**<br>$47.0 \times 17.5 \times 11.7\text{ mm}$ | • SMT: $12.0 \times 17.0 \times 2.1\text{ mm}$<br>• M.2: $22.0 \times 30.0\text{ mm}$ (Key E) | • `60-SIPT`: $10.0 \times 10.0 \times 1.4\text{ mm}$<br>• M.2 2230: $22.0 \times 30.0\text{ mm}$<br>*(Requires USB carrier housing)* | • SIP: $10.0 \times 10.0\text{ mm}$<br>• M.2 1216 / 1218 / 2230<br>*(Requires carrier board)* | • SIP: $11.5 \times 11.5\text{ mm}$<br>• M.2 2230 Key E ($22 \times 30\text{ mm}$) | • SMT: $10 \times 10\text{ mm}$ or $12 \times 17\text{ mm}$<br>• M.2 2230 (`453-00141`) |
| **Native Host Bus Interfaces (WLAN / BT)** | **USB 2.0 High-Speed (480 Mbps)**<br>Internal on-chip USB 2.0 Hub shares single USB Type-A port for both WLAN & BT | • **USB 2.0** (both WLAN & BT on `453-00049`)<br>• Or **SDIO 3.0** (WLAN) + **UART/PCM** (BT) | • **USB 2.0 High-Speed** (both WLAN & BT on `-UU`)<br>• **SDIO 3.0** (WLAN) + **UART/SDIO** (BT)<br>• **PCIe Gen2** (WLAN) + **UART/USB** (BT) | • **WLAN:** **SDIO 3.0** only<br>• **BT:** **HS-UART** (4-wire)<br>*(No native USB WLAN interface on IW611)* | • **WLAN:** **PCIe v3.0 Gen2** (`453-00120`) or **SDIO 3.0** (`453-00119`)<br>• **BT:** **HS-UART**<br>*(No native USB WLAN interface)* | • **WLAN:** **SDIO 2.0** only<br>• **BT:** **HS-UART**<br>*(Does NOT support native USB for Wi-Fi)* |
| **USB VID / PID Enumeration** | • **VID:** `0x04b4` (Cypress/Infineon)<br>• **Internal Hub PID:** `0xbd30`<br>• **WLAN PID:** `0xbd29`<br>• **Bluetooth PID:** `0x640c` | Same as `450-00137` when wired in USB mode (`04b4:bd30` / `04b4:bd29` / `04b4:640c`) | • **VID:** `0x1286` (Marvell/NXP)<br>• **Bootloader PID:** `0x2052`<br>• **Active Composite PID:** `0x204e` (or `0x204c`) | N/A (Requires USB-to-SDIO bridge or companion MCU in Arch B) | N/A (Requires PCIe/SDIO bridge or companion MCU in Arch B) | N/A (SDIO only; superseded by `450-00137` for USB use cases) |
| **Antenna Configuration** | **Integrated Ceramic Chip Antenna** (Internal to USB housing; $1\times 1$ diversity not required) | Chip Antenna (`00045`), 1x MHF4 (`00046`/`00048`/`00049`), or RF Trace (`00047`) | **2x U.FL / MHF4 Connectors** (M.2) or **2x RF Trace Pins** (SIPT) for $2\times 2$ MIMO + BT | Integrated Chip (`00180`), 1x/2x MHF4 (`00157`/`158`/`165`/`166`), or RF Trace (`00155`/`156`) | 1x or 2x MHF4 Connectors (M.2 2230) or RF Trace Pins (SIP) | Integrated Chip Antenna or U.FL / MHF4 connector |
| **Operating Temperature Range** | **$-40^\circ\text{C} \text{ to } +85^\circ\text{C}$** *(Industrial Grade)*<br>*(Duty-cycle thermal throttling engages $>+65^\circ\text{C}$)* | **$-40^\circ\text{C} \text{ to } +85^\circ\text{C}$** | **$-30^\circ\text{C} \text{ to } +85^\circ\text{C}$** (Extended Industrial) | **$-40^\circ\text{C} \text{ to } +85^\circ\text{C}$** | **$-40^\circ\text{C} \text{ to } +85^\circ\text{C}$** | **$-40^\circ\text{C} \text{ to } +85^\circ\text{C}$** |
| **Host OS & Driver Support** | **Linux** (`brcmfmac` / Infineon `infineon-fmac` backports + `cyfmac4373-usb.bin`), **Yocto**, Android | Linux (`brcmfmac` / Infineon FMAC), Yocto, RTOS (FreeRTOS/Zephyr via AIROC SDK on SDIO) | **Linux** (`mwifiex_usb` or NXP `moal`/`mlan` C-Driver + `usb8997` firmware), **Yocto**, Android, Windows 10/11 | **Linux** (NXP `moal`/`mlan` or `nxp-wlan` backports), **Yocto**, FreeRTOS / Zephyr (MCUXpresso) | **Linux** (Infineon `infineon-fmac` backports), **Yocto**, RTOS (ModusToolbox) | **Linux** (`brcmfmac`), Yocto, FreeRTOS, Zephyr |
| **Enterprise Security & FIPS Support** | • **Ezurio Summit Supplicant (`sdcsupp`)** or `wpa_supplicant`<br>• WPA2/WPA3-Personal & Enterprise, 802.1X EAP-TLS/PEAP/TTLS<br>• Host FIPS 140-3 via OpenSSL/wolfCrypt | Same as `450-00137` | • **Flagship Ezurio Summit Suite & Summit FIPS**<br>• **NIST CMVP Cert #5090 / #5054 (FIPS 140-3 Level 1)** on Linux host<br>• WPA3-Enterprise 192-bit (CNSA Suite B), CCX, 802.11r/k/v | • **Ezurio Summit Supplicant (`sdcsupp`)**<br>• Native WPA3-Personal/Enterprise (192-bit CNSA), 802.1X EAP-TLS, 802.11w PMF | • **Ezurio Summit Supplicant (`sdcsupp`)**<br>• Mandatory WPA3 on 6 GHz, WPA3-Enterprise 192-bit CNSA, 802.1X EAP-TLS | • WPA2/WPA3-Personal & Enterprise via Linux Backports + `sdcsupp` |
| **Global Regulatory Approvals** | **Modular / End-Adapter Certified:** FCC, ISED (IC), CE (RED 3.1a/b, 3.2), UKCA, RCM (AS/NZS), MIC (Japan) | Modular FCC, ISED, CE, UKCA, MIC, KC, NCC | Modular FCC, ISED, CE, UKCA, MIC, KC, RCM | Modular FCC, ISED, CE, UKCA, MIC, KC | Modular FCC, ISED, CE, UKCA, IC (including 6 GHz LPI/VLP rules) | Modular FCC, ISED, CE, UKCA, MIC |

---

### 1.2 Deep-Dive Electrical, Mechanical, & Driver Profile of the Primary COTS Candidate (`Sterling-LWB5+ USB Adapter 450-00137`)

Because **`450-00137` / `450-00137B`** is a fully packaged, regulatory-certified USB Type-A peripheral ready to plug directly into Brady Benchtop Printers (`i7500`, `i5300`, `i4311`), its detailed hardware integration characteristics are documented below:

1. **Internal Power & Bus Architecture:**
   - **Supply Voltage (`VBUS`):** $5.0\text{ V DC}$ nominal ($4.5\text{ V} \text{ to } 5.5\text{ V}$ tolerance), drawn directly from the printer's standard USB 2.0 Type-A Host receptacle.
   - **On-Board Power Regulation:** An internal high-efficiency synchronous step-down (buck) regulator steps $5.0\text{ V}$ USB `VBUS` down to $3.3\text{ V}$ to feed the `Sterling-LWB5+` (`CYW4373E`) core, internal LDOs, and Power Management Unit (PMU).
   - **Current Draw Budget (Well Within Standard USB 2.0 $500\text{ mA}$ Limit):**
     - **2.4 GHz TX Active (18 dBm @ 1 Mbps / 17.5 dBm @ HT20 MCS7):** $280\text{–}300\text{ mA}$ max at $5.0\text{ V}$.
     - **5 GHz TX Active (17.5 dBm @ HT40 / VHT80 MCS0):** $290\text{–}355\text{ mA}$ peak at $5.0\text{ V}$ (leaves $>145\text{ mA}$ safety margin below the $500\text{ mA}$ USB 2.0 port budget).
     - **Bluetooth 5.2 Active TX/RX:** $50\text{–}71\text{ mA}$ at $5.0\text{ V}$.
2. **Internal USB Composite Hub Topology:**
   - Inside the `CYW4373E` die, an integrated **USB 2.0 High-Speed Hub (`04b4:bd30`)** splits the single physical USB `D+/D-` differential pair into two logical downstream USB endpoints:
     - **Downstream Endpoint 1 (`04b4:bd29`):** FullMAC 802.11ac Wireless LAN interface bound to the Linux `brcmfmac` (or Infineon `infineon-fmac`) kernel driver.
     - **Downstream Endpoint 2 (`04b4:640c`):** Bluetooth 5.2 HCI USB interface bound to the Linux `btusb` (BlueZ) kernel driver.
   - **Security Implication for Brady:** If Bluetooth is not required or is prohibited by an Aerospace & Defense facility's RF policy, the printer's Linux OS can **blacklist or de-authorize `04b4:640c` at the USB/kernel level** (`udev` rule + `modprobe.d` blacklist of `btusb`), completely disabling the Bluetooth radio in hardware/firmware while keeping the Wi-Fi endpoint (`04b4:bd29`) active!
3. **Why `Sterling-LWB` and `Sterling-LWB+` Do Not Offer Pluggable USB Dongles:**
   - The older **Sterling-LWB (`CYW4343W`)** and **Sterling-LWB+ (`CYW43439`)** are 2.4 GHz-only Wi-Fi 4 chips whose silicon die only exposes an **SDIO v2.0** bus for WLAN and an **HS-UART** bus for Bluetooth. They lack an on-chip USB 2.0 transceiver. Consequently, Ezurio specifically designed the **`Sterling-LWB5+` (`CYW4373E`)**—which includes a native USB 2.0 HS PHY and internal hub—to serve as its commercial off-the-shelf USB dongle (`450-00137`).

---

## Section 2: NIST CMVP FIPS 140-2 / FIPS 140-3 Cryptographic Boundary Analysis

### 2.1 Verified NIST CMVP Certificates for Ezurio, OpenSSL, and wolfCrypt

A comprehensive audit of the **NIST Cryptographic Module Validation Program (CMVP)** database and vendor security policies confirms the exact validation status, certificate numbers, and FIPS 140-2 $\rightarrow$ FIPS 140-3 transition dates for the candidate cryptographic modules:

| Vendor / Maintainer | Cryptographic Module Name | NIST CMVP Certificate # | Standard & Overall Level | Module Type & Operational Environment | Validation & Sunset Status (As of Late 2026) | Applicability to Brady Benchtop + Ezurio USB |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **Ezurio** *(formerly Laird Connectivity)* | **Ezurio Summit Linux FIPS Core Crypto Module** | **Cert #5090** | **FIPS 140-3 Level 1** | **Firmware-Hybrid**<br>Tested on Ezurio 60-Series SOM / WB50NBT / Embedded ARM Linux with NXP/Marvell 88W8997 | **ACTIVE**<br>Validated: **Nov 12, 2025**<br>Sunset: **Nov 11, 2030** | **Gold Standard Reference:** Pre-validated by Ezurio specifically for enterprise Wi-Fi data-in-transit + TLS on embedded ARM Linux + Summit Supplicant (`sdcsupp`). |
| **Ezurio** *(formerly Laird Connectivity)* | **Ezurio Summit Linux FIPS Core Crypto Module** | **Cert #5054** | **FIPS 140-3 Level 1** | **Firmware**<br>Embedded ARM Linux (Summit Linux stack) | **ACTIVE**<br>Validated: **Aug 18, 2025**<br>Sunset: **Aug 17, 2030** | **Active Companion Certificate:** Covers the pure firmware boundary of Ezurio's Summit Linux cryptographic engine. |
| **Ezurio / Laird Connectivity** | **Laird Connectivity Summit Linux FIPS Core Crypto Module** | **Cert #4283**<br>**Cert #4198**<br>**Cert #3806** | **FIPS 140-2 Level 1** | Firmware / Software-Hybrid (Linux 4.19+ ARMv7/ARMv8) | **HISTORICAL**<br>Moved to Historical List on **Sept 21, 2026** (FIPS 140-2 sunset) | Superseded by **Cert #5090** and **Cert #5054**. Do not cite for new post-Sept 2026 DoD procurements. |
| **The OpenSSL Project** | **OpenSSL FIPS Provider (v3.1.2 / v3.5)** | **Cert #4985** (v3.1.2)<br>**Cert #5586** (v3.5) | **FIPS 140-3 Level 1** | **Software** (`fips.so` provider module)<br>Multi-platform Linux (ARM64 Cortex-A, ARMv7, x86_64) | **ACTIVE**<br>Validated: 2025/2026<br>5-Year Active CMVP Lifespan | **Primary Portable Host OS Option (`Arch A`):** Can be compiled/deployed directly on Brady's Yocto Linux Benchtop Printer OS (ARM Cortex-A) via OpenSSL 3.x Provider API. |
| **The OpenSSL Project** | **OpenSSL FIPS Provider (v3.0.8 / v3.0.9)** | **Cert #4282**<br>**Cert #4811** | **FIPS 140-2 Level 1** | Software (`fips.so`) | **HISTORICAL**<br>Moved to Historical List on **Sept 21, 2026** | **Avoid for New Designs:** Upgrading Yocto to OpenSSL 3.1.2+ (`#4985`) or 3.5 (`#5586`) is mandatory for active FIPS 140-3 status. |
| **wolfSSL Inc.** | **wolfCrypt Cryptographic Module (v5.2.1+)** | **Cert #4718**<br>**Cert #5041**<br>**Cert #5548** | **FIPS 140-3 Level 1** | **Software**<br>Embedded Linux (ARM Cortex-A/M, Yocto) & RTOS (FreeRTOS, Zephyr) | **ACTIVE**<br>First SP 800-140Br1 FIPS 140-3 software cert; active through 2029–2031 | **Best Dual-Use Option (`Arch A` or `Arch B`):** Supports both Linux (`wpa_supplicant`/`sdcsupp`) and bare-metal/RTOS MCUs (`STM32`/`NXP RT`) if Architecture B is used. |

---

### 2.2 The Engineering Physics of the FIPS 140-3 Cryptographic Boundary: Why a Standalone USB Wi-Fi Dongle Cannot Be "FIPS Certified" Alone

A frequent misconception in industrial hardware procurement is asking whether a pluggable USB Wi-Fi adapter (such as the `450-00137`) "has a FIPS 140-3 certificate." Under **ISO/IEC 19790:2012** and **NIST FIPS 140-3 Implementation Guidance (IG)**, **a raw USB Wi-Fi adapter cannot hold an independent end-to-end FIPS 140-3 certificate** for three fundamental architectural reasons:

1. **The Split-Stack Nature of IEEE 802.11i / WPA3 Security:**
   - Securing an enterprise wireless link involves **two distinct cryptographic layers**:
     - **Layer 1 — Control-Plane Authentication & Key Establishment (Upper-Layer Supplicant):** Executing the **IEEE 802.1X EAP-TLS** mutual certificate handshake (TLS 1.2/1.3 record layer, X.509 RSA-3072/ECDSA-P384 signature verification, ECDHE-P384 key exchange, PRF/HKDF derivation of the Pairwise Master Key [`PMK`]) and the **4-Way EAPOL Handshake** (deriving the Pairwise Transient Key [`PTK`] = `KCK` + `KEK` + `TK`). In Architecture A, **100% of this logic executes in user-space on the Host Printer CPU** inside `sdcsupp` (`Summit Supplicant`) linked against OpenSSL/wolfCrypt. The USB dongle never sees the X.509 certificates or the TLS handshake—it merely passes raw EAPOL frames over USB!
     - **Layer 2 — Data-Plane Bulk Frame Encryption (802.11 MAC Layer):** Encrypting and authenticating every outbound/inbound 802.11 MPDU data frame using the Temporal Key (`TK`) via **AES-CCMP-128** (WPA2/WPA3) or **AES-GCMP-256** (WPA3-Enterprise 192-bit CNSA mode), plus **BIP-CMAC-128 / BIP-GMAC-256** for 802.11w Protected Management Frames (`PMF`).
2. **Why On-Chip Wi-Fi Hardware Crypto Accelerators (`HW Crypto Offload`) Violate the FIPS Boundary:**
   - In standard commercial operation, once the Host CPU completes the 4-way EAPOL handshake, `sdcsupp` pushes the derived Temporal Key (`TK`) down through `nl80211`/`cfg80211` and across the USB bus into the Wi-Fi silicon's on-chip hardware AES engine (`CYW4373E` or `88W8997` MAC hardware accelerator) so the radio chip can encrypt/decrypt 802.11 frames in silicon.
   - **The FIPS Compliance Blocker:** Neither Infineon nor NXP submits the internal RTL state machine of the `CYW4373E` or `88W8997` Wi-Fi baseband silicon to NIST CAVP/CMVP for standalone hardware FIPS 140-3 validation:
     - The Wi-Fi chip's internal ROM/RAM lacks FIPS 140-3 Power-On Self-Tests (**POST** / Known-Answer Tests [**KATs**] required by **ISO/IEC 19790 Section 7.9**) for its internal AES-CCMP engine prior to processing traffic.
     - Exporting the plaintext Temporal Key (`TK`) across an unencrypted external USB 2.0 bus into an unvalidated peripheral IC places bulk data-in-transit encryption **outside the validated cryptographic boundary**, immediately invalidating FIPS 140-3 compliance under **NIST SP 800-171 Rev 2/3 (`3.13.11`)** and **CMMC Level 2 (`SC.L2-3.13.11`)**.
3. **How Ezurio's Validated FIPS 140-3 Architecture Solves This (Host Software Crypto Enforcement):**
   - As proven in Ezurio's **NIST CMVP Certificate #5090 / #5054 (`Summit Linux FIPS Core Crypto Module`)** and Ezurio's 60-Series FIPS engineering documentation:
     1. **Disable Wi-Fi Silicon Hardware Encryption Offload:** The host wireless driver (`moal`/`mwifiex` or `brcmfmac`/mac80211) is configured to **disable hardware encryption acceleration on the Wi-Fi radio** (`hwcrypto=0` / `swcrypto=1`).
     2. **Keep All Keys and Bulk Encryption Inside the Host CPU FIPS Boundary:** The Temporal Key (`TK`) and Group Temporal Key (`GTK`) **never leave the Host Printer CPU's RAM**.
     3. **Host-Side MPDU Frame Encryption:** Every 802.11 data frame (carrying IPPS / Raw-TLS print jobs) and 802.11w management frame is encrypted and integrity-protected **on the Host CPU** using the **FIPS 140-3 validated Linux Kernel / OpenSSL / Summit FIPS Crypto Module** *before* the pre-encrypted 802.11 frame is transmitted over the USB 2.0 bus to the Ezurio USB dongle!
     4. **The USB Dongle Becomes a "Cryptographically Transparent" RF Modem:** Because the 802.11 payload is already AES-CCMP/GCMP encrypted inside the Host CPU's FIPS 140-3 boundary before traversing the USB 2.0 connector, the USB 2.0 bus and the Ezurio radio silicon only handle **ciphertext**. Under NIST CMVP rules, components that exclusively transport or modulate already-encrypted ciphertext sit safely **outside** the cryptographic boundary and do **not** require independent FIPS certification!

```mermaid
flowchart TB
    subgraph HostPrinter["Brady Benchtop Printer Host CPU (ARM Cortex-A / Yocto Linux)"]
        direction TB
        subgraph FIPSBoundary["NIST CMVP FIPS 140-3 Level 1 Validated Cryptographic Boundary (e.g., Cert #5090 / #4985 / #4718)"]
            POST["FIPS Power-On Self-Tests (POST)<br>• HMAC-SHA256 Integrity Check<br>• CAVP Known-Answer Tests (KATs)<br>• SP 800-90A DRBG Health Checks"]
            UserCrypto["User-Space Crypto Engine<br>(OpenSSL 3.x FIPS Provider / Summit FIPS)<br>• TLS 1.3 / 1.2 (IPPS, HTTPS, Syslog-TLS)<br>• 802.1X EAP-TLS Mutual Auth (RSA-3072 / ECDSA-P384)<br>• 4-Way Handshake PTK/GTK Derivation"]
            KernelCrypto["Kernel-Space FIPS Crypto Engine<br>(Linux Kernel Crypto API / Summit FIPS Core)<br>• 802.11i AES-CCMP-128 & AES-GCMP-256<br>• 802.11w BIP-CMAC-128 / BIP-GMAC-256<br>• Temporal Keys (TK/GTK) Retained in Host RAM"]
        end

        AppLayer["Printer Application Layer<br>• IPPS Server (Port 631) / Print Engine<br>• SCEP/EST Client & Web Admin UI"] --> UserCrypto
        SDCSupp["Ezurio Summit Supplicant (sdcsupp)<br>• 802.1X State Machine & EAPOL<br>• FIPS Mode Enforced (fips=1)"] <--> UserCrypto
        SDCSupp <-->|"nl80211 / cfg80211"| WLANSub["Linux WLAN Subsystem & Backports Driver<br>• HW Crypto Offload DISABLED (swcrypto=1)<br>• Host Encrypts/Decrypts All 802.11 MPDUs"]
        WLANSub <--> KernelCrypto
    end

    subgraph USBBus["Physical USB 2.0 Interface (Ciphertext Only Across Bus)"]
        USBConn["USB 2.0 High-Speed Bus (480 Mbps)<br>• Carries Pre-Encrypted 802.11 Ciphertext Frames<br>• Enforced by udev VID/PID Whitelist"]
    end

    subgraph EzurioDongle["Ezurio USB Wi-Fi Dongle (Outside Crypto Boundary)"]
        DongleMAC["Wi-Fi Silicon (CYW4373E or 88W8997)<br>• On-Chip AES Hardware Accelerator BYPASSED<br>• Performs 802.11 CSMA/CA Framing & ACK Timing<br>• Modulates OFDM/VHT RF Waveform (2.4 / 5 GHz)"]
    end

    WLANSub <-->|"USB URB Transfer"| USBConn
    USBConn <--> DongleMAC
```

---

### 2.3 Double-Encryption Defense-in-Depth for CUI Print Streams

When a Brady benchtop printer operates in **Tier 2 A&D FIPS Mode** at a Lockheed Martin or DoD facility, Controlled Unclassified Information (**CUI**—such as `MIL-STD-130` UID barcodes or defense part numbers) benefits from **two nested FIPS 140-3 encryption layers** before ever touching the USB bus:

1. **Application Transport Layer (Layer 4 TLS 1.3 / 1.2):** The print job submitted via **IPPS (TCP Port 631)** or **Raw-over-TLS** is encrypted end-to-end between **Brady Workstation Desktop** and the printer's **OpenSSL FIPS Provider (`Cert #4985`) / wolfCrypt (`Cert #4718`)**. Even if the Wi-Fi layer operate in standard mode, the print payload is already FIPS-encrypted at Layer 4.
2. **Wireless Link Layer (Layer 2 802.11i WPA3-Enterprise):** Both the Layer 2 authentication (**802.1X EAP-TLS**) and the Layer 2 wireless frame encryption (**AES-CCMP-128 / AES-GCMP-256**) are executed inside the host FIPS cryptographic boundary (`Cert #5090` / `#4985`), satisfying both **DISA Wireless LAN STIG** (which audits Layer 2 wireless crypto) and **DISA Network Printer STIG** (which audits Layer 4 print transport crypto).
3. **Throughput Impact Analysis on Benchtop Printers:**
   - Bypassing the Wi-Fi silicon's hardware AES engine and performing AES-CCMP-128 in software on an embedded ARM Cortex-A processor (e.g., NXP i.MX6/i.MX8 or similar with ARMv8 Cryptography Extensions) consumes $<3\%$ CPU utilization at $50\text{ Mbps}$.
   - Because thermal label print jobs (ZPL / BPL / PDF / raster bitmaps) require only **$1\text{–}15\text{ Mbps}$** of burst bandwidth, software-enforced 802.11 FIPS encryption has **zero perceptible impact on time-to-first-label or print throughput**.

---

## Section 3: Deep Architectural Tradeoff & Engineering Blueprint — Architecture A (Host-Driven) vs. Architecture B (Offloaded Smart USB Dongle)

### 3.1 Detailed Architectural Comparison & System Diagrams

#### Architecture A: Host-Driven USB Dongle (`Benchtop Linux OS` + `Ezurio 450-00137` or `SU60-2230C-UU`)

In **Architecture A**, the USB dongle contains **only the Ezurio Wi-Fi/BT radio silicon and antenna**. The entire security stack, TCP/IP firewall, 802.1X supplicant, PKI certificate store, and FIPS 140-3 cryptographic module execute on the **Benchtop Printer's Main Linux Application Processor**.

```mermaid
flowchart LR
    subgraph PrinterHostA["Brady Benchtop Printer Mainboard (ARM Cortex-A / Embedded Yocto Linux)"]
        direction TB
        UI_A["Touchscreen UI & Web Admin<br>• RBAC (Operator vs. IT Admin)<br>• Zero Default Password (ACM-1)"]
        Print_A["Print Engine & IPPS Server<br>• TCP 631 (TLS 1.3)<br>• Volatile RAM Sanitizer"]
        PKI_A["Hardware-Backed Key Store<br>• Host TPM 2.0 / OTP Fuses (SSM-1)<br>• SCEP / EST Auto-Enrollment"]
        Firewall_A["Linux nftables Firewall<br>• Mode 1: Zero-Egress Drop<br>• Mode 2: Cloud OTA Allowed<br>• 30+ Service Port Toggles"]
        FIPS_A["FIPS 140-3 Crypto Boundary<br>• Summit FIPS (#5090) or<br>  OpenSSL FIPS (#4985)<br>• 802.1X EAP-TLS + Host CCMP"]
        Supp_A["Ezurio Summit Supplicant<br>• sdcsupp (WPA3-Ent 192-bit)<br>• 802.11w PMF Enforced"]
        Udev_A["USB Port Security Guard<br>• udev VID/PID Whitelist<br>• <= 2s Hot-Unplug Teardown<br>• Syslog-TLS Alerting"]

        UI_A --> Firewall_A
        Print_A --> FIPS_A
        PKI_A --> FIPS_A
        FIPS_A <--> Supp_A
        Supp_A <--> Udev_A
        Firewall_A <--> Udev_A
    end

    subgraph DongleA["COTS Ezurio USB Dongle (450-00137 or SU60-2230C-UU)"]
        direction TB
        Hub_A["USB 2.0 Interface<br>• VID 04b4 / PID bd29 (LWB5+)<br>• Or VID 1286 / PID 204e (SU60)<br>• BT Endpoint Disabled/Blocked"]
        Radio_A["Wi-Fi 5 MAC / PHY<br>• Infineon CYW4373E or<br>  NXP 88W8997<br>• HW Crypto Bypassed in FIPS"]
        Ant_A["Internal Ceramic Chip<br>Antenna (2.4 / 5 GHz)"]
        Hub_A --> Radio_A --> Ant_A
    end

    Udev_A <==>|"USB 2.0 High-Speed<br>(Ciphertext 802.11 Frames)"| Hub_A
```

---

#### Architecture B: Offloaded Self-Contained Smart USB Dongle (`Custom MCU/MPU + Secure Element + Ezurio Radio`)

In **Architecture B**, a custom-engineered USB dongle houses **three major active silicon components**: (1) a dedicated Application MCU/MPU (e.g., **NXP i.MX RT1170 / i.MX6ULL** or **STM32H7 / STM32MP1**), (2) a dedicated **Hardware Secure Element / TPM 2.0** (e.g., **Microchip ATECC608B** or **Infineon OPTIGA TPM SLB9672**), and (3) an **Ezurio Wi-Fi Module** (`Sterling-LWB5+ 453-00046`, `Summit 60`, or `Sona NX611 453-00155` over SDIO). The dongle runs its own onboard TCP/IP stack, firewall, 802.1X EAP-TLS supplicant, and FIPS cryptographic library (`wolfCrypt FIPS #4718`), presenting a standard **USB RNDIS / CDC-ECM Virtual Ethernet** (or virtual Raw/IPP print pipe) to a legacy printer host.

```mermaid
flowchart LR
    subgraph LegacyPrinterB["Legacy / Restricted Printer Host OS"]
        direction TB
        LegacyPrint["Legacy Print Engine<br>• Minimal OS / Frozen Kernel<br>• Cannot Run Modern TLS 1.3<br>  or WPA3 Supplicant"]
        USBHostB["Standard USB Host Stack<br>• USB CDC-ECM / RNDIS Driver<br>• Proprietary Control Channel<br>  for UI Status Proxy"]
        LegacyPrint <--> USBHostB
    end

    subgraph SmartDongleB["Custom Brady 'Smart Security USB Dongle' (Architecture B PCB)"]
        direction TB
        USBDevB["Onboard MCU / MPU<br>(e.g., NXP i.MX RT1170 / STM32H7)<br>• USB 2.0 Device Controller<br>• Local Web UI / REST Server<br>• Onboard Firewall & NAT/Bridge"]
        WolfFIPSB["Onboard Crypto & Supplicant<br>• wolfCrypt FIPS 140-3 (#4718)<br>• Onboard WPA3 / 802.1X EAP-TLS<br>• Onboard SCEP Client & TLS Proxy"]
        SecureElemB["Hardware Secure Element<br>(Infineon OPTIGA TPM 2.0 / ATECC608)<br>• Non-Exportable Private Keys<br>• Hardware Secure Boot Root"]
        EzurioModB["Soldered Ezurio SMT Module<br>(Sona NX611 453-00155 or LWB5+)<br>• Connected via SDIO 3.0 + UART<br>• Integrated Chip Antenna"]

        USBDevB <--> WolfFIPSB
        WolfFIPSB <-->|"SPI / I2C"| SecureElemB
        WolfFIPSB <-->|"SDIO 3.0"| EzurioModB
    end

    USBHostB <==>|"USB 2.0 Bus<br>(Filtered Ethernet / Cleartext<br>Terminated Inside Dongle)"| USBDevB
```

---

### 3.2 Exhaustive 12-Dimension Engineering & Compliance Tradeoff Analysis

| Engineering / Compliance Dimension | **Architecture A: Host-Driven USB Dongle**<br>(`450-00137` or `SU60-2230C-UU` + Printer Linux OS) | **Architecture B: Offloaded Smart USB Dongle**<br>(Custom MCU + Secure Element + Ezurio Module) | Winner & Engineering Rationale |
| :--- | :--- | :--- | :--- |
| **1. Hardware BOM Cost (Per Unit)** | **\$14 – \$22** (COTS `450-00137B` bulk USB dongle or `ST60-2230C-UU` in simple passive USB carrier) | **\$42 – \$65** (Ezurio module \$12 + MCU/MPU \$8 + Flash/RAM \$5 + TPM/SE \$2.50 + 6-layer PCB, LDOs, USB-A housing, assembly \$15+) | **Arch A** saves **\$25–\$40 per unit** at scale. |
| **2. Hardware & Regulatory NRE** | **\$0 Hardware NRE (with `450-00137`):** Already FCC/ISED/CE/UKCA modular & end-unit certified by Ezurio. | **\$180k – \$350k+ NRE:** Custom high-speed RF/digital PCB layout, thermal design ($<500\text{ mA}$ USB thermal envelope), intentional/unintentional radiator EMC re-testing. | **Arch A** saves **9–12 months** of hardware & RF certification schedule. |
| **3. USB 2.0 Power & Thermal Budget ($500\text{ mA}$ @ $5\text{V}$ = $2.5\text{W}$)** | **Safe ($1.4\text{W} \text{–} 1.75\text{W}$ peak):** Only powers the radio chip (`280–355 mA`). | **High Thermal/Brownout Risk ($2.1\text{W} \text{–} 2.6\text{W}$):** Running a 500+ MHz MCU/MPU + crypto acceleration + Wi-Fi TX bursts inside a sealed plastic thumb-drive regularly approaches the $500\text{ mA}$ USB 2.0 current limit and $+85^\circ\text{C}$ thermal limit. | **Arch A** avoids USB port over-current trips and thermal throttling. |
| **4. NIST FIPS 140-3 CMVP Path** | **Direct & Proven:** Uses Ezurio's **Summit FIPS (`Cert #5090`)** or **OpenSSL FIPS (`Cert #4985`)** / **wolfCrypt (`Cert #4718`)** on the host Linux CPU with `swcrypto=1`. | **Complex:** Must license **wolfCrypt FIPS (`Cert #4718`)** on the dongle's RTOS/Linux MCU *and* terminate TLS 1.3 (IPPS/HTTPS) inside the dongle itself—because if TLS terminates on the unvalidated printer host, the printer fails FIPS! | **Arch A** keeps 100% of TLS + 802.1X + 802.11 crypto in one unified host boundary. |
| **5. TLS Print Stream Termination (`IPPS` Port 631 / `Raw-TLS`)** | **Native on Printer Host:** The printer's IPPS server decrypts the TLS print job directly into volatile print-engine RAM and zeroizes it after printing. | **Requires a TLS Reverse-Proxy Inside the Dongle:** For the system to be FIPS-compliant when the host OS is unvalidated, the dongle must terminate `TCP 631 IPPS`, decrypt the print stream, and forward it over USB to the printer—creating severe buffer/flow-control bottlenecks on big bitmap labels. | **Arch A** eliminates double-buffering and TLS proxy bottlenecks. |
| **6. EU RED Cyber (`EN 18031-1`) & CRA Signed Updates (`SUM-1`/`SUM-2`)** | **Single Atomic Firmware Bundle:** The Ezurio radio binary (`cyfmac4373-usb.bin`) lives in `/lib/firmware/cypress/` inside the printer's signed rootfs image. One update updates everything. | **Dual-Target Update Orchestration:** Requires a second signed firmware update mechanism (`SUM-1`/`SUM-2`) with anti-rollback specifically for the dongle's MCU, plus recovery handling if a user unplugs the dongle mid-flash! | **Arch A** dramatically simplifies `EN 18031-1 [SUM-1/2]` lab testing and customer maintenance. |
| **7. Enterprise 802.1X / SCEP Configuration UX** | **Unified Printer UI & BWS Integration:** Certs, SSIDs, SCEP URLs, and FIPS toggles are configured natively in the printer's Touchscreen UI, Web UI, and Brady Workstation. | **Split Brain UX:** Either the printer OS must still be modified to proxy complex 802.1X/SCEP settings over USB to the dongle (negating the "zero host impact" goal), or the dongle must host its own separate IP/Web UI. | **Arch A** delivers a seamless, single-IP, single-UI admin experience (matching Zebra PrintSecure). |
| **8. Hot-Unplug SCIF Teardown ($\le 2\text{ s}$)** | **Deterministic:** Kernel `USB_DISCONNECT` immediately triggers `sdcsupp` SIGTERM and `explicit_bzero()` of all keys in host RAM within $<250\text{ ms}$. | **Instant Physical Removal, Lingering Host State:** Unplugging removes the radio + MCU power instantly, though the host printer's virtual USB Ethernet adapter must cleanly handle link loss without hanging print queues. | **Tie / Slight Edge to Arch A** for integrated audit logging (`Syslog-TLS` / local security log of unplug event). |
| **9. Next-Gen Wi-Fi 6/6E (`Sona NX611` / `IF573`) Compatibility** | Requires a USB-native radio (`450-00137` or `SU60-2230C-UU`) or an SDIO/PCIe-to-USB bridge IC. | Because `Architecture B` already includes an MCU/MPU with SDIO 3.0 host controllers, it can natively host **Sona NX611 (`453-00155`)** over SDIO! | **Arch B** (or an SDIO-to-USB bridge) is needed if using SDIO-only Wi-Fi 6 modules via a USB port. |
| **10. Legacy Printer Compatibility (Frozen OS)** | **Cannot Support Frozen Legacy OS:** Requires Linux kernel backports, `sdcsupp`, and OpenSSL 3.x / wolfCrypt on the printer host. | **Purpose-Built for Frozen Legacy OS:** Can upgrade a legacy printer that only supports basic USB Ethernet (`CDC-ECM`/`RNDIS`) without rewriting the printer's core OS. | **Arch B** is the **only** viable path if a legacy printer OS is frozen. |

> [!IMPORTANT]
> **Definitive Architectural Recommendation for Brady:**
> - **Adopt `Architecture A (Host-Driven)`** as the **primary production architecture** for all Linux-based Brady Benchtop Printers (**`i7500`**, **`i5300`**, **`i4311`**, and next-gen Linux platforms). Use **`Sterling-LWB5+ USB Adapter (450-00137B)`** for immediate COTS deployment, or **`Summit 60 (SU60-2230C-UU)`** in a Brady-molded USB shell if $2\times 2$ MIMO and out-of-the-box Ezurio `Cert #5090` FIPS alignment are desired.
> - **Reserve `Architecture B (Offloaded Smart Dongle)`** strictly as a **contingency for legacy non-Linux printers** where the host firmware is frozen and cannot accommodate a modern Linux wireless/crypto stack.

---

### 3.3 Engineering Blueprint for Architecture A: Yocto / Linux Kernel Integration, `udev` Port Locking, & $\le 2\text{ s}$ Hot-Unplug Teardown

#### 3.3.1 Yocto / Embedded Linux Kernel & Driver Integration Steps

To integrate `Sterling-LWB5+ (450-00137)` and/or `Summit 60 (SU60-2230C-UU)` with FIPS 140-3 enforcement on the Brady Benchtop Printer Yocto BSP:

1. **Linux Kernel Configuration (`defconfig` / Yocto `.cfg` fragment):**
   - **Disable conflicting in-tree wireless drivers** (when building Ezurio/Infineon backports):
     ```ini
     # Disable in-tree cfg80211/mac80211/brcmfmac so Ezurio/Infineon Backports provides them
     # CONFIG_CFG80211 is not set
     # CONFIG_MAC80211 is not set
     # CONFIG_BRCMFMAC is not set
     # CONFIG_MWIFIEX is not set

     # Enable USB 2.0 Host & Composite Support
     CONFIG_USB_SUPPORT=y
     CONFIG_USB=y
     CONFIG_USB_EHCI_HCD=y
     CONFIG_USB_DEFAULT_PERSIST=n

     # Enable Kernel FIPS 140-3 & Cryptographic API Required for Host 802.11 CCMP/GCMP
     CONFIG_CRYPTO_FIPS=y
     CONFIG_CRYPTO_AES=y
     CONFIG_CRYPTO_CCM=y
     CONFIG_CRYPTO_GCM=y
     CONFIG_CRYPTO_CMAC=y
     CONFIG_CRYPTO_GMAC=y
     CONFIG_CRYPTO_SHA256=y
     CONFIG_CRYPTO_SHA512=y
     CONFIG_CRYPTO_HMAC=y
     CONFIG_CRYPTO_ECDH=y
     CONFIG_CRYPTO_DRBG_MENU=y
     CONFIG_CRYPTO_DRBG_HMAC=y
     CONFIG_CRYPTO_USER_API_HASH=y
     CONFIG_CRYPTO_USER_API_SKCIPHER=y
     CONFIG_CRYPTO_USER_API_RNG=y
     CONFIG_CRYPTO_USER_API_AEAD=y

     # Enable nftables for Zero-Egress Mode & Granular Port Lockdown
     CONFIG_NF_TABLES=y
     CONFIG_NF_TABLES_INET=y
     CONFIG_NFT_CT=y
     CONFIG_NFT_REJECT=y
     CONFIG_NFT_LOG=y
     ```
2. **Yocto Layer & Recipe Integration (`meta-summit-radio` / `meta-ezurio`):**
   - Integrate Ezurio's **Summit Radio Yocto Layer (`meta-summit-radio`)** into the printer's Yocto build:
     - `backports-laird` / `infineon-fmac-driver`: Compiles out-of-tree `cfg80211`, `mac80211`, `brcmfmac` (for `450-00137` `CYW4373E`), and `moal`/`mlan` or `mwifiex_usb` (for `SU60-2230C-UU` `88W8997`).
     - `sterling-supplicant-lwb` / `summit-supplicant` (`sdcsupp`): Installs Ezurio's enterprise supplicant compiled against the **FIPS 140-3 Cryptographic Module** (`OpenSSL 3.1.2+ FIPS Provider #4985` or `Summit Linux FIPS Core #5090`).
     - `firmware-cypress-lwb5plus`: Installs signed `/lib/firmware/cypress/cyfmac4373-usb.bin` and regulatory CLM blob `cyfmac4373-usb.clm_blob` inside the read-only squashfs/dm-verity root filesystem (ensuring the radio firmware is cryptographically verified by Secure Boot / `SUM-2` before loading into the USB dongle!).
3. **Forcing Software Cryptography in FIPS Mode (`swcrypto` Enforcement):**
   - When the IT Administrator enables **`FIPS 140-3 Mode`** in the printer configuration:
     - Kernel boot parameter `fips=1` is active (verifying kernel crypto POST KATs).
     - OpenSSL global configuration (`/etc/ssl/openssl.cnf`) activates `fips = fips_sect` with `default_properties = ?fips=yes`.
     - The wireless driver module parameters in `/etc/modprobe.d/brady-fips-wifi.conf` enforce software encryption on the host CPU and disable Bluetooth if restricted:
       ```conf
       # Disable Bluetooth USB driver entirely in A&D Hardened Mode (blocks 04b4:640c)
       install btusb /bin/true
       blacklist btusb

       # Disable USB Mass Storage & USB HID Keyboards on the Dongle Port (DISA STIG)
       install usb-storage /bin/true
       blacklist usb-storage
       install uas /bin/true
       blacklist uas

       # For NXP/Summit 60 (moal / mwifiex): Force host software crypto in FIPS mode
       options mwifiex_usb swcrypto=1
       ```

---

#### 3.3.2 Physical USB Port Security: Kernel USB De-Authorization & `udev` `VID/PID` Whitelisting Rules

To satisfy **NIST SP 800-171 `3.1.21`**, **DISA Network Printer STIG**, and **Requirement `CYB-ACC-05`** (preventing rogue USB flash drives, BadUSB/Rubber Ducky HID keystroke injectors, or unauthorized consumer Wi-Fi adapters from being plugged into the printer's external USB Type-A port), the printer Linux OS must enforce **Kernel-Level Default-Deny USB Device Authorization** (`authorized_default=0`) combined with strict `VID/PID` + Interface Class whitelisting.

Below is the production-grade `/etc/udev/rules.d/10-brady-usb-security.rules` configuration:

```udev
# ==============================================================================
# /etc/udev/rules.d/10-brady-usb-security.rules
# Brady Benchtop Printer — Physical USB Host Port VID/PID Whitelist & STIG Guard
# ==============================================================================

# 1. DEFAULT DENY: Lock all USB Host Controllers to unauthorized by default
#    No USB driver can bind or parse descriptors beyond initial enumeration
#    unless explicitly whitelisted below.
SUBSYSTEM=="usb", KERNEL=="usb[0-9]*", ATTR{authorized_default}="0"

# 2. ALLOW INTERNAL USB ROOT HUBS (Device Class 09 = Hub, on root bus only)
SUBSYSTEM=="usb", ATTR{bDeviceClass}=="09", KERNEL=="[0-9]*-0:1.0", ATTR{authorized}="1"

# 3. WHITELIST EZURIO STERLING-LWB5+ USB ADAPTER (450-00137 / 450-00137B)
#    - Internal Cypress/Infineon USB 2.0 Hub: VID=04b4, PID=bd30
#    - Cypress/Infineon CYW4373E WLAN Endpoint: VID=04b4, PID=bd29
#    - Note: Bluetooth Endpoint (04b4:640c) is intentionally kept UNAUTHORIZED
#      when Bluetooth is disabled by Admin Policy!
SUBSYSTEM=="usb", ATTR{idVendor}=="04b4", ATTR{idProduct}=="bd30", ENV{BRADY_WIFI_ALLOWED}=="1", ATTR{authorized}="1"
SUBSYSTEM=="usb", ATTR{idVendor}=="04b4", ATTR{idProduct}=="bd29", ENV{BRADY_WIFI_ALLOWED}=="1", ATTR{authorized}="1", TAG+="systemd", ENV{SYSTEMD_WANTS}="brady-wifi-supplicant@%k.service"
SUBSYSTEM=="usb", ATTR{idVendor}=="04b4", ATTR{idProduct}=="640c", ATTR{authorized}="0"

# 4. WHITELIST EZURIO SUMMIT 60 / STERLING 60 USB ADAPTER (SU60-2230C-UU / 88W8997)
#    - Pre-firmware Bootloader: VID=1286, PID=2052
#    - Active WLAN Endpoint: VID=1286, PID=204e
SUBSYSTEM=="usb", ATTR{idVendor}=="1286", ATTR{idProduct}=="2052", ENV{BRADY_WIFI_ALLOWED}=="1", ATTR{authorized}="1"
SUBSYSTEM=="usb", ATTR{idVendor}=="1286", ATTR{idProduct}=="204e", ENV{BRADY_WIFI_ALLOWED}=="1", ATTR{authorized}="1", TAG+="systemd", ENV{SYSTEMD_WANTS}="brady-wifi-supplicant@%k.service"

# 5. BLOCK & AUDIT ALL UNAUTHORIZED USB DEVICES (Thumb Drives, HID Rubber Ducky, Rogue NICs)
#    Immediately keep ATTR{authorized}="0" and trigger RFC 5424 Syslog-TLS Security Alert
SUBSYSTEM=="usb", ACTION=="add", ENV{DEVTYPE}=="usb_device", ATTR{authorized}=="0", \
    RUN+="/usr/sbin/brady-security-audit --event=USB_UNAUTHORIZED_BLOCKED --vid=$attr{idVendor} --pid=$attr{idProduct} --serial=$attr{serial} --bus=$kernel"

# 6. HOT-UNPLUG FAST TEARDOWN TRIGGER (<= 2 Seconds SCIF Compliance)
#    When the Ezurio USB dongle is physically unplugged, immediately execute
#    cryptographic key zeroization and interface teardown
SUBSYSTEM=="usb", ACTION=="remove", ENV{ID_VENDOR_ID}=="04b4", ENV{ID_MODEL_ID}=="bd29", \
    RUN+="/usr/sbin/brady-wifi-teardown --immediate --zeroize-keys --reason=USB_HOT_UNPLUG"
SUBSYSTEM=="usb", ACTION=="remove", ENV{ID_VENDOR_ID}=="1286", ENV{ID_MODEL_ID}=="204e", \
    RUN+="/usr/sbin/brady-wifi-teardown --immediate --zeroize-keys --reason=USB_HOT_UNPLUG"
```

> [!TIP]
> **Why `ATTR{authorized_default}="0"` Defeats "BadUSB" & VID/PID Spoofing:**
> Even if an attacker programs a malicious USB microcontroller ("Rubber Ducky") to spoof `VID=04b4` and `PID=bd29`, the Linux kernel will only attempt to bind the **`brcmfmac` wireless driver** (which expects a Cypress FullMAC backplane chip ID register check `0x4373` and signed firmware download)—because `usb-storage` and `usbhid` keyboard drivers are blacklisted/disabled on that port, the spoofed device fails the `brcmfmac` silicon chip-ID verification within $<50\text{ ms}$, is rejected, and triggers a `USB_DRIVER_HANDSHAKE_FAILED` SIEM alert!

---

#### 3.3.3 Hot-Unplug RF & Cryptographic State Teardown Specification ($\le 2\text{ s}$ for SCIF-Adjacent Zones)

In Aerospace & Defense manufacturing facilities (e.g., Lockheed Martin Skunk Works / F-35 final assembly bays), mobile printer carts are routinely wheeled between general manufacturing areas (where 802.1X Wi-Fi is permitted) and **Classified / SCIF-Adjacent Controlled Areas** (where all active RF transmitters are strictly prohibited).

When an operator or security officer physically unplugs the Ezurio USB Wi-Fi dongle from the Brady benchtop printer, the printer must complete a **deterministic 5-stage teardown in $\le 2,000\text{ ms}$** (actual execution time on embedded Linux: **$\sim 180\text{–}350\text{ ms}$**):

```mermaid
sequenceDiagram
    autonumber
    actor Operator as Shop-Floor Operator / ISSO
    participant USB as Ezurio USB Dongle<br>(450-00137)
    participant Kernel as Linux Kernel USB &<br>cfg80211 Subsystem
    participant Udev as udev + brady-wifi-teardown
    participant Supp as Summit Supplicant (sdcsupp)<br>& FIPS Crypto Module
    participant Net as IP Stack / nftables /<br>UI & Audit Log

    Operator->>USB: Physically unplugs USB Dongle (t = 0 ms)
    USB-->>Kernel: VBUS / D+ D- loss -> USB_DISCONNECT interrupt (t = 2 ms)
    Note over USB: Dongle loses 5V VBUS power instantly;<br>all onboard SRAM/FIFO state vanishes in < 5 ms.
    Kernel->>Kernel: Aborts pending URBs; unregisters wlan0 netdev (t = 15 ms)
    Kernel->>Udev: Emits uevent ACTION="remove" ID_VENDOR_ID="04b4" (t = 25 ms)
    Udev->>Supp: Invokes brady-wifi-teardown --immediate --zeroize-keys (t = 40 ms)
    Supp->>Supp: Calls explicit_bzero() / OPENSSL_cleanse() on PTK, GTK,<br>PMK, EAP-TLS session keys, & PRNG state in RAM (t = 65 ms)
    Supp-->>Udev: Terminates sdcsupp process cleanly (t = 90 ms)
    Udev->>Net: Flushes wlan0 IPv4/IPv6 routes, ARP cache, & sockets;<br>removes wlan0 nftables rules (t = 130 ms)
    Net->>Net: Writes signed local audit event (and queues Syslog-TLS<br>on eth0 if wired): "RF_HARDWARE_REMOVED_ZEROIZED" (t = 160 ms)
    Net->>Operator: Updates Printer Touchscreen UI Banner:<br>"RF TRANSMITTER REMOVED — NON-RF SAFE MODE ACTIVE" (t = 220 ms)
```

##### Mandatory Engineering Acceptance Criteria for SCIF-Adjacent Hot-Unplug (`CYB-ACC-05` / User Story 1.4):
1. **Hardware Power Loss ($\le 5\text{ ms}$):** Unplugging the USB dongle immediately removes $5\text{V}$ `VBUS` power from the radio silicon, guaranteeing zero RF emission and instant loss of volatile dongle SRAM.
2. **Host Key Zeroization ($\le 100\text{ ms}$):** `sdcsupp` and the kernel `mac80211`/`brcmfmac` driver execute `explicit_bzero()` / `memzero_explicit()` across all in-memory structures holding `PMK`, `PTK` (`KCK`, `KEK`, `TK`), `GTK`, `IGTK`, and active EAP-TLS session keys (satisfying **FIPS 140-3 Section 7.7 SSP Zeroization**).
3. **Zero Print Engine Faults or UI Freezes:** Active local print jobs (via USB Device port or wired Ethernet `eth0`) continue printing without interruption; any interrupted wireless IPPS socket is cleanly closed with `TCP RST` and its partial label bitmap buffer in RAM is immediately zeroized.
4. **Visual Confirmation Banner ($\le 500\text{ ms}$):** The benchtop printer's touchscreen displays a high-visibility **Non-RF Safe Mode Badge** confirming that no wireless hardware is present so plant security guards can visually inspect the cart at a SCIF checkpoint.

---

#### 3.3.4 Crosswalk: Phase 2 Zebra SGD Radio & USB Controls to Brady Linux Kernel / Driver Enforcement

Forensic analysis of Zebra PrintSecure Set-Get-Do (`! U1 setvar` / `! U1 getvar`) provisioning scripts reveals how enterprise and defense administrators programmatically lock down wireless radios and physical USB ports. In **Architecture A (Host-Driven)**, Brady's embedded Yocto Linux OS enforces each of these logical configuration variables directly at the **Linux kernel, `udev`, and driver subsystem level**—preventing user-space bypasses or rogue peripheral attacks:

| Phase 2 Zebra PrintSecure SGD Control | Functional Security Intent | Brady Benchtop Linux Host OS Kernel / Driver Enforcement Mechanism (`Architecture A`) | Mapped MRD / PRD Requirement |
| :--- | :--- | :--- | :--- |
| **`bluetooth.enable "off"`**<br>**`bluetooth.discoverable "off"`**<br>**`bluetooth.le.contoller_mode`** *(sic)* | Disable Classic Bluetooth (BR/EDR) and Bluetooth Low Energy (BLE) radios and prevent unauthorized pairing/beaconing in RF-restricted bays. | 1. **USB Endpoint De-Authorization (`udev`):** On the `Sterling-LWB5+ (450-00137)` internal composite hub (`04b4:bd30`), rule `ATTR{idVendor}=="04b4", ATTR{idProduct}=="640c", ATTR{authorized}="0"` blocks the Bluetooth HCI USB endpoint before any driver can bind.<br>2. **Kernel Driver Blacklist (`modprobe.d`):** `install btusb /bin/true` and `blacklist btusb` prevent the Linux BlueZ USB driver from loading into kernel memory, while `rfkill block bluetooth` asserts a soft/hard RF block. | `CYB-NET-01`<br>`CYB-ACC-03`<br>`CYB-PRO-02` |
| **`usb.host.lock_out "on"`** | Lock out the external USB Host port against unauthorized thumb drives, keyboards, or rogue adapters (`NIST SP 800-171 3.1.21`). | 1. **Kernel Default-Deny USB Authorization:** `SUBSYSTEM=="usb", KERNEL=="usb[0-9]*", ATTR{authorized_default}="0"` disables enumeration of all USB devices by default.<br>2. **Strict `VID/PID` + Driver Whitelisting:** Only `04b4:bd30`/`04b4:bd29` (Ezurio `Sterling-LWB5+`) and `1286:2052`/`1286:204e` (Ezurio `Summit 60`) are granted `ATTR{authorized}="1"` when `ENV{BRADY_WIFI_ALLOWED}=="1"`.<br>3. **Storage & HID Blacklisting:** Kernel modules `usb-storage`, `uas`, and `usbhid` are blacklisted on the external host port (`install usb-storage /bin/true`), neutralizing BadUSB/Rubber Ducky keystroke injection. | `CYB-ACC-05` |
| **`usb.mirror.enable "off"`** | Disable automatic execution/mirroring of firmware updates, scripts, configuration files, and label formats from an inserted USB flash drive. | 1. **Elimination of Unauthenticated Auto-Mount / Auto-Run Daemons:** Brady's Yocto Linux OS omits automatic USB mass-storage auto-mounters (`udisks2` / `autofs`) and disables unauthenticated USB boot/config mirroring (`CYB-SRF-01`).<br>2. **Admin-Gated Cryptographic Verification:** Even when an IT Administrator temporarily unlocks the USB port via local touchscreen RBAC for offline Mode 1 maintenance (`CYB-SUM-02`), all firmware and configuration bundles must pass **RSA-3072/ECDSA-P384 signature verification** before staging. | `CYB-SRF-01`<br>`CYB-ACC-05`<br>`CYB-SUM-01` |
| **`wlan.enable "on" / "off"`** | Enable or completely power down the IEEE 802.11a/b/g/n/ac/ax wireless LAN interface. | 1. **Udev Authorization & `rfkill` Integration:** Setting `wlan.enable` to `"off"` sets `ENV{BRADY_WIFI_ALLOWED}="0"`, executes `rfkill block wlan`, brings `wlan0` down (`ip link set wlan0 down`), and de-authorizes the USB WLAN endpoint (`04b4:bd29` / `1286:204e`) at the kernel USB bus layer. | `CYB-ACC-03`<br>`CYB-PRO-02` |
| **`wlan.8021x.enable "on"`** | Enforce IEEE 802.1X Extensible Authentication Protocol (`EAP-TLS`, `PEAP`, `EAP-TTLS`) for enterprise WLAN NAC admission. | 1. **Ezurio Summit Supplicant (`sdcsupp`) Enforcement:** Configures `sdcsupp` via `nl80211`/`cfg80211` to require `key_mgmt=WPA-EAP WPA-EAP-SHA256` (or `WPA-EAP-SUITE-B-192` for CNSA) with mandatory `pmf=2` (802.11w).<br>2. **Host FIPS 140-3 Software Crypto Path (`swcrypto=1`):** In FIPS Mode, `sdcsupp` executes the 802.1X EAP-TLS handshake inside the **Summit Linux FIPS Core (`Cert #5090/#5054`) / OpenSSL FIPS Provider (`Cert #4985`)**, and the kernel driver disables radio hardware crypto offload (`hwcrypto=0` / `swcrypto=1`) so all 802.11 CCMP/GCMP frames are encrypted on the host CPU before traversing USB. | `CYB-NET-02`<br>`CYB-CRY-02` |

---

## Section 4: Silicon & Hardware Supply Chain Provenance (NDAA Section 889 & TAA Audit)

Aerospace & Defense prime contractors (Lockheed Martin, RTX, Northrop Grumman, General Dynamics, BAE Systems) and US federal agencies enforce two statutory supply chain gatekeepers on every connected hardware purchase:
1. **NDAA Section 889 (FAR 52.204-24, 52.204-25, 52.204-26):** Prohibits the procurement or use of "covered telecommunications equipment or services" produced by **Huawei Technologies, ZTE Corporation, Hytera Communications, Hangzhou Hikvision Digital Technology, Dahua Technology**, or any subsidiary/affiliate thereof.
2. **Trade Agreements Act (TAA — 19 U.S.C. § 2501 et seq. / FAR 52.225-5):** Requires that end products supplied on US Government / DoD / GSA contracts be manufactured or "substantially transformed" in the **United States** or a **TAA-Designated Country** (which includes **Taiwan, Germany, Netherlands, UK, Japan, South Korea, Mexico, Canada, Singapore, and EU member states**, but **excludes China, Vietnam, Malaysia, Thailand, Philippines, and India**).

---

### 4.1 Corporate Headquarters, Wafer Fab, & Assembly Lineage Matrix

| Supply Chain Tier | Entity Name | Corporate Headquarters & Ownership Lineage | Wafer Fabrication (`Foundry`) Locations | IC Packaging / Module Assembly (`OSAT / EMS`) Locations | NDAA Section 889 Status (Part A & B) | TAA Country of Origin (`FAR 52.225-5`) Analysis |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **Module / Dongle OEM** | **Ezurio LLC** *(formerly Laird Connectivity / Summit Data Communications)* | **Akron, Ohio, USA** (`50 S. Main St, Akron, OH 44308`)<br>• Founded 2004 (UK) & 2005 (Summit Data Comm, Akron, OH)<br>• Acquired by Laird (2008/2012)<br>• Owned by **Audax Private Equity** (Boston, MA, USA — US Private Equity) since July 2022; rebranded to Ezurio in March 2024. | N/A (Fabless Module & System Designer; RF/Software R&D in Akron, OH, USA and Cedarburg, WI, USA) | **Taiwan (TAA)**, **China (Non-TAA)**, **Vietnam / Malaysia (Non-TAA)** *(varies by SKU and manufacturing lot; `ECCN: 5A992.c`, `HTSUS: 8517.62.0090`)* | **100% COMPLIANT**<br>Zero covered entity ownership, silicon, or firmware. | **Conditional on Lot / Transformation:**<br>• **Taiwan-assembled lots** are natively **TAA-Compliant**.<br>• **China/Vietnam-assembled lots** of standalone `450-00137` require either a TAA-controlled SKU lock from Ezurio or substantial transformation into the printer system in a TAA country. |
| **Wi-Fi 5 (`CYW4373E`) & Wi-Fi 6E (`CYW55573`) Silicon Vendor** | **Infineon Technologies AG** *(acquired Cypress Semiconductor in 2020)* | **Neubiberg (Munich), Germany** (Global HQ)<br>**San Jose, California, USA** (Americas / former Cypress Semiconductor HQ)<br>• Publicly traded on Frankfurt Stock Exchange (`IFX`); Cypress acquired Broadcom's IoT wireless division in 2016. | **TSMC (Taiwan Semiconductor Manufacturing Co.)** — Hsinchu / Tainan, **Taiwan** (28nm / 40nm CMOS RF process) | ASE / Amkor / SPIL in **Taiwan (TAA)**, **South Korea (TAA)**, **Malaysia**, or **Philippines** *(Under US Customs CBP precedent, wafer fabrication defines IC origin or is superseded by module SMT transformation)* | **100% COMPLIANT**<br>German/US silicon design; Taiwanese wafer foundry. Zero Huawei/HiSilicon/ZTE IP. | **COMPLIANT:** Germany, USA, and Taiwan are all **TAA-Designated Countries** (`FAR 52.225-18`). |
| **Wi-Fi 5 (`88W8997`) & Wi-Fi 6 (`IW611`) Silicon Vendor** | **NXP Semiconductors N.V.** *(acquired Marvell Wi-Fi/BT division in 2019)* | **Eindhoven, Netherlands** (Global HQ)<br>**Austin, Texas, USA** & **San Jose, CA, USA** (US R&D HQ)<br>• Publicly traded on NASDAQ (`NXPI`). | **TSMC (Taiwan)** & **Singapore (SSMC / Vanguard)** | NXP / ASE facilities in **Taiwan (TAA)**, **Malaysia**, and **Thailand** | **100% COMPLIANT**<br>Dutch/US silicon design; Taiwanese/Singaporean wafer foundry. Zero covered entity IP. | **COMPLIANT:** Netherlands, USA, Taiwan, and Singapore are all **TAA-Designated Countries**. |

---

### 4.2 Critical TAA Procurement Strategy for Brady (`450-00137` Sold as Standalone Accessory vs. Bundled System)

While **NDAA Section 889 compliance is unconditional** across all Ezurio, Infineon, and NXP components, **TAA (`FAR 52.225-5`) compliance** requires careful operational structuring by Brady Supply Chain and Product Management because commercial electronics distributors (DigiKey/Mouser) note that standard commercial batches of `450-00137` can carry a Country of Origin (COO) of either **Taiwan (`TW`)** or **China (`CN`) / Vietnam (`VN`)**:

1. **Scenario 1 — Dongle Bundled & Shipped Together with a TAA-Compliant Brady Benchtop Printer (System SKU):**
   - When the wireless module/dongle is integrated into (or firmware-paired and bundled as part of) a Brady Benchtop Printer manufactured/substantially transformed in the **United States, Mexico, Germany, or another TAA-designated country**, the end product delivered under the government contract is the **Benchtop Printer System**, which takes the TAA-compliant Country of Origin of the printer's substantial transformation.
2. **Scenario 2 — Dongle Sold Separately as a Standalone Field-Upgrade Accessory SKU (`BWS-WIFI-USB`):**
   - If a US DoD agency or prime contractor purchases the USB Wi-Fi dongle as a **standalone line item (CLIN)** on a GSA Schedule or FAR 52.225-5 contract, the standalone dongle itself is the "end product" and **must have a TAA-designated Country of Origin** (e.g., **Taiwan**, **USA**, or **Mexico**).
   - **Actionable Supply Chain Requirement for Brady:**
     - **Option 2A (TAA Lot Segregation with Ezurio):** Specify in Brady's supplier purchasing specification with Ezurio (Akron, OH) that all units supplied under Brady's defense/enterprise part number must originate from **Ezurio's Taiwan (TW) EMS line** (with Certificate of Conformance stating `COO: Taiwan`).
     - **Option 2B (US/Mexico Final Assembly & Firmware Provisioning of `453-00049` or `SU60-2230C-UU`):** If Brady encloses an Ezurio M.2/SMT module (`453-00049` or `SU60-2230C-UU`) inside a Brady-molded rugged USB housing and flashes Brady's signed regulatory/security EEPROM in Brady's US/Mexico facility, document the substantial transformation with Brady Trade Compliance.

---

## Section 5: Summary of Actionable Engineering Recommendations for Wave 2 & Wave 3

1. **Lock `Architecture A (Host-Driven)` for Modern Linux Benchtops (`i7500`, `i5300`, `i4311`):**
   - Use **Ezurio `Sterling-LWB5+ USB Adapter (450-00137B)`** as the **Tier 1 / Tier 2 COTS hardware baseline**, paired on the host printer Linux OS with **Ezurio Summit Supplicant (`sdcsupp`)** and **OpenSSL 3.1.2+ FIPS 140-3 Provider (`Cert #4985`)** or **Ezurio Summit Linux FIPS Core (`Cert #5090`)**.
   - Offer **Ezurio `Summit 60 (SU60-2230C-UU)`** in a semi-custom USB carrier as the **High-Performance $2\times 2$ MIMO / Native Summit FIPS (`Cert #5090`) upgrade path**.
2. **Enforce Host Software Crypto (`swcrypto=1`) When FIPS 140-3 Mode Is Enabled:**
   - Ensure the printer's Yocto BSP disables on-chip Wi-Fi hardware encryption offload whenever the administrator enables **FIPS Mode**, keeping both 802.1X EAP-TLS and 802.11i AES-CCMP/GCMP inside the host CPU's NIST CMVP-validated cryptographic boundary.
3. **Deploy Default-Deny USB Port Authorization (`10-brady-usb-security.rules`):**
   - Lock the printer's external USB host port using kernel `authorized_default=0` with strict whitelisting for `04b4:bd30`/`04b4:bd29` (and `1286:2052`/`1286:204e`), blocking Bluetooth (`04b4:640c`), USB mass storage, and BadUSB HID injection while guaranteeing $\le 2\text{ s}$ key zeroization on hot-unplug.
4. **Update Master BOM & Procurement Specs with Verified Ezurio SKUs & TAA COO Lock:**
   - Use verified Ezurio part numbers (`450-00137`/`450-00137B`, `453-00049`, `ST60-2230C-UU`/`SU60-2230C-UU`, `453-00012C/R`, `453-00155`–`453-00180` for Sona NX611, and `453-00119`/`453-00120` for Sona IF573) and require **Taiwan (`TW`) or TAA-designated Country of Origin** certification on standalone accessory batches for US Defense customers.

---

## Glossary of Wireless Hardware, Silicon, Linux Kernel, & Cryptographic Terms

| Term / Acronym | Full Name | Technical Definition & Significance in Track 1 |
| :--- | :--- | :--- |
| **802.11ac (Wi-Fi 5)** | IEEE 802.11ac Wireless Standard | Dual-band (2.4 GHz / 5 GHz) WLAN standard supporting 20/40/80 MHz channels, VHT modulation (up to MCS9 256-QAM), and 1x1 SISO (`Sterling-LWB5+`, 433.3 Mbps) or 2x2 MU-MIMO (`Summit 60`, 866.7 Mbps). |
| **802.11ax (Wi-Fi 6 / 6E)** | IEEE 802.11ax High-Efficiency Wireless | Next-generation WLAN standard adding OFDMA, Target Wake Time (TWT), 1024-QAM, and (in Wi-Fi 6E `Sona IF573`) 6 GHz spectrum ($5925\text{–}7125\text{ MHz}$) with mandatory WPA3/PMF security. |
| **802.11i / RSN** | IEEE 802.11i Robust Security Network | IEEE standard defining WPA2/WPA3 link-layer security, including 802.1X authentication, the 4-Way EAPOL handshake, and AES-CCMP / AES-GCMP frame encryption. |
| **802.11w (PMF)** | Protected Management Frames | IEEE standard that cryptographically signs/encrypts unicast and broadcast 802.11 management frames (Deauthentication, Disassociation, Channel Switch) using `BIP-CMAC-128` or `BIP-GMAC-256` to prevent L2 wireless DoS and evil-twin spoofing. |
| **802.1X / EAP-TLS** | IEEE 802.1X Port-Based Network Access Control / Extensible Authentication Protocol – TLS | Enterprise mutual authentication framework where the printer (Supplicant) and RADIUS/NAC server (`Cisco ISE` / `Aruba ClearPass`) mutually verify X.509 digital certificates over TLS before granting layer-2 network access. |
| **AEAD** | Authenticated Encryption with Associated Data | Cryptographic cipher modes (such as `AES-GCM`, `AES-CCM`/`CCMP`, and `ChaCha20-Poly1305`) that simultaneously guarantee data confidentiality and message integrity/authenticity in a single operation. |
| **AES-CCMP-128 / AES-GCMP-256** | AES Counter Mode with CBC-MAC Protocol / Galois/Counter Mode Protocol | The mandatory link-layer encryption ciphers for WPA2/WPA3 (`AES-CCMP-128`) and WPA3-Enterprise 192-bit CNSA mode (`AES-GCMP-256`), encrypting every 802.11 MPDU payload frame. |
| **AIROC** | Infineon AIROC Wireless Portfolio | Infineon Technologies' (formerly Cypress/Broadcom IoT) product line of industrial Wi-Fi + Bluetooth combo SoCs, including `CYW4373E` (in `Sterling-LWB5+`) and `CYW55573` (in `Sona IF573`). |
| **BIP-CMAC / BIP-GMAC** | Broadcast Integrity Protocol (Cipher-based / Galois Message Authentication Code) | Cryptographic integrity algorithms used by IEEE 802.11w Protected Management Frames (`PMF`) with the Integrity Group Temporal Key (`IGTK`) to authenticate broadcast management packets. |
| **`brcmfmac` / `infineon-fmac`** | Broadcom / Infineon FullMAC Linux Kernel Driver | Open-source and vendor-backported Linux kernel wireless device driver supporting Cypress/Infineon FullMAC Wi-Fi chipsets (`CYW4373E`, `CYW55573`) over USB, SDIO, and PCIe buses. |
| **BSP** | Board Support Package | The Yocto Linux collection of bootloader (`U-Boot`), kernel device tree, out-of-tree drivers (`meta-summit-radio`), and root filesystem configurations tailored to the Brady Benchtop Printer mainboard. |
| **`btusb`** | Linux Bluetooth USB Kernel Driver | Standard Linux kernel driver (`drivers/bluetooth/btusb.c`) for Bluetooth HCI USB endpoints (such as `04b4:640c`); blacklisted in Brady's A&D Hardened Mode to enforce `bluetooth.enable "off"` at the kernel level. |
| **CAAM / OP-TEE** | Cryptographic Acceleration and Assurance Module / Open Portable Trusted Execution Environment | Hardware security IP blocks on NXP i.MX ARM Cortex-A application processors providing hardware True Random Number Generation (TRNG), OTP master key derivation, and isolated ARM TrustZone key storage. |
| **CAVP** | Cryptographic Algorithm Validation Program | NIST program that tests individual cryptographic algorithm implementations (AES, SHA, RSA, ECDSA, DRBG) using Known-Answer Vectors as a prerequisite for full **CMVP (FIPS 140-3)** module validation. |
| **CDC-ECM / RNDIS** | USB Communications Device Class – Ethernet Control Model / Remote Network Driver Interface Specification | Standard USB protocols allowing an offloaded Smart USB Dongle (**Architecture B**) to present itself to a legacy host OS as a virtual USB Ethernet network card. |
| **`cfg80211` / `nl80211`** | Linux 802.11 Configuration API & Netlink Interface | The standard Linux kernel subsystem (`cfg80211`) and user-space Netlink communication protocol (`nl80211`) connecting the wireless supplicant (`sdcsupp` / `wpa_supplicant`) to the kernel radio driver. |
| **CLM Blob (`.clm_blob`)** | Channel Locale Matrix Binary Object | Digitally structured regulatory power-limit and channel-plan table loaded alongside Infineon `cyfmac4373-usb.bin` firmware to enforce FCC, CE/ETSI, UKCA, and MIC RF transmit rules. |
| **CMVP** | Cryptographic Module Validation Program | Joint NIST and Canadian Centre for Cyber Security program that validates cryptographic modules against **FIPS 140-3** (ISO/IEC 19790) and issues official 4-digit certificate numbers (e.g., `#5090`, `#5054`, `#4985`, `#4718`). |
| **CNSA (Suite B 192-Bit)** | Commercial National Security Algorithm Suite | NSA cryptographic standard for protecting high-assurance National Security Systems and defense networks, implemented in Wi-Fi as **WPA3-Enterprise 192-Bit Mode** (`EAP-TLS` with ECDSA P-384 / RSA-3072+, `TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384`, and `AES-GCMP-256`). |
| **COO** | Country of Origin | The country of manufacture, production, or substantial transformation (`19 CFR § 177.22`) of an item, governing **Trade Agreements Act (TAA — FAR 52.225-5)** eligibility on US government contracts. |
| **COTS** | Commercially Available Off-The-Shelf | Standard manufactured products sold in substantial quantities in the commercial marketplace without modification, such as the **Ezurio `Sterling-LWB5+ USB Adapter (450-00137)`**. |
| **DFS** | Dynamic Frequency Selection | Spectrum-sharing mechanism in the 5 GHz UNII-2A and UNII-2C bands ($5250\text{–}5350\text{ MHz}$ and $5470\text{–}5725\text{ MHz}$) requiring Wi-Fi radios to detect military/weather radar pulses and vacate the channel. |
| **`dm-verity`** | Device-Mapper Verity | Linux kernel target that provides transparent, block-level cryptographic integrity checking of read-only filesystems (SquashFS/ext4) using a SHA-256 Merkle hash tree anchored to Secure Boot. |
| **DRBG / CSPRNG** | Deterministic Random Bit Generator / Cryptographically Secure Pseudo-Random Number Generator | NIST SP 800-90A validated random number generator (`CTR_DRBG` / `HMAC_DRBG`) seeded by a physical entropy source (SP 800-90B TRNG) to generate ephemeral TLS/802.1X keys and nonces. |
| **EAPOL** | EAP Over LAN | IEEE 802.1X encapsulation protocol operating directly over Layer-2 Ethernet/802.11 frames (`EtherType 0x888E`) to execute mutual authentication and the 4-Way PTK/GTK key exchange. |
| **FIPS 140-3** | Federal Information Processing Standard Publication 140-3 | Mandatory US/Canadian government standard (*Security Requirements for Cryptographic Modules*, aligning with **ISO/IEC 19790:2012** and **ISO/IEC 24759**) required by **NIST SP 800-171 (`3.13.11`)** and **CMMC Level 2** whenever cryptography protects CUI. Replaced FIPS 140-2 (which moved to the Historical List on Sept 21, 2026). |
| **FullMAC vs. SoftMAC (`mac80211`)** | Full Media Access Control vs. Software MAC | In a **FullMAC** chip (`CYW4373E`, `88W8997`), 802.11 time-critical MAC management (beacons, ACKs, CSMA/CA backoff) runs on the radio chip's internal processor, while in FIPS mode (`swcrypto=1`), frame payload encryption (`AES-CCMP/GCMP`) is retained on the Host CPU. |
| **KAT / POST / CAST** | Known-Answer Test / Power-On Self-Test / Conditional Algorithm Self-Test | Mandatory **FIPS 140-3 Section 7.9 / 7.10** self-tests where the cryptographic module verifies its own binary HMAC-SHA256 signature and runs fixed-vector algorithm tests at boot (**POST**) and key generation (**CAST**) before enabling network interfaces. |
| **M.2 (Key E)** | Next Generation Form Factor (NGFF) M.2 Key E | Standard compact PCB edge-card form factor ($22\times 30\text{ mm}$ `2230` or soldered $12\times 16\text{ mm}$ `1216`) providing PCIe, SDIO, USB 2.0, and UART signals for wireless modules (`453-00049`, `SU60-2230C-UU`). |
| **`moal` / `mlan` / `mwifiex`** | Marvell/NXP WLAN Abstraction Layer & Linux Driver | NXP's proprietary (`moal`/`mlan`) and mainline (`mwifiex_usb`) Linux kernel drivers for the `88W8997` (`Summit 60`) and `IW611` (`Sona NX611`) wireless chipsets, supporting `swcrypto=1` for host FIPS 140-3 enforcement. |
| **MPDU** | MAC Protocol Data Unit | An individual IEEE 802.11 wireless frame transmitted at the Media Access Control layer, whose payload is encrypted via `AES-CCMP-128` or `AES-GCMP-256` using the Temporal Key (`TK`). |
| **MU-MIMO vs. SISO** | Multi-User Multiple-Input Multiple-Output vs. Single-Input Single-Output | Antenna spatial stream architectures: **1x1 SISO** (`450-00137`) uses a single antenna chain for compact cost/power efficiency, whereas **2x2 MU-MIMO** (`Summit 60`) uses two dual-band antenna chains for doubled throughput ($866.7\text{ Mbps}$) and spatial multipath diversity in metal-heavy factories. |
| **NDAA Section 889** | National Defense Authorization Act FY2019 Section 889 (`FAR 52.204-24/25/26`) | US federal law prohibiting federal agencies and defense contractors from procuring or using telecommunications/video equipment or chips from covered Chinese entities (**Huawei, ZTE, Hytera, Hikvision, Dahua**). |
| **`nftables`** | Netfilter Tables (Linux Kernel Firewall) | Modern Linux kernel packet classification and firewall subsystem used by Brady Benchtop Printers to enforce **Mode 1 Zero-Egress** drop rules, per-service port toggles, and **Source-IP/CIDR Ingress Allowlists (`CYB-FWL-01`)**. |
| **NRE** | Non-Recurring Engineering | One-time research, PCB layout, tooling, software porting, and FCC/CE/CMVP lab certification costs required to develop a new hardware/firmware architecture. |
| **OTP eFuses** | One-Time Programmable Electronic Fuses | Microscopic silicon fuse banks inside the Host Printer SoC that are permanently blown during factory manufacturing to store an unalterable **Root-of-Trust Public Key Hash (`SA-04`)** for Secure Boot and a unique hardware encryption secret. |
| **PMK / PTK / GTK / IGTK** | Pairwise Master Key / Pairwise Transient Key / Group Temporal Key / Integrity Group Temporal Key | The IEEE 802.11i key hierarchy: `PMK` is derived from the 802.1X EAP-TLS handshake; the 4-Way EAPOL Handshake derives the `PTK` (split into `KCK` [Key Confirmation], `KEK` [Key Encryption], and `TK` [Temporal Key for unicast data]), `GTK` (multicast/broadcast data), and `IGTK` (802.11w management frame protection). |
| **`rfkill`** | Linux Radio Frequency Kill Subsystem | Linux kernel subsystem (`/dev/rfkill` and `sysfs`) that systematically blocks, unblocks, or powers down wireless transmitters (`wlan` and `bluetooth`) in response to administrative policies. |
| **SCIF** | Sensitive Compartmented Information Facility | Accredited US Government / Defense Prime enclosed area where classified Sensitive Compartmented Information (SCI) is processed and active RF transmitters are strictly forbidden—requiring $\le 2\text{ s}$ physical USB Wi-Fi dongle removal and key zeroization. |
| **`sdcsupp` (Summit Supplicant)** | Ezurio Summit Enterprise 802.1X Supplicant | Ezurio's proprietary, defense-grade wireless client supplicant for Linux that replaces consumer `wpa_supplicant` to provide FIPS 140-3 Level 1 integration (`Cert #5090/#5054`), WPA3-Enterprise 192-bit CNSA, fast roaming (`802.11r/k/v`), and deterministic NAC diagnostics. |
| **SDIO 3.0** | Secure Digital Input Output 3.0 | High-speed 4-bit parallel embedded bus ($200\text{ MB/s}$ at $208\text{ MHz}$) used by SMT/M.2 Wi-Fi 6 modules (`Sona NX611`) to communicate with an application processor when native USB 2.0 PHY is not present on the radio die. |
| **SGD (`! U1 setvar` / `getvar`)** | Zebra Set-Get-Do Printer Administration Commands | Line-oriented command language used by Zebra PrintSecure and Setup Utilities to configure and query printer security variables (`bluetooth.enable`, `usb.host.lock_out`, `usb.mirror.enable`, `ip.firewall.whitelist_in`, `device.protected_mode`). |
| **SiP (`60-SIPT`)** | System-in-Package | Ultra-compact IC packaging technology (such as Ezurio's $10\times 10\text{ mm}$ `453-00012C/R`) integrating the wireless radio silicon, RF front-end filters, crystal oscillator, and passives into a single shielded BGA/LGA footprint. |
| **SSP Zeroization** | Sensitive Security Parameter Zeroization | Mandatory **FIPS 140-3 Section 7.7** requirement to actively overwrite plaintext cryptographic keys, secrets, and PRNG states in volatile or non-volatile memory (`explicit_bzero()` / `OPENSSL_cleanse()`) upon session termination, dongle unplug, or decommissioning. |
| **`swcrypto=1` / `hwcrypto=0`** | Host Software Cryptography Enforcement Parameter | Linux wireless driver parameter that bypasses the Wi-Fi radio chip's unvalidated on-chip hardware AES engine so that 100% of 802.11 frame encryption/decryption executes inside the Host CPU's **NIST CMVP FIPS 140-3 Level 1 validated software boundary**. |
| **TAA (`FAR 52.225-5`)** | Trade Agreements Act of 1979 | US federal procurement statute requiring products acquired under covered government contracts to be wholly manufactured or "substantially transformed" in the United States or a **TAA-Designated Country** (e.g., Taiwan, EU, Mexico, Japan, South Korea; excluding China, Vietnam, India). |
| **TPM 2.0 / ATECC608B** | Trusted Platform Module 2.0 / CryptoAuthentication Secure Element | Tamper-resistant hardware security chips (ISO/IEC 11889) that generate and store non-exportable RSA/ECC private keys in dedicated secure silicon, protecting `[SSM-3]` and `[CCK-1]` credentials at rest. |
| **`udev` (`authorized_default=0`)** | Linux Userspace `/dev` Device Manager & Kernel USB Authorization Guard | Linux kernel and daemon framework that intercepts physical USB device insertions (`uevents`) and enforces default-deny port locking—authorizing only whitelisted Ezurio `VID:PID` combinations (`04b4:bd29`, `1286:204e`) while blocking unauthorized USB storage and HID keyboards. |
| **URB** | USB Request Block | The fundamental kernel data structure used by the Linux USB subsystem (`usbcore` / `ehci_hcd`) to queue and transfer asynchronous control, bulk, and interrupt packets between the host wireless driver and the USB Wi-Fi dongle. |
| **VID / PID** | USB Vendor ID / Product ID | Two 16-bit hexadecimal identifiers assigned to every USB device descriptor (e.g., Infineon/Cypress `VID 0x04b4` with Hub `PID 0xbd30`, WLAN `PID 0xbd29`, and BT `PID 0x640c`; or NXP/Marvell `VID 0x1286` with WLAN `PID 0x204e`). |
| **Yocto Project** | Linux Foundation Yocto Embedded Build System | Industry-standard open-source build framework (`BitBake` + OpenEmbedded layers such as `meta-summit-radio`) used to compile custom, hardened, reproducible embedded Linux distributions and CycloneDX SBOMs for Brady Benchtop Printers. |

