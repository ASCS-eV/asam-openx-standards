# ASAM OpenXOntology 1.0.0 Concept — 10. Using ASAM OpenXOntology

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 10. Using ASAM OpenXOntology


### <a id="top-e50d21e0-8a24-42a2-b968-08627ec0bde8"></a>10.1. How to incorporate a new concept


This section explains how new concepts that are developed by an ASAM simulation standard become part of ASAM OpenXOntology. The following questions are answered:


- How to integrate a new concept in ASAM OpenXOntology.
- How to determine whether to integrate the new concept on core, domain, or application level.
- How to determine the correct parent class(es).

<a id="fig-707078df-0001-4648-b765-2650a11f810d"></a>![incorporate oxo.drawio](figures/figure-009.svg)

*Figure 9. Incorporate a new concept into OpenXOntology*


[Figure 9](#fig-707078df-0001-4648-b765-2650a11f810d) shows the workflow proposed by ASAM OpenXOntology to incorporate a new concept.


Proceed as follows to integrate a concept into ASAM OpenXOntology:


1. Compare your concept with the specification of ASAM OpenXOntology and the corresponding OWL file. Check whether the new concept corresponds to an existing domain concept or not.
   1. If the answer is YES, you shall use the existing domain concept directly.
   2. If the answer is NO, proceed with step 2.
2. Check whether you can find a suitable parent class for your concept in the domain ontology. Example: A suitable parent class for `childPedestrian` (your concept) would be the domain class `TrafficParticipant`.
   1. NO: If you cannot find a suitable parent class on domain level, check the core ontology for a suitable parent class. Submit a change request to the ASAM OpenXOntology group to enable a mapping of the identified parent core class to the new domain concept.
   2. YES: If you find a suitable parent class at domain level, compare your concept with the subclasses of this parent class. Check whether one of the subclasses would be better suited as parent class. Repeat this step until you find a suitable class at the lowest possible level within the class hierarchy of the domain ontology.

      **Result**: Once you identified the lowest possible domain concept that can serve as parent class, you need to determine whether the new concept belongs to the domain ontology or should be added at application level (see orange box).
3. Research whether any other ASAM simulation standard has a similar concept at application level that is related to the new concept. These concepts may already be linked to the domain concept that you identified in the previous step.
   1. If the answer is NO, your concept belongs to the application level. A new concept at application level shall be created. This concept shall be a subclass of the domain concept selected as suitable parent.
   2. If the answer is YES, proceed with step 4.
4. Research whether your concept and the related application concepts that you identified in the previous step are fully equivalent.
   1. If the answer is YES, the concepts from the different ASAM standards shall be harmonized and incorporated as a new concept at domain level. To start this process, submit a change request to the ASAM OpenXOntology group.
   2. If the answer is NO, proceed with step 5.
5. Decide whether your concept can be used as parent class for the identified application-level concept(s).
   1. If the answer is YES, your concept needs to be at domain level. Submit a corresponding change request to the ASAM OpenXOntology group.
   2. If the answer is NO, your concept needs to be harmonized with the other application-level concepts. Submit a corresponding change request to the ASAM OpenXOntology group.


#### 10.1.1. Examples


**Example 1**


An ASAM standard drafted the new concept *passenger car* and run the process:


1. Step 1: The project group examines the ASAM OpenXOntology specification and finds the class `Car` in the domain ontology. That means that the concept *passenger car* is mapped to the *car* concept at the domain level. No further steps are needed.


**Example 2**


An ASAM standard drafted the new concept *Segway* and run the process:


1. Step 1: The project group examines the ASAM OpenXOntology specification, but there is no direct equivalent domain concept for *Segway*. However, there are superordinate concepts, such as *Traffic participant*, *vehicle*, and *VRU*.
2. Step 2: The project group chooses the lowest possible domain concept that can be used as parent class. In this case either *vehicle* or *VRU*.
3. Step 3: The project group researches whether there are other application-level concepts that are similar to *Segway*. They find one concept called *airwheel X3*.
4. Step 4: The project group considers *Segway* as a superordinate concept that is needed at domain level. They submit a change request to the ASAM OpenXOntology group for harmonization.


### 10.2. Sample data journey in ASAM OpenX


#### <a id="top-aff48a9f-75c4-47ec-aff8-4f1f166c9e89"></a>10.2.1. Data journey with ASAM OpenXOntology and related OpenX standards


An underlying formal representation of the taxonomy for OpenX standards has many advantages, as described in [the chapter on the motivation to create an ontology for ASAM](02-introduction.md#sec-34887793-183b-486a-8fc7-412aa6f35482). ASAM OpenXOntology can also further enrich existing use cases that leverage ASAM OpenX standards. This section demonstrates various examples of such enriched workflows compiled into a Minimum Working Product (MWP).


> **NOTE**: These are highly simplified examples that use a small subset of ASAM OpenXOntology. Currently, the full ASAM OpenXOntology does not support inference or reasoning.


> **IMPORTANT**: The content of the data journey is non-normative.


A data journey was defined to show how ASAM OpenXOntology helps to connect all areas of the scenario-based testing workflow. The data journey comprises five phases, starting with labeling sensor data and ending with checking a simulated scenario against an operational domain design.

<a id="data_journey_in_openx_standards"></a>![data journey openx](figures/figure-010.png)

*Figure 10. Phases of the data journey in the OpenX standard framework*


[Figure 10](#data_journey_in_openx_standards) shows the position of the MWP phases in the standardized workflow based on the OpenX standards.


The data journey comprises the following phases:


1. Label sensor data with OpenLABEL annotations, see [phase 1 of the data journey: Label sensor data](#top-eb48c732-dfb3-4a85-97e2-b82f983bcae6).
2. Check the data with a semantic application and infer knowledge, see [phase 2 of the data journey: Check data and infer knowledge](#top-187f7be8-9efa-464a-a68b-df563002fd1f).
3. Generate scenario details and export OpenSCENARIO 1.1.1 and OpenDRIVE files, see [phase 3 of the data journey: Detail the scenario](#top-53a49f78-ea35-4f90-800a-c704a9c766b3).
4. Simulate the scenario, see [phase 4 of the data journey: Simulate the scenario](#top-620fe807-80f8-443b-9112-991f159ac177).
5. Check the OSI stream against an ODD, see [phase 5 of the data journey: Check against ODD](#top-b79d59b6-4c9e-4683-863f-e4f5e0fe8188).

<a id="data_journey_through_openx"></a>![userJourneyOverview](figures/figure-011.png)

*Figure 11. Data journey through the OpenX standards*


[Figure 11](#data_journey_through_openx) shows a detailed overview of the journey.


**TBox used for the data journey**


ASAM OpenXOntology provides the TBox for generating ontology-based scenario descriptions and other data.

<a id="fig-tbox-datajourney"></a>![Tbox mwp](figures/figure-012.png)

*Figure 12. TBox for the data journey*


[Figure 12](#fig-tbox-datajourney) shows the ontology classes in the data journey.


The TBox contains a subset of the classes from the core, domain, and application levels of OpenXOntology, as described in [Architectural overview](07-architecture-of-asam-openxontology.md#top-42f20991-a7e1-45ac-9cb2-ab569d6eb0dd).


#### <a id="top-eb48c732-dfb3-4a85-97e2-b82f983bcae6"></a>10.2.2. Phase 1 of the data journey: Label sensor data


In phase 1, sensor data is processed to generate OpenLABEL annotations for the physical objects detected in the sensor data, such as vehicles, lanes, and lane dividers. Annotations are first generated by a tool and second by a human annotator.


The input sensor data can be of different types, such as video footage or images.


The data journey uses the following traffic situation as an example:


- The situation occurs on a two-lanes road in the city on a sunny day.
- An ego vehicle (yellow) drives parallel to an ambulance and a red car. The ambulance and the red car drive on the second lane.
- Both the ambulance and the red car pass the ego vehicle.
- The ego vehicle changes to the right lane and drives behind ambulance and red car.


The following figures show the start and end scenes of the traffic situation.

<a id="fig-start-scene-traffic-situation"></a>![mwp example start v3](figures/figure-013.png)

*Figure 13. Start scene of the traffic situation*

<a id="fig-middle-scene-traffic-situation"></a>![mwp example passing](figures/figure-014.png)

*Figure 14. Traffic situation during the passing event*

<a id="fig-end-scene-traffic-situation"></a>![mwp example end v3](figures/figure-015.png)

*Figure 15. End scene of the traffic situation*


##### Steps in phase 1


1. A label annotation software processes the sensor data and identifies the traffic participants, the involved road infrastructure, and the environmental conditions.
2. The label annotation software creates object labels using OpenLABEL syntax. OpenXOntology provides descriptions for the terms in the OpenLABEL syntax.
3. The label annotation software stores the labels in JSON files.
4. The OpenLABEL-formatted JSON files are converted to OWL triples, which are grounded in OpenXOntology. This step usually requires the addition of individuals and relationships because the label annotation software cannot detect all of the information required to describe the full situation. Currently, this must be done manually. To assist the human annotator, an ABox editing tool, such as EKOSS, can be used.

   In particular, for `WholeLifeFunctionalSystem` such as `Vehicle` that change their states over the time duration of interest, temporal parts of those `WholeLifeFunctionalSystem` shall be created as members of the class `FunctionalSystemState`. For example, `egoCar0` begins in one lane and later moves to the other lane. To represent this, the annotator creates three `FunctionalSystemState`:

   - `egoCar0_0` is the temporal part of the `egoCar0` that is in `lane1`
   - `egoCar0_1` is the temporal part of the `egoCar0` that is changing lanes
   - `egoCar0_0` is the temporal part of the `egoCar0` that is in `lane2`.

     The annotator specifies the beginning and ending for each of the `FunctionalSystemState` as one of the `Event` marking important points of time, such as the start or end of one of the `ActivityState`.

     <a id="interactions_scenario_components"></a>![scenario events activities](figures/figure-016.png)

     *Figure 16. Interactions of scenario components*

     [Figure 16](#interactions_scenario_components) shows the interactions of the `Event`, `ActivityState`, and `FunctionalSystemState`.
5. The label annotator stores the enriched descriptions as an OWL file. This OWL file represents a complete ABox expressing the road traffic situation.


> **NOTE**: In this phase, only basic consistency checks are conducted on the annotation information that is generated.


##### Output example


*Data in JSON files used to create OWL triples. The example shows the statements about the lanes that are part of a road.*

```json
    "objects": {
      "9": {
        "name": "Lane1",
        "type": "Lane",
        "object_data": "{...}",
        "object_data_pointers": "{...}"
        }
      }
      "10": {
        "name": "Lane2",
        "type": "Lane",
        "object_data": "{...}",
        "object_data_pointers": "{...}"
      }
      "11": {
        "name": "Road1",
        "type": "Road",
        "object_data": "{...}",
        "object_data_pointers": "{...}"
      }

    "relations": {
      "0": {
        "name": "",
        "type": "partOf",
        "rdf_subjects": [
          {
            "uid": "9",
            "type": "object"
          }
        ]
        "rdf_objects": [
          {
            "uid": "11",
            "type": "object"
          }
        ]
      }
    }
```


*Extract from the enriched OWL file, road definition with lanes*

```xml
<owl:NamedIndividual rdf:about="ABoxMWP#road1">
    <rdf:type rdf:resource="Domain#Road"/>
    <core:hasPart rdf:resource="ABoxMWP#lane1"/>
    <core:hasPart rdf:resource="ABoxMWP#lane2"/>
    <domain:hasNumberOfLanes rdf:datatype="integer">2</domain:hasNumberOfLanes>
</owl:NamedIndividual>
```


*Extract from the enriched OWL file, definition of `lane1` and connections to lane dividers*

```xml
<owl:NamedIndividual rdf:about="ABoxMWP#lane1">
    <rdf:type rdf:resource="Domain#Lane"/>
    <rdf:type>
        <owl:Restriction>
            <owl:onProperty rdf:resource="Core#connectedTo"/>
            <owl:maxQualifiedCardinality
                    rdf:datatype="nonNegativeInteger">2</owl:maxQualifiedCardinality>
            <owl:onClass rdf:resource="Domain#LaneDivider"/>
        </owl:Restriction>
    </rdf:type>
    <domain:connectedTo rdf:resource="ABoxMWP#laneDiv1"/>
    <domain:connectedTo rdf:resource="ABoxMWP#laneDiv2"/>
    <domain:objectOf rdf:resource="ABoxMWP#drivingStraight0_0"/>
</owl:NamedIndividual>
```


##### Role of OpenXOntology


OpenXOntology provides the TBox, meaning the terminological component for labeling the input data in the automatic processing step and enriching the labeling in the manual annotation step. For example, OpenXOntology provides the base classes and definitions for the physical objects to be labeled, such as `Lane`.


As for other ASAM standards, OpenLABEL is used in this phase.


#### <a id="top-187f7be8-9efa-464a-a68b-df563002fd1f"></a>10.2.3. Phase 2 of the data journey: Check data and infer knowledge


In phase 2, a semantic application parses and checks the triples created in phase 1 in order to infer new knowledge and identify semantic conflicts.


The input for phase 2 is the ABox generated in phase 1 and stored as OWL file. This ABox represents a functional scenario and contains the assertions on the identified traffic objects and road traffic situation.


##### Steps in phase 2


1. A reasoner parses the data in the existing ABox and infers additional individuals and relationships from the ABox, based on OpenXOntology. The new data is added to the OWL file, resulting in an enriched OWL file.
   - In the example scenario, the RDF triples generated in phase 1 contain the information that lane 1 and lane 2 are both connected to lane divider 2, but only lane 1 is connected to lane divider 1. Knowing that lane divider 1 is the center lane divider and the traffic drives on the right side of the road, the reasoner can infer that lane 2 must be located to the right of lane 1.
   - For this inference, SWRL rules need to be used. Specifically, the following rule is used to identify the positioning of neighboring lanes belonging to the same road: ` domain:Road(?w) ^ domain:Lane(?x) ^ domain:Lane(?y) ^ core:hasPart(?w, ?x) ^ core:hasPart(?w, ?y) ^ differentFrom(?x, ?y) ^ domain:LaneDivider(?z0) ^ domain:SolidLine(?z1) ^ domain:connectedTo(?x, ?z0) ^ domain:connectedTo(?y, ?z0) ^ domain:connectedTo(?x, ?z1) → domain:RightOf(?x, ?y)`
   - For the sample scenario, the HermiT reasoner is used.
2. A reasoner checks the OWL file for semantic conflicts. The ontology gives logical and rule-based constraints on the concepts it defines. These constraints can be used to detect semantic conflicts in a description of a situation or scenario. If the reasoner identifies a conflict, it outputs an explanation of why the conflict has occurred, for example, which rules and logical characteristics were found to be in conflict. A human user can use that information to decide how to solve the conflicts.
   - In the example scenario, the OWL file generated in phase 1 contains incorrect information about the passing event. The ABox contains the assertion that `vehicle2_2` passes `egoCar0_2`, which is in conflict with the assertion that `egoCar0_2` is behind `vehicle2_2`:

     ```xml
     <owl:NamedIndividual rdf:about="AboxMWP#pass2to0">
         <rdf:type rdf:resource="ApplicationOSC#PassingEvents"/>
         <domain:hasObject rdf:resource="AboxMWP#egoCar0_2"/>
         <domain:hasSubject rdf:resource="AboxMWP#vehicle2_2"/>
     </owl:NamedIndividual>
     ```
   - A logical reasoner such as HermiT can provide information about what assertions may be contributing to this semantic conflict as shown in [Figure 17](#inconsistent_ontology_hermit).

     <a id="inconsistent_ontology_hermit"></a>![mwp box2 hermit](figures/figure-017.png)

     *Figure 17. Example of information provided by a logical reasoner about a semantic conflict*
   - In this data journey, the human user could resolve this semantic conflict by switching the `hasObject` and `hasSubject` individuals or removing the assertion about the passing event completely.
3. Once the human user has resolved the semantic conflicts, the reasoner application stores the results in an OWL file.


The output data of this phase is a functional scenario that is described in OWL.


##### Output examples


The reasoner adds a triple to the definition of lane 1 in the ABox for the position of lane 1 to the right of lane 2.


The logical reasoner also adds other inferences, such as the membership of lane 1 to the upper level classes `RoadTopologyAndTrafficInfrastructure` and `FunctionalSystemState` and the fact that because road 1 has part lane 1, lane 1 is part of road 1.


```xml
<owl:NamedIndividual rdf:about="AboxMWP#lane1">
    <rdf:type rdf:resource="Domain#Lane"/>
    <rdf:type rdf:resource="Domain#RoadTopologyAndTrafficInfrastructure"/>
    <rdf:type rdf:resource="Domain#FunctionalSystemState"/>
    <rdf:type>
        <owl:Restriction>
            <owl:onProperty rdf:resource="Domain#connectedTo"/>
            <owl:maxQualifiedCardinality
                    rdf:datatype="nonNegativeInteger">2</owl:maxQualifiedCardinality>
            <owl:onClass rdf:resource="Domain#LaneDivider"/>
        </owl:Restriction>
    </rdf:type>
    <domain:connectedTo rdf:resource="AboxMWP#laneDiv1"/>
    <domain:connectedTo rdf:resource="AboxMWP#laneDiv2"/>
    <core:isPartOf rdf:resource="AboxMWP#road1"/>
    <domain:isRightOf rdf:resource="AboxMWP#lane2"/>
    <domain:objectOf rdf:resource="AboxMWP#drivingStraight0_0"/>
</owl:NamedIndividual>
```


##### Role of OpenXOntology


The TBox and the SWRL rules of OpenXOntology are used to check the ABox for conflicts and infer new individuals and relationships. The resulting OWL file is more comprehensive and semantically correct.


#### <a id="top-53a49f78-ea35-4f90-800a-c704a9c766b3"></a>10.2.4. Phase 3 of the data journey: Detail the scenario


Phase 3 details the functional scenario to a logical scenario and then to a concrete scenario. To detail a functional scenario to a logical scenario, parameters and parameter ranges have to be defined in a first step. In a second step, constraints between these parameters have to be identified to guarantee meaningful scenarios. Afterwards, this logical scenario can be used as a basis to set parameter values and generate the ASAM OpenDRIVE and ASAM OpenSCENARIO 1.1.1 files for the corresponding concrete scenario.


The input data of phase 3 is the functional scenario generated in phase 2 and stored as OWL file.

<a id="fig-overview-phase3"></a>![mwp example box3 overview](figures/figure-018.png)

*Figure 18. Overview of phase 3 and how it relates to phases 1 and 2*


[Figure 18](#fig-overview-phase3) provides an overview of phases 1, 2, 3 and how they interact with each other.


##### Steps in phase 3


**1. Define parameters and parameter ranges**


In this step, a suitable computer program, for example, a python module working with ASAM OpenXOntology, identifies the parameter space for the scenario elements described in the functional scenario and adds the parameters to the OWL file (ABox).


The generation of the data formats for simulation, for example ASAM OpenDRIVE or ASAM OpenSCENARIO 1.1.1, requires that the parameters and their relations are defined in the ABox. ASAM OpenXOntology can be used to specify parameters for each class.


For example, in the MWP scenario, there are three traffic participants of the class `Vehicle`: `egoCar0`, `vehicle1`, and `vehicle2`. To generate ASAM OpenSCENARIO 1.1.1 data, the velocity of each vehicle must be known.


> **NOTE**: The definitions of the core ontology require that a physical object, such as a vehicle, shall be divided into temporal parts called *states* if the object has more than one value for a particular state parameter, for example velocity, over the time period of interest. Each state shall have a single parameter value. Following this modelling approach, ASAM OpenXOntology requires that every individual that is a member of the class `WholeLifeFunctionalSystem`, including `FunctionalSystemState`, shall have a maximum of one value for a particular state parameter, such as velocity.


For example, the `egoCar0` is divided into three states:


- `egoCar0_0` for the temporal part that is driving initially.
- `egoCar0_1` for the temporal part that slows down before changing lanes.
- `egoCar0_2` for the temporal part that resumes the previous cruising speed.


```xml
<owl:Class rdf:about="Core#WholeLifeFunctionalSystem">
  <rdfs:subClassOf>
    <owl:Restriction>
      <owl:onProperty rdf:resource="Parameters#hasParameter"/>
      <owl:maxQualifiedCardinality rdf:datatype="nonNegativeInteger">1
        </owl:maxQualifiedCardinality>
      <owl:onClass rdf:resource="Parameters#Velocity"/>
    </owl:Restriction>
  </rdfs:subClassOf>
</owl:Class>
```


In addition, domain and application ontologies may contain further restrictions on the classes defined there. For example, the following definition restricts the maximum velocity that is allowable for an ambulance to 40 m/s.


The first axiom states that ambulances shall have at least one `AmbulanceVelocity`. Because `Ambulances` is a subclass of `WholeLifeFunctionalSystem`, it is defined that ambulances shall have a maximum of 1 `Velocity`, and because `AmbulanceVelocity` is a subclass of `Velocity`, it is defined that ambulances shall only have `AmbulanceVelocity` as their velocity.


```xml
<owl:Class rdf:about="ApplicationOL#Ambulances">
    <rdfs:subClassOf rdf:resource="Domain#Vehicle"/>
    <rdfs:subClassOf>
        <owl:Restriction>
            <owl:onProperty rdf:resource="Parameters#hasParameter"/>
            <owl:someValuesFrom rdf:resource="ApplicationOL#AmbulanceVelocity"/>
        </owl:Restriction>
    </rdfs:subClassOf>
</owl:Class>
```


The following axiom states that every individual that is an `AmbulanceVelocity` shall be less than the individual called `AmbulanceVelocityMax`:


```xml
<owl:Class rdf:about="ApplicationOL#AmbulanceVelocity">
    <rdfs:subClassOf rdf:resource="Parameters#Velocity"/>
    <rdfs:subClassOf>
      <owl:Restriction>
        <owl:onProperty rdf:resource="#lessThan" />
        <owl:hasValue rdf:resource="#AmbulanceVelocityMax" />
      </owl:Restriction>
    </rdfs:subClassOf>
</owl:Class>
```


Finally, the following axiom states that `AmbulanceVelocityMax` is a member of `AmbulanceVelocity` that has a maximum parameter value of 40.0. For this example, it is assumed that all parameters are given in SI units, but units may be added to the TBox as required.


```xml
<owl:NamedIndividual rdf:about="AboxMWP#AmbulanceVelocityMax">
    <rdf:type rdf:resource="Parameters#Velocity"/>
    <parameters:hasParameterValueMax rdf:datatype="float">40.0</asam:hasParameterValueMax>
</owl:NamedIndividual>
```


Based on this information in the TBox, the application automatically extends the ABox by adding a new individual for each parameter to be specified, together with the required relations to other individuals in the functional scenario level ABox. The following code sample shows the individual that is added to describe the velocity of the `egoCar0_0`.


```xml
<owl:NamedIndividual rdf:about="AboxMWP#egoCar0_0">
    <rdf:type rdf:resource="Core#FunctionalSystemState"/>
    <core:hasBeginning rdf:resource="AboxMWP#scenarioStart"/>
    <core:hasEnding rdf:resource="AboxMWP#pass1to0"/>
    <parameters:hasParameter rdf:resource="AboxMWP#egoCar0_0velocity"/>
    <core:isTemporalPartOf rdf:resource="AboxMWP#egoCar0"/>
</owl:NamedIndividual>
```


**2. Identify parameter constraints**


In this step, the application identifies additional constraints on each parameter based on ASAM OpenXOntology. The application adds the parameter constraints to the OWL file. The OWL file containing both parameters and parameter constraints represents a basic description of a logical scenario.


To ensure that the scenario remains valid when parameters and parameter values are specified in detail, parameter constraints need to be considered. These constraints shall be specified in the TBox and may be described by SWRL rules.


In the MWP scenario, each vehicle has a velocity parameter. However, the values for the velocities are sometimes constrained by other scenario elements, such as `PassingEvents`. In the example scenario, `vehicle1` and `vehicle2` pass `egoCar0`. Consequently, the velocity of `vehicle1` and `vehicle2` must be higher than the velocity of `egoCar0`. The following SWRL rule guarantees that the subject vehicle of a passing event must have a velocity that is greater than the object of the passing event.


*SWRL rule:*

```
ApplicationOSC:PassingEvents(?pe) ^ parameters:hasSubject(?pe, ?sub) ^ parameters:hasParameter(?sub, ?subVel) ^ parameters:Velocity(?subVel) ^ domain:hasObject(?pe, ?obj) ^ parameters:hasParameter(?obj, ?objVel) ^ parameters:Velocity(?objVel) -> parameters:greaterThan(?subVel, ?objVel)
```


The outcome of applying this rule to the ABox in the example is as follows:


```xml
<owl:NamedIndividual rdf:about="AboxMWP#egoCar0_1velocity">
    <rdf:type rdf:resource="Parameters#Velocity"/>
    <parameters:lessThan rdf:resource="AboxMWP#vehicle1_1velocity"/>
</owl:NamedIndividual>
```


**3. Scenario concretization and export**


In this step, a human scenario editor uses an appropriate application, for example, a python module, to define a discrete value for each parameter in the logical scenario. The tool supports the human editor by monitoring whether all parameter constraints are met.


After setting all parameter values, a suitable computer program, for example, a python module, converts the concrete scenario into a data format that can be used for simulation: ASAM OpenDRIVE and ASAM OpenSCENARIO 1.1.1. The resulting files represent standardized scenario descriptions (ASAM OpenSCENARIO 1.1.1) and road network definitions (ASAM OpenDRIVE).


##### Output example


In phase 3, the files that can be used for simulation (ASAM OpenDRIVE and ASAM OpenSCENARIO 1.1.1) are generated.


In this snippet, the initial velocity of vehicle_1 is set.


```xml
<Private entityRef="vehicle_1">
	<PrivateAction>
		<LongitudinalAction>
			<SpeedAction>
				<SpeedActionDynamics dynamicsDimension="time" dynamicsShape="step" value="0.0"/>
				<SpeedActionTarget>
					<AbsoluteTargetSpeed value="16.6666666667"/>
				</SpeedActionTarget>
			</SpeedAction>
		</LongitudinalAction>
	</PrivateAction>
</Private>
```


##### Role of ASAM OpenXOntology


ASAM OpenXOntology is used as a basis to specify the parameters for detailing the functional scenario. The explicit specification of parameters and constraints ensures consistent assumptions throughout the development process.


As other ASAM standards, ASAM OpenDRIVE and ASAM OpenSCENARIO 1.1.1 are used.


#### <a id="top-620fe807-80f8-443b-9112-991f159ac177"></a>10.2.5. Phase 4 of the data journey: Simulate the scenario


In phase 4, the ASAM OpenDRIVE and ASAM OpenSCENARIO 1.1.1 data generated in phase 3 are executed within an environment simulator. ASAM OSI ground truth is generated from the simulator.


A environment simulator creates the ground truth, which contains the object list. This object list is compatible with ISO 23150 and is communicated to the sensor view via an ASAM OSI protobuf message. Currently, the protobuf message is converted to an ASAM OSI trace file.


##### Output example

<a id="fig-box4-output-example"></a>![Box2 example main v2 main](figures/figure-019.gif)

*Figure 19. Animated traffic simulator results*


##### Role of ASAM OpenXOntology


- ASAM OpenXOntology is used to tag the object list within the ASAM OSI ground-truth trace file. It can further be used to tag the actions of each traffic participants that are present within the ground truth.
- ASAM OpenXOntology provides the TBox for such tagging mechanism with common logical definitions and structure. An example of a logical definition is the following:

  The ontology classifies *lane divider* from the object list as static, non-changing object. Hence, ASAM OSI could choose to not update the lane divider frequently.
- ASAM OpenXOntology will be a common basis for ASAM OpenLABEL and ASAM OpenSCENARIO 1.1.1. The subsequent phase 5, that is ASAMODD checking, also requires that the parameter spaces associated with ASAM OpenSCENARIO 1.1.1, ASAM OpenLABEL, ASAM OSI, and ASAMODD are harmonized. For example, if ASAM OSI has a smaller parameter space than ASAM OpenSCENARIO 1.1.1 for operational domain design related parameters, this simulation environment has an incomplete coverage.
- Optionally, if ASAM OSI can write ground-truth trace files in ASAM OpenLABEL format then it can be useful to compare scene-by-scene simulation execution results with ground-truth data from real-word driving.


#### <a id="top-b79d59b6-4c9e-4683-863f-e4f5e0fe8188"></a>10.2.6. Phase 5 of the data journey: Check against ASAMODD


Phase 5 checks the concrete scenario generated in phase 3 for validity against an operational design domain, verifying that the scenario conditions are covered by the operational design domain.


The inputs for this phase are the ASAM OSI stream data from phase 4 together with the ASAM OpenDRIVE and ASAM OpenSCENARIO 1.1.1 files generated in phase 3.


##### Steps in phase 5

<a id="phase5_overview"></a>![mwp box5 flowchart](figures/figure-020.png)

*Figure 20. Overview of phase 5*


[Figure 20](#phase5_overview) shows the steps in phase 5.


**1. Receiving ASAM OSI ground-truth and converting into OWL format**


- The ground-truth data is received from phase 4. It contains the road information, including lanes, traffic participants, and environment conditions with the associated elements.
- A python module filters the ground-truth data and outputs another ground-truth file that only contains domain elements.
- Another python module converts the filtered ground-truth into OWL format using the ASAM OpenXOntology TBox: this corresponds to ABox1 in [Figure 20](#phase5_overview).
- The role of ASAM OpenXOntology is to provide the TBox to generate the ABox which contains only the domain elements used in the operational design domain.


**2. Parsing and converting ASAMODD specification into OWL format**


- Example of the ASAMODD specification:

  ```
  ... UNSUITABLE InducedRoadSurfaceCondition WHEN Icy ...
  ```
- A human expert or a python module parses the values in the ASAMODD specification.
- A python module converts the parsing output into an OWL representation using the ASAM OpenXOntology TBox. This corresponds to ABox2 in in [Figure 20](#phase5_overview).
- The role of ASAM OpenXOntology is to provide the TBox to generate the ABox.


**3. Performing inference on ABox1 and adding additional information**


- A semantic reasoner performs inference on the OWL file generated from the filtered ground-truth data (ABox 1 in the figure) in order to add missing information.
- In this demonstration box, the goal of the reasoner is to infer `InducedRoadSurfaceCondition` based on `Precipitation` and `Temperature`. That is why the following three SWRL rules can be constrcuted:
  - Rule 1: Infer that when temperature is below zero and when precipitation is above zero, the induced road surface condition will be icy road

    ```
    InducedRoadSurfaceConditions(?x) ^ RainfallCondition(?r) ^ precipitationIntensity(?p) ^ has_property(?r, ?p) ^ has_real_value(?p, ?pvalue) ^ temperature(?t)^ has_real_value(?t, ?tvalue) ^ swrlb:lessThan(?tvalue, 0.0) ^ swrlb:greaterThan(?pvalue, 0.0)  -> IcyRoadCondition(?x)
    ```
  - Rule 2: Infer that when temperature is above zero and when precipitation is above zero, the induced road surface condition will be wet road

    ```
    InducedRoadSurfaceConditions(?x) ^ RainfallCondition(?r) ^ precipitationIntensity(?p) ^ has_property(?r, ?p) ^ has_real_value(?p, ?pvalue) ^ temperature(?t)^ has_real_value(?t, ?tvalue) ^ swrlb:greaterThan(?tvalue, 0.0) ^ swrlb:greaterThan(?pvalue, 0.0)  -> WetRoadCondition(?x)
    ```
  - Rule 3: Infer that when precipitation is equal to zero, the induced road surface condition will be dry road

    ```
    InducedRoadSurfaceConditions(?x) ^ RainfallCondition(?r) ^ precipitationIntensity(?p) ^ has_property(?r, ?p) ^ has_real_value(?p, ?pvalue) ^ swrlb:equal(?pvalue, 0.0)  -> DryRoadCondition(?x)
    ```
- Example of rule-based inference on ground-truth data:

  Input from ASAM OSI ground-truth:

  ```
  {...​ "Temperature": "265",​
        "EnvironmentalConditions": {
                                    {​"Precipitation": “Light",​ ...​ }
                                                                   } } ...
  ```
- Based on the specification that the temperature is "265" (in 'Kelvin' unit which corresponding to -8.15 degree C) and that the precipitation is "Light", the semantic tool could infer based on the SWRL rules that the `InducedRoadSurfaceCondition` is `IcyRoadCondition`. This `IcyRoadCondition` condition is an additional ground-truth.
- The role of ASAM OpenXOntology is to enable a semantic reasoner to infer additional information about the ground-truth data.


**4. Checking whether the ASAM OSI ground-truth data is covered by the operational design domain**


- A python module checks the operational design domain every time a new ASAM OSI ground-truth is received during runtime to determine whether the vehicle is within or outside the operational design domain.
- There are two ways to achieve this comparison. In the first, a python module executes the content of ABox2 as a SPARQL query against ABox1. In the second, a python module consolidates ABox1 and ABox2 into one single file. For each individual in ABox1 that must match a particular individual in ABox2, the python module adds a `sameAs` relation. Then the python module uses a semantic reasoner to check for semantic conflicts causes by making the pairs of individuals from each ABox the same. If a semantic conflict occurs between a pair of individuals, then for the ASAMODD attribute represented by the individuals, the current ASAM OSI ground-truth is outside ASAMODD.
- The role of ASAM OpenXOntology is to enable a semantic reasoner to infer additional information required to determine whether the ASAM OSI ground-truth is covered by the ASAMODD.
