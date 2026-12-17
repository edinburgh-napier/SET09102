# Unit 6: Building Applications

title: Unit 6: Building Applications

<!--
Source: slides/Building_Applications.pptx (27 Gamma slides) -> 28 slides on the Module template
(original slide 27, Summary and Resources, becomes a Summary slide and a References slide).
Pictures kept: slide 3 (influence-importance matrix) and slide 19 (four-segment ring). All others dropped.
Documentation slides 21 and 22 changed from Doxygen to Javadoc, as in notes/unit6_applications/documentation.md.
-->

## Slide 1: Building Applications
layout: Title

### 11 pill
UNIT 6

### 12 pill
60 MINUTES

### 1 plain
Software engineering extends far beyond writing code. This unit covers the human factors, design, data, environments, documentation, testing and deployment practices that decide whether an application succeeds.

## Slide 2: The Stakeholder Landscape
layout: Cards 2

### 10 card
What Is a Stakeholder?
A stakeholder is any person, group, or organisation with an interest in a project. Beyond the obvious client who sets requirements and provides funding, many other parties may have significant concerns. Identifying these interests through stakeholder analysis helps avoid unexpected setbacks and resistance.

### 11 card
Stakeholder Analysis
- Identify all possible stakeholders
- Assess their interests and impact levels
- Evaluate their importance and influence
- Outline assumptions and risks
- Define their participation level

## Slide 3: Mapping Stakeholder Influence
layout: Image + Text

### 13 pic
file: images/U6_s03.png
alt: Influence-importance matrix: a square grid with Influence on the vertical axis and Importance on the horizontal axis, divided into four quadrants. The top right quadrant is high influence, high importance; the top left is high influence, low importance; the bottom right is low influence, high importance; and the bottom left is low influence, low importance. Each quadrant holds icons standing for individual stakeholders. The small stakeholder labels inside the picture are not reliable, so the four quadrants are explained in the text beside it.
credit: Source to be confirmed

### 14 caption
The influence-importance matrix. Source to be confirmed.

### 1 text
The matrix prioritises stakeholder engagement:
- **High influence, high importance:** engage actively and communicate regularly. They can make or break the project.
- **High influence, low importance:** keep satisfied with regular updates.
- **Low influence, high importance:** keep informed and engaged.
- **Low influence, low importance:** monitor with minimal effort.

## Slide 4: Team Dynamics and Performance
layout: Cards 2

### 10 card
Trust and Respect
Team dynamics profoundly influence how teams function. Teams built on trust and respect collaborate effectively and support one another. Conflicts or negative interactions create toxic environments that stall progress and damage morale.

### 11 card
Balance and Participation
When certain members dominate decision-making without considering others' input, teams struggle with decreased motivation. Balanced teams of junior, mid-level and senior developers foster mentorship and skill development, whilst imbalanced teams risk inefficiencies and technical debt.

## Slide 5: The Power of Diversity and Inclusion
layout: Cards 2

### 10 card
Broader Perspectives
Teams including members from different backgrounds approach features and problems in varied, innovative ways, leading to more comprehensive solutions.

### 11 card
Avoiding Groupthink
Without commitment to inclusion, teams risk falling into groupthink, where creativity and fresh ideas are stifled. Diverse teams challenge assumptions and explore alternatives.

## Slide 6: Leadership and Management Styles
layout: Cards 2

### 10 card
Empowering Leadership
Leaders who empower teams, encourage autonomy, and provide guidance contribute to positive, high-functioning environments. Supportive project managers who listen to concerns and facilitate solutions maintain team morale and productivity.

### 11 card
Micromanagement and Adaptability
Micromanagement or an absence of leadership leads to frustration and demotivation. The Hawthorne Effect demonstrates how adaptability and attention to working conditions positively impact morale and productivity.

## Slide 7: Design Activities Overview
layout: Cards 2

### 10 card
High-Level Design
Abstract system description without building software, using appropriate diagrams to capture structure and relationships.

### 11 card
Low-Level Design
Implementation details describing how abstract structures and processes work in practice.

### 30 callout
Design is a creative process requiring skill and experience: think iteratively and keep options open until later stages.

## Slide 8: High-Level Design Categories
layout: Cards 3x2

