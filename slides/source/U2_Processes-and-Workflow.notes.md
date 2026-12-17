---
title: "Unit 2 Speaker Notes - Processes and Workflow"
---

<!-- Build to Word with:
     pandoc source/U2_Processes-and-Workflow.notes.md -o "U2 Speaker Notes - Processes and Workflow.docx" -->

## Slide 1: Processes and Workflow

**Narrative Link:** This is the opening slide of the unit, following the unit on code quality. Open by saying that quality code needs a quality process around it.

**Key Concepts:** Software engineering processes, project complexity management, maintainability.

**Speaker Notes:** Welcome. This session explores how structured processes and workflows allow us to manage the inherent complexity of software projects. By following systematic approaches from planning to deployment, we ensure the creation of high-quality, maintainable software.

**Fun Fact:** None for this slide.

**Narrative Transition:** We will begin by distinguishing between team-wide expectations and individual habits.

---

## Slide 2: The Foundation of Software Development

**Narrative Link:** Builds on the definition of processes introduced on Slide 1.

**Key Concepts:** Standard processes (Agile, Scrum, Kanban), personal workflow, collaborative tools (GitHub, GitLab, Jira).

**Speaker Notes:** Success is built on two pillars. Standard processes align the team using methodologies like Agile, Scrum or Kanban, supported by collaborative tools such as GitHub, GitLab and Jira. Personal workflows are the individual habits, such as personal organisation, regular refactoring and meaningful commit messages, that boost productivity and code quality.

**Fun Fact:** None for this slide.

**Narrative Transition:** A primary tool for both the team and the individual is version control.

---

## Slide 3: Version Control Fundamentals

**Narrative Link:** Version control is a core standard process mentioned on Slide 2.

**Key Concepts:** Version history, distributed collaboration, CI/CD support.

**Speaker Notes:** Version control is the backbone of modern development. It allows teams to track the history of changes, knowing who modified what, when, and why. Systems like Git let each developer work on their own copy and then synchronise with the team. It is also essential for supporting automated CI/CD pipelines.

**Fun Fact:** None for this slide.

**Narrative Transition:** To use version control effectively, we must understand the repository.

---

## Slide 4: Understanding Repositories

**Narrative Link:** A repository is the place where version control (Slide 3) takes place.

**Key Concepts:** Repository, commits and snapshots, unique identifiers (hashes), undo.

**Speaker Notes:** A repository is a centralised location that stores all the project files and their history, so that many developers can collaborate while every change is tracked. Every commit is a snapshot of the codebase at a specific point in time, identified by a unique hash and a descriptive message. The history records author, timestamp and description. Because we track history, we can always undo changes, but only for versions that were committed, so commit often.

External example: Major open-source projects, like the VS Code repository, let you browse thousands of historical snapshots to see how the project evolved: https://github.com/microsoft/vscode/commits/main.

**Fun Fact:** None for this slide.

**Narrative Transition:** Modern repositories are rarely in just one location; they are usually distributed.

---

## Slide 5: Distributed Version Control

**Narrative Link:** Explains the distributed collaboration concept mentioned on Slide 3.

**Key Concepts:** Forking and cloning, pushing and pulling, synchronisation challenges.

**Speaker Notes:** In a distributed system like Git, every developer has a full copy of the project history locally rather than relying on a single central server. We fork to create a personal copy of someone else's repository, and clone to get a local copy on our machine. Because several people work at once, local repositories diverge over time, so regular pulling and pushing keeps the copies compatible with the shared project and helps avoid conflicts.

**Fun Fact:** None for this slide.

**Narrative Transition:** Not every file in our local copy should be pushed to the shared team repository.

---

## Slide 6: Protecting Sensitive Information

**Narrative Link:** Addresses the security risks of pushing code (Slide 5) to shared spaces.

**Key Concepts:** .gitignore, security risks (API keys and passwords), repository hygiene.

