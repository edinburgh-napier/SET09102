---
title: "Unit 7 Speaker Notes - DevOps"
---

<!-- Build to Word with:
     pandoc source/U7_DevOps.notes.md -o "U7 Speaker Notes - DevOps.docx" -->

## Slide 1: DevOps: Bridging Development and Operations

**Narrative Link:** This is the opening slide of the unit, so there is no earlier lecture to link back to. Open by saying that DevOps is about unifying development and operations into one collaborative delivery environment.

**Key Concepts:** DevOps definition (merging development and operations), silo elimination, and the three pillars: automation, collaboration and continuous improvement.

**Speaker Notes:** Welcome everyone. Today we are exploring DevOps, which is far more than just a set of tools; it is a cultural and organisational philosophy aimed at creating a unified environment. Traditionally, software was developed in "silos" where developers wrote code and operations teams managed the release, often leading to bottlenecks and miscommunication. DevOps seeks to replace this friction with shared responsibility. By aligning development processes with operational requirements, organisations can deliver software rapidly and reliably.

External example (not from the module sources): the "You Build It, You Run It" mantra popularised by Amazon, which encourages developers to take responsibility for operating their own services.

**Fun Fact:** None for this slide.

**Narrative Transition:** To see how this collaboration works in practice, let's first look at what DevOps promises, in a well-known quotation.

---

## Slide 2: The DevOps Revolution

**Narrative Link:** The title slide named the theme; this slide sets out the idea of breaking down silos and states the principles that the rest of the unit develops.

**Key Concepts:** Shared responsibility, continuous improvement, and the key principles: continuous integration, continuous delivery, automated testing and comprehensive monitoring.

**Speaker Notes:** DevOps breaks down the traditional silos between development and operations. The aim is a culture of shared responsibility and continuous improvement, supported by automation and streamlined processes. Read out the quotation from Rebecca Parsons: deployment celebrations should be about the value of the new features, not joyful relief that nothing went horribly wrong. Ask students what a stress-free release would need (automated tests, repeatable deployments, monitoring). The key principles listed here are the outline of the unit: continuous integration, continuous delivery, automated testing and comprehensive monitoring, all designed to speed up time to market while improving stability.

The old notes had no entry for this slide; these notes are new and follow the slide text.

**Fun Fact:** None for this slide.

**Narrative Transition:** Those principles are easiest to see as a continuous cycle of activities, the DevOps lifecycle.

---

## Slide 3: The DevOps Lifecycle

**Narrative Link:** Building on the definition of DevOps as a unified approach, this slide details the specific activities that form the continuous cycle.

**Key Concepts:** Seven activities in a ring: Plan, Create, Verify, Package, Release, Configure and Monitor. Development activities (creation and verification) combine with operational concerns (configuration, release and monitoring).

**Speaker Notes:** The lifecycle is a continuous cycle of improvement, which is why it is often drawn as a loop. Walk clockwise round the ring from Plan: define requirements and strategy, create (develop and write code), verify (test and validate quality), package (build deployment artefacts), release (deploy to environments), configure (manage infrastructure) and monitor (track performance and health). Monitoring feeds back into the next planning phase, so the process never ends. The ring combines development activities such as creation and verification with operational concerns including configuration, release and monitoring, giving a continuous cycle of planning, building, testing, deploying and improving software. The ring has seven segments, and the figure's source is to be confirmed.

External example (not from the module sources): tools like Jira or Trello are often used in the Plan phase to manage requirements. Atlassian publishes an overview of the DevOps lifecycle.

**Fun Fact:** None for this slide.

**Narrative Transition:** This continuous cycle is only possible if we break down the silos that traditionally separated these stages.

---

## Slide 4: Breaking Down the Silos

**Narrative Link:** Now that we have seen the ideal lifecycle, this slide contrasts it with the traditional approach to show why DevOps was needed.

**Key Concepts:** Traditional approach (separate teams, handoff friction) against the DevOps solution (shared responsibility and common goals).

