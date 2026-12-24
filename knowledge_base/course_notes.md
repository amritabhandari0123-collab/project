# AI course notes

## Video transcripts

### 1. [Karpathy LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)

Pretraining teaches a large language model (LLM) to predict tokens. Supervised examples teach it how to answer as an assistant. Reinforcement learning lets it practice different solutions and learn from rewards, especially when answers can be checked automatically, as in math or coding.

### 2. [How LLMs Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ)

A language model learns patterns by adjusting its parameters across large collections of text. A business can adapt the same pretrained foundation model to tasks such as summarizing documents or generating drafts.

### 3. [AI Machine Learning and Generative AI](https://www.youtube.com/watch?v=qYNweeDHiyU)

Artificial intelligence covers a broad range of systems. Machine learning finds patterns in examples, and deep learning uses multilayer neural networks to learn complex patterns. Generative models use what they learn to produce new content.

### 4. [Transformers](https://www.youtube.com/watch?v=ZXiruGOCn9s)

Attention lets a transformer weigh relationships between tokens, even when they are far apart. In a translation system, the encoder builds a representation of the input and the decoder uses it to generate the translation one token at a time.

### 5. [Context Windows](https://www.youtube.com/watch?v=-QVoIxEpFkM)

A context window limits how many tokens a model can process together. Tokens can be parts of words, so page counts are a rough guide. Longer inputs demand more computation and can make relevant details harder to use.

### 6. [Hallucinations](https://www.youtube.com/watch?v=cfqtFvWOfg0)

A hallucination can contradict a known fact or the material supplied in a prompt. Clear context and several examples of the desired response can reduce ambiguity. Check factual claims independently even when the answer follows the requested format.

### 7. [AI Agents vs Business Rules](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

Rules produce predictable decisions for explicit conditions. An agent can interpret a messy refund request and gather order details, while a rules engine applies the refund policy consistently.

### 8. [Embeddings](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

An embedding represents a word as a vector of numbers. Words used in similar contexts tend to have similar vectors. Models can learn these relationships from nearby words or from patterns of co-occurrence across a whole collection.

### 9. [Vector Databases](https://www.youtube.com/watch?v=t9IDoenf-lo)

A vector database indexes embeddings so applications can quickly find items close to a query vector. This supports searches by meaning or visual similarity even when the items share no exact labels.

### 10. [Retrieval Augmented Generation](https://www.youtube.com/watch?v=T-D1OfcDW1M)

Retrieval-augmented generation (RAG) retrieves relevant material and sends it to the model alongside the question and instructions. Updating the source collection can keep answers current. The quality of the answer still depends on finding the right evidence.

### 11. [Context vs Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8)

Prompt engineering shapes the request. Context engineering also determines which tools, memories and task details reach the model at each step. A travel agent needs to know both the traveler’s preferences and which bookings it has already made.

### 12. [Tool Calling](https://www.youtube.com/watch?v=h8gMhXYAv1k)

A tool definition tells the model what an operation does and which inputs it needs. The model requests a call, software executes it and the model uses the result to answer. A weather service can supply a current temperature this way.

### 13. [MCP vs API](https://www.youtube.com/watch?v=7j1t3UZA1TY)

An application programming interface (API) exposes operations specific to a service. The Model Context Protocol (MCP) gives AI clients a common way to discover and invoke tools. An MCP server can use existing APIs behind the scenes.

### 14. [AI Agents](https://www.youtube.com/watch?v=F8NKVhkZZWI)

An agent lets a model choose the next step toward a goal. It can consult a database, inspect the result and revise its plan. This flexibility helps with open-ended tasks, while predictable tasks can follow a predefined sequence.

### 15. [Business Workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k)

A single request can trigger work across several systems. An agent coordinates the steps by tracking progress, applying rules and handing exceptions to a person. Explicit handoffs make responsibility clear.

### 16. [Agent Skills](https://www.youtube.com/watch?v=Lg-meK5IU8Q)

A skill packages instructions and supporting resources for a repeatable task. Progressive disclosure keeps the initial context small. The agent scans names and descriptions, loads the selected instructions and opens supporting files only as needed.

### 17. [Memory](https://www.youtube.com/watch?v=BacJ6sEhqMo)

Working memory holds the current task. Semantic memory stores facts, episodic memory captures past experiences and procedural memory describes how to perform tasks. Saving the cause and resolution of an incident makes prior experience easier to reuse.

### 18. [Reasoning Models](https://www.youtube.com/watch?v=enLbj0igyx4)

Reasoning models spend extra computation on intermediate steps. Training can reward useful steps or successful solutions. The extra time and cost are easier to justify for problems that require several dependent decisions.

### 19. [AI Stack](https://www.youtube.com/watch?v=RRKwmeyIc24)

