# Unit 2: Processes and Workflow

title: Unit 2: Processes and Workflow

<!--
Source: slides/Processes-and-Workflow.pptx (25 Gamma slides) -> 27 slides on the Module template
(25 original slides, one added slide for the resolved conflict example, and References).
Pictures kept: slide 16 (Git branching diagram) and slide 19 (four-segment ring). Slides 9, 20 and 24
were shapes that the text sat on, so they are rebuilt with native Cards 4, Cards 4 and Numbered 3.
Java is abridged from notes/unit2_processes/conflict_resolution.md.
-->

## Slide 1: Processes and Workflow
layout: Title

### 11 pill
UNIT 2

### 12 pill
60 MINUTES

### 1 plain
Understanding and following structured processes and workflows is essential for creating high-quality, maintainable software. This unit explores systematic approaches to managing project complexity, from planning and coding to testing and deployment.

## Slide 2: The Foundation of Software Development
layout: Cards 2

### 10 card
Standard Processes
Software development processes provide systematic approaches using collaborative tools like GitHub, GitLab, and Jira. Teams follow methodologies such as Agile, Scrum, or Kanban to ensure efficient project completion with clear communication and proper task tracking.

### 11 card
Personal Workflow
Individual habits guide day-to-day development, including personal organisation, regular refactoring, meaningful commit messages, and a clean development environment. Good personal workflow fosters productivity and code quality.

### 30 callout
Success rests on two pillars: team-wide processes and individual habits.

## Slide 3: Version Control Fundamentals
layout: Cards 3

### 10 card
Track Changes
Version control allows teams to manage code changes, track history, and collaborate effectively. It shows who made modifications, when, and why.

### 11 card
Distributed Collaboration
Systems like Git let each developer work independently on their own copy of the project, then synchronise changes with the team.

### 12 card
CI/CD Support
Version control supports continuous integration and deployment by enabling automated testing and deployment pipelines.

### 30 callout
Version control is the backbone of modern development: it supports both the team process and the individual workflow.

## Slide 4: Understanding Repositories
layout: Cards 3

### 10 card
Commit Changes
Developers save files through the commit action. Each commit is a snapshot of changes with a unique identifier and a descriptive message.

### 11 card
Track History
File version history records all changes made over time, including author, timestamp, and description of the modification.

### 12 card
Undo Changes
Changes can always be undone, but only for committed versions. Committing often is therefore good practice.

### 30 callout
A repository is a central location holding a project's files and their version history, so many developers can collaborate.

## Slide 5: Distributed Version Control
layout: Cards 2

### 10 card
Key Actions
- **Fork**: personal copy of someone else's repository
- **Clone**: local copy of a repository on your machine
- **Pull**: sync updates from the remote repository
- **Push**: send local changes to the remote repository

### 11 card
Synchronisation Challenges
Since multiple developers work simultaneously, their local repositories may diverge over time. Regular pulling and pushing helps avoid conflicts and keeps changes compatible with the shared project.

### 30 callout
In Git every developer holds the full project history locally, rather than relying on a single central server.

## Slide 6: Protecting Sensitive Information
layout: Cards 3

### 10 card
Prevent Security Risks
Protect secret values like API keys, passwords, database credentials, or private tokens that should never be exposed in the repository.

### 11 card
Environment-Specific Settings
Manage local machine configurations that differ between development, testing, and production without leaking confidential data.

### 12 card
Keep Repository Clean
Prevent unnecessary files, such as temporary files, build artefacts, or local settings, from cluttering the repository.

### 30 callout
The `.gitignore` file tells version control which files and directories to ignore and not track.

## Slide 7: .gitignore Example
layout: Code 2-up

### 20 label
A .env file holding secrets

### 21 label
A .gitignore file to protect them

### 10 code
```text
# .env (ignored by Git)
API_KEY=abcd1234secretapikey
DB_USER=admin
DB_PASSWORD=supersecretpassword
DB_HOST=localhost
DB_PORT=5432
```

