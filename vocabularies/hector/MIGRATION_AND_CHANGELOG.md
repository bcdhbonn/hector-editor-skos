# HECTOR v2.0 — Migration, Sanitization & Consolidation Report

This document provides a complete, reproducible technical and domain-modeling record of the **HECTOR v2.0** restructuring, SKOS sanitization, vocabulary consolidation, and external authority alignment.

---

## 1. Motivation & Audit Findings (Pre-v2.0 State)

An automated `rdflib` W3C-SKOS audit and domain review of the three historical v1 vocabularies (`legacy/heritage_assets/heritage_assets.ttl`, `legacy/hector_epochs/HECTOR_Epoch.ttl`, and `legacy/hector_3d_documentation/HECTOR_3D_Documentation.ttl`) plus the legacy Skosmos `hector` instance revealed critical structural, semantic, and formal SKOS issues:

| Legacy Vocabulary | Concepts | Formal SKOS Violations Detected | Primary Taxonomic / Logical Issues |
| :--- | ---: | :--- | :--- |
| `heritage_assets.ttl` (v1) | 6,464 | **2 hierarchy cycles**, **60 SKOS-S14 violations** (>1 `prefLabel` per language), **68 concepts with no `prefLabel`** | 14 heterogeneous branches (object types, materials, vase painters, mythology, zoology, botany, cultures, measurements) placed flat under a single `Kulturgut / HeritageAsset` root. 94% of `Keramik` (2,591/2,755) were vase painters (agents), not ceramic types. |
| `HECTOR_3D_Documentation.ttl` (v1) | 150 | **149 concepts missing `skos:inScheme`**, **4 of 5 `TopConcepts` simultaneously had `skos:broader`** | Individual scanner (`Faro Focus S350`) and sub-branches appeared duplicated at top level in Skosmos; photographic accessories (`ColorChecker`, `Ringblitz`, `Drehteller`) misclassified under `Georeferenzierung`; spelling errors. |
| `HECTOR_Epoch.ttl` (v1) | 1,139 | 0 formal SKOS errors | Domain error: `Bischheimer Kultur` attached to `Jungpaläolithikum` (Upper Paleolithic) in addition to `Mittelneolithikum`. Missing core European, Mediterranean, Near Eastern, Egyptian, and Japanese periods. |
| `arch_vocab_rhineland.ttl` (LVR input) | 2,120 | 25 missing `skos:inScheme`, **2 orphan concepts** (`Numeruskastell`, `Kohortenkastell`) due to dangling broader URI | Not yet integrated into HECTOR; 566/577 epochs duplicated `HECTOR_Epoch.ttl`; lacked canonical LVR Wortnetz Kultur (WNK) `exactMatch` URIs. |

---

## 2. Formal W3C SKOS Sanitization

Every formal SKOS error detected in the audit was deterministically resolved:

1. **Hierarchy Cycles Broken (2 → 0):**
   * `Material` (`concept_b2501d30`) ↔ `Organisches Material` (`concept_5b7dee40`) — removed upward edge `Material skos:broader Organisches Material`.
   * `Giganten` (`concept_36cb2bb8`) ↔ `Gigantenkampf` (`concept_316162e9`) — removed cyclic edge `Giganten skos:broader Gigantenkampf`.
2. **SKOS-S14 Violations Resolved (60 → 0):**
   * Every concept with multiple `skos:prefLabel` literals in the same language was normalized to a single canonical `skos:prefLabel`, moving legitimate synonyms to `skos:altLabel` (e.g., `Kulturgut` / alt `HeritageAsset`; `Material` / alt `Stoff`; `Bildhauerei` / alt `Plastik`; `Hügelgrab` / alt `Tumulus`; `Brandbestattung` / alt `Feuerbestattung`; `Felsgrab` / alt `Felsengrab`).
   * Case-only English duplicates (`Mausoleum`/`mausoleum`, `Polis`/`polis`, `Lid`/`lid`, `Square`/`square`, etc.) were deduplicated.
   * The inappropriate English label `Nazi swastika` on the ancient geometric ornament `concept_355cc2c0` was removed (retaining `swastika`).
