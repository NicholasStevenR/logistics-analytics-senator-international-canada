# Project 2: European Charter Freight Volume Growth & On-Time Delivery Performance
**Senator International Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses charter freight volume growth and on-time delivery (OTD) performance across Senator International Canada's European-origin import portfolio over a 24-month observation window. Senator International's core business model — specialising in charter air freight for time-critical, high-value, and out-of-gauge cargo — creates a distinct operational profile where OTD performance is the primary service quality metric that drives client retention and new business development. The analysis tracks Senator Canada's volume growth trajectory and identifies European winter weather as the primary seasonal OTD risk factor on the Europe-Canada charter corridor.

## Chart 1: Monthly Charter Shipment Volume — Growth Trend

The line chart tracks monthly charter shipment volume alongside a linear trend line over the full 24-month observation period.

Senator Canada's charter freight volume grew at an average rate of **+3.6 units per month** across the observation period — a growth trajectory that reflects both organic expansion of the European charter client base and the transfer of time-critical shipments from scheduled airline services to Senator's dedicated charter product as clients with recurring urgent freight requirements recognise the reliability advantage of guaranteed-capacity charter bookings.

The volume growth trend is broadly consistent across the 24-month window, with no structural breaks that would suggest client attrition or market share loss. Monthly volume variability around the trend reflects the inherent irregularity of charter freight demand — charter bookings are driven by production disruptions, inventory emergencies, and product launch deadlines that do not follow a regular seasonal pattern — rather than any underlying service quality issue.

## Chart 2: Monthly On-Time Delivery Rate vs. 95% Target

The line chart tracks the monthly OTD rate across all European charter freight deliveries, with the 95.0% target and 90.0% critical threshold marked as reference lines.

For the majority of the 24-month period, Senator Canada's OTD rate held at or above the 95.0% target, consistent with the high service reliability that charter freight clients require and expect. However, European winter weather events produced three notable OTD dips that represent the primary seasonal performance risk on the Europe-Canada corridor:

**December Year 1** recorded an OTD rate of **89.4%** — below both the 95.0% target and the 90.0% critical threshold. December European winter fog events — particularly at Frankfurt, Amsterdam Schiphol, and Paris CDG, which are Senator's primary European charter origin airports — create ground stop periods and flight departure delays that propagate through the charter schedule. Unlike scheduled airline operations where passengers and cargo can be rerouked to alternative services, charter freight clients have chartered specific aircraft capacity that cannot be substituted: a charter delayed by a 6-hour Frankfurt fog event delivers late regardless of whether alternative capacity exists.

**January Year 2** (92.1%) showed significant recovery as January weather patterns across Western Europe were more favourable than the December Year 1 fog events, returning OTD performance to within the 90.0–95.0% operating range. The January recovery illustrates that Senator Canada's charter operations are capable of resilient performance even in winter months when weather conditions permit.

**December Year 2** (90.8%) produced a recurrence — modestly above the critical threshold but still below the 95.0% target. The Year 2 December result was slightly better than Year 1, suggesting that weather mitigation protocols implemented following the Year 1 dip — including pre-departure weather window assessment and flexible charter departure timing — had a partial positive effect on OTD recovery, though December fog conditions at European origin airports remain an inherent structural risk.

## Analytical Insights

The December OTD dips — 89.4% in Year 1 and 90.8% in Year 2 — represent a predictable seasonal pattern that Senator Canada's account management team should proactively communicate to European charter clients before each December booking window. Clients with time-critical December delivery requirements — pharmaceutical clinical trial materials, automotive production line components, and electronics product launch inventories are the most common December-urgent cargo categories on the Europe-Canada lane — should be advised in November to build a minimum 12-hour delivery buffer into their production planning for any charter shipment with a December origin date.

For high-criticality December shipments where a delay of even 24 hours would trigger a production shutdown or a product launch penalty, Senator Canada should offer a proactive weather contingency option: a pre-positioned backup charter slot at an alternate airport (e.g., Frankfurt backup at Frankfurt Hahn or Cologne Bonn) that can be activated within four hours if the primary origin airport enters a fog-related ground stop. This contingency service, offered at a modest premium, converts December weather risk from an unmanaged OTD exposure to a contractually managed service level.

The +3.6 units per month volume growth trend (Chart 1) provides an important commercial context for the OTD analysis: Senator Canada is growing its European charter client base at a sustained rate, which means that December OTD recovery — maintaining clients through seasonal disruptions rather than losing them to competitors — has compounding revenue implications. A December OTD failure that causes a client to test a competing charter operator in January creates potential for permanent market share loss from a client that Senator's team spent multiple quarters acquiring. The weather contingency protocol described above is as much a client retention investment as a service quality improvement.

## Skills Demonstrated

This project demonstrates knowledge of charter air freight volume trend analysis, European winter weather OTD risk assessment, and the client advisory and contingency planning framework for managing seasonal performance variability on Europe-Canada charter corridors. The dual-chart structure — volume growth trend alongside OTD performance with weather event annotations — mirrors the service performance review format used in senator account management presentations and charter client quarterly business reviews. Technical execution used Python with NumPy (seeded simulation, controlled weather event injection) and Matplotlib (annotated volume trend line chart with regression overlay, OTD performance line chart with threshold shading).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
