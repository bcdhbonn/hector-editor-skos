HIERARCHY = {
    # Level 1
    "siedlung_architektur": {"label": "Siedlung und Architektur", "parent": "befundansprachen"},
    "befestigung_militaer": {"label": "Befestigung und Militär", "parent": "befundansprachen"},
    "wirtschaft_industrie": {"label": "Wirtschaft, Produktion und Industrie", "parent": "befundansprachen"},
    "infrastruktur_transport": {"label": "Infrastruktur und Transport", "parent": "befundansprachen"},
    "bestattung_kult": {"label": "Bestattung und Kult", "parent": "befundansprachen"},
    "erdbau_landschaft": {"label": "Erdbauwerke, Gruben und Landschaft", "parent": "befundansprachen"},
    "bauteile": {"label": "Bau- und Konstruktionsteile", "parent": "befundansprachen"},
    
    # Level 2 - Siedlung & Architektur
    "siedlungsform": {"label": "Siedlungsform", "parent": "siedlung_architektur"},
    "gebaeude": {"label": "Gebäude", "parent": "siedlung_architektur"},
    "oeffentlicher_bau": {"label": "Öffentlicher Bau", "parent": "siedlung_architektur"},
    
    # Level 3 - Gebäude
    "wohngebaeude": {"label": "Wohngebäude", "parent": "gebaeude"},
    "wirtschaftsgebaeude": {"label": "Wirtschaftsgebäude", "parent": "gebaeude"},

    # Level 2 - Befestigung & Militär
    "militaerlager": {"label": "Militärlager", "parent": "befestigung_militaer"},
    "burganlage": {"label": "Burganlage", "parent": "befestigung_militaer"},
    "befestigungselement": {"label": "Befestigungselement", "parent": "befestigung_militaer"},

    # Level 2 - Wirtschaft & Industrie
    "bergbau": {"label": "Bergbau und Rohstoffgewinnung", "parent": "wirtschaft_industrie"},
    "handwerk": {"label": "Handwerk und Industrie", "parent": "wirtschaft_industrie"},
    "produktionsanlage": {"label": "Produktionsanlagen und Öfen", "parent": "wirtschaft_industrie"},

    # Level 2 - Infrastruktur & Transport
    "wasserversorgung": {"label": "Wasserversorgung und -entsorgung", "parent": "infrastruktur_transport"},
    "verkehr": {"label": "Verkehr und Wege", "parent": "infrastruktur_transport"},

    # Level 2 - Bestattung & Kult
    "grabanlage": {"label": "Grabanlage und Bestattung", "parent": "bestattung_kult"},
    "sakralbau": {"label": "Sakralbau und Kultstätte", "parent": "bestattung_kult"},

    # Level 2 - Erdbau & Landschaft
    "grube": {"label": "Gruben und Vertiefungen", "parent": "erdbau_landschaft"},
    "erdbauwerk": {"label": "Erdbauwerk", "parent": "erdbau_landschaft"},
    "landschaftsmerkmal": {"label": "Natürliches Landschaftsmerkmal", "parent": "erdbau_landschaft"},

    # Level 2 - Bauteile
    "architekturelement": {"label": "Architekturelement", "parent": "bauteile"},
    "ofenbauteil": {"label": "Ofenbauteil", "parent": "bauteile"}
}

