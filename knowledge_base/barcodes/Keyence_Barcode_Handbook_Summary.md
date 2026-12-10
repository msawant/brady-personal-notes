# Barcode Handbook: Basic Knowledge & Selection Guide (Keyence)

**Source Document:** `Keyence_Barcode_Handbook_Basic_Knowledge.pdf` (70 pages)  
**Location:** [barcodes/Keyence_Barcode_Handbook_Basic_Knowledge.pdf](file:///g:/My%20Drive/personal_notes/knowledge_base/barcodes/Keyence_Barcode_Handbook_Basic_Knowledge.pdf)  
**Topic:** Comprehensive engineering and operational handbook for 1D/linear barcode technology, symbology selection, data composition, dimensions, and check digit calculations.

---

## Executive Summary & Core Content Breakdown

This comprehensive guide covers the technical specifications, structures, reading principles, industry applications, and mathematical check digit algorithms for standard linear barcodes.

### 1. Basics of Barcodes (Chapter 1)
* **Anatomy of a Barcode:**
  * **Quiet Zones (Margins):** Must be $\ge 10 \times$ the narrow bar width (X-dimension) on both left and right sides to ensure stable scanner decode.
  * **Start/Stop Characters:** Symbology-specific delimiters indicating reading direction.
  * **Narrow vs. Wide Elements:** Recommended ratio is $\text{NB} : \text{WB} = 1 : 2.5$ (tolerance range $1:2$ to $1:3$).
* **Encoding Schemes:**
  * **Binary Level (2-width):** Codes like Code 39, Codabar, ITF formed exclusively of two widths (Narrow/Wide).
  * **Multiple Level (Multi-width):** Codes like EAN/UPC, Code 128, GS1-128 composed of modules (e.g. 4 bar/space widths).
* **Check Digits:** Algorithmic values appended to detect printing defects, misalignments, or optical reading errors.

### 2. EAN & UPC Symbologies (Chapter 2)
* **EAN-13 & EAN-8:** Standard global Point of Sale (POS) retail tracking; includes Country Code, Manufacturer Code, Item Code, and Check Digit.
* **Source vs. In-Store Marking:** Pre-printed packaging vs. in-store variable weight/price tagging.
* **UPC-A & UPC-E:** North American retail standard; UPC-E zero-suppression scheme details for small consumer items.
* **Book / Periodical Extensions:** ISBN 2-stage codes with supplemental add-on digits.

### 3. ITF & Standard Distribution Code (Chapter 3)
* **Interleaved 2 of 5 (ITF):** Dual-digit interleaved numeric encoding (odd digits in bars, even digits in spaces).
* **Standard Distribution Code (ITF-14):** Master carton / outer packaging standard with heavy perimeter **Bearer Bars** to prevent short-scanning and resist corrugated flexographic printing distortion.

### 4. Code 39 & Codabar (Chapter 4)
* **CODE 39:** Standard alphanumeric industrial code (`*` start/stop); wide adoption in AIAG (automotive) and MIL-STD (defense); details on Standard 43-character vs. Extended Full ASCII.
* **Codabar (NW-7):** Discrete self-checking numeric format with `A, B, C, D` start/stop characters; primary standard for blood banking, specimen collection, libraries, and courier logistics.

### 5. CODE 128 & GS1-128 / UCC-EAN 128 (Chapter 5)
* **Code 128 Subsets:**
  * **Code A:** Uppercase alphanumeric + ASCII control codes.
  * **Code B:** Standard alphanumeric (upper + lower) + punctuation.
  * **Code C:** Double-density numeric pairs (`00–99`) for compact representation.
* **GS1-128 (UCC/EAN-128):** Utilizes FNC1 character and standardized Application Identifiers (AIs) for expiration dates, lot/batch, serial numbers, weights, and SSCC container codes.

### 6. Reference Appendices
* **Appendix 1:** Barcode Length Calculation Formulas (calculating exact symbol physical width based on narrow bar width / DPI).
* **Appendix 2:** Step-by-step mathematical check digit formulas (Modulus 10, Modulus 43, Modulus 103, Modulus 16).

---

## Cross-References
* [Barcode Symbology Knowledgebase Comparison Table](file:///g:/My%20Drive/personal_notes/knowledge_base/barcodes/Barcode_Symbology_Knowledgebase.md)
