# Workshop: Controlled Vocabularies with SKOS & the HECTOR Editor

Teaching materials for a 60-minute introduction to controlled vocabularies, the W3C **SKOS** (*Simple Knowledge Organization System*) standard, and hands-on vocabulary work with the **HECTOR Editor** (Bonn Center for Digital Humanities, University of Bonn / NFDI4Objects).

## Materials

| File | Description |
| --- | --- |
| **[HECTOR_SKOS_Workshop_Slides.pdf](HECTOR_SKOS_Workshop_Slides.pdf)** | Presentation slides (16 slides: motivation, SKOS fundamentals, HECTOR case study, demonstration & exercise) |
| **[HECTOR_SKOS_Workshop_Worksheet.pdf](HECTOR_SKOS_Workshop_Worksheet.pdf)** | 20-minute hands-on worksheet (4 tasks, additional tasks, solutions & SKOS reference table) |
| **[HECTOR_SKOS_Workshop_Worksheet.docx](HECTOR_SKOS_Workshop_Worksheet.docx)** | Editable Word version of the worksheet for local adaptation |
| **[workshop_vocabulary.ttl](workshop_vocabulary.ttl)** | Demo vocabulary (16 concepts in two facets — *Vessel* and *Material* — with 3 built-in errors for the quality-check exercise) |

## Session Outline (60 minutes)

| Duration | Section | Topic |
| --- | --- | --- |
| 10′ | **Motivation** | Terminological heterogeneity in research data |
| 10′ | **SKOS fundamentals** | URIs, labels (`prefLabel`/`altLabel`), hierarchy & polyhierarchy, definitions, mappings |
| 5′ | **Case study: HECTOR** | Faceted vocabulary of the BCDH (9 facets, post-coordination) |
| 10′ | **Demonstration** | Loading, inspecting and creating concepts in the HECTOR Editor |
| 20′ | **Exercise** | Editing `workshop_vocabulary.ttl` following the worksheet |
| 5′ | **Discussion** | Questions and participant use cases |

## Preparation for Participants

### Option A: Prebuilt Desktop App (recommended, no Python required)
Download the latest release for **Windows** or **macOS** from the [GitHub Releases](https://github.com/bcdhbonn/hector-editor-skos/releases/latest) page:
- **Windows (x64):** `HECTOR-Editor-Windows-x64.exe`
- **macOS (Apple Silicon / M1–M4):** `HECTOR-Editor-macOS-arm64.dmg`
- **macOS (Intel):** `HECTOR-Editor-macOS-x64.dmg`

### Option B: Run from Source (Python 3.8+)
```bash
git clone https://github.com/bcdhbonn/hector-editor-skos.git
cd hector-editor-skos
pip install -r requirements.txt
python hector_editor.py
```
*(On Linux, Tkinter may need to be installed separately: `sudo apt install python3-tk`.)*

### Working Copy
Before starting the exercise, make a copy of [`workshop_vocabulary.ttl`](workshop_vocabulary.ttl) (e.g., `my_vocabulary.ttl`) and edit only the copy. **Note:** *Commit Changes / Save Concept* writes directly to the open `.ttl` file and cannot be undone.