RULES = [
    # Siedlungsform
    ('exact', 'dorf', 'siedlungsform'),
    ('exact', 'weiler', 'siedlungsform'),
    ('exact', 'stadt', 'siedlungsform'),
    ('exact', 'colonia (siedlung)', 'siedlungsform'),
    ('exact', 'canabae legionis', 'siedlungsform'),
    ('suffix', 'siedlung', 'siedlungsform'),
    
    # Öffentlicher Bau
    ('exact', 'amphitheater', 'oeffentlicher_bau'),
    ('exact', 'badehaus', 'oeffentlicher_bau'),
    ('exact', 'bad (bauwerk)', 'oeffentlicher_bau'),
    ('suffix', 'thermen', 'oeffentlicher_bau'),
    ('exact', 'forum (offener raum)', 'oeffentlicher_bau'),
    
    # Gebäude (Wohn)
    ('exact', 'atriumhaus', 'wohngebaeude'),
    ('exact', 'grubenhaus', 'wohngebaeude'),
    ('exact', 'hallenhaus', 'wohngebaeude'),
    
    # Gebäude (Wirtschaft)
    ('exact', 'backhaus', 'wirtschaftsgebaeude'),
    ('exact', 'baracke', 'wirtschaftsgebaeude'),
    ('exact', 'brauerei', 'wirtschaftsgebaeude'),
    ('exact', 'gasthof', 'wirtschaftsgebaeude'),
    ('exact', 'gaststätte', 'wirtschaftsgebaeude'),
    ('exact', 'gästehaus', 'wirtschaftsgebaeude'),

    # Militärlager
    ('exact', 'alenkastell', 'militaerlager'),
    ('exact', 'kastell', 'militaerlager'),
    ('exact', 'burgus', 'militaerlager'),
    ('exact', 'auxiliarlager', 'militaerlager'),
    ('suffix', 'lager', 'militaerlager'),

    # Burganlage
    ('exact', 'bergfried', 'burganlage'),
    ('exact', 'donjon', 'burganlage'),
    ('exact', 'festes haus', 'burganlage'),
    ('suffix', 'burg', 'burganlage'),

    # Befestigungselement
    ('exact', 'bastion', 'befestigungselement'),
    ('exact', 'barbakane', 'befestigungselement'),
    ('exact', 'berme', 'befestigungselement'),
    ('exact', 'eskarpe', 'befestigungselement'),
    ('exact', 'contrescarpe', 'befestigungselement'),
    ('exact', 'glacis', 'befestigungselement'),
    ('suffix', 'befestigung', 'befestigungselement'),

    # Bergbau
    ('exact', 'abbaukammer', 'bergbau'),
    ('exact', 'abraumhalde', 'bergbau'),
    ('contains', 'bergbau', 'bergbau'),
    ('contains', 'bergwerk', 'bergbau'),

    # Handwerk / Industrie
    ('suffix', 'hütte', 'handwerk'),
    ('suffix', 'hütte (wirtschaft)', 'handwerk'),
    ('suffix', 'werkstatt', 'handwerk'),
    ('suffix', 'gerberei', 'handwerk'),
    ('suffix', 'färberei (wirtschaft)', 'handwerk'),
    ('suffix', 'fabrik', 'handwerk'),
    ('contains', 'fabrik (baukomplex)', 'handwerk'),

    # Produktionsanlage
    ('exact', 'darre', 'produktionsanlage'),
    ('exact', 'getreidedarre', 'produktionsanlage'),
    ('suffix', 'ofen', 'produktionsanlage'),

    # Wasserversorgung
    ('exact', 'absetzbecken', 'wasserversorgung'),
    ('exact', 'becken (bauwerk)', 'wasserversorgung'),
    ('exact', 'zisterne', 'wasserversorgung'),
    ('contains', 'aquädukt', 'wasserversorgung'),
    ('contains', 'brunnen', 'wasserversorgung'),
    
    # Verkehr
    ('exact', 'anlegestelle', 'verkehr'),
    ('exact', 'furt', 'verkehr'),
    ('suffix', 'brücke', 'verkehr'),
    ('suffix', 'brücke (bauwerk)', 'verkehr'),
    ('suffix', 'weg', 'verkehr'),
    ('suffix', 'straße', 'verkehr'),
    ('contains', 'hafen', 'verkehr'),

    # Grabanlage
    ('exact', 'aschenkiste', 'grabanlage'),
    ('exact', 'bustum', 'grabanlage'),
    ('exact', 'baumsarg', 'grabanlage'),
    ('exact', 'gruft', 'grabanlage'),
    ('exact', 'nekropole', 'grabanlage'),
    ('suffix', 'grab', 'grabanlage'),
    ('contains', 'grab', 'grabanlage'),

    # Sakralbau
    ('exact', 'basilika (kirche)', 'sakralbau'),
    ('exact', 'dom', 'sakralbau'),
    ('exact', 'baptisterium', 'sakralbau'),
    ('exact', 'tempel', 'sakralbau'),
    ('exact', 'cella memoria', 'sakralbau'),
    ('suffix', 'kirche', 'sakralbau'),
    ('suffix', 'kloster', 'sakralbau'),
    ('contains', 'heiligtum', 'sakralbau'),

    # Erdbauwerk
    ('exact', 'deich', 'erdbauwerk'),
    ('exact', 'faschine', 'erdbauwerk'),
    ('suffix', 'aufschüttung', 'erdbauwerk'),
    ('suffix', 'aufschüttung (bauwerk)', 'erdbauwerk'),
    ('contains', 'erdwerk', 'erdbauwerk'),

    # Gruben
    ('suffix', 'grube', 'grube'),
    ('suffix', 'schacht', 'grube'), 
    ('suffix', 'graben', 'grube'),

    # Landschaftsmerkmal
    ('exact', 'bioturbation', 'landschaftsmerkmal'),
    ('exact', 'findling (geologie)', 'landschaftsmerkmal'),
    ('exact', 'abri', 'landschaftsmerkmal'),
    ('exact', 'flusskies', 'landschaftsmerkmal'),
    ('suffix', 'sediment', 'landschaftsmerkmal'),

    # Bauteile (Ofen)
    ('exact', 'brennraum (ofen)', 'ofenbauteil'),
    ('exact', 'brennraumboden', 'ofenbauteil'),
    ('exact', 'feuerungskanal', 'ofenbauteil'),
    ('exact', 'feuerungsraum', 'ofenbauteil'),
    ('exact', 'feuerungstür', 'ofenbauteil'),
    ('exact', 'aschengrube (ofen)', 'ofenbauteil'),
    ('exact', 'abzugsloch (ofen)', 'ofenbauteil'),
    ('exact', 'ärmchen (ofen)', 'ofenbauteil'),

    # Bauteile (Architektur)
    ('exact', 'fundament', 'architekturelement'),
    ('exact', 'balken (bauteil)', 'architekturelement'),
    ('exact', 'gewölbe (bauteil)', 'architekturelement'),
    ('exact', 'ausfachung', 'architekturelement'),
    ('exact', 'fußboden', 'architekturelement'),
    ('exact', 'grundriss', 'architekturelement'),
    ('suffix', 'mauer', 'architekturelement'),

    # General Fallbacks
    ('suffix', 'gebäude', 'gebaeude'),
    ('suffix', 'haus', 'gebaeude'),
]
