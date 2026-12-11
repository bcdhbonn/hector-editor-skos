# Historical / Archived HECTOR Base Vocabularies (`vocabularies/legacy/`)

> [!CAUTION]
> **HISTORICAL ARCHIVE — SUPERSEDED BY [`vocabularies/hector/hector.ttl`](../hector/hector.ttl).**
>
> The files in this directory are **frozen historical snapshots (v1)** of the three separate base vocabularies that were consolidated into the unified 9-facet **HECTOR v2.0** vocabulary ([`vocabularies/hector/hector.ttl`](../hector/hector.ttl), published at <https://vocabs.bcdh.uni-bonn.de/hector/de/>).

## Why Are These Files Kept Here?

1. **Provenance & Auditability:** To preserve a transparent, bit-exact record of the original v1 source vocabularies prior to the v2.0 SKOS sanitization, faceted restructuring, LVR Rhineland merge, and external authority alignment.
2. **URI Traceability:** All valid concept URIs originally minted in these three vocabularies remain active and resolvable inside [`vocabularies/hector/hector.ttl`](../hector/hector.ttl).

## Do NOT Use These Files For:

* Skosmos production deployments (use `vocabularies/hector/hector.ttl` instead).
* New metadata annotations in HERMES or CARARE exports.
* Active vocabulary editing (edit `vocabularies/hector/hector.ttl` instead).

## Archived Contents

| Subdirectory | Original File | Replaced By |
| :--- | :--- | :--- |
| [`heritage_assets/`](heritage_assets/README.md) | `heritage_assets.ttl` (6,464 concepts, v1) | `vocabularies/hector/hector.ttl` — Facets 1–7 |
| [`hector_epochs/`](hector_epochs/README.md) | `HECTOR_Epoch.ttl` (1,139 concepts, v1) | `vocabularies/hector/hector.ttl` — Facet 8 (`Epoche`) |
| [`hector_3d_documentation/`](hector_3d_documentation/README.md) | `HECTOR_3D_Documentation.ttl` (150 concepts, v1) | `vocabularies/hector/hector.ttl` — Facet 9 (`Technische Dokumentation`) |

For full details of what changed between v1 and v2.0, see **[`../hector/MIGRATION_AND_CHANGELOG.md`](../hector/MIGRATION_AND_CHANGELOG.md)**.