**Speaker Notes:** The .gitignore file is a security essential. It tells version control which files and directories to ignore, which prevents sensitive data such as API keys, passwords or database credentials from being exposed in the repository. It also manages environment-specific settings that differ between development, testing and production, and keeps the repository clean by ignoring temporary files, build artefacts and local settings.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at a concrete example of how to implement this.

---

## Slide 7: .gitignore Example

**Narrative Link:** Provides a practical application of the concepts on Slide 6.

**Key Concepts:** .env files, environment variables, keeping secrets out of the repository.

**Speaker Notes:** Imagine a project that stores API keys and database credentials in a configuration file named .env. We list .env in the .gitignore so Git never tracks it, and we can add other files with secrets, such as config/secrets.json. Best practice is to load the sensitive values from environment variables at runtime, for example with System.getenv in Java, so that they stay outside the source code and can vary by environment. If a secret has already been committed, ignoring the file is not enough: the secret must be treated as exposed and replaced.

**Fun Fact:** None for this slide.

**Narrative Transition:** This leads us to the idea of different environments where code lives.

---

## Slide 8: Understanding Environments

**Narrative Link:** Connects the environment-specific settings from Slide 6 to the wider system architecture.

**Key Concepts:** Development environment (sandbox), testing and staging (quality assurance), production (live).

**Speaker Notes:** An environment is the working context of a system. The major distinction is between production, where the system is in actual use, and development, where developers make changes. Developers work in a local development sandbox. Before going live, code is rigorously tested in a staging environment that closely resembles production but is not customer-facing. Production must be highly reliable, secure and optimised for performance.

External example: Professional platforms like Heroku let developers manage these stages through pipelines: https://www.heroku.com/continuous-delivery.

**Fun Fact:** None for this slide.

**Narrative Transition:** Synchronising code across these environments is the next challenge.

---

## Slide 9: Environment Synchronisation

**Narrative Link:** Details the movement of code between the environments defined on Slide 8.

**Key Concepts:** Source of truth, deploying, fetching.

**Speaker Notes:** The slide shows four cards in the order the code flows: development, the GitHub repository, test, and production. The original slide drew these as a hub with four boxes. Repository management tools such as GitHub manage the synchronisation of the environments, and the repository is the source of truth for code. Developers push code to it after completing changes. Once quality assurance procedures are complete, the code can be deployed to production, and only stable releases are deployed. Developers also need to fetch changes from the repository regularly to keep their own development environment up to date.

**Fun Fact:** None for this slide.

**Narrative Transition:** The actual deployment can happen in several ways.

---

## Slide 10: Deployment Strategies

**Narrative Link:** Elaborates on the deploy action shown on Slide 9.

**Key Concepts:** Manual deployment (control against error), automated deployment (CI/CD), scalability.

**Speaker Notes:** Manual deployment offers complete control and flexibility for last-minute changes, and teams learn from it, but it is slow, prone to human error and inconsistent between deployments. Automated deployment, using CI/CD pipelines, is faster, more consistent and reduces human error, and it scales as the project grows, which makes it the preferred choice despite the complex initial setup, the maintenance overhead and the steep learning curve.

**Fun Fact:** None for this slide.

**Narrative Transition:** Before code is even written for deployment, we must manage the work as an issue.

---

## Slide 11: Issue Management

**Narrative Link:** Transitions from infrastructure (environments) to task management.

**Key Concepts:** Issue lifecycle, backlog, accountability.

**Speaker Notes:** Issues track tasks, bugs and feature requests. The slide lists the seven stages of the lifecycle: creation, selection, assignment, elaboration, implementation, review and merge. Work moves from a backlog to selection for a sprint, then assignment and eventual merging. Assigning issues ensures accountability within the team. Mastering the basics of creating, labelling, assigning and collaborating on issues helps you stay organised and contribute effectively.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at the different types of issues that enter our backlog.

---

