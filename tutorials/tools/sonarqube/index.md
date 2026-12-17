---
title: SonarQube
parent: Tools
has_children: false
has_toc: false
nav_order: 4
mermaid: true
katex: true
---

# Using SonarQube for static code analysis

[SonarQube](https://www.sonarsource.com/products/sonarqube/) is a popular tool for static code 
analysis that integrates with many technologies and services including Java, Gradle and GitHub. It is 
based on the Clean Code concept and applies a bank of language-specific rules to check code for 
poor quality such as violation of Clean Code conventions, syntax errors and code smells.

In a production environment, SonarQube is installed on a central server and incurs a licence fee. 
However, a free community version can be installed and run locally. It is distributed as a 
standalone executable, so no installation is required. Running the executable starts a local 
web server that provides a dashboard for configuration and viewing the results of an analysis. 
Setting up integration with GitHub provides access to all the project metadata including 
information about different branches. On the local computer, the SonarScanner for Gradle plugin 
provides the integration with SonarQube so that an analysis can be run from your Gradle build.

{: .note-title}
> <i class="fa-solid fa-circle-info"></i> Note
>
> The analysis is run by Gradle and not by Android Studio itself. You will not see any commands 
> related to SonarQube in the Android Studio menus. Instead, you run a Gradle command in the 
> Terminal tool window to ensure your code is analysed.

## 1. Install and run SonarQube

In this step, we will download the community version of SonarQube, run the local web server and 
access the dashboard.

1.  Download the [community version](https://www.sonarsource.com/products/sonarqube/downloads/) of 
    SonarQube.
    
2.  Unzip the distribution file to an appropriate directory.
    
    For example, this could be the `/opt` directory on Mac or Linux, or `C:\` on Windows.
    
3.  Add the SonarQube executable directory to your PATH.
    
    On Windows, use the [System Settings](https://learn.microsoft.com/en-us/previous-versions/office/developer/sharepoint-2010/ee537574(v=office.14)) dialog to add the directory `C:\sonarqube\bin\windows-x86-64` to your PATH. Adjust the path if necessary depending on where you have installed the application.
    
    On other operating systems, update your shell initialisation file to add the appropriate 
    directory to your PATH. On Mac, this is probably the `~/.zshrc` file and on Linux, the `~/.bashrc` file. In both cases, add a comment followed by the required update command. Both forms of the command are shown in the following snippet. Check that the name of your `sonarqube`directory matches the one shown.
    
    ```sh
    # Add SonarQube executable directory to the PATH
    export PATH="$PATH:/opt/sonarqube-10.6.0.92116/bin/macosx-universal-64"
    export PATH="$PATH:/opt/sonarqube-10.6.0.92116/bin/linux-x86-64"
    ```
    
    Note that for any operating system, the changes will only apply to a new shell. On Mac and Linux 
    you can apply the changes to the current shell by executing the update command at the command 
    prompt.
    
4.  Start SonarQube by executing the appropriate command at a command prompt.
    
    On Windows, the command is
    
    ```sh
    StartSonar.bat start
    ```
    
    On Mac and Linux, the command is
    
    ```sh
    sonar.sh start
    ```
        
5.  Login to SonarQube.
    
    By default, the bundled web server listens on port 9000. You can therefore access SonarQube by 
    navigating to `http://localhost:9000` in a browser.
    
    The default username/password is admin/admin. You will be prompted to change the password on 
    the first login.
    
    Because you have no projects at this stage, you are prompted to create a new project either by 
    creating one locally or by importing a project from a DevOps platform such as GitHub. You should choose the GitHub option as shown in Fig. 1. There are some other steps to complete before you can fill in the required information in the configuration creation dialog.
    
    ![Fig. 1. Finding the settings button in GitHub](images/sonarqube_github.png){: standalone #fig1 data-title="Finding the settings button in GitHub" }

## 2. Configure GitHub integration

This step involves creating a GitHub app and installing it in your GitHub personal account. This is 
all done via the GitHub web interface.

### Register a GitHub App

Follow the [instructions](https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/registering-a-github-app) 
provided by GitHub to register the SonarQube app. You will need the following values:

*   **App name**: sonarqube-YOUR-GITHUB-USERNAME
    Note that the app name must be unique across GitHub, hence the use of your username as an element.
*   **Homepage URL**: HTTP://localhost:9000
*   **Callback URL**: HTTP://localhost:9000
*   SonarQube provides [guidance](https://docs.sonarsource.com/sonarqube/latest/devops-platform-integration/github-integration/setting-up-at-global-level/setting-up-github-app/) on the values that need to be set on the GitHub app. The main points are:
    *   Generate a client secret. This is a hexadecimal string that can be copied from the GitHub
        page once it has been generated.
    *   Generate a private key. This is in the form of a `*.pem` file which is automatically 
        downloaded on creation.
    *   Disable Webhooks.
    *   Set repository, organisation and account permissions carefully.
    *   Allow the app to be installed on any account.

### Install the GitHub app in your personal account

Fig. 2 shows the page that is displayed once the app is created. To install it, click the button in the menu (1). Before doing so, note the other details that you will need to complete the SonarQube integration.

![Fig. 2. GitHub app details](images/github_app_details.png){: standalone #fig2 data-title="GitHub app details" }

*   Install button
*   App id
*   Client id
*   Client secret. Note that you can only copy a client secret immediately after creation. If you 
    did not copy it at the time, you will need to create a new one.
{: .figure-labels}

Complete the installation by following the prompts. Refer to the [GitHub instructions](https://github.com/settings/apps/sonarqube-coillarach/installations) if you have any difficulties.

## 3. Complete local configuration

In this step we will complete the SonarQube/GitHub integration using the information about the 
GitHub app you have just set up.

1.  Going back to the SonarQube web page, complete the configuration creation dialog using the 
    following values:
    
    *   **Configuration name**: Any descriptive name (e.g. _sonarqube-github_)
    *   **GitHub API URL**: https://api.github.com/
    *   **GitHub App ID**: The app id from the GitHub app details page
    *   **Client ID**: The client id from the GitHub app details page
    *   **Client Secret**: The client secret that you generated during GitHub app creation
    *   **Private Key**: The entire contents of the downloaded `*.pem` file
2.  Specify the account and repository details.
    
    On the project onboarding page, select the organisation and repository as shown in Fig. 3 and 
    click _Import_
    
    ![Fig. 3. GitHub project onboarding](images/github_integration.png){: standalone #fig3 data-title="GitHub project onboarding" }
    
3.  On the next page (_Clean as you Code_), select the option to use the global setting for the 
    project baseline, and then click the _Create Project_ button.
    
4.  The next page gives you options for how to analyse your projects. Choose the _Locally_ option.
    
    You will then be asked to choose the build technology for your project. Choose _Gradle_ so 
    that SonarQube generates the commands that you need for a Gradle build.
    
5.  On the next page, generate a project token as shown in Fig. 4.
    
    ![Fig. 4. Generating a project token](images/project_token.png){: standalone #fig4 data-title="Generating a project token" }
    
    The token is needed for communications between the scanner and SonarQube. You will need to use the 
    value as part of the CLI command so you should copy it and keep it somewhere. The SonarQube interface does not allow you to recover a token value at a later date. If you lose a token value, you can always generate a new one.
    

## 4. Add the SonarScanner plugin to Gradle

Analysis is performed by the [SonarScanner for Gradle](https://docs.sonarsource.com/sonarqube/latest/analyzing-source-code/scanners/sonarscanner-for-gradle/). 
This is a Gradle plugin, so there is no separate scanner tool to install. You only need to add the 
plugin to your project's build.

1.  Open the Gradle build file in the root of your project (`build.gradle` or `build.gradle.kts`) 
    and add the plugin identified by `org.sonarqube` to the `plugins` block. In a `build.gradle` 
    file (Groovy) this looks like
    
    ```groovy
    plugins {
        id "org.sonarqube" version "<current version>"
    }
    ```
    
    and in a `build.gradle.kts` file (Kotlin) it looks like
    
    ```kotlin
    plugins {
        id("org.sonarqube") version "<current version>"
    }
    ```
    
    Replace `<current version>` with the latest version of the plugin. You can find it in the 
    instructions that SonarQube displays for a Gradle project, or on the 
    [Gradle Plugin Portal](https://plugins.gradle.org/plugin/org.sonarqube). If your project 
    declares its plugin versions in a version catalogue, follow the pattern already used for the 
    other plugins.
    
2.  Sync the project in Android Studio so that Gradle picks up the change.

If you run into any kind of difficulty, please refer to the 
[detailed instructions](https://docs.sonarsource.com/sonarqube/latest/analyzing-source-code/scanners/sonarscanner-for-gradle/).

## 5. Run an analysis

Before using SonarQube, there is one housekeeping task that needs to be done in order to maintain 
control over the GitHub repo. The scanner stores its working files beneath the `build` directory 
of the project. Build output must not be committed, so check that your `.gitignore` file excludes 
the `build` directory. The templates described in the GitHub tutorial normally do so.

You are now ready to run an analysis for which you need both the _project key_ and the 
_project token_. The SonarQube page allows you to copy and paste the command that you need 
with these values already embedded as shown in Fig. 5, just after you have created the token. 
The commands displayed depend on the build technology you chose, so make sure that _Gradle_ is 
selected. However, if you want to re-use the same token you should copy it and save it somewhere. 
The SonarQube interface does not allow you to recover a token value at a later date.

![Fig. 5. SonarQube analysis commands](images/sonarqube_analysis_commands.png){: standalone #fig5 data-title="SonarQube analysis commands" }

For a Gradle build, a single command runs the analysis. It has the following form, where the 
placeholders are replaced by your own values:

```sh
./gradlew sonar \
  -Dsonar.projectKey=<project-key> \
  -Dsonar.host.url=http://localhost:9000 \
  -Dsonar.token=<project-token>
```

*   `./gradlew sonar`: This runs the `sonar` task provided by the plugin using the Gradle wrapper 
    in your project. On Windows, use `gradlew.bat` in place of `./gradlew` and enter the whole 
    command on one line.
*   `-Dsonar.projectKey`: The key that identifies your project in SonarQube.
*   `-Dsonar.host.url`: The address of your local SonarQube server.
*   `-Dsonar.token`: The project token that you generated earlier.

Copy the command from the SonarQube page and paste it into the Terminal tool window in Android 
Studio, making sure that the terminal is open at the root folder of your project. The results are 
delivered to the web dashboard when the task completes.

Once the command terminates, go to the SonarQube dashboard to see the results.

### Including test coverage

By default, the summary reports zero coverage because the scanner does not know where to find 
coverage data. [JaCoCo](https://docs.gradle.org/current/userguide/jacoco_plugin.html) is the 
usual tool for measuring coverage in a Gradle build. For a standard Java module, apply the 
JaCoCo plugin and enable the XML report that SonarQube reads:

```groovy
plugins {
    id 'java'
    id 'jacoco'
}

test {
    finalizedBy jacocoTestReport
}

jacocoTestReport {
    dependsOn test
    reports {
        xml.required = true
    }
}
```

The XML report is written to `build/reports/jacoco/test/jacocoTestReport.xml` by default. Run the 
tests and generate the report before the analysis, and tell the scanner where the report is by 
adding another property to the command:

```sh
./gradlew test jacocoTestReport sonar \
  -Dsonar.projectKey=<project-key> \
  -Dsonar.host.url=http://localhost:9000 \
  -Dsonar.token=<project-token> \
  -Dsonar.coverage.jacoco.xmlReportPaths=build/reports/jacoco/test/jacocoTestReport.xml
```

{: .note-title}
> <i class="fa-solid fa-circle-info"></i> Note
>
> An Android module is configured differently. Its unit tests are run by variant-specific tasks 
> such as `testDebugUnitTest` rather than `test`, so the JaCoCo report task and the location of 
> the XML report differ from the standard Java values shown above and must be configured for your 
> project. Check the Android Gradle plugin and JaCoCo documentation for the setup that suits the 
> versions you are using, and then set `sonar.coverage.jacoco.xmlReportPaths` to the location of 
> the XML report that it produces.

## 6. Examine the results

The first analysis page shown in the SonarQube web interface is a summary like the one shown in Fig. 6.

![Fig. 6. SonarQube analysis summary](images/sonarqube_summary.png){: standalone #fig6 data-title="SonarQube analysis summary" }

The example analysis shown here is for a sample project that has no tests, and your own results 
will differ. The summary shows that there are two potential reliability issues, 28 potential 
maintainability issues and zero test coverage. You can hover your mouse cursor over some of the 
elements on the page to learn more about what they mean.

Clicking the numerical value in each of the summary sections allows you to drill down to more detail. 
Doing that on the maintainability issues, for example, will display all 28 issues in a list. 
Clicking on one of the issues will let you drill down further to see the part of the codebase that 
contains the issue. The analysis also provides an explanation of why it is a problem and how to fix it.

### Measures and metrics

As well as identifying specific lines of code that might indicate problems, SonarQube also 
calculates some high-level quality measures. You can see them by clicking the _Measures_ item 
in the menu which will take you to a page like the one shown in Fig. 7.

![Fig. 7. SonarQube measures summary page](images/sonarqube_measures.png){: standalone #fig7 data-title="SonarQube measures summary page" }

The overall health of the project is presented in graphical form (2) by default. This can be 
changed to a list display if needed, but the graphical version gives a good overall impression. 
Individual code files are shown as circles where the size of the circle indicates the size of the 
file in terms of lines of code. The colour depends on the number of serious issues identified in 
the file. In this case, they are all green indicating no major issues.

The vertical axis of the graph denotes test coverage - in the example, there are no tests and so 
all of the circular symbols appear at the top. The horizontal axis is technical debt (3) and its 
units are the estimated time required to fix the issues identified.

Most of the measures in the list are calculated by counting issues of particular kinds. However, 
the complexity measure (4) is calculated differently.

## 7. Stop SonarQube

SonarQube consumes very few resources where it is not active, and it is safe to leave it running. 
However, you may want to stop it just for tidiness. If so, use one of the following commands at a 
terminal prompt:

Windows:

```sh
StartSonar.bat stop
```

Mac or Linux:

```sh
sonar.sh stop
```
If you would like SonarQube to start automatically when you boot your computer, you can configure 
it as a service. Doing this is beyond the scope of this tutorial, but the SonarQube documentation 
provides clear 
[instructions](https://docs.sonarsource.com/sonarqube/latest/setup-and-upgrade/configure-and-operate-a-server/operating-the-server/).
