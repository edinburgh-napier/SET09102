---
title: "Unit 1 Speaker Notes - Code Quality"
---

<!-- Build to Word with:
     pandoc source/U1_Code-Quality.notes.md -o "U1 Speaker Notes - Code Quality.docx" -->

## Slide 1: Code Quality

**Narrative Link:** This is the opening slide of the first unit, so there is no earlier lecture to link back to. Open by saying what the unit covers and why it matters for the rest of the module.

**Key Concepts:** Introduction to writing robust, maintainable, and scalable code.

**Speaker Notes:** Welcome. Today we address Code Quality. As Martin Fowler famously stated, while any fool can write code a computer understands, good programmers write code that humans can understand. Quality is not just about functionality; it is about creating systems that are elegant, efficient, and adaptable to change.

External example: Beyond the sources, code quality is often measured against the ISO/IEC 25010 standard, which defines characteristics like maintainability and portability (Source: https://iso25000.com/index.php/en/iso-25000-standards/iso-25010).

**Fun Fact:** None for this slide.

**Narrative Transition:** To achieve this high standard of quality, we must first understand the foundational principles that guide our technical decisions.

---

## Slide 2: Why Principles Matter

**Narrative Link:** We just defined code quality; now we examine the best practices required to reach that standard.

**Key Concepts:** Guiding decisions, improving quality, and supporting collaboration.

**Speaker Notes:** Principles are not rigid rules but foundational guidelines. They help us navigate complexity and make trade-offs, such as performance versus scalability. By providing a common language, they make teamwork more effective and ensure the software remains maintainable as requirements evolve.

**Fun Fact:** None for this slide.

**Narrative Transition:** Among the most vital frameworks for these decisions are the five SOLID principles.

---

## Slide 3: SOLID Principles

**Narrative Link:** These principles represent the specific framework mentioned in the previous slide to ensure predictability and reliability.

**Key Concepts:** Five guidelines for maintainable and flexible software.

**Speaker Notes:** SOLID is an acronym for five design guidelines: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion. These promote modular code by reducing dependencies between components.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let’s begin with the first letter of the acronym: the Single Responsibility Principle.

---

## Slide 4: Single Responsibility Principle

**Narrative Link:** As the first of the SOLID set, SRP is the primary tool for reducing the cluttered code mentioned in our introduction.

**Key Concepts:** A class should have only one reason to change.

**Speaker Notes:** SRP means a class should have one job or responsibility. This focuses the code, improves testability by reducing dependencies, and makes the system more modular.

**Fun Fact:** None for this slide.

**Narrative Transition:** To see why this is necessary, let’s look at a common violation of this principle.

---

## Slide 5: SRP: Problem Example

**Narrative Link:** This illustrates the "fragile code" risks discussed in the SRP theory on the previous slide.

**Key Concepts:** Violating SRP with an Invoice class that handles two concerns.

**Speaker Notes:** Here, the Invoice class handles both generation and email sending. This is fragile because a change in the email provider requires modifying the invoice logic.

**Fun Fact:** None for this slide.

**Narrative Transition:** We can fix this by refactoring the class into two distinct units.

---

## Slide 6: SRP: Solution

**Narrative Link:** This applies the "separation of concerns" concept introduced on Slide 4.

**Key Concepts:** Separating concerns into InvoiceGenerator and EmailSender.

**Speaker Notes:** By creating separate classes, we ensure each has a single responsibility. This simplifies maintenance and allows us to test the generator without worrying about the email logic.

**Fun Fact:** None for this slide.

**Narrative Transition:** While SRP organises single classes, the Open/Closed Principle governs how we expand the whole system.

---

## Slide 7: Open/Closed Principle

**Narrative Link:** Like SRP, OCP aims to minimize the risk of breaking stable code.

**Key Concepts:** Open for extension, closed for modification.

**Speaker Notes:** OCP states that you should add new features by extending behaviour, not by modifying existing, tested code. This promotes scalability without introducing regressions.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's examine a scenario where adding a new feature requires us to break this principle.

---

## Slide 8: OCP: Problem Example

**Narrative Link:** This example demonstrates the unscalable complexity warned about in our OCP overview.

**Key Concepts:** An InvoicePrinter class that requires modification for every new format.

**Speaker Notes:** This class uses if/else logic to handle formats. Every time a new format (like XML) is added, the original code must change, increasing the risk of bugs.

**Fun Fact:** None for this slide.

**Narrative Transition:** We resolve this by using abstractions to allow for new printer types.

---

## Slide 9: OCP: Solution

**Narrative Link:** This introduces the interfaces that were hinted at in the OCP theory slide.

**Key Concepts:** Using an interface (InvoicePrinter) for scalability.

**Speaker Notes:** By introducing InvoicePrinter, we can add as many formats as we like without touching the existing logic. The system is now modular and adaptable.

**Fun Fact:** None for this slide.

**Narrative Transition:** Next, we must ensure that our subclasses are as reliable as the interfaces they implement via the Liskov Substitution Principle.

---

## Slide 10: Liskov Substitution Principle

**Narrative Link:** While OCP allows for extension, LSP ensures those extensions don't break polymorphism.

**Key Concepts:** Subclasses must be substitutable for their base classes.

**Speaker Notes:** LSP ensures that a programme remains correct when a subclass stands in for a superclass. We must honour the contract established by the base class.

**Fun Fact:** None for this slide.

**Narrative Transition:** A classic violation of this principle involves the "Bird" hierarchy.

---

## Slide 11: LSP: Problem Example

**Narrative Link:** This illustrates the unreliable substitution mentioned in the LSP theory.

**Key Concepts:** A Penguin class that inherits from Bird but throws an exception on fly().

**Speaker Notes:** Since a Bird is expected to fly, a Penguin that throws an error breaks the contract. Developers would need to add messy checks to see if a bird can actually fly before calling the method.

**Fun Fact:** None for this slide.

**Narrative Transition:** We can fix this by separating the flying behaviour from the bird itself.

---

## Slide 12: LSP: Solution

**Narrative Link:** We are using the "refactoring by abstraction" technique seen in our OCP solution.

**Key Concepts:** Moving behaviour to an Flyable interface.

**Speaker Notes:** We remove fly() from the base class and use an interface for those birds that can fly. Now, a Penguin can substitute for a Bird for shared actions like eat() without unexpected outcomes.

**Fun Fact:** None for this slide.

**Narrative Transition:** Managing these interfaces leads us to the Interface Segregation Principle.

---

## Slide 13: Interface Segregation Principle

**Narrative Link:** LSP showed us that not all birds fly; ISP teaches us not to force irrelevant methods onto any client.

**Key Concepts:** Clients should not be forced to depend on unused interfaces.

**Speaker Notes:** ISP advocates for small, cohesive interfaces. Large "fat" interfaces bundle unrelated methods, leading to tighter coupling and unnecessary complexity.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at an interface that tries to do too much for its workers.

---

## Slide 14: ISP: Problem Example

**Narrative Link:** This "Fat" interface is a direct violation of the cohesion goal discussed on the previous slide.

**Key Concepts:** A single Worker interface for both humans and robots.

**Speaker Notes:** A RobotWorker is forced to implement takeBreak(), which is irrelevant. This reduces flexibility and leads to UnsupportedOperationExceptions.

**Fun Fact:** None for this slide.

**Narrative Transition:** We fix this by splitting the interface into focused capabilities.

---

## Slide 15: ISP: Solution

**Narrative Link:** This mirrors the separation of responsibilities we first saw in SRP.

**Key Concepts:** Splitting one interface into several focused ones.

**Speaker Notes:** We create interfaces like Worker, Restable, and Automatable. Now, workers only implement what they actually need, promoting better decoupling.

**Fun Fact:** None for this slide.

**Narrative Transition:** The final SOLID principle, Dependency Inversion, brings all these decoupling ideas together.

---

## Slide 16: Dependency Inversion Principle

**Narrative Link:** DIP is the logical conclusion of using abstractions like the ones we used for OCP, LSP, and ISP.

**Key Concepts:** High-level modules should depend on abstractions, not concrete details.

**Speaker Notes:** DIP reduces tight coupling. Both high-level business logic and low-level details (like databases) should depend on abstract interfaces.

**Fun Fact:** None for this slide.

**Narrative Transition:** A common violation involves direct database dependencies.

---

## Slide 17: DIP: Problem Example

**Narrative Link:** This "Tight Coupling" is exactly what we aimed to avoid with the DIP theory.

**Key Concepts:** UserService directly depending on MySQLDatabase.

**Speaker Notes:** Here, the high-level UserService is locked to a specific database. This makes testing difficult and swapping to MongoDB impossible without changing the service.

**Fun Fact:** None for this slide.

**Narrative Transition:** We solve this by inverting the dependency using an interface.

---

## Slide 18: DIP: Solution

**Narrative Link:** This uses Dependency Injection, a key implementation of DIP mentioned on Slide 16.

**Key Concepts:** Introducing an Database abstraction.

**Speaker Notes:** We inject Database into the service. Now, the UserService is insulated from changes to low-level details.

**Fun Fact:** None for this slide.

**Narrative Transition:** While SOLID is vital, we must also consider other essential principles like DRY and KISS.

---

## Slide 19: Other Essential Principles

**Narrative Link:** These principles complement SOLID by addressing simplicity and redundancy.

**Key Concepts:** DRY, KISS, YAGNI, and Law of Demeter.

**Speaker Notes:** DRY (Don’t Repeat Yourself) eliminates redundancy. KISS (Keep It Simple, Stupid) avoids over-engineering. YAGNI (You Aren’t Gonna Need It) prevents premature development. The Law of Demeter encourages objects to only talk to immediate "friends".

**Fun Fact:** None for this slide.

**Narrative Transition:** These principles form the basis for Design Patterns, which are proven solutions to common problems.

---

## Slide 20: Design Patterns

**Narrative Link:** If principles are the "rules," patterns are the pre-built solutions that follow those rules.

**Key Concepts:** Reusable solutions (Creational, Structural, Behavioural).

**Speaker Notes:** Patterns like the Singleton or Observer encapsulate best practices. They provide a shared vocabulary for developers.

External example: A common structural pattern is the Adapter Pattern, which allows two incompatible interfaces to work together (Source: https://refactoring.guru/design-patterns/adapter).

**Fun Fact:** None for this slide.

**Narrative Transition:** To keep our code aligned with these patterns and principles, we use Refactoring Techniques.

---

## Slide 21: Refactoring Techniques

**Narrative Link:** Refactoring is how we fix the KISS or DRY violations we identified earlier.

**Key Concepts:** Improving internal structure without changing external behaviour.

**Speaker Notes:** Refactoring simplifies logic and removes technical debt. Techniques include Extract Method or Extract Class.

**Fun Fact:** None for this slide.

**Narrative Transition:** Refactoring is often triggered by the discovery of Code Smells.

---

## Slide 22: Code Smells

**Narrative Link:** Smells indicate where principles (like SRP or DIP) are being violated.

**Key Concepts:** Clues that something may be wrong (Long Method, Feature Envy).

**Speaker Notes:** A code smell is a suspicion of untidy code. Identifying smells like Large Class or Duplicated Code allows us to refactor before technical debt accumulates.

**Fun Fact:** None for this slide.

**Narrative Transition:** Removing smells is a core part of the Clean Code philosophy.

---

## Slide 23: Clean Code Principles

**Narrative Link:** Clean code is the ultimate goal of using principles, patterns, and refactoring.

**Key Concepts:** Readability, meaningful names, and self-documenting code.

**Speaker Notes:** Clean code is intuitive. It prioritises meaningful names and small functions so that the code essentially documents itself.

**Fun Fact:** None for this slide.

**Narrative Transition:** To ensure this readability is consistent across a team, we apply Coding Standards.

---

## Slide 24: Coding Standards

**Narrative Link:** Standards provide the consistency needed for the "collaboration" we discussed on Slide 2.

**Key Concepts:** Naming conventions, indentation, and error handling.

**Speaker Notes:** Standards ensure all developers "speak the same language". This includes using PascalCase for classes and camelCase for methods and variables. It fosters inclusivity by reducing barriers for new team members.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's wrap up with a summary of our journey toward high-quality software.

---

## Slide 25: Summary

**Narrative Link:** We’ve moved from broad principles to specific patterns and clean code practices.

**Key Concepts:** Foundational principles as the key to long-term success.

**Speaker Notes:** Code quality results from applying principles contextually and refactoring continuously. The true test of clean code is whether someone else can easily understand and modify it.

**Fun Fact:** None for this slide.

**Narrative Transition:** Thank you for your time. Are there any questions?

---

## Slide 26: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit contain every Java example shown in the lecture, with further reading.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit1_code_quality/. They contain the complete, compilable versions of the SOLID examples (the slides show abridged versions), plus the sections on design patterns, refactoring techniques, code smells and coding standards. Encourage students to run the examples in Android Studio and to try breaking each principle deliberately.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 1. The next unit looks at the processes and workflows that keep a team's code quality high.
