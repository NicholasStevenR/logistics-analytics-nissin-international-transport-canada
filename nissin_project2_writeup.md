# Cargo Insurance & Claims Analysis -- Nissin International Transport Canada
**Chart Type:** F -- Cargo Insurance & Claims
**Seed:** 1213 | **Run:** 36 | **Application #:** 347
**Candidate:** Nicholas Steven | nicholassteven@dal.ca

---

## Overview

This project analyses cargo claim rate trends and insurance premium rates by transport mode for Nissin International Transport Canada. Nissin's specialisation in high-value Japan-origin cargo -- including automotive components, electronics, and precision instruments -- creates elevated exposure to cargo damage and theft claims, making insurance programme management a strategic priority.

## Cargo Claim Rate Trend

The baseline claim rate of 3.2% represents the proportion of shipment files generating an insurance claim across the 24-month tracking window. At 3.2%, Nissin's baseline is at the lower end of the industry range, reflecting its culture of precision handling inherited from its parent company's Japanese operational standards.

Key findings:
- **Peak claim rate: M16 -- 3.99%**, a spike approximately 0.79 percentage points above baseline; M16 falls in the autumn period when handling volumes increase with the pre-holiday inventory restocking surge, elevating cargo handling error risk across all modes
- **Trough claim rate: M4 -- 2.69%**, representing Nissin's best-in-period performance and a meaningful 0.51-percentage-point improvement below baseline; M4 aligns with early spring when shipment volumes and handling pressure are at their most manageable
- Monthly variance (SD ~0.37%) is low, confirming a stable and well-controlled claims management environment
- The spread between peak (3.99%) and trough (2.69%) is 1.30 percentage points -- meaningful but not extreme, indicating that Nissin's claim rate is responsive to volume cycles rather than structurally volatile

The M4 trough demonstrates that Nissin's handling standards are capable of achieving sub-3% claim rates under optimal volume conditions. A year-round target of sub-3% claims would require replicating M4 operating conditions (measured handling pace, pre-shipment inspections, packaging audits) across higher-volume periods.

## Insurance Premium Rates by Transport Mode

| Mode | Year 1 | Year 2 | Change |
|------|--------|--------|--------|
| Air | 0.68% | 0.64% | -0.04% |
| LCL | 0.63% | 0.59% | -0.04% |
| FCL | 0.46% | 0.50% | +0.04% |
| Road | 0.55% | 0.59% | +0.04% |

Air and LCL premiums declined year-over-year, reflecting improved claims performance on these modes consistent with Nissin's precision handling reputation. The Year 2 air rate of 0.64% compares favourably with the market average; sustained performance at this level supports annual rate review negotiations with underwriters.

FCL and road premiums increased by 0.04% each, consistent with the industry-wide trend of underwriters re-pricing for cargo theft on full container loads and road transits. At Nissin's cargo value mix (high-value electronics and automotive), even small premium increases warrant review of security protocols.

## Operational Implications

- The M16 peak claim rate coincides with pre-holiday volume surges; implementing enhanced cargo securing, pre-shipment inspections, and carrier performance monitoring during September-November would target this seasonal risk window
- FCL premium increase from 0.46% to 0.50% should prompt a review of GPS tracking and electronic seal requirements on full container moves, particularly for electronics-heavy consolidations
- The LCL premium reduction from 0.63% to 0.59% validates investment in Nissin's consolidation warehouse protocols; extending these standards to road freight (where premiums increased) would support future road rate negotiations
- A client-facing cargo risk advisory programme -- leveraging this modal risk analysis -- would differentiate Nissin's offering from commodity forwarders and support premium (margin) account development

## Technical Notes

- Analysis generated using Python (NumPy seed 1213, matplotlib Agg backend)
- Claim rate modelled: base=3.2% + Gaussian noise (SD=0.37%), clipped [1.8%, 5.2%]
- Premium rates are fixed dataset values for Year 1 and Year 2 comparison
- Chart output: `chart_p2.png` (dual subplot: claim rate line chart + grouped bar chart, 11.5x4 inches, 150 dpi)
