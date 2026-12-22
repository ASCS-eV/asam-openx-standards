# ASAM OpenXOntology 1.0.0 Concept — Chapter Index

> **Version**: 1.0.0 Concept (2022-01-24)
> **Status**: Concept
> **License**: Unrestricted distribution (ASAM e.V.)
> **Files**: 16 chapters, converted from the user guide HTML by
> `scripts/import_openxontology_release.py`. See [DELIVERABLES.md](DELIVERABLES.md)

## Chapters

| # | File | Title |
|---|------|-------|
| 1 | [00-preamble.md](00-preamble.md) | Preamble |
| 2 | [01-foreword.md](01-foreword.md) | 1. Foreword |
| 3 | [02-introduction.md](02-introduction.md) | 2. Introduction |
| 4 | [03-terms-definitions-and-abbreviated-terms.md](03-terms-definitions-and-abbreviated-terms.md) | 3. Terms, definitions, and abbreviated terms |
| 5 | [04-normative-references.md](04-normative-references.md) | 4. Normative references |
| 6 | [05-relation-to-asam-openx.md](05-relation-to-asam-openx.md) | 5. Relation to ASAM OpenX |
| 7 | [06-introduction-to-ontologies.md](06-introduction-to-ontologies.md) | 6. Introduction to ontologies |
| 8 | [07-architecture-of-asam-openxontology.md](07-architecture-of-asam-openxontology.md) | 7. Architecture of ASAM OpenXOntology |
| 9 | [08-the-core-ontology.md](08-the-core-ontology.md) | 8. The core ontology |
| 10 | [09-the-domain-ontology.md](09-the-domain-ontology.md) | 9. The domain ontology |
| 11 | [10-using-asam-openxontology.md](10-using-asam-openxontology.md) | 10. Using ASAM OpenXOntology |
| 12 | [11-bibliography.md](11-bibliography.md) | Bibliography |
| 13 | [12-appendix-a-asam-openxontology-model-reference.md](12-appendix-a-asam-openxontology-model-reference.md) | Appendix A: ASAM OpenXOntology: Model Reference |
| 14 | [13-appendix-b-evaluation-of-ontology-languages-and-rule-languages-for-asam-openxontology.md](13-appendix-b-evaluation-of-ontology-languages-and-rule-languages-for-asam-openxontology.md) | Appendix B: Evaluation of ontology languages and rule languages for ASAM OpenXOntology |
| 15 | [14-appendix-c-list-of-figures.md](14-appendix-c-list-of-figures.md) | Appendix C: List of figures |
| 16 | [15-appendix-d-list-of-tables.md](15-appendix-d-list-of-tables.md) | Appendix D: List of tables |

## Release files

| Path | Description |
|------|-------------|
| [`ontology/OpenXOntology.ttl`](ontology/OpenXOntology.ttl) | The ontology (OWL 2, Turtle): 346 classes, 96 object properties, 2 datatype properties, 17 SWRL rules |
| [`documentation/html/`](documentation/html/) | The user guide and the model reference as ASAM published them, stored in Git LFS |
| [`documentation/pdf/`](documentation/pdf/) | The same two documents as PDF, stored in Git LFS |
| [`figures/`](figures/) | The 376 images of the user guide. `figure-NNN` is Figure NNN, `image-NNN` an image without a title |
| [`SHA256SUMS`](SHA256SUMS) | The SHA-256 hash of each of the 5 release files |
| [`DELIVERABLES.md`](DELIVERABLES.md) | Provenance, update procedure and errata |

## Key Sections for ENVITED-X Ontology Work

| Task | Chapter | What You'll Find |
|------|---------|------------------|
| Terms/definitions | `03-terms-definitions-and-abbreviated-terms.md` | Definitions of ABox, TBox, core, domain and application ontology |
| Relation to the other OpenX standards | `05-relation-to-asam-openx.md` | How the ontology relates to OpenDRIVE, OpenLABEL, OpenSCENARIO, OSI and OpenODD |
| Ontology layers | `07-architecture-of-asam-openxontology.md` §7.1 | Core, domain and application levels |
| SWRL rules, quantities | `07-architecture-of-asam-openxontology.md` §7.3–7.4 | Rule format and how quantities and units are modeled |
| Core classes | `08-the-core-ontology.md` | The HQDM-based core: spatio-temporal extents, states, events, activities |
| Domain classes | `09-the-domain-ontology.md` | How the domain classes were harmonized, and an overview of them |
| Adding a concept | `10-using-asam-openxontology.md` §10.1 | Workflow for placing a new concept at core, domain or application level |
| MWP data journey | `10-using-asam-openxontology.md` §10.2 | The minimum working product: OpenLABEL → reasoning → OpenSCENARIO/OpenDRIVE → simulation → OSI check against an ODD |
| Class and property reference | `12-appendix-a-asam-openxontology-model-reference.md` | The core and domain classes and properties with their definitions, restrictions and diagrams |
| Class hierarchy | `ontology/OpenXOntology.ttl` | `rdfs:subClassOf` axioms, OWL restrictions and SWRL rules |
