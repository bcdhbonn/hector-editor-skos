import os
import csv
import hashlib
import re
from rdflib import Graph, Literal, RDF, SKOS, URIRef, Namespace
import befund_mapping

# Base namespace definition for LVR Grabungsrichtlinien
NAMESPACE_BASE = "http://vocabs.bcdh.uni-bonn.de/lvr/"
DCTERMS = Namespace("http://purl.org/dc/terms/")
WNK_RDF_PATH = os.path.join("LVR", "http_lvr.vocnet.org_wnk_wk000249.rdf")

def clean_lbl(label):
    if not label:
        return ""
    # remove text in parentheses, e.g. "Bildstock (Bauwerk)" -> "Bildstock"
    lbl = re.sub(r"\(.*?\)", "", label)
    # lowercase and strip whitespace
    return lbl.strip().lower()

def load_wnk_index():
    if not os.path.exists(WNK_RDF_PATH):
        print(f"Warning: WNK RDF file not found at {WNK_RDF_PATH}. Hierarchy import from WNK is disabled.")
        return {}, {}, None

    print("Loading Wortnetz Kultur (WNK) RDF file (this may take a few seconds)...")
    g_wnk = Graph()
    g_wnk.parse(WNK_RDF_PATH, format="xml")
    print(f"Loaded WNK RDF. Triples: {len(g_wnk)}")

    uri_index = {}
    label_index = {}

    concepts = list(g_wnk.subjects(RDF.type, SKOS.Concept))
    for concept in concepts:
        concept_uri = str(concept)
        
        # Get labels
        labels = []
        for pl in g_wnk.objects(concept, SKOS.prefLabel):
            labels.append(str(pl))
        for al in g_wnk.objects(concept, SKOS.altLabel):
            labels.append(str(al))
            
        # Get exactMatches
        gnd_matches = []
        aat_matches = []
        for em in g_wnk.objects(concept, SKOS.exactMatch):
            em_str = str(em)
            if "d-nb.info/gnd" in em_str:
                gnd_matches.append(em_str)
            elif "vocab.getty.edu/aat" in em_str:
                aat_matches.append(em_str)

        # Definition
        definition = ""
        defs = [str(d) for d in g_wnk.objects(concept, SKOS.definition) if d.language == 'de']
        if defs:
            definition = defs[0]
        else:
            defs_any = [str(d) for d in g_wnk.objects(concept, SKOS.definition)]
            if defs_any:
                definition = defs_any[0]
                
        # Get broader URIs
        broader_uris = [str(b) for b in g_wnk.objects(concept, SKOS.broader)]
        
        # Primary label for tracking
        pref_de_lbls = [str(pl) for pl in g_wnk.objects(concept, SKOS.prefLabel) if pl.language == 'de']
        pref_de = pref_de_lbls[0] if pref_de_lbls else (labels[0] if labels else "")
        
        concept_data = {
            "uri": concept_uri,
            "pref_de": pref_de,
            "definition": definition,
            "gnd": gnd_matches[0] if gnd_matches else "",
            "aat": aat_matches[0] if aat_matches else "",
            "broader_uris": broader_uris,
            "narrower_uris": []
        }
        
        uri_index[concept_uri] = concept_data
        
        # Store clean labels in map
        for label in labels:
            c = clean_lbl(label)
            if c:
                if c in label_index:
                    existing = label_index[c]
                    existing_score = (1 if existing["gnd"] else 0) + (1 if existing["aat"] else 0)
                    new_score = (1 if concept_data["gnd"] else 0) + (1 if concept_data["aat"] else 0)
                    if new_score > existing_score:
                        label_index[c] = concept_data
                else:
                    label_index[c] = concept_data

    # Populate narrower relations based on broader relations
    for concept_uri, data in uri_index.items():
        for b_uri in data["broader_uris"]:
            if b_uri in uri_index:
                uri_index[b_uri]["narrower_uris"].append(concept_uri)

    return uri_index, label_index, g_wnk


