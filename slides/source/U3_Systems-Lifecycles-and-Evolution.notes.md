---
title: "Unit 3 Speaker Notes - Systems, Lifecycles and Evolution"
---

<!-- Build to Word with:
     pandoc source/U3_Systems-Lifecycles-and-Evolution.notes.md -o "U3 Speaker Notes - Systems Lifecycles and Evolution.docx" -->

## Slide 1: Systems, Lifecycles and Evolution

**Narrative Link:** This is the opening slide of the unit, setting the stage by introducing its three core pillars: systems theory, development lifecycles, and software evolution.

**Key Concepts:** Software Engineering Fundamentals; Systems Theory; Development Lifecycles; Software Evolution

**Speaker Notes:** Welcome to this comprehensive exploration of software engineering. Today, we will move beyond mere coding to understand the broader context in which software exists. We will examine how General Systems Theory informs our design, how structured lifecycles provide a framework for implementation, and why evolution is a biological necessity for software survival. Understanding these concepts is essential for building systems that are not just functional, but sustainable and effective in dynamic business environments. A central theme today is that software is never "finished"; it must continually adapt to remain useful. You can find the foundational notes for this entire unit at https://edinburgh-napier.github.io/SET09102/notes/unit3_lifecycles/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To understand how software functions within a larger context, we must first define exactly what we mean by a "system."

---

## Slide 2: Understanding Systems Concepts

**Narrative Link:** Building on the title's introduction, this slide defines the "System" as the foundational unit of interest in software engineering.

**Key Concepts:** System Definition (ISO/IEC/IEEE 15288:2023); Interacting Elements; Defined Objectives; Engineered Systems

**Speaker Notes:** In a technical context, a system is an interacting combination of elements designed to achieve a defined objective. While we often focus on code, a true system includes hardware, software, people, and processes. For example, a hospital management system is not just a database; it includes the medical staff, the hardware it runs on, and the clinical processes it supports. An engineered system must also comply with applicable constraints and interact effectively with its environment. Without a clear purpose, a system fails to deliver value, making the definition of stakeholder needs critical at the outset of any project.

**Fun Fact:** None for this slide.

**Narrative Transition:** This structured definition of a system is rooted in a specific academic framework known as General Systems Theory.

---

## Slide 3: General Systems Theory Foundation

**Narrative Link:** Having defined a system, we now look at the theoretical framework developed by Ludwig von Bertalanffy that governs these definitions.

**Key Concepts:** General Systems Theory (GST); Holistic Approach; Interdisciplinary Framework; Relationships and Interactions

**Speaker Notes:** Developed in 1968, General Systems Theory shifted our focus from studying components in isolation to studying the relationships and interactions between them. This holistic approach is applicable across biology, sociology, and software engineering. In software, this means understanding how a change in a database module might ripple through the user interface or impact network performance. GST provides the insights needed to manage the complexity inherent in modern software, which often acts as a bridge between diverse domains.

**Fun Fact:** None for this slide.

**Narrative Transition:** One of the most practical applications of GST is the concept of a boundary, which helps us manage project scope.

---

## Slide 4: The System Boundary Concept

**Narrative Link:** GST provides the model of a "bounded region," which we now apply to scope management and requirements.

**Key Concepts:** System Boundary; Application Requirements; Project Scope; Stakeholder Perspectives

**Speaker Notes:** The system boundary separates what belongs to the system from what belongs to the environment. In software development, this boundary defines our application requirements—what features are "in" and what are explicitly excluded. It is a critical tool for preventing scope creep. However, boundaries are not always objective; different stakeholders (like a CEO vs. a developer) may perceive the boundary differently based on their interests. For example, a user might see the internet as part of the system, while a developer sees it as an external environment they cannot control.

**Fun Fact:** None for this slide.

**Narrative Transition:** Beyond boundaries, systems are also structured internally through decomposition into smaller parts.

---

## Slide 5: System Decomposition and Hierarchy

**Narrative Link:** If the boundary defines the outer edge, decomposition explains the internal structure and hierarchy of the system elements.

**Key Concepts:** Subsystems; System of Interest (SOI); Hierarchical Relationships; Enterprise Systems

**Speaker Notes:** Complex systems are rarely monolithic; they are decomposed into a network of subsystems. This creates a hierarchy where any entity can be viewed as a system in its own right, known as the System of Interest (SOI). For software professionals this is a familiar concept: individual classes form modules, modules form services, and services combine to form applications and enterprise systems. This structure allows us to manage complexity by focusing on one level of the hierarchy at a time, facilitating a separation of concerns.

**Fun Fact:** None for this slide.

