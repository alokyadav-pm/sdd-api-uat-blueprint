# Spec 001: Shipment Quote & SLA Eligibility (`POST /v1/shipments/quote`)

## Problem
Merchants face unpredictable surcharges and silent fallbacks when parcel dimensions or zones fall outside carrier rules.

## Scope & Refusal Boundaries
- **In Scope:** Deterministic base + weight-tier rate calculation for `IN`, `US`, and `DE` across `standard` and `express`.
- **Refusal Rules:** `weight_kg <= 0` or `> 70` -> `400 INVALID_WEIGHT`; unsupported destination -> `422 UNSUPPORTED_CORRIDOR`.
- **Why No LLM Here:** Pricing and SLA eligibility require 100% repeatability and auditability.
