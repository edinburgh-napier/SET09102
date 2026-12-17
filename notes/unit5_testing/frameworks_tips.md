---
title: Testing Frameworks Tips
parent: Testing Frameworks
has_children: false
nav_exclude: true
nav_order: 1
---

# Practical tips for getting started with test frameworks

1. Install the Framework with Package Management

    > Use the package manager specific to your development environment to add the test framework to 
    > your project. For Java, you can use Gradle to add JUnit 5 to your project with a 
    > dependency line such as `testImplementation("org.junit.jupiter:junit-jupiter:5.11.4")` in 
    > `build.gradle.kts` (together with `useJUnitPlatform()` in the `test` task), and run the tests 
    > with `./gradlew test`. For JavaScript, use npm to 
    > install Jest or Mocha. Package managers streamline setup and ensure 
    > compatibility with the rest of your project.

2. Use IDE Integration

    > Most modern IDEs support integration with popular test frameworks, allowing you to run, view, 
    > and debug tests directly within the editor. For example, Android Studio and IntelliJ IDEA run 
    > JUnit tests directly, and VS Code has plugins for Jest, Mocha, and others. Setting up this integration helps 
    > you quickly iterate on tests and see immediate feedback.

3. Leverage Parameterised Testing Features

    > Many frameworks have built-in support for parameterised testing, which allows you to run the 
    > same test with multiple sets of data. For instance, JUnit 5’s `@ParameterizedTest` with 
    > `@CsvSource` or `@ValueSource` allows you to cover multiple scenarios without duplicating 
    > code. Start with simple examples to get used to this powerful feature.

4. Use Built-in Assertions

    > Familiarise yourself with the framework’s built-in assertion methods, as they are designed 
    > for common testing scenarios. Frameworks like JUnit, TestNG, and Jest offer assertions for 
    > equality, null checks, exceptions, and more. Using these built-in assertions will help keep 
    > your test code concise and readable.

5. Explore Data-Driven Testing Options

    > If your framework supports it, use advanced data-driven testing options, like `@MethodSource` 
    > in JUnit 5 or Jest’s `test.each` method. These options let you pull data 
    > from other methods or classes, making it easier to set up more complex test cases or reuse 
    > data across tests.

6. Experiment with Test Setup and Teardown Features

    > Learn how to use your framework’s setup and teardown methods to prepare and clean up the test 
    > environment. For instance, JUnit 5 provides `@BeforeEach` and `@AfterEach` 
    > (which run around every test) as well as `@BeforeAll` and `@AfterAll` (which run once per 
    > test class). Proper use of setup and teardown methods makes tests more efficient by 
    > ensuring a clean state for each test case.

7. Organise Tests Using Tags or Annotations

    > Many frameworks let you categorise or tag tests for selective execution. For instance, JUnit 5’s 
    > `@Tag` allows you to label tests by category (e.g., “integration” or “fast”), `@Nested` 
    > lets you group related tests inside an inner class, and `@Disabled` temporarily skips a test 
    > that you are not ready to fix. This organisation can be especially helpful when you want to focus 
    > on specific groups of tests.

8. Enable Continuous Integration (CI) Integration Early

    > Most test frameworks are designed to integrate with CI systems like GitHub Actions, Jenkins, 
    > or GitLab CI/CD. Setting up CI early in your process lets tests run automatically with each 
    > commit, helping you catch issues without manual test runs. Look into test framework 
    > documentation for CI integration recommendations.

9. Review Framework-Specific Documentation and Examples

    > Each test framework has unique features and best practices. Explore its official documentation, 
    > which often includes examples and use cases, to better understand its full capabilities. 
    > Online communities, forums, and GitHub repositories often have sample projects that demonstrate 
    > framework usage in real-world scenarios.

10. Practice Running Tests from the Command Line

    > Test frameworks generally support command-line execution, which is invaluable for automated 
    > testing or CI/CD pipelines. Learn the commands specific to your framework (like `./gradlew test` for 
    > JUnit in a Gradle project or `jest` for JavaScript projects) to quickly run tests outside of the IDE and 
    > streamline your workflow.
