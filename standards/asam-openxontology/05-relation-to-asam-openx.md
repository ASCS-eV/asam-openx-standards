# ASAM OpenXOntology 1.0.0 Concept — 5. Relation to ASAM OpenX

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## <a id="top-0abb4e1b-db02-41d1-b803-be5f0055f509"></a>5. Relation to ASAM OpenX

<a id="fig-4c7be06d-6245-4f9b-8007-8750fbeafe0b"></a>![Relation of OpenXOntology to other OpenX standards](figures/figure-001.png)

*Figure 1. ASAM OpenXOntology and its relation to other ASAM standards*


[Figure 1](#fig-4c7be06d-6245-4f9b-8007-8750fbeafe0b) shows the interdependencies between ASAM OpenXOntology and the OpenX standards.


The following sections describe the relation between ASAM OpenXOntology and each of the contributing ASAM OpenX standards using this patterns:


- What does [ASAM OpenX standard] define?
- How can [ASAM OpenX standard] use ASAM OpenXOntology?
- How would ASAM OpenXOntology affect [ASAM OpenX standard]?


### 5.1. ASAM OpenDRIVE


#### 5.1.1. What does ASAM OpenDRIVE define?


ASAM OpenDRIVE specifies an exchange format for static road networks that can be used by driving simulation applications. ASAM OpenDRIVE focuses on static road infrastructure elements, such as roads, lanes, junctions, and signals. The standard does not cover dynamic content.


#### 5.1.2. How can ASAM OpenDRIVE use ASAM OpenXOntology?


ASAM OpenDRIVE can use ASAM OpenXOntology definitions for static road infrastructure elements that are shared with other OpenX standards. Examples are lanes and roads. Also, ASAM OpenDRIVE can use connective and spatial relationships between the elements that are defined in ASAM OpenXOntology.


#### 5.1.3. How would ASAM OpenXOntology affect ASAM OpenDRIVE?


Harmonization with different ASAM projects is ongoing.


### 5.2. ASAM OpenLABEL


#### 5.2.1. What does ASAM OpenLABEL define?


ASAM OpenLABEL standardizes the annotation format and the labeling methods for multi-sensor data streams and scenario files. Using a standardized format helps cut costs and save resources used in creating, converting, and transferring annotated and tagged data. ASAM OpenLABEL is represented in a JSON format and can therefore be easily parsed by tools and applications.


#### 5.2.2. How can ASAM OpenLABEL use ASAM OpenXOntology?


The labels in ASAM OpenLABEL define:


- Entities within the road traffic domain.
- Types of geometrical constructs that are adequate to capture those entities in multi-sensor data streams, for example, Lidar 3D bounding boxes, 2D image boxes, and polygons.


ASAM OpenXOntology represents knowledge about the road traffic domain and can thus provide a richer description of the labels. Ontology-based label descriptions are grounded in logic, enabling use of reasoning applications. Finally, ASAM OpenXOntology can support the harmonization of the ASAM OpenLABEL standard with other OpenX standards that exchange information with it.


#### 5.2.3. How would ASAM OpenXOntology affect ASAM OpenLABEL?


The ASAM OpenLABEL project is closely connected to ASAM OpenXOntology because ASAM OpenXOntology can provide the object descriptions for the labels. On the other hand, the ASAM OpenLABEL project delivers requirements to the ontology project with respect to the relevant entities that need to be labeled and their relationships.


The development phases of ASAM OpenLABEL and ASAM OpenXOntology took place in parallel which provided opportunities for alignment. The ASAM OpenLABEL scenario tagging model shares the same structure as the ASAM OpenXOntology domain ontology. At a high level, they both utilize an ODD-based umbrella structure (referenced to BSI PAS 1883) for the environmental conditions and the road topology and infrastructures. For the traffic participant and activity aspect, a one-to-one mapping can be established between the ASAM OpenLABEL scenario tagging model and the ASAM OpenXOntology domain ontology. One of the future alignments between the two standards will focus on how to deal with multiple inheritance for the ASAM OpenLABEL scenario tagging use case, since currently the tagging semantic only consider single inheritance. Furthermore, minor alignments on the class names and definitions between the two standards are also needed in the near future. The goal would be to have a harmonized domain ontology which will be hosted only in ASAM OpenXOntology, and ASAM OpenLABEL scenario tagging will only host application level ontology instead of its own separate domain model.


### 5.3. ASAM OpenSCENARIO


#### 5.3.1. What does ASAM OpenSCENARIO define?


ASAM OpenSCENARIO 1.1.1 defines a data model and a derived file format for the description of scenarios used in driving and traffic simulators, as well as in automotive virtual development, testing, and validation.


#### 5.3.2. How can OpenSCENARIO use ASAM OpenXOntology?


ASAM OpenSCENARIO 1.1.1 retrieves definitions for spatial and temporal relationships between both dynamic and static traffic participants from ASAM OpenXOntology.


OpenSCENARIO 2.0.0 was developed in parallel with ASAM OpenXOntology. Initial interaction and alignment between the projects took place, but future revisions require further harmonization.


#### 5.3.3. How would ASAM OpenXOntology affect ASAM OpenSCENARIO?


Harmonization with different ASAM projects is ongoing.


### 5.4. ASAM Open Simulation Interface (OSI)


#### 5.4.1. What does ASAM OSI define?


ASAM OSI is a specification for interfaces between models and components of a distributed simulation. OSI is strongly focused on the environmental perception of automated driving functions.


ASAM OSI contains an object-based environment description that uses the message format of the Protocol Buffer library. Google developed and maintains the Protocol Buffer library. ASAM OSI defines top-level messages that are used to exchange data between separate models. Top-level messages define the `GroundTruth` interface, the `SensorData` interface, and – since ASAM OSI version 3.0.0 – the interfaces `SensorView`, `SensorViewConfiguration`, and `FeatureData`.


#### 5.4.2. How can ASAM OSI use ASAM OpenXOntology?


ASAM OSI can use concepts and relationships of ASAM OpenXOntology to generate ground truth messages as input to sensor and sensor fusion models.


#### 5.4.3. How would ASAM OpenXOntology affect ASAM OSI?


OSI currently defines a fixed message structure, entity classifications, and maneuver actions in order to guarantee connectivity and compatibility with existing sensor models. This requires careful consideration of specifications with regard to the protocol definitions. ASAM OpenXOntology will help to close the gap between scenario engine, environment simulator, and the sensor model using input and output messages from OSI.


### 5.5. ASAM OpenODD


#### 5.5.1. What does ASAM OpenODD define?


An operational design domain (ODD) refers to the operating environment in which vehicles are designed to operate safely. A more formal definition of an operational design domain as defined by SAE J3016 (2018) [[2](11-bibliography.md#saeJ3016)] states the following:


"Operating conditions under which a given driving automation system or feature thereof is specifically designed to function, including, but not limited to, environmental, geographical, and time-of-day restrictions, and/or the requisite presence or absence of certain traffic or roadway characteristics".


The operational design domain impacts the design of the vehicle, its capabilities as well as its respective validation, particularly with respect to safety. The operational design domain shall be valid throughout the whole vehicle lifetime.


ASAM OpenODD aims at defining a format that represents an abstract operational design domain for a vehicle that is both machine-readable and human-readable. It will enable stakeholders to share, compare, and reuse data. The ASAM OpenODD format will be designed to be machine-processable throughout the vehicle development and lifecycle. Furthermore, it shall be measurable and verifiable. This requires well-defined syntax and semantics.


#### 5.5.2. How can ASAM OpenODD use ASAM OpenXOntology?


Currently, the ASAM OpenODD project is at the concept development stage.


The base set of concepts is referenced to the existing operational design domain standards. For example, BSI PAS 1883 serves as a basis for instantiating individual operational design domain specifications. In the coming phases of the ASAM OpenXOntology harmonization, such standards will be aligned with the concepts at the domain ontology level. ASAM OpenODD will then be able to use concepts and relationships from the ASAM OpenXOntology to build specific operational design domains.


Furthermore, in ASAM OpenODD, one of the key language concpets focuses on the extensibility of the underlying ontology. While the syntax for such extension of ontology has been developed in the ASAM OpenODD project, ASAM OpenXOntology provides the necessary mechanism from an ontological and operational perspectives.


#### 5.5.3. How would ASAM OpenXOntology affect ASAM OpenODD?


Harmonization with different ASAM projects is ongoing. ASAM OpenXOntology will also set out the available relationships to be used when constructing the ASAM ODD specification. This could include the following:


- Specify conditional operational design domain statements: For example, a motorway is only suitable when there is no rain. For an example, see [phase 5 of the example data journey](10-using-asam-openxontology.md#top-b79d59b6-4c9e-4683-863f-e4f5e0fe8188).
- Error checking for wrong relations: For example, rain intensity is sunny.
- Wrong keywords used without pre-specifying: For example, rain intensity is *my special rain*.


In addition, as mentioend in the earlier section, ASAM OpenXOntology will enable methods to extend the underlying terminology of ASAM OpenODD, for example, adding a new subclass to rain intensity.
