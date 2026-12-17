# Unit 5: Testing

title: Unit 5: Testing

<!--
Source: slides/Testing.pptx (25 Gamma slides) -> 26 slides on the Module template (a References slide is added).
Pictures: only the ring on original slide 10 is kept (composed with compose_figure.py); the rest were decorative.
Java code is abridged from notes/unit5_testing/ (unit_tests.md, mocking.md, tdd.md).
-->

## Slide 1: Testing
layout: Title

### 11 pill
UNIT 5

### 12 pill
60 MINUTES

### 1 plain
A comprehensive guide to testing practices in agile software development, from unit testing fundamentals to advanced behaviour-driven development techniques.

## Slide 2: The Critical Role of Testing
layout: Text + Callout

### 1 text
"Code without tests is bad code. It doesn't matter how well written it is; it doesn't matter how pretty or object-oriented or well-encapsulated it is. With tests, we can change the behaviour of our code quickly and verifiably. Without them, we really don't know if our code is getting better or worse."

### 30 callout
Michael Feathers

## Slide 3: Testing in Agile Development
layout: Cards 2

### 10 card
Traditional Approach
Testing conducted only at the end of the development cycle, often rushed or cut when deadlines loom. Quality suffers as a result.

### 11 card
Agile Approach
Testing integrated throughout the entire process, woven into every sprint. Early detection of defects, continuous feedback, and alignment with evolving requirements.

### 30 callout
Each feature is verified immediately after development, so teams maintain steady delivery without sacrificing quality.

## Slide 4: Agile Testing Practices
layout: Cards 3

### 10 card
Test-Driven Development
Write tests first, then develop minimally sufficient code to pass them. Continuous refactoring maintains clean structure.

### 11 card
Behaviour-Driven Development
Define expected behaviours in a human-readable format. Bridges the gap between business requirements and technical implementation.

### 12 card
Automated Regression Testing
Re-run comprehensive test suites to ensure recent changes haven't affected existing functionality. Catch issues early.

### 30 callout
Testing in agile is a collaborative effort: developers, testers and stakeholders all help to define and validate requirements.

## Slide 5: Unit Testing Fundamentals
layout: Cards 2

### 10 card
The Happy Path
The naive approach plans for a world where nothing goes wrong. Reality checks come when users behave in ways that seem incomprehensible to developers. The best-case route, the "happy path", overlooks many potential errors.

### 11 card
Unit Tests
Software engineers ensure their code is robust through thorough unit tests. These test the code at the level of individual methods or functions, where functionality cannot be broken down further.

### 30 callout
Smaller, simpler code is easier to verify through unit testing.

## Slide 6: The Anatomy of a Unit Test
layout: Text + Callout

### 1 text
- **1. Setup:** create a realistic working context with mock objects, test data and required dependencies.
- **2. Define Expected Result:** map known inputs to known outputs; define expected values at the start of the test.
- **3. Call the Method:** execute the method with the defined arguments and capture the result in a variable.
- **4. Test Assertion:** verify that the returned value matches the expected value using an assertion.
- **5. Teardown:** remove fixtures created during setup and clean up the test environment.

### 30 callout
Arrange, Act, Assert
Steps 1 and 2 arrange the test, step 3 acts, step 4 asserts; step 5 tidies up afterwards.

## Slide 7: Mock Objects Explained
layout: Cards 3

### 10 card
Fake
Generic term for a stub or a mock object. Whether it is a stub or a mock depends on the context of use.

### 11 card
Mock
A fake object that decides whether a unit test passes or fails. It starts as a fake until it is asserted against.

### 12 card
Stub
A controllable replacement for an existing dependency. Test your code without dealing with the dependency directly.

### 30 callout
Mock objects simulate real software objects purely for testing: a bus tracker could use a mock API that delivers specific data on demand.

## Slide 8: Example Unit Test in Java
layout: Cards + Code

