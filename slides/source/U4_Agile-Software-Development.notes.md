---
title: "Unit 4 Speaker Notes - Agile Software Development"
---

<!-- Build to Word with:
     pandoc source/U4_Agile-Software-Development.notes.md -o "U4 Speaker Notes - Agile Software Development.docx" -->

## Slide 1: Agile Software Development

**Narrative Link:** This is the opening slide of the unit, so there is no earlier lecture to link back to. Introduce Agile as the alternative to the traditional, plan-driven methodologies met in the earlier units.

**Key Concepts:** Iterative approach, flexibility, collaboration and cross-functional teams.

**Speaker Notes:** Welcome to this session on Agile Software Development. At its heart, Agile is an iterative and flexible approach to building software. Unlike older methods that required every requirement to be set in stone at the start, Agile is designed specifically to adapt to changing requirements as the project evolves. Success in an Agile environment depends heavily on collaboration between cross-functional teams, where developers, testers and business stakeholders work in unison rather than in silos. A classic example of this in practice is the development of modern mobile apps, where user feedback is used to push out frequent updates. You can read more about these iterative lifecycles at https://edinburgh-napier.github.io/SET09102/notes/unit4_agile/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To understand how to apply these methods, we first need to explore the underlying "Agile Mindset".

---

## Slide 2: The Agile Mindset

**Narrative Link:** Building on the definition of Agile, this slide focuses on the attitude required to implement it effectively.

**Key Concepts:** Agile as an attitude; boundaries versus adaptability; Alistair Cockburn's perspective.

**Speaker Notes:** As Alistair Cockburn famously stated, "Agile is an attitude, not a technique with boundaries". This means we should not ask whether we can use Agile, but rather how we can act in an Agile way within our specific context. It is a move away from rigid, linear thinking towards a mindset that prioritises small, incremental changes and continuous feedback from both users and stakeholders.

**Fun Fact:** None for this slide.

**Narrative Transition:** This mindset represents a significant departure from traditional software development models, so let us contrast the two.

---

## Slide 3: Agile Versus Traditional Methods

**Narrative Link:** This slide contrasts the mindset discussed previously with the linear, traditional approaches such as Waterfall.

**Key Concepts:** Linear versus incremental delivery; risk reduction; efficiency and quality.

**Speaker Notes:** Traditional methodologies are often linear, meaning they follow a strict sequence that can struggle to manage the unexpected or uncertain. Agile, by contrast, focuses on incremental delivery. By delivering software in small pieces, teams can respond quickly to evolving needs and deliver high-quality software more efficiently. Because users and stakeholders give feedback continuously, the risks that come with late-stage changes are minimised. This approach helps avoid the "Waterfall trap", where a massive design is created in advance only to find months later that it does not meet actual user needs.

**Fun Fact:** None for this slide.

**Narrative Transition:** To guide this flexible approach, the Agile movement established a set of core principles and some frameworks that put them into practice.

---

## Slide 4: Core Agile Principles

**Narrative Link:** Now that we understand the mindset, we move to the principles that underpin it and to the frameworks that apply them.

**Key Concepts:** The four value statements (individuals and interactions, working software, customer collaboration, responding to change); Scrum, Kanban and Extreme Programming (XP) as practical frameworks.

**Speaker Notes:** The core of Agile is built on principles that shift focus away from rigid systems. We prioritise individuals and interactions over processes and tools, and working software over comprehensive documentation. Furthermore, we value customer collaboration over contract negotiation and responding to change over following a plan. It is important to remember that while the items on the right have value, we simply value the items on the left more. These principles are put into practice through frameworks such as Scrum, Kanban and Extreme Programming. Scrum is highly structured, using defined roles and time-boxed sprints. Kanban is a continuous flow system that uses visual boards to manage tasks as they move through the process. Extreme Programming prioritises technical excellence through practices such as pair programming. Each provides different tools to help teams be more responsive and collaborative. We return to each framework in detail later in the unit.

**Fun Fact:** None for this slide.

**Narrative Transition:** To understand why these ideas emerged, we must look at the historical problems they were designed to solve.

---

## Slide 5: The Agile Manifesto

**Narrative Link:** This slide explains the origin of the Manifesto and why traditional "structured methods" were criticised.

**Key Concepts:** Criticism of structured methods; the Waterfall oversimplification and the misreading of Royce's paper; the 2001 Manifesto as a paradigm shift.

