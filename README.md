# SDD API & Automated UAT Blueprint (`OpenFreight`)

<a href="https://github.com/alokyadav-pm/sdd-api-uat-blueprint/actions/workflows/uat-ci.yml"><img src="https://github.com/alokyadav-pm/sdd-api-uat-blueprint/actions/workflows/uat-ci.yml/badge.svg" alt="Automated UAT & Contract Gate" /></a>

Contract-first **Spec-Driven Development (SDD)** blueprint showing how an AI-Native PM moves from product constitution -> executable spec -> OpenAPI 3.1 contract -> CI-gated automated HTML UAT.

## System Architecture
```mermaid
flowchart LR
    A["specs/constitution.md"] --> B["specs/001-shipment-quote-spec.md"]
    B --> C["openapi/openfreight-v1.yaml"]
    C --> D["tests/uat_contract_check.py"]
    D --> E["reports/uat-summary.html"]
    D --> F["GitHub Actions CI Gate"]
```

## AI vs. Deterministic Decision
- **Kept Deterministic:** Pricing math, corridor eligibility, and weight-limit refusals (`400`/`422`).
- **Reserved for AI (Next Iteration):** Unstructured address normalization and exception summaries, gated by golden-dataset evals.

## Run Locally
```bash
python tests/uat_contract_check.py
```

---
*Disclaimer: 100% synthetic personal project created outside working hours on personal hardware. Not affiliated with any current or former employer.*
