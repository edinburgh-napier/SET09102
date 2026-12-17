# Unit 7: DevOps

title: Unit 7: DevOps

<!--
Source: slides/DevOps.pptx (22 Gamma slides) -> 23 slides on the Module template (adds a References slide).
Pictures: all decorative pictures dropped. Kept: the lifecycle ring (original slide 3), composed into
source/images/U7_s03.png. The pipeline icons on original slide 11 sat on native chevrons with the labels as
separate text, so the pipeline is rebuilt natively as six cards (Card + Cards 3x2).
There is no code in this unit. Dependency files and the build use Java and Gradle wording
(see notes/unit7_devops/cicd.md).
-->

## Slide 1: DevOps: Bridging Development and Operations
layout: Title

### 11 pill
UNIT 7

### 12 pill
60 MINUTES

### 1 plain
A transformative approach merging development and operations to create unified, efficient, and collaborative software delivery environments.

## Slide 2: The DevOps Revolution
layout: Dark Card + Text

### 10 dark
Rebecca Parsons
"Deployment celebrations should be about the value of the new features, not joyful relief that nothing went horribly wrong."

### 1 text
- DevOps breaks down traditional silos between development and operations teams, fostering a culture of shared responsibility and continuous improvement.
- Through automation, collaboration, and streamlined processes, DevOps enables organisations to deliver software rapidly and reliably.
- Key principles include continuous integration, continuous delivery, automated testing, and comprehensive monitoring, all designed to accelerate time-to-market while enhancing product stability and responsiveness to user needs.

## Slide 3: The DevOps Lifecycle
layout: Image + Text

### 13 pic
file: images/U7_s03.png
alt: A ring of seven arrow-shaped segments, each with an icon, shown clockwise from the top: Plan (light bulb), Create (code symbol), Verify (person with a tick), Package (box), Release (rocket), Configure (cog) and Monitor (computer screen). The ring shows development and operations activities as one continuous cycle.

### 14 caption
Figure 1: The DevOps lifecycle as a continuous cycle. Source to be confirmed.

### 1 text
Development and operations form one continuous cycle.
- **Plan**: Define requirements and strategy
- **Create**: Develop and write code
- **Verify**: Test and validate quality
- **Package**: Build deployment artefacts
- **Release**: Deploy to environments
- **Configure**: Manage infrastructure
- **Monitor**: Track performance and health

## Slide 4: Breaking Down the Silos
layout: Cards 2

### 10 card
Traditional Approach
Development and operations teams worked separately, leading to bottlenecks and miscommunication during deployment. Developers focused on features while operations managed infrastructure, creating friction at handoff points.

### 11 card
DevOps Solution
DevOps promotes shared responsibility and continuous collaboration, uniting teams around common goals. Automation and integrated workflows eliminate barriers, enabling seamless transitions from code to production.

## Slide 5: Core DevOps Practices
layout: Cards 3

### 10 card
Continuous Integration
Automate testing and deployment of code, catching errors early and enabling frequent releases with confidence.

### 11 card
Infrastructure as Code
Manage and provision infrastructure through code, making environments reproducible, scalable, and version-controlled.

### 12 card
Continuous Monitoring
Provide real-time insights into performance and stability, enabling proactive issue detection and resolution.

## Slide 6: DevOps Goals and Benefits
layout: Cards 2

### 10 card
Primary Goals
- Enhance collaboration between development and operations
- Improve efficiency through automation
- Create fast, iterative feedback loops
- Enable rapid response to user needs
- Foster a culture of continuous improvement

### 11 card
Key Benefits
- Faster time-to-market for features
- Higher software quality and stability
- Reduced deployment risks
- Improved team productivity
- Better customer satisfaction

## Slide 7: The Evolution of DevOps: 2000-2020
layout: Cards 4

### 10 card
Early 2000s
Agile methodologies emerge, highlighting inefficiencies in the traditional separation of development and operations.

### 11 card
2008
Patrick Debois popularises "DevOps" at the first DevOpsDays event in Belgium, bringing teams together.

### 12 card
2013
Docker revolutionises containerisation, enabling consistent application packaging across environments.

### 13 card
Late 2010s
Kubernetes and orchestration tools mature, simplifying deployment and infrastructure management at scale.

### 30 callout
The journey from isolated teams to integrated DevOps practices introduced automation tools and CI/CD pipelines that enabled frequent, reliable deployments.

## Slide 8: Modern DevOps: 2020-Present
layout: Cards 2x2