**Speaker Notes:** Structured methods were often criticised for being too rigid to handle uncertainty. The Waterfall model became popular partly through an oversimplification of Winston Royce's original 1970 paper. That oversimplification downplayed the challenge of creating a comprehensive design before any development work began. By the 1980s, many pioneering figures recognised the need for a more nuanced, iterative approach. The final move came in 2001, with the publication of the Manifesto for Agile Software Development, which marked a major paradigm shift. It was the result of years of experimentation with methods such as RAD (Rapid Application Development) and DSDM (Dynamic Systems Development Method), and it formalised the values we use today to make software development more dynamic and human-centred.

**Fun Fact:** None for this slide.

**Narrative Transition:** Since 2001, Agile has moved from a niche idea to the industry standard.

---

## Slide 6: Agile Adoption Today

**Narrative Link:** This provides statistical evidence of the widespread adoption of the Agile paradigm introduced by the Manifesto.

**Key Concepts:** 94% of companies use Agile to some extent; 52% use it for most projects; it is the preferred approach.

**Speaker Notes:** Today, Agile has become the preferred approach for software projects in many companies. Research suggests that up to 94% of companies practise Agile to some extent. However, only 52% use it for the majority of their projects, which shows that the extent of adoption varies significantly. This highlights that while the values are widely accepted, fully implementing an Agile culture remains a work in progress for many organisations. The slide does not name its sources, so treat the figures as indicative.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let us take a closer look at the four values that these companies are trying to adopt.

---

## Slide 7: The Four Agile Values

**Narrative Link:** This slide re-introduces the four key value statements from the Manifesto for a more detailed exploration.

**Key Concepts:** A people-centred approach; a shift away from traditional methods; flexibility.

**Speaker Notes:** The four values are not just rules; they are guideposts for a more flexible, people-centred approach. They represent a conscious shift away from the heavy documentation and rigid planning of the past. By understanding these values, teams can move away from being "victims of events" and instead use "better rules" to navigate complexity. Note the form of each statement: the first part is what we value more, and the part after "over" is still valued, just less.

**Fun Fact:** None for this slide.

**Narrative Transition:** The first of these values places the focus squarely on the team members themselves.

---

## Slide 8: Individuals and Interactions Over Processes and Tools

**Narrative Link:** This is the first value from the previous slide, focusing on the human element.

**Key Concepts:** Human collaboration; communication as a success factor; problem-solving and innovation.

**Speaker Notes:** This value prioritises human collaboration and communication as the primary drivers of success. While processes and tools are important, they cannot replace the ability of team members to work together effectively. Emphasising interactions ensures that teams can quickly resolve problems, adapt to change and innovate. For instance, a quick face-to-face conversation is often more effective than a long email chain when a technical bug arises.

**Fun Fact:** None for this slide.

**Narrative Transition:** The second value addresses what we are actually trying to produce: the software itself.

---

## Slide 9: Working Software Over Comprehensive Documentation

**Narrative Link:** This is the second value, shifting focus from paperwork to product.

**Key Concepts:** Functional software; immediate value; product over paperwork.

**Speaker Notes:** Agile focuses on delivering functional software that meets actual user needs. In the past, teams might spend months writing exhaustive documentation that added no immediate value to the end user. We must be clear: this does not mean abandoning documentation entirely. It simply means the primary goal is always a working product, and essential documentation remains valuable. You can see how this prioritisation works in modern DevOps pipelines, where the "Definition of Done" always includes a working increment.

**Fun Fact:** None for this slide.

**Narrative Transition:** To know what to build, we must change how we interact with our customers.

---

## Slide 10: Customer Collaboration Over Contract Negotiation

**Narrative Link:** This third value builds on the need for interactions by focusing specifically on the customer relationship.

**Key Concepts:** Ongoing dialogue; evolving requirements; better customer satisfaction.

**Speaker Notes:** Instead of relying on rigid contracts signed at the start of a project, Agile encourages ongoing dialogue with the customer. This close collaboration ensures that customer feedback constantly shapes the product. By adapting to the customer's evolving requirements, we end up with more relevant software solutions and higher levels of satisfaction.

**Fun Fact:** None for this slide.

**Narrative Transition:** This leads directly to the final value: how we deal with the change that inevitably comes from this collaboration.

---

## Slide 11: Responding to Change Over Following a Plan

**Narrative Link:** This final value addresses the core Agile theme of flexibility introduced at the start of the unit.

**Key Concepts:** Embracing reality; empowered teams; "better rules".

