# Data model

The starter accepts a JSON array. Each row has:

- `part_number`: source identifier for the item; preserve the source spelling.
- `vehicle.year`: integer model year, `vehicle.make` and `vehicle.model`: literal labels as published by the source.
- `claim_status`: `manufacturer_listed`, `supplier_listed`, or `unverified`.
- `evidence`: list of source references. Each usable item records `source`, `reference`, and ISO date `retrieved_on`; `note` is optional.

The current comparator requires an exact year and exact make/model after case and punctuation normalization. It does not know aliases, trim levels, regional variants, production-date boundaries, supersessions, or installation constraints. Extend the schema before representing those distinctions; do not encode uncertainty as a broader fitment claim.

Dates and source links in the sample are illustrative. A production dataset should retain source terms, retrieval time, licensing basis, and an audit trail for corrections.