## Slide 12: Issue Creation Sources

**Narrative Link:** Expands on the creation phase (stage 1) of the issue lifecycle.

**Key Concepts:** User stories, bug reporting, feature requests, technical debt.

**Speaker Notes:** Issues come from many sources. During initial development the main source is the analysis work that produces user stories. After that come bug reports for defects, feature requests for new functionality, technical debt for necessary refactoring, task management for breaking work into trackable units, security vulnerabilities, and performance issues. The slide shortens the original wording: for security vulnerabilities, the work is addressing concerns and implementing protective measures; for performance, optimising the system and addressing bottlenecks.

**Fun Fact:** None for this slide.

**Narrative Transition:** Once an issue is created, it must be elaborated to be useful.

---

## Slide 13: Issue Elaboration

**Narrative Link:** Details the elaboration phase (stage 4) of the issue lifecycle.

**Key Concepts:** Clear descriptions, steps to reproduce, acceptance criteria, decomposition.

**Speaker Notes:** Elaboration makes an issue actionable by giving it a thorough description, context and specific requirements. The six elements are a clear description, steps to reproduce a bug reliably, expected against actual behaviour, technical specifications such as dependencies, code snippets, database structures or integration points, acceptance criteria (knowing when the job is done), and priority and severity. Elaboration also covers decomposition: breaking large tasks into smaller, manageable subtasks.

**Fun Fact:** None for this slide.

**Narrative Transition:** We use a specific method to determine whether an elaborated task is truly ready for development.

---

## Slide 14: Definition of Ready: INVEST Method

**Narrative Link:** Provides a quality check for the elaboration phase on Slide 13.

**Key Concepts:** Definition of Ready (DoR), INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable).

**Speaker Notes:** The Definition of Ready is a checklist that defines the criteria for starting a development task, which prevents dead ends in development. We use the INVEST acronym: tasks should be Independent, Negotiable (not over-constrained, with room to negotiate implementation), Valuable (usually captured by acceptance criteria), Estimable, Small (a few person-days of work), and Testable (tests easy to define and not overly complex).

External example: Bill Wake, who created the INVEST model, explains its application for agile teams here: https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/.

**Fun Fact:** None for this slide.

**Narrative Transition:** After a task is ready, we move into implementation.

---

## Slide 15: Implementation Best Practices

**Narrative Link:** Moves to the implementation phase (stage 5) of the lifecycle.

**Key Concepts:** Meaningful commits, parallel testing, Definition of Done (DoD).

**Speaker Notes:** Implementation involves writing code and testing it in parallel, then committing changes to the local repository. We should make small, frequent and meaningful commits, at logical points, with descriptive messages, and avoid committing broken code. A task is only done when it meets the Definition of Done: code complete and reviewed, tests written and passing, no critical bugs remaining, acceptance criteria met, documentation updated, deployed to the test environment and performance verified.

**Fun Fact:** None for this slide.

**Narrative Transition:** During implementation, developers use branches to keep their work isolated.

---

## Slide 16: Branching and Merging

**Narrative Link:** Explains how the implementation changes from Slide 15 are isolated in the repository.

**Key Concepts:** Branch isolation, parallel workflows, merging.

**Speaker Notes:** A branch is a separate version of the project. It lets developers work on features, bug fixes or experiments independently without affecting the stable main branch. Walk through the diagram: main is the stable production branch; next_release collects finished work ahead of a release; feature_1 holds independent changes and tests; feature_2 is parallel development work. Each branch starts as a copy of the code at a specific point in time, and its changes are tracked separately. Once the work is complete and reviewed, it is merged back towards the main branch.

**Fun Fact:** None for this slide.

**Narrative Transition:** A simple, standard way to manage this is GitHub Flow.

---

## Slide 17: GitHub Flow Workflow

**Narrative Link:** Provides a procedural model for the branching and merging concepts just discussed.

**Key Concepts:** Feature branches, pull requests (PR), branch deletion.