**Narrative Transition:** To standardise how we view these hierarchies, international standards define six key characteristics of systems.

---

## Slide 6: Six Key Characteristics of Systems

**Narrative Link:** This slide synthesises the concepts of boundaries, hierarchy, and perspective into a formalised list from ISO15288.

**Key Concepts:** Defined Boundaries; Hierarchical Relationships; Multi-Level Views; Integrated Elements; Human Integration; Product vs. Service Perspectives

**Speaker Notes:** The ISO/IEC/IEEE 15288 standard identifies six essential traits of systems. Notably, it highlights that humans function both as external users and as internal system elements, such as operators. It also clarifies that a system can be viewed as an isolated product or as a collection of services interacting with its environment. These characteristics remind us that software is not just code; it is an integrated, defined set of subordinate elements designed to fulfil meaningful needs through practical solutions.

**Fun Fact:** None for this slide.

**Narrative Transition:** Sometimes, independent systems interact in ways that form a higher-level "System of Systems."

---

## Slide 7: Systems of Systems (SOS)

**Narrative Link:** While decomposition involves internal parts, SOS focuses on how managerially independent systems collaborate.

**Key Concepts:** System of Systems (SOS); Managerial Independence; Operational Independence; External API Interactions

**Speaker Notes:** A System of Systems occurs when independent systems interact to provide capabilities that no single system could deliver alone. The distinguishing factor here is managerial and operational independence. A perfect example is a mobile application that calls a cloud service API for weather data; both are independent systems that collaborate to deliver functionality. This requires us to consider communications across the system boundary, especially handling scenarios where external systems might be unavailable.

**Fun Fact:** None for this slide.

**Narrative Transition:** This theoretical concept of SOS and decomposition is perfectly illustrated in modern microservices architecture.

---

## Slide 8: Applying Systems Concepts: Microservices

**Narrative Link:** We now apply the abstract concepts of decomposition and SOS to a real-world architectural pattern.

**Key Concepts:** Microservices Architecture; Independent Deployment; Specific Functionality (User, Inventory, Payment); System Decomposition in Practice

**Speaker Notes:** Microservices architecture is system decomposition in action. Instead of one large application, we build smaller, independently deployable services, each responsible for a specific task such as user management, order processing, inventory, or payments. While these are subsystems within the e-commerce platform (the supersystem), they often operate like an SOS because they are managed and evolve independently. This architecture allows for greater scalability and resilience, as a failure in the payment gateway does not necessarily crash the inventory service.

**Fun Fact:** None for this slide.

**Narrative Transition:** Whether monolithic or microservice-based, systems must be classified by how they interact with their environment.

---

## Slide 9: Open vs. Closed Systems

**Narrative Link:** This expands on the "System Boundary" concept by looking at the permeability of that boundary.

**Key Concepts:** Open Systems; Closed Systems; Environmental Adaptation; Handling Uncertainty

**Speaker Notes:** Open systems interact with their environment by exchanging information, energy, or matter; they adapt and evolve based on external inputs. Most modern software, such as a web app using third-party APIs for payments or social media sign-in, is an open system. Closed systems, by contrast, are isolated from external influences. Software engineers must design open systems to handle uncertainty through robust error handling, retries, and monitoring, so the system remains functional even when external conditions change. That is the point of the callout at the bottom of the slide.

**Fun Fact:** None for this slide.

**Narrative Transition:** Open systems maintain their stability through mechanisms like feedback loops.

---

## Slide 10: Feedback Loops and Homeostasis

**Narrative Link:** Adaptation in open systems is driven by feedback, which leads to stability (homeostasis).

**Key Concepts:** Feedback Loops (Positive and Negative); Homeostasis (Self-Regulation); CI/CD Pipelines; Auto-scaling Mechanisms

**Speaker Notes:** Feedback loops occur when a system’s output influences its future behaviour. In software engineering, CI/CD pipelines provide a critical feedback loop: automated tests alert developers to issues immediately, prompting fixes before deployment. Homeostasis is the system's ability to maintain stability through self-regulation. For example, load balancers and auto-scaling mechanisms distribute traffic to ensure no single server is overwhelmed, maintaining equilibrium even under fluctuating loads.

**Fun Fact:** None for this slide.

**Narrative Transition:** While feedback loops aim for order, systems naturally face opposing forces like emergence and entropy.

---

## Slide 11: Emergence and Entropy

**Narrative Link:** We conclude our look at systems theory by examining how interactions create new properties and how technical debt leads to disorder.

**Key Concepts:** Emergence; Entropy (Software Rot); Technical Debt; Neural Network Example

