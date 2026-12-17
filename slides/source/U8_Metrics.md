# Unit 8: Metrics

title: Unit 8: Software Metrics and Code Analysis Tools

<!--
Source: slides/Metrics.pptx (24 Gamma slides) -> 27 slides on the Module template.
Split: original 10 (Cognitive Complexity) into slides 10 and 11 (the Java methods are now shown);
original 20 (Hardcoded Secrets) into slides 21 and 22 (text, then the two Java classes).
Added: References (27). Pictures: only original 21 (the four-segment ring) is kept, as slide 23;
all others (stock photos, numbered chevrons, arrows, panels, Gamma badge) are dropped.
The Maintainability Index formula was a picture in the original and is now text (slide 12).
Java is abridged from notes/unit8_metrics/external.md and internal.md.
-->

## Slide 1: Software Metrics and Code Analysis Tools
layout: Title

### 11 pill
UNIT 8

### 12 pill
60 MINUTES

### 1 plain
"The problem with quick and dirty... is that dirty remains long after quick has been forgotten."
Steve McConnell

## Slide 2: Understanding Code Quality
layout: Cards 2

### 10 card
Internal Quality
Code structure, readability and organisation: how easily developers can understand and modify the code.

### 11 card
External Quality
How well the deployed software meets functional and non-functional requirements, including performance, reliability, security and usability.

### 30 callout
Measuring quality needs clear definitions, and both aspects matter
High internal quality limits technical debt; high external quality delivers reliability.

## Slide 3: Quality Standards Framework
layout: Cards 3

### 10 card
Quality Standards
ISO 25000 and international frameworks for evaluation.

### 11 card
Internal Quality
Code structure, readability and maintainability metrics.

### 12 card
External Quality
Performance, reliability, security and user experience.

### 30 callout
Evaluation should not be subjective
Standards turn quality into measurable characteristics.

## Slide 4: ISO 25000: The SQuaRE Standard
layout: Cards 2

### 10 card
What It Is
Systems and Software Quality Requirements and Evaluation (SQuaRE) is a framework for evaluating software quality throughout its lifecycle. It organises quality into measurable characteristics, such as functionality, performance, security and maintainability, aligning technical standards with end-user needs.

### 11 card
Why Adopt It
Teams gain standardised approaches to defining and evaluating quality. It maintains quality assurance rigour, supports informed decisions during development and maintenance, and creates feedback loops for continuous improvement and transparency.

## Slide 5: Quality Measures Relationships
layout: Cards 2

### 10 card
ISO 25023
Defines relationships between different types of quality measures. Process quality influences both internal and external properties of software products. These properties in turn affect quality in use: the ultimate measure of effectiveness in real-world contexts.

### 11 card
Why It Matters
Understanding the relationships helps teams decide where to focus improvement effort. Quality in use depends on all the preceding factors plus the specific contexts where the software operates.

### 30 callout
The chain of influence
Process quality, then internal and external properties, then quality in use.

## Slide 6: Quality Frameworks Landscape
layout: Cards 3x2

### 10 card
CMMI
Process improvement framework with five maturity levels for standardising practices across projects and teams.

### 11 card
Six Sigma
Data-driven approach using DMAIC to reduce defects and improve quality through measurable improvements.

### 12 card
ITIL
IT service management framework for delivering high-quality services, focused on availability and reliability.

### 13 card
SPICE
Process capability assessment framework based on ISO 33001 for benchmarking development workflows.

### 14 card
Lean
Maximises value by eliminating waste and streamlining processes through continuous integration and rapid feedback.

### 15 card
Agile
Iterative frameworks such as Scrum and Kanban promoting regular testing, continuous feedback and incremental delivery.

## Slide 7: Automated Code Analysis Standards
layout: Cards 3

### 10 card
ISO 5055
Created by the Object Management Group from the CWE database to identify code weaknesses automatically. Tools check code and alert developers in real time, treating weakness occurrences as quality metrics.

### 11 card
Metrics Definition
A metric is something measurable. Some metrics are more useful than others: they must be genuinely meaningful for the situation.

### 12 card
MORSE Criteria
Good metrics are Measurable, Objective, Relevant, Simple and Easily obtainable. These criteria ensure metrics provide actionable insights.

## Slide 8: Internal Quality Metrics
layout: Cards 2

