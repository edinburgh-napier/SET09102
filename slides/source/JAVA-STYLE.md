# Java conversion style sheet (SET09102)

Applies to every example ported from C# to Java on the `java-migration` branch.

## Language level and style
- Java 17 language level (the safe floor for Android Gradle Plugin 9.x). Do not use preview features. Records, `var` (sparingly), text blocks and `switch` expressions are allowed where they help.
- Google Java Style naming and Javadoc conventions, with **4-space indentation** to match Android Studio's default formatter (Google's own guide uses 2). K&R braces (opening brace on the same line), camelCase methods and variables, PascalCase types, UPPER_SNAKE constants.
- Fence label: ```` ```java ````. Never `c#`, `csharp` or `cs`. Remove file-name suffixes such as `csharp:Models/Session.cs`.
- Keep examples as close in length and structure as the C# original, so surrounding prose, figure numbers and line references stay valid. Where a line-number reference changes, update the prose in the same commit.
- Code comments, identifiers in prose and surrounding text use British spelling. Leave identifiers that must match Java or library APIs (for example `color`) unchanged.

## Constructs
| C# | Java |
|---|---|
| `Console.WriteLine(x)` | `System.out.println(x)` |
| `string`, `bool`, `decimal` | `String`, `boolean`, `BigDecimal` (money) or `double` (only for simple illustration) |
| `List<int>`, `new List<int>{…}` | `List<Integer>`, `List.of(…)` |
| `foreach (var x in xs)` | `for (X x : xs)` |
| `$"…{x}"` | `"…" + x` or `String.format` |
| Auto-property `Name { get; set; }` | private field with `getName()` and `setName()`; for immutable value types, a `record` |
| `{ get; private set; }` | private field, getter only (or a method that mutates it) |
| `IFoo` interface prefix | `Foo` (no prefix). Rename the implementing class if names collide (for example `DefaultFoo`). Rename the same identifier in backticked prose. |
| `: Base, IFoo` | `extends Base implements Foo` |
| `override` / `virtual` | `@Override` / (omit; Java methods are virtual by default) |
| `NotImplementedException` | `UnsupportedOperationException` |
| `InvalidOperationException` | `IllegalStateException` |
| `ArgumentNullException(nameof(x))` | `Objects.requireNonNull(x, "x")` |
| `ArgumentException` | `IllegalArgumentException` |
| `DivideByZeroException` | `ArithmeticException` (use `int` arithmetic; `double` division does not throw) |
| `IReadOnlyList<T>` / `AsReadOnly()` | `Collections.unmodifiableList` or `List.copyOf` |
| `static void Main(...)` | `public static void main(String[] args)` |
| Top-level "// Usage:" statements (C# 9) | Wrap in `public class Main { public static void main(String[] args) { … } }` inside the same block |
| Method names that clash with `Object` (`Notify`, `Wait`, `Equals`, `GetHashCode`, `ToString`) | Avoid `notify`/`wait` (final in `Object`): use `notifyObservers` etc. Use `@Override` for `equals`, `hashCode`, `toString`. |
| Interface named `IObserver` | `OrderObserver` (avoid `Observer`, which clashes with deprecated `java.util.Observer`) |
| `string.IsNullOrEmpty(s)` | `s == null \|\| s.isEmpty()` |
| `DateTime.Now` | `LocalDateTime.now()` / `LocalDate.now()` with `DateTimeFormatter` |
| `Path.Combine`, `File.ReadAllText` | `Path.of(...)`, `Files.readString` |
| `Environment.GetEnvironmentVariable` | `System.getenv` |
| XML doc comments (`/// <summary>`) | Javadoc (`/** … @param … @return … @throws … */`) |

## Testing and tooling
| C# / .NET | Java |
|---|---|
| xUnit `[Fact]`, `[Theory]`+`[InlineData]`, MSTest `[TestMethod]`, NUnit | JUnit 5: `@Test`, `@ParameterizedTest` + `@CsvSource`/`@ValueSource` |
| `Assert.Equal(expected, actual)` | `assertEquals(expected, actual)` (static import from `org.junit.jupiter.api.Assertions`) |
| `Assert.Throws<T>(() => …)` | `assertThrows(T.class, () -> …)` |
| Moq `Mock<T>`, `Setup().Returns()`, `Times.Once` | Mockito `mock(T.class)`, `when(…).thenReturn(…)`, `verify(mock, times(1))` |
| SpecFlow `[Given]` `[When]` `[Then]` | Cucumber-JVM `@Given` `@When` `@Then` with Cucumber expressions |
| NuGet, `.csproj`, `dotnet test`, MSBuild | Gradle, `build.gradle(.kts)`, `./gradlew test` |
| Coverlet | JaCoCo |
| StyleCop, Roslyn analysers, ReSharper | Checkstyle, SpotBugs, Android Studio inspections |
| Visual Studio / Rider / VS Code | Android Studio |
| Entity Framework, EF migrations | Hibernate, Flyway (JVM/server side; mention Room for Android) |
| ASP.NET Core DI | Spring or Dagger/Hilt (name only; no framework code in generic examples) |
| `appsettings.json` | `application.properties` |
| Doxygen | Javadoc |

## Verification
- Each Java block should compile where it is self-contained; fragments are wrapped for the compile check, not in the page.
- Where an existing C# example contains a bug or typo, fix it and note the fix in the commit message.