**Speaker Notes:** In the traditional model, developers focused on features while operations focused on stability and infrastructure. This created a "wall of confusion" at the handoff. DevOps removes the barriers through shared responsibility, continuous collaboration and integrated workflows. When developers and operations staff work together from the start they align on a common goal: delivering high-quality software quickly. This needs a cultural change in which autonomy and accountability are shared.

External example (not from the module sources): "ChatOps" integrates tools such as Slack with deployment pipelines, so that Dev and Ops both see real-time deployment status in a shared channel.

**Fun Fact:** None for this slide.

**Narrative Transition:** Achieving this integration relies on a few core practices.

---

## Slide 5: Core DevOps Practices

**Narrative Link:** We have discussed the culture and the lifecycle; now we turn to the technical practices that make the DevOps philosophy work.

**Key Concepts:** Continuous integration, infrastructure as code and continuous monitoring.

**Speaker Notes:** DevOps rests on three core practices. Continuous integration automates testing and integration of code, giving immediate feedback and allowing frequent releases with confidence. Infrastructure as code treats servers and networks like software, defined in version-controlled scripts, so environments are reproducible and scalable. Continuous monitoring gives real-time insight into performance and stability, so problems are found and fixed proactively, ideally before users notice them.

External example (not from the module sources): Prometheus is a leading open-source tool for monitoring and alerting in cloud-native environments.

**Fun Fact:** None for this slide.

**Narrative Transition:** By adopting these practices organisations pursue clear goals and gain measurable benefits.

---

## Slide 6: DevOps Goals and Benefits

**Narrative Link:** This slide summarises the "why" behind the practices: the outcomes for the business and the team.

**Key Concepts:** Primary goals (collaboration, efficiency through automation, fast feedback loops, rapid response, continuous improvement) and key benefits (faster time to market, quality, reduced risk, productivity, customer satisfaction).

**Speaker Notes:** The ultimate goal is a fast, iterative feedback loop, which lets teams respond quickly to user needs. Automating the repetitive parts of deployment reduces human error and improves productivity. The business benefits follow: software reaches the market faster, and when it does it is more stable. Better quality in turn leads to better customer satisfaction.

External example (not from the module sources): the DORA research reports that high-performing DevOps teams deploy far more frequently than low-performing ones; check the current DORA report for exact figures before quoting a number.

**Fun Fact:** None for this slide.

**Narrative Transition:** To see how we reached this point, let's look at the evolution of DevOps over the last two decades.

---

## Slide 7: The Evolution of DevOps: 2000-2020

**Narrative Link:** This slide gives historical context: the practices we have just met grew out of specific industry needs.

**Key Concepts:** Four milestones: early 2000s (Agile), 2008 (the term "DevOps"), 2013 (Docker) and the late 2010s (Kubernetes).

**Speaker Notes:** Agile methods began to speed up development in the early 2000s, which ironically made the separation from operations even more obvious. In 2008 Patrick Debois popularised the term "DevOps" at the first DevOpsDays event in Belgium, bringing developers, operations staff and system administrators together. A major turning point came in 2013 when Docker allowed applications and their dependencies to be packaged together so that they run the same way in every environment. In the late 2010s Kubernetes and other orchestration tools matured and made deployment and infrastructure management practical at scale. Overall, the journey from isolated teams to integrated DevOps introduced automation tools and CI/CD pipelines that enabled frequent, reliable deployments.

External example (not from the module sources): Docker containers are like shipping containers; software can move between different "ships" (servers) without anyone worrying about what is inside.

**Fun Fact:** None for this slide.

**Narrative Transition:** Those tools laid the foundation; modern DevOps since 2020 has added more advanced concepts.

---

## Slide 8: Modern DevOps: 2020-Present

**Narrative Link:** Moving from history to the present day, this slide covers current trends such as security integration and AI.

**Key Concepts:** Cloud-native technologies, DevSecOps, AI-driven operations and remote collaboration.