def c_uri(category, term):
    """Generates a stable, opaque abstract concept URI from a category and term label."""
    name = f"{category}_{term}".lower().strip()
    h = hashlib.sha256(name.encode('utf-8')).hexdigest()[:8]
    return URIRef(f"{NAMESPACE_BASE}c_{h}")

def main():
    uri_index, label_index, g_wnk = load_wnk_index()
    output_dir = os.path.join("vocabularies", "lvr")
    output_file = os.path.join(output_dir, "LVR_Grabungsrichtlinien.ttl")
    os.makedirs(output_dir, exist_ok=True)

    g = Graph()
    g.bind("skos", SKOS)
    g.bind("rdf", RDF)
    g.bind("dcterms", DCTERMS)
    g.bind("lvr", URIRef(NAMESPACE_BASE))

    # 1. Create LVR Concept Scheme
    scheme = URIRef(f"{NAMESPACE_BASE}scheme")
    g.add((scheme, RDF.type, SKOS.ConceptScheme))
    g.add((scheme, SKOS.prefLabel, Literal("LVR-Grabungsrichtlinien Vokabular", lang="de")))
    g.add((scheme, SKOS.prefLabel, Literal("LVR Excavation Guidelines Vocabulary", lang="en")))
    g.add((scheme, SKOS.definition, Literal("Ein vereintes SKOS-Vokabular der Grabungsrichtlinien des Landschaftsverbandes Rheinland (LVR).", lang="de")))
    g.add((scheme, SKOS.definition, Literal("A unified SKOS vocabulary for the excavation guidelines of the Landschaftsverband Rheinland (LVR).", lang="en")))

    # 2. Define the 5 top categories
    categories = {
        "befundansprachen": {
            "de": "Befundansprachen",
            "en": "Feature Classifications",
            "def": "Klassifikation von archäologischen Befunden laut LVR-Grabungsrichtlinien.",
            "csv": "Befundansprachen_Hierarchie.csv"
        },
        "datierungen": {
            "de": "Datierungen",
            "en": "Dating and Chronology",
            "def": "Chronologische Datierungen und Epochen laut LVR-Grabungsrichtlinien.",
            "csv": "Liste_WNK-Datierungen.csv"
        },
        "fundansprachen": {
            "de": "Fundansprachen",
            "en": "Find and Artifact Classifications",
            "def": "Klassifikation von archäologischen Funden und Artefakten laut LVR-Grabungsrichtlinien.",
            "csv": "Liste_WNK-Fundansprachen.csv"
        },
        "material": {
            "de": "Material",
            "en": "Materials",
            "def": "Klassifikation von Werkstoffen und Materialien laut LVR-Grabungsrichtlinien.",
            "csv": "Liste_WNK-Material.csv"
        },
        "merkmal": {
            "de": "Merkmal",
            "en": "Attributes and Characteristics",
            "def": "Zusatzmerkmale und Eigenschaften zur Beschreibung von Objekten laut LVR-Grabungsrichtlinien.",
            "csv": "Liste_WNK-Merkmal.csv"
        }
    }

    # Add top categories to scheme
    for key, val in categories.items():
        cat_uri = URIRef(f"{NAMESPACE_BASE}c_{key}")
        g.add((cat_uri, RDF.type, SKOS.Concept))
        g.add((cat_uri, SKOS.inScheme, scheme))
        g.add((cat_uri, SKOS.prefLabel, Literal(val["de"], lang="de")))
        g.add((cat_uri, SKOS.prefLabel, Literal(val["en"], lang="en")))
        g.add((cat_uri, SKOS.definition, Literal(val["def"], lang="de")))
        g.add((scheme, SKOS.hasTopConcept, cat_uri))
        g.add((cat_uri, SKOS.topConceptOf, scheme))

    # Common source details
    creator_lit = Literal("Landschaftsverband Rheinland (LVR)", lang="de")
    source_uri = URIRef("https://bodendenkmalpflege.lvr.de/de/service/grabungsrichtlinien/grabungsrichtlinien_1.html")

    # Process each CSV file
    for cat_key, cat_data in categories.items():
        csv_path = os.path.join("LVR", cat_data["csv"])
        if not os.path.exists(csv_path):
            print(f"Warning: {csv_path} not found. Skipping...")
            continue
            
        print(f"Processing LVR Category '{cat_data['de']}' from {csv_path}...")
        terms = []
        
        # Determine encoding dynamically
        encoding = "utf-8"
        try:
            with open(csv_path, "r", encoding="utf-8") as f:
                f.read()
        except UnicodeDecodeError:
            encoding = "cp1252"

        with open(csv_path, "r", encoding=encoding) as f:
            reader = csv.reader(f, delimiter=";")
            header = next(reader)
            h_lower = [h.strip().lower() for h in header]
            
            # Find column indices
            idx_begriff = 0
            idx_broader = h_lower.index("broader") if "broader" in h_lower else -1
            idx_def = h_lower.index("definition") if "definition" in h_lower else 1
            idx_erl = h_lower.index("erläuterung") if "erläuterung" in h_lower else 2
            idx_verw = h_lower.index("verwendungshinweis") if "verwendungshinweis" in h_lower else 3
            idx_von = h_lower.index("von") if "von" in h_lower else 4
            idx_bis = h_lower.index("bis") if "bis" in h_lower else 5
            idx_wnk = h_lower.index("wnk_match") if "wnk_match" in h_lower else -1
            idx_gnd = h_lower.index("gnd_match") if "gnd_match" in h_lower else -1
            idx_aat = h_lower.index("aat_match") if "aat_match" in h_lower else -1
            
            for row in reader:
                if not row or not row[idx_begriff].strip():
                    continue
                
                def get_val(idx):
                    if idx >= 0 and idx < len(row):
                        return row[idx].strip()
                    return ""
                    
                begriff = get_val(idx_begriff)
                broader_term = get_val(idx_broader)
                definition = get_val(idx_def)
                erlaeuterung = get_val(idx_erl)
                verwendung = get_val(idx_verw)
                wnk_match = get_val(idx_wnk)
                gnd_match = get_val(idx_gnd)
                aat_match = get_val(idx_aat)
                
                von = None
                bis = None
                von_str = get_val(idx_von)
                if von_str:
                    try: von = int(von_str)
                    except ValueError: pass
                bis_str = get_val(idx_bis)
                if bis_str:
                    try: bis = int(bis_str)
                    except ValueError: pass

                terms.append({
                    "begriff": begriff,
                    "broader_term": broader_term,
                    "definition": definition,
                    "erlaeuterung": erlaeuterung,
                    "verwendung": verwendung,
                    "von": von,
                    "bis": bis,
                    "wnk_match": wnk_match,
                    "gnd_match": gnd_match,
                    "aat_match": aat_match,
                    "uri": c_uri(cat_key, begriff)
                })

        # Apply chronology nesting algorithm for Datierungen
        if cat_key == "datierungen":
            print("  Applying interval-containment nesting for Datierungen...")
            
            # Sort by range size descending
            def get_range_size(t):
                von_val = t["von"] if t["von"] is not None else -999999999999
                bis_val = t["bis"] if t["bis"] is not None else 999999999999
                return bis_val - von_val
                
            terms.sort(key=get_range_size, reverse=True)
            
            for d in terms:
                d_von = d["von"] if d["von"] is not None else -999999999999
                d_bis = d["bis"] if d["bis"] is not None else 999999999999
                d_range = d_bis - d_von
                
                # Find smallest enclosing parent
                candidates = []
                for p in terms:
                    if p["uri"] == d["uri"]:
                        continue
                    p_von = p["von"] if p["von"] is not None else -999999999999
                    p_bis = p["bis"] if p["bis"] is not None else 999999999999
                    p_range = p_bis - p_von
                    
                    if p_range > d_range and p_von <= d_von and p_bis >= d_bis:
                        candidates.append((p_range, p))
                        
                if candidates:
                    candidates.sort(key=lambda x: x[0])
                    d["parent_uri"] = candidates[0][1]["uri"]
                else:
                    d["parent_uri"] = URIRef(f"{NAMESPACE_BASE}c_{cat_key}")
        else:
            # Create clean label mapping
            clean_map = {}
            for t in terms:
                c = clean_lbl(t["begriff"])
                if c:
                    clean_map[c] = t

            # Categorized root concepts
            cat_root_uri = URIRef(f"{NAMESPACE_BASE}c_{cat_key}")

            # 1. Match LVR concepts with WNK and perform hierarchy imports (depth=1)
            imported_concepts = {}
            if g_wnk is not None:
                # First pass: resolve exact matches and discover broader/narrower concepts to import
                for t in terms:
                    wnk_uri = t.get("wnk_match")
                    if not wnk_uri and label_index:
                        c = clean_lbl(t["begriff"])
                        if c in label_index:
                            wnk_uri = label_index[c]["uri"]
                            t["wnk_match"] = wnk_uri
                            t["gnd_match"] = label_index[c]["gnd"]
                            t["aat_match"] = label_index[c]["aat"]

                    if wnk_uri and wnk_uri in uri_index:
                        wnk_data = uri_index[wnk_uri]
                        
                        # Process broader concepts
                        for b_uri in wnk_data["broader_uris"]:
                            if b_uri in uri_index:
                                b_data = uri_index[b_uri]
                                b_clean = clean_lbl(b_data["pref_de"])
                                if b_clean in clean_map:
                                    t["parent_uri"] = clean_map[b_clean]["uri"]
                                else:
                                    if b_uri not in imported_concepts:
                                        imported_lvr_uri = c_uri(cat_key, b_data["pref_de"])
                                        imported_concepts[b_uri] = {
                                            "begriff": b_data["pref_de"],
                                            "definition": b_data["definition"],
                                            "erlaeuterung": "",
                                            "verwendung": "",
                                            "von": None,
                                            "bis": None,
                                            "wnk_match": b_uri,
                                            "gnd_match": b_data["gnd"],
                                            "aat_match": b_data["aat"],
                                            "uri": imported_lvr_uri,
                                            "parent_uri": cat_root_uri
                                        }
                                    t["parent_uri"] = imported_concepts[b_uri]["uri"]

                        # Process narrower concepts
                        for n_uri in wnk_data["narrower_uris"]:
                            if n_uri in uri_index:
                                n_data = uri_index[n_uri]
                                n_clean = clean_lbl(n_data["pref_de"])
                                if n_clean in clean_map:
                                    clean_map[n_clean]["parent_uri"] = t["uri"]
                                else:
                                    if n_uri not in imported_concepts:
                                        imported_lvr_uri = c_uri(cat_key, n_data["pref_de"])
                                        imported_concepts[n_uri] = {
                                            "begriff": n_data["pref_de"],
                                            "definition": n_data["definition"],
                                            "erlaeuterung": "",
                                            "verwendung": "",
                                            "von": None,
                                            "bis": None,
                                            "wnk_match": n_uri,
                                            "gnd_match": n_data["gnd"],
                                            "aat_match": n_data["aat"],
                                            "uri": imported_lvr_uri,
                                            "parent_uri": t["uri"]
                                        }
                                    else:
                                        if imported_concepts[n_uri]["parent_uri"] == cat_root_uri:
                                            imported_concepts[n_uri]["parent_uri"] = t["uri"]

                for imp_concept in imported_concepts.values():
                    terms.append(imp_concept)
                    clean_map[clean_lbl(imp_concept["begriff"])] = imp_concept

            # Generate intermediate hierarchy concepts for befundansprachen
            if cat_key == "befundansprachen":
                for node_id, node_data in befund_mapping.HIERARCHY.items():
                    concept_uri = URIRef(f"{NAMESPACE_BASE}c_befund_{node_id}")
                    g.add((concept_uri, RDF.type, SKOS.Concept))
                    g.add((concept_uri, SKOS.inScheme, scheme))
                    g.add((concept_uri, SKOS.prefLabel, Literal(node_data["label"], lang="de")))
                    
                    if node_data["parent"] == "befundansprachen":
                        parent_uri = cat_root_uri
                    else:
                        parent_uri = URIRef(f"{NAMESPACE_BASE}c_befund_{node_data['parent']}")
                    
                    g.add((concept_uri, SKOS.broader, parent_uri))
                    g.add((concept_uri, DCTERMS.creator, creator_lit))
                    g.add((concept_uri, DCTERMS.source, source_uri))

            top_categories = {}
            for t in terms:
                begriff = t["begriff"]
                c_lbl = clean_lbl(begriff)
                parent_uri = None

                # 1. First, check if broader_term is specified in CSV (for all categories)
                broader_term = t.get("broader_term")
                if broader_term:
                    if cat_key == "befundansprachen" and broader_term.startswith("Top: "):
                        safe_name = broader_term.replace("Top: ", "").strip().lower().replace(" ", "_").replace(",", "")
                        parent_uri = URIRef(f"{NAMESPACE_BASE}c_befund_top_{safe_name}")
                        top_categories[parent_uri] = broader_term.replace("Top: ", "").strip()
                    else:
                        parent_uri = c_uri(cat_key, broader_term)

                # 2. If not specified in CSV, fallback to WNK parent mapped earlier
                if parent_uri is None:
                    parent_uri = t.get("parent_uri")

                # 3. Apply category-specific overrides and manual suffix checks if no broader term found
                if parent_uri is None:
                    if cat_key == "befundansprachen":
                        for rule_type, pattern, target_id in befund_mapping.RULES:
                            matched = False
                            if rule_type == 'exact' and c_lbl == pattern:
                                matched = True
                            elif rule_type == 'suffix' and c_lbl.endswith(pattern):
                                matched = True
                            elif rule_type == 'contains' and pattern in c_lbl:
                                matched = True
                            
                            if matched:
                                parent_uri = URIRef(f"{NAMESPACE_BASE}c_befund_{target_id}")
                                break

                    elif cat_key == "fundansprachen":
                        # Manual rules
                        if "werkzeug" in c_lbl or "(werkzeug)" in c_lbl or "(steinwerkzeug)" in c_lbl:
                            if begriff != "Werkzeug":
                                parent_uri = c_uri(cat_key, "Werkzeug")
                        elif "waffe" in c_lbl or "(waffe)" in c_lbl or "(schlagwaffe)" in c_lbl or "(schusswaffe)" in c_lbl:
                            if begriff != "Waffe":
                                parent_uri = c_uri(cat_key, "Waffe")
                        elif c_lbl.endswith("nadel"):
                            parent_uri = c_uri(cat_key, "Nadel (Objekttyp)")
                        elif c_lbl.endswith("ring"):
                            parent_uri = c_uri(cat_key, "Ring (Objekttyp)")
                        elif c_lbl.endswith("scherbe"):
                            parent_uri = c_uri(cat_key, "Scherbe")
                        elif c_lbl.endswith("fibel"):
                            parent_uri = c_uri(cat_key, "Fibel (Verschluss)")
                        elif c_lbl.endswith("klinge"):
                            parent_uri = c_uri(cat_key, "Klinge (Steinartefakt)")
                        elif c_lbl.endswith("platte"):
                            parent_uri = c_uri(cat_key, "Platte (Objekttyp)")
                        elif c_lbl.endswith("gefäß") or "(gefäß)" in c_lbl:
                            parent_uri = c_uri(cat_key, "Gefäß (Behälter)")
                        elif c_lbl.endswith("inschrift"):
                            parent_uri = c_uri(cat_key, "Inschrift")

                    elif cat_key == "material":
                        # Manual rules
                        if c_lbl.endswith("stein"):
                            parent_uri = c_uri(cat_key, "Gestein")
                        elif c_lbl.endswith("holz"):
                            parent_uri = c_uri(cat_key, "Holz")
                        elif "metall" in c_lbl or "(metall)" in c_lbl:
                            if begriff != "Metall":
                                parent_uri = c_uri(cat_key, "Metall")
                        elif "mineral" in c_lbl or "(mineral)" in c_lbl:
                            if begriff != "Mineral":
                                parent_uri = c_uri(cat_key, "Mineral")
                        elif c_lbl.endswith("papier"):
                            parent_uri = c_uri(cat_key, "Papier (Material)")
                        elif c_lbl.endswith("karton"):
                            parent_uri = c_uri(cat_key, "Karton (Material)")

                # 2. If no override, apply lexical suffix-matching
                if parent_uri is None:
                    candidates = []
                    for pc, p_item in clean_map.items():
                        if pc == c_lbl:
                            continue
                        if c_lbl.endswith(pc):
                            prefix_len = len(c_lbl) - len(pc)
                            # Ensure prefix length >= 3 to avoid false positives (e.g. Beton -> Ton)
                            if prefix_len >= 3:
                                candidates.append((len(pc), p_item["uri"]))
                    
                    if candidates:
                        candidates.sort(key=lambda x: x[0], reverse=True)
                        parent_uri = candidates[0][1]

                # 3. Handle manual overrides for Burg sub-types (e.g., Vorburg, Hauptburg) matching Burg
                if parent_uri is None and cat_key == "befundansprachen":
                    pass # We handled burg with befund_mapping already

                # 4. Fallback to category root
                if parent_uri is None:
                    parent_uri = cat_root_uri

                t["parent_uri"] = parent_uri

        # Write top categories
        if cat_key == "befundansprachen":
            for top_uri, top_label in top_categories.items():
                g.add((top_uri, RDF.type, SKOS.Concept))
                g.add((top_uri, SKOS.inScheme, scheme))
                g.add((top_uri, SKOS.prefLabel, Literal(top_label, lang="de")))
                g.add((top_uri, SKOS.broader, cat_root_uri))
                g.add((top_uri, DCTERMS.creator, creator_lit))
                g.add((top_uri, DCTERMS.source, source_uri))

        # Write terms into the SKOS graph
        for t in terms:
            concept_uri = t["uri"]
            g.add((concept_uri, RDF.type, SKOS.Concept))
            g.add((concept_uri, SKOS.inScheme, scheme))
            g.add((concept_uri, SKOS.prefLabel, Literal(t["begriff"], lang="de")))
            g.add((concept_uri, SKOS.broader, t["parent_uri"]))
            
            # Write matches
            if t.get("wnk_match"):
                g.add((concept_uri, SKOS.exactMatch, URIRef(t["wnk_match"])))
            if t.get("gnd_match"):
                g.add((concept_uri, SKOS.exactMatch, URIRef(t["gnd_match"])))
            if t.get("aat_match"):
                g.add((concept_uri, SKOS.exactMatch, URIRef(t["aat_match"])))

            # Common LVR provenance metadata
            g.add((concept_uri, DCTERMS.creator, creator_lit))
            g.add((concept_uri, DCTERMS.source, source_uri))

            if t["definition"]:
                g.add((concept_uri, SKOS.definition, Literal(t["definition"], lang="de")))
            if t["erlaeuterung"]:
                g.add((concept_uri, SKOS.scopeNote, Literal(f"Erläuterung: {t['erlaeuterung']}", lang="de")))
            if t["verwendung"]:
                g.add((concept_uri, SKOS.scopeNote, Literal(f"Verwendungshinweis: {t['verwendung']}", lang="de")))
                
            # Add custom LVR dating attributes if present
            if t["von"] is not None:
                g.add((concept_uri, URIRef(f"{NAMESPACE_BASE}von"), Literal(t["von"])))
            if t["bis"] is not None:
                g.add((concept_uri, URIRef(f"{NAMESPACE_BASE}bis"), Literal(t["bis"])))

    print(f"Serializing unified LVR SKOS graph to {output_file}...")
    g.serialize(destination=output_file, format="turtle")
    print("Done! LVR Grabungsrichtlinien SKOS vocabulary generated successfully.")

if __name__ == "__main__":
    main()
