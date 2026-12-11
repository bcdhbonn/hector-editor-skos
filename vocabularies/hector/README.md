# HECTOR — Unified SKOS Vocabulary (v2.0)

**Heritage Entity Contextual Terminology for Objects and Research (HECTOR)** is a multilingual, strictly W3C-SKOS-compliant controlled vocabulary for cultural heritage documentation, archaeology, and 3D digitization workflows (including **HERMES** and **CARARE 2.0.6**).

* **Canonical Turtle File:** [`hector.ttl`](hector.ttl)
* **Live Skosmos Browser:** <https://vocabs.bcdh.uni-bonn.de/hector/de/>
* **ConceptScheme URI:** `http://vocabs.bcdh.uni-bonn.de/hector/scheme`
* **Concepts:** **9,183** | **Triples:** **84,265** | **W3C SKOS Validation:** **PASS (0 errors)**
* **Detailed Migration Log:** [`MIGRATION_AND_CHANGELOG.md`](MIGRATION_AND_CHANGELOG.md)

---

## 1. Faceted Post-Coordinated Architecture (9 Top-Level Facets)

Inspired by **Kerameikos.org**, the **Getty Art & Architecture Thesaurus (AAT)**, and **CIDOC CRM**, HECTOR v2.0 separates orthogonal knowledge dimensions into **9 clean Top-Level Facets (`skos:hasTopConcept`)**. Rather than mixing object types, materials, artists, iconography, and periods in a single flat tree, each concept sits in its proper semantic facet and can be combined (post-coordinated) in metadata records such as CARARE / HERMES:

| # | Top-Level Facet (`@de` / `@en`) | TopConcept URI | Scope & CARARE / HERMES Role |
| :-: | :--- | :--- | :--- |
| **1** | **Objekttypen, Formen & Befunde** / *Object Types, Shapes & Features* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/concept_aeb4b812` | Movable artifacts, vessel shapes (incl. Isings & Greek shapes), architecture & urbanism, sculpture, lighting devices, realia, and archaeological features/monuments (`Befunde`, merged from LVR Rhineland). |
| **2** | **Techniken, Stile & Warengruppen** / *Techniques, Styles & Wares* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/facet_techniques_styles_wares` | Ceramic painting & manufacturing techniques (aligned with Kerameikos.org), pottery styles, and regional ware groups (Greek, Etruscan, provincial Roman *Terra Sigillata*, *Mayener Ware*, *Belgische Ware*, etc.). |
| **3** | **Material** / *Material* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/concept_b2501d30` | Inorganic and organic raw materials (stone, metal, clay, glass, textile fibers, building materials). |
| **4** | **Akteure, Künstler & Werkstätten** / *Agents, Artists & Workshops* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/facet_agents` | Ancient vase painters, painter groups, and workshops (including 201 direct `skos:exactMatch` links to Kerameikos.org). |
| **5** | **Ikonographie, Motive & Naturkunde** / *Iconography, Motifs & Natural World* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/facet_iconography` | Depicted subjects and motifs: Greek & Roman mythology, ornament, zoology, and botany. |
| **6** | **Kulturen & Ethnien** / *Cultures & Peoples* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/concept_7e6fc993` | Ancient and historical cultures, peoples, and tribes. |
| **7** | **Maße & Einheiten** / *Measurements & Units* | `http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/concept_3e5ba4d9` | Historical Greek and Roman units of length, area, weight, and volume. |
| **8** | **Epoche** / *Epoch* | `http://vocabs.bcdh.uni-bonn.de/hector_epochs/c_4a572b1e` | Archaeological and historical periods (Europe, Mediterranean, Ancient Egypt, Near East, Japan), dynasties/rulers, and the fine-grained chronological grid. |
| **9** | **Technische Dokumentation** / *Technical Documentation* | `http://vocabs.bcdh.uni-bonn.de/hector_3d_documentation/concept_f680c28a` | 3D capture methods (photogrammetry, TLS, SLS), post-processing, AI-assisted methods & IPTC Digital Source Types, hardware/sensors, capture accessories, software, file formats, georeferencing, and archaeological fieldwork activity types (`Maßnahmenart`). |

---

## 2. URI Stability Guarantee

All previously minting concept URIs from the three legacy namespaces (`hector_heritage_assets/`, `hector_epochs/`, and `hector_3d_documentation/`) are **preserved verbatim** inside `hector.ttl` and bound to the unified `http://vocabs.bcdh.uni-bonn.de/hector/scheme` via `skos:inScheme`. Existing CARARE XML exports, HERMES records, and repository deposits remain 100% resolvable and backward-compatible.

---

## 3. External Authority Alignments & Multilingual Coverage

| Authority / Source | Relation | Count | Scope |
| :--- | :--- | ---: | :--- |
| **LVR Wortnetz Kultur (WNK)** (`http://lvr.vocnet.org/wnk/...`) | `skos:exactMatch` | **1,225** | Archaeological finds (`Funde`) & features (`Befunde`) |
| **Kerameikos.org** (`https://kerameikos.org/id/...`) | `skos:exactMatch` / `skos:broadMatch` | **304** / **21** | Greek vase painters (201), vessel shapes (73), techniques/wares (20), materials (10), regional styles (21) |
| **iDAI.chronontology (DAI)** (`https://chronontology.dainst.org/period/...`) | `skos:closeMatch` | **160** | Archaeological & historical periods, dynasties, and reigns |
| **Wikidata / Getty AAT / GND / RCE / British Museum / LVR** | `skos:exactMatch` | **5,592** | Cross-domain Linked Open Data links & provenance URIs |
| **Total `skos:exactMatch` + `skos:closeMatch` + `skos:broadMatch`** | | **7,302** | |

Multilingual `skos:prefLabel` coverage includes German (`@de`), English (`@en`), Spanish (`@es`), French (`@fr`), Italian (`@it`), Dutch (`@nl`), Modern Greek (`@el`), Japanese (`@ja`), Chinese (`@zh`), Portuguese (`@pt`), Catalan (`@ca`), Polish (`@pl`), Swedish (`@sv`), Danish (`@da`), Turkish (`@tr`), and Arabic (`@ar`), enriched from Kerameikos.org, LVR WNK, and Wikidata without ever overwriting curated German/English labels.

---

## 4. Audit & Review Reports (`reports/`)

For full scholarly transparency and editorial review, all automated merges and authority matches are documented in UTF-8 BOM CSV files:

* [`reports/rhineland_merge_report.csv`](reports/rhineland_merge_report.csv) — All 670 duplicate concepts merged from LVR Rhineland into canonical HECTOR URIs (105 Heritage Assets + 565 Epochs).
* [`reports/kerameikos_matches_report.csv`](reports/kerameikos_matches_report.csv) — All 304 type-safe Kerameikos.org `skos:exactMatch` alignments.
* [`reports/chronontology_matches_report.csv`](reports/chronontology_matches_report.csv) — All 149 API-matched iDAI.chronontology `skos:closeMatch` alignments with start/end timespans.
* [`reports/wnk_review_candidates.csv`](reports/wnk_review_candidates.csv) — 11 remaining `altLabel` / shared-URI WNK edge cases flagged for manual editorial review.