### 10 card
Key Elements
- Lines 1-2: JUnit 5 imports
- Line 4: expected output defined
- Line 5: `@Test` marks a test method

### 11 card
Test Execution
- Lines 7-9: Arrange, capture the output
- Lines 11-12: Act, call and capture
- Line 13: Assert, expected against actual
- Lines 14-15: restore `System.out`

### 12 code
```java
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
class HelloWorldTest {
    static final String EXPECTED = "Hello World!";
    @Test
    void main_withNoArguments_printsHelloWorld() {
        PrintStream original = System.out;
        var buffer = new ByteArrayOutputStream();
        System.setOut(new PrintStream(buffer));
        try {
            HelloWorld.main(new String[0]);
            var result = buffer.toString().trim();
            assertEquals(EXPECTED, result);
        } finally {
            System.setOut(original);
        }
    }
}
```

## Slide 9: Good Practice for Unit Tests
layout: Cards 2x2

### 10 card
Clear Test Names
Use descriptive names with three parts: method, scenario and expected behaviour, for example `main_withNoArguments_printsHelloWorld()`.

### 11 card
Avoid Magic Strings
Hard-coded literals without explanation fail to communicate the purpose of a test. Make tests self-documenting.

### 12 card
Keep It Simple
Test one thing simply. Minimise assertions, ideally to just one. Avoid complex control structures such as loops and conditionals.

### 13 card
Focus on Value
Don't test every line of code. Focus on delivering maximum value for minimum overhead, and avoid trivial tests.

## Slide 10: The Four Pillars of Unit Test Value
layout: Image + Text

### 13 pic
file: images/U5_s10.png
alt: Ring divided into four wedges, each with a small icon and no text. Top left, a shield for protection against regressions. Top right, a cup with a straw for resistance to refactoring. Bottom left, a spanner for maintainability. Bottom right, a lightning bolt for fast feedback. The labels are in the text beside the ring.
credit: Pillars after Khorikov (2020)

### 14 caption
The four pillars of unit test value (Khorikov, 2020)

### 1 text
Four qualities make a unit test valuable. Top row, then bottom row:
- **Protection Against Regressions** (top left): exercise more code to find more errors.
- **Resistance to Refactoring** (top right): test behaviour, not implementation.
- **Maintainability** (bottom left): simple to understand and run.
- **Fast Feedback** (bottom right): slow tests get run less often.

## Slide 11: Test Types and Trade-offs
layout: Cards 3

### 10 card
End-to-End Tests
Test the system from the user's perspective. High value for regression protection and refactoring resistance, but comparatively slow.

### 11 card
Trivial Tests
Focus on individual operations. Fast and resistant to refactoring, but unlikely to identify regression errors.

### 12 card
Brittle Tests
Closely tied to implementation. Fast with regression protection, but not resistant to refactoring.

### 30 callout
Maximise resistance to refactoring first, then choose between regression protection and speed. Eliminate brittleness wherever possible.

## Slide 12: How Many Unit Tests?
layout: Cards 3

### 10 card
Test Typical Cases
Cover the happy path where everything works as planned, with expected parameter values.

### 11 card
Test Boundary Cases
Examine extreme or exceptional values that parameters might take, including null values and edge conditions.

### 12 card
Test Specific Behaviours
Verify explicit behaviours, such as value limits in e-commerce systems. Multiple tests per method are common.

### 30 callout
The ideal test would cover every combination of parameter values; in practice, concentrate on typical and boundary cases.

## Slide 13: Dependency Injection and Mocking
layout: Dark Card + Text

### 10 dark
Tight Coupling
A class is heavily dependent on a specific implementation of another class, creating instances directly within its code.

### 1 text
- Tight coupling works for simple applications.
- In larger, complex systems it presents significant drawbacks.
- Dependency injection and mocking address those drawbacks and make code easier to test.

## Slide 14: Disadvantages of Tight Coupling
layout: Cards 2x2