**Speaker Notes:** Modern DevOps is no longer just about speed. Cloud-native technologies (Kubernetes and containers) support scalable microservice architectures. With DevSecOps, security is built into the pipeline: instead of checking for vulnerabilities at the end, automated testing, vulnerability scanning and compliance checks run inside CI/CD. AI-driven operations use machine learning for predictive analytics, anomaly detection and automated remediation. Finally, distributed teams rely on integrated platforms for version control, CI/CD and real-time collaboration across locations.

External example (not from the module sources): Snyk is a popular DevSecOps tool that scans code for vulnerabilities during development.

**Fun Fact:** None for this slide.

**Narrative Transition:** As systems grow more complex we need better ways of understanding them, which leads to observability.

---

## Slide 9: Observability: The Modern Pillar

**Narrative Link:** This expands on the "Monitor" activity of the lifecycle by introducing tools for understanding system behaviour in depth.

**Key Concepts:** Observability against simple monitoring; metrics and dashboards (Prometheus and Grafana); centralised logging (the Elastic Stack); commercial platforms; distributed tracing.

**Speaker Notes:** In a world of microservices, simple monitoring is not enough; we need observability: insight into system health, performance and dependencies across services and environments. Prometheus and Grafana collect metrics and time-series data and display them on dashboards. The Elastic Stack (Elasticsearch, Logstash and Kibana) aggregates and analyses logs centrally. DataDog and New Relic are comprehensive platforms for application performance monitoring, infrastructure monitoring and real user monitoring. Splunk and Honeycomb offer advanced log management and distributed tracing. These tools help teams understand the "why" behind a problem, not just the "what".

External example (not from the module sources): distributed tracing in Honeycomb shows how long each part of a single request takes as it crosses many services.

**Fun Fact:** None for this slide.

**Narrative Transition:** With infrastructure and monitoring in place, we can turn to the engine of DevOps: CI/CD.

---

## Slide 10: Understanding CI/CD

**Narrative Link:** This slide defines the two most important acronyms in the DevOps toolkit, introduced as a core practice on Slide 5.

**Key Concepts:** Continuous integration; continuous delivery; continuous deployment.

**Speaker Notes:** CI/CD is the backbone of the DevOps pipeline. Continuous integration means developers integrate code changes into a shared repository regularly, often several times a day, and each integration triggers an automated build and test, so errors are caught early. Continuous delivery goes a step further and keeps the code in a deployable state at all times, even if a person still chooses when to release. Continuous deployment goes further again, deploying every validated change to production without human intervention. The notes for this unit explain that DevOps is the broad cultural philosophy, while CI/CD is the set of practices and tools, often part of a DevOps strategy, focused on automating integration, testing and deployment.

External example (not from the module sources): a team using CI can catch a syntax error minutes after a commit rather than days later in a manual merge.

**Fun Fact:** None for this slide.

**Narrative Transition:** To make this happen, code moves through a structured sequence of steps called the pipeline.

---

## Slide 11: The CI/CD Pipeline Stages

**Narrative Link:** This slide gives a high-level overview of the standard workflow that every code change goes through.

**Key Concepts:** Six stages: source checkout, dependencies, build, test, review and deploy to staging.

**Speaker Notes:** The pipeline is a structured sequence of steps, most of them automated. When a developer pushes code the pipeline starts, checks the code out into a clean environment, installs the libraries it needs, builds the software and runs automated tests. After a human review, the code is released to staging. Each stage provides immediate feedback, so developers can catch issues early and fix them while the change is still fresh in their minds. Notifications at key points (build complete, tests failed, deployment succeeded) keep the team informed. The next five slides take these stages in turn.

This slide was rebuilt: the original showed six small icons on a row of chevrons with the stage names as separate text. The six stages are now cards in order, numbered 1 to 6.

External example (not from the module sources): if a build fails at the Test stage the developer is told at once by email or Slack and the broken code goes no further.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at the very first step of the journey: initialisation.

---

## Slide 12: Pipeline Stage 1: Initialisation

**Narrative Link:** We now enter the deep dive into the pipeline, starting with how the system prepares its environment.

