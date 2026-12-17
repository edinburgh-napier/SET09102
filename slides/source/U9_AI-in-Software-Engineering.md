# Unit 9: AI in Software Engineering

title: Unit 9: AI in Software Engineering

<!--
Source: slides/AI-in-Software-Engineering.pptx (26 Gamma slides) -> 28 slides on the Module template.
Original slide 18 (Software Assistants) is split into two (18 and 19) because the text and the chart
picture do not fit one slide; a References slide is added. All other slides are one for one.
Pictures kept (original slide numbers): 2 (portrait), 13 (Transformer figure), 18 (pie chart),
20 (ring), 25 (petals), 26 (concept map). Everything else in the original was decorative and is dropped.
The Python prompt on slide 23 is a language-neutral prompt example.
-->

## Slide 1: AI in Software Engineering
layout: Title

### 11 pill
UNIT 9

### 12 pill
60 MINUTES

### 1 plain
Exploring how artificial intelligence is transforming software development, from automation tools to autonomous agents that reshape how we build and maintain software systems.

## Slide 2: The AI Revolution in Development
layout: Image + Text

### 13 pic
file: images/U9_s02.jpg
alt: Black and white portrait photograph of Stephen Wolfram, a man with a receding hairline and glasses, wearing a striped collared shirt and looking at the camera.
credit: Photograph: source to be confirmed

### 14 caption
Photograph: source to be confirmed

### 1 text
According to recent analysis, tech jobs (coders, programmers, software engineers and data analysts) top the list of careers most at risk from generative AI. This is not a threat but an evolution requiring new skills and approaches.
Stephen Wolfram raises a crucial question: "Maybe we want to constrain the computation, the AI, to only do things we consider ethical. But somehow we have to find a way to describe what we mean by that."

## Slide 3: Top 10 Careers Impacted by AI
layout: Cards 3x2

### 10 card
Tech Jobs
Coders, programmers, software engineers, data analysts

### 11 card
Media Jobs
Advertising, content creation, technical writing, journalism

### 12 card
Legal Industry
Paralegals, legal assistants

### 13 card
Market Research
Market research analysts

### 14 card
Education
Teachers and educators

### 15 card
And More
Finance jobs, traders, graphic designers, accountants and customer service agents. Software engineers now need to use AI tools effectively.

## Slide 4: Computer-Aided Software Engineering
layout: Text + Callout

### 1 text
- Computer-aided software engineering (CASE) refers to computational tools that simplify creating software systems
- The entire history of computing has been about making programming easier: assembly language, compilers, object orientation, graphical development tools

### 30 callout
CASE tools emerged to highlight aspects of software engineering at a higher level of abstraction; much of their functionality is now in modern IDEs.

## Slide 5: Evolution of CASE Tools
layout: Cards 2x2

### 10 card
1980-1990: Early Adoption
Increasing complexity drove CASE. Upper CASE tools aided design and analysis, Lower CASE tools helped construction and maintenance. Repository-based systems like IEF managed project information.

### 11 card
1990-2000: Growth and Integration
Integrated CASE (I-CASE) provided unified systems and object-oriented CASE (OO-CASE) gained popularity. CDIF standardisation improved data exchange. Market consolidation followed.

### 12 card
2000-2010: Transition
Agile methodologies shifted focus from heavyweight tools to flexible methods. UML became the standard for modelling. Model-Driven Architecture (MDA) enabled code generation from diagrams.

### 13 card
2010-2020: Modern Tools
DevOps integration brought CI/CD advances. Cloud-based platforms enhanced collaboration. IDEs incorporated CASE capabilities. Low-code platforms democratised development.

## Slide 6: Model-Driven Development Challenges
layout: Cards 2x2

### 10 card
Redundancy
Multiple representations of the same software concepts are needed to capture the full picture, leading to complexity and duplication.

### 11 card
Round-trip Problems
Keeping complex document sets consistent becomes a major overhead for realistic software systems.

### 12 card
Moving Complexity
Representing the full system needs equally complex models, which may add overhead rather than reduce effort.

### 13 card
Additional Skills
Each representation format has its own rules to learn, which may increase rather than reduce workload.

## Slide 7: Popular MDD Tools
layout: Text + Callout

### 1 text
- Enterprise Architect
- Visual Paradigm
- IBM Rational Software Architect Designer
- StarUML
- UModel
- NClass

### 30 callout
These tools create UML diagrams and generate code from them. None delivers a perfect working system, but all produce well-structured code that reduces repetition.