### 11 code
```text
# .gitignore

# Ignore the .env file
# containing API keys and
# credentials
.env

# Optionally ignore other
# config files with secrets
config/secrets.json
```

### 30 callout
Best practice: load secrets from environment variables at runtime, outside the source code.

## Slide 8: Understanding Environments
layout: Cards 3

### 10 card
Development
Where developers write and test code locally: a sandbox for building features, fixing bugs, and experimenting.

### 11 card
Testing/Staging
Used for rigorous, controlled testing before deployment. Closely resembles production but is not customer-facing.

### 12 card
Production
The final, stable version deployed for end users. It needs to be highly reliable, secure, and optimised for performance.

### 30 callout
An environment is the working context of a system: production is where it is in use, development where it is changed.

## Slide 9: Environment Synchronisation
layout: Cards 4

### 10 card
Development
Push changes for feature work, and fetch regularly to keep your environment up to date.

### 11 card
GitHub Repository
The source of truth for code. Tools such as GitHub manage the flow between environments.

### 12 card
Test
Fetch and validate integrations, completing quality assurance.

### 13 card
Production
Deploy stable releases only, once quality assurance is complete.

### 30 callout
Developers push completed changes to the repository; code reaches production only after quality assurance.

## Slide 10: Deployment Strategies
layout: Cards 2

### 10 card
Manual Deployment
**Advantages**
- Complete control over each step
- Flexibility for last-minute changes
- Learning opportunity for teams
**Disadvantages**
- Prone to human error
- Time-consuming and inefficient
- Inconsistent between deployments

### 11 card
Automated Deployment
**Advantages**
- Consistent and significantly faster
- Reduced human error
- Scales well as the project grows
**Disadvantages**
- Complex initial setup
- Requires maintenance overhead
- Steep learning curve

## Slide 11: Issue Management
layout: Table

### 15 tbl
widths: 1.0, 2.6, 8.2
| Step | Stage | What happens |
| --- | --- | --- |
| 1 | Creation | Issues created for bugs, features, technical debt, or tasks |
| 2 | Selection | Choosing issues from the backlog for the sprint |
| 3 | Assignment | Designating responsibility to team members |
| 4 | Elaboration | Expanding and clarifying issue details |
| 5 | Implementation | Writing code and testing the solution |
| 6 | Review | Peer evaluation of completed work |
| 7 | Merge | Integrating changes into the main codebase |

### 30 callout
Issues track tasks, bugs, and feature requests; each moves from creation to merge.

## Slide 12: Issue Creation Sources
layout: Card + Cards 3x2

### 10 card
Where issues come from
Issues track different aspects of development. During initial development, the main source of new issues is the analysis work that produces user stories.

### 20 label
Common sources

### 11 card
Bug Reporting
Defects found in testing or production use

### 12 card
Feature Requests
New functionality requested by users or stakeholders

### 13 card
Technical Debt
Refactoring needed to maintain quality

### 14 card
Task Management
Breaking work into trackable units

### 15 card
Security Vulnerabilities
Concerns needing protective measures

### 16 card
Performance Issues
Bottlenecks and optimisation work

## Slide 13: Issue Elaboration
layout: Card + Cards 3x2

### 10 card
Making an issue actionable
Elaboration expands and clarifies an issue so that it is well defined and actionable, with a thorough description, context, and specific requirements.

### 20 label
Elements of a well-elaborated issue

### 11 card
Clear Description
What needs doing, or what problem is addressed

### 12 card
Steps to Reproduce
Steps that reliably reproduce a bug

### 13 card
Expected vs Actual
What should happen compared with what does

### 14 card
Technical Specifications
Dependencies, snippets, data, integration points

### 15 card
Acceptance Criteria
Conditions for the issue to count as resolved

### 16 card
Priority and Severity
How critical the issue is to the timeline

## Slide 14: Definition of Ready: INVEST Method
layout: Card + Cards 3x2

### 10 card
Definition of Ready (DoR)
A checklist of criteria for starting a development task. The INVEST method is a good way to decide whether a task is ready to be worked on.