### 10 card
Quantitative Metrics
Measured numerically through automated tools, such as cyclomatic complexity and test coverage. They give objective insight into code structure and maintainability.

### 11 card
Qualitative Criteria
Subjective aspects such as readability, modularity and adherence to coding standards. Best assessed through code reviews and developer judgement of how intuitive and well organised the code appears to the team.

### 30 callout
Combining both approaches provides a comprehensive view of internal code quality.

## Slide 9: Cyclomatic Complexity
layout: Cards 2

### 10 card
Independent Paths
Defined by Thomas J. McCabe in 1976: the number of independent paths through code. Higher scores make code harder to understand, test and maintain.
M = E − N + 2P
- E: edges in the control flow graph
- N: nodes
- P: connected components (typically 1)

### 11 card
A Limit of 10
NIST235 suggests a limit of 10 as a good starting point. Limits over 10 should be reserved for projects with experienced staff, formal design, modern languages and comprehensive test plans.

### 30 callout
Complexity limits
Organisations can pick limits above 10, but only if they accept the extra testing effort.

## Slide 10: Cognitive Complexity
layout: Cards 2

### 10 card
Cyclomatic Complexity
Accurately calculates the minimum number of test cases for full coverage, but does not necessarily indicate how understandable the code is.

### 11 card
Cognitive Complexity
Formulated to give scores that more accurately reflect methods' relative understandability: perceived complexity rather than pure mathematical derivation.

### 30 callout
Same cyclomatic score, different cognitive score
The next slide compares two methods.

## Slide 11: Cyclomatic versus Cognitive: Two Methods
layout: Code 2-up

### 20 label
Method A: cyclomatic 4, cognitive 7

### 21 label
Method B: cyclomatic 4, cognitive 1

### 10 code
```java
int sumOfPrimes(int max) {
    int total = 0;
    OUT: for (int i = 1; i <= max; ++i) {
        for (int j = 2; j < i; ++j) {
            if (i % j == 0) {
                continue OUT;
            }
        }
        total += i;
    }
    return total;
}
```

### 11 code
```java
String getWords(int number) {
    switch (number) {
        case 1:
            return "one";
        case 2:
            return "a couple";
        case 3:
            return "a few";
        default:
            return "lots";
    }
}
```

### 30 callout
Nested loops with continue raise cognitive load; a flat switch with clear returns does not.

## Slide 12: Maintainability Index
layout: Text + Callout

### 1 text
- A composite metric derived from code complexity, lines of code and comments
- Scale of 0 to 100: higher values (85–100) indicate better maintainability; values below 50 suggest code that is harder to maintain
- The formula uses Halstead Volume (HV), cyclomatic complexity (CC) and lines of code (LOC)
- Some tools add a factor for comments, which can slightly improve the index if code is well documented

### 30 callout
MI = 171 − 5.2 × ln(HV) − 0.23 × CC − 16.2 × ln(LOC)
HV: Halstead Volume; CC: cyclomatic complexity; LOC: lines of code

## Slide 13: Test Coverage: Benefits and Limitations
layout: Cards 2x2

### 10 card
Benefits
Test coverage measures the percentage of code covered by automated tests. High coverage means more code is verified to work as intended, reducing bug likelihood. Tools such as JaCoCo and Istanbul generate coverage reports.

### 11 card
Coverage Doesn't Equal Quality
High coverage shows code executed during tests, not thorough testing for correctness or edge cases.

### 12 card
Quantity Over Quality
Teams may write superficial tests to hit targets without examining edge cases or error handling.

### 13 card
Ignores Complexity
Basic metrics don't account for complex control flows or conditional logic branches.

## Slide 14: Additional Internal Metrics
layout: Numbered 3

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 column
Depth of Inheritance
Measures the depth of the inheritance hierarchy. A higher depth makes code harder to understand. Values from 1 to 4 are manageable; shallow hierarchies (2 or fewer) are preferred.

### 11 column
Class Coupling
Measures dependency between classes. Lower coupling improves maintainability, testability and reusability; high coupling creates dependencies that complicate updates.

### 12 column
Lines of Code
LOC and LEC measure codebase size. They give a basic sense of project scale but lack nuance, so combine them with more comprehensive metrics.

## Slide 15: Qualitative Internal Metrics
layout: Table

