---
title: "Unit 8 Speaker Notes - Metrics"
---

<!-- Build to Word with:
     pandoc source/U8_Metrics.notes.md -o "U8 Speaker Notes - Metrics.docx" -->

## Slide 1: Software Metrics and Code Analysis Tools

**Narrative Link:** This is the opening slide of the unit, introducing its core theme: quality cannot be managed unless it has measurable definitions.

**Key Concepts:** Quality definition challenges. The "quick and dirty" fallacy. The internal and external quality split.

**Speaker Notes:** Welcome everyone. We begin with a quote from Steve McConnell: "The problem with quick and dirty... is that dirty remains long after quick has been forgotten". In software engineering, quality is a generic term that is impossible to manage without clear metrics. To make it manageable, we divide quality into two categories: Internal Quality (the code's structure and readability) and External Quality (how the system behaves for the user).

External example: A "quick" hack to fix a bug might save an hour today, but if it increases technical debt, it will cost days in future maintenance. For more on managing technical debt, see: https://martinfowler.com/bliki/TechnicalDebt.html

**Fun Fact:** None for this slide.

**Narrative Transition:** Now that we have a basic definition, let's look at how these two aspects of quality differ in practice.

---

## Slide 2: Understanding Code Quality

**Narrative Link:** Building on the introduction, this slide defines the two fundamental pillars of quality mentioned on slide 1.

**Key Concepts:** Internal quality: structure, readability, organisation. External quality: functional and non-functional requirements, user experience. Sustainable development.

**Speaker Notes:** Internal quality is for the developers; it concerns how easily we can understand, modify, and extend the codebase. Clean code and consistent naming are key here. External quality is for the stakeholders and users; it focuses on performance, reliability, security, and usability. High internal quality is the engine that drives high external quality; without it, updates become too expensive and the software becomes "brittle". Addressing both is essential for sustainable development: high internal quality supports future updates and minimises technical debt, while high external quality ensures a reliable, satisfying experience for users.

External example: A mobile app might look beautiful (external usability), but if its source code is a single 10,000-line file, adding a new feature will likely break existing ones (low internal quality).

**Fun Fact:** None for this slide.

**Narrative Transition:** To measure these attributes consistently, we look toward international standards.

---

## Slide 3: Quality Standards Framework

**Narrative Link:** This slide introduces the formal frameworks used to measure the internal and external attributes just discussed.

**Key Concepts:** ISO 25000 (SQuaRE). International frameworks for evaluation.

**Speaker Notes:** Evaluation shouldn't be subjective. We use the ISO 25000 series, known as SQuaRE (Systems and Software Quality Requirements and Evaluation). This framework organises quality into measurable characteristics that bridge the gap between technical metrics and end-user needs. By using such a framework, teams can set clear objectives and address shortfalls early in the lifecycle.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's take a closer look at the components of the SQuaRE standard.

---

## Slide 4: ISO 25000: The SQuaRE Standard

**Narrative Link:** This provides a deep dive into the specific standard introduced on slide 3.

**Key Concepts:** Measurable characteristics (functionality, security, maintainability). Quality assurance rigour. Feedback loops for continuous improvement.

**Speaker Notes:** ISO 25000 is comprehensive. It doesn't just look at the code; it looks at the entire software lifecycle. While there is no formal certification for ISO 25000 itself, aligning your processes with it demonstrates a massive commitment to high-quality practices. It creates a transparency that helps stakeholders understand exactly where the software stands regarding reliability and performance.

**Fun Fact:** None for this slide.

**Narrative Transition:** It is important to understand how these different quality measures actually interact with one another.

---

## Slide 5: Quality Measures Relationships

**Narrative Link:** This slide uses ISO 25023 to explain the causal links between the types of quality measures mentioned on slides 2 and 4.

**Key Concepts:** Process quality. Internal and external properties. Quality in use.

**Speaker Notes:** Quality is a chain reaction. Process quality (how we work) influences internal and external properties. These properties, in turn, determine quality in use, which is the ultimate measure of how effective the software is in a real-world context for a specific user. If your process is broken, your internal quality will suffer, leading to poor external quality and dissatisfied users. The original slide showed a diagram of these relationships; the full figure is in the unit notes (standards page).

**Fun Fact:** None for this slide.

**Narrative Transition:** ISO is just one part of a larger landscape of quality frameworks.

---

## Slide 6: Quality Frameworks Landscape

**Narrative Link:** Having explored the ISO standard, we now compare it to other industry-standard approaches.

**Key Concepts:** CMMI, Six Sigma (DMAIC), ITIL, SPICE, Lean and Agile.

**Speaker Notes:** Depending on your industry, you might use different frameworks. CMMI focuses on process maturity levels, while Six Sigma uses the DMAIC methodology to reduce defects through data. Lean is about eliminating waste, and Agile (Scrum and Kanban) ensures quality through short iterations and continuous feedback.

External example: A medical device company might prioritise TMMi (Test Maturity Model Integration) for its rigorous testing requirements, whereas a startup might prefer Lean for speed.

**Fun Fact:** None for this slide.

**Narrative Transition:** Regardless of the framework, much of this analysis can be automated.

---

## Slide 7: Automated Code Analysis Standards

**Narrative Link:** We move from high-level frameworks to the technical reality of automated tools.

**Key Concepts:** ISO 5055 (CWE database). Metric definition. MORSE criteria (Measurable, Objective, Relevant, Simple, Easily obtainable).

**Speaker Notes:** ISO 5055, created by the Object Management Group, allows tools to automatically identify code weaknesses based on the CWE (Common Weakness Enumeration) database. When choosing which metrics to track, remember the MORSE criteria: metrics must be Measurable, Objective, Relevant, Simple and Easily obtainable. If a metric is too hard to gather, developers will stop using it.

**Fun Fact:** None for this slide.

**Narrative Transition:** With these criteria in mind, let's look at specific internal quality metrics.

---

## Slide 8: Internal Quality Metrics

**Narrative Link:** This slide starts the internal quality section of the unit, dividing metrics into quantitative and qualitative types.

**Key Concepts:** Quantitative versus qualitative criteria. Static analysis versus human judgement.

**Speaker Notes:** Internal quality assessment requires a balanced approach. Quantitative metrics (like cyclomatic complexity and test coverage) are objective and calculated by tools. Qualitative metrics (like readability) are subjective and require human judgement, usually through code reviews. You need both to get a true picture of code health.

**Fun Fact:** None for this slide.

**Narrative Transition:** Our first quantitative metric is one of the oldest and most famous: cyclomatic complexity.

---

## Slide 9: Cyclomatic Complexity

**Narrative Link:** This is the first specific quantitative internal metric, building on the definitions from slide 8.

**Key Concepts:** Thomas J. McCabe (1976). The formula M = E − N + 2P. The NIST235 limit of 10.

**Speaker Notes:** Developed in 1976, cyclomatic complexity measures the number of independent paths through your code. A higher score means the code is harder to understand, test and maintain. In the formula, E is the number of edges in the control flow graph, N the number of nodes and P the number of connected components (typically 1). While NIST235 suggests a limit of 10 as a good starting point, some projects allow up to 15 if they have experienced staff, formal design, a modern language and a comprehensive test plan. An organisation can pick a limit above 10 only if it is willing to devote the additional testing effort that more complex modules need.

External example: Every if statement or for loop adds a new path, increasing the complexity score.

**Fun Fact:** None for this slide.

**Narrative Transition:** However, cyclomatic complexity has a significant blind spot regarding how humans actually perceive code.

---

## Slide 10: Cognitive Complexity

**Narrative Link:** This slide addresses the limitations of cyclomatic complexity mentioned on the previous slide.

**Key Concepts:** Perceived versus mathematical complexity.

**Speaker Notes:** Cyclomatic complexity accurately calculates the minimum number of test cases for full coverage, but it treats all structures the same, and humans don't. Cognitive complexity was formulated to give scores that reflect methods' relative understandability: perceived complexity rather than a purely mathematical derivation. It also copes better with more recent constructs such as try/catch and lambdas, which cyclomatic complexity (designed for Fortran in 1976) does not take into account. The details are in the SonarQube white paper listed on the References slide.

**Fun Fact:** None for this slide.

**Narrative Transition:** A concrete pair of methods shows the difference.

---

## Slide 11: Cyclomatic versus Cognitive: Two Methods

**Narrative Link:** This slide illustrates the point made on slide 10 with the SonarQube example of two methods.

**Key Concepts:** Method A versus Method B comparison.

**Speaker Notes:** Look at Method A and Method B: both have a cyclomatic score of 4. However, Method A (nested loops with a labelled continue) has a cognitive score of 7, while Method B (a simple switch with clear return values) has a score of 1. Method B is much easier for a human to scan and understand, so cognitive complexity is intuitively the better measure in this simple case. The original slide gave only the scores; the Java methods are the ones used in the unit notes (internal quality page).

**Fun Fact:** None for this slide.

**Narrative Transition:** Next, we combine several factors into a single "health score".

---

## Slide 12: Maintainability Index

**Narrative Link:** This slide introduces a composite metric that uses cyclomatic complexity (slide 9) and lines of code as inputs.

**Key Concepts:** A composite metric on a 0 to 100 scale. Halstead Volume (HV), cyclomatic complexity (CC) and lines of code (LOC).

**Speaker Notes:** The Maintainability Index (MI) is a single number representing code health. A score of around 85 to 100 is excellent, while below 50 suggests the code is a "legacy" nightmare that needs refactoring. The formula, which is shown as text on the slide, is MI = 171 − 5.2 × ln(HV) − 0.23 × CC − 16.2 × ln(LOC). It weights different factors, including the Halstead Volume, which looks at operators and operands. The score is typically normalised to the range 0 to 100, and some tools add a factor for code comments, which can slightly improve the index if the code is well documented.

**Fun Fact:** None for this slide.

**Narrative Transition:** Another crucial quantitative metric is how much of our code is actually being tested.

---

## Slide 13: Test Coverage: Benefits and Limitations

**Narrative Link:** We move from measuring the code itself to measuring the effectiveness of the testing process.

**Key Concepts:** Line versus branch coverage. "Coverage doesn't equal quality". False sense of security.

**Speaker Notes:** Test coverage is the percentage of code executed by automated tests. In Java, JaCoCo generates the coverage reports; Istanbul does the same for JavaScript. While useful, coverage is dangerous if used as the only metric. High coverage doesn't mean the tests are good; it just means the code ran. Developers might write superficial tests just to hit a 100% target without checking edge cases.

External example: A test that calls a method but doesn't assert any results increases coverage but catches zero bugs.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at three more internal metrics that help us understand system design.

---

## Slide 14: Additional Internal Metrics

**Narrative Link:** This slide groups the final set of quantitative internal metrics.

**Key Concepts:** Depth of Inheritance (DOI). Class coupling. Lines of code (LOC and LEC).

**Speaker Notes:** First, depth of inheritance: deeper hierarchies (above 4) make it hard to trace behaviour; values from 1 to 4 are manageable and a depth of 2 or less is preferred. Second, class coupling: high coupling means classes are too dependent on each other, making changes risky. Third, lines of code: measuring progress by lines of code is like measuring an aircraft's progress by weight (a quote attributed to Bill Gates). It is a basic indicator of scale but lacks nuance, so combine it with more comprehensive metrics.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now we transition from what tools can measure to what only humans can judge.

---

## Slide 15: Qualitative Internal Metrics

**Narrative Link:** This expands on the qualitative side of slide 8.

**Key Concepts:** Readability, modularity, coding standards, documentation and error handling.

**Speaker Notes:** These attributes are best assessed during code reviews. Readability is about descriptive naming; modularity checks whether you follow the Single Responsibility Principle. Error handling is critical: does the system fail safely, or does it crash and expose data? In Java, linters such as Checkstyle can flag deviations from coding standards, and Javadoc enforces consistent documentation.

External example: Using "Clean Code" principles often increases the number of files (modularity) but makes each file much easier to read (readability).

**Fun Fact:** None for this slide.

**Narrative Transition:** There is a formal method for synthesising all these different internal measurements into a single quality level.

---

## Slide 16: Product Quality Evaluation Method

**Narrative Link:** PQEM acts as a bridge, synthesising internal metrics into a high-level product assessment.

**Key Concepts:** The goal-question-metric (GQM) approach. A five-step process, from product setup to assessment. A quality value from 0 to 1.

**Speaker Notes:** PQEM is a systematic framework based on ISO/IEC 25010. It uses the GQM approach to turn abstract goals into concrete metrics. The process ends with a single value between 0 and 1 representing overall quality. While not a universal standard, many companies use custom versions of this to track their releases. The original slide drew the five steps as a numbered flow; the slide now lists them in a table.

**Fun Fact:** None for this slide.

**Narrative Transition:** We now move from the internal world of code to the external world of the user.

---

## Slide 17: External Quality Criteria

**Narrative Link:** This slide begins the external quality section, focusing on system-level operation.

**Key Concepts:** Reliability, security, maintainability, portability and usability.

**Speaker Notes:** External quality is about the system in use. It's the customer's perspective. We define it using criteria like reliability (does it stay up?), security (is it protected?), and usability (can users achieve their goals easily?). These properties are evaluated at the system level, often near the end of the V-model lifecycle.

**Fun Fact:** None for this slide.

**Narrative Transition:** These criteria are closely tied to the requirements defined at the start of a project.

---

## Slide 18: External Quality and NFRs

**Narrative Link:** This explains the relationship between project requirements and the quality criteria just listed.

**Key Concepts:** Non-functional requirements (NFRs). Targets and benchmarks.

**Speaker Notes:** NFRs define how a system should behave (for example, "load within two seconds" or "support 10,000 simultaneous users"). External quality criteria are the metrics we use to validate whether we actually hit those targets during testing. If testing shows we missed the mark, we use that feedback to optimise code, improve queries or tune caching before release.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at how we specifically test for the most common external requirement: reliability.

---

## Slide 19: Reliability Testing Methods

**Narrative Link:** This breaks down the reliability criterion from slide 17 into specific testing types.

**Key Concepts:** Load, stress, endurance (soak) and failover testing.

**Speaker Notes:** Load testing uses typical expected traffic. Stress testing finds the breaking point under extreme load. Endurance testing runs a standard load over hours or days to find memory leaks. Failover testing asks whether the system can recover from a server crash without losing data.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at a concrete example of failover testing.

---

## Slide 20: Failover Testing Example

**Narrative Link:** This provides a practical scenario for the failover concept just mentioned.

**Key Concepts:** A simulated database outage. Solutions: retry logic, failover databases, graceful error handling.

**Speaker Notes:** Imagine your database goes down. Without failover design, your app crashes or becomes unresponsive. In testing, we intentionally block network access to the database, or stop the service, to see what happens. We then implement fixes like retry logic (try again in 5 seconds), a failover database, graceful error handling or caching (keep working with limited data) to ensure the user stays online, and finally verify that the application reconnects when the database is restored.

**Fun Fact:** None for this slide.

**Narrative Transition:** Next, we address the external quality pillar of security.

---

## Slide 21: Security: Avoiding Hardcoded Secrets

**Narrative Link:** This slide illustrates a major external security risk.

**Key Concepts:** The risk of hardcoded secrets. Environment variables and secure vaults. Keeping configuration files out of version control.

**Speaker Notes:** Never hardcode API keys, passwords or database credentials in your source code. If that code goes to GitHub, your security is compromised. Instead, use environment variables, or secure storage such as AWS Secrets Manager. Configuration files such as application.properties should hold placeholders rather than real secrets, and any file that does hold sensitive values belongs in .gitignore.

External example: For details on secure secret management, see: https://csrc.nist.gov/publications/detail/sp/800-204c/final

**Fun Fact:** None for this slide.

**Narrative Transition:** The next slide shows the problem and the fix in Java.

---

## Slide 22: Hardcoded Secrets: Insecure and Secure

**Narrative Link:** This slide shows in code the weakness described on slide 21.

**Key Concepts:** A hardcoded API key. Reading the key with System.getenv.

**Speaker Notes:** On the left, PaymentService holds its API key in a field. If this file is committed, the key is exposed, whether the repository is public or private. On the right, the key is read from an environment variable named PAYMENT_API_KEY, which is set outside the code (by deployment scripts, CI/CD tools or the environment of the machine running the application). Reference a variable like PAYMENT_API_KEY in your Java code so the actual secret is never stored in the repository. The slide shows abridged classes; the unit notes (external quality page) have the full examples.

**Fun Fact:** None for this slide.

**Narrative Transition:** Security is vital, but so is the long-term ability to update the software.

---

## Slide 23: Maintainability and Technical Debt

**Narrative Link:** This slide links external maintainability (ease of update) with the internal concept of technical debt.

**Key Concepts:** Adaptability to changing requirements. The cause and effect relationship. Refactoring sprints.

**Speaker Notes:** Maintainability is the ease with which a system can be modified, extended or debugged after release. Highly maintainable code is readable, modular, well documented and tested. It is eroded by technical debt: the shortcuts we take today to meet a deadline. High debt makes even small updates risky and slow. We must periodically pay down this debt by refactoring and adding tests. Read the ring from the top left: low maintainability and shortcuts build up high technical debt, which means refactoring is needed, which brings improved maintainability.

**Fun Fact:** None for this slide.

**Narrative Transition:** Maintainability often leads to the need for portability across different environments.

---

## Slide 24: Portability in Practice

**Narrative Link:** This focuses on the portability criterion from slide 17.

**Key Concepts:** The Java runtime (JVM) on any platform. Platform-independent paths (Path.of). Abstracting dependencies.

**Speaker Notes:** Portability is how easily your app runs on Windows, Linux, macOS or in the cloud. Java code is compiled once and runs on any platform with a suitable Java runtime. Even so, avoid hardcoding platform-specific paths like C:\ and use java.nio.file.Path.of() (or Paths.get()) to ensure your file handling works everywhere. Keep environment-specific settings in configuration files or environment variables, and choose standard libraries over platform-specific ones to reduce deployment headaches. On Android, files are read through the Context APIs, but the principle of avoiding hardcoded paths still applies.

**Fun Fact:** None for this slide.

**Narrative Transition:** Our final external quality pillar is the one the user cares about most: usability.

---

## Slide 25: Usability Testing Methods

**Narrative Link:** This details the usability criterion from slide 17.

**Key Concepts:** Task-based testing, A/B testing and heuristic evaluation. Accessibility testing (WAVE and Axe tools).

**Speaker Notes:** Usability is efficiency and satisfaction. We test it through task-based testing (can they buy the item in three clicks?) and A/B testing (which design do they prefer?). Heuristic evaluation reviews the application against established usability principles, and user interviews give qualitative insight. Accessibility is also part of usability: ensure your app works for people with disabilities using screen readers.

External example: Using the WAVE tool to check colour contrast ensures your app is usable for vision-impaired users.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's wrap up by bringing internal and external quality together.

---

## Slide 26: Summary: Software Metrics and Quality

**Narrative Link:** A final consolidation of the whole unit.

**Key Concepts:** The balance between internal and external quality. Standardised frameworks (ISO 25000). A culture of continuous improvement.

**Speaker Notes:** Effective quality assurance requires a balanced approach. You cannot have high external quality without a foundation of high internal quality. Use ISO 25000 and metrics like cyclomatic complexity to track your progress. Remember: quality is not a one-time event; it is a continuous feedback loop that lasts the entire life of the software.

**Fun Fact:** None for this slide.

**Narrative Transition:** Thank you for your time. Are there any questions?

---

## Slide 27: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit contain the complete discussion of every metric, with further reading.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit8_metrics/. The original deck's closing slide pointed to the Unit 3 notes by mistake; the link now goes to the Metrics notes. The other links are the ISO 25000 overview, the NIST235 report that suggests the limit of 10 for cyclomatic complexity, the SonarQube cognitive complexity white paper and the JaCoCo project for Java coverage reports.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 8. The next unit looks at artificial intelligence in software engineering.
