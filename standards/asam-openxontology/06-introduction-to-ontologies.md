# ASAM OpenXOntology 1.0.0 Concept — 6. Introduction to ontologies

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 6. Introduction to ontologies


### <a id="top-8f14228-de01-4883-9804-e1da0fb8b40e"></a>6.1. What is an ontology


> **NOTE**: The class and property names in this chapter are examples and used for illustration purposes. They do not necessarily represent the naming of classes and properties in ASAM OpenXOntology.


Ontologies are used to represent knowledge in a way that computers can understand. Like a terminology, as defined in ISO 704 [[11](11-bibliography.md#iso704)], an ontology contains standardized definitions of concepts that are used in a particular domain of knowledge, such as road traffic. These standardized definitions are used when data is exchanged by human parties and computer programs working independently. In this way, ontologies and terminologies enable both humans and machines to have a shared understanding of the meaning of the concepts.


Unlike terminologies and taxonomies, ontologies also describe how the defined concepts relate to and differ from each other.


Logically formalized ontologies use predicate logic to describe these relations. In this way, ontologies enable humans and machines to use logical reasoning in order to infer additional knowledge about the data that is exchanged. In the context of this specification, the term *ontology* refers to logically formalized ontologies, particularly ontologies that are based on a description logic.


**Classes, properties, and triples**


An ontology defines concepts as *classes*. A class represents a set of actual things in the domain that have common characteristics. These things are not just physical things that people can touch. They include any things that exist in time and space, such as:


- Activities and maneuvers, such as walking and overtaking another vehicle.
- Events and decisions, such as the instance that a collision occurs and the decision of a driver to turn left.
- Places, such as junctions, lanes, and connections between road segments.
- Physical objects, such as humans and motor vehicles.


The members of classes are called *individuals*. Individuals may be members of a single class or several different classes.


In addition to the classes, ontologies define *properties*, which express the types of relationships between members of classes. The concrete relationship or predicate between two particular members is a member of a property set, in the same way that individuals are members of classes.

<a id="fig-edf99bcd-217c-4eff-a9bf-34d73c85d3f7"></a>![spo](figures/figure-002.png)

*Figure 2. A directed relationship from subject to object*


Relationships are directed, meaning they point from a subject to an object. The combination of a subject individual, an object individual, and a relationship between them results in a *triple* that expresses an assertion in the form subject-predicate-object, as shown in [Figure 2](#fig-edf99bcd-217c-4eff-a9bf-34d73c85d3f7).


Example:


- A member of the property `hasPart` (predicate) connects a member of the class `RoadVehicles` (subject) to a member of the class `Wheels` (object).
- This relationship can be described by the natural language assertion "This road vehicle has parts that are wheels."


Triples are the method used in ontologies for encoding information. Each triple consists of three parts:


- Predicate: a typed, directed binary relation describing some specific relationship between two things in the domain.
- Subject: the thing in the domain that **has** the relationship. Example: The thing that "has" a `hasPart` relationship.
- Object: the thing in the domain that **is had by** the relationship. Example: The thing that "is had by" a `hasPart` relationship.


Triples may be formed with classes or individuals. If the subject and object of a triple are both classes, the triple expresses a constraint on the definition of both classes. Such a constraint is called an *axiom*. If the subject and object are both individuals, the triple expresses a fact about those particular individuals. Such an expression is called an *assertion*. In general, it is not possible to create a triple to relate a class and an individual.


**Inference and logical constructs**


Like classes, properties are first-class constructs, meaning that a particular relationship exists independently of the actual things that it relates. Because of the "open-world assumption" in ontologies, this means that a computer can infer the class membership of the two things that are related by a particular relationship.


Example: The `hasPart` property is defined such that the subject is a member of the class `PhysicalObject`. If an individual "X" has a `hasPart` relationship with another individual "Y", the computer program can infer that "X" must be a member of the class `PhysicalObject`.


> **NOTE**: If such an inference leads to a contradiction, an ontology reasoner can identify this as a semantic error. For example, if another inference has the result that "X" must be a member of the class `Activity`, and the classes `PhysicalObject` and `Activity` are defined as disjoint, then a semantic error is concluded. However, the reasoner cannot decide automatically which of the class memberships is actually correct.


The characteristics of an ontology class are expressed using properties together with a set of logical constructs, such as cardinality and value restrictions, that are provided by the ontology modeling language. ASAM OpenXOntology uses OWL as modeling language. These logical constructs restrict the way that properties may be used with members of the defined class.


For example, the ontology may define that a member of the class `Bicycles`, which is a subclass of the class `RoadVehicles`, shall be related by the property `hasPart` to exactly two members of the class `Wheels`.


**Related topics**


- [Ontology language used for OpenXOntology](13-appendix-b-evaluation-of-ontology-languages-and-rule-languages-for-asam-openxontology.md#top-f1ee660d-a24a-4345-95c9-12bb3386ead4)


**TBox and ABox**


The classes and properties of an ontology form a directed graph, with the classes as nodes and the properties as edges. The graph made up of classes and properties is called a *TBox*, where the T can stand for "terminological". Semantic applications can transverse the graph and additionally evaluate the logical characteristics defined for the classes and properties in the ontology. In this way, the applications can identify conflicts and logical incoherencies. For example, if `RoadVehicles` was defined to have as parts exactly four `Wheels`, an ontology reasoner will identify that defining `Bicycles` as a subclass of `RoadVehicles` that have as parts exactly two `Wheels` is a contradiction.


Another graph is formed when particular individuals are connected with directed relationships to other individuals. The individuals are members of classes and the relationships are members of properties. In this graph, the individuals are the nodes and the specific relationships are the edges. These graphs are called *ABoxes*, where the A can stand for "assertion". By applying logical reasoning to an ABox, semantic applications can usually infer the existence of additional relationships and even other individual things from the asserted information.

<a id="fig-d9c6ed6c-635c-4360-a65b-aba8a81427f7"></a>![Abox tbox](figures/figure-003.png)

*Figure 3. TBox and a possible ABox*


To summarize: Triples in the TBox connect classes, whereas triples in the ABox connect individuals, as shown in [Figure 3](#fig-d9c6ed6c-635c-4360-a65b-aba8a81427f7).


**Deriving facts from the web of knowledge**


An ontology can be viewed as specifying the conceptualization of a particular knowledge domain as a logically formalized graph or web of knowledge.


This web of knowledge enables computer programs to reason about assertions that are made according to an ontology, for example, to derive new facts about things that are not explicitly expressed in the assertions. In addition, an ontology reasoner can be used to check a particular expression for logical incoherencies, which may indicate a misunderstanding or simply a semantic error.


**Rule-based languages for ontologies**


Many characteristics that one might want to declare between things are too complex to be readily expressed using logical constructors only. For example, it would be difficult to create a purely logical expression of the definition of "Overtaking" as an "Activity" in which the subject vehicle starts in the same lane behind the object vehicle and ends up in the same lane in front. The combination of logical reasoning and rule-based reasoning enables a computer program to make complex inferences from a particular expression, thereby realizing a high level of computer understanding. For this reason, an ontology modeling language, such as OWL, is often used together with a rule-based language, such as SWRL (Semantic Web Rule Language).


**Related topics**


- [SWRL rules](07-architecture-of-asam-openxontology.md#top-24fb7ea6-f891-4308-9da9-debb5637a185)


### <a id="top-24b59ba7-a149-41b5-869b-b0bd0176524d"></a>6.2. What are the benefits of an ontology?


The ASAM OpenXOntology project started to address a need identified for common definitions to be used by the ASAM OpenX standards. There are several reasons why an ontology is beneficial to reach this goal.


**Common definition of concepts**


In a domain such as road traffic, concept definitions are often unclear or they require some special knowledge to interpret. The result is that different people working in the same domain but having different areas of expertise may not understand each other’s definitions of a concept. Typical problems are:


- Polysemy, where one term is used to refer to several different concepts
- Homonymy, where several terms are used to refer to the same concept


In the development of technical standards, it is particularly important to address these issues.


A formal theory, which is grounded in some form of logic, makes it possible to create concept definitions in a formalized way. Ontologies provide a base theory for making definitions of concepts used in a particular knowledge domain. This guarantees that all participants, including humans and machines, using the concept definitions will have the same understanding of the concepts. The logical constructs that an ontology facilitates can be used to constrain relationships between concepts. Examples for constraints are:


- The logical construct `some-values-from` can be used to define that `ElectricVehicles` must have at least one value from `ElectricEngines` for the `hasPart` relationship.
- The logical construct `cardinality = 2` may be used to define that `Bicycles` must have exactly two values from `Wheels` for the `hasPart` relationship.


**Extensibility**


For the formal definition of ontologies, semantic web standards and formats are available, for example, Resource Description Framework Schema (RDFS) and Web Ontology Language (OWL). By adhering to the mechanisms of these standards, different participants of a domain may extend the ontology, for example by introducing a new concept definition, and be assured that other participants will interpret the extension correctly. In the context of ASAM, users of the ASAM OpenSCENARIO 1.1.1 standard who write an expression for `Overtaking` in a particular road traffic scenario can be sure that ASAM OpenDRIVE or ASAM OpenLABEL users understand the intended meaning of the expression.


Both RDFS and OWL are based on XML. For this reason, an ontology can be easily split into multiple files hosted by different web servers.


**Rules and reasoning**


An ontology that is based on some form of logic or that utilizes some kind of theory for expressing rules (Horn clauses) enables a computer program that implements an ontology reasoner to infer relationships between ontology classes and individuals that are not explicitly stated. Inference can be used to assess the coverage or to extract common patterns shared by different concepts, and even to find semantic errors in the ontology.


Reasoning is especially useful when applied automatically. Applications that are able to read and understand the underlying theory of the ontology can reason about knowledge expressed in some assertion (ABox), make inferences, and assert new knowledge. Furthermore, machine learning can be used to train applications to find new knowledge in an ontology from induction.


**Related topics**


- [An example of reasoning and inference in phase 2 of the data journey](10-using-asam-openxontology.md#top-187f7be8-9efa-464a-a68b-df563002fd1f).


**Determining semantic proximity and similarities**


Ontologies make it possible to assess the semantic proximity of different concepts in a domain that are defined by different participants. Finding these proximities enables richer classification of concepts. For example, a participant can identify that a particular concept is in fact a subclass of another concept even if that is not explicitly stated. A richer classification makes the ontology more useful.


Furthermore, ontologies can be used to evaluate the semantic similarity of different assertions (ABoxes comprised of multiple individuals and relationships) made in the domain. In this way, ontologies enable humans and machines to understand that two assertions mean the same thing even if they do not say the same thing. For example, an ontology reasoner could discover similarities between different assertions about road traffic situations or scenarios by finding similarities particularly in the relationships between types of things that are otherwise hidden.


The following are some typical use cases that utilize calculation of semantic similarity:


- Semantic searching and matching to find records in a database that semantically are most similar. Example: Find scenario descriptions in a scenario repository that are similar to the scenario that is currently edited.
- Find clusters by semantic similarity. Example: Identify groups of scenarios that have similar chains of events and relationships between traffic participants.
- Classify large numbers of scenarios according to patterns of relationships between concepts that define different operational design domains.