### 10 card
Reduced Flexibility
Difficult to swap dependencies for alternatives. Replacing one requires modifying the class itself, increasing the potential for errors.

### 11 card
Challenging Testing
Hard to isolate the class being tested. The entire dependency must be set up, leading to complex, fragile tests.

### 12 card
Higher Maintenance Costs
Changes in a dependency force changes across the codebase. The ripple effect increases costs and bug risk.

### 13 card
Limited Reusability
Classes are bound to specific implementations and are difficult to repurpose without including their dependencies.

## Slide 15: Dependency Injection Solution
layout: Cards 2

### 10 card
The Problem
Classes create their own dependencies internally, leading to tight coupling and testing difficulties.

### 11 card
The Solution
Dependencies are provided to the class from an external source, through a constructor or method parameter. Easy swapping, mocking or replacing without modifying the dependent class.

### 30 callout
DI works with Inversion of Control (IoC): a container creates and manages objects. Spring, or Dagger/Hilt on Android, injects dependencies as needed.

## Slide 16: Types of Dependency Injection
layout: Cards 2x2

### 10 card
1 Constructor Injection
The service is provided as an argument to the client's constructor. The most common and recommended approach.

### 11 card
2 Method Injection
The service is passed as a parameter into the method that requires it. Useful for optional dependencies.

### 12 card
3 Setter Injection
The client defines a setter that sets an internal variable to the service instance. Allows changing dependencies after construction.

### 13 card
4 Interface Injection
The system context provides a framework for constructing service objects. Most complex, but offers extra benefits for service tracking.

## Slide 17: Dependency Injection Example
layout: Code

### 10 code
```java
interface GamepadFunctionality {
    GamepadSettings getCurrentSettings();
    double getVibrationPower();
}
class XBoxGamepad implements GamepadFunctionality { /* ... */ }
class SteamController implements GamepadFunctionality { /* ... */ }
class Gamepad {
    private final GamepadFunctionality gamepadFunctionality;
    public Gamepad(GamepadFunctionality gamepadFunctionality) {
        this.gamepadFunctionality = gamepadFunctionality;
    }
}

// In main():
SteamController steamController = new SteamController();
Gamepad gamepad = new Gamepad(steamController);
```

### 30 callout
A video game system decouples gamepad functionality to allow multiple implementations. Constructor injection supplies the implementation when Gamepad is created.

## Slide 18: Understanding Mocking
layout: Cards 2

### 10 card
The Challenge
Testing code that calculates results from databases or external APIs. Setting up the required database records is a major chore, and the instantaneous API output is outside your control.

### 11 card
The Solution
A mock object stands in for the real element, configured to behave predictably. It is created from a class or interface definition, preserving necessary behaviour whilst controlling specific parts.

### 30 callout
Code under test often relies on elements that are difficult or impossible to call directly. Mocking provides controllable stand-ins.

## Slide 19: Creating Mocks with Mockito
layout: Code

### 10 code
```java
@Test
void displayGamepadSettings_updatesUiCorrectly() {
    GamepadFunctionality mockGamepad = mock(GamepadFunctionality.class);

    GamepadSettings dummySettings = new GamepadSettings(0.5);

    when(mockGamepad.getCurrentSettings())
            .thenReturn(dummySettings);

    GameDisplay gameDisplay = new GameDisplay(mockGamepad);
    gameDisplay.showGamepadSettings();
    assertEquals(String.valueOf(dummySettings.vibrationPower()),
            gameDisplay.getGamepadPowerField().getText());
}
```

### 30 callout
Mockito creates a mock GamepadFunctionality and sets up its response with when(...).thenReturn(...). verify(mock, times(1)) checks a method was called once.

## Slide 20: Mocking Frameworks
layout: Cards 2

### 10 card
Mockito (Java)
The widely used mocking framework for Java, with a fluent API and good JUnit integration. Uses `when` to specify behaviour and `verify` to check calls.

