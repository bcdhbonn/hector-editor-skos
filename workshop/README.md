# Workshop: Kontrollierte Vokabulare mit SKOS & HECTOR-Editor

Materialien für eine 60-minütige Einführung in kontrollierte Vokabulare, den W3C-Standard **SKOS** (*Simple Knowledge Organization System*) und die praktische Arbeit mit dem **HECTOR-Editor** (Bonn Center for Digital Humanities, Universität Bonn / NFDI4Objects).

## Materialien

| Datei | Inhalt |
| --- | --- |
| **[HECTOR_SKOS_Workshop_Folien.pdf](HECTOR_SKOS_Workshop_Folien.pdf)** | Präsentationsfolien (16 Folien: Motivation, SKOS-Grundlagen, Fallbeispiel HECTOR, Demo & Übung) |
| **[HECTOR_SKOS_Workshop_Uebungsblatt.pdf](HECTOR_SKOS_Workshop_Uebungsblatt.pdf)** | 20-minütiges Übungsblatt mit 4 Aufgaben, Zusatzaufgaben, Lösungen & SKOS-Übersicht |
| **[workshop_fundvokabular.ttl](workshop_fundvokabular.ttl)** | Demo-Vokabular (16 Konzepte in den Facetten *Gefäß* und *Material* inkl. 3 eingebauter Fehler für die Qualitätsprüfung) |

## Ablauf der Einheit (60 Minuten)

| Dauer | Abschnitt | Inhalt |
| --- | --- | --- |
| 10′ | **Motivation** | Terminologische Heterogenität in Fachdaten |
| 10′ | **SKOS-Grundlagen** | URI, Benennungen (`prefLabel`/`altLabel`), Hierarchie & Polyhierarchie, Definition, Mapping |
| 5′ | **Fallbeispiel HECTOR** | Facettiertes Vokabular des BCDH (9 Facetten, Postkoordination) |
| 10′ | **Demonstration** | Laden, Prüfen und Anlegen von Konzepten im HECTOR-Editor |
| 20′ | **Übung** | Praktische Bearbeitung von `workshop_fundvokabular.ttl` nach Übungsblatt |
| 5′ | **Diskussion** | Fragen und eigene Anwendungsfälle |

## Vorbereitung für Teilnehmende

### Option A: Fertige Desktop-App (empfohlen, ohne Python-Installation)
Laden Sie die aktuelle Version für **Windows** oder **macOS** auf der [GitHub-Releases-Seite](https://github.com/bcdhbonn/hector-editor-skos/releases/latest) herunter:
- **Windows (x64):** `HECTOR-Editor-Windows-x64.exe`
- **macOS (Apple Silicon / M1–M4):** `HECTOR-Editor-macOS-arm64.dmg`
- **macOS (Intel):** `HECTOR-Editor-macOS-x64.dmg`

### Option B: Start über Python (ab Python 3.8)
```bash
git clone https://github.com/bcdhbonn/hector-editor-skos.git
cd hector-editor-skos
pip install -r requirements.txt
python hector_editor.py
```
*(Unter Linux ist ggf. Tkinter nachzuinstallieren: `sudo apt install python3-tk`.)*

### Arbeitskopie anlegen
Erstellen Sie vor Beginn der Übung eine Kopie von [`workshop_fundvokabular.ttl`](workshop_fundvokabular.ttl) (z. B. `mein_vokabular.ttl`) und bearbeiten Sie ausschließlich diese Kopie. **Hinweis:** *Commit Changes / Save Concept* schreibt unmittelbar in die geöffnete `.ttl`-Datei.
