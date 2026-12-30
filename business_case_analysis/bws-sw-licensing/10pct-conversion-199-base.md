# BWS SW Licensing — 10% Conversion ($199/yr, $350k R&D)

> **Archetype**: `software_subscription` | **Kickoff (`t=0`)**: `2027-01-01` | **Horizon**: 5 yrs (2027–2031) | **Risk Tier**: `standard` (11.0%) | **Tax**: 30.0%  
> **Source Input**: `10pct-conversion-199-base.json` | **SHA-256**: `abfc731e5878`

## Executive KPI Summary

| Metric | Value | Notes |
| :--- | ---: | :--- |
| **NPV (11.0%, `t=0`)** | **$2,768,292** | Discounted to kickoff year `2027` |
| **IRR** | **—** | All annual FCFs are positive (self-funding in Year 0); IRR is undefined. |
| **Profitability Index (PI)** | **12.30x** | PV(Investment) = $245,000 |
| **Simple Payback** | 0.00 yrs (0.0 mo) | Undiscounted cumulative FCF ≥ 0 |
| **Discounted Payback** | 0.00 yrs (0.0 mo) | Discounted cumulative PV(FCF) ≥ 0 |
| **Peak Cash Trough** | $0 | Lowest cumulative FCF |
| **Cumulative Revenue** | $7,199,820 | 2027–2031 total |
| **Cumulative Gross Profit** | $5,636,844 | Blended GM%: **78.3%** |
| **Yr-3 Run-Rate Rev (2029)** | $1,439,964 | GM%: 78.3% · Recurring Mix: 100.0% |
| **Yr-5 Run-Rate Rev (2031)** | $2,399,940 | GM%: 78.3% · Recurring Mix: 100.0% |
| **Pull-Through Ratio** | — | Consumables rev ÷ positive Systems rev |
| **Total R&D / CapEx / GTM / OpEx** | $350,000 / $0 / $0 / $0 | Over full horizon |

## Consolidated Annual P&L & Cash Flow

| Year (`t`) | Systems Rev | Cons/SW Rev | Total Rev | Gross Profit | GM% | R&D | GTM | OpEx | Depr | EBIT | Tax (30%) | CapEx | ΔNWC | FCF | PV(FCF) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2027 (`t=0`) | $0 | $479,988 | $479,988 | $375,790 | 78.3% | $350,000 | $0 | $0 | $0 | $25,790 | $7,737 | $0 | $0 | **$18,053** | $18,053 |
| 2028 (`t=1`) | $0 | $959,976 | $959,976 | $751,579 | 78.3% | $0 | $0 | $0 | $0 | $751,579 | $225,474 | $0 | $0 | **$526,105** | $473,969 |
| 2029 (`t=2`) | $0 | $1,439,964 | $1,439,964 | $1,127,369 | 78.3% | $0 | $0 | $0 | $0 | $1,127,369 | $338,211 | $0 | $0 | **$789,158** | $640,498 |
| 2030 (`t=3`) | $0 | $1,919,952 | $1,919,952 | $1,503,158 | 78.3% | $0 | $0 | $0 | $0 | $1,503,158 | $450,948 | $0 | $0 | **$1,052,211** | $769,368 |
| 2031 (`t=4`) | $0 | $2,399,940 | $2,399,940 | $1,878,948 | 78.3% | $0 | $0 | $0 | $0 | $1,878,948 | $563,684 | $0 | $0 | **$1,315,264** | $866,405 |

## Regional P&L Breakdown

### Americas *(Cum Rev: $7,199,820 · Cum GP: $5,636,844 · GM%: 78.3%)*

| Year | Systems Rev | Cons/SW Rev | Cannibalized Rev | Total Rev | Gross Profit | GM% |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2027 | $0 | $479,988 | $0 | $479,988 | $375,790 | 78.3% |
| 2028 | $0 | $959,976 | $0 | $959,976 | $751,579 | 78.3% |
| 2029 | $0 | $1,439,964 | $0 | $1,439,964 | $1,127,369 | 78.3% |
| 2030 | $0 | $1,919,952 | $0 | $1,919,952 | $1,503,158 | 78.3% |
| 2031 | $0 | $2,399,940 | $0 | $2,399,940 | $1,878,948 | 78.3% |

## Line-Item Mix & Pull-Through

| ID | Name | Type | Cannibalizes | Cum Units | End Active Base | Cum Rev | Cum GP | GM% |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `BWS-LIC-SEAT` | BWS SW License Seat (zero-priced base) | system | — | 12,060.0 | 12,060.0 | $0 | $0 | — |
| `BWS-LIC-ANNUAL` | BWS Annual SW License ($199/yr) | consumable (linked_to_systems) | — | 36,180.0 | — | $7,199,820 | $5,636,844 | 78.3% |

## Sensitivity Analysis & Break-Even Thresholds

### Tornado (Ranked by NPV Swing)

| Driver | Low Case NPV | High Case NPV | Total Swing |
| :--- | ---: | ---: | ---: |
| Volume (±20%) | $2,165,634 | $3,370,951 | **$1,205,317** |
| Price / ASP (±10%) | $2,383,411 | $3,153,174 | **$769,763** |
| R&D Spend (+100% / -50%) | $2,523,292 | $2,890,792 | **$367,500** |
| Churn (+5 pts / -5 pts) | $2,586,733 | $2,768,292 | **$181,559** |
| COGS (±10%) | $2,684,740 | $2,851,845 | **$167,104** |

### Break-Even Thresholds (`NPV = $0`)

- **Minimum Volume Multiplier**: `8.1%`
- **Minimum Price / ASP Multiplier**: `28.1%`
- **Maximum Kickoff-Year R&D**: `$4,304,704`

### 2D NPV Matrix (Volume × Price)

| Vol \\ Price | -9% | -5% | Base | +5% | +10% |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **-19%** | $1,857,729 | $2,011,681 | $2,165,634 | $2,319,587 | $2,473,539 |
| **-9%** | $2,120,570 | $2,293,767 | $2,466,963 | $2,640,160 | $2,813,356 |
| **Base** | $2,383,411 | $2,575,852 | $2,768,292 | $2,960,733 | $3,153,174 |
| **+10%** | $2,646,252 | $2,857,937 | $3,069,622 | $3,281,306 | $3,492,991 |
| **+19%** | $2,909,093 | $3,140,022 | $3,370,951 | $3,601,880 | $3,832,809 |

## Assumption Register

### Low-Confidence Assumptions to Validate Before Next Gate

- [ ] **[LOW]** Net new paying users are flat at 2,412/yr (201/mo, ~9.57% of ~2,100 monthly free BWS signups) with zero attrition modeled (100% renewal). *(Source: Executive slide alignment ($7.2M 5-yr cumulative rev))*
- [ ] **[LOW]** Converting users are treated as net new paying customers with zero cannibalization of the $319 perpetual BWS license. *(Source: Original sw_licensing_10_conversion.json)*

### Other Documented Assumptions

- **[MEDIUM]** Incremental v1 (MVP) development spend is $350k internal in early 2027; ongoing ~$1M/yr maintenance is existing baseline. *(Source: BWS Engineering / PM alignment)*
- **[MEDIUM]** Annual COGS per license is $43.20/yr (78.3% gross margin at $199/yr). *(Source: Original sw_licensing_10_conversion.json)*
- **[HIGH]** Americas-only launch starting Jan 1, 2027; no EMEA, APAC ex-China, or China expansion modeled. *(Source: Original sw_licensing_10_conversion.json)*
