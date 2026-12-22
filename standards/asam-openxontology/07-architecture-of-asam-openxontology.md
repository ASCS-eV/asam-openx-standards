# ASAM OpenXOntology 1.0.0 Concept — 7. Architecture of ASAM OpenXOntology

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 7. Architecture of ASAM OpenXOntology


### <a id="top-42f20991-a7e1-45ac-9cb2-ab569d6eb0dd"></a>7.1. Architectural overview


ASAM OpenXOntology aims to structure and formalize knowledge about the existence of things in the domain of road traffic. This is done as independently as possible of the intended applications in ASAM standard development so that the ontology can be reused for different types of applications.


The architecture of ASAM OpenXOntology intends to ensure flexibility of use, both for ontology developers and ontology users. The following aspects were considered:


- Knowledge comes from different sources.
- Ontologies grow rapidly and can become too large to be easily visualized and managed.
- Different ontologies need to be merged to get new knowledge.


The complexity of creating and using domain-specific ontologies can be reduced by dividing knowledge into multiple areas. The following technical approaches are used for that:


- Modularization: Divide the ontology into individual modules for independent subject areas.
- Configuration management: Provide mechanisms for ontology users to generate a merged ontology from source modules that contains sufficient information for the application.


ASAM OpenXOntology uses modularization and is divided into the following modules:


- Core ontology (deliverable of this release) which is based on the HQDM framework
- Domain ontology (delivered as taxonomy in this release)
- Application ontologies (not yet implemented)
- Application integration ontology for end use (not yet implemented)

<a id="fig-994087b3-159a-4f1e-8d9f-445addf66135"></a>![architecture overview](figures/figure-004.png)

*Figure 4. Example visualization of core, domain, and application ontologies*