**Speaker Notes:** Agile embraces the reality that requirements and priorities can shift mid-project. Rather than sticking to an outdated plan, teams are empowered to adapt to new information. However, a warning is necessary: do not misinterpret this. Agile does not mean you can forget about planning, and standardised processes still matter. Adapting to change does not mean being a continual victim of events. Agile is not the absence of rules or an excuse to forget planning; it is about having "better rules" that allow us to stay in control even when things change.

**Fun Fact:** None for this slide.

**Narrative Transition:** To make these four values practical, the Manifesto expanded them into twelve specific principles.

---

## Slide 12: The Twelve Agile Principles

**Narrative Link:** This slide moves from the four values to the twelve more detailed principles, starting with the first four.

**Key Concepts:** A framework for development; refinement into usable processes; principles 1 to 4 on delivery and collaboration.

**Speaker Notes:** On their own, the four values are too high-level to act as a complete framework for development. The Manifesto develops them into twelve principles, and named methodologies such as Scrum then refine them further into usable processes for daily work. We will go through the principles in three groups of four. Principle 1 states that our highest priority is customer satisfaction through early and continuous delivery. Principle 2 says we should welcome changing requirements, even late in development, to give customers a competitive advantage. Principle 3 emphasises delivering working software frequently, with a preference for shorter timescales of a few weeks. Principle 4 requires business people and developers to work together daily, bridging the gap between technical work and business goals.

**Fun Fact:** None for this slide.

**Narrative Transition:** The next group of principles focuses on the team environment and communication.

---

## Slide 13: Agile Principles Continued

**Narrative Link:** This slide covers principles 5 to 8, building on the human aspect of Agile.

**Key Concepts:** Motivated individuals (principle 5); face-to-face conversation (principle 6); working software as the measure of progress (principle 7); sustainable development (principle 8).

**Speaker Notes:** Principle 5 tells us to build projects around motivated individuals and trust them to get the job done. Principle 6 highlights that face-to-face conversation is the most efficient way to convey information. Principle 7 is crucial: working software is the primary measure of progress, not just completing tasks or documents. Principle 8 promotes sustainable development, meaning teams should maintain a constant pace indefinitely to avoid burnout.

**Fun Fact:** None for this slide.

**Narrative Transition:** The final four principles address technical excellence, simplicity and self-organisation.

---

## Slide 14: Final Agile Principles

**Narrative Link:** This concludes the twelve Agile principles introduced two slides ago.

**Key Concepts:** Technical excellence (principle 9); simplicity (principle 10); self-organising teams (principle 11); regular reflection (principle 12).

**Speaker Notes:** Principle 9 reminds us that continuous attention to technical excellence actually enhances agility by making code easier to change. Principle 10 is about simplicity, or "maximising the amount of work not done". Principle 11 suggests that the best architectures emerge from self-organising teams. Principle 12 states that teams must reflect regularly and adjust their behaviour to become more effective. This is often done through "retrospectives" in frameworks such as Scrum.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now that we have the principles, we need to address the common myth that Agile means "no rules".

---

## Slide 15: Controlling Agile Projects Through Iterations

**Narrative Link:** This slide clarifies the warning on the "Responding to Change" slide about the importance of structure in Agile.

**Key Concepts:** Agile is not a licence to work without rules; coordination is essential; requirements are clarified as knowledge accumulates.

**Speaker Notes:** A common misconception is that Agile means working without rules. In reality, Agile projects require just as much coordination as any other project. The difference is that we do not try to answer every design question in advance, because that is difficult, time-consuming and often futile. Instead, we assume the requirements will be clarified as the project accumulates knowledge through development. To do this without losing control, we use iterative development.

**Fun Fact:** None for this slide.

**Narrative Transition:** The most common way to structure this control is through the prototyping cycle.

---

## Slide 16: The Prototyping Cycle

**Narrative Link:** This provides a visual framework for the iterative development mentioned on the previous slide.

**Key Concepts:** Iterative development; the stages of a cycle (initial planning, sprint planning, analysis and design, implementation, evaluation); frequent delivery of product.

**Speaker Notes:** A project usually runs for several months, and a prototyping cycle (or iteration) structures that time to create opportunities to re-evaluate the work done so far and to check that the project is heading in the right direction. A typical cycle might last two weeks. The ring on the slide shows the stages in order: initial planning, then sprint planning, analysis and design, implementation and evaluation. At the end of every single cycle, a working prototype must be produced, which is often referred to as the frequent delivery of product. This is the practical application of Agile Principle 3.

**Fun Fact:** None for this slide.

**Narrative Transition:** Regularly delivering these prototypes provides several key benefits to the team and stakeholders.

