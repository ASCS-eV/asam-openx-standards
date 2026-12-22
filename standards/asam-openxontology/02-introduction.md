# ASAM OpenXOntology 1.0.0 Concept — 2. Introduction

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 2. Introduction


### 2.1. Overview


This guide is the specification and user guide for ASAM OpenXOntology, an ASAM standard that defines central concepts, properties, and relations between the concepts of the ASAM OpenX standards, including OpenDRIVE, OpenSCENARIO, OpenODD, OSI, and OpenLABEL.


#### <a id="sec-34887793-183b-486a-8fc7-412aa6f35482"></a>2.1.1. Motivation


All OpenX standards come from the same domain: road traffic. However, they are not founded on a common domain model. Thus, central concepts are redundantly defined and described in each of the standards. Definitions sometimes contradict each other. Overlapping definitions currently exist, for example, for lane references in OpenSCENARIO and OpenDRIVE. This causes the following issues:


- Linking data created with different OpenX standards is difficult.
- It is not easily possible to guarantee compatibility within data sets complying to the same standard, but coming from different suppliers. Examples are scenario labels for driving simulations.


Furthermore, the concepts used in scenarios, their parameters, and their relations are not standardized. This makes it considerably more difficult to:


- Extract scenarios from logged data in a standardized way.
- Manually create unambiguous scenarios.
- Automatically generate synthetic scenarios in a traceable manner.
- Use common labels for objects and scenes.
- Retrieve scenarios based on common queries.


These difficulties apply to both humans and machines responsible for defining, labeling, and retrieving scenarios. They also apply to both existing and future standards related to road traffic.


An ASAM ontology that describes, among others, the concepts of traffic infrastructure, interactions of traffic participants, and environmental conditions can fill this gap by providing a standardized vocabulary, and a domain model for the OpenX standards. This might also facilitate the use of artificial intelligence for OpenX applications.