**Speaker Notes:** Emergence refers to properties that arise from the interaction of components but aren't present in the parts themselves. In Machine Learning, a neural network's ability to classify images "emerges" from layer interactions—no single neuron "knows" what an image is. On the other hand, Entropy is the tendency toward disorder. In software, technical debt—shortcuts taken for speed—leads to increased complexity and disorganisation, often called software rot. Without proactive refactoring, entropy will eventually make a system unmanageable.

**Fun Fact:** None for this slide.

**Narrative Transition:** To manage these systemic properties, we use a structured Software Development Lifecycle.

---

## Slide 12: The Software Development Lifecycle

**Narrative Link:** The SDLC is the structured framework used to design and implement the systems we've just discussed.

**Key Concepts:** SDLC Definition; Structured Framework; Methodical Implementation; High-Quality Deliverables

**Speaker Notes:** The SDLC provides the blueprint for building software systems in a methodical, organised way. Its primary goal is to ensure the delivery of high-quality systems that meet stakeholder needs. While often thought of as a set of rules, it is more like an abstract class in object-oriented programming: it provides a prototype that can be implemented in many different ways, from Waterfall to Agile. Regardless of the model, the core activities—planning, analysis, design, and testing—remain essential.

**Fun Fact:** None for this slide.

**Narrative Transition:** However, we must be careful not to view the "lifecycle" as a simple, one-way street.

---

## Slide 13: SDLC: Beyond the Linear Model

**Narrative Link:** This slide corrects a common misconception that the SDLC is always a sequential process.

**Key Concepts:** Iterative Reality; Feedback Loops; Continuous Development (DevOps); Ongoing Maintenance

**Speaker Notes:** The term "lifecycle" can be misleading because it suggests a strict linear sequence. In reality, modern development is iterative and cyclical. Methods such as Agile and DevOps emphasise flexibility and small, incremental changes rather than a single "big bang" release. Furthermore, a system's life does not end at deployment; ongoing maintenance and updates are often just as critical as the initial development phase. We should view the SDLC as a series of revisited stages and continuous feedback loops.

**Fun Fact:** None for this slide.

**Narrative Transition:** To standardise these stages, we look at the ISO24748-1 framework.

---

## Slide 14: Standard Lifecycle Phases

**Narrative Link:** Having discussed the nature of the lifecycle, we now define its six core stages as recognised internationally.

**Key Concepts:** ISO24748-1 Standard; Concept and Development; Production and Utilisation; Support and Retirement

**Speaker Notes:** The ISO 24748-1 standard defines six standard lifecycle phases, numbered in order on the slide. It begins with Concept (identifying needs) and Development (building the system). This is followed by Production (quality assurance) and Utilisation (active use). Crucially, it includes Support (maintenance) and Retirement (archiving or disposal), stages that are often overlooked in simpler models but are vital for long-term planning. In practice the terminology is rarely used exactly as the standard has it: many versions split requirements analysis from development, or combine Utilisation and Support as Maintenance.

**Fun Fact:** None for this slide.

**Narrative Transition:** The most famous implementation of these stages is the traditional Waterfall model.

---

## Slide 15: The Waterfall Model

**Narrative Link:** This is the first of the structured methods mentioned previously, representing a purely linear approach.

**Key Concepts:** Winston Royce (1970); Predictive Model; Sequential Stages; Upfront Requirements

**Speaker Notes:** Introduced by Winston Royce in 1970, the Waterfall model advocates a strict sequence where one stage must be completed before the next begins. It is a predictive model that works best when requirements are stable and well-understood from the start. However, it has major drawbacks: it is rigid, makes it hard to change requirements later, and postpones testing until all code is finished, which can be disastrous if a fundamental error is found late in the game.

**Fun Fact:** None for this slide.

**Narrative Transition:** To address the testing delay in Waterfall, the V-Model was developed.

---

## Slide 16: Evolution of Waterfall: The V Model

**Narrative Link:** The V-Model iterates on Waterfall by aligning development stages with specific testing types.

**Key Concepts:** Requirements vs. Acceptance Testing; Design vs. Integration Testing; Coding vs. Unit Testing; Parallel Verification

**Speaker Notes:** The V-Model addressed the Waterfall model's testing issues by creating a parallel between development and testing phases. For every development step on the left of the V, there is a corresponding testing step on the right: user requirements map to acceptance testing, design maps to integration testing, and coding maps to unit testing. The three cards on the slide give those pairs. While this improves verification, the model remains largely linear and shares Waterfall's difficulty with changing requirements.

**Fun Fact:** None for this slide.

**Narrative Transition:** For projects where uncertainty is high, we move to risk-driven models like the Spiral Model.