3. **Label-less Ghost Nodes Removed (68 → 0):**
   * 67 four-fold/eight-fold duplicated empty import stubs with no `skos:prefLabel` were removed after re-attaching valid children to their proper parents (e.g., `Rosenquartz` and `Rauchquartz` re-attached from 4 empty wrapper stubs directly to `Quartz` `concept_f0bb7117`).
   * One clean concept `Sikaner@de` / `Sicani@en` (previously 4 label-less stubs carrying `altLabel "Sikaner"` and erroneous child links to `Beleuchtungsgerät` and `Bildhauerei`) was restored under `Sizilier` with the broken child links removed.
4. **Scheme Membership, TopConcepts & Reciprocal Symmetry (100% enforced):**
   * Added `skos:inScheme <http://vocabs.bcdh.uni-bonn.de/hector/scheme>` to all **9,183** concepts (fixing 149 missing in 3D Documentation and 25 in LVR Rhineland).
   * Removed the 4 invalid `topConceptOf` flags on non-root 3D concepts (`Faro Focus S350`, `Laserscanning`, `Messverfahren`, `KI-gestützte Verfahren`).
   * Re-attached the 2 orphan concepts from LVR Rhineland (`Numeruskastell`, `Kohortenkastell`) to `Auxiliarkastell`.
   * Synchronized all `skos:broader` ↔ `skos:narrower` pairs bidirectionally (`0` asymmetries).

---

## 3. Taxonomic & Domain Restructuring (9-Facet Post-Coordinated Model)

Following the post-coordinated design principles of **Kerameikos.org**, **Getty AAT**, and **CIDOC CRM**, the single flat `Kulturgut` root was replaced by **9 orthogonal Top-Level Facets** under one unified `skos:ConceptScheme` (`http://vocabs.bcdh.uni-bonn.de/hector/scheme`). All existing concept URIs were preserved verbatim.

### Key Semantic Corrections

* **Homonym Collision Fixed (`Plastik` = Sculpture vs. Plastic):** Detached `Bildhauerei / Plastik` (`concept_7e334826`) from `Material` (`concept_b2501d30`).
* **Kerameikos.org Post-Coordination Applied (`Techniques, Styles & Wares`):**
  * Elevated **Facet 2 (`Techniken, Stile & Warengruppen`)** to a dedicated top-level facet separate from vessel shapes (`Facet 1`), materials (`Facet 3`), artists (`Facet 4`), and cultures (`Facet 6`).
  * Moved `Keramik` (`concept_6cf5b92a`) into Facet 2 and added a clean sub-branch **`Verzierungs- & Herstellungstechniken (Keramik)`** containing the existing pure technique nodes (`Schwarzfiguriger Stil`, `Rotfiguriger Stil`, `Weißgrundige Vase`, `Six Vase`, `Reliefkeramik`) plus **14 missing core Kerameikos.org ceramic techniques/wares** (`Schwarzfirnis`, `Korallenrot`, `Polychrome Keramik`, `Deckfarbe`, `Deckrot`, `Deckweiß`, `Umrisszeichnung`, `Silhouettentechnik`, `Ritzverzierung`, `Stempelverzierung`, `Eindruckverzierung`, `Kamares-Stil`, `Vasiliki-Ware`, `Meeresstil`).
  * Corrected the recurring spelling error `Orientalsierend` → `Orientalisierend` across Greek ceramic styles.
* **Artists & Workshops Separated (`Facet 4`):**
  * Moved **2,591 vase painters** (`concept_9fd757f1`) out of `Keramik → Feinkeramik` into **Facet 4 (`Akteure, Künstler & Werkstätten`)**.
  * Moved **Sicilian vase painter groups** (`*-Maler`, `*-Gruppe`) out of `Kulturen → Sizilier` into `Vasenmaler sizilisch` under Facet 4.
* **Glass Split (Material vs. Objects):**
  * Kept `Glas` (`concept_55f972de`) strictly under **Facet 3 (`Material`)**.
  * Moved `Glasgefäßform nach Isings` (110 Roman glass vessel types) and `Glasgefäß` to `Behälter → Gefäß` (**Facet 1**); moved `Glasskulptur` to `Bildhauerei`; moved `Glasperle`, `Glasring`, `Kameoglas`, `Glasmosaik`, `Goldglas`, and `Glaspfeife` to `Realia → Glasobjekte`.
* **Cultures vs. Mythology Cleaned (`Facets 5 & 6`):**
  * Moved **119 individual mythological Trojan heroes** (Iliad characters) out of `Kulturen → Trojaner` into `Griechische Mythologie → Trojanische Heroen (Ilias)` (**Facet 5**).
  * Detached `Dardaner` from `Kreter` and placed it directly under `Kulturen`.
