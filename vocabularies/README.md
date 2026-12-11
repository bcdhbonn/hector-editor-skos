# BCDH SKOS Vocabularies (`vocabularies/`)

This directory hosts the **HECTOR** (*Heritage Entity Contextual Terminology for Objects and Research*) SKOS vocabulary managed by the **Bonn Center for Digital Humanities (BCDH)**, University of Bonn, within **NFDI4Objects** (DFG project 441958489).

---

## Active Canonical Vocabulary

As of **v2.0**, all previously separate HECTOR sub-vocabularies (*Heritage Assets*, *Epochs*, and *3D Documentation*) together with the **LVR Rhineland Archaeological Vocabulary** (`arch_vocab_rhineland.ttl`) and curated **iDAI.chronontology** periods have been sanitized, restructured into a **9-facet post-coordinated SKOS architecture**, and consolidated into a **single canonical vocabulary**:

### **[HECTOR — Unified Cultural Heritage & 3D Documentation Vocabulary](hector/README.md)**
* **Directory:** `vocabularies/hector/`
* **Canonical File:** [`vocabularies/hector/hector.ttl`](hector/hector.ttl)
* **Live Skosmos Endpoint:** <https://vocabs.bcdh.uni-bonn.de/hector/de/>
* **ConceptScheme URI:** `http://vocabs.bcdh.uni-bonn.de/hector/scheme`
* **Scale:** **9,183 concepts** | **84,265 triples** | **9 orthogonal Top-Level Facets** | **0 W3C SKOS errors**
* **Authority Alignments:** **7,121 `skos:exactMatch`** (LVR Wortnetz Kultur, Kerameikos.org, Wikidata, Getty AAT, GND, RCE, British Museum, LVR Fundansprachen) + **160 `skos:closeMatch`** (iDAI.chronontology) + **21 `skos:broadMatch`** (Kerameikos.org)
* **Full Technical Record:** See **[`hector/MIGRATION_AND_CHANGELOG.md`](hector/MIGRATION_AND_CHANGELOG.md)** for a complete, transparent log of every structural fix, merge, authority alignment, and validation check.

---

## Historical / Archived Base Vocabularies (`vocabularies/legacy/`)

> [!WARNING]
> **Historical Archive — Do Not Use for New Annotations.**
> The three original v1 base vocabularies have been moved to [`vocabularies/legacy/`](legacy/README.md) and are retained **strictly for historical provenance and auditability**. All of their existing concept URIs remain live and stable inside [`vocabularies/hector/hector.ttl`](hector/hector.ttl).

| Archived Directory | Historical File | Status |
| :--- | :--- | :--- |
| [`legacy/heritage_assets/`](legacy/heritage_assets/README.md) | `heritage_assets.ttl` | **Historical / Superseded** by `hector/hector.ttl` (Facets 1–7) |
| [`legacy/hector_epochs/`](legacy/hector_epochs/README.md) | `HECTOR_Epoch.ttl` | **Historical / Superseded** by `hector/hector.ttl` (Facet 8) |
| [`legacy/hector_3d_documentation/`](legacy/hector_3d_documentation/README.md) | `HECTOR_3D_Documentation.ttl` | **Historical / Superseded** by `hector/hector.ttl` (Facet 9) |