### 10 card
Cloud-Native Technologies
Kubernetes and containers enable scalable, microservices-based architectures with dynamic infrastructure management and rapid deployment.

### 11 card
DevSecOps Integration
Security is embedded throughout the pipeline, with automated testing, vulnerability scanning and compliance checks in CI/CD workflows.

### 12 card
AI-Driven Operations
Machine learning enables predictive analytics, anomaly detection and automated remediation for proactive issue resolution.

### 13 card
Remote Collaboration
Distributed teams use integrated platforms for version control, CI/CD and real-time collaboration across global locations.

## Slide 9: Observability: The Modern Pillar
layout: Cards 4

### 10 card
Prometheus & Grafana
Open-source monitoring and visualisation for metrics, time-series data and customisable dashboards.

### 11 card
Elastic Stack (ELK)
Centralised logging with Elasticsearch, Logstash and Kibana for log aggregation and analysis.

### 12 card
DataDog & New Relic
Comprehensive platforms for APM, infrastructure monitoring and real user monitoring.

### 13 card
Splunk & Honeycomb
Advanced tools for log management, distributed tracing and deep analysis of system behaviour.

### 30 callout
Observability gives insight into system health, performance and dependencies across microservices and environments, so teams can understand behaviour and keep improving applications.

## Slide 10: Understanding CI/CD
layout: Cards 2

### 10 card
Continuous Integration (CI)
Regularly integrating code changes into a shared repository, automatically building and testing each integration to catch errors early in the development process.

### 11 card
Continuous Delivery/Deployment (CD)
Continuous Delivery prepares code for deployment, keeping it always deployable. Continuous Deployment goes further, automatically deploying every validated change to production.

## Slide 11: The CI/CD Pipeline Stages
layout: Card + Cards 3x2

### 10 card
A Pipeline Is a Sequence of Stages
Each stage provides immediate feedback, allowing developers to catch issues early and maintain high code quality throughout the development lifecycle.

### 20 label
The six stages, in order

### 11 card
1. Source Checkout
Pull latest code from repository

### 12 card
2. Dependencies
Install required libraries

### 13 card
3. Build
Compile and create artefacts

### 14 card
4. Test
Run automated tests

### 15 card
5. Review
Human approval

### 16 card
6. Deploy
Release to staging

## Slide 12: Pipeline Stage 1: Initialisation
layout: Cards 2

### 10 card
Source Code Checkout
The CI/CD system pulls the latest code from version control (Git), ensuring a clean, consistent starting point for every pipeline run. This isolates the build from local developer environments.

### 11 card
Dependency Installation
Downloads and configures the external libraries and frameworks named in configuration files (pom.xml or build.gradle), replicating production conditions.

### 30 callout
These initial steps establish environmental consistency, preventing "works on my machine" issues and ensuring reliable, reproducible builds.

## Slide 13: Pipeline Stage 2: Automated Build
layout: Cards 2

### 10 card
The Automated Build
The build compiles code, links dependencies, and generates executable files without manual intervention. For a Java application, this means a Gradle build, dependency resolution and a JAR (or Android APK) artefact.

### 11 card
Build Artefacts
Artefacts are compiled versions ready for deployment: binaries, libraries, executables, or packages. These snapshots give consistent versions tested across environments, enabling reliable deployment and easy rollback.

### 30 callout
Automation catches integration errors immediately, providing rapid feedback and maintaining code integrity throughout development.

## Slide 14: Pipeline Stage 3: Automated Testing
layout: Text

### 1 text
- **Unit Tests**: validate individual functions and methods in isolation, ensuring each component behaves correctly.
- **Integration Tests**: test interactions between modules and services, verifying components work together properly.
- **Static Code Analysis**: analyse source code for standards adherence, security vulnerabilities, and quality issues using tools like SonarQube.
- **Code Coverage Analysis**: measure the percentage of code exercised by tests (for Java, with a tool such as JaCoCo), identifying untested areas.
- **Smoke Tests**: validate that key functionality works, giving a quick overview of core features without detailed testing.

## Slide 15: Pipeline Stage 4: Approval and Merging
layout: Cards 3

### 10 card
Code Review
A senior developer or team lead examines changes for correctness, standards adherence, and project alignment using pull or merge requests.

### 11 card
Feedback Loop
The reviewer provides comments, suggestions, or requests changes. The developer addresses the feedback and resubmits until approved.

### 12 card
Merge to Main
After approval, code merges into the main branch, often triggering deployment to staging or production environments.

### 30 callout
Human oversight combines automated testing with expert judgement, maintaining code quality and reducing the risk of bugs or regressions.