* **Material & Architecture Cleanup:**
  * Detached `Baustoff` from `Architekturteil` (remains strictly under `Material`).
  * Grouped flat textile fibers (`Flachs`, `Hanf`, `Jute`, `Leinen`, `Seide`, `Wolle`) under `Organisches Material → Textilfasern`.
* **Zoology, Measurements, Epochs & 3D Documentation Fixes:**
  * Zoology: moved `Delphin` and `Wal` from `Fische` → `Säugetiere`; `Tintenfisch` from `Fische` → `Weichtiere`; `Tausendfüßer` from `Würmer` → `Gliederfüßer`.
  * Measurements: detached `Gewichtsmaß griechisch` from `Hohlmaß`.
  * Epochs: detached `Bischheimer Kultur` from `Jungpaläolithikum` (remains under `Mittelneolithikum`).
  * 3D Documentation: moved `Calibrite ColorChecker Passport Photo 2`, `Kreuzpolarisations-Ringblitz`, and `Drehteller` out of `Georeferenzierung` into `Aufnahmezubehör & Kalibrierung`; fixed typos (`Faro Foucus M70` → `Faro Focus M70`, `Rougness Map` → `Roughness Map`, `Geometrierduzierung` → `Geometriereduzierung`).

---

## 4. Lossless Merge of LVR Rhineland (`arch_vocab_rhineland.ttl`)

All 2,120 concepts of the LVR Rhineland archaeological vocabulary (`http://vocabs.bcdh.uni-bonn.de/LVR_Fundansprachen/`) were integrated losslessly according to their semantic facet:

* **Duplicate Merging (670 concepts):**
  * **105 overlapping `Fund`/`Befund` concepts** and **565 overlapping `Epoche` concepts** were merged into existing canonical HECTOR URIs.
  * Missing `skos:definition`, `skos:altLabel`, multilingual `skos:prefLabel`, and external `skos:exactMatch` links were copied over; the original LVR URI was preserved on every concept as `skos:exactMatch` for provenance. Full list: [`reports/rhineland_merge_report.csv`](reports/rhineland_merge_report.csv).
* **New Concepts Imported:**
  * **1,421 new `Fund` & `Befund` concepts** integrated into Facets 1–3 (creating **`Archäologische Befunde & Bodendenkmäler`** for field archaeology, adding provincial Roman ceramics such as *Terra Sigillata*, *Mayener Ware*, *Belgische Ware*, *Terranigra*, and *Pingsdorfer Ware* to Facet 2, and integrating tools, weapons, costume/jewelry, coins, and sacral objects into Facet 1).
  * **12 new `Epoche` concepts** integrated into Facet 8 (`Epoche`).
  * **10 `Maßnahmenart` concepts** (*Ausgrabung, Rettungsgrabung, Sondage, Feldbegehung, Geophysik, Luftbildprospektion, Baubeobachtung, Bohrung, Fundmeldung, Zufallsfund*) integrated under Facet 9 (`Technische Dokumentation → Archäologische Maßnahmenart`) for CARARE `Activity.eventType`.

---

## 5. Parenthetical Disambiguation Cleanup

Trailing parenthetical qualifiers `(...)` in `skos:prefLabel` (e.g., `Schrank (Möbel)`, `Stempel (Gerät)`, `TIFF (Dateiformat)`, `KI-Denoising (Entrauschung)`) were automatically evaluated across each vocabulary:

* **Removed** (**484** non-homonym qualifiers across Heritage Assets, 3D Documentation, and Epochs) whenever the base label is unique within the vocabulary.
* **Preserved** (**152** true homonyms, e.g., `Scheibe (Architekturelement)` vs. `Scheibe (Objektgattung)`, `Schloss (Vorrichtung)` vs. `Schloss (Bauwerk)`, `Dateiformat (3D)` vs. `Dateiformat (Bild)`) whenever two or more distinct concepts share the same base label in the same language.

---

## 6. External Authority Alignments & Multilingual Enrichment