### 15 tbl
widths: 3.2, 8.6
| Criterion | Description |
| --- | --- |
| Readability | How easily developers understand the code's purpose: descriptive names, consistent formatting, concise comments |
| Modularity | How well code divides into discrete, reusable components following the Single Responsibility Principle |
| Coding Standards | Consistency in style, naming conventions and organisation, making code predictable and navigable |
| Documentation | Clear descriptions of public methods, classes and modules that help others understand context |
| Error Handling | Anticipating issues gracefully with effective exception management and safe failure modes |

### 30 callout
Qualitative metrics require human judgement
They are best evaluated through code reviews and should be part of the team's culture.

## Slide 16: Product Quality Evaluation Method
layout: Table

### 15 tbl
widths: 1.0, 3.4, 7.4
| Step | Stage | What happens |
| --- | --- | --- |
| 01 | Product Setup | Define the product scope and context for evaluation |
| 02 | Elicit Quality Attributes | Select characteristics, specify requirements, define metrics and set acceptance criteria |
| 03 | Measure and Test | Execute tests for each quality attribute requirement |
| 04 | Collect Results | Gather and synthesise measurement data |
| 05 | Assess Quality | Determine the overall product quality level, from 0 to 1 |

### 30 callout
PQEM is a framework based on ISO/IEC 25010, using the goal-question-metric approach
It examines attributes relevant to performance, reliability, usability and maintainability.

## Slide 17: External Quality Criteria
layout: Card + Cards 3x2

### 10 card
External Quality
The final product from the customer's perspective: the degree to which systems satisfy stated and implied stakeholder needs (SEVOCAB). External properties describe whole-system operation, so they are evaluated at system level through testing in use.

### 20 label
Five external quality criteria

### 11 card
Reliability
Performs specified functions under specified conditions for specified periods.

### 12 card
Security
Protection against intentional subversion or forced failure.

### 13 card
Maintainability
Effectiveness and efficiency with which products can be modified.

### 14 card
Portability
Ease of transferring systems between hardware or software environments.

### 15 card
Usability
Degree to which users achieve goals with effectiveness, efficiency and satisfaction.

## Slide 18: External Quality and NFRs
layout: Cards 3

### 10 card
What NFRs Are
External quality criteria and non-functional requirements both concern setting and measuring standards for system operation. NFRs define how systems should behave: performance, usability, security, reliability.

### 11 card
Targets in Development
NFRs act as specific targets developers work toward and shape choices in architectures, frameworks and optimisations. For example: load within two seconds, or support 10,000 simultaneous users.

### 12 card
Validation in Testing
External quality criteria are used to assess whether the system meets its non-functional benchmarks. Performance tests simulate load conditions to verify response times.

### 30 callout
Test feedback lets developers optimise code, improve queries or tune caching before release.

## Slide 19: Reliability Testing Methods
layout: Cards 2x2

### 10 card
Load Testing
Assesses system performance under typical, expected loads. Simulates regular user interactions to see whether applications handle standard traffic without degradation or errors.

### 11 card
Stress Testing
Applies extreme or unexpected loads to observe behaviour under strain. Determines breaking points and how systems manage resource-intensive tasks.

### 12 card
Endurance Testing
Runs systems under standard load for extended periods (hours or days) to identify memory leaks, performance degradation and slow-building problems.

### 13 card
Failover Testing
Assesses recovery from hardware or software failures. Tests database outages, network disruptions or server failures to validate redundancy mechanisms.

## Slide 20: Failover Testing Example
layout: Cards 4

### 10 card
Simulate Failure
Intentionally cut off database access during testing by blocking network access or stopping the service.

### 11 card
Observe Response
Monitor whether the system gracefully handles connection loss or crashes unexpectedly.

### 12 card
Implement Solutions
Add retry logic, failover databases, graceful error handling and data caching.

### 13 card
Verify Recovery
Ensure the application reconnects automatically when the database is restored, without a manual restart.

### 30 callout
Scenario: a system relies on a database server for user data
An outage (network issue, hardware failure or overload) can crash it without proper handling.

## Slide 21: Security: Avoiding Hardcoded Secrets
layout: Cards 2

### 10 card
The Weakness
Hardcoding sensitive information, such as API keys, passwords and database credentials, directly in source code is a critical security weakness.

### 11 card
The Risk
When sensitive data is embedded in a codebase, it risks exposure, particularly in version control systems such as GitHub.

