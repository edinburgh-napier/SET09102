---
title: "Unit 9 Speaker Notes - AI in Software Engineering"
---

<!-- Build to Word with:
     pandoc source/U9_AI-in-Software-Engineering.notes.md -o "U9 Speaker Notes - AI in Software Engineering.docx" -->

## Slide 1: AI in Software Engineering

**Narrative Link:** As the opening slide, this introduces the overarching theme of the presentation, establishing the framework for exploring how artificial intelligence is currently transforming the landscape of software development.

**Key Concepts:** Transformative impact of AI. Automation tools vs. autonomous agents. Evolution of software maintenance.

**Speaker Notes:** Welcome to this session on AI in Software Engineering. Today, we are exploring a fundamental shift in our field—moving from basic automation to autonomous agents that reshape how we build and maintain software systems. While we have always used tools to help us code, the current "AI Revolution" represents a deeper evolution of our skills and approaches.

External example: The shift is visible in how tools have moved from simple syntax highlighting to complete code generation. For a look at the broad scope of this transformation, see the IEEE's coverage of AI in the software lifecycle: https://www.computer.org/publications/tech-news/trends/ai-in-software-engineering (Note: External link for context).

**Fun Fact:** None for this slide.

**Narrative Transition:** We begin by addressing the common concern regarding job security and the "AI Revolution".

---

## Slide 2: The AI Revolution in Development

**Narrative Link:** This slide builds on the introductory theme by specifically addressing the analysed risks and the necessary evolution of developer skills mentioned in the title.

**Key Concepts:** Generative AI as an evolution, not just a threat. Ethical constraints in AI computation. New skills requirements.

**Speaker Notes:** Analysis suggests that tech jobs, including programmers and data analysts, are at the top of the list for careers impacted by generative AI. However, we should view this as an evolution requiring new skills. A critical challenge raised by Stephen Wolfram is the need to constrain AI to act ethically, which requires us to find ways to define what "ethical" means in a computational context.

External example: Wolfram Alpha’s integration with LLMs shows how we can combine structured "ethical" logic with generative power. Read more on Wolfram’s perspective here: https://writings.stephenwolfram.com/2023/03/chatgpt-gets-its-wolfram-superpowers/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To understand the scale of this change, let's look at the specific careers most impacted.

---

## Slide 3: Top 10 Careers Impacted by AI

**Narrative Link:** This provides the data behind the "risk" mentioned on Slide 2, placing software engineering in the broader context of the global workforce.

**Key Concepts:** Top 10 at-risk careers. The primacy of Tech Jobs in AI impact. The necessity of effective tool usage.

**Speaker Notes:** Tech jobs—coders, programmers, and software engineers—are currently identified as the most at-risk career path. This is followed by media, legal, and education sectors. The main implication isn't necessarily job loss, but that entering this career now requires an essential understanding of AI tools and how to use them effectively. The source article did not claim the list was ordered, so the slide shows five categories as cards and folds the rest (finance jobs, traders, graphic designers, accountants and customer service agents) into the last card.

External example: The World Economic Forum regularly updates the "Future of Jobs Report" which highlights these shifts. https://www.weforum.org/reports/the-future-of-jobs-report-2023/.

**Fun Fact:** None for this slide.

**Narrative Transition:** Before we dive into modern AI, we must look at the history of tools that "aid" software engineering.

---

## Slide 4: Computer-Aided Software Engineering

**Narrative Link:** This slide connects the modern "AI assistant" to the historical lineage of CASE tools intended to simplify software creation.

**Key Concepts:** Definition of CASE. History of programming simplification (Assembly to Compilers). Higher levels of abstraction.

**Speaker Notes:** CASE refers to computational tools that simplify software creation. The history of computing is essentially a series of steps to make programming easier: from manual switches to assembly language, then compilers, and eventually graphical tools. Modern AI is simply the latest layer in this history of increasing abstraction.

External example: Traditional CASE tools include things like StarUML for design. https://staruml.io/.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let’s trace the specific evolution of these tools over the last four decades.

---

## Slide 5: Evolution of CASE Tools

