# Unit 1: Code Quality

title: Unit 1: Code Quality

<!--
Source: slides/original/Code_Quality.pptx (25 Gamma slides) -> 26 slides on the Module template.
Pictures: all 35 in the original were decorative (side panels, banners, icons, Gamma badge)
and are dropped. Java code is abridged from notes/unit1_code_quality/principles.md.
-->

## Slide 1: Code Quality
layout: Title

### 11 pill
UNIT 1

### 12 pill
90 MINUTES

### 1 plain
An introduction to writing robust, maintainable, and scalable code through foundational principles, design patterns, and best practices.

## Slide 2: Why Principles Matter
layout: Cards 4

### 10 card
Guiding Decisions
Navigate complexity by offering strategies to balance conflicting requirements like performance versus scalability.

### 11 card
Improving Quality
Create higher-quality software that is less prone to bugs, easier to test, and more aligned with user needs.

### 12 card
Supporting Collaboration
Provide a common language and approach to problem-solving, making teamwork more effective.

### 13 card
Long-Term Maintenance
Design systems that accommodate changes over time, ensuring software remains maintainable and scalable.

## Slide 3: SOLID Principles
layout: Cards 3x2

### 10 card
SOLID
Five design guidelines that make software more maintainable, scalable, and flexible by encouraging modular code and fewer dependencies.

### 11 card
Single Responsibility
A class should have only one reason to change

### 12 card
Open/Closed
Open for extension, closed for modification

### 13 card
Liskov Substitution
Subclasses must be substitutable for base classes

### 14 card
Interface Segregation
Clients shouldn't depend on unused interfaces

### 15 card
Dependency Inversion
Depend on abstractions, not concrete implementations

## Slide 4: Single Responsibility Principle
layout: Cards 2

### 10 card
Why It Matters
- Enhances maintainability by keeping code focused
- Improves testability with fewer dependencies
- Promotes reusability through self-contained classes
- Makes code more modular and flexible

### 11 card
Key Concepts
- One responsibility per class
- Single reason to change
- Separation of concerns
- Reduced complexity

### 30 callout
A class should have only one reason to change, meaning it should have only one job or responsibility.

## Slide 5: SRP: Problem Example
layout: Cards + Code

### 10 card
Multiple Responsibilities
An Invoice class that handles both invoice generation and email sending violates SRP: it does two things.

### 11 card
Maintenance and Testing
Changes to email logic mean modifying Invoice, and testing needs both behaviours set up.

### 12 code
```java
public class Invoice {
    public void generateInvoice(Order order) {
        System.out.println("Invoice generated.");
    }

    public void sendEmail(Order order) {
        System.out.println("Email sent.");
    }
}
```

## Slide 6: SRP: Solution
layout: Cards + Code

### 10 card
Separation of Concerns
Each class has a single, well-defined responsibility.

### 11 card
Easier Maintenance and Testing
Changes to one responsibility don't affect the other, and each can be tested on its own.

### 12 code
```java
public class InvoiceGenerator {
    public void generateInvoice(Order order) {
        System.out.println("Invoice generated.");
    }
}

public class EmailSender {
    public void sendEmail(Order order) {
        System.out.println("Email sent.");
    }
}
```

## Slide 7: Open/Closed Principle
layout: Cards 2

### 10 card
Open for Extension
You should be able to extend the behaviour of a class or module to add new functionality without changing existing code.

### 11 card
Closed for Modification
Once implemented and tested, you should not modify existing code, to prevent introducing new bugs.

### 30 callout
Software entities should be open for extension but closed for modification.
OCP lets systems grow through new modules rather than rewriting existing ones, minimising the risk of breaking existing behaviour.

## Slide 8: OCP: Problem Example
layout: Code

### 10 code
```java
public class InvoicePrinter {
    public void printInvoice(Order order, String format) {
        if ("TEXT".equals(format)) {
            System.out.println("Printing in text format...");
        } else if ("PDF".equals(format)) {
            System.out.println("Printing in PDF format...");
        }
    }
}
```

### 30 callout
An InvoicePrinter class that requires modification every time a new format is added violates OCP.
Each new format means modifying printInvoice, which is fragile and does not scale.

## Slide 9: OCP: Solution
layout: Code 2-up

### 20 label
The abstraction and a text printer

### 21 label
A new format: a new class

### 10 code
```java
public interface InvoicePrinter {
    void printInvoice(Order order);
}

public class TextInvoicePrinter
        implements InvoicePrinter {
    @Override
    public void printInvoice(Order order) {
        System.out.println("Text format...");
    }
}
```

