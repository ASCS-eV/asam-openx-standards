# ASAM OpenXOntology 1.0.0 Concept — 9. The domain ontology

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 9. The domain ontology


### <a id="top-8bab00b1-f338-4055-b3c1-803f68684271"></a>9.1. The harmonization process for the domain ontology


This section explains the harmonization process that the ASAM OpenXOntology domain group followed during the development of the domain ontology. The following questions are answered:


- Which standards did the group consider?
- How did the group extract the domain concepts from these standards?
- How was an umbrella structure for the domain ontology chosen?
- How did the group harmonize the extracted domain concepts and organize them within the umbrella structure?
- How were new domain concepts identified?
- How did the group use multiple inheritance of concepts to accommodate different classification methods?
- How did the group decide on classification methods and the selection of domain classes?


#### 9.1.1. Extraction of concepts for the domain ontology


At the beginning of the harmonization process, the group researched standards in order to decide which of them could serve as a basis for the ASAM OpenXOntology domain ontology. These included released ASAM standards, published non-ASAM standards, and work-in-progress (WIP) ASAM standards and concepts. For the WIP standards and concepts, communication and alignment were established between the ASAM OpenXOntology domain group and the standard/concept development groups.


> **NOTE**: There are additional standards that the ASAM OpenXOntology domain group has sought to harmonize with ASAM OpenXOntology. However, due to the scope and resources required, the ASAM OpenXOntology domain group did not choose to incorporate them in this version. Any results from such efforts are included as suggestions for future ASAM OpenXOntology versions.


*<a id="tab-9dd8f9c8-75f9-4644-963e-c3d5dcd93cdb"></a>Table 6. Alignment with other standards*

| Name | ASAM standard/concept | Still WIP? | In alignment? |
| --- | --- | --- | --- |
| ASAM OpenSCENARIO 1.0.0 | Yes | No | Yes |
| ASAM OpenSCENARIO 2.0.0 | Yes | Yes | Not yet |
| ASAM OpenDRIVE 1.6.0 | Yes | No | Yes |
| ASAM OpenODD Concept | Yes | Yes | Yes |
| ASAM OpenLABEL 1.0.0 | Yes | Yes | Yes |
| ASAM OSI 3.3.0 | Yes | No | Not yet |
| ASAM ODS | Yes | No | Not yet |
| BSI PAS 1883 | No | No | Yes |
| ISO 34503 | No | Yes | Yes |