**Narrative Link:** This expands on the historical context of CASE by breaking it into four distinct eras of adoption and growth.

**Key Concepts:** Upper vs. Lower CASE (1980s). Integrated CASE (I-CASE) and OO-CASE (1990s). Model-Driven Architecture (2000s). DevOps and Low-code (2010s).

**Speaker Notes:** In the 80s, we saw Upper CASE for design and Lower CASE for construction. The 90s brought Integrated CASE (I-CASE) and standardisation through CDIF. The 2000s shifted toward Agile and UML, leading to Model-Driven Architecture (MDA), while the 2010s integrated everything into DevOps and cloud-based low-code platforms.

External example: IBM Rational is a classic example of an integrated CASE suite that evolved through these eras. https://www.ibm.com/it-infrastructure/z/software/rational-tools.

**Fun Fact:** None for this slide.

**Narrative Transition:** While Model-Driven Architecture was promising, it faced several practical hurdles.

---

## Slide 6: Model-Driven Development Challenges

**Narrative Link:** This slide critiques the 2000s-era MDA/MDD mentioned on the previous slide, highlighting why these tools didn't fully replace manual coding.

**Key Concepts:** Redundancy and duplication. Round-trip consistency problems. Complexity displacement. Skill overhead.

**Speaker Notes:** MDD assumes that if a model is precise enough, code can be generated deterministically. However, it often results in redundancy where multiple representations are needed. A major issue is the "round-trip problem"—keeping diagrams and code consistent. Furthermore, representing full system complexity often just moves the complexity from the code to the model.

External example: The paper "Model-driven development: The good, the bad, and the ugly" by Hailpern & Tarr provides a deep dive into these challenges.

**Fun Fact:** None for this slide.

**Narrative Transition:** Despite these challenges, several popular MDD tools remain in widespread use today.

---

## Slide 7: Popular MDD Tools

**Narrative Link:** This lists the survivors and successes of the MDD era, focusing on those that effectively produce well-structured code.

**Key Concepts:** Enterprise Architect & Visual Paradigm. StarUML & NClass. Code generation from UML.

**Speaker Notes:** While no tool delivers a "perfect" system, these platforms produce well-structured code that reduces repetitive work. They allow engineers to create UML diagrams and generate the underlying skeletal code, adhering to the pragmatic criterion of delivering useful results.

External example: Enterprise Architect by Sparx Systems is a leading tool for UML modelling and code generation. https://sparxsystems.com/products/ea/.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now, we transition to how Generative AI is revitalising the CASE tool concept.

---

## Slide 8: Generative AI in CASE

**Narrative Link:** This slide brings the presentation back to the modern day, showing how AI enhances the traditional functions of CASE.

**Key Concepts:** AI-assisted code writing and bug detection. Automated documentation and jargon translation. Testing and QA enhancement. Maintenance of legacy code.

**Speaker Notes:** Generative AI is modernising the CASE landscape across the entire lifecycle. It doesn't just write code; it interprets requirements, generates UML diagrams, and performs gap analysis. In maintenance, it's particularly useful for understanding legacy code and suggesting refactoring to keep systems current.

External example: Snyk uses AI for bug detection and security analysis, acting as a modern AI-CASE tool. https://snyk.io/platform/snyk-code/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To understand how these tools work, we must examine the core technology: Large Language Models.

---

## Slide 9: Large Language Models

**Narrative Link:** This moves from the application of AI in CASE to the technical foundation of Large Language Models.

**Key Concepts:** LLMs as Artificial Neural Networks (ANNs). The 2017 Transformer Architecture breakthrough. GPT and GitHub Copilot history.

**Speaker Notes:** LLMs represent a significant leap in software development. While early IDE autocomplete used simple statistical models, the 2017 Google transformer architecture marked the major advance. This led to OpenAI's GPT models and the 2021 release of GitHub Copilot, which brought context-aware suggestions directly into our coding environments.

External example: The seminal paper "Attention Is All You Need" (Vaswani et al., 2017) defines this architecture. https://arxiv.org/abs/1706.03762.

**Fun Fact:** None for this slide.

**Narrative Transition:** At the base of these models is a technique called word embeddings.

---