### 11 code
```java
public class PdfInvoicePrinter
        implements InvoicePrinter {
    @Override
    public void printInvoice(Order order) {
        System.out.println("PDF format...");
    }
}
```

### 30 callout
Introduce an interface and a class per format: open for extension, closed for modification.

## Slide 10: Liskov Substitution Principle
layout: Cards 3

### 10 card
Substitutability
Subclasses must stand in for base classes without breaking functionality.

### 11 card
Behavioural Integrity
Subclasses shouldn't alter the expected behaviour of base class methods.

### 12 card
Contract Preservation
Honour the contract established by the base class without weakening postconditions.

### 30 callout
Objects of a superclass should be replaceable with objects of a subclass without affecting the correctness of the programme.

## Slide 11: LSP: Problem Example
layout: Code + Text

### 10 code
```java
public class Bird {
    public void fly() {
        System.out.println("Flying...");
    }
}

public class Penguin extends Bird {
    @Override
    public void fly() {
        throw new IllegalStateException(
                "Penguins can't fly!");
    }
}
```

### 1 text
- **Violation of LSP:** Penguin cannot fulfil the expectations set by Bird because it throws an exception.
- **Unreliable substitution:** code expecting a Bird to fly will fail when it meets a Penguin.
- **Fragile code:** developers must add checks for birds that cannot fly.

### 30 callout
A Penguin class that inherits from Bird but cannot fly violates LSP because it breaks the expected behaviour.

## Slide 12: LSP: Solution
layout: Code 2-up

### 20 label
Bird and Flyable

### 21 label
Sparrow flies, Penguin does not

### 10 code
```java
public class Bird {
    private String name;

    public String getName() {
        return name;
    }

    public void eat() {
        System.out.println(name + " eats.");
    }
}

public interface Flyable {
    void fly();
}
```

### 11 code
```java
public class Sparrow extends Bird
        implements Flyable {
    @Override
    public void fly() {
        System.out.println("Flying.");
    }
}

public class Penguin extends Bird {
    // Penguins don't implement Flyable
}
```

### 30 callout
Separate flying into an interface that only flying birds implement; Bird stays unchanged.

## Slide 13: Interface Segregation Principle
layout: Cards 3

### 10 card
Cohesive Interfaces
Interfaces should be small and focused, containing only relevant methods for specific tasks.

### 11 card
Avoid Fat Interfaces
Large, multipurpose interfaces requiring unnecessary implementations should be avoided.

### 12 card
Decoupling
Separating interfaces based on functionality decouples clients from unnecessary dependencies.

### 30 callout
Clients should not be forced to depend on interfaces they do not use.

## Slide 14: ISP: Problem Example
layout: Code

### 10 code
```java
public interface Worker {
    void work();
    void takeBreak();
    void startMaintenance();
    void performAutomationTask();
}

public class RobotWorker implements Worker {
    public void work() { }
    public void takeBreak() {
        throw new UnsupportedOperationException();
    }
    public void startMaintenance() { }
    public void performAutomationTask() { }
}
```

### 30 callout
A Worker interface that forces all workers to implement methods they don't need violates ISP.
A RobotWorker cannot take a break, and a HumanWorker needs empty maintenance methods.

## Slide 15: ISP: Solution
layout: Code

### 10 code
```java
public interface Worker { void work(); }
public interface Restable { void takeBreak(); }
public interface Maintainable { void startMaintenance(); }
public interface Automatable { void performAutomationTask(); }

public class HumanWorker implements Worker, Restable {
    public void work() { }
    public void takeBreak() { }
}

public class RobotWorker implements Worker, Maintainable, Automatable {
    public void work() { }
    public void startMaintenance() { }
    public void performAutomationTask() { }
}
```

### 30 callout
Split the interface into smaller, focused interfaces that workers implement according to their capabilities.

## Slide 16: Dependency Inversion Principle
layout: Cards 2

### 10 card
Decoupling
High-level modules depend on abstract interfaces, not concrete implementations, reducing tight coupling to low-level details.

### 11 card
Abstractions First
Design prioritises abstractions that allow flexible swapping of implementations without changing high-level logic.

### 30 callout
High-level modules should not depend on low-level modules; both should depend on abstractions.
DIP makes systems more flexible, maintainable, and adaptable to change.

## Slide 17: DIP: Problem Example
layout: Cards + Code

### 10 card
Tight Coupling
UserService is tightly coupled to the MySQLDatabase implementation, so it violates DIP.