---

## Slide 17: The Spiral Model: Risk-Driven Development

**Narrative Link:** This moves away from linear models to an iterative, risk-focused approach.

**Key Concepts:** Barry Boehm (1986); Risk Management Focus; Iterative Prototyping; Four Repeating Stages

**Speaker Notes:** In 1986, Barry Boehm introduced the Spiral Model, which made risk management the central concern. It explicitly uses iterative prototyping through four repeating stages: determine objectives, alternatives, and constraints; evaluate alternatives and identify and resolve risks; develop and verify the next-level product; and plan the next phase. These are the four labelled quadrants of the figure. Each loop of the spiral passes through all four, and the radius shows cumulative cost, so the project grows outwards from a simple, fundamental piece of the system. The prototypes (1, 2, 3, then an operational prototype) sit in the risk-analysis half. The model allows gradual development but, like its predecessors, still inherits extensive testing towards the end of the project. The figure is reproduced from Boehm (1986).

**Fun Fact:** None for this slide.

**Narrative Transition:** Despite their rigidity, there are specific industries where these structured methods are still preferred.

---

## Slide 18: When to Use Structured Methods

**Narrative Link:** We conclude the SDLC section by identifying the strategic context for using Waterfall, V-Model, or Spiral.

**Key Concepts:** Aerospace & Defence; Healthcare (Medical Devices); Safety-Critical Systems; Regulatory Compliance

**Speaker Notes:** Structured methodologies are still essential in industries where predictability, control, and documentation are non-negotiable. In aerospace and defence and in healthcare, for instance, systems are often safety-critical and subject to strict regulatory environments. Government and public-sector work tends to have stable requirements and extensive documentation needs, and manufacturing relies on predictable processes with thorough upfront planning. These industries require high levels of risk management. Today, many such sectors use "hybrid" approaches, combining Agile's flexibility with structured checkpoints for compliance.

**Fun Fact:** None for this slide.

**Narrative Transition:** Regardless of the lifecycle model, success depends on the quality of Requirements Engineering.

---

## Slide 19: Requirements Engineering

**Narrative Link:** This moves from "how" we build (SDLC) to "what" we build, bridging the gap between user needs and technical design.

**Key Concepts:** Requirements Engineering Definition; Analytical Techniques; Communication Skills; Business Alignment

**Speaker Notes:** Requirements Engineering is the process of using analytical techniques to ensure a project's goals are clearly understood by everyone. This often requires communication skills rather than just coding skills. Effective engineering ensures that the development team stays focused on features that provide maximum business value and meet actual user needs. It helps identify potential issues early, reducing the risk of costly rework later in the lifecycle.

**Fun Fact:** None for this slide.

**Narrative Transition:** This engineering process is divided into two main activities: elicitation and analysis.

---

## Slide 20: Elicitation vs. Analysis

**Narrative Link:** We now break down the "what" (elicitation) and the "how/when" (analysis) of requirements.

**Key Concepts:** Elicitation (Discovery); Analysis (Refining & Prioritising); Stakeholder Identification; MoSCoW Prioritisation