**Key Concepts:** Source code checkout; dependency installation; environmental consistency.

**Speaker Notes:** Initialisation is about creating a clean, isolated starting point. By checking out a fresh copy of the code from version control (such as Git), the CI/CD system works independently of any developer's local environment and avoids the "it works on my machine" problem. It then reads the configuration files that list the dependencies, such as pom.xml or build.gradle in a Java project (package.json for Node.js, requirements.txt for Python), and installs everything the application needs. This replicates the conditions in which the software will eventually run.

External example (not from the module sources): in a Gradle project, the pipeline's build command resolves and downloads the dependencies from a repository such as Maven Central before compiling.

**Fun Fact:** None for this slide.

**Narrative Transition:** Once the environment is ready and the dependencies are installed, we move on to the automated build.

---

## Slide 13: Pipeline Stage 2: Automated Build

**Narrative Link:** With the code checked out and the libraries ready, the system now assembles the application.

**Key Concepts:** Compilation, build artefacts, and early validation of integration errors.

**Speaker Notes:** The automated build compiles the code, links dependencies and generates executable files without manual intervention. For a Java application this usually means a Gradle build that compiles the code, resolves dependencies from a repository such as Maven Central and produces a JAR; in an Android project the artefacts may include a JAR library, an AAB app bundle or an APK installable package. These build artefacts are snapshots of a build that has passed the initial checks. The same artefact can be moved between staging and production without being rebuilt, which gives consistency, reliable deployment and easy rollback. Because every commit is built, integration errors show up immediately.

External example (not from the module sources): for a web application the artefact might be a Docker image holding the compiled code, its runtime and its settings.

**Fun Fact:** None for this slide.

**Narrative Transition:** A successful build is only half the battle; next we must show that the code works, through automated testing.

---

## Slide 14: Pipeline Stage 3: Automated Testing

**Narrative Link:** This is the quality-control stage, where the built artefact is put through its paces.

**Key Concepts:** Unit tests, integration tests, static code analysis, code coverage analysis and smoke tests.

**Speaker Notes:** Automated testing is where we gain confidence. Unit tests are fast and check individual methods or classes in isolation. Integration tests check that modules and services, for example a service and its database, work together. Static analysis tools such as SonarQube examine the source for standards, vulnerabilities and quality problems without running it. Coverage tools such as JaCoCo for Java measure how much of the code the tests exercise and reveal untested areas. Smoke tests are a quick check of key features, for example that login works, without the detail of full end-to-end tests. Where tests depend on a database schema, limited database migrations may be run at the start of this stage.

External example (not from the module sources): SonarQube can flag a hard-coded password that a developer left in the source code.

**Fun Fact:** None for this slide.

**Narrative Transition:** If the automated tests pass, the code is ready for human oversight.

---

## Slide 15: Pipeline Stage 4: Approval and Merging

**Narrative Link:** After automation has done its job, human expertise checks that the change meets the project's wider goals.

**Key Concepts:** Code review, feedback loop, and merging to the main branch.

**Speaker Notes:** Automated tests cannot judge clean design or whether a feature really meets the user's needs, so a human reviews the change. A senior developer, team lead or peer examines it for correctness, standards and alignment with the project, usually through a pull request in GitHub or a merge request in GitLab. The reviewer comments or requests changes, and the developer resubmits until the change is approved. After approval the code is merged into the main branch (the trunk), which often triggers deployment to staging or production. This combines the speed of automation with human judgement and reduces the risk of bugs or regressions.

External example (not from the module sources): GitHub can be set to block a merge until a stated number of reviewers have approved the pull request.

**Fun Fact:** None for this slide.

**Narrative Transition:** Once merged, the code moves to an environment that looks like the real world: staging.

---

## Slide 16: Pipeline Stage 5: Deployment to Staging

**Narrative Link:** This is the last hurdle before production, where the application is tested in a simulated live environment.

**Key Concepts:** Mirroring production, environment setup, advanced testing (end-to-end, performance, UAT) and risk mitigation.