## Slide 10: Understanding Word Embeddings

**Narrative Link:** This explains how LLMs "read" text by converting words into vector formats.

**Key Concepts:** Words as vectors of real numbers. Semantic closeness in embedding space. Word2Vec vs. GloVe.

**Speaker Notes:** Word embeddings represent words as vectors, allowing computers to process text by mapping similar meanings to close physical distances in a high-dimensional space. A classic example is the vector math: King - Man + Woman = Queen. We use algorithms like Word2Vec (predicting context) or GloVe (co-occurrence matrices) to construct these vectors.

External example: Google's Word2Vec project page offers deeper insight into how these embeddings are trained. https://code.google.com/archive/p/word2vec/.

**Fun Fact:** None for this slide.

**Narrative Transition:** While embeddings handle meaning, the "Attention Mechanism" handles context.

---

## Slide 11: The Attention Mechanism

**Narrative Link:** This explains how transformers use embeddings more effectively by dynamically weighing the importance of different words in a sequence.

**Key Concepts:** Nuanced, context-sensitive processing. Dynamic focus on input data. Handling complex dependencies.

**Speaker Notes:** Attention allows a model to focus on specific parts of data while considering the whole. In a sentence like "Despite the rain, the picnic went ahead," attention links the contrast of the rain with the success of the event. This allows models to handle relationships between words that might be far apart in a sentence. The slide shows the example sentence beside the three effects of attention, so read the sentence aloud and ask students which words they would link.

External example: A visual explanation of attention can be found at "The Illustrated Transformer": https://jalammar.github.io/illustrated-transformer/.

**Fun Fact:** None for this slide.

**Narrative Transition:** This mechanism is powered by three specific components: Query, Key, and Value.

---

## Slide 12: Self-Attention Components

**Narrative Link:** This provides the technical breakdown of the self-attention mechanism introduced on Slide 11.

**Key Concepts:** Query, Key, and Value (Q, K, V) vectors. Scoring via dot products. Softmax weighting and summation.

**Speaker Notes:** In self-attention, every word is transformed into three vectors: Query, Key, and Value. The model calculates a score by comparing every query with every key (dot product) to see how much "attention" to pay. These are normalised with a softmax function to create a weighted sum of the values for the final output.

External example: PyTorch provides documentation on implementing MultiheadAttention using these Q, K, V components. https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html.

**Fun Fact:** None for this slide.

**Narrative Transition:** These components are organised into the two-part Transformer Architecture.

---

## Slide 13: Transformer Architecture

**Narrative Link:** This slide shows the "big picture" of how encoders and decoders work together using the attention components just discussed.

**Key Concepts:** Encoder: Input embedding and self-attention. Decoder: Masked self-attention and auto-regressive generation. Positional encoding for non-sequential processing.

**Speaker Notes:** The transformer consists of an Encoder (left) that transforms input into continuous representations, and a Decoder (right) that generates output one token at a time. Unlike older sequential models, transformers use positional encoding to process all words simultaneously, which drastically reduces training times. The figure is from Vaswani et al. (2017) and is credited in the caption. The encoder is the left-hand stack and the decoder the right-hand one.

External example: The original diagram from the "Attention is All You Need" paper is the industry standard for visualising this. https://arxiv.org/pdf/1706.03762.pdf.

**Fun Fact:** None for this slide.

**Narrative Transition:** Building a model with this architecture requires a multi-stage training process.

---

## Slide 14: Training Large Language Models

**Narrative Link:** This outlines the lifecycle of creating a functional LLM, from general knowledge to task-specific expertise.

**Key Concepts:** Generalised Pre-training (Next-word prediction). Fine-tuning (Domain-specific datasets). Prompt Processing (Few-shot learning).

**Speaker Notes:** Training starts with Pre-training on a massive, diverse corpus to learn basic linguistic patterns. We then Fine-tune the model on smaller, task-specific datasets—like medical journals or code repositories—to improve relevance. Finally, Prompt Processing involves refining how we instruct the model, often using few-shot learning (providing examples).

External example: Hugging Face provides tools for fine-tuning models like BERT or GPT. https://huggingface.co/docs/transformers/training.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at the most prominent models specifically designed for code.