### 30 callout
Keep secrets out of the code
Use environment variables or other secure configuration stored outside the repository.

## Slide 22: Hardcoded Secrets: Insecure and Secure
layout: Code 2-up

### 20 label
Insecure Approach

### 21 label
Secure Approach

### 10 code
```java
public class PaymentService {
    private final String apiKey =
        "my-secret-api-key";

    public void processPayment() {
        // Uses the hardcoded key
    }
}
```

### 11 code
```java
public class PaymentService {
    private final String apiKey;

    public PaymentService() {
        apiKey = System.getenv(
            "PAYMENT_API_KEY");
    }
}
```

### 30 callout
Serious risk if committed; the secure version reads the key from the environment.

## Slide 23: Maintainability and Technical Debt
layout: Image + Text

### 13 pic
file: images/U8_s21.png
alt: A ring of four arrow-shaped segments, each with a small icon, forming a cycle. Low maintainability (top left, a grid icon) leads to high technical debt (top right, a warning triangle), which makes refactoring necessary (bottom right, a spanner), which gives improved maintainability (bottom left, a document icon) and so back to the start. The ring shows how shortcuts build up debt and how refactoring pays it down.

### 14 caption
Maintainability and technical debt cycle. Source to be confirmed

### 1 text
Maintainability is how easily software can be modified, extended or debugged after release. It is closely tied to technical debt.
- **Low Maintainability:** shortcuts and compromises accumulate as technical debt
- **High Technical Debt:** code becomes complex, tightly coupled and hard to understand
- **Improved Maintainability:** codebase becomes adaptable, resilient and easier to work with
- **Refactoring Needed:** investment required to improve code quality and reduce debt

## Slide 24: Portability in Practice
layout: Table

### 15 tbl
widths: 3.3, 8.5
| Practice | Guidance |
| --- | --- |
| Cross-Platform Runtime | Use Java: the JVM runs on Windows, macOS and Linux, unlike platform-specific frameworks |
| Platform-Independent Paths | Use `Path.of()` (or `Paths.get()`) from `java.nio.file` to build file paths that work across operating systems |
| External Configuration | Store environment-specific settings in configuration files or environment variables, not in code |
| Standard Libraries | Avoid platform-specific libraries; use standardised, cross-platform dependencies whenever possible |

### 30 callout
Portability: how easily an application moves between environments
Operating systems, hardware platforms or clouds, with minimal modification.

## Slide 25: Usability Testing Methods
layout: Card + Cards 3x2

### 10 card
Usability
How effectively and efficiently end-users interact with software to accomplish goals. High usability means users find systems intuitive, easy to navigate and responsive to their needs, giving positive user experiences.

### 20 label
Five usability testing methods

### 11 card
Task-Based Testing
Observe users completing set tasks to find pain points and roadblocks.

### 12 card
A/B Testing
Compare design variations to see which performs better for usability and satisfaction.

### 13 card
Heuristic Evaluation
Review against usability principles such as consistency and error prevention.

### 14 card
Accessibility Testing
Check usability for people with disabilities: screen reader and keyboard testing.

### 15 card
User Interviews
Interviews or surveys give qualitative insight into user perceptions.

## Slide 26: Summary: Software Metrics and Quality
layout: Cards 4

### 10 card
Internal Quality
Quantitative metrics (cyclomatic complexity, test coverage, maintainability index) and qualitative criteria (readability, modularity, documentation) for a comprehensive code assessment.

### 11 card
External Quality
System-level attributes (reliability, security, maintainability, portability, usability) validated through testing in real-world conditions.

### 12 card
Quality Standards
ISO 25000 and frameworks such as CMMI, Six Sigma and Agile give structured ways to define, measure and improve quality.

### 13 card
Balanced Approach
Effective quality assurance addresses both internal code quality and external system behaviour, using appropriate metrics and testing methods.

### 30 callout
Quality is a continuous feedback loop that lasts for the entire life of the software.

## Slide 27: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit8_metrics/ |
| ISO 25000 (SQuaRE) | https://iso25000.com/index.php/en/iso-25000-standards |
| NIST235 (cyclomatic complexity limit) | http://www.mccabe.com/pdf/mccabe-nist235r.pdf |
| Cognitive complexity white paper | https://www.sonarsource.com/resources/cognitive-complexity/ |
| JaCoCo | https://github.com/jacoco/jacoco |