**Speaker Notes:** Deployment to staging is a dress rehearsal. Up to this point the pipeline has been concerned with continuous integration; now validated code is deployed automatically to an environment that mirrors production in infrastructure, configuration and dependencies. The pipeline deploys the build artefacts, runs database migrations and configures environment-specific settings. Further testing then takes place: end-to-end testing checks complete workflows, performance testing shows how the application copes with load, and user acceptance testing (UAT) lets stakeholders confirm the software meets their needs. Finding problems here makes the final release to production far less risky.

External example (not from the module sources): a team might use Apache JMeter in staging to simulate a thousand users using the site at once.

**Fun Fact:** None for this slide.

**Narrative Transition:** To run a pipeline like this we have a range of popular tools to choose from.

---

## Slide 17: Popular CI/CD Tools

**Narrative Link:** We have discussed the stages in theory; this slide introduces the software that runs them.

**Key Concepts:** Jenkins, GitHub Actions, GitLab CI/CD and CircleCI.

**Speaker Notes:** The best tool depends on the team. Jenkins is open source and highly flexible, with a huge range of plugins for custom pipelines. GitHub Actions lives inside the GitHub repository and automates workflows triggered by events such as pushes and pull requests. GitLab CI/CD is a comprehensive, integrated platform for end-to-end DevOps workflows. CircleCI is a cloud-based platform known for speed and parallel builds, and it integrates with the main version control systems. The unit notes also mention Travis CI, Azure DevOps Pipelines and AWS CodePipeline, which are not on the slide.

The original slide had a mock screen picture for each tool; these were decorative and have been dropped, and the tool names stay as text.

External example (not from the module sources): GitHub Actions workflows are defined in YAML files and can start a build each time someone pushes to a chosen branch.

**Fun Fact:** None for this slide.

**Narrative Transition:** Whichever tool you choose, the pipeline is unreliable without environmental consistency.

---

## Slide 18: Environmental Consistency in CI/CD

**Narrative Link:** This builds on the initialisation and staging stages, explaining why a uniform environment matters.

**Key Concepts:** The challenge ("works on my machine"), the solution (containers, virtual machines, cloud platforms) and the benefits.

**Speaker Notes:** Consistency is what makes a pipeline reliable. If a developer uses one version of a library and the production server uses another, things will break. CI/CD standardises the environment with containers such as Docker, virtual machines or cloud platforms that simulate production, so every build and test runs in the same conditions. The benefits are predictable behaviour in production, easier replication and debugging of issues, faster customer-support response, reduced deployment risk and consistent testing conditions.

External example (not from the module sources): a Docker Compose file lets a developer run a local database, cache and application that match production.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now that the pipeline is consistent, we must decide on a release strategy: delivery or deployment.

---

## Slide 19: Continuous Delivery vs. Continuous Deployment

**Narrative Link:** This expands on the definitions on Slide 10, focusing on the strategic choice organisations must make.

**Key Concepts:** Continuous delivery (manual approval to release) against continuous deployment (fully automated), with the advantages and challenges of full automation.

**Speaker Notes:** The difference is the "go" button. With continuous delivery the process is automated up to the release point and the code is always deployable, but a person approves the deployment to production. With continuous deployment every change that passes the pipeline goes straight to production. The advantages are an accelerated development lifecycle, faster delivery of features, fewer manual errors and a robust, well-tested codebase. The challenges are the need for comprehensive test coverage, strong monitoring, effective rollback strategies, and possible conflict with regulatory requirements. The slide lists the advantages and challenges of full automation, so they apply mainly to continuous deployment.

External example (not from the module sources): a games company might deploy bug fixes continuously but use continuous delivery for major expansions so that release can be timed with marketing.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's see how two companies handled this choice in practice.

---

## Slide 20: Case Studies: Facebook and OANDA

**Narrative Link:** This slide applies continuous deployment to two real organisations, drawn from the research of Savor and colleagues (2016).

**Key Concepts:** Facebook: many daily pushes and developer ownership. OANDA: a mission-critical financial platform. Common findings.

