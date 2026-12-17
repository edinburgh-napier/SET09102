---
title: "Unit 6 Speaker Notes - Building Applications"
---

<!-- Build to Word with:
     pandoc source/U6_Building-Applications.notes.md -o "U6 Speaker Notes - Building Applications.docx" -->

## Slide 1: Building Applications

**Narrative Link:** This is the opening slide of the unit, so there is no earlier lecture to link back to. The earlier units covered code quality, processes, lifecycles, agile methods and testing; this unit looks at everything else that goes into building an application.

**Key Concepts:** Software engineering as a human-centric discipline; the human, design, data, environment, documentation, testing and deployment practices that decide whether an application succeeds.

**Speaker Notes:** Welcome everyone. Today we are exploring the multifaceted process of building applications. We often get caught up in the syntax and the architecture, but success depends on understanding the complex web of human relationships, emotions and interactions that shape every project, from team dynamics to stakeholder management. Communication and collaboration are not just "soft skills"; they are fundamental to productivity and to avoiding time-consuming rework. If we ignore the human element, projects struggle regardless of how good the code is. The unit then moves on to design, data, environments, documentation, testing and deployment.

External example: The concept of Psychological Safety, popularised by Google's Project Aristotle, shows that the highest-performing teams are those where members feel safe to take risks (Source: https://rework.withgoogle.com/guides/understanding-team-effectiveness/steps/foster-psychological-safety/).

**Fun Fact:** None for this slide.

**Narrative Transition:** To manage these human relationships effectively, we first need to identify exactly who has a stake in our work.

---

## Slide 2: The Stakeholder Landscape

**Narrative Link:** Building on the "human factors" introduced on the opening slide, this slide defines the specific groups of people involved.

**Key Concepts:** Definition of a stakeholder; the systematic stakeholder analysis process; identifying resistance and negative interests.

**Speaker Notes:** A stakeholder is any person, group or organisation with an interest in a project. While the client who sets the requirements and provides the funding is the most obvious, many other parties have concerns that can derail a project if ignored. Identifying these early through stakeholder analysis helps avoid unexpected setbacks and resistance. The process is systematic: identify all possible stakeholders, assess their interests and impact levels, evaluate their importance and influence, outline assumptions and risks, and finally define their level of participation.