## Slide 8: Generative AI in CASE
layout: Cards 3x2

### 10 card
Code Writing
Automatic code generation, intelligent completion and efficient bug detection streamline development.

### 11 card
Documentation
Generates detailed documentation, enhances inline comments and translates technical jargon.

### 12 card
Code Reviews
AI-driven tools automate review processes, explain code logic and improve quality.

### 13 card
Testing and QA
Automatic test case generation and error message interpretation improve testing efficiency.

### 14 card
Design and Modelling
Generates UML diagrams and suggests design patterns that optimise the architecture.

### 15 card
Maintenance
Aids understanding of legacy code and suggests refactoring to keep systems up to date.

## Slide 9: Large Language Models
layout: Text + Callout

### 1 text
- LLMs are artificial neural networks that draw on deep learning developments from the 2010s
- 2017: Google's transformer architecture marks a major advance
- 2018: OpenAI's GPT models start, with remarkable code generation capabilities
- 2021: GitHub Copilot, powered by Codex, brings context-aware code suggestions directly into IDEs

### 30 callout
Large language models (LLMs) represent a significant leap in software development approaches.

## Slide 10: Understanding Word Embeddings
layout: Cards 3

### 10 card
Words as Vectors
Word embeddings represent words as vectors of real numbers that computers can process. Words with similar meanings have vectors close together in embedding space.

### 11 card
Word2Vec
Uses Skip-Gram and CBOW models. Predicts context words or target words, encoding semantic information through optimisation.

### 12 card
GloVe
Constructs co-occurrence matrices, then factorises them to lower dimensions, capturing word relationships efficiently.

### 30 callout
The classic example: king - man + woman = queen shows how embeddings capture semantic and relational information.

## Slide 11: The Attention Mechanism
layout: Dark Card + Text

### 10 dark
Attention
A fundamental innovation that lets a model weigh and focus on different parts of the input dynamically, processing language in a nuanced, context-sensitive way.

### 1 text
Example: "Despite the rain, the picnic by the river went ahead, surprising everyone with its success."
- **Focus context**: links "Despite the rain" with "surprising everyone with its success" to show contrast
- **Associate elements**: connects "picnic" with "by the river" and "went ahead" to establish relationships
- **Emphasise outcome**: weighs the importance of the unexpected success, tying back to the initial adversity

## Slide 12: Self-Attention Components
layout: Cards 3

### 10 card
1. Query, Key and Value
Each word transforms into three vectors through trainable linear transformations.

### 11 card
2. Scoring
Scores come from comparing every query with every key through dot products.

### 12 card
3. Weighting and Summation
Softmax normalises the scores, giving weighted sums of the value vectors as output.

### 30 callout
Unlike sequential RNNs, attention processes all words simultaneously, capturing relationships regardless of distance within the text.

## Slide 13: Transformer Architecture
layout: Image + Text

### 13 pic
file: images/U9_s13.png
alt: The Transformer architecture diagram from Vaswani et al. (2017). On the left, an encoder stack made of multi-head attention and feed-forward blocks, each followed by Add and Norm, fed by input embedding plus positional encoding. On the right, a decoder stack with masked multi-head attention, encoder-decoder multi-head attention and a feed-forward block, fed by output embedding plus positional encoding, topped by Linear and Softmax layers that give output probabilities.

### 14 caption
Source: Vaswani et al. (2017)

### 1 text
**Encoder:** input embedding with positional encoding, self-attention, feed-forward networks, residual connections and normalisation.
**Decoder:** masked self-attention, encoder-decoder attention, auto-regressive generation, output layer predictions.
Introduced by Vaswani et al. in 2017, transformers process data simultaneously through multiple attention layers.

## Slide 14: Training Large Language Models
layout: Numbered 3

### 20 circle
1

### 21 circle
2

### 22 circle
3

### 10 column
Generalised Pre-training
Train on a vast, diverse text corpus of books, articles and websites. Learn base linguistic patterns through next-word prediction and masked language modelling.

### 11 column
Fine-tuning
Adjust parameters for specific tasks using smaller, task-specific datasets, aligning with the target vocabulary and data patterns for better relevance and accuracy.

### 12 column
Prompt Processing
Craft and refine prompts to guide output generation. Experiment with formulations and add few-shot examples for the best responses.

## Slide 15: Notable LLM Examples for Code
layout: Text

