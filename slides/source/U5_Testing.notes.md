---
title: "Unit 5 Speaker Notes - Testing"
---

<!-- Build to Word with:
     pandoc source/U5_Testing.notes.md -o "U5 Speaker Notes - Testing.docx" -->

## Slide 1: Testing

**Narrative Link:** This is the opening slide of the unit, so there is no earlier lecture to link back to. Open by saying what the unit covers and why it matters.

**Key Concepts:** Agile testing fundamentals, unit testing and behaviour-driven development (BDD).

**Speaker Notes:** Welcome everyone. Today we are looking at software engineering with a focus on testing. The unit takes you from the basics of unit testing, where we verify individual methods, to collaborative, high-level techniques such as BDD. We will look at why testing is a non-negotiable part of agile development and how it keeps our code robust, maintainable and aligned with business needs.

External example: to see why testing matters from day one, consider how a simple error in an untested financial module could lead to significant data loss (Source: https://www.atlassian.com/software-testing/history-of-software-testing).

**Fun Fact:** None for this slide.

**Narrative Transition:** To understand the philosophy behind our approach, let's look at why code without tests is fundamentally problematic.

---

## Slide 2: The Critical Role of Testing

**Narrative Link:** This slide expands on the "why" mentioned in the introduction and gives the philosophy for the whole unit.

**Key Concepts:** Verifiable code, code quality versus testing, and continuous improvement.

**Speaker Notes:** As Michael Feathers famously stated, "Code without tests is bad code." It does not matter how pretty or well-encapsulated your object-oriented design is: without tests you lack the evidence that your code works. Tests let us change the behaviour of our code quickly and verifiably. Without them, developers are flying blind and cannot tell whether the codebase is improving or degrading over time.

External example: refactoring a complex legacy system without a test suite often leads to regression bugs, where fixing one thing breaks three others (Source: https://en.wikipedia.org/wiki/Working_Effectively_with_Legacy_Code).

**Fun Fact:** None for this slide.

**Narrative Transition:** Now that we have established that tests are essential, let's see how they fit into agile development.

---

## Slide 3: Testing in Agile Development

**Narrative Link:** Building on the importance of testing, we now contrast how testing is handled in traditional and agile models.

**Key Concepts:** The traditional approach (testing at the end), agile integration and iterative testing.

**Speaker Notes:** In traditional development, such as Waterfall as it is often perceived, testing was a final, isolated phase and was frequently rushed or cut when deadlines approached. Agile integrates testing throughout the process. It is woven into every sprint, which gives early detection of defects, continuous feedback and alignment with evolving requirements. The callout makes the point that each feature is verified immediately after development, so a team can keep up a steady delivery without sacrificing quality.

External example: in a Scrum team, a developer might write and run tests for a single feature several times a day, so every change is verified at once (Source: https://agilemanifesto.org/).

**Fun Fact:** None for this slide.

**Narrative Transition:** To achieve this level of integration, agile teams use several specific practices, which we outline next.

---

## Slide 4: Agile Testing Practices

**Narrative Link:** We move from the general agile mindset to the specific technical practices used to maintain quality during sprints.

**Key Concepts:** Test-driven development (TDD), behaviour-driven development (BDD) and automated regression testing.

**Speaker Notes:** There are three main practices. In TDD we write the test before the code, so that we only build what is necessary. BDD focuses on the user's perspective, defining behaviours in a human-readable format to bridge the gap between business and technology. Automated regression testing re-runs the test suites to make sure new changes have not broken existing features. Testing is not only the job of dedicated testers: developers, testers and stakeholders all contribute to defining and validating requirements.

External example: a team might use BDD to define a login feature with a business analyst before the developer starts the first TDD cycle (Source: https://www.techtarget.com/searchsoftwarequality/tip/TDD-vs-BDD-vs-ATDD-and-other-Agile-development-techniques).

**Fun Fact:** None for this slide.

**Narrative Transition:** To master these practices, we must first understand the most basic building block: unit testing.

---

## Slide 5: Unit Testing Fundamentals

**Narrative Link:** We narrow our focus from broad agile practices to unit tests, the foundation of everything that follows.

**Key Concepts:** The happy path, unit-level testing and robustness.

**Speaker Notes:** A naive developer plans only for the happy path, where nothing goes wrong and users behave perfectly. In reality users do things that seem incomprehensible to the developer, so many potential errors are overlooked. Unit testing addresses this at the smallest level: individual methods or functions that cannot be broken down further. The smaller and simpler the unit, the easier it is to verify. These tests are a reality check, forcing engineers to handle exceptions and to ensure robustness under all input conditions.

External example: if you test a divide method, the happy path is dividing 10 by 2, but a unit test must also check what happens when you divide by zero (Source: https://en.wikipedia.org/wiki/Unit_testing).

**Fun Fact:** None for this slide.

**Narrative Transition:** To write these tests effectively, we need to understand their internal structure: the anatomy of a unit test.

---

## Slide 6: The Anatomy of a Unit Test

**Narrative Link:** We have defined what unit tests are; now we look at the five-step process for carrying one out.

**Key Concepts:** Setup (Arrange), define the expected result, call the method (Act), assert and teardown.

**Speaker Notes:** A unit test follows five stages. First, Setup: create the working context, such as loading test data or creating mock objects. Second, define the expected result by mapping known inputs to known outputs. Third, call the method and capture the result in a variable. Fourth, the assertion: verify that the returned value matches the expected value. Fifth, Teardown: remove the fixtures created during setup and clean up the environment, for example by deleting temporary files. The callout gives the shorthand: steps 1 and 2 arrange the test, step 3 acts and step 4 asserts.

External example: testing a shopping cart might arrange an item in the cart, act by calling calculateTotal(), and assert that the total equals the price of that item (Source: https://medium.com/@pjbgf/title-testing-code-ocd-arrange-act-assert-650c3e9b3d18).

**Fun Fact:** None for this slide.

**Narrative Transition:** During the Setup phase we often meet external dependencies, which brings us to mock objects.

---

## Slide 7: Mock Objects Explained

**Narrative Link:** This slide expands the Setup stage of the unit test anatomy, in particular how we handle external dependencies.

**Key Concepts:** Fake, mock and stub.

**Speaker Notes:** We use fakes to simulate real software objects purely for testing. Fake is the generic term and covers both stubs and mocks. A stub is a controllable replacement for a dependency, so you can test your code without dealing with the dependency directly. A mock is a fake that decides whether the test passes or fails, because the test asserts against it. The callout gives the bus tracker example: instead of waiting for natural conditions, a mock API delivers specific data on demand. These definitions follow the Microsoft testing best-practice page quoted in the unit notes.

External example: a bus tracker app could use a mock API that provides a constant stream of "bus arriving" data, rather than the developer standing at a bus stop waiting for a real bus (Source: https://martinfowler.com/articles/mocksArentStubs.html).

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's put these concepts into practice by looking at a real Java example.

---

## Slide 8: Example Unit Test in Java

**Narrative Link:** We now apply the anatomy of a unit test and assertions in a real framework.

**Key Concepts:** JUnit 5 imports, the @Test annotation, and assertEquals.

**Speaker Notes:** Here is a basic unit test in Java using JUnit 5. The slide shows an abridged version of the listing in the unit notes: the java.io imports are left out and the field is not marked private so the lines fit. Lines 1 and 2 import the @Test annotation and the assertion methods; the static import lets us write assertEquals without the class name. Line 4 defines the expected output and line 5 is the @Test annotation, which tells JUnit to run the method. In the Arrange step (lines 7 to 9) we save System.out and replace it with an in-memory buffer so that we can capture what the program prints. The Act step (lines 11 and 12) calls HelloWorld.main and captures the output in the result variable. The Assert step (line 13) uses assertEquals, with the expected value first and the actual value second. The finally block (lines 14 and 15) restores the original output stream whether or not the assertion succeeds; in JUnit 5 that teardown could move into an @AfterEach method.

External example: other frameworks use a similar attribute to mark test methods; in JUnit 5 the user guide lists all of the annotations (Source: https://junit.org/junit5/docs/current/user-guide/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Writing a test that passes is one thing, but writing good tests means following good practice.

---

## Slide 9: Good Practice for Unit Tests

**Narrative Link:** We move from technical syntax to the qualitative standards that keep a test suite maintainable.

**Key Concepts:** Clear test names (method, scenario, expected behaviour), avoiding magic strings, KISS, and focusing on value.

**Speaker Notes:** Good tests are self-documenting. Use descriptive, three-part names such as main_withNoArguments_printsHelloWorld(), so you know exactly what failed without reading the code. A name like testBasketValueDoesNotExceedMaxValueLimit() does the same job. Avoid magic strings, which are hard-coded literals that hide the intent of the test. Follow the KISS principle: test one thing simply, keep assertions to a minimum, ideally one, and avoid loops and conditionals inside a test. Finally, focus on value: do not waste time testing trivial code such as simple getters and setters.

External example: instead of test1(), use withdrawFunds_insufficientBalance_throwsException() (Source: https://blog.cleancoder.com/uncle-bob/2017/01/13/Unit731.html).

**Fun Fact:** None for this slide.

**Narrative Transition:** To measure value, we can look at the four pillars of unit test value.

---

## Slide 10: The Four Pillars of Unit Test Value

**Narrative Link:** This slide gives a framework for the "focus on value" idea from the previous slide.

**Key Concepts:** Protection against regressions, resistance to refactoring, maintainability and fast feedback.

**Speaker Notes:** According to Khorikov, a high-value test excels in four areas. Protection against regressions means that exercising more code in a test makes it more likely to find errors when the code changes. Resistance to refactoring is vital: tests should focus on behaviour, not implementation, so that they survive code restructuring. Maintainability means tests are simple, easy to understand and easy to run. Fast feedback means tests run quickly, because slow tests discourage developers from running them. The wedges of the ring carry icons only; the text beside it names them in the order top left, top right, bottom left, bottom right.

External example: a test that checks the result of a sort has high resistance to refactoring, whereas a test that checks which loop index was used has none (Source: https://www.manning.com/books/unit-testing).

**Fun Fact:** None for this slide.

**Narrative Transition:** Different kinds of test offer different balances of these pillars, which leads to trade-offs.

---

## Slide 11: Test Types and Trade-offs

**Narrative Link:** We compare end-to-end, trivial and brittle tests against the four pillars of value.

**Key Concepts:** End-to-end tests, trivial tests and brittle tests.

**Speaker Notes:** No single kind of test is perfect. End-to-end tests give high regression protection and resistance to refactoring because they test the whole system from the user's perspective, but they are comparatively slow. Trivial tests are fast and resistant to refactoring but rarely find real bugs. Brittle tests are closely tied to the implementation: they are fast and catch regressions, but break the moment you refactor. The goal is to maximise resistance to refactoring first, then choose between regression protection and speed. Eliminate brittleness wherever possible.

External example: a Selenium test of a website login is end-to-end; a test of a private helper method is likely to be brittle (Source: https://martinfowler.com/articles/practical-test-pyramid.html).

**Fun Fact:** None for this slide.

**Narrative Transition:** A common question follows: how many tests do we actually need?

---

## Slide 12: How Many Unit Tests?

**Narrative Link:** We move from the quality of tests to the quantity and the coverage strategy.

**Key Concepts:** Typical cases (the happy path), boundary or edge cases, and specific behaviours.

**Speaker Notes:** You cannot test every possible combination of inputs; for most data types it is practically impossible. Instead, focus on typical cases, the happy path, and on boundary cases. Boundary cases include extreme values, nulls and empty strings, where code is most likely to fail. You should also verify specific behaviours, such as a value limit on a shopping basket. A single method will generally have several unit tests, and the number of tests grows with the number of parameters. The callout restates the ideal: every combination in theory, typical and boundary cases in practice.

External example: if a method accepts ages 1 to 100, test 25 (typical), 1 and 100 (boundaries), and 0 and 101 (error conditions) (Source: https://en.wikipedia.org/wiki/Boundary_value_analysis).

**Fun Fact:** None for this slide.

**Narrative Transition:** One of the biggest obstacles to writing these tests is tight coupling, which we solve with dependency injection.

---

## Slide 13: Dependency Injection and Mocking

**Narrative Link:** We return to the Setup stage and to mocking, starting with the design problem that has to be solved first: coupling.

**Key Concepts:** Tight coupling, dependence on an implementation and hard-coded instances.

**Speaker Notes:** Tight coupling occurs when a class creates its own dependencies internally. For example, if a Report class creates a SqlDatabase object inside its constructor, it is tightly coupled to that database. That may work for small applications, but in larger systems you cannot test the Report logic without a real database running. The dark card gives the definition and the three points beside it set up the next slide. Decoupling is what makes effective unit testing possible.

External example: using the new keyword to create dependencies inside a class is the clearest sign of tight coupling (Source: https://en.wikipedia.org/wiki/Coupling_(computer_programming)).

**Fun Fact:** None for this slide.

**Narrative Transition:** To see why we must avoid this, let's look at the specific disadvantages of tight coupling.

---

## Slide 14: Disadvantages of Tight Coupling

**Narrative Link:** This slide justifies dependency injection by listing the pain points of tightly coupled code.

**Key Concepts:** Reduced flexibility, challenging testing, the ripple effect on maintenance, and limited reusability.

**Speaker Notes:** Tightly coupled code is fragile. Reduced flexibility means you cannot swap a real service for a mock in a test without rewriting the class. Challenging testing arises because you must set up the entire dependency just to test one small method. It also raises maintenance costs: a change in a low-level class, such as a database class, can force changes across the codebase, a ripple effect that adds cost and bug risk. Finally, your classes are not reusable, because they are bound to specific implementations.

External example: if your app is hard-coded to use the local file system, moving to cloud storage becomes a large, error-prone refactor.

**Fun Fact:** None for this slide.

**Narrative Transition:** The standard solution is the dependency injection (DI) design pattern.

---

## Slide 15: Dependency Injection Solution

**Narrative Link:** We give the technical solution to the problems raised on the previous two slides.

**Key Concepts:** Dependencies from an external source, Inversion of Control (IoC) and DI containers.

**Speaker Notes:** With dependency injection, instead of a class creating its own dependencies, they are provided from an external source, through a constructor or method parameter. This is a form of Inversion of Control, where a container or framework creates and manages the objects for you. In Java, Spring does this on the server and Dagger/Hilt does it on Android. This lets you inject a mock in a test or a real service in production without changing the dependent class.

External example: in Spring, you mark a class as a component and the framework supplies it to the classes that need it through their constructors. For a guide to the idea, see https://martinfowler.com/articles/injection.html.

**Fun Fact:** None for this slide.

**Narrative Transition:** There are several ways to inject dependencies, depending on your needs.

---

## Slide 16: Types of Dependency Injection

**Narrative Link:** We break down the technical variations of dependency injection.

**Key Concepts:** Constructor injection, method injection, setter injection and interface injection.

**Speaker Notes:** There are four main types of DI. Constructor injection is the most common and recommended: the service is provided as an argument to the client's constructor. In method injection the service is passed as a parameter to the method that needs it, which suits optional dependencies. In setter injection the client defines a setter so the dependency can change after construction. Interface injection is the most complex: the system context provides a framework for constructing service objects, with extra benefits such as tracking.

External example: if a class must have a dependency to function, use constructor injection; if the dependency is optional, setter injection may be appropriate.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at a code example of the most popular type: constructor injection.

---

## Slide 17: Dependency Injection Example

**Narrative Link:** This applies constructor injection and interfaces to a concrete design.

**Key Concepts:** The GamepadFunctionality interface, multiple implementations and creating the object in main.

**Speaker Notes:** In this video game example we decouple gamepad logic. We define an interface, GamepadFunctionality. The Gamepad class does not care whether you are using an Xbox, PlayStation or Steam controller; it only needs something that implements the interface, supplied through its constructor. In main we create a SteamController and inject it into a Gamepad. The slide abridges the listing in the unit notes: it leaves out getGamepadName(), the PlaystationJoystick class and the getCurrentSettings() method of Gamepad. This makes the system modular and easy to test with a mock gamepad.

External example: this design lets a developer add a new controller simply by writing a new class, without touching the Gamepad code. It resembles the Strategy pattern (Source: https://refactoring.guru/design-patterns/strategy).

**Fun Fact:** None for this slide.

**Narrative Transition:** Now that we can inject dependencies, we can make full use of mocking.

---

## Slide 18: Understanding Mocking

**Narrative Link:** We return to mocking with a deeper understanding of why it is necessary.

**Key Concepts:** Predictable behaviour, isolation from external APIs and controlled input.

**Speaker Notes:** Code under test often relies on elements that are difficult to call directly, such as databases or external APIs. Setting up specific database records for every test is a major chore, and you cannot control what a third-party API returns from second to second. Mocking provides controllable stand-ins configured to behave predictably. A mock is created from a class or an interface definition, so it keeps the structure the code expects while you control the specific data it returns.

External example: mock a weather API so that it always returns "snowing", to test the snow-warning feature of your app whatever the weather outside.

**Fun Fact:** None for this slide.

**Narrative Transition:** In Java, the most popular tool for this is Mockito.

---

## Slide 19: Creating Mocks with Mockito

**Narrative Link:** This is a technical walkthrough of the ideas on the previous slide using a specific library.

**Key Concepts:** mock(), when().thenReturn(), and verify().

**Speaker Notes:** Mockito uses a fluent API. First we create a mock of an interface with mock(GamepadFunctionality.class). Then we use when(...).thenReturn(...) to say how it behaves: when getCurrentSettings() is called, return this dummy settings object. We pass the mock into GameDisplay, call showGamepadSettings() and assert that the display shows the expected vibration power. The code on the slide is the gamepad test from the unit notes. Mockito can also check interactions: verify(mock, times(1)) confirms that a method was called exactly once. The unit notes show this in a second example, a mock UserRepository whose getUserById(1) response is set up with when and then verified once; you can describe it here if time allows.

External example: verify(mockRepository, times(1)).save() ensures your code actually saved the data (Source: https://site.mockito.org/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Mocking is not only for Java; let's see Mockito alongside a Python equivalent.

---

## Slide 20: Mocking Frameworks

**Narrative Link:** We widen our scope to show that mocking is a general software engineering skill.

**Key Concepts:** Mockito (Java), unittest.mock (Python) and fluent APIs.

**Speaker Notes:** In Java, Mockito is the standard choice and is the one we use. It uses when(mock.method()).thenReturn(value) and verify() to check interactions, and it integrates well with JUnit. In Python, unittest.mock is built in; it uses attributes such as return_value and verification methods such as assert_called_once_with(). Whichever language you use, the goal is the same: isolate dependencies to improve code quality and reliability.

External example: Mockito is typically paired with JUnit, while Python's mock library is often used with pytest (Source: https://site.mockito.org/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Having covered unit testing and mocking, we turn to the method that ties them together: test-driven development.

---

## Slide 21: Test-Driven Development

**Narrative Link:** We move from how to test to when to test, introducing the test-first philosophy.

**Key Concepts:** Extreme Programming (1999), Kent Beck and minimally sufficient code.

**Speaker Notes:** Historically, testing was a supplementary activity that was often cut under pressure, and faulty code was released as a result. This changed in 1999 when TDD was introduced as part of Extreme Programming, and Kent Beck published an influential book on the topic in 2003. The core principle is simple but radical: write the test first, then write the minimally sufficient code to make it pass, and repeat until the application meets its acceptance criteria. TDD acts as a safety net against future bugs.

External example: TDD forces you to define what success looks like before you start building, which helps to prevent feature creep (Source: https://en.wikipedia.org/wiki/Test-driven_development).

**Fun Fact:** None for this slide.

**Narrative Transition:** The process is best visualised through the Red-Green-Refactor cycle.

---

## Slide 22: The Red-Green-Refactor Cycle

**Narrative Link:** This slide details the loop used in TDD.

**Key Concepts:** Red (failing), Green (passing) and Refactor (improving).

**Speaker Notes:** TDD is a three-step cycle. Red: write a test for a small piece of functionality. It must fail, because the code does not exist yet, and that confirms the test is set up correctly. Green: write just enough code, even ugly code, to make the test pass. Refactor: with the safety net of a passing test, improve the structure and readability, knowing the test will tell you at once if you break something. Repeat for each new piece of functionality, which builds features incrementally and confidently and fosters robust code and thoughtful design.

External example: when building a sort method, Red is the failing test, Green might be a simple, slow bubble sort, and Refactor is replacing it with a faster algorithm without breaking the test.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's see this in action with a simple Calculator example.

---

## Slide 23: TDD Calculator Example

**Narrative Link:** We apply the Red-Green-Refactor cycle to a small piece of code.

**Key Concepts:** Incremental development, a minimal implementation and documentation through tests.

**Speaker Notes:** Step 1, Red: we write the add_returnsSumOfTwoNumbers test. The comments show the Arrange, Act and Assert steps. It fails, because the Calculator class does not exist yet. Step 2, Green: we create the class and the add method with one line, return a + b, and the test passes. Step 3, Refactor, in the callout: we look for improvements. In this trivial case there is nothing to do, but in a complex scenario we would improve names, split methods or optimise the logic while the tests still pass. For subtraction we would repeat the cycle. The comments in the code explain why the test fails and what the minimal code does.

External example: this approach means you never write code that is not required by a test, which keeps the codebase lean.

**Fun Fact:** None for this slide.

**Narrative Transition:** While powerful, TDD is not a silver bullet: it has both benefits and challenges.

---

## Slide 24: Benefits and Critique of TDD

**Narrative Link:** We give a balanced view of TDD to help developers decide when to apply it.

**Key Concepts:** Built-in documentation, early bug detection, mindset shift and maintenance burden.

**Speaker Notes:** Benefits: tests act as built-in documentation, detect bugs early and give you confidence to refactor, and they keep the focus on requirements. Challenges: TDD needs a major mindset shift, because writing tests first feels unnatural at first. It can be time-consuming in complex systems and a maintenance burden if requirements change frequently. It is also not universal: it is poorly suited to exploratory or research projects where the goals are ambiguous. The callout says that effectiveness depends on project type, team expertise, codebase structure and stability of requirements.

External example: TDD is excellent for a stable payment engine but might be overkill for a rapidly changing experimental prototype.

**Fun Fact:** None for this slide.

**Narrative Transition:** As we wrap up, let's review the key takeaways from this session.

---

## Slide 25: Key Takeaways

**Narrative Link:** A summary of the major concepts from the whole 60 minutes.

**Key Concepts:** The four pillars of value, the five anatomy steps and the types of dependency injection.

**Speaker Notes:** Remember that testing is fundamental to agile development. Use the four pillars (protection, resistance, feedback and maintainability) to guide how you write tests. Follow the anatomy steps (setup, define, call, assert and teardown) to create reliable unit tests. Use dependency injection to decouple your code, making it modular and testable. The takeaway covers all four types from slide 16 (constructor, method, setter and interface injection). Close by encouraging students to embrace testing as a collaborative effort, integrate it throughout the development lifecycle, and use frameworks and patterns to build robust, professional software.

**Fun Fact:** None for this slide.

**Narrative Transition:** For those who want to go deeper, here are some final resources.

---

## Slide 26: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit, Khorikov's patterns, and the JUnit and Mockito documentation.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit5_testing/. They contain the complete versions of the Java examples (the slides show abridged versions). I also recommend Vladimir Khorikov's book on unit testing, and the JUnit 5 User Guide and the Mockito site for the tools used in the examples. The original notes also pointed to Microsoft's testing best-practice guidance; the unit notes keep that page only as the source of the fake, mock and stub definitions. Testing is a skill that takes practice, so integrate these patterns into your next project from day one. Thank you!

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 5. The next unit looks at building applications.