**Speaker Notes:** GitHub defines a basic workflow called GitHub Flow. It is a lightweight, six-step process: create a branch from main, make code changes and commit regularly with descriptive messages, open a pull request to propose your changes and start discussion, address review comments, merge the pull request once approved, and delete the branch to clean up. This simple but effective process ensures quality and collaboration throughout the development lifecycle.

External example: GitHub's own guide visualises this workflow for teams: https://docs.github.com/en/get-started/using-github/github-flow.

**Fun Fact:** None for this slide.

**Narrative Transition:** GitHub Flow is particularly effective when multiple developers are working simultaneously.

---

## Slide 18: Parallel Feature Development

**Narrative Link:** Expands the workflow on Slide 17 to a team environment.

**Key Concepts:** Multi-developer workstreams, conflict avoidance, pull request triggers.

**Speaker Notes:** Several pieces of development work go on at once, each by a different developer, and it is essential that the changes do not conflict. In teams, each developer uses a separate branch for their feature: one works on feature 1 and a second on feature 2, and when both are complete they are merged into the new release branch. A merge is triggered by a pull request. With a PR the developer indicates that the changes and testing are complete and that the code is ready to be pulled into the parent branch, after final review.

**Fun Fact:** None for this slide.

**Narrative Transition:** The PR process leads directly into one of our most important quality tools: code review.

---

## Slide 19: Code Reviews

**Narrative Link:** Explains the review phase (stage 6) triggered by the pull request on Slide 18.

**Key Concepts:** Quality enhancement, developer education, feedback mechanism, community aspect.

**Speaker Notes:** The code review is a crucial part of the process. It directly checks the quality of code being produced, educates less experienced developers in the organisation's expectations, and provides a feedback mechanism through which expectations can evolve over time. The community aspect is that each reviewer takes an active role in enhancing the quality of the whole team's output, which is a professional responsibility. The ring shows the four benefits clockwise from the top left. Lightweight, agile reviews are generally preferred over formal 1970s-style Fagan inspections.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at how the code review process fits into the development timeline.

---

## Slide 20: Code Review Process

**Narrative Link:** Visualises the review step between completion and merging.

**Key Concepts:** PR signals, constructive feedback, reviewer as technical authority.

**Speaker Notes:** A code review happens between the completion of a set of changes and merging them into the main codebase. The four cards run in order: write code, submit the pull request, review, merge. Before development starts, the developer creates a feature branch to isolate changes, and there may be many commits until the work is complete. The pull request then signals that the review should take place. Reviewers act as technical authorities, and crucially their feedback must be constructive and tactful to maintain team morale and productivity. Conflicts are resolved at the merge.

**Fun Fact:** None for this slide.

**Narrative Transition:** For a review to be successful, the developer must prepare correctly.

---

## Slide 21: Preparing for Code Review

**Narrative Link:** Connects the review process to the best practices of Slide 15.

**Key Concepts:** Impact analysis, SOLID principles, static analysis, rebasing.

**Speaker Notes:** Before opening a pull request, developers should self-check their work. Ask: have you checked the wider impact on the system (impact analysis), applied the coding conventions for the language, applied principles such as SOLID, checked for code smells and applied Clean Code principles, created and run sufficient unit tests, and checked the hints from static analysis tools in the IDE? Rebasing onto the main branch is also recommended to resolve conflicts early.

**Fun Fact:** None for this slide.

**Narrative Transition:** Sometimes conflicts are unavoidable and must be resolved.

---

## Slide 22: Conflict Resolution

**Narrative Link:** Discusses the challenges of merging parallel branches from Slide 18.

**Key Concepts:** Code conflicts, overlapping changes, prevention strategies.