### 11 card
unittest.mock (Python)
An alternative in Python: a built-in library that integrates with the unittest framework. Uses `return_value` and `assert_called_once_with` for verification.

### 30 callout
Mocking frameworks isolate dependencies, simplify configuration and provide verification, making tests focused and reliable.

## Slide 21: Test-Driven Development
layout: Cards 2

### 10 card
Testing Becomes Formal
Over time, testing has become increasingly formalised. In the past, faulty code was released because developers were under pressure to meet deadlines and testing seemed supplementary.

### 11 card
TDD Arrives
The turnaround came in 1999 with test-driven development (TDD) as part of Extreme Programming. Kent Beck published an influential book on the topic in 2003.

## Slide 22: The Red-Green-Refactor Cycle
layout: Cards 3

### 10 card
Red: Write a Failing Test
Write a test defining a small piece of desired functionality. It fails because the functionality isn't implemented yet, confirming the test is set up correctly.

### 11 card
Green: Make the Test Pass
Write just enough code to make the test pass. The goal is not a complete solution but to satisfy the test's conditions.

### 12 card
Refactor: Improve the Code
With a passing test, improve structure, readability or performance whilst ensuring the test still passes.

### 30 callout
The cycle repeats for each new piece of functionality, building features incrementally and confidently.

## Slide 23: TDD Calculator Example
layout: Code 2-up

### 20 label
Step 1: Red - Failing Test

### 21 label
Step 2: Green - Pass Test

### 10 code
```java
@Test
void add_returnsSumOfTwoNumbers() {
    // Arrange
    Calculator calculator = new Calculator();
    // Act
    int result = calculator.add(2, 3);
    // Assert
    assertEquals(5, result);
}
// Fails: Calculator doesn't exist yet
```

### 11 code
```java
public class Calculator {
    public int add(int a, int b) {
        return a + b;
    }
}
// Minimal code: returns the sum
```

### 30 callout
Step 3, Refactor: nothing to improve here; in complex cases, rename, split methods or optimise.

## Slide 24: Benefits and Critique of TDD
layout: Cards 2

### 10 card
Benefits
- **Built-in documentation:** tests show how functionality works
- **Early bug detection:** tests exist before the code
- **Confidence in refactoring:** tests are a safety net
- **Focus on requirements:** think about what the code should achieve

### 11 card
Challenges
- **Mindset shift:** writing tests first feels unnatural
- **Time-consuming:** complex systems with intricate dependencies
- **Maintenance burden:** changing requirements mean reworking tests
- **Not universal:** unsuitable for exploratory or research projects

### 30 callout
Effectiveness depends on project type, team expertise, codebase structure and stable requirements. Balance TDD with other strategies.

## Slide 25: Key Takeaways
layout: Summary

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 card
Four Pillars of Test Value
Protection, resistance, feedback and maintainability guide effective testing.

### 11 card
Five Steps of Test Anatomy
Setup, define, call, assert and teardown create reliable unit tests.

### 12 card
Dependency Injection Decouples
Constructor, method, setter and interface injection decouple dependencies, which makes mocking straightforward.

## Slide 26: References
layout: References

### 15 tbl
widths: 5.0, 6.8
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit5_testing/ |
| JUnit 5 User Guide | https://junit.org/junit5/docs/current/user-guide/ |
| Mockito | https://site.mockito.org/ |
| Khorikov, Unit Testing: Principles, Practices, and Patterns | https://www.manning.com/books/unit-testing |
| Fowler, Mocks Aren't Stubs | https://martinfowler.com/articles/mocksArentStubs.html |
| Fowler, Inversion of Control Containers and the Dependency Injection pattern | https://martinfowler.com/articles/injection.html |
| TDD vs BDD vs ATDD | https://www.techtarget.com/searchsoftwarequality/tip/TDD-vs-BDD-vs-ATDD-and-other-Agile-development-techniques |
