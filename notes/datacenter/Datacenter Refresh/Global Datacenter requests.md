

## **Components Requiring Labels**
TIA-606-C mandates labeling for the following infrastructure elements — omitting any one constitutes a compliance failure:

| Component                                      | Label Requirement                                  | Placement                              |
| ---------------------------------------------- | -------------------------------------------------- | -------------------------------------- |
| **Cables (horizontal, backbone, patch cords)** | Unique identifier at both ends                     | Within 300mm of termination point      |
| **Patch panel ports**                          | Port identifier, visible after jumper insertion    | On or adjacent to each port            |
| **Racks and cabinets**                         | Unique rack/cabinet identifier                     | Front vertical rail                    |
| **Telecommunications spaces**                  | Space identifier (room, closet, entrance facility) | At room entrance                       |
| **Pathways (cable trays, conduit)**            | Pathway identifier                                 | At each end and at directional changes |
| **Grounding busbars**                          | Source and destination identifiers                 | On or adjacent to busbar               |
| **Firestop locations**                         | Penetration identifier                             | Adjacent to firestop                   |
| **Data center room grid**                      | Grid coordinate identifier                         | Visible from aisles                    |

## **Label Type by Application**

| Material Type                   | Best Application                                | Key Properties                                                                                                     |
| ------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Self-Laminating Wrap-Around** | Cat6/Cat6A copper, PDU power cords, patch cords | Transparent tail protects printed text from abrasion, oils, and thermal cycling; industry gold standard for copper |
| **Flag Labels**                 | Fiber optic patch cords (LC, MPO, SC)           | Flat, high-visibility tab readable in dense fiber panels; compensates for small cable diameter (1.6–2.0mm)         |
| **Heat Shrink Tubing**          | Pre-terminated backbone, heavy power runs       | Permanent, immovable marker; must be applied before connector termination; never use heat gun on live fiber        |
| **Patch Panel Port Labels**     | 24-port and 48-port panel identification        | Custom-sized per manufacturer; must remain visible after jumper insertion                                          |
| **Tag/Plate Labels**            | Backbone cables, outdoor runs, wet areas        | Durable polyester construction; weather-resistant for harsh environments                                           |

### Standard Identifier Format
**Example (Class 3):** `B1-TR2-PP05-P12`
* **B1** = Building 1
* **TR2** = Telecommunications Room 2
* **PP05** = Patch Panel 05
* **P12** = Port 12

![[Pasted image 20260925114800.png]]


### Color Coding

| Color      | TIA-606-C Designation   | Typical Data Center Application                                          |
| ---------- | ----------------------- | ------------------------------------------------------------------------ |
| **Orange** | Demarcation point       | Central office termination, inbound service provider connections         |
| **Green**  | Network connection      | Customer-side demarcation, LAN outlets, out-of-band management           |
| **Purple** | Common equipment        | Core switches, routers, PBX, centralized infrastructure uplinks          |
| **White**  | First-level backbone    | Main cross-connect (MC) to intermediate cross-connect (IC) cabling       |
| **Gray**   | Second-level backbone   | IC to horizontal cross-connect (HC) cabling                              |
| **Blue**   | Horizontal cabling      | Standard Ethernet/data connections from TR to work area outlets          |
| **Yellow** | Auxiliary / alarms      | PoE devices, security systems, building automation, environmental alerts |
| **Red**    | Critical / life safety  | Fire alarm, emergency notification, critical infrastructure uplinks      |
| **Brown**  | Inter-building backbone | Campus inter-building cabling termination                                |



## **Materials**

| Requirement | China | RoW |
| ----------- | ----- | --- |
|             |       |     |