More on the advantages of an ontology can be found in the chapter on [the benefits of an ontology](06-introduction-to-ontologies.md#top-24b59ba7-a149-41b5-869b-b0bd0176524d).


#### 2.1.2. What is ASAM OpenXOntology


The OpenX standards describe traffic participants, road networks, driving maneuvers, and test scenarios for driving and traffic simulation, labeling sensor data, and other use cases. The standards share concepts from the domain of road traffic, such as road, lanes, and traffic participants. ASAM OpenXOntology provides an ontology-based architecture for these concepts and thus a common definition of the domain model for the OpenX standards.


ASAM OpenXOntology covers the following concepts from the domain of road traffic:


- Road infrastructure, meaning roads, lanes, junctions, etc.
- Traffic infrastructure, meaning traffic signs, signals, etc.
- Temporal changes in the road and traffic infrastructures, meaning road constructions, diversions, etc.
- Dynamic traffic participants, such as cars, pedestrians, and cyclists.
- Environment, meaning weather, time of day, etc.
- Communication conditions, such as vehicle-to-vehicle communication or GPS localization.


#### <a id="top-70984027-63f2-4503-ae1c-c51d78d50f04"></a>2.1.3. Deliverables of ASAM OpenXOntology


This release contains the following:


- Core ontology, which contains a set of basic concepts and relationships.
- Domain ontology, which describes concepts relevant to road traffic.
- The connected ontology of core and domain parts.


In order to cover specific use cases on application level with the help of ASAM OpenXOntology, developers extend the domain ontology with their application-specific concepts. Application-specific concepts are not part of ASAM OpenXOntology. However, this document describes a method that allows users to incorporate a new concept into ASAM OpenXOntology using the domain ontology, see [How to incorporate a new concept into ASAM OpenXOntology](10-using-asam-openxontology.md#top-e50d21e0-8a24-42a2-b968-08627ec0bde8).


Furthermore, this document provides concrete examples of using ASAM OpenXOntology for specific application scenarios, see [Data journey with ASAM OpenXOntology and related OpenX standards](10-using-asam-openxontology.md#top-aff48a9f-75c4-47ec-aff8-4f1f166c9e89). This serves as a reference as well as a demonstrator of the functionality of ASAM OpenXOntology.


This version of ASAM OpenXOntology contains the following deliverables:


- OWL files for the core and domain ontologies that are part of ASAM OpenXOntology.
- The ASAM OpenXOntology user guide.
- The model reference.


> **NOTE**: Due to missing object properties and SWRL rules in the domain ontology, reasoning and inference are currently not possible. That means that the domain ontology of this version is mainly a taxonomy, but there are practical examples in the data journey to demonstrate inference and reasoning. ASAM pursues the goal of further developing ASAM OpenXOntology based on user feedback.


### 2.2. Normative and non-normative statements


This documentation uses a standard information structure. The following rules apply regarding normativity of sections:


- Statements expressed as requirements, permissions, or prohibitions according to the use of modal verbs, as defined in [Modal verbs](#sec-c6b054ed-610d-4b9e-b023-10ffbaba2fcc), are normative.
- Architecture diagrams from the OpenXOntology OWL model are normative.
- Code samples and use case descriptions are non-normative.


### 2.3. Conventions


#### 2.3.1. Units


All numeric values within this standard are using SI units, unless explicitly stated otherwise. [Table 1](#tab-ab27603a-d8cb-48d7-ac39-59f9c5ff14bc) presents details of the used units.


*<a id="tab-ab27603a-d8cb-48d7-ac39-59f9c5ff14bc"></a>Table 1. Units*

| Unit of | Unit | Symbol |
| --- | --- | --- |
| Length | Meter | m |
| Duration, (relative) time | Second | s |
| Speed | Meters per second | m/s |
| Acceleration | Meters per second squared | m/s² |
| Mass | Kilogram | kg |
| Angle | Radians | rad |
| Light intensity | Lux | lx |


Geographic positions are stated in the unit defined by the spatial coordinate system, for example, in accordance with WGS 84 – EPSG 4326 [[1](11-bibliography.md#wgs84)].


#### <a id="sec-c6b054ed-610d-4b9e-b023-10ffbaba2fcc"></a>2.3.2. Modal verbs


To ensure compliance with the ASAM OpenXOntology standard, users need to be able to distinguish between mandatory requirements, recommendations, permissions, as well as possibilities and capabilities.


The following rules for using modal verbs apply:


*<a id="tab-0481230c-e5be-4a41-b328-fd77260dd7c9"></a>Table 2. Rules for using modal verbs*

| Provision | Verbal form |
| --- | --- |
| **Requirements**<br>Requirements shall be followed strictly in order to conform to the standard. Deviations are not allowed. | shall<br>shall not |
| **Recommendations**<br>Recommendations indicate that one possibility out of the several available is particularly suitable, without mentioning or excluding the other possibilities. | should<br>should not |
| **Permissions**<br>Permissions indicate a course of action permissible within the limits of ASAM OpenXOntology deliverables. | may<br>need not |
| **Possibilities and capabilities**<br>Verbal forms used to state possibilities or capabilities, whether technical, material, physical, etc. | can<br>cannot |
| **Obligations and necessities**<br>Verbal forms used to describe legal, organizational, or technical obligations and necessities that are not regulated or enforced by the ASAM OpenXOntology standard. | must<br>must not |


#### 2.3.3. Typographic conventions


This documentation uses the following typographical conventions:


*<a id="tab-39be8aa4-8e2d-42c9-b9a3-164f3c2dd754"></a>Table 3. Typographical conventions*

| Mark-up | Definition |
| --- | --- |
| `Code elements` | This format is used for code elements, such as technical names of classes. |
| `<owl:NamedIndividual rdf:about="http://www.asam.net/ontologies/ABoxMWP#lane1">` | This format is used for excerpts of code that serve as an implementation example. |
| *Terms* | This format is used to introduce glossary terms, new terms and to emphasize terms. |


### 2.4. Contributing to ASAM OpenXOntology


ASAM OpenXOntology is maintained by ASAM e.V. For detailed information about the project, working group, and ways to participate in the standard’s development, refer to the ASAM website.