### 20 label
INVEST

### 11 card
Independent
Can be worked on independently of any other task

### 12 card
Negotiable
Not over-constrained: room to negotiate how

### 13 card
Valuable
Value is clear, usually via acceptance criteria

### 14 card
Estimable
Time needed can be estimated reasonably accurately

### 15 card
Small
Ideally a few person-days of work

### 16 card
Testable
Tests are easy to define and not overly complex

## Slide 15: Implementation Best Practices
layout: Cards 2

### 10 card
Committing Code
- Make small, frequent commits
- Write descriptive commit messages
- Avoid committing broken code
- Commit often, but only meaningful changes
- Commit at logical points during development

### 11 card
Definition of Done
- Code complete and reviewed
- Tests written and passing
- No critical bugs remaining
- Meets acceptance criteria
- Documentation updated
- Deployed to test environment
- Performance verified

### 30 callout
Implementation means writing code, testing the solution, and committing changes to the local repository.

## Slide 16: Branching and Merging
layout: Image + Text

### 13 pic
file: images/U2_s16.png
alt: Git branching diagram with four branches. The main branch is the stable production branch, with release and bug fix commits. Below it, the next_release branch is created from main. From next_release, two branches run in parallel: feature_1 with change 1 and F1 change 1, and feature_2 with F2 change 1 and F2 change 2. Both feature branches are merged back into next_release, which is merged into main as a release.
credit: Source to be confirmed

### 14 caption
Figure: branches in a repository. Source to be confirmed.

### 1 text
A branch is a separate version of the project, so changes are isolated from the stable software.
- **main**: stable production branch
- **next_release**: collects finished work ahead of a release
- **feature_1**: independent changes and tests
- **feature_2**: parallel development work

## Slide 17: GitHub Flow Workflow
layout: Table

### 15 tbl
widths: 1.0, 3.6, 7.2
| Step | Action | What you do |
| --- | --- | --- |
| 1 | Create a Branch | Start from the main branch for your feature or fix |
| 2 | Make Code Changes | Commit regularly with descriptive messages |
| 3 | Create a Pull Request | Propose your changes and start discussion |
| 4 | Address Review Comments | Respond to feedback and make adjustments |
| 5 | Merge Your Pull Request | Once approved, merge into the main branch |
| 6 | Delete Your Branch | Clean up after a successful merge |

### 30 callout
GitHub Flow is a simple yet effective process that supports quality and collaboration.

## Slide 18: Parallel Feature Development
layout: Text + Callout

### 1 text
- Several pieces of development work go on at once, each by a different developer, and their changes must not conflict
- Create a separate branch for each piece of work: one developer works on feature 1 while a second works on feature 2
- Once both are complete, they are merged into the new release branch

### 30 callout
A pull request (PR) signals that changes and testing are complete and the code is ready to be pulled into the parent branch.

## Slide 19: Code Reviews
layout: Image + Text

### 13 pic
file: images/U2_s19.png
alt: Ring divided into four segments, each with an icon: top left a rosette with a tick for quality enhancement, top right a graduate with a book for developer education, bottom right a person with a star speech bubble for feedback mechanism, bottom left a group of people with a speech bubble for community aspect.

### 14 caption
The four benefits of code review

### 1 text
Code review is a crucial part of the process. Clockwise from the top left:
- **Quality Enhancement**: checks and improves the code produced
- **Developer Education**: teaches less experienced developers the organisation's expectations
- **Feedback Mechanism**: lets expectations evolve over time
- **Community Aspect**: improves the whole team's output

## Slide 20: Code Review Process
layout: Cards 4

### 10 card
1 Write Code
Create a feature branch to isolate changes, then implement the feature or fix. There may be many commits.

### 11 card
2 Submit PR
Push the branch and open a pull request, which signals that a code review should take place.

### 12 card
3 Review
The reviewer inspects the changes.

### 13 card
4 Merge
Resolve conflicts and merge into the main codebase.

