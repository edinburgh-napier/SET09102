# Unit 10: Ethics and Professionalism in Software Engineering

title: Unit 10: Ethics and Professionalism in Software Engineering

<!--
Source: Ethics-and-Professionalism-in-Software-Engineering.pptx (25 Gamma slides) -> 27 slides on the Module template.
Pictures kept (module owner's choice): original slide 3 (portrait of Alistair Cooke), 15 (CIA ring),
21 (five-petal graphic) and 22 (pyramid), composed with tools/compose_figure.py. All other pictures
(AI photographs, panels, banners, chevrons, icons, Gamma badge) are dropped.
Original slide 22 is split in two (pyramid, then scope and penalties) because the Image + Text layout
cannot hold the levels, the introduction and the Global Impact callout. Original slide 25 is now slide 26;
References is new. There is no code in this unit.
-->

## Slide 1: Ethics and Professionalism in Software Engineering
layout: Title

### 11 pill
UNIT 10

### 12 pill
60 MINUTES

### 1 plain
Ethical considerations guide professionals in making responsible decisions when designing, developing, and deploying software, safeguarding privacy, security, fairness, and overall well-being.

## Slide 2: What We'll Explore Today
layout: Cards 3x2

### 10 card
1. Ethical Judgement
Understanding the foundations of ethical decision-making in software development.

### 11 card
2. Bias in Systems
Recognising and mitigating algorithmic bias and discrimination.

### 12 card
3. Privacy Protection
Implementing data protection principles and legal requirements.

### 13 card
4. Security Practices
Building secure systems that protect users and data.

### 14 card
5. Ethical AI
Developing responsible artificial intelligence systems.

### 15 card
6. Professional Standards
Following codes of ethics and professional conduct.

## Slide 3: The Foundation of Professional Ethics
layout: Image + Text

### 13 pic
file: images/U10_s03.jpg
alt: Black and white portrait photograph of Alistair Cooke, an elderly man in a dark suit and striped tie, speaking and gesturing with one hand. He is the source of the quotation beside it.

### 14 caption
Photograph: source to be confirmed

### 1 text
**"A professional is someone who can do his best work when he doesn't feel like it."** Alistair Cooke

Professionalism extends beyond technical competence to a commitment to ethical principles, even when facing difficult choices or competing pressures.

## Slide 4: Core Ethical Principles
layout: Cards 3

### 10 card
Transparency
Engineers should ensure software is clear and straightforward for users to understand, avoiding dark patterns that manipulate users into unwanted actions.

### 11 card
Accountability
Engineers must take responsibility for their work, understand the consequences of malfunction or misuse, and address issues quickly.

### 12 card
Inclusivity
Technology should be usable by people of all abilities and backgrounds, accommodating diverse needs and avoiding exclusionary practices.

## Slide 5: Understanding Algorithmic Bias
layout: Dark Card + Text

### 10 dark
Algorithmic Bias
The systematic favouring or disadvantaging of certain groups, perspectives, or outcomes. It can appear in algorithms, data handling, user interfaces and automated decisions, affecting fairness, reliability and inclusivity.

### 1 text
- **Explicit bias**: certain groups are systematically disadvantaged through consciously applied rules or criteria in the system design.
- **Implicit bias**: emerges unintentionally as algorithms reflect patterns in historical data that may contain existing societal biases.

## Slide 6: Case Study: AI-Enhanced Recruitment
layout: Cards 4

### 10 card
1. Historical Data
Training data reflected past hiring patterns with predominantly male applicants.

### 11 card
2. Pattern Learning
The algorithm learned to favour male candidates and penalise female-associated keywords.

### 12 card
3. Biased Outcomes
Female candidates were unfairly rated lower than equally qualified male counterparts.

### 13 card
4. System Discontinued
Despite adjustment attempts, bias proved difficult to remove entirely.

### 30 callout
A prominent technology company built an algorithm to screen job applicants, trained on historical hiring data that mostly featured men.

## Slide 7: The Widespread Nature of Recruitment Bias
layout: Text

### 1 text
The recruitment algorithm case is not isolated. Multiple academic studies have documented similar patterns of bias in AI-enhanced hiring systems:
- **Houser (2019)**: Can AI Solve the Diversity Problem in the Tech Industry? Mitigating Bias in Employment Decision-Making
- **Köchling & Wehner (2020)**: Discriminated by an Algorithm: A Systematic Review of Discrimination and Fairness in HR Recruitment
- **Pena (2020)**: Bias in Multimodal AI: Testbed for Fair Automatic Recruitment
- **Njoto et al. (2022)**: Gender Bias in AI Recruitment Systems: A Sociological and Data Science-Based Case Study

## Slide 8: Case Study: UK A-Level Grading Algorithm
layout: Cards 4

### 10 card
1. Algorithm Design
Combined teacher predictions with historical school performance data.

### 11 card
2. Systematic Bias
Heavily weighted school history, reducing grades for students at underperforming schools.

### 12 card
3. Unfair Impact
High-achieving students from disadvantaged backgrounds were downgraded despite strong predictions.

### 13 card
4. Public Outcry
Widespread criticism led to a government reversal, allowing teacher predictions instead.

### 30 callout
In 2020, when exams were cancelled during the COVID-19 pandemic, the UK government used an algorithm to assign A-level grades.

## Slide 9: Strategies for Bias Mitigation
layout: Cards 2x2

### 10 card
Data Management
Review datasets for balance and diversity, apply data balancing techniques, and use data augmentation to fill representational gaps whilst carefully managing potentially biased attributes.

### 11 card
Fairness Testing
Regular evaluation using metrics like demographic parity, equalised odds, and disparate impact. Tools such as IBM's AI Fairness 360 and Microsoft's Fairlearn help apply these metrics.

### 12 card
Fairness Constraints
Introduce fairness constraints directly into model training, optimising for both accuracy and fairness through regularisation techniques and pre-processing algorithms.

### 13 card
Human Oversight
Integrate Human-in-the-Loop systems for nuanced bias evaluation, particularly for decisions impacting individuals in hiring, lending, or medical predictions.

## Slide 10: Additional Mitigation Approaches
layout: Cards 3

### 10 card
Scenario Analysis
Simulate how algorithms perform under different conditions and across varied demographic scenarios to reveal hidden biases and the contexts where models may exhibit bias.

### 11 card
Continuous Monitoring
An ongoing process with automated alerting for fairness metrics. New biases can emerge with shifts in user behaviour, data environment changes, or algorithm updates.

### 12 card
Ethical Review
Involving interdisciplinary perspectives such as ethics experts, sociologists, or legal advisors promotes comprehensive understanding of bias implications and fosters a culture of accountability.

## Slide 11: Privacy and Data Protection
layout: Dark Card + Text

### 10 dark
Data Protection Act 2018
Privacy is a key area of ethical concern in software design. In the UK, the Data Protection Act 2018 (DPA) governs the protection of personal data as the UK's implementation of GDPR, with a legal framework for data privacy and for enforcing individuals' rights over their personal information.

### 1 text
- **Legal framework**: the DPA 2018 establishes rules for data controllers and processors, holding both accountable for ensuring data protection compliance.
- **Enforcement**: the Information Commissioner's Office (ICO) can issue significant fines for serious breaches of data protection principles.
- **Protection**: reinforces the UK's commitment to data privacy in an increasingly digital world.

## Slide 12: Six Data Protection Principles
layout: Cards 3x2

### 10 card
1. Lawfulness, Fairness, and Transparency
Personal data must be used in a way that is lawful, fair, and transparent to individuals.

### 11 card
2. Purpose Limitation
The purpose for which personal data is collected must be specified, explicit, and legitimate.

### 12 card
3. Data Minimisation
Personal data must be adequate, relevant, and not excessive in relation to the purpose.

### 13 card
4. Accuracy
Personal data must be accurate and, where necessary, kept up to date.

### 14 card
5. Storage Limitation
Personal data must be kept for no longer than necessary for the purpose.

### 15 card
6. Integrity and Confidentiality
Personal data must be handled securely, including protection against unlawful processing, access, loss, or damage.

## Slide 13: Essential DPA Functionalities
layout: Cards 2x2

### 10 card
Right to Be Forgotten
Users can request deletion of their personal data. Engineers may implement this by marking data for deletion or anonymising it, though foreign key dependencies may complicate the process.

### 11 card
Data Portability
Users have the right to export personal data in machine-readable formats (JSON, XML, CSV). Background jobs can prepare exports and notify users when ready.

### 12 card
Restricting Processing
Users can request to restrict processing without deletion. Engineers use database flags to mark profiles as restricted, excluding them from marketing or analysis activities.

### 13 card
Consent Management
Clear, specific user consent is required for each type of data processing. Checkboxes must not be pre-checked, and users must easily manage their consents.

## Slide 14: Beyond Legal Requirements
layout: Cards 3

### 10 card
User-Centric Design
Create features that respect users' personal boundaries and preferences, offering intuitive privacy settings and flexibility around data sharing.

### 11 card
Ethical Minimisation
Evaluate whether each data point collected is necessary or adds meaningful value, adopting a "less is more" approach to data.

### 12 card
Privacy-First Defaults
Build applications with privacy-respecting defaults rather than requiring users to opt out of data sharing or adjust complex settings.

### 30 callout
Ethical responsibilities extend beyond legal compliance: they enhance user trust, protect personal autonomy, and promote transparent interactions.

## Slide 15: The CIA Triad of Security
layout: Image + Text

### 13 pic
file: images/U10_s15.png
alt: A ring divided into three equal segments with gaps between them, each carrying a small icon. The left segment shows a pair of overlapping circles for confidentiality, the upper right segment shows a tick for integrity, and the lower right segment shows a clock for availability. The three properties are described in the text beside the ring.

### 14 caption
Figure: the three properties of the CIA triad

### 1 text
The CIA triad is a commonly used framework for describing system and data security:
- **Confidentiality**: access to data and systems is restricted to authorised users only.
- **Integrity**: data content is correct and protected from improper modification, accidental or malicious.
- **Availability**: genuine users can access systems and data whenever they need to.

## Slide 16: Security Threat Sources
layout: Table

### 15 tbl
widths: 2.6, 5.2, 4.0
| Source | Deliberate | Accidental |
| --- | --- | --- |
| Human | Abuse of privilege, Spoofing | Operational error |
| Software | SQL injection, Ransomware, Denial of Service, Worms/viruses | Incompatibility |
| Hardware | Physical sabotage | Power failure, Disk failure |
| Environment | Terrorist attack | Natural disaster |

### 30 callout
Threats come in many forms, both deliberate and accidental. Understanding these sources helps engineers build more resilient systems.

## Slide 17: Seven Pernicious Kingdoms
layout: Table

### 15 tbl
widths: 3.0, 8.8
| Kingdom | What goes wrong |
| --- | --- |
| Input Validation | User data causes errors: SQL injection, buffer overflows |
| API Abuse | APIs fail to behave as promised or can be exploited by callers |
| Security Features | Errors in authentication, access control and encryption |
| Time and State | Failures to appreciate complexity in event-driven or asynchronous systems |
| Errors | Information leakage through error messages revealing system details |
| Code Quality | Poor code quality leads to unpredictable, exploitable behaviour |
| Encapsulation | Inadequate safeguards between system elements |

### 30 callout
In 2005, Tsipenyuk, Chess, and McGraw grouped software security errors into seven categories, as people struggle to hold more than seven in mind.

## Slide 18: Top 25 Software Vulnerabilities (2025)
layout: Text + Callout

### 1 text
The Common Weakness Enumeration (CWE), maintained by MITRE, publishes an annual list of the most critical software vulnerabilities. The top 10 from 2025:
1. Cross-site Scripting
2. SQL injection
3. Cross-site request forgery
4. Missing authorisation
5. Out-of-bounds write
6. Path Traversal
7. Use after free
8. Out-of-bounds read
9. OS command injection
10. Code injection

### 30 callout
The full list has 25 entries, including NULL Pointer Dereference, Improper Authentication and Race Conditions. OWASP also publishes a Top Ten aimed at web-based systems.

## Slide 19: The STRIDE Framework
layout: Card + Cards 3x2

### 10 card
STRIDE
A structured approach to evaluating potential security threats: a checklist for analysts to work through systematically.

### 20 label
Six categories of threat

### 11 card
Spoofing Identity
Data appears to come from a legitimate source but comes from a malicious actor.

### 12 card
Tampering
Injection of malicious code that compromises normal operation.

### 13 card
Repudiation
Failure to securely attribute an action to a user or device.

### 14 card
Information Disclosure
Unauthorised leakage of identities, device information or sensor data.

### 15 card
Denial of Service
Overloading the system so it becomes unavailable to legitimate users.

### 16 card
Escalation of Privilege
Unauthorised access to administrative functions of a system.

## Slide 20: DevSecOps: Shifting Security Left
layout: Text

### 1 text
Modern security practices integrate security throughout the development process rather than treating it as a final testing phase. This approach, called DevSecOps, emphasises early detection and prevention of security flaws.
- **1. Plan**: security considerations integrated from project inception
- **2. Code**: secure coding practices and design patterns applied
- **3. Build**: automated security checks during compilation
- **4. Test**: comprehensive security testing before deployment
- **5. Deploy**: secure deployment practices and monitoring
- **6. Monitor**: continuous security monitoring and response

## Slide 21: Ethical Use of AI in Software Systems
layout: Image + Text

### 13 pic
file: images/U10_s21.png
alt: Five rounded petals arranged in a ring around a common centre, each carrying a small icon: an eye for transparency, a person with a tick for accountability, a padlock for privacy, a shield for safety and a set of scales for fairness. The five principles are described in the text beside the graphic.

### 14 caption
Figure: five principles of ethical AI

### 1 text
AI can transform industries and decision-making, but raises ethical challenges:
- **Fairness**: avoiding bias and discrimination in AI decisions
- **Transparency**: making AI decisions understandable to users
- **Accountability**: ensuring human responsibility for AI outcomes
- **Safety**: protecting users from AI-related harms
- **Privacy**: safeguarding users' personal data

## Slide 22: The EU AI Act: Comprehensive Regulation
layout: Image + Text

### 13 pic
file: images/U10_s22.png
alt: A pyramid divided into four horizontal levels, narrowest at the top. From top to bottom the levels are numbered 1 to 4 and stand for unacceptable risk, high risk, limited risk and minimal risk. The level names and rules are listed in the text beside the pyramid.

### 14 caption
Figure: the four risk levels, most restricted at the top

### 1 text
1. **Unacceptable Risk**: prohibited, such as mass surveillance or social scoring
2. **High Risk**: strict requirements for healthcare, law enforcement and employment systems
3. **Limited Risk**: transparency obligations for chatbots and AI-generated content
4. **Minimal Risk**: minimal societal impact, voluntary codes of conduct

## Slide 23: The EU AI Act: Scope and Penalties
layout: Cards 2

### 10 card
Comprehensive Framework
The EU's Artificial Intelligence Act is currently the most comprehensive legal framework for AI, introducing a risk-based classification system and strict oversight for high-risk applications.

### 11 card
Global Impact
The AI Act applies to all entities deploying AI within the EU, regardless of where the company is based, potentially setting a global standard.

### 30 callout
Penalties for non-compliance can reach €30 million or 6% of global annual turnover.

## Slide 24: Professional Codes of Ethics
layout: Cards 3

### 10 card
ACM Code
Four main sections covering general ethical principles, professional responsibilities, leadership principles, and compliance requirements.

### 11 card
IEEE Code
Widely used code emphasising public safety, honesty, and professional development.

### 12 card
BCS Code
UK-focused code based on four principles: public interest, professional competence, duty to relevant authority, and duty to the profession.

### 30 callout
Professional bodies such as the ACM, IEEE and BCS maintain codes of ethics. Membership is voluntary, but adherence shows commitment to ethical responsibility.

## Slide 25: Benefits of Professional Membership
layout: Cards 2

### 10 card
For Individuals
- Demonstrates commitment to ethical principles
- Guides decision-making in complex situations
- Builds trust with colleagues and clients
- Enhances career prospects and reputation
- Provides professional development opportunities

### 11 card
For Organisations
- Enhances reputation and credibility
- Supports culture of ethical awareness
- Reduces risk of ethical lapses
- Prepares for future regulatory requirements
- Demonstrates proactive approach to ethics

### 30 callout
Codes of ethics are voluntary but carry significant professional weight: they protect engineers from lapses and build a reputation for integrity.

## Slide 26: Key Takeaways and Further Learning
layout: Cards 3x2

### 10 card
Ethics Matter
Ethical considerations must guide every stage of software development, from design through deployment and maintenance.

### 11 card
Bias is Real
Algorithmic bias can have serious consequences. Engineers must actively identify and mitigate bias in systems.

### 12 card
Privacy is Essential
Legal compliance is the minimum. Engineers should go beyond requirements to respect user privacy and autonomy.

### 13 card
Security is Continuous
Security must be integrated throughout development, not treated as a final testing phase.

### 14 card
AI Needs Oversight
Ethical AI development requires transparency, accountability, and adherence to emerging regulatory frameworks.

### 15 card
Professionalism Counts
Following professional codes of ethics builds trust and demonstrates commitment to responsible technology development.

## Slide 27: References
layout: References

### 15 tbl
widths: 3.2, 8.6
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit10_ethics/ |
| CWE Top 25 Most Dangerous Software Weaknesses, 2025 | https://cwe.mitre.org/top25/archive/2025/2025_cwe_top25.html |
| OWASP Top Ten | https://owasp.org/www-project-top-ten/ |
| ACM Code of Ethics | https://www.acm.org/code-of-ethics |
| BCS Code of Conduct | https://www.bcs.org/membership-and-registrations/become-a-member/bcs-code-of-conduct/ |
| Fairlearn | https://fairlearn.org/ |
| AI Fairness 360 | https://aif360.res.ibm.com/ |
