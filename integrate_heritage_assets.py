import os
import re
import hashlib
import rdflib
from rdflib import Graph, Literal, RDF, SKOS, URIRef, Namespace

BASE_URI = "http://vocabs.bcdh.uni-bonn.de/hector_heritage_assets/"
TH = Namespace(BASE_URI)
TARGET_PATH = os.path.join("vocabularies", "heritage_assets", "heritage_assets.ttl")

# Dictionaries for English translations of main facets and key category headers
FACET_TRANSLATIONS = {
    "botanik": "Botany",
    "zoologie": "Zoology",
    "glas": "Glass",
    "material": "Material",
    "mythologie": "Mythology",
    "realia": "Realia",
    "baum": "Tree",
    "blume": "Flower",
    "amphibien": "Amphibians",
    "einzeller": "Protozoa",
    "fische": "Fish",
    "insekten": "Insects",
    "krebse": "Crustaceans",
    "nesseltiere": "Cnidarians",
    "reptilien": "Reptiles",
    "säugetiere": "Mammals",
    "saugetiere": "Mammals",
    "säuger": "Mammals",
    "schwämme": "Sponges",
    "schwaemme": "Sponges",
    "spinne": "Spiders",
    "spinnen": "Spiders",
    "vögel": "Birds",
    "voegel": "Birds",
    "weichtiere": "Molluscs",
    "würmer": "Worms",
    "wuermer": "Worms",
    "glasfenster": "Stained glass / Glass window",
    "glasgefäß": "Glass vessel",
    "glasgefaess": "Glass vessel",
    "glasgefäßform nach isings": "Glass vessel shape according to Isings",
    "glasgefaessform nach isings": "Glass vessel shape according to Isings",
    "glasmosaik": "Glass mosaic",
    "glasperle": "Glass bead",
    "glaspfeife": "Glass blowpipe",
    "glasring": "Glass ring",
    "glasskulptur": "Glass sculpture",
    "goldglas": "Gold glass",
    "goldglasgefäß": "Gold glass vessel",
    "goldglasgefaess": "Gold glass vessel",
    "kameoglas": "Cameo glass",
    "rohglas": "Raw glass",
    "abfall": "Waste",
    "baustoff": "Building material",
    "email": "Enamel",
    "erz": "Ore",
    "fayence": "Faience",
    "gestein": "Rock / Stone",
    "glasfritte": "Glass frit",
    "holz": "Wood",
    "leder": "Leather",
    "metall": "Metal",
    "mineral": "Mineral",
    "obsidian": "Obsidian",
    "organisches material": "Organic material",
    "organisches_material": "Organic material",
    "pigment": "Pigment",
    "plastik": "Plastic",
    "quarz": "Quartz",
    "quartz": "Quartz",
    "stein": "Stone",
    "ton": "Clay",
    "antiquaria": "Antiquaria",
    "gerät": "Tool / Implement",
    "geraet": "Tool / Implement",
    "kleidung": "Clothing / Garments",
    "musikinstrument": "Musical instrument",
    "waffe": "Weapon / Armament",
    "griechische mythologie": "Greek mythology",
    "römische mythologie": "Roman mythology",
    "roemische mythologie": "Roman mythology",
    "maß- und größenangabe": "Dimensions and size information",
    "mass- und groessenangabe": "Dimensions and size information",
    "dimensions and size information": "Dimensions and size information"
}

def clean_text(text):
    if not text:
        return ""
    # replace underscores with spaces
    t = text.replace("_", " ").strip()
    return t

def generate_concept_uri(seed_str, existing_uris):
    h = hashlib.sha256(seed_str.encode("utf-8")).hexdigest()[:8]
    cand = TH[f"concept_{h}"]
    counter = 1
    while cand in existing_uris:
        h2 = hashlib.sha256(f"{seed_str}_{counter}".encode("utf-8")).hexdigest()[:8]
        cand = TH[f"concept_{h2}"]
        counter += 1
    existing_uris.add(cand)
    return cand