### 11 card
Poor Testability and Flexibility
Testing UserService needs a real database, and changing the storage mechanism means modifying UserService.

### 12 code
```java
public class MySQLDatabase {
    public void saveUser(String username) {
        System.out.println("Saving to MySQL");
    }
}

public class UserService {
    private MySQLDatabase database;

    public UserService() {
        database = new MySQLDatabase();
    }

    public void registerUser(String username) {
        database.saveUser(username);
    }
}
```

## Slide 18: DIP: Solution
layout: Cards + Code

### 10 card
An Abstraction
Database is the abstraction that both the high-level and the low-level modules depend on.

### 11 card
Constructor Injection
The storage mechanism is passed in, so it can be swapped or replaced by a test double.

### 12 code
```java
public interface Database {
    void saveUser(String username);
}

// MySQLDatabase and MongoDBDatabase
// implement Database

public class UserService {
    private Database database;

    public UserService(Database database) {
        this.database = database;
    }

    public void registerUser(String username) {
        database.saveUser(username);
    }
}
```

## Slide 19: Other Essential Principles
layout: Cards 2x2

### 10 card
DRY
Don't Repeat Yourself encourages elimination of redundant code by centralising logic.

### 11 card
KISS
Keep It Simple, Stupid advocates for simple, straightforward solutions to problems.

### 12 card
YAGNI
You Aren't Gonna Need It emphasises building only what is necessary, avoiding over-engineering.

### 13 card
Law of Demeter
Encourages loose coupling by limiting knowledge between classes.

## Slide 20: Design Patterns
layout: Cards 3

### 10 card
Creational Patterns
Concerned with object creation mechanisms

### 11 card
Structural Patterns
Focus on how objects and classes are composed

### 12 card
Behavioural Patterns
Define how objects interact and communicate

### 30 callout
Design patterns are proven, reusable solutions to common problems encountered in software development.
They apply well-established approaches, improving code quality and collaboration.

## Slide 21: Refactoring Techniques
layout: Cards 4

### 10 card
During Code Reviews
Identify code smells and complexity before merging

### 11 card
After Initial Draft
Review for clarity and adherence to best practices

### 12 card
Before New Features
Clean up technical debt to ensure a solid foundation

### 13 card
When Fixing Bugs
Simplify confusing code whilst resolving issues

### 30 callout
Refactoring is the process of improving the internal structure of existing code without altering its external behaviour.

## Slide 22: Code Smells
layout: Cards 4

### 10 card
Long Method
Methods that are too long and do too much, making them hard to understand and maintain.

### 11 card
Large Class
Classes with too many responsibilities, violating the Single Responsibility Principle.

### 12 card
Duplicated Code
The same code structure appearing in multiple places, violating the DRY principle.

### 13 card
Feature Envy
Methods overly focused on data from another class rather than their own.

### 30 callout
A code smell is a clue that something may not be right. Smells don't always indicate a problem, but they suggest areas that warrant closer inspection.

## Slide 23: Clean Code Principles
layout: Cards 4

### 10 card
Meaningful Names
Use descriptive names that clearly convey the purpose and behaviour of entities.

### 11 card
Small Functions
Each function should perform a single, well-defined task.

### 12 card
Clear Structure
Properly organised code with clear separation of concerns.

### 13 card
Expressive Control Flow
Straightforward logic with clear conditionals and well-chosen abstractions.

### 30 callout
Clean code is easy to understand, simple to maintain, and free of unnecessary complexity. Popularised by Robert C. Martin.

## Slide 24: Coding Standards
layout: Cards 4

### 10 card
Naming Conventions
Use PascalCase for classes and camelCase for methods, variables and parameters.

### 11 card
Indentation and Whitespace
Consistent formatting with 4 spaces per indent for readability.

### 12 card
Comments
Use Javadoc for public APIs and inline comments for complex logic.

### 13 card
Error Handling
Always handle exceptions and use defensive programming techniques.

### 30 callout
Coding standards ensure consistency, readability, and quality across development teams.

## Slide 25: Summary
layout: Summary

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 card
Apply Principles Contextually
SOLID, DRY, KISS, YAGNI and the Law of Demeter guide decisions; they are not rules to follow blindly.

### 11 card
Refactor Continuously
Use code smells and reviews to find improvements, and write self-documenting code.

### 12 card
Prioritise Simplicity
The true test of clean code is whether someone else can easily read, understand, and modify it.

## Slide 26: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit1_code_quality/ |
