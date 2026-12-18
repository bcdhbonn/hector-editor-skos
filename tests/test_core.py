import unittest
import os
import shutil
from rdflib import Graph, URIRef, RDF, SKOS, Literal
from hector_core import VocabularyManager

class TestVocabularyManager(unittest.TestCase):
    def setUp(self):
        self.test_dir = "test_run_temp"
        os.makedirs(self.test_dir, exist_ok=True)
        self.vocab_path = os.path.join(self.test_dir, "test_vocab.ttl")
        self.mgr = VocabularyManager()

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    def test_create_and_load(self):
        self.mgr.create_new_vocabulary(
            self.vocab_path,
            "http://example.org/test/",
            "Test Vocab"
        )
        self.assertTrue(os.path.exists(self.vocab_path))
        
        # Load in another manager
        new_mgr = VocabularyManager()
        langs = new_mgr.load_data(self.vocab_path)
        self.assertEqual(new_mgr.scheme_uri, URIRef("http://example.org/test/scheme"))
        self.assertIn("en", langs)

    def test_save_and_retrieve_concept(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        concept_uri = URIRef("http://example.org/test/concept_1")
        
        pref_labels = [("Concept One", "en"), ("Konzept Eins", "de")]
        alt_labels = [("Synonym One", "en")]
        definition = "This is concept one."
        broader_parents = ["http://example.org/test/parent1"]
        
        # Add parent to vocabulary manager's graph first so it counts as a concept
        self.mgr.g.add((URIRef("http://example.org/test/parent1"), RDF.type, SKOS.Concept))
        
        self.mgr.save_concept(
            concept_uri,
            pref_labels,
            alt_labels,
            definition,
            "http://www.wikidata.org/entity/Q12345",
            "",
            "",
            broader_parents
        )
        
        details = self.mgr.get_concept_details(concept_uri)
        self.assertEqual(details["definition"], "This is concept one.")
        self.assertEqual(len(details["pref_labels"]), 2)
        self.assertEqual(len(details["alt_labels"]), 1)
        self.assertIn("http://example.org/test/parent1", details["broaders"])
        self.assertEqual(details["match_wiki"], "http://www.wikidata.org/entity/Q12345")
        self.assertIn((concept_uri, SKOS.inScheme, self.mgr.scheme_uri), self.mgr.g)

    def test_delete_concept(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        c2 = URIRef("http://example.org/test/concept_2")
        
        # Create hierarchy: c1 -> c2 (c2 is broader c1? No, c1 broader c2 means c1 is parent of c2, i.e., c2 SKOS.broader c1)
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c2, RDF.type, SKOS.Concept))
        self.mgr.g.add((c2, SKOS.broader, c1))
        
        # Test delete single concept (promoting child c2 to top concept)
        self.mgr.delete_concept_single(c1)
        self.assertNotIn(c1, self.mgr.get_concepts())
        self.assertIn(c2, self.mgr.get_concepts())
        self.assertIn((c2, SKOS.topConceptOf, self.mgr.scheme_uri), self.mgr.g)

    def test_health_check_and_fix_labels(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_without_label")
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        
        # Concept has no broader and no topConceptOf -> Orphan
        orphans = self.mgr.run_health_check()
        self.assertIn(c1, orphans)
        
        # Fix labels
        repaired = self.mgr.run_fix_labels()
        self.assertEqual(repaired, 1)
        self.assertEqual(self.mgr.get_label(c1, lang="en"), "Concept without label")

    def test_cycle_handling(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        c2 = URIRef("http://example.org/test/concept_2")
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c2, RDF.type, SKOS.Concept))
        
        # Create a cycle: c1 broader c2, and c2 broader c1
        self.mgr.g.add((c1, SKOS.broader, c2))
        self.mgr.g.add((c2, SKOS.broader, c1))
        
        # Attempting recursive delete on a cycle should complete without RecursionError
        self.mgr.delete_concept_recursive(c1)
        self.assertNotIn(c1, self.mgr.get_concepts())
        self.assertNotIn(c2, self.mgr.get_concepts())

    def test_multilingual_definitions(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        
        pref_labels = [("Concept One", "en")]
        alt_labels = []
        definitions = [("This is English definition.", "en"), ("Das ist die deutsche Definition.", "de")]
        
        self.mgr.save_concept(
            c1,
            pref_labels,
            alt_labels,
            definitions,
            "",
            "",
            "",
            []
        )
        
        details = self.mgr.get_concept_details(c1)
        self.assertEqual(len(details["definitions"]), 2)
        
        # Verify language tags
        en_def = next(d[0] for d in details["definitions"] if d[1] == "en")
        de_def = next(d[0] for d in details["definitions"] if d[1] == "de")
        self.assertEqual(en_def, "This is English definition.")
        self.assertEqual(de_def, "Das ist die deutsche Definition.")

    def test_get_concept_turtle(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c1, SKOS.prefLabel, Literal("Concept 1", lang="en")))
        
        turtle_str = self.mgr.get_concept_turtle(c1)
        self.assertIn("concept_1", turtle_str)
        self.assertIn("Concept 1", turtle_str)
        self.assertIn("a skos:Concept", turtle_str)

    def test_sync_reciprocal_relations(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        c2 = URIRef("http://example.org/test/concept_2")
        c3 = URIRef("http://example.org/test/concept_3")
        c4 = URIRef("http://example.org/test/concept_4")
        
        # Add a broader relation without reciprocal
        self.mgr.g.add((c1, SKOS.broader, c2))
        self.assertNotIn((c2, SKOS.narrower, c1), self.mgr.g)
        
        # Add a narrower relation without reciprocal
        self.mgr.g.add((c3, SKOS.narrower, c4))
        self.assertNotIn((c4, SKOS.broader, c3), self.mgr.g)

        # Add a hasTopConcept relation without reciprocal
        self.mgr.g.add((self.mgr.scheme_uri, SKOS.hasTopConcept, c1))
        self.assertNotIn((c1, SKOS.topConceptOf, self.mgr.scheme_uri), self.mgr.g)

        # Add a topConceptOf relation without reciprocal
        self.mgr.g.add((c3, SKOS.topConceptOf, self.mgr.scheme_uri))
        self.assertNotIn((self.mgr.scheme_uri, SKOS.hasTopConcept, c3), self.mgr.g)
        
        # Run sync
        added = self.mgr.sync_reciprocal_relations(auto_serialize=False)
        self.assertEqual(added, 4)
        
        self.assertIn((c2, SKOS.narrower, c1), self.mgr.g)
        self.assertIn((c4, SKOS.broader, c3), self.mgr.g)
        self.assertIn((c1, SKOS.topConceptOf, self.mgr.scheme_uri), self.mgr.g)
        self.assertIn((self.mgr.scheme_uri, SKOS.hasTopConcept, c3), self.mgr.g)

    def test_save_concept_reciprocal(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        p1 = URIRef("http://example.org/test/parent1")
        p2 = URIRef("http://example.org/test/parent2")
        
        self.mgr.g.add((p1, RDF.type, SKOS.Concept))
        self.mgr.g.add((p2, RDF.type, SKOS.Concept))
        
        # Save concept with parent p1
        self.mgr.save_concept(c1, [("Concept 1", "en")], [], [], "", "", "", [str(p1)])
        self.assertIn((c1, SKOS.broader, p1), self.mgr.g)
        self.assertIn((p1, SKOS.narrower, c1), self.mgr.g)
        
        # Save concept again with parent p2 instead of p1
        self.mgr.save_concept(c1, [("Concept 1", "en")], [], [], "", "", "", [str(p2)])
        self.assertNotIn((c1, SKOS.broader, p1), self.mgr.g)
        self.assertNotIn((p1, SKOS.narrower, c1), self.mgr.g)
        self.assertIn((c1, SKOS.broader, p2), self.mgr.g)
        self.assertIn((p2, SKOS.narrower, c1), self.mgr.g)

    def test_load_data_sync(self):
        # Create a temp file manually with only broader relations
        temp_mgr = VocabularyManager()
        temp_mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        p1 = URIRef("http://example.org/test/parent1")
        
        # Manually add only the broader relation and save
        temp_mgr.g.add((c1, RDF.type, SKOS.Concept))
        temp_mgr.g.add((p1, RDF.type, SKOS.Concept))
        temp_mgr.g.add((c1, SKOS.broader, p1))
        temp_mgr.serialize()
        
        # Load using a fresh manager
        new_mgr = VocabularyManager()
        new_mgr.load_data(self.vocab_path)
        
        # Verify that narrower relation was NOT generated during load
        self.assertNotIn((p1, SKOS.narrower, c1), new_mgr.g)
        
        # Run sync manually
        added = new_mgr.sync_reciprocal_relations(auto_serialize=False)
        self.assertEqual(added, 1)
        
        # Verify that narrower relation is now present
        self.assertIn((p1, SKOS.narrower, c1), new_mgr.g)

    def test_save_concept_updates_and_preserves_exact_matches(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_1")
        external_match = URIRef("http://kerameikos.org/id/amphora")
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c1, SKOS.exactMatch, external_match))

        # First save with Wikidata Q1 and AAT 100
        self.mgr.save_concept(
            c1, [("Amphora", "en")], [], [],
            "http://www.wikidata.org/entity/Q1",
            "http://vocab.getty.edu/aat/100",
            "", []
        )
        # Update Wikidata to Q2 and clear AAT
        self.mgr.save_concept(
            c1, [("Amphora", "en")], [], [],
            "http://www.wikidata.org/entity/Q2",
            "",
            "https://d-nb.info/gnd/4001783-7", []
        )
        matches = set(str(m) for m in self.mgr.g.objects(c1, SKOS.exactMatch))
        self.assertIn("http://kerameikos.org/id/amphora", matches)
        self.assertIn("http://www.wikidata.org/entity/Q2", matches)
        self.assertIn("https://d-nb.info/gnd/4001783-7", matches)
        self.assertNotIn("http://www.wikidata.org/entity/Q1", matches)
        self.assertNotIn("http://vocab.getty.edu/aat/100", matches)

    def test_language_less_literal_handling(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        c1 = URIRef("http://example.org/test/concept_nolang")
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c1, SKOS.prefLabel, Literal("No Lang Label")))
        self.mgr.g.add((c1, SKOS.altLabel, Literal("No Lang Alt")))
        details = self.mgr.get_concept_details(c1)
        for _, lang in details["pref_labels"] + details["alt_labels"]:
            self.assertIsInstance(lang, str)
            self.assertTrue(len(lang) > 0)

    def test_delete_concept_single_polyhierarchy(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        p1 = URIRef("http://example.org/test/p1")
        p2 = URIRef("http://example.org/test/p2")
        child = URIRef("http://example.org/test/child")
        for u in (p1, p2, child):
            self.mgr.g.add((u, RDF.type, SKOS.Concept))
        self.mgr.g.add((child, SKOS.broader, p1))
        self.mgr.g.add((child, SKOS.broader, p2))

        self.mgr.delete_concept_single(p1)
        self.assertIn((child, SKOS.broader, p2), self.mgr.g)
        self.assertNotIn((child, SKOS.topConceptOf, self.mgr.scheme_uri), self.mgr.g)

    def test_export_single_concept_strips_dangling_narrower(self):
        self.mgr.create_new_vocabulary(self.vocab_path, "http://example.org/test/", "Test Vocab")
        p1 = URIRef("http://example.org/test/p1")
        c1 = URIRef("http://example.org/test/c1")
        self.mgr.g.add((p1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c1, RDF.type, SKOS.Concept))
        self.mgr.g.add((c1, SKOS.broader, p1))
        self.mgr.g.add((p1, SKOS.narrower, c1))

        out_path = os.path.join(self.test_dir, "single_export.ttl")
        self.mgr.export_facet(p1, False, out_path)
        exported = Graph()
        exported.parse(out_path, format="turtle")
        self.assertEqual(list(exported.objects(p1, SKOS.narrower)), [])

if __name__ == "__main__":
    unittest.main()