**Speaker Notes:** Facebook built an infrastructure that let developers push code to production many times a day, with extensive automation, real-time monitoring and developer ownership. Its challenges were scaling the process as teams and the codebase grew and keeping practice consistent. OANDA, a currency trading platform, introduced continuous deployment on a mission-critical system where accuracy and fault tolerance are essential because of regulation and the financial cost of errors. It balanced speed with rigorous quality controls and a strict staging environment. Both found that continuous deployment improved developer productivity, accelerated release cycles and enhanced quality through frequent testing and rapid feedback, despite growth in team size and code complexity. On the slide this common finding is shortened into the callout. The unit notes add that both companies needed cohesive small teams, modular design and customised internal tools.

External example (not from the module sources): canary deployments release a new feature to a small percentage of users first so that errors can be spotted before a full rollout.

**Fun Fact:** None for this slide.

**Narrative Transition:** To achieve the scale seen at Facebook and OANDA we need to automate our infrastructure as well, using infrastructure as code.

---

## Slide 21: IaC: Defining Infrastructure as Code

**Narrative Link:** This slide develops the third core practice from Slide 5 and explains why it is worth the effort.

**Key Concepts:** IaC leverages the cloud's flexibility; resources scripted in YAML or JSON; repeatability, scalability, efficiency, collaboration; tools such as Terraform and CloudFormation.

**Speaker Notes:** In the past, setting up a server meant manual work in a console or physically installing hardware. With Infrastructure as Code (IaC) we write a script that says what we need, for example servers, a database and networking, and the cloud provider builds it. The scripts are usually YAML or JSON and are version controlled like software, so we can see who changed what and when. The benefits are repeatability (identical setups across development, testing and production, avoiding configuration drift), scalability (an Auto Scaling Group can add servers when CPU use rises and remove them later), efficiency (no manual configuration, so faster setup and fewer errors) and collaboration (infrastructure changes are reviewed and tracked like code, with easy rollback). Tools such as Terraform, Ansible, AWS CloudFormation and Azure Resource Manager fit into CI/CD pipelines. On the slide the benefit descriptions are shortened to fit the cards.

Example from the unit notes: an AWS CloudFormation template can define a Scalable Java Application Environment, with a load balancer, an Auto Scaling Group whose launch configuration installs the JDK and runs the application JAR, and a managed database.

External example (not from the module sources): Terraform can describe a whole data centre in text files and deploy it to several cloud providers.

**Fun Fact:** None for this slide.

**Narrative Transition:** We have covered a lot today; let's wrap up with the key takeaways.

---

## Slide 22: Summary

**Narrative Link:** This slide ties together the sections of the unit: culture, pipeline, tools and infrastructure.

**Key Concepts:** DevOps as the bridge between development and operations; CI/CD and IaC as the technical engines; faster, higher-quality delivery.

**Speaker Notes:** DevOps is a cultural change supported by technical automation. CI/CD pipelines ensure that code is always tested and ready to deliver, and Infrastructure as Code brings the same discipline to servers as to software. Together these lead to faster delivery, improved quality, better collaboration and greater operational efficiency. Getting started begins with a mindset of shared responsibility. The three cards group the slide's summary paragraph into shared responsibility, automated pipelines (with IaC) and outcomes.

External example (not from the module sources): companies such as Netflix and Etsy are known for blameless post-mortems, which fix the system rather than blame individuals when things go wrong.

**Fun Fact:** None for this slide.

**Narrative Transition:** Thank you for your time. Are there any questions about the pipeline, the tools or the cultural shifts?

---

## Slide 23: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit cover the overview, CI/CD, continuous deployment and infrastructure as code, with a CloudFormation example.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit7_devops/. They contain the pipeline stages in full, the tool list, tips for getting started and a worked CloudFormation example. The case studies come from Savor et al. (2016), at http://dx.doi.org/10.1145/2889160.2889223; students can read the paper for the detail behind the Facebook and OANDA slide.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 7. The next unit looks at metrics for measuring software and processes.