### 10 card
Architecture Design
Major system components and their communication patterns. Block diagrams capture the structure.

### 11 card
Component Design
Detailed design of major components using UML diagrams and other appropriate methods.

### 12 card
Abstract Specification
Decomposition of major components using user stories, design patterns, and other appropriate methods.

### 13 card
Data Structure Design
Data modelling including relational or non-relational database design and transfer structure design.

### 14 card
Interface Design
Specification of data exchange across component boundaries, including UI design and software interfaces like APIs.

### 15 card
Algorithm Design
Optimised deterministic routines for specified purposes, often using sequence diagrams and state charts.

## Slide 9: Additional High-Level Considerations
layout: Cards 3

### 10 card
Security
Authentication, role-based access, and general data protection strategies must be designed from the outset.

### 11 card
Hardware Environment
Operating environment specifications ensure software runs reliably across intended platforms.

### 12 card
Reports and Output
Formatted output data requirements must be considered during design phases.

## Slide 10: Low-Level Design Approaches
layout: Cards 3x2

### 10 card
Low-Level Design
Implements the high-level design: how things are done, not what needs doing. Several perspectives guide the choices.

### 11 card
1. Design-to-Schedule
Time-constrained projects may prefer simpler designs to meet deadlines.

### 12 card
2. Design-to-Tools
Preferred toolsets may predetermine certain design aspects.

### 13 card
3. Process-Oriented
Models processes first, then determines required data structures.

### 14 card
4. Data-Oriented
Prioritises data structure design over processes.

### 15 card
5. Object-Oriented
Models systems as interacting software objects with properties and methods.

## Slide 11: Object-Oriented Design Fundamentals
layout: Cards 2

### 10 card
Objects and Classes
In OOD, software systems are modelled as sets of interacting objects, each with associated data (properties) and behaviour (methods). Classes define object types abstractly, and instantiation creates complex data structures populated with relevant data.

### 11 card
Finding the Classes
Most classes correspond to real-world objects, people, places, or events, and can be identified from user interviews through the nouns and noun phrases used. Example: "When a need is identified, the Disaster Response Team Leader will approve the creation of an operational team to address it."

### 30 callout
The example sentence contains three classes: Need, Disaster Response Team Leader and Operational Team.

## Slide 12: Class Hierarchies and Relationships
layout: Cards 3

### 10 card
Inheritance
Class hierarchies represent special cases through inheritance. Common features sit in parent classes, whilst specific features appear in child classes.

### 11 card
Refinement and Generalisation
Refinement splits classes into subclasses for convenient handling of different object types. Generalisation creates more general parent classes.

### 12 card
Object Composition
Composition represents relationships between classes. A Volunteer class might include a previousMissions method, assuming a Mission class exists with appropriate relationships.

### 30 callout
Whether to refine or generalise depends on project requirements: remember the KISS and YAGNI principles.

## Slide 13: Database Design Approaches
layout: Cards 2

### 10 card
Relational Databases
Data represented by tables with defined relationships. Requires conversion between object-oriented structures and relational structures. Optimised for complex data structures with strong performance characteristics.

### 11 card
Non-Relational Databases
Data represented as complex objects matching OO structures. Objects are stored and retrieved directly without conversion. Better performance for simple data structures with few nested objects.

## Slide 14: Relational Database Modelling
layout: Cards 3

### 10 card
Top-Down Modelling
Relational databases can be modelled top-down, similar to building class hierarchies from user interviews. The iterative process continues until no further changes emerge.

### 11 card
Entity-Relationship Diagrams
ERDs represent relationships between entities, closely resembling simplified UML class diagrams. Relational structures follow mathematical rules and can be validated through normalisation.

### 12 card
Primary and Foreign Keys
Primary keys uniquely identify rows, often using auto-generated integers. Foreign keys represent relationships, with values matching parent table primary keys.

## Slide 15: User Experience Design Principles
layout: Cards 3

### 10 card
User-Centred Design
Consider user needs, goals, and challenges throughout development. Understand usage context and create straightforward, effective solutions. Use personas, user stories, and empathy mapping.

### 11 card
Usability and Simplicity
Make software easy to use for first-time users. Minimise cognitive load through intuitive navigation, clear workflows, and logical content structures. Test with real users.

