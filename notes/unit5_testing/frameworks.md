---
title: Testing Frameworks
parent: Testing
has_children: true
has_toc: false
nav_order: 6
---

# Testing Frameworks

Software testing frameworks are structured tools and environments designed to support, simplify, 
and automate the testing process for software applications. These frameworks provide a standard way 
to define, organise, execute, and report tests, making it easier for development teams to maintain 
high-quality code and ensure that applications meet functional and performance requirements. By 
using a testing framework, developers and testers can create efficient, reusable test cases and 
automate repetitive testing tasks, significantly reducing manual effort and minimising human error.

Testing frameworks are essential for implementing different types of tests, such as unit, 
integration, end-to-end, and regression tests. They offer features like test case management, 
assertions to verify expected behaviour, test data handling, and reporting. Most frameworks also 
support integration with Continuous Integration (CI) tools, making it possible to run tests 
automatically with every code change, thus helping to catch issues early in the development process.

Choosing the right testing framework depends on the programming language, project requirements, 
and type of testing needed. Some popular examples include 
[JUnit](https://junit.org/junit5/) and [TestNG](https://testng.org/) for Java,
[pytest](https://docs.pytest.org/en/stable/) for Python, and 
[Jest](https://jestjs.io/) and [Mocha](https://mochajs.org/) for JavaScript. 
These frameworks often come with extensive libraries, plugins, and community support, helping 
teams to tailor the framework to their specific needs.

## Essential concepts

Software testing frameworks revolve around providing a structured, efficient approach to 
creating, managing, and executing tests in software development. These frameworks define a 
standard format for writing test cases and include tools to organise, execute, and report results. 
Core concepts include:

* **Test Case Definition**: Frameworks provide structured ways to define test cases, including 
  setting up initial conditions, specifying inputs, and establishing expected outcomes using 
  assertions.
* **Automation Support**: Testing frameworks enable the automation of tests, which reduces manual 
  effort, increases test reliability, and supports continuous testing through integration with 
  CI/CD pipelines.
* **Test Suite Organisation**: They help organise tests into groups or suites, allowing developers 
  to categorise tests based on function, scope (unit, integration, end-to-end), or feature area, 
  making it easier to manage and maintain tests over time.
* **Assertions and Verification**: Frameworks include assertion libraries that check whether test 
  outputs match expected results, ensuring that code behaves as intended under different conditions.
* **Setup and Teardown Functions**: Frameworks often provide setup and teardown methods that run 
  before and after each test or test suite, preparing the environment or cleaning up resources to 
  ensure test isolation and reliability.
* **Reporting and Logging**: Detailed reports and logs provided by testing frameworks give insights 
  into test outcomes, highlighting passing and failing tests to help teams quickly identify and 
  debug issues.
* **Cross-Platform and Language Support**: Many frameworks are language-specific but are often 
  designed to support cross-platform execution, allowing tests to be run across different operating 
  systems and environments.

## Assertions

In all testing frameworks, assertions are used to verify that the outcome of a test matches the 
expected result. These assertions form the basis of unit testing, providing feedback on whether 
the code behaves as intended. Here are some common assertions in JUnit 5 (also known as JUnit 
Jupiter), the most widely used testing framework for Java, along with examples of their usage. The 
examples assume the assertion methods have been imported with 
`import static org.junit.jupiter.api.Assertions.*;`.

1. **`assertEquals`**

    This assertion checks if two values are equal. It’s typically used for verifying that a method 
    returns the correct result.
    
    ```java
    @Test
    void add_returnsCorrectSum() {
        // Arrange
        int a = 3;
        int b = 2;
        int expected = 5;
        Calculator calculator = new Calculator();
    
        // Act
        int result = calculator.add(a, b);
    
        // Assert
        assertEquals(expected, result);
    }
    ```

{: .note-title }
> <i class="fa-solid fa-circle-info"></i> Note
>
> Note the use of the `@Test` annotation which defines a test method in JUnit. Any method 
> marked with `@Test` is considered a test case by JUnit and will be executed by the test 
> runner. Tests with the `@Test` annotation do not take parameters and are typically used for 
> straightforward, independent tests. For parameterised tests, the `@ParameterizedTest` annotation 
> is used in conjunction with a source annotation such as `@CsvSource`, which supplies the test 
> data as in the below.
> ```java
> @ParameterizedTest
> @CsvSource({
>     "2, 3, 5",
>     "-1, 1, 0",
>     "0, 0, 0"
> })
> void add_returnsCorrectSum_forVariousInputs(int a, int b, int expected) {
>     Calculator calculator = new Calculator();
>     int result = calculator.add(a, b);
>     assertEquals(expected, result);
> }
> ```
> For more information about annotations, please refer to the 
> [JUnit 5 user guide](https://junit.org/junit5/docs/current/user-guide/).


2. **`assertNotEquals`**

    This assertion checks that two values are not equal. It can be useful when ensuring that an 
    operation returns an unexpected result under certain conditions.
    
    ```java
    @Test
    void add_doesNotReturnIncorrectSum() {
        // Arrange
        int a = 3;
        int b = 2;
        int incorrectResult = 6;
        Calculator calculator = new Calculator();
    
        // Act
        int result = calculator.add(a, b);
    
        // Assert
        assertNotEquals(incorrectResult, result);
    }
    ```

3. **`assertTrue` / `assertFalse`**

    These assertions check if a condition is true or false, respectively. They’re useful for 
    validating boolean results or conditions within your tests.
    
    ```java
    @Test
    void isAdult_returnsTrueForAge18OrMore() {
        // Arrange
        int age = 20;
        User user = new User(age);
    
        // Act
        boolean result = user.isAdult();
    
        // Assert
        assertTrue(result);
    }
    
    @Test
    void isAdult_returnsFalseForAgeBelow18() {
        // Arrange
        int age = 16;
        User user = new User(age);
    
        // Act
        boolean result = user.isAdult();
    
        // Assert
        assertFalse(result);
    }
    ```

4. **`assertNull` / `assertNotNull`**

    These assertions verify whether an object is null or not null. They’re useful for testing 
    methods that return optional values, objects that may not be initialised, or error handling 
    scenarios.
    
    ```java
    @Test
    void getUser_returnsNullForNonexistentUserId() {
        // Arrange
        int userId = 999;
        UserService userService = new UserService();
    
        // Act
        User user = userService.getUser(userId);
    
        // Assert
        assertNull(user);
    }
    
    @Test
    void getUser_returnsUserObjectForExistingUserId() {
        // Arrange
        int userId = 1;
        UserService userService = new UserService();
    
        // Act
        User user = userService.getUser(userId);
    
        // Assert
        assertNotNull(user);
    }
    ```
    
5. **Checking that a collection contains an item**

    These checks verify if a collection contains a specific item or not. They’re helpful when 
    validating results in lists or sets. JUnit 5 has no dedicated `assertContains`; instead, you 
    combine `assertTrue` (or `assertFalse` for the opposite check) with the collection’s own 
    `contains` method. Note that `contains` relies on the item’s `equals` method, so the `User` 
    class needs a suitable `equals` implementation (a `record` provides one automatically). 
    Passing a message as the final argument makes the failure output easier to read.
    
    ```java
    @Test
    void getAllUsers_containsSpecificUser() {
        // Arrange
        UserService userService = new UserService();
        User expectedUser = new User(1, "Alice");
    
        // Act
        List<User> users = userService.getAllUsers();
    
        // Assert
        assertTrue(users.contains(expectedUser), "Expected the list to contain Alice");
    }
    ```
    
6. **`assertThrows`**

    This assertion checks if a specific exception is thrown, which is useful for testing error 
    handling and edge cases.
    
    ```java
    @Test
    void withdraw_throwsExceptionForInsufficientFunds() {
        // Arrange
        BankAccount account = new BankAccount();
        account.deposit(100);
    
        // Act & Assert
        assertThrows(IllegalStateException.class, () -> account.withdraw(200));
    }
    ```

7. **Checking that a collection is empty or not empty**

    As with `contains`, JUnit 5 has no dedicated empty or not-empty assertions, so you use 
    `assertTrue(collection.isEmpty())` and `assertFalse(collection.isEmpty())`. These are useful 
    for checking whether a method correctly returns an empty list or adds items to a collection.
    
    ```java
    @Test
    void getUserTransactions_returnsEmptyListForNewAccount() {
        // Arrange
        BankAccount account = new BankAccount();
    
        // Act
        List<Transaction> transactions = account.getUserTransactions();
    
        // Assert
        assertTrue(transactions.isEmpty());
    }
    
    @Test
    void getUserTransactions_returnsNonEmptyListAfterDeposit() {
        // Arrange
        BankAccount account = new BankAccount();
        account.deposit(100);
    
        // Act
        List<Transaction> transactions = account.getUserTransactions();
    
        // Assert
        assertFalse(transactions.isEmpty());
    }
    ```

{: .tip-title }
> [<i class="fa-regular fa-lightbulb"></i> Tips for getting started with test frameworks](frameworks_tips)
