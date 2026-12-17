---
title: Documentation
parent: Building Applications
has_children: true
has_toc: false
nav_order: 5
mermaid: true
---

# Documentation

## Documentation types

A very important point to remember about any kind of written information is that the most
important person is the Reader, not the author. Written material is meant to communicate
its contents clearly and intuitively. It therefore needs to carefully prepared with a
particular Reader in mind. The various stakeholders in a software development project have
different interests and therefore different requirements in terms of documentation. A
technical stakeholder for example such as a future maintainer of the code requires
information about the way the application is structured, the endpoints available through
the API, the coding conventions used, etc. An end user, on the other hand, needs guidance
on using the application. They might need tutorial material or just reference material that
describes how to perform a particular function through the UI. According to the international
standard [IEEE 1063-2001](https://napier.primo.exlibrisgroup.com/permalink/44NAP_INST/n96pef/alma9923431555702111),
user documentation should consider both the instructional mode and the reference mode. The main
point is that the types of documentation needed may be very different, and it is not appropriate
to mix them. The best way to start the process of planning what documentation to create is
with the list of stakeholders and to ask what each one needs.

The remainder of this section will focus on the creation of technical documentation.

## Design documentation

In an ideal world, every develope would document their ideas in UML before making their
first code change. As they went through the development, they would carefully make sure that
the design documentation was undated in parallel so that by the end, the UML was already a
perfect description of the code, and just needed to be committed to the repository. In reality,
the picture is much more varied. Typically, a bit of attention is given to design documentation
at the start, but just enough for the developer to make some strategic decisions. Occasionally,
they might revisit the documentation during the development,usually when there is some major
shift in the plan. Usually, the documentation is slightly out of date and incomplete by the
end of a development task. It is at this stage that problems can set in because it is tempting
to put the documentation aside and get on with more development. However, it is important to
think of the documentation in the same way as the code itself. If the developer fails to
complete it, they are creating a form of technical debt that must be repaid at some point in
the future when someone else has to modify the code. The team workflow therefore needs to include
steps to ensure that all expected documentation is complete and correct before the PR is
accepted.

Not all UML diagrams are needed in every project. The level of detail and complexity in the
documentation should reflect the needs of the project. Documentation that does not add value
is a waste of resources and adds unnecessary complexity to the project. It is therefore a
good idea to establish expectations at the outset and then to enforce them as the project
progresses. This type of decision should be recorded in the project definition along with the
standard team workflow.

Since it is not possible to predict the future with 100% accuracy at the start of a project, the
expectations around documentation and workflow can be adjusted as the project progresses if
inefficiencies or gaps are identified.

## Draw.io

There are many tools that could be used to create UML documentation, and to a large extent
the one you choose it a matter of preference. The only proviso is that it should be a team
preference and not an individual one. The documentation for an application must have a
consistent format and presentation; otherwise, it can create ambiguity and confusion. The
implication is that the whole team should use a consistent toolset for their documentation
in the same way that they need to use a consistent IDE configuration to develop the code.

The previous section mentioned [draw.io](https://www.drawio.com/) as a way of creating
entity-relationship diagrams. In fact, it can be used for a wide range of UML diagrams and
has the additional benefit of being completely free of charge. The one thing that you
need to know is that there is a special palette of UML elements available as shown in
Fig. 1. You need to select that palette explicitly rather than jump in with the default
generic shapes.

![Fig. 1: Draw.io UML palette](images/drawio_uml.png){: standalone #fig1 data-title="Draw.io UML palette" }

## Mermaid

Another way to create UML diagrams which is particularly useful when working with Markdown
is [Mermaid](https://mermaid.js.org/). It provides a way of generating graphics based on a
textual description of the diagram content. For example, the code in Fig. 2 can be used to
generate the sequence diagram in Fig. 3 ([mermaid.js.org](https://mermaid.js.org/syntax/sequenceDiagram.html)).

    sequenceDiagram
    autonumber
    Alice->>John: Hello John, how are you?
    loop Healthcheck
        John->>John: Fight against hypochondria
    end
    Note right of John: Rational thoughts!
    John-->>Alice: Great!
    John->>Bob: How about you?
    Bob-->>John: Jolly good!

{: .figcaption}
Fig. 2: Mermaid code for generating a sequence diagram

``` mermaid
sequenceDiagram
    autonumber
    Alice->>John: Hello John, how are you?
    loop Healthcheck
        John->>John: Fight against hypochondria
    end
    Note right of John: Rational thoughts!
    John-->>Alice: Great!
    John->>Bob: How about you?
    Bob-->>John: Jolly good!
```
{: data-title="Resulting sequence diagram"}

{: .figcaption}
Fig. 3: Resulting sequence diagram

After an initial period of familiarisation, the syntax of Mermaid diagrams starts to
become quite intuitive. To embed the diagram description into a Markdown page, it
needs to be entered as a [fenced code block](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).
That is, it needs to be enclosed in three back-ticks and annotated as Mermaid code as
illustrated in Fig. 4.

````
``` mermaid
sequenceDiagram
    ...

```
````

{: .figcaption}
Fig. 4: Mermaid fenced code block

## API documentation

It is often useful to have a complete reference of all the methods available in the collection
of classes that make up an application. Such comprehensive catalogues are often made available
through web platforms such as [ReadTheDocs](https://docs.readthedocs.io/). Documentation
is built in Markdown using a tool such as [Sphinx](https://www.sphinx-doc.org/en/master/) or
[MkDocs](https://www.mkdocs.org/), and it can be automatically updated on ReadTheDocs
whenever a new version is committed to GitHub. This process makes life simple in one respect
but there are some limitations. First, the tools are geared mainly towards Python and getting
them to work with other languages can be difficult. The main disadvantage though is that
documentation needs to be maintained in parallel with the code.

This may be appropriate for user-oriented content,but there are better approaches for the
technical description of the API. For example, Oracle provide the
[javadoc](https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html)
tool for extracting useful API documentation from source code. The tool requires each
significant element of the code (class, method, etc.) to include a standard comment block at
the start that describes the purpose of the element, its parameters, its return value and
so on. The benefit of this method is that it minimises the effort required on the behalf of
the developer. It is also easy to ensure that the API documentation is kept synchronised
with any code changes such as by including it in the Definition of Done.

Javadoc is the standard documentation tool for the Java projects in this module. The
`javadoc` tool is included in the JDK, and Android Studio can also run it from the
*Tools > Generate JavaDoc* menu. It uses `/** ... */` comment blocks as headers for
significant code elements. A lot of information is extracted directly from the
source code, and the developer can also provide additional detail such as the meaning
of each parameter and the conditions under which an exception is thrown.

Javadoc can be run using the command line, but the IDE dialog provides a
convenient graphical interface to the same options. When configuring Javadoc using either
method, the important values to specify are

* **The output directory** (`-d`)

  This is not the installation directory for the JDK, but the location where the generated
  pages are written. It is usually a folder outside the source tree.

* **The source code directory** (`-sourcepath`)

  This is the root of the Java source tree, such as `app/src/main/java` in an Android
  Studio project. To ensure that all packages in the hierarchy are included in the
  documentation, name the top-level package using the `-subpackages` option (or select the
  whole source folder in the IDE dialog).

* **Visibility**

  The options `-public`, `-protected` (the default), `-package` and `-private` control
  which members appear in the documentation. You can control the content of the
  documentation by choosing the lowest level of visibility that you want to be included.

* **Output format**

  Javadoc generates HTML. The output includes a navigation bar and a search field by
  default, and these can be switched off with the `-noindex` and `-notree` options.

* **Diagram options**

  Javadoc has no built-in diagram generator, but it does generate a class hierarchy page
  and shows the inheritance of each class on its own page.

For the majority of options, please see the [javadoc](https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html)
tool documentation. As a brief illustration, the following example is a Java
`WeatherService` class that is loosely based on the weather service in the
[WeatherTwentyOne](https://github.com/dotnet/maui-samples/tree/main/7.0/Apps/WeatherTwentyOne)
sample app. Explicit documentation has been added to every public element of the class as
shown in Fig. 5. Each comment starts with the delimiter `/**` and ends with `*/`. The first
sentence is used as the summary, and block tags such as `@param`, `@return` and `@throws`
describe the parameters, the return value and any exceptions.

``` java
import java.io.IOException;
import java.util.List;
import java.util.Objects;

/**
 * Retrieves information from the configured weather service using HTTP.
 *
 * <p>The list of known locations is fixed, whereas forecasts are fetched from the
 * remote service on request.
 */
public class WeatherService {
    /** Static list of locations. */
    private static final List<Location> LOCATIONS = List.of(
            new Location("Redmond", new Coordinate(47.6740, -122.1215), "62°"),
            new Location("St. Louis", new Coordinate(38.6270, -90.1994), "74°"),
            new Location("Boston", new Coordinate(42.3601, -71.0589), "54°"),
            new Location("NYC", new Coordinate(40.7128, -74.0060), "63°"),
            new Location("Amsterdam", new Coordinate(52.3676, 4.9041), "49°"),
            new Location("Seoul", new Coordinate(37.5665, 126.9780), "56°"),
            new Location("Johannesburg", new Coordinate(-26.2041, 28.0473), "62°"),
            new Location("Rio", new Coordinate(-22.9068, -43.1729), "79°"),
            new Location("Madrid", new Coordinate(40.4168, -3.7038), "71°"),
            new Location("Buenos Aires", new Coordinate(-34.6037, -58.3816), "61°"),
            new Location("Punta Cana", new Coordinate(18.5601, -68.3725), "84°"),
            new Location("Hyderabad", new Coordinate(17.3850, 78.4867), "84°"),
            new Location("San Francisco", new Coordinate(37.7749, -122.4194), "69°"),
            new Location("Nairobi", new Coordinate(-1.2921, 36.8219), "67°"),
            new Location("Lagos", new Coordinate(6.5244, 3.3792), "83°"));

    private final WeatherApi api;

    /**
     * Creates a service that calls the weather service through the given client.
     *
     * @param api the HTTP client used to contact the weather service
     */
    public WeatherService(WeatherApi api) {
        this.api = Objects.requireNonNull(api, "api");
    }

    /**
     * Lists the current static locations.
     *
     * @param query full or partial location name
     * @return the matching locations, or an empty list if there are none
     * @throws NullPointerException if {@code query} is null
     */
    public List<Location> getLocations(String query) {
        return LOCATIONS.stream().filter(l -> l.name().contains(query)).toList();
    }

    /**
     * Fetches the weather forecast for the specified location.
     *
     * @param location the coordinates of the location
     * @return the forecast returned by the weather service
     * @throws IOException if the weather service cannot be reached
     */
    public WeatherResponse getWeather(Coordinate location) throws IOException {
        return api.get("/weather/" + location.latitude() + "," + location.longitude());
    }
}
```

{: .figcaption}
Fig. 5: Example Javadoc comments in a Java source file

Fig. 6 shows the kind of documentation that is generated when Javadoc is run on the example
code. The majority of the content is extracted directly from the code and the additional
comments can be seen in the open page that corresponds to the file in Fig. 5. Fig. 6 also
demonstrates the use of a navigation bar at the top, a search field at the top right and
a summary table of the methods, followed by the detailed description of each one.

![Fig. 6: Example documentation generated by Javadoc](images/doxygen.png){: standalone #fig6 data-title="Example documentation generated by Javadoc" }

[Doxygen](https://www.doxygen.nl/) is a general-purpose alternative that can be used with
many languages, including C++ and Python, and it can also read Javadoc-style comments. It is
worth considering for projects that combine several languages and need a single set of
documentation.

Please note that the documentation generated by Javadoc does not have to be stored in
the repository since it can be generated at any time. Generating the documentation
pages might be included in the build process for your application. In that case,
the output directory would be outside the project hierarchy. Alternatively, a project
might prefer to save the generated pages in the repository to simplify the installation.
That might be appropriate, for example, if you expect end users to download the code
directly from GitHub. Saving the generated documentation means that they do not need to
run the tool themselves. The storage strategy is therefore a decision for the project team.

{: .tip-title }
> [<i class="fa-regular fa-lightbulb"></i> Tips for effective documentation](documentation_tips)