### 12 card
Consistency and Familiarity
Maintain consistency across layouts, navigation, buttons, colours, and terminology. Reuse familiar design patterns to help users recognise features quickly.

### 30 callout
UX covers the whole user journey: usability, efficiency, accessibility and satisfaction, so software is functional, intuitive and enjoyable.

## Slide 16: Feedback, Accessibility, and Performance
layout: Cards 3

### 10 card
Feedback and Responsiveness
Provide clear feedback on user actions through loading animations, progress bars, and success messages. Add hover states, error messages, and validation prompts.

### 11 card
Accessibility
Ensure software is usable by people with varying abilities. Follow WCAG guidelines: provide alternative text, support keyboard navigation, ensure adequate colour contrast. Test with automated tools.

### 12 card
Performance and Efficiency
Create software that performs efficiently and minimises wait times. Optimise loading times, reduce response times, ensure smooth transitions. Use lazy loading and efficient data management.

## Slide 17: Managing Paths and Environments
layout: Cards 3

### 10 card
Understanding Paths
Applications exist in specific file system locations. Absolute paths start at the top level; relative paths start at the current working directory. The PATH environment variable lists common executable locations.

### 11 card
Project Root Concept
Specific directories act as roots for individual projects, keeping them independent and self-contained. Different tools may use different root concepts within the same project.

### 12 card
Hidden Files Management
Configuration and state information in hidden files (starting with dots) must not be committed to shared repositories, as it is context-dependent and environment-specific.

### 30 callout
Keep a clear mental map of every environment in use: development, staging and production, and different operating systems.

## Slide 18: Database Architecture Patterns
layout: Cards 3

### 10 card
Shared Databases
Multiple users access the same dataset, ensuring consistency across platforms. Essential for web applications and enterprise systems requiring real-time data sharing.

### 11 card
Local Databases
Single-user access or local caching. SQLite provides relational structures via standard SQL with local file storage. Each developer needs their own copy during development.

