<p align="center">
  <img src="hector_logo.png" alt="HECTOR Logo" width="420">
</p>

# HECTOR-Editor

HECTOR-Editor is a lightweight, responsive desktop application built with Python and CustomTkinter for managing semantic SKOS vocabularies. Tailored for workflows in the Digital Humanities and archaeological data management, it allows researchers to easily build, edit, and serialize structured hierarchical concept schemes.

## ✨ Key Features (Editor)
* **SKOS Hierarchy Management:** Visually construct and manage `skos:Concept` hierarchies, top concepts, and automatically synchronized reciprocal `skos:broader` / `skos:narrower` relationships.
* **Multilingual Support:** Dynamic UI for managing `skos:prefLabel` and `skos:altLabel` across multiple language codes (DE/EN).
* **Polyhierarchical Support:** Concepts can be linked to multiple broader terms, allowing for an accurate representation of complex knowledge domains (e.g., Neuzeit centuries linked to both Neuzeit and the Chronological Grid).
* **Chronological Sorting:** The Treeview sorts all periods, millennia, centuries, halves, and quarters chronologically based on their German labels.
* **Data Quality & Integrity Checks:** Built-in tools to keep vocabularies clean and consistent:
    * **Reciprocal Synchronization:** A tool to automatically generate and synchronize missing `skos:narrower` relations from existing `skos:broader` relations (and vice-versa).
    * **Repair Missing URI Labels:** Generates english `skos:prefLabel` values dynamically from local parts of the concept URIs.
    * **Health Check validation:** Scans for orphan concepts missing both broader hierarchy and scheme top-concept linkage.
* **Authority File Integration:** Built-in asynchronous querying and exact matching (`skos:exactMatch`) for:
    * Wikidata API
    * Getty Art & Architecture Thesaurus (AAT)
    * Gemeinsame Normdaten (GND)
* **Turtle Serialization:** Native import and export of robust `.ttl` (Turtle) graphs using RDFLib.

---

## 🚀 Installation & Usage

### Prebuilt Executables (Windows & macOS)
Ready-to-use binaries (no Python installation required) are available on the **[GitHub Releases](https://github.com/bcdhbonn/hector-editor-skos/releases/latest)** page:
- **Windows (x64):** `HECTOR-Editor-Windows-x64.exe`
- **macOS (Apple Silicon / M1–M4):** `HECTOR-Editor-macOS-arm64.dmg`
- **macOS (Intel):** `HECTOR-Editor-macOS-x64.dmg`

### Running from Source (Python 3.8+)
1. Clone this repository:
   ```bash
   git clone https://github.com/bcdhbonn/hector-editor-skos.git
   cd hector-editor-skos
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the editor:
   ```bash
   python hector_editor.py
   ```

---

## 📂 Vocabulary Folder (`vocabularies/`)

This directory hosts the canonical unified **HECTOR v2.0** SKOS vocabulary at **`vocabularies/hector/hector.ttl`** (9,183 concepts across 9 orthogonal facets, published live at <https://vocabs.bcdh.uni-bonn.de/hector/de/>), along with the historical v1 base vocabularies archived under `vocabularies/legacy/`.

For full documentation of the 9-facet architecture, migration report, and archived legacy files, please refer to **[vocabularies/README.md](vocabularies/README.md)** and **[vocabularies/hector/MIGRATION_AND_CHANGELOG.md](vocabularies/hector/MIGRATION_AND_CHANGELOG.md)**.

---

## 🎓 Workshop & Teaching Materials (`workshop/`)

The **[`workshop/`](workshop/README.md)** folder contains a ready-to-use 60-minute workshop (*Controlled Vocabularies with SKOS*) including:
- Presentation slides ([`HECTOR_SKOS_Workshop_Slides.pdf`](workshop/HECTOR_SKOS_Workshop_Slides.pdf))
- Hands-on worksheet ([`HECTOR_SKOS_Workshop_Worksheet.pdf`](workshop/HECTOR_SKOS_Workshop_Worksheet.pdf) / [`.docx`](workshop/HECTOR_SKOS_Workshop_Worksheet.docx))
- Demo vocabulary with 16 concepts and 3 built-in data-quality exercises ([`workshop_vocabulary.ttl`](workshop/workshop_vocabulary.ttl))

---

## 🤝 Project Context & Funding
This tool was developed as part of the consortium **NFDI4Objects** (National Research Data Infrastructure for Objects of Material Cultural Heritage) within Taskarea 1.

NFDI4Objects is funded by the German Research Foundation (DFG) - Project number 441958489.

<p align="center">
  <br>
  <a href="https://www.nfdi4objects.net/">
    <img src="assets/n4o_logo.png" alt="NFDI4Objects Logo" height="80">
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.dfg.de/">
    <img src="assets/dfg_logo.jpg" alt="DFG Logo" height="50">
  </a>
</p>