---

## Slide 17: Benefits of Regular Delivery

**Narrative Link:** This slide expands on the evaluation stage of the prototyping cycle.

**Key Concepts:** Identify problems early; seek feedback; evaluate progress; refine the design; re-evaluate scope; plan the next stage.

**Speaker Notes:** Remember that a working prototype is produced at the end of each cycle: this is the frequent delivery of product. Delivering software regularly is about more than showing off progress. It allows us to identify problems early, before they become major obstacles. It is our chance to gather insights from stakeholders and users, assess work against goals, adjust our approach, and re-evaluate the project scope if necessary. It also lets us prepare for the next stage of development. This rhythm of delivery builds a sense of achievement within the team.

**Fun Fact:** None for this slide.

**Narrative Transition:** Because we cannot do everything at once, we need a method to decide which features to build in each cycle.

---

## Slide 18: MoSCoW Prioritisation

**Narrative Link:** This introduces a technique for the "re-evaluate scope" step mentioned on the previous slide.

**Key Concepts:** Must-Have: essential; Should-Have: important but not essential; Could-Have: nice to have; Won't-Have: not in current scope.

**Speaker Notes:** DSDM Atern defines MoSCoW, a four-level prioritisation scheme that controls the overall scope of a project and its iterative development. It is applied to the requirements that will be attempted during a timebox. Must-Haves are the definition of success: without them, the project fails. Should-Haves are important for quality, while Could-Haves are "nice to have" items that can be dropped if time runs out. Won't-Haves are explicitly excluded from the current scope to prevent the team from wasting time on non-priorities.

**Fun Fact:** None for this slide.

**Narrative Transition:** This prioritisation is essential because Agile changes how we balance the "Iron Triangle" of project management.

---

## Slide 19: The Iron Triangle in DSDM Atern

**Narrative Link:** This explains why we need the flexibility that MoSCoW prioritisation provides.

**Key Concepts:** Traditional approach: scope fixed, time and cost flexible; DSDM Atern: time and cost fixed, scope flexible; timeboxes.

**Speaker Notes:** In traditional projects, the scope is fixed, which often leads to missed deadlines and cost overruns. In an Agile framework such as DSDM Atern, we flip this. A prototyping cycle is a timebox with a fixed duration, so time is not a flexible quantity and missing deadlines is not permitted. The budget is also fixed. The only flexible dimension is scope. This is why MoSCoW is so important: it tells us exactly which features to drop to ensure we hit our fixed deadline.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let us look at how specific frameworks apply these concepts, starting with Extreme Programming.

---

## Slide 20: Extreme Programming

**Narrative Link:** This revisits one of the frameworks introduced on the Core Agile Principles slide in greater detail.

**Key Concepts:** Developed by Kent Beck in the 1990s; responsiveness to change; five values: communication, simplicity, feedback, courage and respect.

**Speaker Notes:** Extreme Programming (XP) was developed by Kent Beck in the 1990s to improve software quality and responsiveness to changing customer requirements. It emphasises frequent releases in short development cycles, and it is unique because of its heavy focus on engineering discipline. XP is guided by five values: communication, simplicity, feedback, courage and respect. These values ensure the team stays collaborative, avoids unnecessary complexity and maintains a close relationship with the customer.

**Fun Fact:** None for this slide.

**Narrative Transition:** XP achieves these goals through a set of very specific, high-discipline practices.

---

## Slide 21: Key XP Practices

**Narrative Link:** These are the practical applications of the XP values just discussed.

**Key Concepts:** Pair programming; test-driven development (TDD); continuous integration; the Planning Game.

**Speaker Notes:** XP is famous for its rigorous practices. Pair programming involves two developers working at one station, one "driving" and one "navigating", to improve code quality and share knowledge. Test-driven development requires writing an automated test before the actual code. Continuous integration means regularly merging code changes so that issues are detected early. The Planning Game is a strategic, back-and-forth negotiation between developers and customers to decide what to build next.

**Fun Fact:** None for this slide.

**Narrative Transition:** While XP focuses on engineering, Kanban focuses on the flow of work itself.

---

## Slide 22: Kanban Approach

**Narrative Link:** This provides a deeper look at the second framework introduced on the Core Agile Principles slide.

**Key Concepts:** Toyota manufacturing origins; continuous flow; visualising work; limiting work in progress (WIP); managing flow; continuous improvement.