---

## Slide 15: Notable LLM Examples for Code

**Narrative Link:** This slide highlights specific implementations of the transformer architecture for software engineering tasks.

**Key Concepts:** OpenAI Codex (Powers GitHub Copilot). BERT for Code Search. Facebook Aroma (Code-to-code search). TabNine (GPT-3 powered completion).

**Speaker Notes:** OpenAI Codex is a specialised descendant of GPT-3.5 trained on multiple programming languages. It powers GitHub Copilot, which suggests entire blocks of code in VS Code. Other models like Facebook Aroma leverage neural networks for search and recommendations within large-scale codebases.

External example: GitHub Copilot’s product page demonstrates these features in real-time. https://github.com/features/copilot.

**Fun Fact:** None for this slide.

**Narrative Transition:** One of the most highly-regarded modern tools for developers is Claude Code.

---

## Slide 16: Claude Code

**Narrative Link:** This slide focuses on Claude Code as a comprehensive evolution of simple completion tools.

**Key Concepts:** Seamless IDE Integration (VS Code, JetBrains). Plan Mode for task outlining. Customisable Skills Library (CLAUDE.md).

**Speaker Notes:** Claude Code goes beyond line-by-line suggestions with its "Plan Mode," which encourages developers to describe desired functionality and break it into steps before coding. It uses a CLAUDE.md file as a "living style guide" to maintain project memory and team conventions.

External example: Anthropic’s documentation on Claude’s capabilities provides more on its coding proficiency. https://www.anthropic.com/claude.

**Fun Fact:** None for this slide.

**Narrative Transition:** Despite these advancements, we must be aware of the inherent limitations of LLMs.

---

## Slide 17: LLM Limitations

**Narrative Link:** This provides a critical counterbalance to the capabilities discussed, focusing on risks like hallucination and cost.

**Key Concepts:** Quadratic computational cost. Overfitting risks. Synthesis vs. Creation (No new ideas). Hallucination in sparse data.

**Speaker Notes:** LLMs have high computational costs that escalate quadratically with sequence length. Crucially, they cannot create new ideas; they only synthesise patterns from training data. When data is sparse, they may "hallucinate," making inaccurate best-guess assumptions that can lead to bugs.

External example: The paper "Survey of Hallucination in Natural Language Generation" explores why these errors occur. https://arxiv.org/abs/2202.03629.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now let's see how developers are actually using these tools in the real world.

---

## Slide 18: Software Assistants

**Narrative Link:** This slide introduces how AI coding assistants are being adopted in industry.

**Key Concepts:** AI coding assistants. Gartner hype cycle position. 75% adoption forecast by 2028.

**Speaker Notes:** AI coding assistants such as GitHub Copilot and Cursor integrate advanced machine learning to help developers with tasks from code completion to bug detection and automated documentation. Gartner predicts that 75% of enterprise software engineers will use AI coding assistants by 2028, although as of 2024 these tools sit near the peak of the hype cycle, which is usually followed by a reality check.

**Fun Fact:** None for this slide.

**Narrative Transition:** Now let's see how developers are actually using these tools in the real world.

---

## Slide 19: How Developers Use Coding Assistants

**Narrative Link:** The previous slide introduced AI coding assistants and Gartner's forecast; this slide gives the survey evidence on how developers actually use them.

**Key Concepts:** 81% developer usage rate (49% daily). 76% use them to learn new skills. Concerns: code quality (55%) and security (45%).

**Speaker Notes:** A 2023 CodeSignal survey of more than 1000 developers found that 81% used coding assistants, with nearly half (49%) using them daily. The most common use was learning new technical skills (76%). The pie chart shows the split between daily users, occasional users and non-users. The slide gives code quality (55%) and security (45%) as the developers' concerns; the unit notes report code quality as the biggest concern, followed by security.

External example: CodeSignal's report on developers and AI coding assistant trends gives the survey results: https://codesignal.com/report-developers-and-ai-coding-assistant-trends/ (the unit notes date the survey to November and December 2023).

**Fun Fact:** None for this slide.

**Narrative Transition:** Who are the current leaders in this rapidly growing market?