[Table 6](#tab-9dd8f9c8-75f9-4644-963e-c3d5dcd93cdb) shows the complete list of standards that were used during the harmonization phase.


**General remarks**


- ASAM OpenSCENARIO 2.0, ASAM OSI, and ASAM ODS [[24](11-bibliography.md#ods)] have been taken into consideration, but not yet harmonized with ASAM OpenXOntology.
- The final input to the ASAM OpenXOntology domain group is ASAM OpenSCENARIO 1.0, ASAM OpenDRIVE 1.6, and standards/concepts that take an operational domain design based approach: ASAM OpenODD, ASAM OpenLABEL 1.0, BSI PAS 1883, and ISO 34503.


**On the use of BSI PAS 1883**


- BSI PAS 1883 introduces a taxonomy for describing the ODD of automated driving systems.
- ISO 34503 is based on BSI PAS 1883 to further develop the taxonomy. Both the scenario-tagging domain model of OpenLABEL 1.0 and the domain model of OpenODD strongly reference BSI PAS 1883. Therefore, among the four ODD-based standards/concepts, there are coherent contributions to the ASAM OpenXOntology that follow the ODD taxonomy of BSI PAS 1883.


**On the difference to standards at application level**


- ASAM OpenSCENARIO 1.0, ASAM OpenDRIVE 1.6, and ASAM OpenLABEL 1.0 are application-level standards whereas ASAM OpenODD is a domain-level standard. Application- level concepts, such as *bounding box* or *simulation time*, are not domain-related. Therefore, the first task in the harmonization process was to filter and extract the domain concepts from the application-level standards. Because operational domain design related standards are already targeting at the domain level, their concepts have been preserved during this stage.


**The process of extracting domain concepts**


To extract the domain concepts from ASAM OpenSCENARIO 1.0, ASAM OpenDRIVE 1.6, and ASAM OpenLABEL 1.0, the domain group was divided into several subgroups, each consisting of experts for these standards. Each subgroup extracted domain concepts from the standards that were easy to identify.


Some concepts, however, were difficult to identify during this first stage. For such concepts, three methods were applied to determine their domain relevance.


1. Assume that if a concept appears in more than one application standard, it must be considered until other methods exclude it.
2. A vote within the project group. If the majority classifies a concept as an application-level concept, that concept is removed from the domain ontology.
3. Construct a hypothetical driving context of interest and then select the concepts from the other standards that can be used to describe the driving context.

   Three driving contexts were constructed at the beginning of the project for such purpose. In addition, the group developed the minimum-working-product (MWP) example that uses a series of examples to demonstrate the capability of the ontology.


In this way, the group was able to fill in any missing concepts that were not in the ontology at that time.


In addition to these methods, the project groups had several discussions with the members of the other project group about the mentioned standards and received confirmation from them.


#### 9.1.2. Integration of domain concepts into the umbrella structure


After extracting the domain concepts, the next step was to organize them and fit them into an umbrella structure.


**Operational domain design and a behavior-based approach**


An operational domain design and a behavior-based approach to describe road-traffic situations in the automated driving system environment have gained popularity in industry and academia. The important role of the operational domain design within the safety assurance of automated driving systems is widely recognized. The objective of the ASAM OpenODD concept project highlights the importance, as does the operational domain design-based and behavior-based approach for the ASAM OpenLABEL scenario-tagging model.


**Structure of the extracted domain concepts**


The previously extracted domain concepts are not organized in a structure because the application-level standards are not structured according to domain classification.


**Structure of the operational domain design-based domain model**


The operational domain design-based domain model or taxonomy provides a good domain classification for road topology, traffic infrastructure, and environmental conditions. The only elements that are not reflected completely by the operational domain design-based model are traffic participant and dynamic behavior. For that reason, the group voted to use the operational domain design-based classification as umbrella structure for sorting the extracted domain concepts. A bottom-up approach was developed for the behavioral-domain concepts to define their structure. The umbrella structure contains:


- Road topology and traffic infrastructure
- Traffic participants and dynamic behavior
- Environmental conditions, which include weather-related environmental conditions and connectivity characteristics


This high-level structure is also in line with the proposal made during the concept phase of the project. The only difference is that environmental conditions and connectivity have been merged into one environmental condition branch.


#### 9.1.3. Sorting of the extracted concepts


The extracted concepts were sorted based on these three main categories. However, an ODD-based umbrella structure does not fully reflect dynamic aspects, especially regarding the categorization of behavior and traffic participants.


To address this issue, the group started to gather input from ASAM OpenX members on behavioral concepts, resulting in an extensive list of behavioral concepts.


The domain group then collected suggestions within the group to establish possible structures for organizing these behavioral concepts. More than twenty different proposals for potential organizational structures were received. A voting process was initiated to select the best structures for these behavioral concepts, resulting in a set of final structures.


For example, a behavior, such as *making a turn*, can be categorized in the following ways:


- By the type of state changing, in this case a moving activity.
- By its relation to other participants, in this case a single-participant activity.
- By the type of participant, in this case a vehicle activity.


With traditional modeling approaches, incorporating multiple categorization approaches can be challenging. However, OWL allows assigning multiple parent classes to the same concept. In this case, all completed structures are modeled as different inheritance branches for the same set of concepts. Ontology users can decide during the usage time which method they prefer.


### <a id="top-49cab537-449f-439d-9ebf-ecf12968e771"></a>9.2. Overview of the domain classes


ASAM OpenXOntology has the goal to provide a foundation of common definitions, attributes, and relationships for ASAM OpenX standards, such as ASAM OpenDRIVE, ASAM OpenSCENARIO, ASAM OpenLABEL, ASAM OpenODD, and others. All these standards deal with different aspects of a common domain: road traffic.


#### 9.2.1. ASAM OpenXOntology as OpenX domain model


The domain ontology of ASAM OpenXOntology represents the common domain model for the OpenX standards. To ensure an efficient use of the ASAM OpenXOntology domain model in the OpenX standards, the following aspects are important:


- Domain concepts shall be separated from application concepts. Application concepts shall be defined in application ontologies.

  Application ontologies contain concepts that the particular standard is allowed to modify without consulting any of the other standards. These are normally concepts that are only used in that specific standard.
- Identical concepts that are defined in more than one ASAM OpenX standard shall be extracted and added to the domain ontology.
- Similar concepts that are defined in more than one ASAM OpenX standard shall be harmonized and added to the domain ontology.
- New concepts shall be added continuously as part of the ASAM OpenX development.


The OpenX standards that have contributed to ASAM OpenXOntology cover the following areas:


- Road topology and traffic infrastructure
- Traffic participants and their behavior
- Ambient conditions


**Related topics**


- [Which ASAM OpenX standards contribute to the ontology](05-relation-to-asam-openx.md#top-0abb4e1b-db02-41d1-b803-be5f0055f509)
- [Architectural overview](07-architecture-of-asam-openxontology.md#top-42f20991-a7e1-45ac-9cb2-ab569d6eb0dd)
- [Harmonizing domain ontology](#top-8bab00b1-f338-4055-b3c1-803f68684271)


#### 9.2.2. Concepts for road topology and traffic infrastructure


The `RoadTopologyAndTrafficInfrastructure` class represents the top-most parent class for road topology and traffic infrastructure concepts.


**OWL definition of RoadTopologyAndTrafficInfrastructure**


The following model provides an overview of RoadTopologyAndTrafficInfrastructure:

![Diagram](figures/image-009.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | RoadTopologyAndTrafficInfrastructure |
| IRI | [http://ontology.asam.net/ontologies/Domain#RoadTopologyAndTrafficInfrastructure](http://ontology.asam.net/ontologies/Domain#RoadTopologyAndTrafficInfrastructure) |
| Subclass of | DomainConcepts |
| Comments | DEF: A set of features for describing the logical road network, traffic infrastructure elements, and related conditions. |


The `RoadTopologyAndTrafficInfrastructure` class contains the following main concepts:


- `DrivableAreaElement` provides subclasses for areas in the traffic infrastructure that vehicles are supposed and permitted to drive in.

  Examples: road, lane, road marking.
- `FixedRoadStructure` contains subclasses for built or natural elements of the traffic infrastructure that are located near a drivable area but are not approved for traffic.

  Examples: building, streetlight, traffic island.
- The subclasses in `Junction` represent different intersection types and roundabouts.

  Examples: T-intersection, staggered intersection.
- `SpecialStructure` contains subclasses for elements of the road infrastructure that are located on top of the road network and through or on which traffic participants are permitted to travel.

  Examples: bridge, pedestrian crossing, tunnel.
- `TemporaryRoadStructure` represents elements of the road infrastructure that only temporarily exist on top of the road network.

  Examples: construction site detour, roadblock, traffic cone.
- In `TrafficSign`, different types of traffic signals are categorized according to their state or function.

  Examples: dynamic traffic signal, static signal, warning signal.
- The `TrafficZone` class provides subclasses for geographic areas with special road configurations, driving regulations, or environmental conditions.

  Examples: geo-fenced zone, school zone, traffic management zone.


#### 9.2.3. Concepts for traffic participants and their behavior


The `TrafficParticipantAndBehavior` class represents the top-most parent class for the concepts for vehicle types, traffic participants, and maneuvers.


**OWL definition of TrafficParticipantAndBehavior**


The following model provides an overview of TrafficParticipantAndBehavior:

![Diagram](figures/image-010.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | TrafficParticipantAndBehavior |
| IRI | [http://ontology.asam.net/ontologies/Domain#TrafficParticipantAndBehavior](http://ontology.asam.net/ontologies/Domain#TrafficParticipantAndBehavior) |
| Subclass of | DomainConcepts |
| Comments | DEF: A set of activities, physical objects, and functional objects that describe traffic participants and their dynamic behavior. |


The `TrafficParticipantAndBehavior` class contains the following main concepts:


- The `TrafficActivity` class and its subclasses represent actions performed by traffic participants during a traffic situation, typically to achieve a specific goal, like changing a lane. Activities are categorized as follows:
  - Complexity of the action, ranging from primitive to mission level.
  - The number of participants.
  - The state changes.
  - The traffic participant type.

  Examples: cutting in, overtaking, waving, using hazard light, accelerating.
- The `TrafficFunctionalObject` class defines types of vehicles.

  Examples: truck, van, public bus.
- The `TrafficParticipant` class defines types of traffic participant. The subclasses represent different sets:
  - Groups of traffic participants by type, like humans or animals.
  - Groups by vulnerability of the participant.

  Examples: pedestrian, driver, animal, agricultural vehicle, emergency vehicle.


#### 9.2.4. Concepts for ambient conditions


The `EnvironmentalCondition` class represents the top-most parent class for the concepts for environmental conditions, such as weather, illumination, and communication.


**OWL definition of EnvironmentalCondition**


The following model provides an overview of EnvironmentalCondition:

![Diagram](figures/image-011.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | EnvironmentalCondition |
| IRI | [http://ontology.asam.net/ontologies/Domain#EnvironmentalCondition](http://ontology.asam.net/ontologies/Domain#EnvironmentalCondition) |
| Subclass of | DomainConcepts |
| Comments | DEF: A set of environmental parameters that applies to a complete area, such as a town or a district. Conditions can have natural causes, for example rain or snowfall, or can be created artificially, for example by light sources or communication devices using specific methods like vehice-to-vehicle communication. |


The `EnvironmentalCondition` class contains the following main concepts:


- The subclasses in `ConnectivityCondition` represent a vehicle’s ability to receive and transmit data in order to identify its position or communicate with other traffic participants.

  Examples: GPS, vehicle-to-vehicle communication.
- The subclasses in `IlluminationCondition` describe the effect of light within a specific traffic situation. The scene may be illuminated, for example, by artificial or natural light.

  Examples: daylight, streetlight, vehicle light.
- `ParticulatesCondition` categorizes environmental conditions that are characterized by specific particles which lead to a limited visibility or obscuration of things. Particles may be, for example, water drops or sand.

  Examples: fog, smoke, dust.
- `TimeCondition` gives information about the time at which a specific traffic situation occurs, for example, a specific time of the day or a specific date in the year.
- `WeatherCondition` contains subclasses for specific weather situations.

  Examples: rainfall, snow, wind, cloud coverage of the sky.
