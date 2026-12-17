---
title: "Unit 10 Speaker Notes - Ethics and Professionalism"
---

<!-- Build to Word with:
     pandoc source/U10_Ethics-and-Professionalism.notes.md -o "U10 Speaker Notes - Ethics and Professionalism.docx" -->

## Slide 1: Ethics and Professionalism in Software Engineering

**Narrative Link:** This is the opening slide of the final unit, so there is no earlier lecture to link back to. Open by saying what the unit covers and why it matters for the whole module.

**Key Concepts:** Ethical guidance in professional decision-making; safeguarding privacy, security and fairness; the impact of software on daily life and well-being.

**Speaker Notes:** Welcome to this session on Ethics and Professionalism in Software Engineering. As software increasingly shapes almost every aspect of our daily lives, the responsibility on us as engineers has never been greater. Ethical considerations are not just "nice to have"; they are essential guides for making responsible and conscientious decisions during the design, development and deployment of systems. Our work must go beyond functional requirements to actively safeguard privacy, security and overall well-being. In healthcare, for example, ethical software design can mean the difference between life-saving treatment and fatal errors, which is why rigorous standards matter.

**Fun Fact:** None for this slide.

**Narrative Transition:** To give a clear roadmap for the session, let's look at the six areas we will explore today.

---

## Slide 2: What We'll Explore Today

**Narrative Link:** The title slide introduced the unit; this slide gives the agenda for the topics it promised.

**Key Concepts:** Ethical judgement, bias in systems, privacy protection, security practices, ethical AI and professional standards.