[Figure 4](#fig-994087b3-159a-4f1e-8d9f-445addf66135) shows how core, domain, and application ontologies interact with each other. The application ontologies will use concepts from both domain ontology and core ontology, as indicated by the overlap of circles.


The application integration ontology will be a dedicated ontology file for the ontology user. This ontology will be the result of merging the core and domain ontologies and one or several application ontologies according to the user requirements. An application integration ontology enables users to use all concepts and properties from the merged ontologies.


Other modules that will be considered in future versions include:


- Parameters and constraints
- Semantic rules


> **IMPORTANT**: Parameters, constraints, semantic rules, and the application ontology layer are still in development.


**Related topics**


- [Deliverables of OpenXOntology](02-introduction.md#top-70984027-63f2-4503-ae1c-c51d78d50f04)
- [HQDM as the basis for the core ontology](08-the-core-ontology.md#top-9d59cec0-6a98-4741-9a35-b009b63f3285)


#### 7.1.1. Core ontology


The core ontology describes the top-level ontology, a framework of classes and properties that are used as a foundation for the domain-specific content in the domain ontology. These concepts include:


- Physical objects, including both dynamically changing and static unchanging objects. Domain concepts inheriting from these core concepts include vehicles, roads, and traffic signs.
- States of physical objects that correspond to temporal parts of the objects' lifetime. These states have single valued state parameters, such as speed.
- Activities, including actions and behaviors that involve the physical objects in active and passive roles.
- Events that mark the changes in states of physical objects, critical points in time, and triggers or decisions for the start or end of activities.


The object properties defined in the core ontology provide meta models for describing basic compositional, spatial, and temporal relationships between individuals in the domain.

<a id="fig-4091b2e7-b362-41b7-a28b-b0fef6770592"></a>![architecture core ontology](figures/figure-005.png)

*Figure 5. Simplified representation of the core ontology*


[Figure 5](#fig-4091b2e7-b362-41b7-a28b-b0fef6770592) shows the core ontology.


**Related topics**


- [Overview of the core classes](08-the-core-ontology.md#top-cdaa328b-cf76-4153-9f9e-676832398dfd)
- [The core properties](08-the-core-ontology.md#top-4ae43f07-cd6c-4f8a-b06a-de6fe6af2144) [HQDM as the basis for the core ontology](08-the-core-ontology.md#top-9d59cec0-6a98-4741-9a35-b009b63f3285)


#### 7.1.2. Domain ontology


The domain ontology of ASAM OpenXOntology defines central concepts of the road traffic domain, for example, lane, road, and vehicle. These central concepts are summarized in the domain ontology to provide a consistent and expressive underlying language for the ASAM OpenX standards. The domain ontology currently only includes concepts that are not controlled by any single OpenX standard.


The domain ontology includes the following main concepts:


- Road topology and traffic infrastructure. Examples: road, junction, lane marking, toll plaza, construction signs, and traffic signs
- Traffic participants and their behavior. Examples: activities, such as starting, stopping and overtaking; vehicle and pedestrian.
- Ambient conditions. Examples: rain, fog, lighting condition, road surface condition, V2V communication condition.


> **NOTE**: The domain ontology does not yet feature object properties that can be used to establish relationships between individuals. These will be added in future releases. In the current release, the domain ontology can mainly be used as a taxonomy.


**Related topics**


- [Overview of the domain classes](09-the-domain-ontology.md#top-49cab537-449f-439d-9ebf-ecf12968e771)


#### 7.1.3. Application ontology


ASAM plans to develop one application ontology for every ASAM OpenX standard, for example, OpenDRIVE and OpenLABEL. The application ontology will contain concepts that the particular standard is allowed to modify without consulting any of the other standards. These are normally concepts that are only used in that specific standard.


Application ontologies will import all concepts and properties from the core and domain ontologies, while using only the ones that fit for them.


### 7.2. Ontology language and rule language


ASAM OpenXOntology uses OWL as ontology language and SWRL as rule language.


> **NOTE**: The process that led to the decisions to use OWL and SWRL is documented in the [appendix](13-appendix-b-evaluation-of-ontology-languages-and-rule-languages-for-asam-openxontology.md#top-f1ee660d-a24a-4345-95c9-12bb3386ead4).


**Web Ontology Language (OWL)**


OWL [[19](11-bibliography.md#w3crdf3)] is a semantic markup language for publishing and sharing ontologies on the Web. OWL builds on RDF and RDFS and is part of the W3C recommendations related to the Semantic Web.


OWL goes beyond the basic semantics that can be expressed with RDF Schema. The data described by an ontology in the OWL family is interpreted as a set of individuals and a set of property assertions that relate these individuals to each other. An ontology consists of a set of axioms which place constraints on sets of individuals, meaning classes, and the types of relationships permitted between them. These axioms provide semantics by allowing computers to infer additional information based on the data explicitly provided.


**Semantic web rule language (SWRL)**


SWRL [[20](11-bibliography.md#swrl)] combines OWL with a subset of the Rule Markup Language (RuleML). It is a proposed rule language for the Semantic Web. SWRL adds rules at the cost of undecidability and lack of complete implementation. A SWRL rule consists of an antecedent (body) and a consequent (head).


### <a id="top-24fb7ea6-f891-4308-9da9-debb5637a185"></a>7.3. SWRL rules


ASAM OpenXOntology uses the Semantic Web Rule Language (SWRL) to express rules for inference and reasoning.


#### 7.3.1. Function of the SWRL rules


A SWRL rule enables a reasoner to derive a new fact from facts that have been expressed explicitly in the ontology. Furthermore, a SWRL rule acts as a constraint if a derived fact contradicts pre-existing facts. For example, if a SWRL rule states that the subject of a driving activity is a vehicle, and an ABox asserts that the subject of a driving activity is a pedestrian, the reasoner decides that the subject of the driving activity is both a pedestrian and a vehicle. If the ontology states that pedestrians are not vehicles, this results in a contradiction and the reasoner indicates a semantic error.


SWRL rules combine a set of preconditions with usually just one consequence condition. In ASAM OpenXOntology, there shall be at least one and a maximum of ten preconditions. There shall be only one resultant consequence condition.


In the examples below, preconditions are enclosed in curved brackets and consequence conditions are enclosed in square brackets.


#### 7.3.2. How to write rules


The following rules apply to writing SWRL rules for ASAM OpenXOntology:


1. The SWRL rules shall comply to this format:

   ```
   if conditionA1 and conditionA2 ... and conditionAn, then conditionC.
   ```

   conditionAx is a single precondition. conditionC is a single consequence condition.
2. An OR relation between two conditions shall be expressed with two separate rules.

   > **Example 1. OR relationship**
   >
   > A SWRL rule that states that if vehicleX is the subject of either an overtake activity or a following activity with the object of the activity being vehicleY, then vehicleX is behind vehicleY could be expressed as follows:
   >
   > ```
   > if (activityZ is an overtake activity) or (activityZ is a following activity) and (vehicleX is the subject of activityZ) and (vehicleY is the object of activityZ), then [vehicleX is behind vehicleY]
   > ```
   >
   > To comply with the ASAM OpenXOntology specification, this SWRL rule shall be split in two as follows:
   >
   > ```
   > if (activityZ is an overtake activity) and (vehicleX is the subject of activityZ) and (vehicleY is the object of activityZ), then [vehicleX is behind vehicleY].
   >
   > if (activityZ is a following activity) and (vehicleX is the subject of activityZ) and (vehicleY is the object of activityZ), then [vehicleX is behind vehicleY].
   > ```
3. Each condition shall express a relationship between two ontology entities. An ontology entity may be any concept or individual in the ontology.​ In most cases in the OpenX domain, at least one of the concepts is some physical object, for example, a vehicle, a pedestrian, a road, a stop sign, or some rain.

   The following are all valid examples of conditions:

   *<a id="tab-9dd8f9c8-75f9-4644-963e-c3d5daa93cdb"></a>Table 4. Valid conditions and descriptions*

   | Condition | Description |
   | --- | --- |
   | vehicleX is a Ambulance; laneY is a Lane | Stating the type of an individual. |
   | vehicleX has location laneY | Relates an actor to a location. |
   | vehicleX has speed greater than 100 km/h | Relates a physical object to some state parameter. |
   | vehicleX is in front of vehicleY | Relates two actors. |
   | vehicleX is subject of an overtaking activity | Relates an actor to some activity it does. |
   | vehicleX is not a truck | Expresses a negation. |
   | roadA is not icy | Expresses a negation of characteristic. |
4. Anything that cannot be expressed using these rules shall be written in natural language and stored in the annotations of ASAM OpenXOntology. The description in natural language should be clear and concise. Each condition should be described separately.

   Examples:

   - If a lane is connected to a center lane, then it must be to the right of any other lane that is part of the same road segment and has the same direction​.
   - If Y is the subject of activity A and X is a temporal part of Y, then X is also the subject of activity A​.
   - If Y is the object of activity A and X is a part of Y, then X is also the object of activity A​.
   - If two vehicles are driving straight at the same time and vehicle A is in front of vehicle B, then vehicle B’s driving activity is also a following activity​.
   - If X is the subject of an activity whose object is lane L, then X is located on L.


#### 7.3.3. SWRL rules in ASAM OpenXOntology


*<a id="tab-fdbed3c6-4133-4af7-a672-21f80f143b54"></a>Table 5. SWRL rules*

| Name | Rule |
| --- | --- |
| behind transitivity | autogen1:behind(?x, ?y) ^ autogen1:behind(?y, ?z) → autogen1:behind(?x, ?z) |
| front of transitivity | autogen1:inFrontOf(?x, ?y) ^ autogen1:inFrontOf(?y, ?z) → autogen1:inFrontOf(?x, ?z) |
| greater than or equal to | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:greaterThanOrEqual(?q1val, ?q2val) → autogen1:quantityGreaterThanOrEqualTo(?q2, ?q1) |
| left of transitivity | autogen1:leftOf(?x, ?y) ^ autogen1:leftOf(?y, ?z) → autogen1:leftOf(?x, ?z) |
| new behind | autogen1:PhysicalObjectState(?p1) ^ autogen1:PhysicalObjectState(?p2) ^ autogen1:DirectionQuantity(?p1h) ^ autogen1:hasHeading(?p1, ?p1h) ^ autogen1:SpatialRelation(?r) ^ autogen1:hasSpatialSubject(?r, ?p1) ^ autogen1:hasSpatialObject(?r, ?p2) ^ autogen1:DirectionQuantity(?rdir1) ^ autogen1:DirectionQuantity(?rdir2) ^ autogen1:hasRelationDirection(?r, ?rdir1) ^ autogen1:hasValue(?p1h, ?p1hvalue) ^ autogen1:hasValue(?rdir1, ?rdir1value) ^ swrlb:subtract(?dirDiff, ?rdir1value, ?p1hvalue) ^ swrlb:lessThan(?dirDiff, 195) ^ swrlb:greaterThan(?dirDiff, 165) → autogen1:behind(?p2, ?p1) |
| new in front of | autogen1:PhysicalObjectState(?p1) ^ autogen1:PhysicalObjectState(?p2) ^ autogen1:DirectionQuantity(?p1h) ^ autogen1:hasHeading(?p1, ?p1h) ^ autogen1:SpatialRelation(?r) ^ autogen1:hasSpatialSubject(?r, ?p1) ^ autogen1:hasSpatialObject(?r, ?p2) ^ autogen1:DirectionQuantity(?rdir1) ^ autogen1:DirectionQuantity(?rdir2) ^ autogen1:hasRelationDirection(?r, ?rdir1) ^ autogen1:hasValue(?p1h, ?p1hvalue) ^ autogen1:hasValue(?rdir1, ?rdir1value) ^ swrlb:subtract(?dirDiff, ?rdir1value, ?p1hvalue) ^ swrlb:lessThan(?dirDiff, 15) ^ swrlb:greaterThan(?dirDiff, -15) → autogen1:inFrontOf(?p2, ?p1) |
| new left of | autogen1:PhysicalObjectState(?p1) ^ autogen1:PhysicalObjectState(?p2) ^ autogen1:DirectionQuantity(?p1h) ^ autogen1:hasHeading(?p1, ?p1h) ^ autogen1:SpatialRelation(?r) ^ autogen1:hasSpatialSubject(?r, ?p1) ^ autogen1:hasSpatialObject(?r, ?p2) ^ autogen1:DirectionQuantity(?rdir1) ^ autogen1:DirectionQuantity(?rdir2) ^ autogen1:hasRelationDirection(?r, ?rdir1) ^ autogen1:hasValue(?p1h, ?p1hvalue) ^ autogen1:hasValue(?rdir1, ?rdir1value) ^ swrlb:subtract(?dirDiff, ?rdir1value, ?p1hvalue) ^ swrlb:lessThan(?dirDiff, -75) ^ swrlb:greaterThan(?dirDiff, -105) → autogen1:leftOf(?p2, ?p1) |
| new right of | autogen1:PhysicalObjectState(?p1) ^ autogen1:PhysicalObjectState(?p2) ^ autogen1:DirectionQuantity(?p1h) ^ autogen1:hasHeading(?p1, ?p1h) ^ autogen1:SpatialRelation(?r) ^ autogen1:hasSpatialSubject(?r, ?p1) ^ autogen1:hasSpatialObject(?r, ?p2) ^ autogen1:DirectionQuantity(?rdir1) ^ autogen1:DirectionQuantity(?rdir2) ^ autogen1:hasRelationDirection(?r, ?rdir1) ^ autogen1:hasValue(?p1h, ?p1hvalue) ^ autogen1:hasValue(?rdir1, ?rdir1value) ^ swrlb:subtract(?dirDiff, ?rdir1value, ?p1hvalue) ^ swrlb:lessThan(?dirDiff, 105) ^ swrlb:greaterThan(?dirDiff, 75) → autogen1:rightOf(?p2, ?p1) |
| occurs after transitivity | autogen1:occursAfter(?x, ?y) ^ autogen1:occursAfter(?y, ?z) → autogen1:occursAfter(?x, ?z) |
| occurs before transitivity | autogen1:occursBefore(?x, ?y) ^ autogen1:occursBefore(?y, ?z) → autogen1:occursBefore(?x, ?z) |
| quantity approximately equal to | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:subtract(?qdiff, ?q2val, ?q1val) ^ swrlb:multiply(?qmax, ?q2val, 0.1) ^ swrlb:multiply(?qmin, ?q2val, -0.1) ^ swrlb:lessThan(?qdiff, ?qmax) ^ swrlb:greaterThan(?qdiff, ?qmin) → autogen1:approximatelyEqualTo(?q2, ?q1) |
| quantity equal to | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:add(?q2val, ?q1val, 0.0) → autogen1:quantityEqualTo(?q2, ?q1) |
| quantity greater than | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:greaterThan(?q1val, ?q2val) → autogen1:quantityGreaterThan(?q2, ?q1) |
| quantity less than | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:lessThan(?q1val, ?q2val) → autogen1:quantityLessThan(?q2, ?q1) |
| quantity less than or equal to | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:lessThanOrEqual(?q1val, ?q2val) → autogen1:quantityLessThanOrEqualTo(?q2, ?q1) |
| quantity not equal to | autogen1:PhysicalQuantity(?q1) ^ autogen1:PhysicalQuantity(?q2) ^ autogen1:hasValue(?q1, ?q1val) ^ autogen1:hasValue(?q2, ?q2val) ^ swrlb:notEqual(?q1val, ?q2val) → autogen1:quantityNotEqualTo(?q2, ?q1) |
| right of transitivity | autogen1:rightOf(?x, ?y) ^ autogen1:rightOf(?y, ?z) → autogen1:rightOf(?x, ?z) |


ASAM OpenXOntology contains SWRL rules on the core level, as shown in [Table 5](#tab-fdbed3c6-4133-4af7-a672-21f80f143b54). To get an overview of the existing SWRL rules, you can use an appropriate ontology editor.


> **NOTE**: This version of ASAM OpenXOntology does not contain SWRL rules on the domain level.


**Related topics**


- [SWRL rules in the core ontology](08-the-core-ontology.md#top-f1728cb6-1300-4dc2-a2b0-fb11e2cae3d9)
- [Decision to use SWRL as rule language](13-appendix-b-evaluation-of-ontology-languages-and-rule-languages-for-asam-openxontology.md#sec-2b99d302-5b31-4de3-88bf-ce3e5a818d15)


### <a id="top-e0adae47-d1f4-4734-b4b0-c56dbc6534b2"></a>7.4. Quantities and parameters


This section explains how quantities and parameters are expressed and stored in ASAM OpenXOntology.


**How to describe quantities**


The current version of ASAM OpenXOntology provides a simple mechanism to describe quantities:


1. The datatype property `hasValue` assigns a float value to a `PhysicalQuantity`.
2. Each subclass of `Quantity` is defined to have a particular unit, usually the corresponding SI unit. For example, `LengthQuantity` is a subclass of `PhysicalQuantity` that represent lengths in the unit meters.


Example:


A particular road (`roadA`) is meant to have a width of 3 meters.


1. A `LengthQuantity`, `widthOfRoadA`, is declared to be the width of roadA. roadA is a member of the class `Road`.
2. A `hasValue` datatype property is declared to assign a float value of 3.0 to `widthOfRoadA`.


> **NOTE**: `widthOfRoadA` is the set of all things in the universe that have a length of 3 meters. That means, if vehicleX has a length of 3 meters, then `lengthOfVehicleX`, which is a member of `LengthQuantity`, is the same individual as `widthOfRoadA`. `lengthOfVehicleX` and `widthOfRoadA` are two different names for the same thing: the set of all things in the universe that have a length of 3 meters.


**How to use quantities**


Perform the following steps to use quantities:


1. Define a quantity (for example, `LengthQuantity`, `WidthQuantity`) as subclass of `PhysicalQuantity`, if there is no existing one.
2. Define a unit, for example, meter, as subclass of `Unit`, if there is no existing one.
3. Optional: Define an object property, for example, `hasLength` or `hasWidth`, as subproperty of `hasProperty`.
4. Assert quantities with values and units.