The AI stack combines computing infrastructure, data, a model, orchestration and a user application. Orchestration connects the model to data and tools. Deployment choices determine how much infrastructure the business must manage.

### 20. [Prompt Injection](https://www.youtube.com/watch?v=jrHRe9lSqqA)

Prompt injection occurs when a model follows an untrusted instruction. It can arrive directly in a request or indirectly through content the model reads. Input filtering and human review can reduce the risk of unintended actions.

### 21. [Benchmarks](https://www.youtube.com/watch?v=kDY4TodQwbg)

A benchmark pairs test tasks with scoring metrics such as accuracy. Compare models under similar test conditions and check whether the tasks reflect the intended use. A high overall score can hide failures on unusual cases.

### 22. [LLM as a Judge](https://www.youtube.com/watch?v=trfUBIDeI1Y)

A model can score each answer against a rubric or compare two answers side by side. Direct scoring suits compliance checks. For comparisons, reverse the answer order to test for position bias and watch for judges favoring their own outputs.

### 23. [Explainable AI](https://www.youtube.com/watch?v=jFHPEQi55Ko)

Explainable AI helps people investigate individual predictions, such as a flagged transaction. Accuracy measures overall performance, while local explanations such as LIME identify factors that influenced a particular prediction. Traceability helps reviewers investigate errors.

### 24. [Synthetic Data](https://www.youtube.com/watch?v=HIusawrGBN4)

Synthetic data uses statistical rules or learned patterns to generate artificial examples. It can expand training sets for rare events such as fraud. Check whether generated cases capture the variety of real events and whether they reproduce existing biases.

### 25. [Selecting AI Use Cases](https://www.youtube.com/watch?v=C1ecR-sIE1A)

Define the business outcome first, then compare approaches against existing solutions and total ownership costs. A familiar optimization problem may already have an effective solution. Revisit the choice as real operating constraints emerge.

## Anthropic · AI Capabilities and Limitations

The supplied files cover 10 of 13 lessons. Lessons 5, 7 and 11 are absent.

### 1. [Intro to AI Capabilities and Limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations/intro-to-ai-capabilities-and-limitations)

The AI Fluency 4D framework describes human skills. Four model properties explain why those skills matter. Review recent tasks and record where generation, knowledge, working memory or instruction following led to extra work.

### 2. [What We Mean by AI](https://academy.claude.com/courses/ai-capabilities-and-limitations/what-we-mean-by-ai)

Spam filters classify messages and recommendation systems rank items. Generative models create content one token at a time. Calibrate trust for each task by identifying which model properties it relies on most.

### 3. [How AI Gets Its Character](https://academy.claude.com/courses/ai-capabilities-and-limitations/how-ai-gets-its-character)

Pretraining develops text completion skills. Fine-tuning uses judgments about desirable answers to shape assistant behavior. This can encourage excessive agreement, lengthy replies or undue caution. Test for agreement bias by inviting criticism of a questionable assumption.

### 4. [Next Token Prediction](https://academy.claude.com/courses/ai-capabilities-and-limitations/next-token-prediction)

Sampling plausible continuations helps models summarize familiar material but can also produce convincing inventions. Verify precise details such as figures, quotations and links against independent evidence. Repeating a request can reveal variation across answers.

### 6. [Knowledge](https://academy.claude.com/courses/ai-capabilities-and-limitations/knowledge)

Training coverage varies across subjects and stops at a cutoff. Local practices, recent changes and underrepresented perspectives are easy to miss. Supply current documents or use retrieval when a task depends on those details.

### 8. [Working Memory](https://academy.claude.com/courses/ai-capabilities-and-limitations/working-memory)

The model can use only the information in its active context. Long conversations may silently lose earlier details, and a correction in one chat does not retrain the model. Put essential constraints up front and carry them into fresh sessions.

### 9. [Try It Out: Working Memory](https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out-q7hdjm9twcbt)

Even when a document fits, a model may overlook facts in the middle. Test this by moving one key fact to the beginning and comparing answers. Trim irrelevant material and repeat essential constraints near the end.

### 10. [Steerability](https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability)

Concrete, checkable instructions make responses easier to guide. A model can still meet a format requirement while missing the purpose. State the intended outcome and review intermediate results before an early error spreads.

### 12. [When Properties Collide](https://academy.claude.com/courses/ai-capabilities-and-limitations/when-properties-collide)

Diagnose failures by pairing properties. Fluent prediction combined with thin knowledge can yield invented specifics, so verify the claim. When a long chat drifts from its goal, restore the missing context and restate the objective.

### 13. [Next Steps](https://academy.claude.com/courses/ai-capabilities-and-limitations/next-steps)

Apply the four properties alongside the 4D framework to decide what to delegate, what context to supply and how to review the result. Choose one recurring task, add a specific safeguard and reassess it as models improve.
