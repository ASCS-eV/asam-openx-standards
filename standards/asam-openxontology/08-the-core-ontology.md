# ASAM OpenXOntology 1.0.0 Concept — 8. The core ontology

- **Source**: ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

## 8. The core ontology


### <a id="top-9d59cec0-6a98-4741-9a35-b009b63f3285"></a>8.1. HQDM as the basis for the core ontology


ASAM OpenXOntology uses a well-proven architecture that supports semantic interoperability of ontologies: the division into top-level ontology (TLO), domain ontology, and application ontology.


The top-level ontology comprises classes for general concepts, such as physical objects, activities, and events, that are common across all domains. Each domain concept of ASAM OpenXOntology, for example, vehicle, scenario, and traffic participants, is based on one or more top-level level concept. The core ontology of ASAM OpenXOntology represents the top-level ontology.


ASAM OpenXOntology uses HQDM, the High-Quality Data Models Framework, as core ontology. HQDM represents a four-dimensional top-level ontology that is based on ISO 15926 [[21](11-bibliography.md#iso15926)].


#### 8.1.1. Use of HQDM in ASAM OpenXOntology


The ASAM OpenXOntology core classes and relationships use the HQDM data model [[22](11-bibliography.md#hqdm)]. They represent a selection of HQDM elements that are required as a foundation for the concepts of the traffic domain that ASAM OpenXOntology represents. That means that HQDM is not fully included in ASAM OpenXOntology. Rather, selected HQDM concepts are used to model underlying concepts for the traffic domain, such as physical objects, events, activities, and states.


#### 8.1.2. Set-based approach of HQDM


HQDM uses a set-based approach to ontology modeling, which means that classes are defined by their extension over a set of actual individuals. This allows for the use of set-based logical inference, for example, by first-order logic. In HQDM, everything is one of these:


- Something that exists in time and space, like a vehicle. These are called *spatio-temporal extents*.
- A set or tuple that groups things, like the ordered pair of one vehicle that is in front of another. These are called *abstract objects*.


HQDM does not use attributes to describe characteristics. Instead, all characteristics, specifications, and state variables that need to be represented in the ontology are represented using sets or tuples. That means that characteristics are defined as membership to sets. The characteristic “My car is red” means that the individual “My car” is a member of the set of all red things.


The actual sets are not defined in the ABox, but will be defined in the TBox as instances of the abstract object classes that ASAM OpenXOntology provides in the core ontology, for example, `Set`. HQDM uses multiple inheritance, so an individual can be part of more than one set.

<a id="fig-hqdm-sets"></a>![Sample sets for cars](figures/figure-006.svg)

*Figure 6. Sample sets for cars*


[Figure 6](#fig-hqdm-sets) shows the set-based approach of HQDM. It shows sets for cars, things with a specific color, and things with doors. All individuals, that is, car1, car2, and car3, belong to several sets. car1, for example, has 4 doors and is red. Because of these characteristics, it belongs to the sets `Cars`, `Red Things`, and `Things with 4 doors`.


### <a id="top-cdaa328b-cf76-4153-9f9e-676832398dfd"></a>8.2. Overview of the core classes


The ASAM OpenXOntology core classes and relationships use the HQDM data model. They represent a selection of HQDM elements that are required as a foundation for the concepts of the traffic domain that ASAM OpenXOntology represents.


All things modeled in ASAM OpenXOntology are divided into 2 fundamental concepts: spatio-temporal extents and abstract objects.


**Spatio-temporal extents**


Spatio-temporal extents are things that exist in space and time. They represent the reality, meaning the things that exist in the domain of road traffic. They are represented by the core class `SpatioTemporalExtent`, which includes the following concepts:


- Physical objects: cars, roads, clouds, signs, buildings, people, engines, rain drops, etc.
- Activities: moving, changing state, communicating, and weather phenomena like rain, snow, and wind.
- Events: everything that occurs in an instance, such as the beginning or ending of an activity.
- Periods of time the entire universe over a finite time.
- Possible worlds: mechanism that HQDM uses to handle logical modality.


**Abstract objects**


Abstract objects are things that do not exist in space and time. They reflect our understanding of the real things. Abstract objects are represented by the core class `AbstractObjects`.


Abstract objects include:


- Sets: A group of things, which can both spatio-temporal extents, sets, and/or tuples. Used to represent types or kind of things, for example, by common characteristics of set members.
- Tuples: An ordered group of things (usually two), which may be spatio-temporal extents, sets, and/or tuples. Used to represent relationships, meaning the way that the first thing is related to the second, and so on. Tuples containing two things are most common and represent binary relationships between the two things, for example, that the first thing is a part of the second thing.


**Related topics**


- [Spatio-temporal extents as 4D representation of things](#top-4872f8f3-edc5-4c3e-bf13-5a8a2a0c6ffd)
- [Abstract objects](#top-7d317427-31b8-4427-9086-ac71689082e0)


#### <a id="top-4872f8f3-edc5-4c3e-bf13-5a8a2a0c6ffd"></a>8.2.1. Spatio-temporal extents as 4D representation of things


In HQDM, all things that exist in space and time are extended in four dimensions: three spatial and one temporal. ASAM OpenXOntology uses the class `SpatioTemporalExtent` to represent those things. This core class subsumes all other classes of actual things.


All spatio-temporal extents have a start event and an end event. An example is a vehicle whose lifetime starts when its manufacturing is complete and ends when the vehicle is dismantled.


There are two kinds of spatio-temporal extents: states and events.


**OWL definition of SpatioTemporalExtent**


The following model provides an overview of SpatioTemporalExtent:

![Diagram](figures/image-001.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | SpatioTemporalExtent |
| IRI | [http://ontology.asam.net/ontologies/Core#SpatioTemporalExtent](http://ontology.asam.net/ontologies/Core#SpatioTemporalExtent) |
| Subclass of | CoreConcepts |
| Restriction | partOfPossibleWorld **some** PossibleWorld |
| Restriction | memberOf **only** SetOfSpatioTemporalExtents |
| Restriction | hasBeginning **exactly** **1** Event |
| Restriction | hasEnding **exactly** **1** Event |
| Comments | DEF: A thing that exists in time and space, meaning in four dimensions. Each spatio-temporal extent has a start event and an end event. |
| EXAMPLES: not applicable. | USAGE: This class will generally not be used directly in the OpenX domain. |


**Related topics**


- [Events](#top-7978c027-c2a6-47ba-9970-dce42fddf509)
- [States and temporal parts of things](#top-310402a0-5608-4224-a4f9-4c5d352703e6)
- [The state concepts of ASAM OpenXOntology](#top-41d361fe-311c-4269-a508-1b8faf2f5c73)


#### <a id="top-7978c027-c2a6-47ba-9970-dce42fddf509"></a>8.2.2. Events


Events are spatio-temporal extents with a time extension of zero, but with an extension in space. Events are represented by the core class `Event`. Events describe something that occurs in an instance, such as the beginning or ending of an activity or the lifetime of a physical object.


An example of an event is the instant when a vehicle stops moving.


**OWL definition of Event**


The following model provides an overview of Event:

![Diagram](figures/image-002.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | Event |
| IRI | [http://ontology.asam.net/ontologies/Core#Event](http://ontology.asam.net/ontologies/Core#Event) |
| Subclass of | SpatioTemporalExtent |
| Restriction | memberOf **only** SetOfEvents |
| Disjoint with | State |
| Comments | DEF: A SpatioTemporalExtent with a time extension of zero, but with an extension in space. Events mark changes in states and are used for something instantaneous. |
| EXAMPLES: | USAGE: Use this class to specify the state and/or end of activities and temporal parts of physical objects. |


The subclass `PointInTime` is defined as an event that is the whole of space. Therefore, a `PointInTime` is the entire universe at an instant in time.


> **Example 2. Events**
>
> A particular time, such as 13:32 July 2, 2021, is a member of the class `PointInTime`.


> **NOTE**: A `PointInTime` can also be defined relative to another point in time, so the instant that occurs 5 seconds after a collision is also a `PointInTime`. This point in time covers the entire universe at that instant.


#### <a id="top-310402a0-5608-4224-a4f9-4c5d352703e6"></a>8.2.3. States and temporal parts of things


States are spatio-temporal extents with non-zero extension in both space and time. All things that have non-zero extension in space and time are states. This includes physical objects, such as vehicles, and activities, such as overtaking maneuvers.


A state may also represent a *temporal part* of a thing, meaning the thing over a particular time period. During that time period, the thing is characterized by a specific condition that does not change. Once the condition changes, a new temporal part is created. Thus, temporal parts are used to handle the identity of things through change. An example of a temporal part is a vehicle driving at 60 km/h on a specific road for 5 minutes.


> **Example 3. States and temporal parts of things**
>
> The vehicle `V1` is waiting at a red line and therefore not moving until some point in time, at which point it starts moving. The instant in time when the vehicle starts moving may be represented as event `t1`. ASAM OpenXOntology uses states to represent temporal parts of the vehicle `V1` for the event `t1`:
>
> - State `V1notmoving` is the temporal part of `V1` from its beginning to `t1`. The fact that it is not moving is asserted by making it a member of the set of all non-moving things.
> - State `V1moving` is the temporal part of `V1` from `t1` to its end. The fact that it is moving is asserted by making it a member of the set of all moving things.
>
> The event `t1` represents the boundary in time between the two temporal parts of `V1`.


#### <a id="top-41d361fe-311c-4269-a508-1b8faf2f5c73"></a>8.2.4. The state concepts of ASAM OpenXOntology


All things that have non-zero extension in space and time are states. The core class `State` provides multiple subclasses to model kinds of states, such as periods of time, physical objects, activities, and more.


**OWL definition of State**


The following model provides an overview of State:

![Diagram](figures/image-003.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | State |
| IRI | [http://ontology.asam.net/ontologies/Core#State](http://ontology.asam.net/ontologies/Core#State) |
| Subclass of | SpatioTemporalExtent |
| Restriction | temporalPartOf **some** WholeLifeIndividual |
| Restriction | memberOf **only** SetOfStates |
| Comments | DEF: A SpatioTemporalExtent with non-zero extension in both space and time. Used to describe, for example, the state of a vehicle, a person, or a manufactured system like a factory. States can apply to the whole life of a thing or represent temporal parts of a thing, |
| EXAMPLES: | USAGE: Use this class to describe the temporal part of a whole-life individual to which some property applies or to describe the temporal part of a whole-life individual that participates in an activity. |


The core ontology of ASAM OpenXOntology contains the following subclasses for `State`:


- `PeriodOfTime`: Analogous to `PointInTime` in `Event`, `PeriodOfTime` is a subclass of `State` that is the whole of space. Therefore, `PeriodOfTime` is the entire universe over a particular period of time. A particular time interval, such as June 21, 2011, is a member of the class `PeriodOfTime`.
  - `PossibleWorld`: A `PeriodOfTime` that covers all of time. Therefore, `PossibleWorld` is the entire universe for all of time. This is then the universe we live in. However, possible worlds may also represent different possible universes with pasts or futures that differ from the one we experience.

    This class shall be used to model modality, such as several possible planned futures. Example: a description could contain two possible worlds. The possible world where carA stopped at the pedestrian crossing and where carA did not stop.
- `PhysicalObjectState`: represents all physical objects, including temporal parts of physical objects.

  Examples of `PhysicalObjectState` include just about all tangible things that are modeled in ASAM OpenXOntology, such as vehicles, pedestrians, roads, and trees. The actual classes for these specific things, for example, for vehicles are created in the domain ontology as subclasses of the corresponding core ontology class.
- `SpatialLocation`: represents all spatio-temporal extents that have continuity of relative position. A `SpatialLocation` describes a position, an area, or a space that is important in a defined context. A `SpatialLocation` can be described in various ways, such as by topology, topography, or coordinates. Examples of `SpatialLocation` are the position of an object, a zoning area, or a country where certain traffic regulations apply.
- `ActivityState`: Represents activities that consists of their participants and cause some `Event`. Participants are individuals of `PhysicalObjectState` that participate in activities. The end event of an activity is caused by that activity, which implies that the activity describes some change between the start event and end event. That means that an activity describes what changes in a state over time. Examples of activities are lane changes, rain falling, and gathering of sensor information.
- `IntentionallyConstructedObjectState`: HQDM defines intentionally constructed objects as states that exist because of an act of will or agreement. That means that individuals of `IntentionallyConstructedObjectState` are constructed intentionally by one or more things that have intent, usually humans or robots. Examples of intentionally constructed objects are vehicles, roads, road regulations, and a plan to turn left.

  > **NOTE**: Because many physical objects and even activities are constructed by humans, those things are also members of the class `IntentionallyConstructedObjectState`.

  - `SociallyConstructedObjectState`: HQDM defines socially constructed objects as intentionally constructed objects that are necessarily constructed by agreement of or acceptance by many people in a social community. Examples of socially constructed objects are contracts, companies, and money.
  - `IntentionallyConstructedActivityState`: An activity that is also an `IntentionallyConstructedObjectState` and describes planned activities by single persons or intelligent devices.

    Examples are the changing of a signal state by a device in an intelligent transportation system and the plan of a driver to make a right turn at a junction.
  - `SociallyConstructedActivityState`: An activity that is also a `SociallyConstructedObjectState`. It describes planned activities by a group of persons or intelligent devices.

    Examples are planned activities between multiple people such as meetings and the coordination of multiple traffic signals in an intelligent transportation system.
- `WholeLifeIndividual`: HQDM differs between the whole life of things and temporal parts. Therefore, a whole-life individual represents the whole life of a particular thing, for example, of a physical object like a car.


**Related topics**


- [Temporal parts of things and the whole life of things](#top-8252a053-8674-4d47-a559-515592335677)
- [Physical objects](#top-bbd5cb94-fc2a-46e8-92fa-477c734f5f16)


#### <a id="top-8252a053-8674-4d47-a559-515592335677"></a>8.2.5. Temporal parts of things and the whole life of things


HQDM differs between the whole life of things and temporal parts.


**Whole-life individual**


A whole-life individual is a state that is not a temporal part of any other state that is of the same kind. Therefore, a whole-life individual represents the whole life of a particular thing, for example, of a physical object like a car or an activity like a car making a right turn.


To represent *whole-life individuals*, ASAM OpenXOntology uses the HQDM concept `WholeLifeIndividual`.


`PhysicalObjectState`, `ActivityState` and `IntentionallyConstructedObjectState` have corresponding `WholeLifeIndividual` subclasses: `WholeLifePhysicalObject`, `WholeLifeActivity`, `WholeLifeIntentionallyConstructedObject` and `WholeLifeSociallyConstructedObject`.


**OWL definition of WholeLifeIndividual**


The following model provides an overview of WholeLifeIndividual:

![Diagram](figures/image-004.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | WholeLifeIndividual |
| IRI | [http://ontology.asam.net/ontologies/Core#WholeLifeIndividual](http://ontology.asam.net/ontologies/Core#WholeLifeIndividual) |
| Subclass of | State |
| Comments | DEF: A State that is not a proper temporalPartOf any other individual of the same kind. |
| EXAMPLES: | USAGE: Use this class in combination with others to designate that a particular spatio-temporal extent is "its whole life" |


`WholeLifeIndividual` may be used in an ABox to indicate the thing that has states participating in various ways in a particular situation. An example is a truck that has a `State` of moving at 100 km/h on the motorway and a `State` of crashed into the side of the road.


**Temporal parts (states)**


During its lifetime, a whole-life physical object like a car takes part in different activities.


For each participation in an activity, ASAM OpenXOntology uses a member of the class `State` to model a *temporal part* that represents the thing during the activity or event.


Usually, in the traffic domain, a physical object of interest, such as a vehicle making a left turn, is almost always not the complete whole life individual. In most cases, those individuals should be modeled as members of the class `State`, rather than `WholeLifeIndividual`.


In the following, *physical object* is used in the context that anything is a `WholeLifePhysicalObject` and/or a `PhysicalObjectState`. *Activity* is used in the context that anything is a `WholeLifeActivity` and/or an `ActivityState`.


> **Example 4. Temporal parts**
>
> The individual that is the complete lifespan of a traffic sign from the instant it is manufactured to the instant that it is disassembled is a member of `WholeLifeIndividual`.
>
> It is not a temporal part of any other individual representing some temporal part of that traffic sign.
>
> On the other hand, the individual that is the traffic sign for the duration that it is installed on a particular intersection is a temporal part of the whole-life individual that does not include the manufacture of the sign at the factory and the shipping of the sign to the installation site. The second individual is modeled as a state.


#### <a id="top-11b26fa4-d3ff-4f3a-a7b7-d782ae62455a"></a>8.2.6. Interaction of events, physical objects, and activities


During its lifetime, a whole-life physical object, such as a vehicle, takes part in different activities. For each participation in an activity, ASAM OpenXOntology models a temporal part of the particular whole-life thing that represents the thing during the activity or event.


Example: The whole-life thing can be a specific car. The temporal part is this car making a left turn.


Temporal parts are represented by the class `State`. Temporal parts of whole-life physical objects that participate in activities are also members of the class `Participant`, which is a subclass of `State` > `PhysicalObjectState`.


When describing the dynamics of something like a car using a series of states, each state is related to the thing (usually a `WholeLifeIndividual`) by `temporalPartOf`. This makes it clear that those states are all temporal parts of the thing whose dynamics are being described.


The `participantOf` object property, which is a subproperty of `partOf`, is a relationship pair that indicates that the first thing in the pair is a temporal part of a whole-life object that is participating in the second thing in the pair, which is an activity. The subproperties of `participantOf` - `subjectOf` and `objectOf` - indicate whether the participant is the subject or object of the activity, respectively.


> **NOTE**: Unlike `temporalPartOf` and its subproperties `beginningOf` and `endingOf`, `participantOf` and its subproperties do not describe a temporal division, meaning the participants of an activity are not temporal parts of that activity.


> **Example 5. Example of physical objects, events, and activities**
>
> An example of the interaction of whole-life objects, temporal parts of physical objects, and activities is an overtaking maneuver on a motorway. This maneuver may be described in an OpenSCENARIO 1.1.1 file as `scenario0`.
>
> <a id="fig-scenario0"></a>![800](figures/figure-007.png)
>
> *Figure 7. Sample scenario*
>
> [Figure 7](#fig-scenario0) shows the maneuver.
>
> The maneuver is a member of `WholeLifeActivity`, and several members of `WholeLifePhysicalObjects` participate in the scenario, such as cars, motorcycles, lanes, and more. The temporal parts of those physical objects are represented as members of `Participant`, which is a subclass of `State` > `PhysicalObjectState`. Events determine the start and end of the activities.
>
> The activities specify what changes between the events:
>
> - In the activity `drivingStraight0_0`, the temporal part `motorcycleQ0_0` of `motorcycleQ` passes the temporal part `carL1_0` of `carL`.
>
>   Event `pass1to0` is the end event of the activity.
> - In the activity `laneChange0_1`, the temporal part `motorcycleQ0_1` of `motorcycleQ` changes the lane.
>
>   Event `pass2to0` is the end event of the activity.
> - In the activity `drivingStraight0_2`, the temporal part `motorcycleQ0_2` of `motorcycleQ` drives in front of `carL` and increases the distance between both vehicles.


#### <a id="top-bbd5cb94-fc2a-46e8-92fa-477c734f5f16"></a>8.2.7. Physical objects


The `PhysicalObjectState` class and its subclasses represent physical objects, such as cars, functional objects, such as traffic signs, and installed systems, such as the road infrastructure.


According to HQDM, a `PhysicalObjectState` is a state that “consists of a distribution of matter and/or energy”. A `PhysicalObjectState` is understood to have a bounded distribution; it can be identified as that parcel of matter and/or energy over time. A `PhysicalObjectState` is characterized by what does not change over time.


A `PhysicalObjectState` may be divided into parts:


- Spatial parts (composition) using the `partOf` object property.
- Temporal parts using the `temporalPartOf` object property.


**OWL definition of PhysicalObjectState**


The following model provides an overview of PhysicalObjectState:

![Diagram](figures/image-005.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | PhysicalObjectState |
| IRI | [http://ontology.asam.net/ontologies/Core#PhysicalObjectState](http://ontology.asam.net/ontologies/Core#PhysicalObjectState) |
| Subclass of | State |
| Restriction | memberOf **only** SetOfPhysicalObjectStates |
| Restriction | temporalPartOf **only** WholeLifePhysicalObject |
| Comments | DEF: A State that consists of a distribution of matter and/or energy. A PhysicalObjectState is understood to have a bounded distribution, and so it can be identified as that parcel of matter and/or energy over time. A PhysicalObjectState can be thought of as characterizing what does not change over time of a State. |
| EXAMPLES: | USAGE: Generally use a subclass of this class. |


`PhysicalObjectState` contains the following subclasses:


- `Participant`: Participants are physical object states that participate in one or more activities. Examples of participants are the temporal parts of some whole-life individual, such as a pedestrian or a car, that are doing some action, such as walking across the street.

  > **NOTE**: A `Participant` can usually also be classified as an `OrdinaryBiologicalObjectState` or `OrdinaryFunctionalObjectState`.
- `BiologicalObjectState`: Biological objects are physical objects that sustain themselves and reproduce. Examples of biological objects are humans, animals, trees.
- `FunctionalObjectState`: Functional objects are physical objects and intentionally constructed objects that are constructed with a particular function in mind. This function is represented by the intended role of that physical object. The role is assigned with the `intendedRole` object property. In particular, any artifact that is manufactured for a purpose is a functional object. This includes roads, vehicles, traffic signals, buildings, engines, and ADS controllers.

  > **NOTE**: An example of a thing that is `PhysicalObjectState` but not `FunctionalObjectState` or a `BiologicalObjectState` is a thing that was not created by humans for some purpose, such as a rock, a cloud, or a piece of garbage.
- `OrdinaryPhysicalObjectState`: HQDM defines ordinary physical objects as physical objects that do not survive changing all their parts at once. This is usually true for the physical objects in the ASAM OpenXOntology domain. In general, all physical objects of the core ontology are also ordinary physical objects.

  > **NOTE**: An example of a thing that is `PhysicalObjectState` but not `OrdinaryPhysicalObjectState` is a system component, because a system component, such as a car’s engine, does survive changing all of its parts at once, for example, if the engine is replaced completely.
- `WholeLifePhysicalObject`: Physical objects that are not temporal parts of any other physical object. This class may be used to represent a physical object that is its temporal whole. In most cases, however, one of the subclasses should be used.


**Related topics**


- [Interaction of events, physical objects, and activities](#top-11b26fa4-d3ff-4f3a-a7b7-d782ae62455a)
- [Temporal parts of things and the whole life of things](#top-8252a053-8674-4d47-a559-515592335677)


#### 8.2.8. Systems and system components


ASAM OpenXOntology differentiates between the function of objects, including their membership in a functional system as a system component, and the actual materialized physical object itself. This makes it possible to define components of the traffic infrastructure, such as signs, for example, with a focus on their function. When the actual, tangible object is replaced, because a new sign is installed, the system component stays the same, but the ordinary physical object changes.


The following subclasses of `PhysicalObjectState` are used to model systems and their components:


- `SystemState`: A `OrdinaryPhysicalObjectState` that represents a concrete materialized system.

  `Systems` are ordinary in the sense that they cease to exist when all of their parts are removed.

  They may be combined with `OrdinaryBiologicalObjectState` to represent biological systems, such as humans, trees, and forests.

  Systems are defined as an organized or connected group of physical objects, each of which comprises a component that plays a specific role in how the system functions.

  A `SystemState` may represent the whole life of the system or a temporal part of it.

  It is usually preferable to use the subclass `FunctionalSystemState` for intentionally constructed systems that have specific functions. An example of a `SystemState` that is not a `FunctionalSystemState` is a natural weather system.

  > **NOTE**: Most physical objects of the OpenX domain are systems, including cars, pedestrians, and roads. Exceptions might include things like road barriers and pylons, which are not meaningfully comprised of connected physical objects.
- `FunctionalSystemState`: A `OrdinaryFunctionalObjectState` that is also a `SystemState`.

  This is the preferred class for representing temporal parts of concrete (actual, materialized) systems that cease to exist when all of their parts are removed, such as vehicles, traffic infrastructure, buildings, and traffic lights. They are often combined with `OrdinaryBiologicalObjectState` or `OrdinaryFunctionalObjectState`.
- `WholeLifeSystem`: A `SystemState` that is also a `WholeLifeOrdinaryPhysicalObject`.

  This class may be used to represent a system that is its temporal whole. However, usually it is preferable to use the subclass `WholeLifeFunctionalSystem` for intentionally constructed systems that have specific functions.

  An example of a `WholeLifeSystem` that is not a `WholeLifeFunctionalSystem` is the entire life of a hurricane from when it is formed to when it ceases to exist.
- `WholeLifeFunctionalSystem`: A `FunctionalSystemState` that is also a `WholeLifeSystem`.

  This class is the preferred way to represent a functional system that is its temporal whole, such as a vehicle from when it is manufactured to when it is destroyed.
- `SystemComponentState`: A `PhysicalObjectState` that represents a component of a system. HQDM defines system component as a physical object that is a component of a system and that can be completely replaced without losing its identity.

  A `SystemComponentState` may represent the whole life of the component or a temporal part of it.

  The existence of a `SystemComponentState` depends on the system it is a component of. This is unlike ordinary whole-life physical objects that may be installed as the component during a part of their lifetime. A `SystemComponentState` may be completely replaced without losing its identity, so it is not an `OrdinaryPhysicalObjectState`.

  > **NOTE**: It is generally preferable to use the subclass `FunctionalSystemComponentState` for physical objects that are components of systems that have specific functions, meaning they are functional systems.

  > **NOTE**: System components are usually not `OrdinaryPhysicalObjects` because they retain their identity even if all of their parts are replaced simultaneously. An example is a speed limit traffic sign next to a motorway: the actual signal can be replaced but the new signal is still the speed limit signal at this point of the motorway.
- `FunctionalSystemComponentState`: A `FunctionalObjectState` that is also a `SystemComponentState`. Represents a replaceable component of a `FunctionalSystem`.

  The object property `componentOf` is used to relate the object to the `FunctionalSystem`.

  A `FunctionalSystemComponentState` may be the whole life of the component or a temporal part of it.

  This class is the preferred way to represent the components of systems that were created for a specific purpose, for example markings of road or engines of vehicles, that is, as components, not as installed material objects - see `InstalledObject` below.
- `WholeLifeSystemComponent`: A `SystemComponentState` that is also a `WholeLifePhysicalObject`. This class may be used to represent a system component that is its temporal whole, meaning the whole life of a system component, which normally has the same duration as the system it is a component of.

  However, usually the subclass `WholeLifeFunctionalSystemComponent` should be used for components of intentionally constructed systems that have specific functions.

  An example of a `WholeLifeSystemComponent` that is not a `WholeLifeFunctionalSystemComponent` is the eye of a hurricane.
- `WholeLifeFunctionalSystemComponent`: A `FunctionalSystemComponentState` that is also a `WholeLifeSystemComponent`. This class is the preferred way to represent the whole life of a component of a functional system, such as the component of a junction that is a traffic light, which functions as a signal at a junction, meaning not the individual traffic lights with their serial numbers and dates of production, but the traffic light as a functional component.

  A `WholeLifeSystemComponent` may be temporarily divided into `FunctionalSystemComponentStates` for each of the `InstalledObjects` that acted as the component over the lifetime of the functional system.
- `InstalledObject`: An `OrdinaryPhysicalObjectState` that is installed in a system, meaning that is also a `SystemComponentState`.

  Represents the state of the ordinary physical object that is the temporal part covering the time from when the ordinary physical object is actually installed in the system to when it is removed.

  An example is the temporal part of the traffic sign with the serial number 42 that is installed at a specific location on highway 66.

  > **NOTE**: The class `InstalledFunctionalSystemComponent`, which is a subclass of `InstalledObject`, should be used in this case, because it indicates that the object is installed in a functional system, and the highway is a functional system.
- `InstalledFunctionalSystemComponent`: A `FunctionalSystemComponentState` that is also a `InstalledObject`. This class is the preferred way to represent the actual, materialized installed components of a functional system, such as the individual traffic lights with their serial numbers and dates of production when they are actually installed and functioning as components of a junction.


> **Example 6. System and system components**
>
> This example illustrates how the classes `FunctionalSystemComponentState` and `OrdinaryPhysicalObjectState` are used to describe the dynamics of a traffic signal that is located at a motorway and is replaced.
>
> The traffic signal exists in the following two aspects:
>
> 1. As a component of the traffic infrastructure, meaning it is a functional system component (member of `FunctionalSystemComponentState`).
> 2. As an ordinary physical object that was manufactured somewhere and has a particular mass, color, etc. (member of `OrdinaryPhysicalObjectState`).
>
> The functional system component is an integral component of the traffic infrastructure system. This means, the component exists in some form as long as the traffic infrastructure exists and has the traffic signal as a component. However, the particular "materialized" ordinary physical object that is acting as the system component may change many times over the systems lifetime. For example, if the installed signal is destroyed, a new signal must be installed. The new signal still works in the same system component, but it becomes a new ordinary physical object with possibly different manufacturer, color, size, etc.
>
> <a id="fig-traffic-sign-system-component"></a>![1000](figures/figure-008.png)
>
> *Figure 8. Example of traffic light as functional system component*
>
> [Figure 8](#fig-traffic-sign-system-component) shows the traffic light as functional system component and physical object.


#### <a id="top-7d317427-31b8-4427-9086-ac71689082e0"></a>8.2.9. Abstract objects


The second fundamental class of the ASAM OpenXOntology core is `AbstractObject`. Abstract objects are all things that are not spatio-temporal extents, which means all things that do not exist in space and time. Abstract objects are used to express facts about spatio-temporal extents, such as physical properties, physical quantities, roles, and relationships.


`AbstractObject` has two subclasses: `Set` and `Relationship`.


**OWL definition of AbstractObject**


The following model provides an overview of AbstractObject:

![Diagram](figures/image-006.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | AbstractObject |
| IRI | [http://ontology.asam.net/ontologies/Core#AbstractObject](http://ontology.asam.net/ontologies/Core#AbstractObject) |
| Subclass of | CoreConcepts |
| Disjoint with | SpatioTemporalExtent |
| Comments | DEF: A thing that does not exist in space or time. Abstract objects are used to express characteristics of spatio-temporal extents, such as properties and roles. |
| EXAMPLES: not applicable. | USAGE: This class will generally not be used directly in the OpenX domain. |


#### 8.2.10. Sets


HQDM defines a `Set` as an abstract object that “has members and whose identity is defined by its members”. The members may be relationships or other sets as well as specific spatio-temporal extents.


Subclasses of `Set` are generally available for all subclasses of `SpatioTemporalExtent`. However, the ASAM OpenXOntology core currently only includes subclasses of `Set` for `SpatioTemporalExtent` and its main subclasses: `Event`, `State`, `ActivityState`, `PhysicalObjectState`, `Participant` and `WholeLifeIndividual`. That means, `SetOfSpatioTemporalExtents` is a set whose members are all spatio-temporal extents. `SetOfStates` is a set whose members are all states, and so on.


Members of these classes are used to describe specific sets of the corresponding things that are not already defined as subclasses of that thing in the ontology. For example, use a member of the class `SetOfPhysicalObjects` to describe specific sets or kinds of `PhysicalObjectStates` that are not available already as subclasses of `PhysicalObjectState`.


**OWL definition of Set**


The following model provides an overview of Set:

![Diagram](figures/image-007.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | Set |
| IRI | [http://ontology.asam.net/ontologies/Core#Set](http://ontology.asam.net/ontologies/Core#Set) |
| Subclass of | AbstractObject |
| Comments | DEF: An AbstractObject that has members and whose identity is defined by those members. The members may be other sets as well as specific spatio-temporal extents. |
| EXAMPLES: not applicable. | USAGE: This class will generally not be used directly in the OpenX domain. |


The subclasses of `Set` include:


- `Role` is a `SetOfParticipants` where all participants in the set share some particular kind of role by participating in the same way in an activity.

  Examples of `Role` are purposes, such as being for transportation or agriculture use, as well as more general roles, such as creator, owner, consumer, controller, asset, and more.
- `PhysicalProperty` is a `SetOfStates` that represents some characteristic that each of the member states possesses. Member states may be activities, events, or physical objects.

  More accurately, a `PhysicalProperty` is a `Set` that groups states by a specific characteristic, but `PhysicalProperty` is understood to be the specific characteristic shared by its members. That means, a member of `PhysicalProperty` is just a characteristic of all states that are members of the `PhysicalProperty` as a `SetOfStates`.

  Examples of `PhysicalProperty` are the color red, a triangle shape, the material surface characteristic of being rough, or the particular duration of an acceleration activity.
- `Geometry` is a `PhysicalProperty` that describes a spatial characteristic of an object in a 1D, 2D, or 3D space.

  > **NOTE**: While shape only refers to the outer surface, `Geometry` includes other spatial characteristics, for example different kinds of projection, such as cross section and road geometry.

  > **NOTE**: According to ISO 15926, shape is a property that depends on constant relations of position and proportionate distance among all the points composing its outline or its external surface.
- `PhysicalQuantity` is a `PhysicalProperty` that is a measurable quantity of some kind of physical quantity. This is similar to the model of quantities used by QUDT [[23](11-bibliography.md#qudt)], which defines quantity as “a measure of an observable phenomenon, that, when associated with something, becomes a property of that thing; a particular object, event, or physical system.”

  Examples of `PhysicalQuantity` are the velocity of a particular car, the distance between two cities, and the width of a particular road segment.

  ASAM OpenXOntology provides subclasses of `PhysicalQuantity` for common quantities, such as `DirectionQuantity`, `LengthQuantity`, `SpeedQuantity`, and `AngleQuantity`.


#### 8.2.11. Relationships


Members of the `Relationship` class are abstract objects that represent the relations between things, that is, what one thing has to do with one or more other things.


**OWL definition of Relationship**


The following model provides an overview of Relationship:

![Diagram](figures/image-008.png)


| Element | Description |
| --- | --- |
| Type | Class |
| Name | Relationship |
| IRI | [http://ontology.asam.net/ontologies/Core#Relationship](http://ontology.asam.net/ontologies/Core#Relationship) |
| Subclass of | AbstractObject |
| Comments | DEF: Relationships form the basis for many object properties. |
| EXAMPLES: not applicable. | USAGE: This class will generally not be used directly in the OpenX domain. |


The following relationship classes are available:


- `Aggregation`: A `Relationship` where the whole is at least the sum of the parts. Basis for object property `aggregatedInto`.
  - `Composition`: An `Aggregation` where the whole is an arrangement of the parts that results in emergent properties. Basis for object properties `partOf` and `hasPart`.
  - `TemporalComposition`: A `Composition` where the part is the entire whole spatially, but part of the whole temporally. Basis for object properties `temporalPartOf` and `hasTemporalPart`.
- `Classification`: A `Relationship` where a thing is a member of a class. Basis for object properties `memberOf` and `hasMember`.
- `DefinedRelationship`: A class provided by HQDM to express relationships of a particular kind. In the OpenX domain, the following kinds of relationships are identified to be important in addition to composition and classification:
  - `TemporalRelation`: A `DefinedRelationship` that describes a temporal relationship between two things, usually between events. Basis for the object properties `occursBefore`, `occursAfter`, and similar.
  - `ConnectionRelation`: A `DefinedRelationship` for relations between things that are connected in any way, physically or otherwise. Basis for the object property `connectedTo`. Use this class to express a connection between two things as a reified relationship, for example, in order to specify characteristics, such as the angle of the connection.
  - `SpatialRelation`: A `DefinedRelationship` between two physical objects that describes their directional relationship, not the distance. Basis for object properties such as `rightOf`, `leftOf`, `inFrontOf`, `behind`, and more. A `SpatialRelation` must have a direction that is a `DirectionQuantity`, a spatial object that is a `PhysicalObjectState`, and a spatial subject that is a `PhysicalObjectState`. A `SpatialRelation` is not a `TemporalRelation` because the classes are disjoint. Use this class to express a general spatial relation between two things as a reified relationship, giving only the direction of the relationship.


### <a id="top-4ae43f07-cd6c-4f8a-b06a-de6fe6af2144"></a>8.3. Core properties


There are two types of property in an ontology:


- Object properties specify how things are related to each other. They are the predicate in triples that have the form subject-predicate-object.
- Datatype properties to assign datatypes to classes.


**Related topics**


- [What is an ontology](06-introduction-to-ontologies.md#top-8f14228-de01-4883-9804-e1da0fb8b40e)


#### 8.3.1. Object properties in the ASAM OpenXOntology core


Object properties are a fundamental part of an ontology that supports logical inference. Object properties in the ASAM OpenXOntology are all binary tuples, meaning pairs. Therefore, an object property always specifies in an ordered pair how the first element of the pair relates to the second element of the pair. Examples:


- `hasPart` specifies that the first element has the second element as a part.
- `behind` specifies that the first element is located behind the second element.


Object properties may be assigned logical characteristics, such as transitivity and symmetry to reflect the underlying nature of the relationships that they represent. For example, `partOf` is transitive, while `connectedTo` is symmetric.


In addition, the classes of things that may be the first (domain) and second (range) elements of the binary tuple for a particular object property may be specified. So for the object property `causes`, the domain is `ActivityState` and the range is `Event`. Finally, object properties may be declared to be functional or inverse functional:


- Functional: an individual may only be the first element of one instance of the object property

  An example of a functional object property is `componentOf` because a component can only be the component of one system.
- Inverse functional: an individual may only be the second element of one instance of the object property.

  An example of an object property that is both functional and inverse functional is `hasSpatialSubject`, which connects a `SpatialRelation` to the thing that is the subject of the relation.


HQDM provides a minimal set of object properties mainly for specifying compositional and classification relationships. Compositional relationships are usually between spatio-temporal extents. For example, `temporalPartOf` connects a state to its whole-life individual, and `componentOf` connects a component of a system to the system that it is a component of. However, HQDM does not provide object properties for specifying participation relationships, spatial relationships, temporal ordering relationships, and connective relationships. The ASAM OpenXOntology core provides object properties for these kinds of relationships as well as for other basic relationships that are important in the OpenX domain. The ASAM OpenXOntology core also provides a set of object properties for relating the values of physical quantities.


#### 8.3.2. Datatype properties in the core ontology


OWL uses datatype properties to assign datatypes to classes. The only datatype property defined in ASAM OpenXOntology is `hasValue`, which assigns a float value to each member of the class `PhysicalQuantity`.


**Related topics**


- [Quantities and parameters](07-architecture-of-asam-openxontology.md#top-e0adae47-d1f4-4734-b4b0-c56dbc6534b2)


### <a id="top-f1728cb6-1300-4dc2-a2b0-fb11e2cae3d9"></a>8.4. SWRL rules in the core ontology


ASAM OpenXOntology uses SWRL to define logical conditions (Horn clauses) that cannot be specified by only using the DL operators provided by OWL. HQDM does not use SWRL, the SWRL content in the ASAM OpenXOntology core has been added.


The following SWRL rules have been defined in the ASAM OpenXOntology core:


- Transitivity of the object properties for spatial relationships: `inFrontOf`, `behind`, `leftOf`, `rightOf`, etc.
- Transitivity of the object properties for temporal ordering: `occursBefore`, `occursAfter`
- Definitions of the object properties for spatial relationships in terms of `SpatialRelation`
- Definitions of the object properties for physical quantity relationship using the float values given by the `hasValue` datatype property
- Definition of `approximatelyEqualTo` object property to accept values that are within 10% of each other


**Related topics**


- [Decision to use SWRL as rule language](13-appendix-b-evaluation-of-ontology-languages-and-rule-languages-for-asam-openxontology.md#sec-2b99d302-5b31-4de3-88bf-ce3e5a818d15)
