# OpenFreight API — Product & Engineering Constitution

1. **Deterministic Core, Probabilistic Edge:** Shipping rate math and SLA eligibility MUST remain deterministic; LLMs are restricted to unstructured address normalization and exception summaries.
2. **Contract-First Delivery:** No endpoint ships without a versioned OpenAPI 3.1 contract and automated UAT cases.
3. **Explicit Refusal Boundaries:** Invalid weights (`<= 0` or `> 70 kg`) and unsupported corridors MUST fail fast with `400`/`422` error codes.
4. **Synthetic Data Only:** All payloads, IDs, and reports in this repository are 100% synthetic.
