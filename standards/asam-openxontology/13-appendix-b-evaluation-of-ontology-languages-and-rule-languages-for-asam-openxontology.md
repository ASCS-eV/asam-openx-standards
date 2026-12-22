# ASAM OpenXOntology 1.0.0 Concept — Appendix B: Evaluation of ontology languages and rule languages for ASAM OpenXOntology

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## <a id="top-f1ee660d-a24a-4345-95c9-12bb3386ead4"></a>Appendix B: Evaluation of ontology languages and rule languages for ASAM OpenXOntology


Different modeling and rule languages are available for ontologies. This topic gives a short summary of the considerations behind the decisions for OWL and SWRL that ASAM OpenXOntology uses.


### B.1. Requirements of ASAM OpenXOntology


ASAM OpenXOntology has the goal to ensure semantic interoperability between OpenX standards. This interoperability must address the various differences in data models, information sources, and world views present within the OpenX standards. Also, the modeling principles must match the underlying nature of the things involved, for example, in the road traffic domain.


In order to realize such an ontology, the ontology modeling language must be capable of:


- Forming a conceptual representation of the knowledge domain, in this case the traffic domain.
- Formalizing the knowledge domain by means of logic.
- Generating structured data that is machine-interpretable.
- Representing both qualitative and quantitative data.
- Representing hierarchies of classes.


### B.2. Evaluation of ontology languages


There are several ontology languages that are in wide use within the context of the Semantic Web and Linked Open Data.


Ontology languages can be classified in two ways:


- By structure
- By syntax


**Structure**


The structure of ontology languages can be categorized as follows:


*<a id="tab-9dd8f9c8-75f9-4644-963e-s3d5dcd93cdb"></a>Table 7. Overview of ontology-based languages*

| Frame-based structure | Based on description logic | Based on first-order logic |
| --- | --- | --- |
| F-Logic (Frame Logic) | Web Ontology Language (OWL) | Common Logic (CL) |
| KM programming language | RDF Schema (RDFS) | CycL |
| Simple Knowledge Organization System (SKOS) | OntoUML and UFO | Knowledge Interchange Format (KIF) |


**Syntax**


In terms of syntax, ontology languages can be divided into languages having some form of specialized syntax, usually predating the widespread use of XML and other markup languages, and languages expressed as markup languages, usually XML or UML.


*<a id="tab-9dd8f9c8-75f9-4644-963e-s3ppdcd93cdb"></a>Table 8. Overview of the syntax of ontology languages*

| Traditional syntax ontology languages | Markup ontology languages |
| --- | --- |
| Common Logic (CL) | Web Ontology Language (OWL) |
| CycL | Resource Description Framework (RDF) |
| F-Logic (Frame Logic) | RDF Schema (RDFS) |
| Knowledge Interchange Format (KIF) | Simple Knowledge Organization System (SKOS) |
| KM programming language | OntoUML and UFO |


Regarding ASAM OpenXOntology, a markup ontology language is a good choice for knowledge representation because it provides:


- Both human-readable and machine-readable annotations of the relationships, classes, and individuals.
- A clear representation of the data models and data structures.
- A clear ordering method for the syntax.
- A possibility to easily check the validity of the model by means of rules and reasoning.
- A selection from many existing standards and schemas to facilitate the structure.


The following ontology languages have been compared:


- Resource Description Framework (RDF) [[25](11-bibliography.md#w3crdf)]
- RDF Schema (RDFS) [[26](11-bibliography.md#w3crdf2)]
- Web Ontology Language (OWL) [[19](11-bibliography.md#w3crdf3)]
- Simple Knowledge Organization System (SKOS) [[27](11-bibliography.md#skos)]
- OntoUML [[28](11-bibliography.md#ontouml)] and UFO [[29](11-bibliography.md#ufo)]


**Resource Description Framework (RDF)**


The W3C Recommendation RDF is a standard model for data interchange on the Web. RDF makes statements with the help of triples, that is, in the form *subject–predicate–object*. RDF triples state that a relationship, indicated by the predicate, holds between the things denoted by subject and object of the triple. When talking about RDF concepts, the term *property* is used synonymous to the term *predicate*.


For the expression of RDF, different serialization formats may be used. The most common are RDF/XML and Turtle.


**RDF Schema (RDFS)**


The W3C Recommendation RDFS is a semantic extension of the basic RDF vocabulary. RDFS enables the assignment of resources to classes. Classes can have subclasses, so that the things described can be organized hierarchically. A relationship can then be drawn between classes of things or individuals. RDFS also provides a mechanism for limiting the scope of a relationship. RDFS thus enables simple deduction and reasoning mechanisms.


**Simple Knowledge Organization System (SKOS)**


SKOS is another W3C Recommendation and ontology language based on RDF and RDFS. It provides a standard way to represent knowledge organization systems using RDF.


SKOS is intended to create a simple ontology language, which can fulfill simple semantic queries. This is suitable for simple classifications, but it cannot handle the complex logical relationships required in OpenXOntology.


**Web Ontology Language (OWL)**


OWL is a semantic markup language for publishing and sharing ontologies on the Web. OWL builds on RDF and RDFS and is part of the W3C recommendations related to the Semantic Web.


OWL goes beyond the basic semantics that can be expressed with RDF Schema. The data described by an ontology in the OWL family is interpreted as a set of individuals and a set of property assertions that relate these individuals to each other. An ontology consists of a set of axioms which place constraints on sets of individuals, meaning classes, and the types of relationships permitted between them. These axioms provide semantics by allowing computers to infer additional information based on the data explicitly provided.


**OntoUML and Unified Foundational Ontology (UFO)**


OntoUML and UFO were created independent of all the other languages described here as language for ontology-driven conceptual modeling. OntoUML is built as an UML extension and is based on UFO. Because UML is applied in many industries, OntoUML is popular in industrial usage.


### B.3. Decision to use OWL for OpenXOntology


In ASAM OpenXOntology, knowledge expressions, such as descriptions of traffic scenarios, involve complex temporal dynamics that benefit from a basis in formalized logic. Some of the languages that were reviewed support some form of formalized logic. OWL is the most widely used language of those, in addition to being well-developed and well-documented. OWL is supported by a variety of tools.


ASAM OpenXOntology contains an interoperable domain ontology, which needs to be built on an interoperable, industry-accepted format. This is enabled by OWL, which also allows for easy conversion to other ontological formats.


### B.4. Evaluation of rule languages


In OpenXOntology, many important logical assertions, for example, regarding concept definition and inference of the consequences of antecedent conditions, cannot be easily expressed solely with logic. In many of these cases, a rule language can provide the expressiveness required to make these assertions.


The following rule languages have been evaluated:


- RIF [[30](11-bibliography.md#rif)]
- RuleML [[31](11-bibliography.md#ruleml)]
- R2ML [[32](11-bibliography.md#r2rml)]
- SWRL [[20](11-bibliography.md#swrl)]


**Rule interchange format (RIF)**


RIF is part of the Semantic Web stack, along with, for example, SPARQL, RDF, and OWL. RIF facilitates the exchange and sharing of rules. RIF has three dialects: the Core dialect, the Basic Logic Dialect that is equivalent to a Horn rule language, and a Product Rule Dialect (PRD).


**Rule markup language (RuleML)**


RuleML is a markup language for forward and backward rules for deduction, rewriting, and further inferential-transformational tasks. RuleML is defined by the Rule Markup Initiative that has the goal to develop a canonical web language for rules in XML markup and transformations to and from other rule standards. RIF and SWRL belong to the standards related to RuleML.


**REWERSE rule markup language (R2ML)**


The XML-based rule language R2ML is developed by the REWERSE working group and facilitates rule interchange between systems and tools.


R2ML bases on concepts from RuleML and SWRL. It is modeled using model-driven architecture (MDA). Rule concepts are defined using the Meta-Object Facility (MOF) standard and UML.


R2ML integrates functional languages, such as OCL, with datalog languages, such as SWRL.


**Semantic web rule language (SWRL)**


SWRL combines OWL with a subset of the Rule Markup Language (RuleML). It is a proposed rule language for the Semantic Web. SWRL adds rules at the cost of undecidability and lack of complete implementation. A SWRL rule consists of an antecedent (body) and a consequent (head).


#### <a id="sec-2b99d302-5b31-4de3-88bf-ce3e5a818d15"></a>B.4.1. Decision to use SWRL as rule language


The OpenXOntology project decided to use SWRL as rule language, because SWRL meets the basic requirements and is compatible with OWL.