### 1 text
- **OpenAI Codex**: an adaptation of GPT-3.5 trained on several programming languages; powers GitHub Copilot
- **GitHub Copilot**: integrated with VS Code, suggests whole lines or blocks of code so developers write faster with fewer errors
- **BERT for code search**: variants adapted to understand code semantics, especially for code search and semantic analysis
- **Facebook Aroma**: a code-to-code search and recommendation tool using neural networks to navigate large codebases
- **TabNine**: AI-powered code completion using GPT-3 and Codex across many languages

## Slide 16: Claude Code
layout: Cards 3

### 10 card
Seamless IDE Integration
Works with VS Code and JetBrains IDEs (IntelliJ IDEA, PyCharm), giving real-time suggestions, error detection and refactoring advice.

### 11 card
Intuitive Plan Mode
Outline a complex task, and Claude helps break it into manageable steps, suggests algorithms and drafts code structures.

### 12 card
Customisable Skills Library
Add specific functions, coding patterns or domain knowledge to suit project requirements and organisational standards.

### 30 callout
Claude Code is a highly regarded LLM-based coding tool that streamlines workflow and enhances productivity.

## Slide 17: LLM Limitations
layout: Cards 2x2

### 10 card
Computational Cost
Escalates quadratically with sequence length because of the attention mechanism, complicating interpretation and debugging.

### 11 card
Overfitting Risk
Prone to overfitting when fine-tuned with limited task-specific data, so training needs careful management.

### 12 card
No New Information
Cannot create new ideas, only synthesise responses from patterns in the training data, so solutions reflect common methods.

### 13 card
Hallucination
With sparse or non-existent training data, may make inaccurate best guesses, especially for novel problems.

## Slide 18: Software Assistants
layout: Text + Callout

### 1 text
- AI coding assistants such as GitHub Copilot and Cursor integrate advanced machine learning to aid developers
- They help with tasks from code completion to bug detection and automated documentation

### 30 callout
Gartner predicts 75% of enterprise software engineers will use AI coding assistants by 2028, placing them near the peak of the hype cycle in 2024.

## Slide 19: How Developers Use Coding Assistants
layout: Image + Text

### 13 pic
file: images/U9_s18.png
alt: Pie chart of coding assistant use among surveyed developers. The largest slice, about half, is daily users (49%). Occasional users make up the next largest slice, and non-users the smallest. Together, daily and occasional users are the 81% who used coding assistants.

### 14 caption
Source to be confirmed

### 1 text
A 2023 CodeSignal survey of 1000+ developers found 81% used coding assistants, 49% daily. The most common use was learning new technical skills (76%).
**Chart legend:** daily users, occasional users, non-users.
**Developer concerns:**
- Code quality: 55%
- Security: 45%

## Slide 20: Market Leaders in AI Code Assistants
layout: Cards 3

### 10 card
Leaders
GitHub, GitLab, Google Cloud, Amazon Web Services

### 11 card
Challengers
Alibaba Cloud, Codium, IBM, Tabnine, Tencent Cloud, Sourcegraph

### 12 card
Niche Players
Refact.ai, CodiumAI

### 30 callout
Gartner's June 2024 Magic Quadrant positions major cloud providers and specialised tools across the competitive landscape.

## Slide 21: How AI Coding Assistants Work
layout: Image + Text

### 13 pic
file: images/U9_s20.png
alt: Ring of five arrow-shaped segments, each with an icon, running clockwise: Data Collection (database icon), Training (brain icon), Integration (plug icon), Operation (cog icon) and Adaptation (rising chart icon), showing the cycle from gathering data to continuous adaptation.

### 1 text
A cycle of five stages:
- **Data collection**: train on datasets from GitHub and technical forums, cleaned and structured
- **Training**: transformer-based networks, unsupervised and supervised learning
- **Integration**: deployed through IDE plugins
- **Operation**: completion, suggestions, error detection, documentation
- **Adaptation**: fine-tuned through user interaction and feedback

## Slide 22: Prompt Engineering Techniques
layout: Cards 3x2

### 10 card
Why It Matters
Well-crafted prompts significantly improve the accuracy and relevance of code generated by AI tools.

### 11 card
Contextual Detailing
Give full context: the function's purpose, expected inputs and outputs, and integration considerations.

### 12 card
Clarification and Constraints
State constraints such as memory use, processing time or preferred libraries.

### 13 card
Iterative Refinement
Start with general prompts and refine them based on the AI's output.

### 14 card
Using Examples
Include examples to steer the AI towards the desired style or logic.