**Speaker Notes:** Requirements Elicitation is about discovery—gathering raw information from stakeholders through interviews, workshops, and observation. Requirements Analysis then takes that raw data and transforms it into a structured, prioritised set of actionable items. Analysis involves refinement (breaking down high-level needs), validation (prototyping), and prioritisation—often using the MoSCoW method (Must have, Should have, Could have, Won't have).

**Fun Fact:** None for this slide.

**Narrative Transition:** Within these requirements, we must distinguish between what the system does and how it performs.

---

## Slide 21: Functional vs. Non-Functional Requirements

**Narrative Link:** This distinguishes between behaviours (functional) and quality attributes (non-functional).

**Key Concepts:** Functional Requirements (What it does); Non-Functional Requirements (How it performs); Quality Attributes; Examples (Auth vs. Speed)

**Speaker Notes:** Functional requirements specify the behaviours or tasks the system must perform, such as "allowing a user to log in with a password". Non-functional requirements (NFRs) describe quality attributes and constraints, such as "the system must respond within 2 seconds" or "comply with WCAG 2.1 accessibility". NFRs often affect the entire system and are critical for a positive user experience, whereas functional requirements are often module-specific.

**Fun Fact:** None for this slide.

**Narrative Transition:** In Agile projects, these requirements are often bundled together into User Stories.

---

## Slide 22: User Stories in Agile Projects

**Narrative Link:** This provides the Agile implementation of the requirements concepts we just covered.

**Key Concepts:** User Story Format; End-User Perspective; Acceptance Criteria; Product Backlog

**Speaker Notes:** In Agile, requirements are captured as user stories: simple descriptions told from the user's perspective, in the form "As a [type of user], I want [an action] so that [benefit or reason]". The three examples are from a healthcare setting: a patient booking an appointment, a doctor accessing a medical history to provide informed care, and a doctor sending electronic prescriptions. Stories come with acceptance criteria, the testable conditions that must be met for a story to be considered "done". The complete set of stories forms the product backlog, which is constantly reviewed to reflect current priorities.

**Fun Fact:** None for this slide.

**Narrative Transition:** User stories are a key part of the broader focus on User Experience.

---

## Slide 23: User Experience (UX) Considerations

**Narrative Link:** UX focuses on the interaction design and user satisfaction, complementing functional analysis.

**Key Concepts:** User Research; Personas; Wireframing; Usability Testing

**Speaker Notes:** User Experience (UX) focuses on making interactions intuitive, accessible, and satisfying. This involves User Research (interviews and surveys), creating Personas to represent different user types, and Wireframing to visualise the interface. Finally, Usability Testing with real users identifies pain points before the final product is built. While functional analysis ensures the system works correctly, UX ensures it is easy and satisfying to use.

**Fun Fact:** None for this slide.

**Narrative Transition:** Once a system is built and deployed, it enters the critical phase of evolution and maintenance.

---

## Slide 24: Software Evolution and Maintenance

**Narrative Link:** This returns to our opening theme: the continuous process of keeping software useful over time.

**Key Concepts:** Software Evolution Definition; Sustaining Asset Value; Legacy Systems; Continuous Adaptation

**Speaker Notes:** Software evolution is the process of continuously adapting systems to meet changing requirements, rectify faults, and enhance performance. It is vital for sustaining the value of software assets; without it, systems become obsolete and difficult to maintain. As technology and requirements change, any system can become a legacy system: one that is critical to day-to-day operations but based on outdated technology. The goal of evolution is to prevent the system degradation that inevitably occurs in dynamic business environments. The detailed notes also cover Lehman's laws of software evolution and ITIL practices.

**Fun Fact:** None for this slide.

**Narrative Transition:** Swanson categorised the specific ways we implement this evolution through different types of change.

---

## Slide 25: Types of Software Change

**Narrative Link:** This provides a taxonomy for the maintenance activities that drive evolution.

**Key Concepts:** Corrective (fixing failures); Adaptive (environmental changes); Perfective (efficiency, performance and maintainability); Preventative (refactoring)

**Speaker Notes:** In 1976, Swanson identified three types of change: corrective (fixing processing, performance, and implementation failures), adaptive (responding to changes in the data or processing environment), and perfective (reducing processing inefficiency, enhancing performance, and improving maintainability). A fourth category, preventative, involves proactive refactoring to reduce technical debt and make the code easier to modify in the future. Regular refactoring is an investment that ensures the system remains robust and agile, capable of evolving efficiently to meet future needs.

**Fun Fact:** None for this slide.

**Narrative Transition:** We conclude by summarising the key takeaways and providing resources for further study.

---

## Slide 26: Summary

**Narrative Link:** This slide summarises the unit, linking systems, lifecycles, requirements, and evolution.

**Key Concepts:** Lifecycle models (Waterfall, V-Model, Spiral); Requirements engineering (elicitation, analysis, UX); Software maintenance and evolution

**Speaker Notes:** Today we have covered the essential journey of software from a systems theory foundation through the various SDLC models and into the ongoing process of evolution. We saw that structured models such as Waterfall, V-Model, and Spiral remain vital in safety-critical and regulated industries. We explored how clear requirements and UX design bridge the gap between users and developers, and how the four types of software change, together with proactive maintenance, combat the natural entropy of code.

**Fun Fact:** None for this slide.

**Narrative Transition:** To finish, here are the sources and further reading for the unit.

---

## Slide 27: References

**Narrative Link:** This closing slide collects the resources for the unit, so students can follow up on the models and sources mentioned today.

**Key Concepts:** Further reading; Primary sources for the SDLC models and software change

**Speaker Notes:** For deeper insights, including detailed notes on Lehman's laws and ITIL practices, point students to the module resource site at https://edinburgh-napier.github.io/SET09102/notes/unit3_lifecycles/. The other rows are the original sources for the spiral model (Boehm, 1986), the waterfall approach (Royce, 1970), the types of software change (Swanson, 1976), the laws of software evolution (Herraiz et al., 2013), and the microservices architecture site. Thank you for your time.

**Fun Fact:** None for this slide.

**Narrative Transition:** This is the end of the unit.