1. **LVR Wortnetz Kultur (WNK — CC BY 4.0 RDF Dump, 8,918 concepts):**
   * Matched **1,225 concepts** via unique 1:1 `prefLabel@de` (performed prior to parenthetical cleanup to maximize exact disambiguation) using canonical persistent URIs (`http://lvr.vocnet.org/wnk/wk...`).
   * Enriched missing `@en` labels and Getty AAT / GND / Wikidata links from WNK.
   * Explicitly excluded domain-reviewed false positives (`Fund` ≠ `Artefakt (Überrest)`, `Ausfalltor` ≠ `Pforte (Architektur)`). 11 `altLabel` / shared-URI edge cases are logged in [`reports/wnk_review_candidates.csv`](reports/wnk_review_candidates.csv).
2. **Kerameikos.org (`kerameikos.org.ttl`, 463 concepts):**
   * Type-safe alignment yielding **304 `skos:exactMatch`** (`201` vase painters/groups against `E21_Person`/`E74_Group`/`Agent`, `73` vessel shapes against `kon:Shape`, `20` techniques/styles/wares against `Technique`/`Style`/`Ware`, `10` materials against `E57_Material`) + **21 `skos:broadMatch`** from pre-coordinated regional ceramic styles (e.g., *Attisch Rotfigurig*) to their base Kerameikos technique (`red_figure`, `black_figure`, `white_ground`).
   * Imported **+607** additional AAT/Wikidata/GND/British Museum links and multilingual labels from Kerameikos. Full list: [`reports/kerameikos_matches_report.csv`](reports/kerameikos_matches_report.csv).
3. **iDAI.chronontology (DAI REST API):**
   * Matched **160 `skos:closeMatch`** links (`https://chronontology.dainst.org/period/...`) for non-raster archaeological/historical periods, dynasties, and reigns, excluding verified homonym false positives (e.g., American Archaic `-5000..-4000` rejected for Greek `Archaische Epoche`). Full list with start/end timespans: [`reports/chronontology_matches_report.csv`](reports/chronontology_matches_report.csv).
   * Added **26 curated missing core periods** with verified ChronOntology URIs and timespans across Europe (`Urnenfelderzeit`, `Völkerwanderungszeit`, `Merowingerzeit`, `Karolingerzeit`, `Ottonenzeit`, `Salierzeit`, `Stauferzeit`, `Renaissance`), Mediterranean (`Römische Republik`, `Mittelbyzantinische Zeit`, `Mittelhelladisch`, `Mittelkykladisch`), Near East (`Sassanidenreich`, `Osmanisches Reich`), Egypt (`Naqada I–III`), and Japan (`Jōmon-Zeit` through `Meiji-Zeit` under `Japanische Epochen` / `日本の時代区分`).
4. **Multilingual Enrichment (Wikidata & Kerameikos.org):**
   * Enriched all Wikidata- and Kerameikos-aligned concepts with missing `skos:prefLabel`s across **16 core languages** (`de, en, es, fr, it, nl, el, ja, pt, zh, ca, da, sv, pl, tr, ar`) without overwriting any curated German/English labels.

---

## 7. Final Automated SKOS Validation Summary

Validated with `rdflib` on `vocabularies/hector/hector.ttl`:

| Validation Metric | Result | Status |
| :--- | ---: | :---: |
| Total `skos:Concept`s | 9,183 | PASS |
| Total RDF Triples | 84,265 | PASS |
| `skos:hasTopConcept` count | 9 | PASS |
| Concepts with no `skos:prefLabel` | **0** | PASS |
| SKOS-S14 violations (>1 `prefLabel` per lang) | **0** | PASS |
| Concepts missing `skos:inScheme` | **0** | PASS |
| `TopConcept`s that also have `skos:broader` | **0** | PASS |
| Orphan concepts (no `broader` & not `TopConcept`) | **0** | PASS |
| `broader` ↔ `narrower` asymmetries | **0** | PASS |
| Hierarchy cycles in `skos:broader` | **0** | PASS |
| Total `skos:exactMatch` | 7,121 | PASS |
| Total `skos:closeMatch` (iDAI.chronontology) | 160 | PASS |


---

## v2.1 (2026-12-11) - Hierarchy cleanup of LVR Rhineland catch-all branches

A domain review after the LVR Rhineland merge showed that several LVR source categories had been imported as catch-all branches with logically wrong members. All changes are hierarchy-only (skos:broader/skos:narrower); no URI was deleted. The full per-concept log is in [
eports/v2.1_hierarchy_cleanup_log.tsv](reports/v2.1_hierarchy_cleanup_log.tsv). Scripts: ix_geologie_misplacements.py, cleanup_lvr_catchalls.py.