### 15 card
Natural Language
Use clear, conversational language: LLMs excel at parsing it.

## Slide 23: Structured Prompt Example
layout: Code + Text

### 10 code
```text
As an experienced Python developer, create a
Python function named calculate_average that
takes a list of numbers as input.

The function should:
1. Handle an empty list by returning 0.
2. Calculate the average of the numbers.
3. Round the result to two decimal places.
4. Add a docstring: purpose, parameters, return value.

Ensure the code is clear, concise and
adheres to PEP 8 standards.

Example:
Input: [10, 20, 30]
Output: 20.00
```

### 1 text
- **Role and goal**: define the persona and the main objective
- **Detailed requirements**: list behaviours and conditions
- **Constraints and style**: set limits and standards such as PEP 8
- **Example input and output**: give a concrete case

### 30 callout
A structured prompt breaks the request into clear, actionable parts, minimising ambiguity.

## Slide 24: Academic Integrity Guidelines
layout: Cards 3x2

### 10 card
The Key Question
Using generative AI well is becoming essential. What matters is how you use generated material, not whether you use it.

### 11 card
1. Declare AI Use
State clearly when AI tools have been used in your work.

### 12 card
2. Document Process
Describe your development process, including work beyond the generated code, perhaps with flow diagrams.

### 13 card
3. Preserve Original
Keep the original generated code available to compare with the final version.

### 14 card
4. Justify Modifications
Give the rationale for changes, based on requirements and the quality of the final product.

### 15 card
5. Apply Methodology
Adopt a theoretically justified process for AI code generation as part of your development method.

## Slide 25: Agentic AI: Autonomous Intelligence
layout: Dark Card + Text

### 10 dark
Remember
"AI will not replace you, people who use AI will."

### 1 text
- Agentic AI introduces autonomous agents capable of sophisticated decision-making and problem-solving with minimal human oversight
- Agents can automate complex tasks from code generation to testing, speeding development and reducing errors
- Software engineers will shift towards more strategic and design-focused responsibilities as agents handle routine tasks

## Slide 26: Anatomy of an AI Agent
layout: Image + Text

### 13 pic
file: images/U9_s25.png
alt: Flower-shaped graphic of six petals with icons, labelled in the text beside it: Persona, Instruction, Tools, Task, Memory and Planning, the six components of an AI agent.

### 1 text
Six components make agents resemble digital twins of employees, built on LLMs with advanced prompt engineering:
- **Persona**: the role, persistent like a job title
- **Instruction**: broad task guidelines, like a job description
- **Tools**: access to external systems and APIs
- **Task**: concrete actions for a specific input
- **Memory**: vector databases recall past interactions
- **Planning**: strategies for decisions and adaptability

## Slide 27: Summary and Resources
layout: Image + Text

### 13 pic
file: images/U9_s26.png
alt: Concept map on a laptop screen with Artificial Intelligence at the centre, linked to machine learning, deep learning, neural networks, natural language processing, computer vision and robotics. Some labels in the picture are misspelt.

### 14 caption
Source to be confirmed

### 1 text
We covered the impact of AI on software engineering:
- **LLMs**: foundations and architectures
- **Code assistants**: improve developer productivity
- **Prompt engineering**: design effective prompts
- **Academic integrity**: ethical use and citation
- **AI agents**: autonomous intelligence
Notes: https://edinburgh-napier.github.io/SET09102/notes/unit9_ai/

## Slide 28: References
layout: References

### 15 tbl
widths: 4.6, 7.2
| Topic | URL |
| --- | --- |
| Complete notes for this unit | https://edinburgh-napier.github.io/SET09102/notes/unit9_ai/ |
| Attention Is All You Need (Vaswani et al., 2017) | https://arxiv.org/abs/1706.03762 |
| The Illustrated Transformer | https://jalammar.github.io/illustrated-transformer/ |
| CodeSignal survey of developers and AI coding assistants | https://codesignal.com/report-developers-and-ai-coding-assistant-trends/ |
| Gartner Magic Quadrant for AI Code Assistants, 2024 | https://resources.github.com/artificial-intelligence/gartner-magic-quadrant-for-ai-coding-assistants-2024/ |
| Model-driven development: the good, the bad and the ugly | https://doi.org/10.1147/sj.453.0451 |
| AI Agents: a comprehensive introduction for developers | https://thenewstack.io/ai-agents-a-comprehensive-introduction-for-developers/ |