### 12 card
Migration Scripts
Database changes are defined as versioned scripts kept with the code (for example Flyway's V2__add_full_name.sql). Running them applies the changes, keeping every environment consistent.

### 30 callout
Databases normally run independently of the application, often on separate hosts, which enables sharing, independent scaling and specific security measures.

## Slide 19: Data-Driven Application Fundamentals
layout: Image + Text

### 13 pic
file: images/U6_s19.png
alt: Ring divided into four segments, each with a small icon: top left a blank document for file system storage, top right a database icon for local database, bottom left a blank document for NoSQL versus relational, bottom right a cloud for central database. The four storage choices are explained in the text beside it.
credit: Source to be confirmed

### 14 caption
Four storage choices. Source to be confirmed.

### 1 text
Applications need data to persist between executions. The choice depends on data structure, access patterns, scalability and transactions:
- **File System Storage:** large, unstructured data such as images and video.
- **Local Database:** quick, reliable access on the same device, even offline.
- **NoSQL vs Relational:** ACID consistency or flexible scalability.
- **Central Database:** concurrent access to shared data.

## Slide 20: Documentation Best Practices
layout: Cards 3

### 10 card
Design Documentation
UML diagrams should be maintained alongside code development. Documentation is technical debt if incomplete: enforce completion before a pull request is accepted.

### 11 card
API Documentation
Tools like Javadoc extract documentation from source code comments. Standard comment blocks describe purpose, parameters, and return values, minimising developer effort.

### 12 card
Consistent Tooling
Teams must use consistent documentation tools like Draw.io or Mermaid. Consistency prevents ambiguity and confusion across the project.

### 30 callout
Different stakeholders need different documentation: structure, API endpoints and conventions for developers; tutorials or reference material for users.

## Slide 21: Javadoc Documentation Tool
layout: Cards 4

### 10 card
Automatic Generation
Javadoc is part of the JDK. It extracts documentation from /** ... */ comments to build the API documentation.

### 11 card
HTML Output
Generates HTML pages with a navigation bar and a search field. Visibility options control which members appear.

### 12 card
Class Hierarchies
Generates a class hierarchy page and shows the inheritance of each class on its own page.

### 13 card
Cross-referencing
Automatically links related code elements, for example with @see and {@link}.

### 30 callout
Doxygen is a general-purpose, multi-language alternative for projects that combine several languages.

## Slide 22: Javadoc Comment Examples
layout: Code 2-up

### 20 label
Documenting a method

### 21 label
Documenting a class

### 10 code
```java
/**
 * Fetches the weather forecast for
 * the specified location.
 *
 * @param location the coordinates
 * @return the forecast returned by
 *         the weather service
 * @throws IOException if the service
 *         cannot be reached
 */
public WeatherResponse getWeather(
        Coordinate location)
        throws IOException {
    return api.get("/weather/...");
}
```

### 11 code
```java
/**
 * Retrieves information from the
 * configured weather service using
 * HTTP.
 *
 * <p>The list of known locations is
 * fixed, whereas forecasts are
 * fetched on request.
 */
public class WeatherService {
    // Class implementation
}
```

### 30 callout
Tags: @param, @return, @throws, @see. The first sentence is the summary.

## Slide 23: UML Diagram Tools and Standards
layout: Cards 2

### 10 card
Popular Tools
- **Draw.io (diagrams.net):** free, web-based, with extensive shape libraries
- **Mermaid:** text-based diagrams integrated into Markdown
- **Lucidchart:** collaborative diagramming with real-time editing
- **PlantUML:** code-based diagram generation for version control

### 11 card
Diagram Types
- **Class diagrams:** show object-oriented structure
- **Sequence diagrams:** illustrate interactions over time
- **Entity-relationship diagrams:** model database relationships
- **Component diagrams:** display system architecture

### 30 callout
UML gives standard visual representations of software. Teams must standardise on specific tools so everyone can view and edit diagrams.

## Slide 24: Version Control for Documentation
layout: Cards 2

### 10 card
Benefits of Version Control
- **Change tracking:** see who modified documentation and when
- **Collaboration:** several team members contribute at once
- **Synchronisation:** keep documentation aligned with code changes
- **Rollback:** revert to previous versions if needed

### 11 card
Best Practices
- Store documentation in the same repository as code
- Use Markdown for text-based documentation that diffs well
- Include documentation updates in pull requests
- Automate documentation deployment with CI/CD pipelines

### 30 callout
Documentation as code: treat it with the same rigour as source code, so review it, test it and maintain it continuously.

## Slide 25: Testing and Quality Assurance
layout: Cards 2x2

### 10 card
Testing Levels
- **Unit:** components in isolation
- **Integration:** components together
- **System:** whole system against requirements
- **Acceptance:** meets user needs

### 11 card
Automated Testing Benefits
- Faster feedback on code changes
- Consistent test execution
- Regression prevention
- Continuous integration support

### 12 card
Test-Driven Development (TDD)
Write tests before implementing functionality. This ensures code is testable and meets specifications from the start.

### 13 card
Quality Metrics
Code coverage, defect density, test pass rates, and performance benchmarks help teams measure and improve software quality.

## Slide 26: Deployment and DevOps Practices
layout: Cards 2x2

### 10 card
CI/CD
Automate building, testing, and deploying code changes. CI/CD pipelines reduce manual errors and accelerate delivery.

### 11 card
Key DevOps Principles
- **Automation** of repetitive tasks
- **Monitoring** of performance and users
- **Collaboration** without silos
- **Infrastructure as Code**

### 12 card
Deployment Strategies
- **Blue-green:** two identical environments, zero downtime
- **Canary releases:** roll out to a subset of users
- **Rolling updates:** update instances incrementally

### 13 card
Containerisation
Docker and Kubernetes enable consistent environments across development, testing, and production.

## Slide 27: Summary
layout: Summary

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 card
People and Design
Stakeholder management, team dynamics and diversity drive project success, and design runs from high-level architecture to low-level detail.

### 11 card
Users and Data
UX principles keep software functional, accessible and enjoyable; sound environment management and database architecture support scalable applications.

### 12 card
Documentation and Delivery
Javadoc and UML diagrams document the code; testing, DevOps and CI/CD enable reliable delivery.

## Slide 28: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit6_applications/ |
| Javadoc tool | https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html |
| Flyway documentation | https://flywaydb.org/documentation/ |