**Speaker Notes:** Our session is divided into six key areas. We start with Ethical Judgement, the foundation of how we make decisions. Next we look at Bias in Systems and how to recognise and mitigate discrimination. We then cover the "harder" requirements of Privacy and Security, focusing on legal mandates like the DPA 2018 and technical frameworks like STRIDE. Our final sections address the emerging challenges of Ethical AI and the importance of professional standards and codes of conduct. A good overview of these themes is the ACM Code of Ethics (https://www.acm.org/code-of-ethics).

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's begin by looking at what it truly means to be a "professional" in this field.

---

## Slide 3: The Foundation of Professional Ethics

**Narrative Link:** This slide defines the professional identity that the agenda promised, before we look at specific principles.

**Key Concepts:** Alistair Cooke's definition of a professional; commitment beyond technical competence; ethics as a guide through difficult choices and competing pressures.

**Speaker Notes:** Alistair Cooke said, "A professional is someone who can do his best work when he doesn't feel like it." In software engineering, this means professionalism extends far beyond technical skill. It requires a deep commitment to ethical principles, even when facing tight deadlines, budget constraints or pressure from management. True professional excellence is the dedication to doing what is right regardless of the circumstances. A professional developer, for example, would refuse to take shortcuts on security testing even under extreme pressure. The BCS Code of Conduct is a good starting point for reading more (https://www.bcs.org/membership-and-registrations/become-a-member/bcs-code-of-conduct/). The photograph is a portrait of Alistair Cooke; its source is still to be confirmed.

**Fun Fact:** None for this slide.

**Narrative Transition:** To make these abstract ideas concrete, let's look at the core principles that should guide every project.

---

## Slide 4: Core Ethical Principles

**Narrative Link:** This builds on the idea of professionalism by naming three practical principles.

**Key Concepts:** Transparency: clear, honest software design. Accountability: responsibility for malfunctions and misuse. Inclusivity: usable by people of all backgrounds and abilities.

**Speaker Notes:** There are three core principles we must uphold: Transparency, Accountability and Inclusivity. Transparency means avoiding "dark patterns": deceptive interface practices designed to trick users into actions they did not intend. A clear, one-click cancellation process for a subscription is an example of transparency. Accountability requires us to take ownership of our work and to identify and fix problems before they cause harm. Inclusivity ensures that technology is usable by everyone, regardless of physical ability or background. For more on deceptive design, see https://www.deceptive.design/.

**Fun Fact:** None for this slide.

**Narrative Transition:** One of the greatest challenges to these principles is the presence of bias in the systems we build.

---

## Slide 5: Understanding Algorithmic Bias

**Narrative Link:** Bias is a direct violation of the inclusivity and transparency principles on the previous slide.

**Key Concepts:** Explicit bias: consciously applied rules that disadvantage groups. Implicit bias: unintentional bias reflected from historical data. Systematic favouring or disadvantaging of groups.

**Speaker Notes:** Bias in software refers to the systematic favouring or disadvantaging of certain groups. It can be explicit, where rules are consciously designed to exclude, or implicit, where the system unintentionally learns societal prejudice from historical data. Software is often seen as objective, but it is built on human-defined data and assumptions, which can introduce deep flaws. For instance, a facial recognition system may have a higher error rate for people with darker skin tones because its training data lacked diversity. More on the mechanics of algorithmic bias: https://www.brookings.edu/research/algorithmic-bias-detection-and-mitigation/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To see how this looks in the real world, let's examine a well-known case study.

---

## Slide 6: Case Study: AI-Enhanced Recruitment

**Narrative Link:** This is a practical example of the implicit bias described on Slide 5.

**Key Concepts:** Historical data as a source of bias; pattern learning that reinforces existing imbalances; the difficulty of removing bias once it is embedded.

**Speaker Notes:** A major technology company developed an AI to screen CVs, aiming for efficiency. Because the system was trained on ten years of historical hiring data, from a period when the technology industry was predominantly male, it learned to favour male candidates. It even began penalising keywords associated with women, such as "women's colleges". Even with an "objective" AI, if the training data is skewed, the output will be discriminatory. The company ultimately discontinued the system because the bias was too deeply embedded to fix. The slide's introduction (a prominent technology company, screening applicants automatically, trained on historical data) is shortened on the callout; give the full wording aloud. A full analysis is at https://www.reuters.com/article/us-amazon-com-jobs-automation-insight-idUSKCN1MK08G.

**Fun Fact:** None for this slide.

**Narrative Transition:** This was not an isolated incident; research shows it is a widespread industry problem.

---

## Slide 7: The Widespread Nature of Recruitment Bias

**Narrative Link:** This builds on the recruitment case study to show that the problem is systemic.

**Key Concepts:** Academic evidence of bias (Houser, Köchling and Wehner, Pena, Njoto et al.); the diversity problem in technology; the need for sociological and data-science-based studies.

**Speaker Notes:** The recruitment case is just one of many. Numerous studies, including those by Houser (2019) and Njoto et al. (2022), have documented that AI-enhanced hiring systems frequently replicate gender and racial biases. Without careful scrutiny, these systems can undermine diversity efforts rather than help them. This highlights the ethical responsibility of companies to evaluate the impact of their algorithms on people's livelihoods. A good place to browse the research is the IEEE Xplore digital library (https://ieeexplore.ieee.org/).

**Fun Fact:** None for this slide.

**Narrative Transition:** Bias is not only an "AI problem"; it can also affect traditional algorithmic systems.

---

## Slide 8: Case Study: UK A-Level Grading Algorithm

**Narrative Link:** This moves from AI-based bias to a deterministic algorithm, showing that bias affects all kinds of software.

**Key Concepts:** Historical school performance used as a proxy; students from lower-performing schools disadvantaged; public outcry and human override.

**Speaker Notes:** In 2020, because of COVID-19, the UK used an algorithm to assign A-level grades after exams were cancelled. It combined teacher predictions with historical school performance, and used that history as a proxy for individual ability. This led to systematic bias: students at lower-performing schools were downgraded regardless of individual brilliance, while students at high-performing schools were protected. The public outcry forced the government to reverse the decision and accept teacher predictions. The lesson is that rigidly applying historical data without allowing for individual circumstances is a serious ethical failure. The slide shows the story as four numbered stages; the callout gives the context. A post-mortem is at https://www.theguardian.com/education/2020/aug/13/england-a-level-grading-system-is-unfair-and-unreliable-says-top-expert.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now that we have seen the damage bias can cause, how do we fix it?

---

## Slide 9: Strategies for Bias Mitigation

**Narrative Link:** This offers technical solutions to the problems shown in the two case studies.

**Key Concepts:** Data management; fairness testing with metrics such as demographic parity and equalised odds; fairness constraints in training; human oversight.

**Speaker Notes:** Mitigation is a multi-step process. First, manage the data through balancing and augmentation so that all groups are represented. Second, use fairness metrics such as demographic parity, equalised odds and disparate impact to detect bias early; IBM's AI Fairness 360 and Microsoft's Fairlearn help apply them. Third, introduce fairness constraints into model training so the model optimises for fairness as well as accuracy. Finally, for decisions that affect lives, such as hiring, lending or medical predictions, use Human-in-the-Loop systems to spot nuances the data might miss. Explore the toolkits at https://aif360.res.ibm.com/ and https://fairlearn.org/.

**Fun Fact:** None for this slide.

**Narrative Transition:** There are further proactive approaches beyond these core technical strategies.

---

## Slide 10: Additional Mitigation Approaches

**Narrative Link:** This completes the toolkit for bias mitigation with ongoing monitoring and interdisciplinary collaboration.

**Key Concepts:** Scenario analysis; continuous monitoring; ethical review involving ethicists, sociologists and legal advisors.

**Speaker Notes:** Bias mitigation is not a one-time task. Scenario analysis shows how a model reacts across varied demographic conditions and reveals hidden biases. Once deployed, automated alerting on fairness metrics matters because shifts in user behaviour, data or algorithm updates can introduce new biases. Interdisciplinary ethical review brings in ethics experts, sociologists and legal advisors who can see risks engineers might miss, and fosters a culture of accountability. A useful guide for such reviews is the UK Government's Data Ethics Framework (https://www.gov.uk/government/publications/data-ethics-framework).

**Fun Fact:** None for this slide.

**Narrative Transition:** Managing bias overlaps with protecting user privacy, which is our next major topic.

---

## Slide 11: Privacy and Data Protection

**Narrative Link:** Privacy is the next legal and ethical pillar, building on the responsibility to protect users' interests.

**Key Concepts:** Data Protection Act 2018 as the UK implementation of GDPR; the ICO as enforcement body; accountability of controllers and processors.

**Speaker Notes:** Privacy is a core ethical concern. In the UK the Data Protection Act 2018 (DPA) is our implementation of the GDPR and provides a comprehensive legal framework for enforcing individuals' rights over their personal data. It sets rules for data controllers and processors and holds both accountable. The Information Commissioner's Office (ICO) can issue significant fines for serious breaches, which reinforces the UK's commitment to data privacy in an increasingly digital world. As engineers, we are responsible for building these protections into the software itself. Guidance is at https://ico.org.uk/for-organisations/guide-to-data-protection/guide-to-the-general-data-protection-regulation-gdpr/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To comply with the law, we must follow six fundamental principles.

---

## Slide 12: Six Data Protection Principles

**Narrative Link:** These principles are the specific requirements of the DPA 2018 introduced on Slide 11.

**Key Concepts:** Lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality.

**Speaker Notes:** The DPA defines six principles. Use of data must be lawful, fair and transparent. Data may only be collected for specific, legitimate purposes and kept to the minimum necessary, which is data minimisation. Data must be accurate, kept for no longer than necessary and handled securely to prevent loss or unauthorised access. Following these is not only about legality; it is about respecting user autonomy. A good example of storage limitation is the automated deletion of user logs after 30 days. Read more at https://gdpr.eu/principles/.

**Fun Fact:** None for this slide.

**Narrative Transition:** How do these legal principles translate into actual software features?

---

## Slide 13: Essential DPA Functionalities

**Narrative Link:** This shows how to implement the principles from Slide 12 as software features.

**Key Concepts:** Right to be forgotten; data portability; restricting processing; consent management; age verification for younger users.

**Speaker Notes:** Compliance requires specific functionality. The right to be forgotten may involve cascading deletes or anonymisation to deal with foreign key dependencies. Data portability means building export tools so users can take their data in machine-readable formats such as JSON, XML or CSV, often prepared by background jobs. Restricting processing uses flags on a profile so it is excluded from marketing or analysis. Consent management is vital: no pre-checked boxes, and consent must be an active, informed choice that users can easily manage. For users under 16, parental consent is required, so we also need age verification (this follows the unit notes; check the current age threshold before teaching it). Age verification is in the notes only; it is not on the slide.

**Fun Fact:** None for this slide.

**Narrative Transition:** These are legal requirements, but ethical engineering goes further.

---

## Slide 14: Beyond Legal Requirements

**Narrative Link:** This moves from legal compliance, the minimum, to ethical excellence in privacy.

**Key Concepts:** User-centric design; ethical minimisation; privacy-first defaults.

**Speaker Notes:** Legal compliance is the bare minimum. Ethical engineers strive for user-centric design, where privacy settings are intuitive rather than buried in menus. They adopt a "less is more" approach, asking whether each data point adds value or just adds risk. Most importantly, they build privacy-first defaults: users should not have to navigate complex settings to be safe, because the system is safe by default. Brave Browser's default ad blocking is a classic example. On the slide, the three ideas sit in cards and the callout restates why they matter: they enhance trust, protect autonomy and promote transparency. See privacy by design at https://www.ipc.on.ca/wp-content/uploads/2013/09/pbd-primer.pdf.

**Fun Fact:** None for this slide.

**Narrative Transition:** Protecting privacy is impossible without robust security, which is our next focus.

---

## Slide 15: The CIA Triad of Security

**Narrative Link:** Security is the technical guardian of privacy and of ethical systems more broadly.

**Key Concepts:** Confidentiality: access restricted to authorised users. Integrity: data protected from improper modification. Availability: genuine users can access systems when needed.

**Speaker Notes:** To protect users, we use the CIA triad as our framework. Confidentiality ensures only the right people see the data. Integrity ensures data is correct and has not been tampered with. Availability ensures the service is there when users need it, for example preventing a hospital system from being taken offline by a cyberattack. This is an ethical duty: a system that fails to protect its data fails its users. The ring graphic has an icon in each segment (overlapping circles, a tick and a clock); the text beside it gives the labels. For more, see https://www.fortinet.com/resources/cyberglossary/cia-triad.

**Fun Fact:** None for this slide.

**Narrative Transition:** Security threats do not only come from hackers; they come from many unexpected places.

---

## Slide 16: Security Threat Sources

**Narrative Link:** This expands the CIA triad by identifying the origins of threats that compromise it.

**Key Concepts:** Deliberate and accidental threats; human, software, hardware and environmental sources.

**Speaker Notes:** We often think of hackers, but threats can also be accidental. A human threat could be a deliberate spoofing attack or simply an operational error by an employee. Software threats include viruses and ransomware, but also plain incompatibility between systems. Hardware can fail through sabotage or just a power or disk failure, and the environment poses risks through natural disaster. Our job is to build systems resilient enough to handle both the malicious and the mundane. For examples of accidental breaches, see the ICO's data breach trends report (https://ico.org.uk/action-weve-taken/data-breach-trends/).

**Fun Fact:** None for this slide.

**Narrative Transition:** To manage these threats, experts have categorised the most common software errors.

---

## Slide 17: Seven Pernicious Kingdoms

**Narrative Link:** This gives a taxonomy for the software errors that lead to the threats on Slide 16.

**Key Concepts:** Taxonomy of software security errors (Tsipenyuk, Chess and McGraw, 2005); input validation, API abuse, security features, time and state, errors, code quality and encapsulation.

**Speaker Notes:** Because people struggle to keep more than about seven categories in mind, Tsipenyuk, Chess and McGraw introduced the Seven Pernicious Kingdoms in 2005 to categorise security errors. They include input validation errors such as SQL injection, API abuse, and flaws in security features such as authentication and encryption. We also have time and state failures in asynchronous systems, information leaks through error messages, poor code quality and weak encapsulation between components. Understanding these kingdoms helps us spot weaknesses before they are exploited. The slide lists them in the order used in the unit notes. The original paper is at https://doi.org/10.1109/MSP.2005.159.

**Fun Fact:** None for this slide.

**Narrative Transition:** For a more current list of specific vulnerabilities, we look to the CWE Top 25.

---

## Slide 18: Top 25 Software Vulnerabilities (2025)

**Narrative Link:** This is the modern, data-driven counterpart to the Seven Kingdoms taxonomy.

**Key Concepts:** CWE (Common Weakness Enumeration) maintained by MITRE; cross-site scripting, SQL injection and path traversal; the OWASP Top Ten for web systems.

**Speaker Notes:** The CWE Top 25 is an annual list of the most critical software weaknesses, maintained by MITRE. In 2025 the top of the list includes cross-site scripting, SQL injection and cross-site request forgery, followed by missing authorisation and out-of-bounds write. The full list also has NULL pointer dereference, improper authentication and race conditions. OWASP publishes its own lists, and its Top Ten is aimed at web-based systems, whereas the CWE list is broader and includes problems in compiled languages. Every engineer should know this list to avoid the common mistakes behind serious breaches. The list is at https://cwe.mitre.org/top25/archive/2025/2025_cwe_top25.html.

**Fun Fact:** None for this slide.

**Narrative Transition:** How do we evaluate these threats systematically during design?

---

## Slide 19: The STRIDE Framework

**Narrative Link:** STRIDE is an analytical tool for finding the kinds of vulnerability listed in the CWE.

**Key Concepts:** Spoofing, tampering, repudiation; information disclosure, denial of service, escalation of privilege; a systematic checklist for analysts.

**Speaker Notes:** STRIDE is a checklist for evaluating potential threats. Can someone spoof an identity? Can they tamper with data or repudiate an action? Is there a risk of information disclosure, denial of service or escalation of privilege? Working through the six categories moves us from vague concern to structured security analysis. An example of escalation of privilege is an attacker using a standard user account to gain administrator access. On the slide the descriptions are shortened slightly; for example, tampering also covers modified firmware, and information disclosure also covers user identities. See https://www.microsoft.com/en-us/securityengineering/sdl/threatmodeling.

**Fun Fact:** None for this slide.

**Narrative Transition:** Modern engineering integrates these checks throughout the lifecycle.

---

## Slide 20: DevSecOps: Shifting Security Left

**Narrative Link:** This shows how to bring CIA, STRIDE and the CWE list into the development workflow.

**Key Concepts:** Shifting left; the cycle of plan, code, build, test, deploy and monitor; automated security checks and secure coding practices.

**Speaker Notes:** Security should not be a final testing phase; it must be shifted left to the start of the project. This is the DevSecOps approach. We integrate security into planning, coding and building, use automated checks during the build, test thoroughly before deployment, and monitor continuously afterwards. By detecting flaws early we avoid costly rework and make the system secure by design rather than patched at the end. Link back to the unit on DevOps if students need a reminder of the pipeline. See https://www.microsoft.com/en-us/security/business/security-101/what-is-devsecops.

**Fun Fact:** None for this slide.

**Narrative Transition:** As systems become more autonomous, we must apply the same ethics to AI.

---

## Slide 21: Ethical Use of AI in Software Systems

**Narrative Link:** This applies the principles from Slide 4 to the higher-risk context of AI.

**Key Concepts:** Balancing innovation with responsibility; fairness, transparency and accountability; safety and privacy.

**Speaker Notes:** AI offers immense potential, but it brings distinct ethical challenges. We must balance innovation with responsibility. The same principles apply: fairness to avoid bias, transparency to make decisions understandable (explainable AI), accountability to ensure humans stay responsible for outcomes, safety to protect users from harm, and privacy to safeguard personal data. The graphic shows five petals with an icon each (scales, eye, person with a tick, shield and padlock); the text beside it names them. The slide's introduction is shortened; the full version says that AI can transform industries and improve decision-making but raises challenges around fairness, privacy, accountability and transparency. The OECD AI principles are at https://oecd.ai/en/dashboards/ai-principles/.

**Fun Fact:** None for this slide.

**Narrative Transition:** These ethical goals are now being written into law.

---

## Slide 22: The EU AI Act: Comprehensive Regulation

**Narrative Link:** This introduces the legal framework that enforces the AI ethics on Slide 21.

**Key Concepts:** Risk-based classification: unacceptable, high, limited and minimal; prohibition of social scoring and mass surveillance.

**Speaker Notes:** The EU AI Act classifies systems by risk. At the top of the pyramid, unacceptable risk covers prohibited applications such as mass surveillance or social scoring. High-risk systems, for example in healthcare, law enforcement and employment, face strict requirements. Limited-risk systems such as chatbots and AI-generated content carry transparency obligations. Minimal-risk applications have little societal impact and rely on voluntary codes of conduct. Walk through the levels in order, top to bottom. The pyramid graphic has no labels of its own, so the levels are listed in the text beside it. Stay up to date at https://artificialintelligenceact.eu/.

**Fun Fact:** None for this slide.

**Narrative Transition:** The next slide covers who the Act applies to and what the penalties are.

---

## Slide 23: The EU AI Act: Scope and Penalties

**Narrative Link:** This slide continues from the risk levels to the scope and enforcement of the Act. It is new in this version: the original deck put all of this on one slide.

**Key Concepts:** Most comprehensive AI framework; global reach; severe penalties.

**Speaker Notes:** The EU's Artificial Intelligence Act is currently the most comprehensive legal framework for AI, with a risk-based classification and strict oversight of high-risk applications. Crucially, it applies to all entities deploying AI within the EU regardless of where the company is based, so it could set a global standard. Penalties for non-compliance can reach 30 million euros or 6% of global annual turnover, as stated in the original deck and the unit notes; check the figures against the final text of the Act before the session, as the enacted limits may be higher.

**Fun Fact:** None for this slide.

**Narrative Transition:** Beyond the law, we should also follow professional codes of conduct.

---

## Slide 24: Professional Codes of Ethics

**Narrative Link:** This moves from external regulation to internalised professional standards.

**Key Concepts:** ACM, IEEE and BCS as the major professional bodies; voluntary adherence as a sign of commitment; public interest, competence and duty to the profession.

**Speaker Notes:** Membership is voluntary, but codes from the ACM, IEEE and BCS are vital guides. The ACM Code has four main sections covering general ethical principles, professional responsibilities, leadership principles and compliance; it focuses on contributing to society and avoiding harm. The IEEE code emphasises public safety, honesty and professional development. The BCS code, UK-focused, rests on four principles: public interest, professional competence, duty to relevant authority and duty to the profession. Adhering to them shows a commitment to integrity and public safety, even where the law has not caught up. Compare the codes at https://www.ieee.org/about/corporate/governance/p7-8.html.

**Fun Fact:** None for this slide.

**Narrative Transition:** Why should you personally join these organisations and follow these codes?

---

## Slide 25: Benefits of Professional Membership

**Narrative Link:** This gives the incentives for adopting the professional standards on Slide 24.

**Key Concepts:** Career prospects and reputation; trust with clients and the public; reduced organisational risk of ethical lapses.

**Speaker Notes:** Membership offers tangible benefits. For individuals, it enhances reputation, builds trust with colleagues and clients, and provides a guide for complex decisions. For organisations, it reduces the risk of ethical lapses such as data breaches or biased AI, which can cause serious financial and reputational damage. It fosters a culture of ethical awareness and prepares for future regulation before it becomes mandatory. The callout condenses the original closing paragraph: codes are voluntary but carry significant professional weight. Membership details are at https://www.bcs.org/membership/.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's wrap up with the key takeaways.

---

## Slide 26: Key Takeaways and Further Learning

**Narrative Link:** This summarises the whole unit and reinforces the core messages from every section.

**Key Concepts:** Ethics guide every stage; bias mitigation is ongoing; privacy is essential; security is continuous; AI needs oversight; professionalism builds trust.

**Speaker Notes:** Remember: ethics matter at every stage, not just at the end. Bias is real, and we must actively identify and mitigate it. Privacy is essential, and we should go beyond the legal minimum. Security must be continuous, integrated throughout the lifecycle through DevSecOps. AI requires transparency, accountability and adherence to emerging laws such as the EU AI Act. Following professional codes is how we build trust in the systems we create.

**Fun Fact:** None for this slide.

**Narrative Transition:** Thank you for your time. The next slide points to the full notes for further learning.

---

## Slide 27: References

**Narrative Link:** The takeaways pulled the unit together; this slide says where to read more.

**Key Concepts:** The full unit notes, the CWE Top 25, OWASP, professional codes and fairness toolkits.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit10_ethics/. They cover judgement, bias, privacy, security, ethical AI and professionalism in more depth than the slides, with a tips page for each topic. The table also lists the CWE Top 25 2025 list, the OWASP Top Ten, the ACM and BCS codes, and the Fairlearn and AI Fairness 360 toolkits mentioned in the lecture.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 10 and the module's lecture series. Are there any questions?

---

