# Project 1: Charter Freight CBSA Compliance — eManifest Accuracy & Error Rate Analysis
**Senator International Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses CBSA eManifest compliance performance across Senator International Canada's charter freight import operations, tracking monthly Pre-Arrival Review System (PARS) accuracy rates and documentation error rates over a 24-month window. Charter freight presents a specific compliance challenge: the consolidation of multiple shipper consignments on charter aircraft requires timely and accurate manifest transmission for each house bill of lading within CBSA's required pre-arrival windows, and the irregular scheduling of charter flights introduces operational pressures that are absent from scheduled airline operations. The analysis identifies two distinct compliance events — a CBSA portal system outage in April Year 1 and enhanced examination targeting in September Year 2 — and evaluates their impact on Senator Canada's compliance performance metrics.

## Chart 1: Monthly PARS Accuracy Rate vs. 95% Target

The line chart tracks the monthly PARS accuracy rate across Senator Canada's charter freight portfolio, with the 95.0% target and 90.0% critical threshold marked as reference lines and the below-critical zone shaded.

For the majority of the 24-month observation period, Senator Canada's PARS accuracy rate held in a range consistent with or above the 95.0% target, reflecting sound eManifest preparation practices across the team. However, two distinct events produced compliance performance dips that warrant systematic analysis:

**April Year 1** recorded a PARS accuracy rate of **92.8%** — below the 95.0% target but above the 90.0% critical threshold. The April dip was driven by a CBSA portal system outage during a high-volume charter peak period. When CBSA's eManifest portal experiences downtime during active charter operations, freight coordinators face a compressed submission window when the system is restored: manifest data prepared during the outage must be transmitted in a batch within CBSA's required pre-arrival timeframe, and the volume concentration of simultaneous submissions increases the likelihood of data entry errors, duplicate house bill numbers, and weight/quantity discrepancies that generate PARS rejections or amendment requests.

**September Year 2** produced a more significant compliance event at **91.9%** accuracy with an elevated error rate of **6.8%** — the most challenging period in the 24-month dataset. The September Year 2 dip reflects CBSA's implementation of enhanced examination protocols for charter freight, which introduced additional data field requirements and stricter validation rules for commodity descriptions and HS classification codes. Enhanced examination periods require freight coordinators to apply more detailed manifest preparation standards than the baseline eManifest filing requirements, and the transition period — before the team has fully internalised the enhanced requirements — typically produces a temporary accuracy decline.

## Chart 2: Monthly Documentation Error Rate vs. 3.0% Target

The line chart tracks the monthly eManifest documentation error rate, with the 3.0% target threshold and 6.0% high-risk marker indicated. Protocol improvement interventions implemented following each compliance event are annotated on the chart.

**April Year 1** (error rate **6.1%**) and **September Year 2** (error rate **6.8%**) both breached the 6.0% high-risk marker, confirming that both events represented genuine compliance control failures rather than minor fluctuations. The Month 5 and Month 22 protocol interventions are annotated on the chart, showing the post-intervention recovery trajectory in each case.

**Month 5 protocol intervention** (following the April Year 1 portal outage): Senator Canada implemented a batch submission checklist requiring dual-operator review of all eManifest data prepared during portal outage windows before transmission, and established a direct CBSA liaison contact protocol to request pre-validation guidance when portal downtime exceeds four hours. The post-intervention accuracy rate recovered to above 95.0% by Month 7 and remained within target for the following 14 months.

**Month 22 protocol intervention** (following the September Year 2 enhanced examination period): Senator Canada introduced a mandatory HS code verification step for all charter freight house bills, requiring cross-reference against the CBSA Customs Tariff Schedule for commodity descriptions flagged as high-risk under the enhanced examination criteria. A dedicated charter compliance review was added to the pre-transmission workflow, reducing error rates in subsequent months.

## Analytical Insights

The April Year 1 portal outage event highlights a systemic vulnerability in charter freight compliance operations: when CBSA's eManifest portal is unavailable during active charter operations, the absence of a documented contingency workflow creates conditions where post-outage batch submissions are disproportionately error-prone. Senator Canada's response — implementing a dual-review requirement for outage-period manifests — addresses this vulnerability, but the protocol should be extended to include a mandatory pre-submission data completeness check (verifying house bill count, total weight, and HS chapter coverage) before any batch transmission following portal downtime.

The September Year 2 enhanced examination period demonstrates that CBSA's examination intensity for charter freight is variable and subject to policy changes that are not always communicated with sufficient lead time for freight coordinators to adjust their workflows before the first affected shipments arrive. Senator Canada's compliance monitoring should include a CBSA advance rulings and policy update review at the beginning of each quarter, specifically checking for announcements affecting charter freight, high-risk commodity categories, or eManifest validation rule changes.

The Month 22 HS verification intervention produced measurable accuracy improvement within two months, confirming that targeted process additions — rather than wholesale workflow redesigns — are the most effective response to compliance events driven by enhanced examination requirements. This experience suggests that Senator Canada's compliance programme should maintain a library of enhanced examination response protocols by commodity category, enabling rapid deployment when CBSA signals increased scrutiny on specific charter freight product types.

## Skills Demonstrated

This project demonstrates practical knowledge of CBSA eManifest compliance monitoring, PARS accuracy rate analysis, portal outage contingency management, and the protocol response framework for enhanced examination periods in charter freight operations. The dual-chart structure — PARS accuracy rate alongside documentation error rate with intervention annotations — mirrors the compliance performance dashboard format used in internal compliance reviews and CBSA audit preparation. Technical execution used Python with NumPy (seeded simulation, controlled compliance event injection) and Matplotlib (annotated accuracy line chart, error rate line chart with intervention markers).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