**Speaker Notes:** Kanban originated in manufacturing at Toyota and was later adapted for software development to help teams visualise their work and streamline processes. Unlike Scrum, it is a continuous flow system without fixed-length sprints. Its most powerful rule is limiting work in progress (WIP). By restricting how many tasks can be "In Progress" at once, teams are forced to finish existing work before starting new things, which reduces bottlenecks and improves quality. Managing flow and regularly refining the process complete the picture.

**Fun Fact:** None for this slide.

**Narrative Transition:** The primary tool for managing this flow is the Kanban board.

---

## Slide 23: Kanban Board Example

**Narrative Link:** This slide visualises the "Visualising Work" idea from the previous slide.

**Key Concepts:** Columns as stages; cards as work items; transparency and collaboration.

**Speaker Notes:** A Kanban board provides a clear, shared view of every task in the system. Work items (cards) move through columns representing stages such as Backlog, In Progress, In Review and Done. This transparency allows the team to see at a glance where tasks are piling up. For instance, if the "In Review" column is full, the team knows they need to help the reviewers rather than start more development work.

**Fun Fact:** None for this slide.

**Narrative Transition:** Our final framework, Scrum, combines visual management with time-boxed iterations.

---

## Slide 24: Scrum Framework

**Narrative Link:** This revisits the most popular Agile framework, first mentioned on the Core Agile Principles slide.

**Key Concepts:** Sprints; Scrum ceremonies (sprint planning, daily stand-up, sprint review, retrospective); product backlog versus sprint backlog.

**Speaker Notes:** Scrum is a framework designed for complex projects. It breaks work down into sprints, which the slide describes as typically lasting two to four weeks (the diagram shows one to four weeks, so make clear that the length is a team decision within that range). Walk through the diagram: the product backlog feeds sprint planning, which selects the work for the sprint backlog. The team then works through the sprint, holding a daily stand-up to stay aligned. At the end we hold a sprint review of the working product, followed by a retrospective to reflect on how to improve in the next sprint.

**Fun Fact:** None for this slide.

**Narrative Transition:** Scrum's success relies on three clearly defined roles within the team.

---

## Slide 25: Scrum Roles and Responsibilities

**Narrative Link:** This provides the human structure for the Scrum framework.

**Key Concepts:** Product Owner: maximises value and manages the backlog; Scrum Master: facilitator and obstacle remover; Development Team: cross-functional and self-organising.

**Speaker Notes:** Success in Scrum depends on role clarity. The Product Owner acts as the bridge to the customer, managing the product backlog and deciding what to build to provide the most value. The Scrum Master is a "servant leader" who ensures the team follows Scrum principles, facilitates the ceremonies and removes any obstacles in their way. The Development Team is cross-functional and self-organising; they decide how to do the work and are collectively responsible for delivering the product increment.

**Fun Fact:** None for this slide.

**Narrative Transition:** With these three frameworks in mind, how do you choose the right one for your project?

---

## Slide 26: Choosing Your Agile Approach

**Narrative Link:** This slide compares the three frameworks (Scrum, Kanban and XP) discussed in the second half of the unit.

**Key Concepts:** Structure: sprints, flow or cycles; planning: sprint-based or just-in-time; roles; focus: process, workflow or engineering.

**Speaker Notes:** Choosing an approach depends on your team's needs. Scrum is best for teams that benefit from structured, predictable cycles. Kanban is ideal for handling unpredictable workloads or steady streams of requests. XP is the choice for teams that need strong engineering discipline and high-quality code. Many modern teams actually combine elements of all three, for example using a Scrum structure with a Kanban board for visibility.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let us pull the unit together with a short summary.

---

## Slide 27: Summary

**Narrative Link:** We have moved from the Agile mindset, through the values and principles, to the frameworks teams use in practice.

**Key Concepts:** Agile as an attitude; control through iteration; choosing a framework to fit the team.

**Speaker Notes:** We have covered the mindset, values, principles and frameworks of Agile Software Development. Agile is an attitude, expressed in four values and twelve principles. It is not an absence of rules: prototyping cycles, timeboxes and MoSCoW prioritisation keep a project under control while scope stays flexible. Finally, Scrum, Kanban and XP offer different structures, planning styles, roles and emphases, so choose the one that suits your team and project.

**Fun Fact:** None for this slide.

**Narrative Transition:** Finally, here is where to find the notes for further reading.

---

## Slide 28: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit give detailed guides on controlling projects, Scrum, Kanban and XP practices.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit4_agile/. They contain detailed guides on controlling projects, implementing Scrum and mastering XP practices. Thank you for your time.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 4. Thank you for your time. Are there any questions?