def build_merged_thesaurus():
    print("Loading existing target thesaurus:", TARGET_PATH)
    g_target = Graph()
    g_target.bind("skos", SKOS)
    g_target.bind("th", TH)
    
    if os.path.exists(TARGET_PATH):
        g_target.parse(TARGET_PATH, format="turtle")
    
    scheme_uri = TH["scheme"]
    root_uri = TH["concept_aeb4b812"] # Kulturgut / HeritageAsset
    
    # Ensure scheme and root exist
    if not (scheme_uri, RDF.type, SKOS.ConceptScheme) in g_target:
        g_target.add((scheme_uri, RDF.type, SKOS.ConceptScheme))
        g_target.add((scheme_uri, SKOS.prefLabel, Literal("BCDH Heritage Assets Vocabulary", lang="en")))
        g_target.add((scheme_uri, SKOS.prefLabel, Literal("BCDH Heritage Assets Vocabulary", lang="de")))
    
    g_target.add((scheme_uri, SKOS.hasTopConcept, root_uri))
    g_target.add((root_uri, RDF.type, SKOS.Concept))
    g_target.add((root_uri, SKOS.inScheme, scheme_uri))
    g_target.add((root_uri, SKOS.topConceptOf, scheme_uri))
    g_target.add((root_uri, SKOS.prefLabel, Literal("Kulturgut", lang="de")))
    g_target.add((root_uri, SKOS.prefLabel, Literal("HeritageAsset", lang="en")))

    existing_uris = set(g_target.subjects(RDF.type, SKOS.Concept))
    print(f"Loaded existing concepts: {len(existing_uris)}")
    
    # Map from lowercase German/English prefLabel to concept URIs in g_target
    label_to_uri = {}
    for c in existing_uris:
        for l in g_target.objects(c, SKOS.prefLabel):
            label_to_uri[str(l).strip().lower()] = c

    # Helper function to import an RDF/TTL graph into g_target
    def import_source_graph(src_path, fmt, default_root_label_de, default_root_label_en, default_root_parent=root_uri):
        if not os.path.exists(src_path):
            print(f"File not found: {src_path}")
            return
        
        print(f"\n--- Importing {src_path} ({fmt}) ---")
        g_src = Graph()
        g_src.parse(src_path, format=fmt)
        
        src_concepts = list(g_src.subjects(RDF.type, SKOS.Concept))
        print(f"Source has {len(src_concepts)} concepts, {len(g_src)} triples.")
        
        # Determine source roots (concepts without broader in src)
        src_broaders = set(g_src.subjects(SKOS.broader, None))
        src_roots = set(src_concepts) - src_broaders
        print(f"Source roots ({len(src_roots)}): {[str(r) for r in src_roots]}")
        
        # Local mapping from src_concept URI to target_concept URI
        src_to_target = {}
        
        # First pass: map or create target concepts
        for sc in src_concepts:
            # Extract labels
            de_labels = [clean_text(str(l)) for l in g_src.objects(sc, SKOS.prefLabel) if getattr(l, "language", None) in [None, "", "de"]]
            en_labels = [clean_text(str(l)) for l in g_src.objects(sc, SKOS.prefLabel) if getattr(l, "language", None) == "en"]
            it_labels = [clean_text(str(l)) for l in g_src.objects(sc, SKOS.prefLabel) if getattr(l, "language", None) == "it"]
            
            # If no language tag was present on prefLabel, treat as German
            if not de_labels and not en_labels and not it_labels:
                all_pls = [clean_text(str(l)) for l in g_src.objects(sc, SKOS.prefLabel)]
                if all_pls:
                    de_labels = all_pls
            
            # Check if concept already matches an existing concept by label
            matched_uri = None
            for lbl in de_labels + en_labels:
                lbl_lower = lbl.lower()
                if lbl_lower in label_to_uri:
                    matched_uri = label_to_uri[lbl_lower]
                    break
            
            if matched_uri:
                target_c = matched_uri
            else:
                seed = str(sc) if (str(sc).startswith("http") and "example.org" not in str(sc)) else (de_labels[0] if de_labels else (en_labels[0] if en_labels else str(sc)))
                target_c = generate_concept_uri(seed, existing_uris)
                g_target.add((target_c, RDF.type, SKOS.Concept))
                g_target.add((target_c, SKOS.inScheme, scheme_uri))
                
                # Register in label_to_uri
                for lbl in de_labels + en_labels:
                    label_to_uri[lbl.lower()] = target_c
            
            src_to_target[sc] = target_c
            
            # Add prefLabels
            for lbl in de_labels:
                if lbl:
                    g_target.add((target_c, SKOS.prefLabel, Literal(lbl, lang="de")))
                    # Add English label if available in FACET_TRANSLATIONS and not already present
                    lbl_low = lbl.lower()
                    if lbl_low in FACET_TRANSLATIONS and not any(g_target.objects(target_c, SKOS.prefLabel)):
                        en_trans = FACET_TRANSLATIONS[lbl_low]
                        g_target.add((target_c, SKOS.prefLabel, Literal(en_trans, lang="en")))
            
            for lbl in en_labels:
                if lbl:
                    g_target.add((target_c, SKOS.prefLabel, Literal(lbl, lang="en")))
            
            for lbl in it_labels:
                if lbl:
                    g_target.add((target_c, SKOS.prefLabel, Literal(lbl, lang="it")))
            
            # Auto-translate if English prefLabel is missing and German is in dictionary
            current_en = [str(l) for l in g_target.objects(target_c, SKOS.prefLabel) if getattr(l, "language", None) == "en"]
            if not current_en:
                for lbl in de_labels:
                    lbl_low = lbl.lower()
                    if lbl_low in FACET_TRANSLATIONS:
                        g_target.add((target_c, SKOS.prefLabel, Literal(FACET_TRANSLATIONS[lbl_low], lang="en")))
                        break
            
            # Add altLabels
            for al in g_src.objects(sc, SKOS.altLabel):
                al_text = clean_text(str(al))
                lang = getattr(al, "language", "de") or "de"
                if al_text:
                    g_target.add((target_c, SKOS.altLabel, Literal(al_text, lang=lang)))
            
            # Add definitions / scopeNotes
            for df in g_src.objects(sc, SKOS.definition):
                df_text = str(df).strip()
                lang = getattr(df, "language", "de") or "de"
                if df_text:
                    g_target.add((target_c, SKOS.definition, Literal(df_text, lang=lang)))
                    
            for sn in g_src.objects(sc, SKOS.scopeNote):
                sn_text = str(sn).strip()
                lang = getattr(sn, "language", "de") or "de"
                if sn_text:
                    g_target.add((target_c, SKOS.scopeNote, Literal(sn_text, lang=lang)))
            
            # Add exactMatch, closeMatch, relatedMatch
            for em in g_src.objects(sc, SKOS.exactMatch):
                g_target.add((target_c, SKOS.exactMatch, em))
            for cm in g_src.objects(sc, SKOS.closeMatch):
                g_target.add((target_c, SKOS.closeMatch, cm))
            for rm in g_src.objects(sc, SKOS.relatedMatch):
                g_target.add((target_c, SKOS.relatedMatch, rm))
                
        # Second pass: establish hierarchy (broader / narrower)
        for sc in src_concepts:
            target_c = src_to_target[sc]
            broaders = list(g_src.objects(sc, SKOS.broader))
            
            if broaders:
                for b in broaders:
                    if b in src_to_target:
                        target_b = src_to_target[b]
                        if target_b != target_c: # prevent self-loops
                            g_target.add((target_c, SKOS.broader, target_b))
                            g_target.add((target_b, SKOS.narrower, target_c))
            else:
                # If it is a root concept in source, attach to default_root_parent
                if default_root_parent and target_c != default_root_parent:
                    g_target.add((target_c, SKOS.broader, default_root_parent))
                    g_target.add((default_root_parent, SKOS.narrower, target_c))
                    
        print(f"Import finished for {src_path}. Target now has {len(list(g_target.subjects(RDF.type, SKOS.Concept)))} concepts.")

    # 1. Import vocab_heritage - Kopie.ttl (contains full translated tree: Mythologie, Realia, Maß- und Größenangabe, etc.)
    kopie_path = os.path.join("..", "vocab_heritage - Kopie.ttl")
    if os.path.exists(kopie_path):
        import_source_graph(kopie_path, "turtle", "Kulturgut", "HeritageAsset", default_root_parent=root_uri)
    
    # 2. Import ArcheoInf RDFs
    import_source_graph(os.path.join("..", "botanik_21_10_2009.rdf"), "xml", "Botanik", "Botany", default_root_parent=root_uri)
    import_source_graph(os.path.join("..", "zoologie_21_10_2009.rdf"), "xml", "Zoologie", "Zoology", default_root_parent=root_uri)
    import_source_graph(os.path.join("..", "glas_17_9_2009.rdf"), "xml", "Glas", "Glass", default_root_parent=root_uri)
    import_source_graph(os.path.join("..", "material_17_9_2009.rdf"), "xml", "Material", "Material", default_root_parent=root_uri)
    import_source_graph(os.path.join("..", "mythologie_6_6_2010.rdf"), "xml", "Mythologie", "Mythology", default_root_parent=root_uri)
    import_source_graph(os.path.join("..", "realia_17_8_2009.rdf"), "xml", "Realia", "Realia", default_root_parent=root_uri)

    # Fix known dangling/broken parent links from legacy exports:
    # 1. Footwear to Realia -> Kleidung -> Schuh
    schuh_uri = label_to_uri.get("schuh")
    if not schuh_uri:
        schuh_uri = generate_concept_uri("http://ArcheoInf/Realia/Schuh", existing_uris)
        g_target.add((schuh_uri, RDF.type, SKOS.Concept))
        g_target.add((schuh_uri, SKOS.inScheme, scheme_uri))
        g_target.add((schuh_uri, SKOS.prefLabel, Literal("Schuh", lang="de")))
        g_target.add((schuh_uri, SKOS.prefLabel, Literal("Shoe / Footwear", lang="en")))
        label_to_uri["schuh"] = schuh_uri
        
    kleidung_uri = label_to_uri.get("kleidung")
    if kleidung_uri:
        g_target.add((schuh_uri, SKOS.broader, kleidung_uri))
        g_target.add((kleidung_uri, SKOS.narrower, schuh_uri))

    footwear_terms = [
        "arbyle", "calceus equester", "calceus senatorius", "caliga", "crepida", 
        "embas", "gallica", "iphikratides", "kothornos", "kothurn", "lakonikai", 
        "mulleus", "pero", "perschioscher schuh", "sculponea", "soccus", "solea"
    ]
    for term in footwear_terms:
        c_uri = label_to_uri.get(term)
        if c_uri:
            # Remove any broader pointing to root Kulturgut or broken URI
            g_target.remove((c_uri, SKOS.broader, root_uri))
            g_target.remove((root_uri, SKOS.narrower, c_uri))
            g_target.add((c_uri, SKOS.broader, schuh_uri))
            g_target.add((schuh_uri, SKOS.narrower, c_uri))

    # 2. Mythologie dangling links (Theseus bei Minos -> Theseus-Sage / Theseus)
    theseus_c = label_to_uri.get("theseus")
    theseus_minos_c = label_to_uri.get("theseus bei minos")
    if theseus_c and theseus_minos_c:
        g_target.remove((theseus_minos_c, SKOS.broader, root_uri))
        g_target.remove((root_uri, SKOS.narrower, theseus_minos_c))
        g_target.remove((theseus_minos_c, SKOS.broader, theseus_minos_c)) # remove self-loop
        g_target.add((theseus_minos_c, SKOS.broader, theseus_c))
        g_target.add((theseus_c, SKOS.narrower, theseus_minos_c))

    # 3. Kulturen (concept_7e6fc993) -> Root Kulturgut, and Germanen -> Kulturen
    kulturen_uri = label_to_uri.get("kulturen")
    if kulturen_uri:
        # Remove dangling pruned parents
        for old_b in list(g_target.objects(kulturen_uri, SKOS.broader)):
            g_target.remove((kulturen_uri, SKOS.broader, old_b))
            g_target.remove((old_b, SKOS.narrower, kulturen_uri))
        g_target.add((kulturen_uri, SKOS.broader, root_uri))
        g_target.add((root_uri, SKOS.narrower, kulturen_uri))
        
        germanen_c = label_to_uri.get("germanen")
        if germanen_c:
            g_target.remove((germanen_c, SKOS.broader, root_uri))
            g_target.remove((root_uri, SKOS.narrower, germanen_c))
            g_target.remove((germanen_c, SKOS.broader, germanen_c)) # remove self loop
            g_target.add((germanen_c, SKOS.broader, kulturen_uri))
            g_target.add((kulturen_uri, SKOS.narrower, germanen_c))

    # Remove temporary concept_06753b47 if present
    temp_kult = TH["concept_06753b47"]
    if (temp_kult, RDF.type, SKOS.Concept) in g_target:
        for s, p, o in list(g_target.triples((temp_kult, None, None))):
            g_target.remove((s, p, o))
        for s, p, o in list(g_target.triples((None, None, temp_kult))):
            g_target.remove((s, p, o))

    # 4. Ensure Vasenmaler top concept in Kopie is merged under Keramik -> Feinkeramik -> Vasenmaler
    feinkeramik_uri = label_to_uri.get("feinkeramik")
    vasenmaler_uri = label_to_uri.get("vasenmaler")
    if feinkeramik_uri and vasenmaler_uri:
        # Check if vasenmaler is directly under root Kulturgut
        if (vasenmaler_uri, SKOS.broader, root_uri) in g_target:
            g_target.remove((vasenmaler_uri, SKOS.broader, root_uri))
            g_target.remove((root_uri, SKOS.narrower, vasenmaler_uri))
            g_target.add((vasenmaler_uri, SKOS.broader, feinkeramik_uri))
            g_target.add((feinkeramik_uri, SKOS.narrower, vasenmaler_uri))

    # 5. Remove any self-loops across entire graph
    for s, p, o in list(g_target):
        if s == o and p in [SKOS.broader, SKOS.narrower]:
            g_target.remove((s, p, o))

    # 6. Reciprocal synchronization: ensure all broader have narrower and vice-versa
    for s, o in list(g_target.subject_objects(SKOS.broader)):
        g_target.add((o, SKOS.narrower, s))
    for s, o in list(g_target.subject_objects(SKOS.narrower)):
        g_target.add((o, SKOS.broader, s))

    # 7. Check for any orphan concepts (concepts with no broader and not root)
    all_concepts = set(g_target.subjects(RDF.type, SKOS.Concept))
    concepts_with_broader = set(g_target.subjects(SKOS.broader, None))
    orphan_roots = all_concepts - concepts_with_broader - {root_uri}
    print(f"\nOrphan roots found ({len(orphan_roots)}):")
    for r in orphan_roots:
        lbls = list(g_target.objects(r, SKOS.prefLabel))
        print(f"  Attaching orphan root {r} ({lbls}) to root Kulturgut")
        g_target.add((r, SKOS.broader, root_uri))
        g_target.add((root_uri, SKOS.narrower, r))

    # Ensure inScheme on all concepts
    for c in all_concepts:
        g_target.add((c, SKOS.inScheme, scheme_uri))

    # Print summary of facets under Kulturgut
    print("\n=== TOP LEVEL FACETS UNDER KULTURGUT ===")
    direct_facets = sorted(list(g_target.objects(root_uri, SKOS.narrower)), key=lambda x: str(list(g_target.objects(x, SKOS.prefLabel))[0] if list(g_target.objects(x, SKOS.prefLabel)) else ''))
    total_tree_concepts = set([root_uri])
    for f in direct_facets:
        f_de = [str(l) for l in g_target.objects(f, SKOS.prefLabel) if getattr(l, "language", None) == "de"]
        f_en = [str(l) for l in g_target.objects(f, SKOS.prefLabel) if getattr(l, "language", None) == "en"]
        
        # count descendants
        desc = set([f])
        def count_desc(node):
            for ch in g_target.objects(node, SKOS.narrower):
                if ch not in desc:
                    desc.add(ch)
                    count_desc(ch)
        count_desc(f)
        total_tree_concepts.update(desc)
        print(f"  * {f_de} / {f_en} ({str(f).split('/')[-1]}): {len(desc)} concepts")

    print(f"\nTotal concepts reachable from root: {len(total_tree_concepts)} / {len(all_concepts)}")
    print(f"Total triples: {len(g_target)}")

    # Serialize to target file
    print(f"\nSerializing merged thesaurus to {TARGET_PATH} ...")
    g_target.serialize(destination=TARGET_PATH, format="turtle")
    print("Serialization complete!")

if __name__ == "__main__":
    build_merged_thesaurus()