---

## Slide 20: Market Leaders in AI Code Assistants

**Narrative Link:** This slide uses the Gartner Magic Quadrant to categorise the current tool landscape.

**Key Concepts:** Leaders: GitHub, GitLab, Google, AWS. Challengers: Alibaba Cloud, IBM, Tabnine. Niche Players: Refact.ai, CodiumAI.

**Speaker Notes:** The June 2024 Magic Quadrant identifies major cloud providers (GitHub/Microsoft, Google, AWS) as leaders. Specialised tools like Tabnine and Codium are notable challengers. This diverse landscape ensures developers have choices ranging from deep cloud integration to lightweight niche tools.

External example: Gartner’s Magic Quadrant page explains the criteria for these rankings. https://www.gartner.com/en/documents/5512299.

**Fun Fact:** None for this slide.

**Narrative Transition:** How do these assistants actually operate within a developer's workflow?

---

## Slide 21: How AI Coding Assistants Work

**Narrative Link:** This summarises the operational lifecycle of an AI assistant from data collection to continuous adaptation.

**Key Concepts:** Data cleaning and normalisation. Unsupervised and supervised training. IDE plugin integration. Continuous user feedback loops.

**Speaker Notes:** These tools start by collecting and cleaning massive datasets from GitHub. They are trained using supervised and unsupervised learning to understand both syntax and intent. In operation, they provide real-time completion and automated documentation, constantly adapting to the user's personal coding style.

External example: The architecture of GitHub Copilot is discussed in depth on the GitHub Engineering blog. https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/.

**Fun Fact:** None for this slide.

**Narrative Transition:** To get the most out of these tools, we must master "Prompt Engineering."

---

## Slide 22: Prompt Engineering Techniques

**Narrative Link:** This slide moves from the tool's mechanics to the user's skill in guiding the AI.

**Key Concepts:** Contextual detailing. Defining constraints (Memory, Libraries). Iterative refinement. Using natural language and examples.

**Speaker Notes:** Effective prompt engineering significantly enhances code accuracy and relevance. It's essential to provide rich context, including inputs, outputs, and purpose. You should also specify constraints, such as memory limits or specific libraries, and refine your prompts iteratively based on the AI's initial output.

External example: DeepLearning.AI offers a popular course on "ChatGPT Prompt Engineering for Developers." https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/.

**Fun Fact:** None for this slide.

**Narrative Transition:** Let's look at a concrete example of a well-structured prompt.

---

## Slide 23: Structured Prompt Example

**Narrative Link:** This provides a practical application of the techniques discussed on Slide 22.

**Key Concepts:** Role & Goal definition. Detailed requirements (Handling empty lists, rounding). Constraints & Style (PEP 8). Concrete Input/Output examples.

**Speaker Notes:** Instead of saying "Write a sum function," a structured prompt defines the Role ("experienced Python developer") and the Detailed Requirements (handling an empty list, rounding to two decimal places). Providing an Example Input/Output helps the AI understand the expected behaviour precisely, minimising ambiguity. The prompt is a Python example, but the structure works in any language; the unit notes give a Java version ("Write a Java method to sum an array", improved into a method named calculateSum).

