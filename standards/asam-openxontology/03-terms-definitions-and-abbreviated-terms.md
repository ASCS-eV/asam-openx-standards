# ASAM OpenXOntology 1.0.0 Concept — 3. Terms, definitions, and abbreviated terms

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 3. Terms, definitions, and abbreviated terms


### 3.1. Terms and definitions


**ABox**\
Type of statements in a knowledge graph. An ABox is formed by individuals and their relationships established by object properties. The individuals and object properties from a directed graph, in which the individuals are the nodes and the specific relationships are the edges. The *A* can stand for "assertion".


**ADS**\
Automated driving system.


**Application ontology**\
Type of ontology in the context of ASAM OpenX. Application ontologies contain concepts that a particular ASAM OpenX standard is allowed to modify without consulting any other standard working group. Application concepts are only used in that specific standard.


**Assertion**\
A triple where the subject and object are both individuals. In this case, the triple expresses a fact about those particular individuals.


**Axiom**\
A triple where the subject and object are both classes. In this case, the triple expresses a constraint on the definition of both classes.


**Class**\
Ontology class that represents a set of actual things in the domain that have common characteristics. These things are not just physical things that people can touch. In addition to physical objects, they include any things that exist in time and space, for example, events and activities.


**Core ontology**\
Type of ontology in the context of ASAM OpenX. The core ontology defines basic concepts, such as physical objects, states, and events. The core ontology of ASAM OpenXOntology corresponds to a top-level ontology or upper ontology. The core ontology of ASAM OpenXOntology is based on HQDM.


**Domain ontology**\
Type of ontology in the context of ASAM OpenX. The domain ontology defines central concepts of the road traffic domain, for example, lane, road, and vehicle. It contains only concepts that are shared by multiple ASAM OpenX standards using the ASAM OpenXOntology and that are not controlled by a single standard.


**Ego vehicle**\
The vehicle that is the focus of a scenario, meaning the vehicle under test.


**HQDM**\
High-Quality Data Model framework


**Individual**\
Member (or object) of an ontology class.


**Inference**\
Process of deducing new knowledge from existing knowledge and axioms. In an OWL database, inference is used for deducing further knowledge based on the existing OWL data and a formal set of inference rules.


**ODD (Operational Design Domain)**\
Source: SAE J3016 (2021) [[2](11-bibliography.md#saeJ3016)]


Operating conditions under which a given driving automation system or feature thereof is specifically designed to function, including, but not limited to, environmental, geographical, and time-of-day restrictions, and/or the requisite presence or absence of certain traffic or roadway characteristics.


**Ontology**\
Formal and machine-readable representation of knowledge in a specific domain. ASAM OpenXOntology refers to the traffic domain. Ontologies contain standardized definitions of concepts and describe how the defined concepts relate to and differ from each other. In this way, ontologies enable both humans and machines to have a shared understanding of the meaning of the concepts. Logically formalized ontologies use predicate logic to describe these relations and thus facilitate logical reasoning in order to infer additional knowledge about the data that is exchanged. In the context of this specification, the term ontology refers to logically formalized ontologies, particularly ontologies that are based on a description logic.


**Property**\
Expresses the type of relationship between members of ontology classes.


**Reasoning**\
Inference of logical consequences from a set of asserted facts or axioms.


**Reasoner**\
An application that is able to perform reasoning.


**Relationship/Relation**\
A typed, directed connection between two classes or two individuals of an ontology that expresses that these classes or individuals have a semantic link. The combination of subject-relationship-object is called triple.


**SWRL**\
Semantic Web Rule Language, a proposed language for the Semantic Web that combines OWL with a subset of the Rule Markup Language (RuleML).


**TBox**\
Type of statements in a knowledge graph. A TBox is formed by classes that are related by object properties. The classes and properties form a directed graph, in which the classes are the nodes and the specific relationships are the edges. The *T* can stand for "terminological".


Temporal part: During its lifetime, a whole-life physical object, such as a car, takes part in different activities. For each participation in an activity, ASAM OpenXOntology uses a member of the class `State` to model a temporal part that represents the thing during the activity or event.


**Triple**\
Describes the concrete relationships between two classes or individuals. It is the combination of a subject, an object, and a relationship between them that expresses a statement in the form subject-predicate-object.


Generic example: *Car-driveOn-Road*.


Triples may be formed with classes or individuals.


- If the subject and object of a triple are both classes, the triple expresses a constraint on the definition of both classes. Such a constraint is called an axiom.
- If the subject and object are both individuals, the triple expresses a fact about those particular individuals. Such an expression is called an assertion.