## Slide 16: Pipeline Stage 5: Deployment to Staging
layout: Dark Card + Text

### 10 dark
Staging Environment
Validated code deploys automatically to a staging environment that closely mirrors production infrastructure, configurations, and dependencies. This enables comprehensive testing in realistic conditions before going live.

### 1 text
- **Environment Setup**: deploy build artefacts, run database migrations, configure settings, and update dependencies to match production.
- **Advanced Testing**: perform end-to-end testing, performance testing, and user acceptance testing (UAT) to validate complete workflows.
- **Risk Mitigation**: catch deployment issues and unexpected interactions before production, ensuring smooth, reliable releases.

## Slide 17: Popular CI/CD Tools
layout: Cards 4

### 10 card
Jenkins
Open-source and highly flexible, with extensive plugins for customised pipelines that handle build, test, and deployment.

### 11 card
GitHub Actions
Integrated with GitHub repositories, automating workflows based on code events like pushes and pull requests.

### 12 card
GitLab CI/CD
A comprehensive platform supporting end-to-end DevOps workflows within a single integrated environment.

### 13 card
CircleCI
A cloud-based platform known for speed and optimised parallel builds, integrating with major version control systems.

## Slide 18: Environmental Consistency in CI/CD
layout: Cards 3

### 10 card
The Challenge
Code behaving differently across developer machines, testing environments, and production creates the infamous "works on my machine" problem.

### 11 card
The Solution
CI/CD standardises environments using containers (Docker), virtual machines, or cloud platforms that simulate production, eliminating configuration variability.

### 12 card
Benefits
- Predictable behaviour in production
- Easier issue replication and debugging
- Faster customer support response
- Reduced deployment risks
- Consistent testing conditions

## Slide 19: Continuous Delivery vs. Continuous Deployment
layout: Cards 2x2

### 10 card
Continuous Delivery
Automates the process up to the release point, ensuring code is always deployable. Deployment to production requires manual approval, providing final human oversight.

### 11 card
Continuous Deployment
Fully automates releases: every code change passing the CI/CD pipeline deploys directly to production without manual intervention, maximising speed and responsiveness.

### 12 card
Challenges
- Requires comprehensive test coverage
- Demands strong monitoring systems
- Needs effective rollback strategies
- May conflict with regulatory requirements

### 13 card
Advantages
- Accelerated development lifecycle
- Faster feature delivery to users
- Reduced manual errors
- Robust, well-tested codebase

## Slide 20: Case Studies: Facebook and OANDA
layout: Cards 2

### 10 card
Facebook's Implementation
Established infrastructure allowing developers to push code multiple times daily. Focused on automation, real-time monitoring, and empowering developers with ownership. Challenges included scaling processes across growing teams and maintaining consistency.

### 11 card
OANDA's Approach
Implemented continuous deployment for a mission-critical financial trading platform, balancing speed with rigorous quality controls. Required absolute accuracy and high fault tolerance because of regulatory demands and the financial impact of errors.

### 30 callout
Both found continuous deployment improved productivity, release speed and quality, despite growing teams and code complexity.

## Slide 21: IaC: Defining Infrastructure as Code
layout: Card + Cards 3x2

### 10 card
Infrastructure as Code (IaC)
IaC leverages cloud computing's flexibility by defining, managing, and deploying infrastructure using code, enabling automation and consistency.

### 20 label
Why teams use it

### 11 card
Scripted Resources
Servers, databases, and networks are scripted in YAML or JSON.

### 12 card
Repeatability
Version-controlled setups are identical across all environments.

### 13 card
Scalability
Provision resources automatically as demand rises and falls.

### 14 card
Efficiency
No manual configuration: faster setup and fewer human errors.

### 15 card
Collaboration
Infrastructure changes are reviewed and tracked like code.

### 16 card
Tools
Terraform, Ansible, CloudFormation and Azure Resource Manager.

## Slide 22: Summary
layout: Summary

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 card
Shared Responsibility
DevOps bridges development and operations, fostering collaboration and shared responsibility throughout the software lifecycle.

### 11 card
Automated Pipelines
CI, continuous delivery and continuous deployment automate building, testing and deployment through multiple stages. IaC manages infrastructure through version-controlled code.

### 12 card
Faster, Better Delivery
These practices lead to faster delivery, improved quality, better collaboration, and increased operational efficiency.

## Slide 23: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit7_devops/ |
| Continuous deployment case studies | http://dx.doi.org/10.1145/2889160.2889223 |