External example: For a contrast, see the recorded .NET MAUI (C#) experiment in the unit notes (notes/unit9_ai/assistants.md), where ChatGPT, Claude and Cursor were each given the same brief prompt for a conference attendee app; ChatGPT returned very little code, while Claude and Cursor made assumptions about the requirements and produced code that needed further work. It shows how little a short prompt gives the model to work with. That experiment is a C#/.NET MAUI example kept exactly as recorded, because translating it would misrepresent what the tools produced; the lessons about how the tools behave apply equally to a Java or Android project.

**Fun Fact:** None for this slide.

**Narrative Transition:** As we use these tools in education and work, we must follow academic integrity guidelines.

---

## Slide 24: Academic Integrity Guidelines

**Narrative Link:** This slide addresses the ethical use of AI in a learning or professional environment, building on the "effective tool use" theme.

**Key Concepts:** Declare AI Use and document the process. Preserve original generated code. Justify all modifications. Focus on adaptation vs. simple generation.

**Speaker Notes:** The key isn't whether we use AI, but how. Students and engineers should declare AI use, document their process (perhaps with flow diagrams), and preserve original snippets for comparison. Most importantly, you must justify modifications to show your own understanding and skill.

External example: Edinburgh Napier University provides specific guidance on academic integrity and AI: https://staff.napier.ac.uk/services/academic-development/Pages/Generative-AI.aspx (Context-specific external link).

**Fun Fact:** None for this slide.

**Narrative Transition:** Looking forward, the next step beyond assistants is "Agentic AI."

---

## Slide 25: Agentic AI: Autonomous Intelligence

**Narrative Link:** This slide introduces the concept of agency, where AI takes initiative rather than just reacting to prompts.

**Key Concepts:** Autonomous decision-making with minimal oversight. Strategic and design-focused responsibilities. Proactive workflows (Proactive vs. Reactive).

**Speaker Notes:** Agentic AI introduces agents capable of sophisticated problem-solving with minimal oversight. In an agentic workflow, the AI proactively seeks information and refines its responses independently, mimicking a collaborative team member rather than just a linear tool. As the quote says, "AI will not replace you, people who use AI will".

External example: AutoGPT is a well-known experiment in creating autonomous AI agents. https://github.com/Significant-Gravitas/Auto-GPT.

**Fun Fact:** None for this slide.

**Narrative Transition:** What are the specific components that make an AI "Agentic"?

---

## Slide 26: Anatomy of an AI Agent

**Narrative Link:** This breaks down the foundational concepts of autonomous agents introduced on Slide 25.

**Key Concepts:** Persona and Instruction (Role and Scope). Task and Planning (Action and Strategy). Memory (Vector databases) and Tools (External APIs).

**Speaker Notes:** AI agents are built on Personas (like a job title) and Instructions (like a job description). They use Planning to navigate complex situations and Memory (vector databases) to recall past interactions. They also possess Tools to interact with external APIs and can even delegate tasks to other specialised agents.

External example: The article "AI Agents: A Comprehensive Introduction for Developers" explores these components. https://blog.langchain.dev/tag/agents/.

**Fun Fact:** None for this slide.

**Narrative Transition:** We conclude with a summary and a list of resources for further exploration.

---

## Slide 27: Summary and Resources

**Narrative Link:** This slide synthesises all major themes—LLMs, CASE, Assistants, and Agents—into a final takeaway.

**Key Concepts:** Foundation of LLM architectures. Productivity via Code Assistants. Ethics and Integrity. The future of Autonomous Agents.

**Speaker Notes:** We have journeyed from the foundations of LLMs and transformers to the practical use of coding assistants and prompt engineering. We've also explored the future of autonomous agents that will shift our roles toward design and strategy. Remember: future engineers will need to prioritise design competencies over manual code writing. The concept-map picture on the slide came from the original deck and some of its labels are misspelt (for example, "Neural Networng"), so do not read them out; say the terms yourself: machine learning, deep learning, neural networks, natural language processing, computer vision and robotics.

External example: For detailed notes and the complete unit material, visit the course repository: https://edinburgh-napier.github.io/SET09102/notes/unit9_ai/.

**Fun Fact:** None for this slide.

**Narrative Transition:** Finally, here is where to find the full notes and the sources used in this lecture.

---

## Slide 28: References

**Narrative Link:** The summary pulled the unit together; this slide tells students where to go next.

**Key Concepts:** The full notes for this unit and the sources behind the lecture.

**Speaker Notes:** Point students to the unit notes at https://edinburgh-napier.github.io/SET09102/notes/unit9_ai/. They cover large language models, software assistants (including the recorded comparison of ChatGPT, Claude and Cursor, which uses a C#/.NET MAUI prompt kept as recorded), AI agents and the CASE tools case study. The other rows give the transformer paper, a visual explanation of transformers, the survey and Gartner sources for the assistant market, the model-driven development paper and an introduction to AI agents.

**Fun Fact:** None for this slide.

**Summary & Transition:** That completes Unit 9. The final unit turns to ethics and professionalism in software engineering.

---