**Speaker Notes:** A conflict occurs when two or more developers change the same part of a file and Git cannot automatically decide how to merge the changes. Common causes are simultaneous changes to the same file, working on an outdated branch, merging or rebasing, concurrent work on shared files, large-scale refactoring and delayed pull requests. We can prevent conflicts by syncing or rebasing regularly, communicating with teammates, breaking work into small tasks, completing tasks quickly, using feature flags for large changes and conducting impact analysis.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at the actual markers Git uses to show a conflict.

---

## Slide 23: Conflict Resolution Example

**Narrative Link:** Technical demonstration of the conflict concepts on Slide 22.

**Key Concepts:** Conflict markers (<<<<<<<, =======, >>>>>>>), manual resolution, IDE tools.

**Speaker Notes:** Developer A changes the date format in Main.java to YYYY-MM-DD while, in parallel, Developer B changes the same line to DD/MM/YYYY. After attempting a merge, Git modifies the file to show both. The code between <<<<<<< HEAD and ======= is from the current branch (the branch you were on when you started the merge); the code between ======= and >>>>>>> feature-branch is from the branch being merged. The file will not compile until the markers are removed, which is the point: the developer must resolve it. IDEs like Visual Studio Code, IntelliJ IDEA and Android Studio provide visual interfaces to make this easier.

**Fun Fact:** None for this slide.

**Narrative Transition:** So how might the developer resolve it?

---

## Slide 24: Conflict Resolution: Resolved

**Narrative Link:** This slide is new in the rebuilt deck. It shows the outcome of the conflict on Slide 23; the original deck described the resolution only in words.

**Key Concepts:** Manual resolution, handling both versions, communication.

**Speaker Notes:** The developer must manually resolve the conflict by choosing which date format to keep, or by creating a flexible solution that handles both. Here displayDate takes the format as a parameter, with the original format as the default, and the file compiles again. Effective conflict resolution requires clear communication between team members and attention to detail.

**Fun Fact:** None for this slide.

**Narrative Transition:** After resolving conflicts and merging, final quality checks are performed.

---

## Slide 25: Workflow and Quality Checks

**Narrative Link:** Summarises the quality process from pre-merge (Slides 15 to 21) to post-merge.

**Key Concepts:** Pre-merge (unit testing and review) against post-merge (build, integration and regression testing).

**Speaker Notes:** A software engineer contributes to a project through good programming practice and adherence to the agreed workflow of the team. Quality assurance is divided into phases. Pre-merge checks focus on individual code quality: impact analysis, self-review, unit tests, static analysis, rebase and code review. Once review comments are addressed, the code is merged. Post-merge checks, often automated, focus on the operation of the entire system including the new code, using build verification, integration and regression testing to ensure no new bugs were introduced. The original deck showed these as three arrow bars; they are three numbered columns here.

**Fun Fact:** None for this slide.

**Narrative Transition:** We conclude with the key takeaways of the session.

---

## Slide 26: Key Takeaways

**Narrative Link:** Summarises the entire presentation.

**Key Concepts:** Issue lifecycle (seven stages), core environments (three), GitHub Flow (six steps).

**Speaker Notes:** We have covered how the seven-stage issue lifecycle provides accountability from creation to merge, how the three core environments (development, testing and production) ensure safe delivery, and how the six steps of GitHub Flow support collaboration. Understanding and following structured processes and workflows is essential for high-quality, maintainable software. By combining standard processes with positive individual habits, teams can deliver exceptional software on time while maintaining code quality and team collaboration.

**Fun Fact:** None for this slide.

**Narrative Transition:** Thank you for your time. Are there any questions?

---

## Slide 27: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit cover each topic in more depth, with further reading.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit2_processes/. They contain the complete conflict resolution example, the pre-merge and post-merge checklist and further reading on issues, branching and code reviews. The other links are the GitHub Flow guide, Bill Wake's article on INVEST, the Scrum Alliance and Scrum.org articles on Definition of Ready and Definition of Done, and Heroku's description of pipelines.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 2. The next unit looks at systems lifecycles and evolution.
