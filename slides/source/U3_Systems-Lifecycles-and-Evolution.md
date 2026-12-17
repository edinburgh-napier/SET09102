# Unit 3: Systems, Lifecycles and Evolution

title: Unit 3: Systems, Lifecycles and Evolution

<!--
Source: slides/Systems-Lifecycles-and-Evolution.pptx (26 Gamma slides) -> 27 slides on the Module template
(the original closing slide "Key Takeaways & Resources" becomes a Summary slide and a References slide).
Pictures: only slide 17 (Boehm's spiral model, a published figure) is kept, as source/images/U3_s17.png.
The 3D waterfall illustration, the API gateway illustration, numbered chevrons, icons, panels and banners are dropped.
No code on any slide.
-->

## Slide 1: Systems, Lifecycles and Evolution
layout: Title

### 11 pill
UNIT 3

### 12 pill
60 MINUTES

### 1 plain
From systems theory to development lifecycles and software evolution: how software systems are designed, built, and maintained over time.

## Slide 2: Understanding Systems Concepts
layout: Cards 3

### 10 card
What is a System?
An interacting combination of elements designed to accomplish a defined objective, including hardware, software, people, and processes.

### 11 card
System Boundaries
Clear boundaries define what is inside the system and what is outside, crucial for defining scope and requirements.

### 12 card
System Purpose
Every system must have a clear purpose, processing inputs from the environment and delivering results back.

## Slide 3: General Systems Theory Foundation
layout: Dark Card + Text

### 10 dark
General Systems Theory
Developed by Ludwig von Bertalanffy in 1968 as an interdisciplinary framework for understanding complex systems.

### 1 text
- Rather than studying components in isolation, GST focuses on the relationships and interactions between elements
- A holistic approach that applies across biology, engineering, sociology, and software development
- It gives essential insight into how systems function and evolve

## Slide 4: The System Boundary Concept
layout: Cards 3

### 10 card
Application Requirements
The boundary defines what features are included in the application and what is explicitly excluded from the scope.

### 11 card
Project Scope
Making boundaries explicit at the planning stage simplifies later work and prevents scope creep.

### 12 card
Stakeholder Perspectives
Different stakeholders may identify system boundaries differently, based on their specific interests and concerns.

### 30 callout
The system boundary separates what belongs to the system from what does not.
A simple idea with profound implications for software development and project management.

## Slide 5: System Decomposition and Hierarchy
layout: Cards 2

### 10 card
Subsystems
Any system can be decomposed into a network of subsystems, creating a hierarchical relationship.

### 11 card
System of Interest (SOI)
An entity at any level can be viewed as a system in its own right, known as the system of interest.

### 30 callout
Computing professionals know this idea well: modules form services, services combine into applications, and applications work together to form enterprise systems.

## Slide 6: Six Key Characteristics of Systems
layout: Cards 3x2

### 10 card
Defined Boundaries
Boundaries encapsulate meaningful needs and practical solutions.

### 11 card
Hierarchical Relationships
System elements relate to each other in structured ways.

### 12 card
Multi-Level Views
Any entity can be viewed as a system at its own level.

### 13 card
Integrated Elements
Systems comprise defined sets of subordinate elements.

### 14 card
Human Integration
Humans function as both external users and internal system elements.

### 15 card
Dual Perspectives
Systems can be viewed as isolated products or as interactive services.

## Slide 7: Systems of Systems (SOS)
layout: Dark Card + Text

### 10 dark
Independent Yet Connected
Independent systems interact to provide capabilities that no single system can deliver alone.

### 1 text
- The key distinction is operational and managerial independence
- **Example:** a software application calling a cloud service API is an SOS: both systems operate and are managed independently while interacting to deliver combined functionality

## Slide 8: Applying Systems Concepts: Microservices
layout: Cards 4

### 10 card
User Management
Handles authentication and user profiles.

### 11 card
Order Processing
Handles order creation and fulfilment.

### 12 card
Inventory Service
Manages product stock and availability.

### 13 card
Payment Gateway
Processes financial transactions.

### 30 callout
Microservices exemplify system decomposition: smaller, independently deployable services (subsystems),
each responsible for specific functionality.

## Slide 9: Open vs. Closed Systems
layout: Cards 2

### 10 card
Open Systems
- Interact with their environment by exchanging energy, information, or matter
- Adapt and evolve based on external inputs
- **Example:** a web application using third-party APIs (payment gateways, social media sign-in, external data feeds) constantly adapts to external conditions

### 11 card
Closed Systems
- Have no interaction with the external environment
- Remain isolated from external influences

### 30 callout
Software engineers must account for open-system uncertainty with error handling, retries, and monitoring.

## Slide 10: Feedback Loops and Homeostasis
layout: Cards 2

### 10 card
Feedback Loops
System output feeds back as input, influencing future behaviour. CI/CD pipelines exemplify this: automated tests give immediate feedback on code quality, prompting developers to fix issues before deployment.

### 11 card
Homeostasis
A system's ability to maintain stability through self-regulation. Load balancers and auto-scaling distribute traffic evenly, so no single server becomes overwhelmed.

## Slide 11: Emergence and Entropy
layout: Cards 2

### 10 card
Emergence
Systems exhibit properties not present in individual components but arising from their interactions. In machine learning, a neural network's ability to classify images emerges from neuron interactions across layers: no individual neuron "knows" what an image is.

### 11 card
Entropy
Systems tend toward disorder over time. Technical debt exemplifies entropy: shortcuts taken during development increase complexity and disorganisation. Without regular refactoring, systems become chaotic and harder to manage.

## Slide 12: The Software Development Lifecycle
layout: Section / Break

### 11 pill
LIFECYCLES

### 1 plain
The SDLC provides a structured framework for designing, developing, and implementing software systems. While often depicted as sequential, modern interpretations recognise iterative and cyclical approaches.

## Slide 13: SDLC: Beyond the Linear Model
layout: Cards 3

### 10 card
Linear Assumption
Traditional waterfall models move sequentially through stages.

### 11 card
Iterative Reality
Agile and DevOps emphasise flexibility and continuous delivery.

### 12 card
Ongoing Maintenance
Systems require continuous updates long after initial deployment.

### 30 callout
The term "lifecycle" can mislead: it suggests a strict linear sequence,
but modern development is iterative, with stages revisited many times.

## Slide 14: Standard Lifecycle Phases
layout: Card + Cards 3x2

### 10 card
Six standard phases
ISO 24748-1 defines six standard lifecycle phases that form the foundation of software development.

### 20 label
The six phases, in order

### 11 card
1. Concept
Identify needs, explore concepts, propose viable solutions.

### 12 card
2. Development
Refine requirements, describe the solution, build and verify it.

### 13 card
3. Production
Produce the system, inspect and test it for quality.

### 14 card
4. Utilisation
Operate the system to satisfy users' needs.

### 15 card
5. Support
Provide sustained system capability through maintenance.

### 16 card
6. Retirement
Store, archive, or dispose of the system appropriately.

## Slide 15: The Waterfall Model
layout: Cards 2

### 10 card
A Strict Sequence
Introduced by Winston Royce in 1970, the waterfall approach advocates a strict sequence of project stages. It is a predictive model that works well when requirements are clearly and comprehensively defined in advance.

### 11 card
Practical Difficulties
Strict adherence leads to problems:
- Overlooked requirements cannot be introduced
- Rigid specifications
- Testing is postponed

## Slide 16: Evolution of Waterfall: The V Model
layout: Cards 3

### 10 card
Requirements → Acceptance Testing
Validate that the system meets user needs.

### 11 card
Design → Integration Testing
Verify that components work together.

### 12 card
Coding → Unit Testing
Test individual components.

### 30 callout
The V Model addressed postponed testing by pairing each development stage with a type of testing,
creating a parallel between development and testing.

## Slide 17: The Spiral Model: Risk-Driven Development
layout: Image + Text

### 13 pic
file: images/U3_s17.png
alt: Boehm's spiral model drawn as an expanding spiral on four quadrants. The top left quadrant is labelled "Determine objectives, alternatives, constraints", the top right "Evaluate alternatives, identify, resolve risks", the bottom right "Develop, verify next-level product" and the bottom left "Plan next phases". Each loop of the spiral passes through all four quadrants, with risk analysis and a prototype (prototype 1, 2, 3, then an operational prototype) in the upper half and requirements, design, code, unit test, integration test and acceptance test in the lower half. The radius of the spiral shows cumulative cost, and the angle shows progress through the steps.

### 14 caption
Source: Boehm (1986)

### 1 text
Barry Boehm introduced the spiral model in 1986, making risk management the primary concern. It captures iterative prototyping through four repeating stages:
- Determine objectives, alternatives, constraints
- Evaluate alternatives, identify, resolve risks
- Develop, verify next-level product
- Plan next phases

## Slide 18: When to Use Structured Methods
layout: Cards 4

### 10 card
Aerospace and Defence
Safety-critical systems requiring extensive validation and regulatory compliance.

### 11 card
Healthcare and Medical Devices
Strict regulatory environments with high risk-management requirements.

### 12 card
Government and Public Sector
Stable requirements with extensive documentation needs.

### 13 card
Manufacturing
Predictable processes requiring thorough upfront planning.

### 30 callout
Structured methods remain essential where predictability, control, and thorough documentation are critical.

## Slide 19: Requirements Engineering
layout: Section / Break

### 11 pill
REQUIREMENTS

### 1 plain
A clear understanding of project requirements is essential for success. Requirements engineering employs analytical techniques to bridge the gap between user needs and development team understanding.

## Slide 20: Elicitation vs. Analysis
layout: Cards 2

### 10 card
Requirements Elicitation
Gathering information about requirements from stakeholders: discovering the "what" and "why" of the project.
- Stakeholder identification
- Interviews and surveys
- Workshops and brainstorming
- Observation and document analysis

### 11 card
Requirements Analysis
Refining, prioritising, and detailing the gathered requirements: defining the "how" and "when" of the project.
- Prioritisation (MoSCoW method)
- Refinement into user stories
- Validation and feasibility
- Defining acceptance criteria

## Slide 21: Functional vs. Non-Functional Requirements
layout: Cards 2

### 10 card
Functional Requirements
Specify what the system must do: specific behaviours, functions, and tasks.
- User authentication with username and password
- Calculating monthly sales reports
- Processing financial transactions

### 11 card
Non-Functional Requirements
Specify how the system should perform: quality attributes and operational constraints.
- Response time under 2 seconds
- WCAG 2.1 accessibility compliance
- Data encryption in transit and at rest

## Slide 22: User Stories in Agile Projects
layout: Cards 3

### 10 card
Patient Appointment
As a patient, I want to book an appointment with a doctor so that I can receive medical consultation.

### 11 card
Medical Records
As a doctor, I want to access a patient's medical history so that I can provide informed medical care.

### 12 card
Prescription Management
As a doctor, I want to write and send electronic prescriptions to pharmacies so that patients can get their medications easily.

### 30 callout
User stories are short, simple descriptions from the end user's perspective
As a [type of user], I want [an action] so that [benefit/reason]

## Slide 23: User Experience (UX) Considerations
layout: Cards 4

### 10 card
User Research
Conduct studies through interviews, surveys, and observation.

### 11 card
Personas and Stories
Create personas representing different user types.

### 12 card
Wireframing
Design prototypes to visualise the interface and flow.

### 13 card
Usability Testing
Test with real users and gather feedback.

### 30 callout
UX focuses on understanding and improving user interaction, so the product is intuitive, accessible, and satisfying.

## Slide 24: Software Evolution and Maintenance
layout: Section / Break

### 11 pill
EVOLUTION

### 1 plain
Software evolution is the continuous process of adapting and improving systems to meet changing requirements, rectify faults, and enhance performance. Without ongoing evolution, systems become obsolete and increasingly difficult to maintain.

## Slide 25: Types of Software Change
layout: Cards 4

### 10 card
Corrective
Fixing processing failures, performance issues, and implementation errors.

### 11 card
Adaptive
Responding to changes in data or the processing environment.

### 12 card
Perfective
Improving processing efficiency and enhancing performance.

### 13 card
Preventative
Proactive refactoring to reduce future technical debt.

### 30 callout
Swanson (1976) identified three fundamental types of change during maintenance.
A fourth category, preventative change, addresses technical debt.

## Slide 26: Summary
layout: Summary

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 card
Lifecycle Models
Waterfall, V Model, and Spiral each suit different projects; structured methods remain vital in safety-critical and regulated industries.

### 11 card
Requirements Engineering
Elicitation, analysis, functional and non-functional requirements, and UX considerations bridge the gap between users and developers.

### 12 card
Maintenance and Evolution
The four types of software change keep systems useful and combat entropy over their lifetime.

## Slide 27: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit3_lifecycles/ |
| Boehm (1986), the spiral model | https://doi.org/10.1109/2.59 |
| Royce (1970), the waterfall approach | https://dl.acm.org/doi/10.5555/41765.41801 |
| Swanson (1976), types of change | https://dl.acm.org/doi/epdf/10.5555/800253.807723 |
| Herraiz et al. (2013), laws of software evolution | http://dx.doi.org/10.1145/2543581.2543595 |
| Microservices architecture | https://microservices.io/ |