### 30 callout
A code review happens between completing a set of changes and merging them into the main codebase.

## Slide 21: Preparing for Code Review
layout: Card + Cards 3x2

### 10 card
Before you open a pull request
Apply all the expected guidance and carry out the appropriate checks. This ensures a smooth review and maintains code quality.

### 20 label
Ask yourself

### 11 card
Check Wider Impact
Have you checked the impact on the wider system?

### 12 card
Apply Coding Conventions
Have you applied the conventions for the language?

### 13 card
Follow SOLID Principles
Have you applied principles such as SOLID?

### 14 card
Check for Code Smells
Have you checked for smells and applied Clean Code?

### 15 card
Test Thoroughly
Have you created and run enough unit tests?

### 16 card
Use Static Analysis
Have you checked the IDE's static analysis hints?

## Slide 22: Conflict Resolution
layout: Cards 2

### 10 card
Common Causes
- Simultaneous changes to the same file
- Working on an outdated branch
- Merging or rebasing branches
- Concurrent work on shared files
- Large-scale refactoring
- Delayed pull requests

### 11 card
Prevention Strategies
- Sync or rebase your branch regularly
- Communicate with teammates
- Break work into smaller tasks
- Complete tasks quickly
- Use feature flags for large changes
- Conduct impact analysis

### 30 callout
A code conflict occurs when developers change the same part of a file and Git cannot decide how to merge them.

## Slide 23: Conflict Resolution Example
layout: Code

### 10 code
```java
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;

public class Main {
    static void displayDate() {
<<<<<<< HEAD
        String date = LocalDate.now().format(DateTimeFormatter.ofPattern("yyyy-MM-dd"));
=======
        String date = LocalDate.now().format(DateTimeFormatter.ofPattern("dd/MM/yyyy"));
>>>>>>> feature-branch
        System.out.println("Today's date is " + date);
    }
}
```

### 30 callout
Developer A changed the format to YYYY-MM-DD and Developer B to DD/MM/YYYY; Git marks both versions.

## Slide 24: Conflict Resolution: Resolved
layout: Code

### 10 code
```java
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
public class Main {
    static void displayDate() {
        displayDate("YYYY-MM-DD");
    }
    static void displayDate(String format) {
        String date;
        if (format.equals("YYYY-MM-DD")) {
            date = LocalDate.now().format(DateTimeFormatter.ofPattern("yyyy-MM-dd"));
        } else {
            date = LocalDate.now().format(DateTimeFormatter.ofPattern("dd/MM/yyyy"));
        }
        System.out.println("Today's date is " + date);
    }
}
```

### 30 callout
Resolve by keeping one format or, as here, handling both. Clear communication and attention to detail matter.

## Slide 25: Workflow and Quality Checks
layout: Numbered 3

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 column
Pre-merge
Once a task is complete it is committed to the repository and reviewed by another developer. Checks cover individual code quality: impact analysis, self-review, unit tests, static analysis, rebase and code review.

### 11 column
Merge
Once review comments are addressed, the modified code is merged with the main codebase.

### 12 column
Post-merge
Further checks focus on the operation of the entire system including the new code: build verification, integration and regression testing.

## Slide 26: Key Takeaways
layout: Summary

### 20 circle
7

### 21 circle
3

### 22 circle
6

### 10 card
Issue Lifecycle Stages
From creation to merge, each of the seven stages ensures quality and accountability.

### 11 card
Core Environments
Development, testing, and production work together for reliable delivery.

### 12 card
GitHub Flow Steps
A simple yet effective workflow of six steps for collaborative development.

## Slide 27: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit2_processes/ |
| GitHub Flow | https://docs.github.com/en/get-started/quickstart/github-flow |
| INVEST (Bill Wake) | https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/ |
| Definition of Ready | https://resources.scrumalliance.org/Article/pros-cons-definition-ready |
| Definition of Done | https://www.scrum.org/resources/blog/done-understanding-definition-done |
| Heroku pipelines | https://www.heroku.com/continuous-delivery |