1. **Geology branch:** Brennraumboden (kiln floor), Beigabennische (grave-goods niche), Fussboden (floor) and Hoehlenheiligtum (cave sanctuary) were removed from *Geologie, Stratigraphie und Naturform* and placed under Ofen/Ofenteil, Nische + Grab, Architekturteil and Heiligtum. Conversely, natural features (Natur, Geofakt, Geroell, Maasei, Flusskies, Bioturbation, Tierbau, Schicht, Layerinterface etc.) were moved *into* the geology branch.
2. **Kilns:** 22 kiln types (Toepferofen, Kalkofen, Rennofen, Ziegelofen etc.) are now narrower concepts of Ofen. A new grouping concept Ofenteil / *kiln component* (ha:facet_kiln_components) holds 20 kiln components (Brennraum, Brennraumboden, Ofenrost, Ofenkuppel, Schuermuendung, Lochtenne etc.).
3. **Werkzeug und Geraet (441 -> 185 members):** non-tool concepts were re-classified into the appropriate object classes: architecture elements and a new Heizanlage sub-branch (hypocaust, praefurnium, tubulus, suspensura), sacral objects, writing/images/games, musical instruments, clothing, jewellery, weapons, coins/medals, containers and vessels, lighting, samples (Probe with 7 sample types), sherds (Scherbe), find categories. Moebel and Fahrzeug became classes of their own directly under Realia. 70 lithic artefact types were nested under Steinartefakt. Grabstichel (engraver's burin) was moved from sacral/grave objects to tools.
4. **Duplicates merged (20):** concepts imported twice from different LVR categories (e.g. Toepferofen, Glasofen, Hypokaustum, Fussboden, Pfosten, Praetorium, Wand (Architektur)) were merged. The redundant URI is kept resolvable but marked owl:deprecated true with dct:isReplacedBy pointing to the retained concept; its mappings, alternative labels and missing-language labels were transferred to the retained concept.
5. **Other parent fixes:** Quellheiligtum -> Heiligtum + Wasserbau und Hydrostruktur (no longer a burial feature); Flughafen, Faerberei, Schleiferei, Hof, Schlachtplatz, Feldbegrenzung, Plagge removed from the hydraulic branch; Bischheimer Kultur no longer under Jungpalaeolithikum; Schnurkeramische Kultur no longer under Bronzezeit.

Validation after cleanup: 0 broader/narrower asymmetries, 0 hierarchy cycles, 0 orphan (non-deprecated) concepts, 0 SKOS-S14 violations.


---

## v2.2 (2026-12-14) - Chronological grid separation, iDAI.chronontology timespans & 'Siedlung und Architektur' cleanup

1. **Chronological grid separated (Chronologisches Raster):** c_ad7adc66 (367 millennium/century/half-century/quarter-century timestamp concepts from LVR) was detached from Epoche (c_4a572b1e) and promoted to its own skos:TopConcept in hector:scheme (now 10 TopConcepts total). The 6 polyhierarchy links from Neuzeit (c_b6182e52) to the 16th-21st centuries were removed so epoch searches in HERMES only return historical/archaeological epochs while keeping LVR grid URIs intact.
2. **iDAI.chronontology timespans imported:** 144 epoch concepts matched to chronontology.dainst.org were enriched with human-readable skos:scopeNote (de/en) and machine-readable schema:startDate / schema:endDate literals derived from hasTimespan.
3. **Siedlung und Architektur cleanup (262 -> 3 direct children):** Misplaced LVR concepts were moved to their logical branches (Befestigung, Militärlager, Festung, Burg, Siedlung, Sakralbau, Kloster, Heiligtum, Sepulkral- und Bestattungsbefund, Wohnarchitektur, Gebäude, Raum, Mühle, Produktion und Handwerk, Wasserbau und Hydrostruktur, Geologie, Stratigraphie und Naturform, Kulturschicht, Archäologische Beobachtung). 9 clear LVR duplicates (Forum (Offener Raum), Oppidum (Siedlung), Stadt (Siedlung), Platz (Städtebau), Basilika (Halle), Turm (Bauwerk), Mühle (Baukomplex), Werft, Pflaster (Oberflächenelement)) were merged (owl:deprecated true + dct:isReplacedBy). Full log: [
eports/v2.2_siedlung_cleanup_log.tsv](reports/v2.2_siedlung_cleanup_log.tsv).
