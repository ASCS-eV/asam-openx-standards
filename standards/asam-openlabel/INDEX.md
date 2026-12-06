# ASAM OpenLABEL® v1.0.0 — Chapter Index

> **Version**: v1.0.0 (2021-11-12)
> **License**: Unrestricted distribution (ASAM e.V.)
> **Files**: 13 chapters, converted from the specification HTML by
> `scripts/import_openlabel_release.py`. See [DELIVERABLES.md](DELIVERABLES.md)

## Chapters

| # | File | Title |
|---|------|-------|
| 1 | [00-preamble.md](00-preamble.md) | Preamble |
| 2 | [01-foreword.md](01-foreword.md) | 1. Foreword |
| 3 | [02-introduction.md](02-introduction.md) | 2. Introduction |
| 4 | [03-scope.md](03-scope.md) | 3. Scope |
| 5 | [04-normative-references.md](04-normative-references.md) | 4. Normative references |
| 6 | [05-terms-and-definitions.md](05-terms-and-definitions.md) | 5. Terms and definitions |
| 7 | [06-conceptual-overview.md](06-conceptual-overview.md) | 6. Conceptual overview |
| 8 | [07-multi-sensor-data-labeling.md](07-multi-sensor-data-labeling.md) | 7. Multi-sensor data labeling |
| 9 | [08-scenario-tagging.md](08-scenario-tagging.md) | 8. Scenario tagging |
| 10 | [09-references.md](09-references.md) | 9. References |
| 11 | [10-list-of-figures.md](10-list-of-figures.md) | 10. List of figures |
| 12 | [11-list-of-tables.md](11-list-of-tables.md) | 11. List of tables |
| 13 | [12-bibliography.md](12-bibliography.md) | Bibliography |

## Release files

| Path | Description |
|------|-------------|
| [`ontologies/openlabel_ontology_scenario_tags.ttl`](ontologies/openlabel_ontology_scenario_tags.ttl) | Scenario tagging ontology (RDF Turtle, 243 classes, 33 properties) |
| [`schema/openlabel_json_schema.json`](schema/openlabel_json_schema.json) | Annotation schema (JSON Schema draft-07, 46 definitions) |
| [`examples/`](examples/) | 10 annotation examples (bbox, cuboid, poly2d, point cloud) |
| [`figures/`](figures/) | The 120 figures of the specification, numbered as in the text |
| [`specification/ASAM_OpenLABEL_BS_V1-0-0.html`](specification/ASAM_OpenLABEL_BS_V1-0-0.html) | The specification as ASAM published it, stored in Git LFS |
| [`release_presentation/`](release_presentation/) | Release slides (PDF), ASAM's public copy |
| [`README.txt`](README.txt) | ASAM's list of the deliverables |
| [`SHA256SUMS`](SHA256SUMS) | The SHA-256 hash of each of the 15 release files |
| [`DELIVERABLES.md`](DELIVERABLES.md) | Provenance, update procedure and errata |

## Key Sections for ENVITED-X Ontology Work

| Task | Chapter | What You'll Find |
|------|---------|------------------|
| Understand tagging model | `08-scenario-tagging.md` | Tagging semantics, ontology structure, use cases |
| Tag value rules | `08-scenario-tagging.md` §8.2 | Subsets, extensions, multiple values, inference |
| JSON schema structure | `07-multi-sensor-data-labeling.md` | Full annotation schema details |
| Ontology format | `08-scenario-tagging.md` §8.6 | How ontologies are referenced |
| Terms/definitions | `05-terms-and-definitions.md` | Normative definitions |
| JSON schema reference | `09-references.md` | Every schema class with its properties |
| Tag classes | `ontologies/openlabel_ontology_scenario_tags.ttl` | 243 tag classes and 33 properties. All but one class and four properties have a label and a comment |