External example: In a healthcare app project, stakeholders would include not just the hospital administration (the client), but also doctors (users), patients (end users) and government regulators (compliance). The Project Management Institute has resources on identifying these roles (Source: https://www.pmi.org/learning/library/stakeholder-analysis-pivotal-role-7371).

**Fun Fact:** None for this slide.

**Narrative Transition:** Once we have a list of stakeholders, we need a visual way to prioritise our communication with them.

---

## Slide 3: Mapping Stakeholder Influence

**Narrative Link:** This slide provides the analytical tool, the influence-importance matrix, to carry out the analysis described on the previous slide.

**Key Concepts:** The influence-importance matrix; engagement strategies (manage closely, keep satisfied, keep informed, monitor); sociopolitical risk management.

**Speaker Notes:** Understanding who holds power and who matters most to project success requires careful analysis. The matrix is a visual tool for prioritising engagement. Influence runs up the vertical axis and importance along the horizontal axis. High influence and high importance stakeholders are the key players: engage them actively and communicate regularly, because they can make or break the project. High influence and low importance stakeholders should be kept satisfied through regular updates; their power demands respect, though project success does not depend on them. Low influence and high importance stakeholders should be kept informed and engaged; their needs matter greatly even if they lack direct control. Low influence and low importance stakeholders need only minimal monitoring, with periodic updates. Mapping stakeholders this way lets us include sociopolitical risks in project planning, identifying who has the power to stop a project and who is critical for its success. The picture is an illustration only: the small stakeholder labels inside it are not reliable, so use the four quadrants.

External example: A city-wide infrastructure software project might find that local residents have low influence but high importance for long-term success, which calls for a "keep informed" strategy (Source: https://www.mindtools.com/pages/article/newPPM_07.htm).

**Fun Fact:** None for this slide.

**Narrative Transition:** While external stakeholders are vital, the internal human factor, the team itself, is the engine of the project.

---

## Slide 4: Team Dynamics and Performance

**Narrative Link:** We move from external stakeholder management to the internal human dynamics of the development team.

**Key Concepts:** Trust and respect as productivity drivers; toxic environments and their cost; balanced team structures (junior, mid-level and senior).

**Speaker Notes:** Team dynamics profoundly influence how teams function. Teams built on trust and respect collaborate effectively and support one another, whereas conflict and negative interactions create toxic environments that stall progress and damage morale. A common pitfall is allowing certain members to dominate decision-making without considering others' input, which decreases motivation for the rest of the team. A balanced team including junior, mid-level and senior developers fosters mentorship and skill development, whilst an imbalanced team risks inefficiencies and technical debt.

External example: Tuckman's stages of group development (forming, storming, norming, performing) explain how teams evolve (Source: https://warwick.ac.uk/services/ldc/resource/leadership/tuckman/).

**Fun Fact:** None for this slide.

**Narrative Transition:** One of the best ways to ensure a team does not become stagnant or narrow-minded is to embrace diversity.

---

## Slide 5: The Power of Diversity and Inclusion

**Narrative Link:** Following the discussion on team health, this slide explores how diverse perspectives improve the technical output.

**Key Concepts:** Broader perspectives for innovation; avoiding groupthink; more comprehensive solutions from varied backgrounds.

**Speaker Notes:** Diversity is a technical asset. Teams with members from different backgrounds approach features and problems in varied, innovative ways, leading to more comprehensive solutions. Without a commitment to inclusion, teams risk groupthink, where assumptions go unchallenged and creativity and fresh ideas are stifled. Diverse teams challenge assumptions and explore alternatives, so the software we build works for a wider, more realistic range of users.

External example: The groupthink phenomenon, originally studied by Irving Janis, explains how a desire for harmony leads to poor decision-making. The Harvard Business Review discusses why diverse teams are smarter (Source: https://hbr.org/2016/11/why-diverse-teams-are-smarter).

**Fun Fact:** None for this slide.

**Narrative Transition:** Fostering this environment requires leadership styles that empower rather than restrict.

---

## Slide 6: Leadership and Management Styles

**Narrative Link:** We conclude the human factors section by looking at the leadership styles that manage the teams and stakeholders discussed so far.

**Key Concepts:** Empowerment and autonomy; the dangers of micromanagement; the Hawthorne Effect.

**Speaker Notes:** Leadership style is the primary lever for team performance. Leaders who empower teams, encourage autonomy and provide guidance create positive, high-functioning environments, and supportive project managers who listen to concerns and facilitate solutions maintain morale and productivity. In contrast, micromanagement or an absence of leadership leads to frustration and demotivation. The Hawthorne Effect suggests that adaptability and attention to working conditions can significantly improve morale and productivity.

External example: Servant leadership, where the leader's primary goal is to serve the team, is often cited as the ideal model for agile development (Source: https://www.greenleaf.org/what-is-servant-leadership/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Having established the human foundation, we now move to the technical creative process: software design.

---

## Slide 7: Design Activities Overview

**Narrative Link:** This marks a shift from human factors to the technical design phase of building applications.

**Key Concepts:** An iterative, creative process; high-level design compared with low-level design; abstract system description.

**Speaker Notes:** Software design is fundamentally a creative process requiring skill and experience, not a rigid procedure. Designers must think iteratively, keep options open until later stages, and make creative leaps from adequate to excellent solutions. We divide the activities into high-level design, an abstract description of the system, using appropriate diagrams to capture structure and relationships without building any software, and low-level design, which gives the implementation details of how those structures and processes work in practice.

External example: The Double Diamond design model (discover, define, develop, deliver) illustrates this creative, iterative process (Source: https://www.designcouncil.org.uk/our-resources/the-double-diamond/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Let us look closer at the categories that make up a high-level design.

---

## Slide 8: High-Level Design Categories

**Narrative Link:** This expands on the high-level design definition from the previous slide, giving a technical breakdown.

**Key Concepts:** Architecture design (block diagrams); component design; abstract specification; data structure design; interface design (APIs and UI); algorithm design.

**Speaker Notes:** High-level design involves several categories. Architecture design defines the major components and their communication patterns, with block diagrams capturing the structure. Component design details the major components using UML diagrams and other methods. Abstract specification decomposes components using user stories, design patterns and similar methods. Data structure design covers data modelling, relational or non-relational, and transfer structures. Interface design specifies data exchange across component boundaries, including UI design and software interfaces such as APIs. Algorithm design produces optimised deterministic routines, often using sequence diagrams and state charts.

External example: Using Swagger (OpenAPI) for API interface design is an industry standard; the documentation shows how interfaces are specified abstractly (Source: https://swagger.io/docs/specification/about/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Beyond the core structure, a high-level design must also account for critical operational requirements such as security.

---

## Slide 9: Additional High-Level Considerations

**Narrative Link:** This adds the final layers to high-level design, focusing on security, environment and output.

**Key Concepts:** Security by design (authentication and role-based access); hardware operating environments; reports and output data.

**Speaker Notes:** A comprehensive design must consider security from the outset, including authentication, role-based access and general data protection strategies. We also specify the hardware environment to ensure the software runs reliably across the intended platforms. Finally, we must consider reports and output: how formatted output data will be produced and presented to the end user.

External example: OWASP publishes a list of proactive security controls that every high-level design should follow (Source: https://owasp.org/www-project-proactive-controls/).

**Fun Fact:** None for this slide.

**Narrative Transition:** With the high-level "what" defined, we move to the low-level "how".

---

## Slide 10: Low-Level Design Approaches

**Narrative Link:** This moves from the abstract high-level design to the practical, implementation-focused low-level design.

**Key Concepts:** Design-to-schedule and design-to-tools; process-oriented compared with data-oriented design; object-oriented design.

**Speaker Notes:** Low-level design implements the high-level design, describing how things are done rather than what needs doing, and several complementary perspectives guide the choices. Design-to-schedule prefers simpler designs so that time-constrained projects meet their deadlines. Design-to-tools lets the preferred toolset predetermine certain aspects of the design. Process-oriented design models the processes first and then determines the data structures they need, while data-oriented design prioritises the data structures over the processes. The most common perspective is object-oriented design, which models the system as interacting software objects with properties and methods.

External example: Data-oriented design is frequently used in high-performance game development to optimise CPU cache usage (Source: https://unity.com/dots).

**Fun Fact:** None for this slide.

**Narrative Transition:** Let us look more closely at the fundamentals of object-oriented design.

---

## Slide 11: Object-Oriented Design Fundamentals

**Narrative Link:** This expands on object-oriented design, the most common approach mentioned on the previous slide.

**Key Concepts:** Objects (state and behaviour); classes as abstract definitions; identifying classes from the nouns in requirements.

**Speaker Notes:** In object-oriented design we model systems as sets of interacting objects. Each object has associated data (properties) and behaviour (methods). A class defines an object type abstractly, and instantiation creates complex data structures populated with relevant data. Most classes correspond to real-world objects, people, places or events. A practical tip: you can often identify potential classes from the nouns and noun phrases in user requirements or interviews. In the example sentence, "When a need is identified, the Disaster Response Team Leader will approve the creation of an operational team to address it", the three classes are Need, Disaster Response Team Leader and Operational Team.

External example: In a library system, Book, Member and Loan are all nouns that would become classes.

**Fun Fact:** None for this slide.

**Narrative Transition:** Once classes are identified, we must define how they relate to one another through hierarchies.

---

## Slide 12: Class Hierarchies and Relationships

**Narrative Link:** Building on the definition of classes, this slide explains inheritance and composition.

**Key Concepts:** Inheritance and parent and child classes; refinement and generalisation; object composition.

**Speaker Notes:** Object-oriented design uses class hierarchies to represent special cases through inheritance. Common features sit in parent classes, while specific features appear in child classes. Refinement splits a class into subclasses for convenient handling of different object types, and generalisation creates a more general parent class. Whether these actions are needed depends on the project requirements, so remember the KISS (keep it simple) and YAGNI (you are not going to need it) principles. Object composition represents relationships between classes: for example, a Volunteer class might include a previousMissions method, assuming a Mission class exists with appropriate relationships.

External example: A Vehicle parent class refined into Car and Truck subclasses is a classic inheritance example (Source: https://www.geeksforgeeks.org/inheritance-in-java/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Designing the logic is one half; designing the data storage is the other.

---

## Slide 13: Database Design Approaches

**Narrative Link:** This transitions from code objects to persistent data storage.

**Key Concepts:** Relational databases (tables and SQL); non-relational (NoSQL) databases (complex objects); performance trade-offs.

**Speaker Notes:** Choosing a database depends on your data structure. Relational databases represent data as tables with defined relationships; they require conversion between object-oriented and relational structures and are optimised for complex data structures with strong performance characteristics. Non-relational (NoSQL) databases store data as complex objects matching the object-oriented structures, so objects are stored and retrieved directly without conversion; they perform better for simple data structures with few nested objects. While NoSQL offers flexibility, relational models dominate the market because of their strong consistency and ACID transactions.

External example: MongoDB (NoSQL) and PostgreSQL (relational) each have a "when to use" guide (Source: https://www.mongodb.com/nosql-explanation/nosql-vs-sql).

**Fun Fact:** None for this slide.

**Narrative Transition:** Since relational databases are the industry standard, let us look at how we model them.

---

## Slide 14: Relational Database Modelling

**Narrative Link:** This expands on the relational database approach mentioned on the previous slide.

**Key Concepts:** Entity-relationship diagrams; primary keys (unique identifiers); foreign keys (relationships).

**Speaker Notes:** Relational databases can be modelled top-down, similar to building class hierarchies from user interviews, and the iterative process continues until no further changes emerge. We use entity-relationship diagrams (ERDs), which closely resemble simplified UML class diagrams. Every table needs a primary key, often an auto-generated integer, to identify its rows uniquely. Relationships are represented by foreign keys, where a value in a child table matches the primary key of a parent table. Relational structures follow mathematical rules and can be validated through normalisation.

External example: A Customer table (parent) and an Orders table (child) linked by a customer ID (Source: https://www.lucidchart.com/pages/ER-diagram-symbols-and-meaning).

**Fun Fact:** None for this slide.

**Narrative Transition:** Technical design must always be balanced with the user's perspective, which brings us to user experience.

---

## Slide 15: User Experience Design Principles

**Narrative Link:** This shifts from back-end design (data and objects) to front-end user experience (UX).

**Key Concepts:** User-centred design (personas and empathy mapping); usability and simplicity (cognitive load); consistency and familiarity.

**Speaker Notes:** UX design is about how users interact with and feel about our software. For software engineers, understanding UX principles ensures that software is functional, intuitive, accessible and enjoyable; UX covers the entire user journey, including usability, efficiency, accessibility and satisfaction. We practise user-centred design, using personas, user stories and empathy mapping to understand user needs and challenges. Our goal is usability: software that first-time users find easy, with minimal cognitive load through intuitive navigation and clear workflows, tested with real users. We also rely on consistency, reusing familiar patterns such as a gear icon for settings, to reduce the learning curve.

External example: Jakob Nielsen's ten usability heuristics are a widely used reference for interface design (Source: https://www.nngroup.com/articles/ten-usability-heuristics/).

**Fun Fact:** None for this slide.

**Narrative Transition:** UX is not just about layout; it is also about how the system responds and who can use it.

---

## Slide 16: Feedback, Accessibility, and Performance

**Narrative Link:** This continues the UX discussion, focusing on responsiveness and inclusivity.

**Key Concepts:** Feedback and responsiveness; accessibility (WCAG guidelines); performance and efficiency.

**Speaker Notes:** Users need clear feedback: loading animations, progress bars and success messages confirm that their actions are being processed, and hover states, error messages and validation prompts keep interactions smooth and predictable. We must also prioritise accessibility, following the WCAG guidelines by providing alternative text, supporting keyboard navigation and ensuring adequate colour contrast, and testing with automated tools. Finally, performance is a UX feature: optimising loading times, reducing response times and using lazy loading and efficient data management directly affect user satisfaction.

External example: The W3C Web Content Accessibility Guidelines give specific technical standards for contrast and keyboard navigation (Source: https://www.w3.org/WAI/standards-guidelines/wcag/).

**Fun Fact:** None for this slide.

**Narrative Transition:** To build and deploy these designs, developers must master their working environment.

---

## Slide 17: Managing Paths and Environments

**Narrative Link:** This moves from the design of the product to the developer's own environment.

**Key Concepts:** Absolute and relative paths; the PATH environment variable; the project root and hidden files.

**Speaker Notes:** Managing paths, root directories and environment variables keeps projects under control. Developers must keep a clear mental map of every environment in use, whether switching between development, staging and production or handling different configurations across operating systems. Applications live in specific file system locations: absolute paths start at the top level, relative paths start at the current working directory, and the PATH environment variable lists the common executable locations. Specific directories act as project roots, keeping projects independent and self-contained, although different tools may use different root concepts within the same project. Configuration and state held in hidden files (names starting with a dot) is context-dependent and environment-specific, so it must not be committed to shared repositories.

External example: A file containing local database passwords should always be listed in your .gitignore. GitHub provides template .gitignore files (Source: https://github.com/github/gitignore).

**Fun Fact:** None for this slide.

**Narrative Transition:** Environment management is particularly tricky when dealing with shared and local databases.

---

## Slide 18: Database Architecture Patterns

**Narrative Link:** This connects environment management to how databases are deployed and kept in step.

**Key Concepts:** Shared and local databases (SQLite); database independence; migration scripts.

**Speaker Notes:** Databases typically operate independently from the application code, managed by separate software and often running on different host machines. This separation enables sharing between applications, independent scaling and specific security measures. Shared databases give multiple users access to the same dataset, ensuring consistency across platforms, which is essential for web applications and enterprise systems. Local databases suit single-user access or local caching; SQLite provides relational structures via standard SQL with local file storage, and each developer needs their own copy during development. To keep every environment in step we use migration scripts: database changes defined as code. In this module the migrations are managed with Flyway, which uses versioned SQL files such as V1__create_users.sql and V2__add_full_name.sql and applies those that have not yet been run, in version order.

External example: Flyway applies versioned migrations and records them in a schema history table (Source: https://flywaydb.org/documentation/).

**Fun Fact:** None for this slide.

**Narrative Transition:** This brings us to the core of most modern software: data-driven functionality.

---

## Slide 19: Data-Driven Application Fundamentals

**Narrative Link:** This synthesises the earlier discussions on data storage into a cohesive strategy.

**Key Concepts:** Persistence between executions; storage choices (file system, local database, central database); relational (ACID) compared with NoSQL (flexibility).

**Speaker Notes:** All applications handle data that must persist between executions, and the choice of storage depends on data structure, access patterns, scalability requirements and transaction needs. The ring has four segments. Large, unstructured data such as images, videos and documents suits file system storage, which is cost-effective for massive amounts of data, especially with cloud services. A local database gives quick, reliable access on the same device, ideal for mobile and desktop applications and offline functionality with minimal setup. Relational databases offer strong consistency and ACID transactions, while NoSQL provides flexibility and scalability for unstructured data. A central database is needed when multiple users require concurrent access to shared data, as in web applications, enterprise systems and collaborative tools.

External example: Amazon S3 is a widely used service for cloud-based file storage (Source: https://aws.amazon.com/s3/).

**Fun Fact:** None for this slide.

**Narrative Transition:** To maintain these complex systems over time, clear documentation is non-negotiable.

---

## Slide 20: Documentation Best Practices

**Narrative Link:** This shifts from building the application to documenting it for future maintenance.

**Key Concepts:** Stakeholder-specific documentation (technical readers and end users); incomplete documentation as technical debt; consistent tooling.

**Speaker Notes:** Documentation is for the reader, not the author. Different stakeholders need different information: technical stakeholders need the application structure, API endpoints and coding conventions, while end users need tutorials or reference material. UML diagrams should be maintained alongside code development. Incomplete documentation is technical debt, so enforce completion before a pull request is accepted. Tools such as Javadoc extract documentation from source code comments, with standard comment blocks describing purpose, parameters and return values, which minimises developer effort. Teams must use consistent diagram tools such as Draw.io or Mermaid to avoid ambiguity and confusion.

External example: ReadTheDocs hosts documentation for thousands of open-source projects (Source: https://readthedocs.org/explore/).

**Fun Fact:** None for this slide.

**Narrative Transition:** One of the best ways to reduce documentation effort is to use an automated tool, which for Java is Javadoc.

---

## Slide 21: Javadoc Documentation Tool

**Narrative Link:** This introduces the specific tool, Javadoc, that automates the documentation practices just discussed.

**Key Concepts:** Automatic extraction from source code comments; HTML output; class hierarchy pages; cross-referencing.

**Speaker Notes:** Javadoc is the standard documentation tool for the Java projects in this module. The javadoc tool is included in the JDK, and Android Studio can also run it from the Tools menu. It extracts documentation directly from the comment blocks that start with /** and generates HTML pages with a navigation bar and a search field. Options control the output directory, the source directory and the visibility of the members to include. Javadoc has no built-in diagram generator, but it does generate a class hierarchy page and shows the inheritance of each class on its own page, and it links related code elements automatically (for example with @see and the link tag). Because the documentation is generated from the code, it stays in step with the code. Doxygen is a general-purpose alternative that supports several languages and can read Javadoc-style comments, so it is worth considering for projects that combine languages.

External example: The generated pages and the options are described in Oracle's Javadoc tool documentation (Source: https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html).

**Fun Fact:** None for this slide.

**Narrative Transition:** To make Javadoc work, we need to know the comment syntax it looks for.

---

## Slide 22: Javadoc Comment Examples

**Narrative Link:** This provides the code-level syntax for the Javadoc tool.

**Key Concepts:** Comment blocks (/** ... */); the tags @param, @return, @throws and @see; documenting methods and classes.

**Speaker Notes:** Javadoc relies on special comment blocks that start with /** and end with */, placed directly above the class or method they describe. The first sentence is used as the summary. Block tags describe the details: @param explains each input, @return the result, @throws the conditions under which an exception is thrown, and @see cross-references related items. The method example comes from the WeatherService class in the unit notes, and the class example shows a class-level comment, where a paragraph tag starts further detail. Javadoc comments can include HTML, which is why the example uses a paragraph tag. By keeping the comments next to the code, we minimise the effort of maintaining a comprehensive API reference. The slides show abridged versions; the unit notes contain the complete class.

External example: Oracle's Javadoc tool documentation lists every tag and option (Source: https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html).

**Fun Fact:** None for this slide.

**Narrative Transition:** While Javadoc handles the code documentation, UML tools help us document the broader design.

---

## Slide 23: UML Diagram Tools and Standards

**Narrative Link:** This connects back to the design activities, focusing on visual documentation standards.

**Key Concepts:** UML (Unified Modelling Language); Draw.io compared with Mermaid and other tools; common diagram types (class, sequence, ERD, component).

**Speaker Notes:** UML provides standardised visual representations of software systems, and consistent tooling ensures team members can read and contribute to the design documentation. Draw.io (diagrams.net) is a free, web-based tool with extensive shape libraries. Mermaid generates diagrams from text inside Markdown. Lucidchart offers collaborative diagramming with real-time editing, and PlantUML generates diagrams from code, which suits version control. The common diagram types are class diagrams, which show object-oriented structure; sequence diagrams, which illustrate interactions over time; entity-relationship diagrams, which model database relationships; and component diagrams, which display the system architecture. Consistency is key: teams must standardise on specific tools so that everyone can view and edit the diagrams.

External example: The Mermaid Live Editor is a good place to practise text-to-diagram generation (Source: https://mermaid.live/).

**Fun Fact:** None for this slide.

**Narrative Transition:** For these diagrams and documents to be useful, they must be version-controlled just like our code.

---

## Slide 24: Version Control for Documentation

**Narrative Link:** This integrates documentation into the standard development workflow.

**Key Concepts:** Documentation as code; synchronisation with code changes; CI/CD deployment of documentation.

**Speaker Notes:** Documentation should be version-controlled alongside code to maintain consistency and track changes over time. The benefits are change tracking (who modified the documentation and when), collaboration (several team members can contribute at once), synchronisation with code changes, and the ability to roll back to a previous version. The best practices are to store the documentation in the same repository as the code, to use Markdown for text-based documentation that diffs well, to include documentation updates in pull requests so that a pull request is not accepted without them, and to automate documentation deployment with CI/CD pipelines. In short, treat documentation with the same rigour as source code: review it, test it and maintain it continuously.

External example: MkDocs is a static site generator for building project documentation from Markdown files stored in Git (Source: https://www.mkdocs.org/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Once the code and documentation are ready, we must prove that the application actually works through testing.

---

## Slide 25: Testing and Quality Assurance

**Narrative Link:** This shifts to the quality phase of the development lifecycle.

**Key Concepts:** Testing levels (unit, integration, system, acceptance); test-driven development; benefits of automated testing; quality metrics.

**Speaker Notes:** Testing ensures that software meets requirements and functions correctly, and a comprehensive strategy catches bugs early and maintains code quality throughout development. Unit testing checks individual components in isolation, integration testing verifies that components work together, system testing validates the complete system against requirements, and acceptance testing confirms that the software meets user needs. Many teams adopt test-driven development (TDD), writing the tests before the functionality, so that the code is testable and meets its specification from the start. Automated testing gives faster feedback, consistent execution, regression prevention (new code breaking old features) and continuous integration support. Metrics such as code coverage, defect density, test pass rates and performance benchmarks help teams measure and improve quality. This repeats ground from the testing unit.

External example: For Java, JUnit 5 is the standard unit testing framework (Source: https://junit.org/junit5/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Testing is a core part of a larger automation strategy known as DevOps.

---

## Slide 26: Deployment and DevOps Practices

**Narrative Link:** This is the final technical stage: moving the tested application into production.

**Key Concepts:** CI/CD pipelines; DevOps principles; infrastructure as code; deployment strategies; containerisation.

**Speaker Notes:** Modern development needs efficient deployment processes and DevOps practices to deliver updates quickly and reliably. CI/CD pipelines automate building, testing and deploying code changes, which reduces manual errors and accelerates delivery. The key DevOps principles are automation of repetitive tasks, monitoring of application performance and user behaviour, collaboration that breaks down the silos between development and operations, and infrastructure as code, which manages infrastructure through version-controlled configuration. Deployment strategies include blue-green deployment (two identical environments for zero-downtime updates), canary releases (a gradual roll-out to a subset of users) and rolling updates (updating instances incrementally). Containerisation with Docker and Kubernetes gives consistent environments across development, testing and production. The DevOps unit covers these topics in depth.

External example: GitHub Actions is a popular CI/CD tool built directly into the repository (Source: https://docs.github.com/en/actions).

**Fun Fact:** None for this slide.

**Narrative Transition:** We have covered the full journey from human factors to final deployment. Let us summarise.

---

## Slide 27: Summary

**Narrative Link:** This is the final wrap-up of the key themes from the unit.

**Key Concepts:** A holistic view of building applications; the key takeaways (human factors, design, UX, environments and data, documentation, testing and DevOps).

**Speaker Notes:** To summarise, building applications is a holistic endeavour. It starts with human factors such as stakeholder management, team dynamics and diversity, and moves through high-level and low-level design, with UX principles keeping the user in view. Proper environment management and database architecture support scalable applications. Finally, we maintain quality through documentation, using Javadoc and UML diagrams, and through testing, DevOps and CI/CD for reliable delivery.

External example: The Software Engineering Body of Knowledge (SWEBOK) is an international reference for these professional practices (Source: https://www.computer.org/education/bodies-of-knowledge/software-engineering).

**Fun Fact:** None for this slide.

**Narrative Transition:** Thank you for your time. Are there any questions?

---

## Slide 28: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit, the Javadoc tool and the Flyway documentation.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit6_applications/. They cover human factors, design, data-driven applications, paths and environments, and documentation in full, including the complete WeatherService Javadoc example. The Javadoc tool documentation and the Flyway documentation are linked for further reading.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 6. The next unit looks at DevOps, building on the deployment practices introduced here.
