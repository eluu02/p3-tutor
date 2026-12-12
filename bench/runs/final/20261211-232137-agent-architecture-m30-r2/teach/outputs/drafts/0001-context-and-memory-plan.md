# Plan: lesson on context and memory (O3)

**Objective O3:** Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
**Requested minutes:** 30. **Total word budget:** 4,500 visible words (150 per minute).
**The win:** Riley can say what a token and the context window limit, why each loop step costs more than the last, and then decide for the makerspace assistant what stays in context, what is saved between sessions, and how it finds the right page in a long manual.

Learner fit (from MISSION, NOTES, PREFERENCES): Riley knows Python and the agent loop (record 0002), has heard "token" and "context window" but cannot say what they limit or why they affect cost, and has a small model budget. PREFERENCES asks for a short plain explanation first, then a detailed one; one idea at a time; one to three worked examples per new idea; examples from other areas of computer science (RAM versus disk, caches, database indexes, search), with no ML algorithms or formulas. Casual tone.

## Sources

1. PRIMARY: Anthropic Engineering, "Effective context engineering for AI agents" - https://anthropic.com/engineering/effective-context-engineering-for-ai-agents - context as a finite resource, context rot, just-in-time versus up-front retrieval, compaction, structured note-taking, hybrid strategy.
2. Claude Docs, "Context windows" - https://platform.claude.com/docs/en/build-with-claude/context-windows - what the window is, what counts toward it, how turns accumulate, context rot, compaction.
3. Claude Docs, "Pricing" - https://platform.claude.com/docs/en/about-claude/pricing - tokens, input versus output billing, tool tokens, prompt caching.
4. Anthropic, "Managing context on the Claude Developer Platform" - https://claude.com/blog/context-management (the old URL https://www.anthropic.com/news/context-management redirects here) - context editing and the client-side memory tool that persists across conversations.
5. Anthropic, "Introducing Contextual Retrieval" - https://www.anthropic.com/news/contextual-retrieval - chunk, embed, retrieve the most relevant chunks, and the limit that chunks lose context.

Note for the writer: source 3 lists prices that change often. Teach the billing rule, not a price. Use a clearly labelled "made-up round rate" in the cost example, and tell Riley to read the current rate from the pricing page. The model-size and caching-multiplier figures are version specifics the objective does not need.

## Required points

P1: A token is a piece of text (a word, part of a word, punctuation) that the model processes, and the number of tokens the same text makes depends on the model's tokenizer, the language and the kind of content; the context window is the limit on how many tokens the model can work with in one call. (source: https://platform.claude.com/docs/en/about-claude/pricing and https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Tokens are pieces of text that models process. How many tokens the same text produces depends on the model's tokenizer, the language, and the type of content."
> "Context refers to the set of tokens included when sampling from a large-language model (LLM)."

P2: The context window is the model's working memory for this one call, not its training knowledge: it holds everything the model can look at when it writes the answer, and the answer counts too. Misconception to name: "the model remembers things", or "the window is where the model's knowledge lives". (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."

P3: Everything the program sends counts toward the window, not just the student's question: the system prompt, every message, every tool result, the tool definitions, and the model's own output. For the assistant that means a manual page returned by a tool, and the descriptions of all its tools, take up room on every call. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too."

P4: Between steps, the model keeps nothing by itself: each step is a new call in which the program sends the whole history again (earlier messages, tool calls and tool results) plus the new item, so the context grows with every step of the loop. It links to quiz 0001's point that each step is a separate model call. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Progressive token accumulation: As the conversation advances through turns, each user message and assistant response accumulates within the context window, and previous turns are preserved completely."
> "Input phase: Contains all previous conversation history plus the current user message"

P5: Cost comes from tokens: each call is billed for the input tokens sent (all of the history, tool definitions and tool results) and the output tokens generated, so a loop that resends a growing context pays for the early material again at every step. This is why cost per request grows faster than the number of steps, and why a budget has to be set per request. Trade-off: prompt caching makes re-read input cheaper, but it changes what you pay, not whether the tokens count toward the window. (sources: https://platform.claude.com/docs/en/about-claude/pricing and https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "These token counts are added to your normal input and output tokens to calculate the total cost of a request."
> "Instead of reprocessing the same large system prompt, document, or conversation history on every request, the API reads from cache at a fraction of the standard input price."
> "Cached prompt prefixes still occupy the context window: [prompt caching] changes what you pay for those tokens, not whether they count."

P6: More context is not better context: as the window fills, the model's accuracy and recall fall ("context rot"), so context is a finite resource with diminishing returns and the goal is the smallest set of useful tokens, not the largest window. Misconception to name: "a huge window means we can paste in every manual." (sources: https://platform.claude.com/docs/en/build-with-claude/context-windows and https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> "LLMs have an “attention budget” that they draw on when parsing large volumes of context."

P7: What is kept inside a long run can be trimmed, with a cost: clearing stale tool results (for example old manual pages) or compacting (summarising a nearly full conversation and continuing from the summary) frees room, but compaction is lossy and can throw away a detail whose importance only shows up later. (sources: https://claude.com/blog/context-management and https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "automatically clears stale tool calls and results from within the context window."
> "overly aggressive compaction can result in the loss of subtle but critical context"
> "whose importance only becomes apparent later."

P8: Between sessions, nothing is kept unless the program saves it: when a new session starts the context is empty, so facts such as a student's training status must be stored outside the context window (a file or database that the developer's own code controls) and loaded back in when needed. The model does not hold this; the code does. (source: https://claude.com/blog/context-management and https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "enables Claude to store and consult information outside the context window."
> "a dedicated memory directory stored in your infrastructure that persists across conversations."
> "The memory tool operates entirely client-side through tool calls."
> "The context window starts empty; each turn's blocks fill it from here down" (from the docs' turn diagram, in https://platform.claude.com/docs/en/build-with-claude/context-windows)

P9: Notes are memory the agent writes for itself: it writes notes to storage outside the window as it works and pulls them back into the context later, so it can keep progress without carrying everything. Limits: a note only helps if it is written down and then read back, so loaded notes use tokens, and the agent has to choose what is worth saving. For the assistant, notes can hold a student's training status or the choices made so far in a booking. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes"
> "persisted to memory outside of the context window."
> "These notes get pulled back into the context window at later times."

P10: Retrieval is how an agent finds the right page in a long manual without loading the whole manual: the manuals are split into chunks, the chunks most relevant to the question are found, and only those are put into the context. Limit: a chunk cut from its manual can lose the context that says which machine or version it describes, so retrieval can miss or mislead. (source: https://www.anthropic.com/news/contextual-retrieval)
> "RAG is the typical solution" (the page's answer when the knowledge base is too large for the prompt)
> "most relevant chunks based on semantic similarity to the query"
> "traditional RAG solutions remove context when encoding information"

P11: Retrieval can happen up front (fetch before the model starts) or just in time (the agent keeps light references, such as file paths or page identifiers, and loads content with a tool when it needs it). Up front is faster; just in time loads only what is needed but is slower and can waste context if the agent uses its tools badly; many designs mix the two. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Rather than pre-processing all relevant data up front"
> "maintain lightweight identifiers (file paths, stored queries, web links, etc.)"
> "runtime exploration is slower than retrieving pre-computed data."
> "Without proper guidance, an agent can waste context by misusing tools."
> "the most effective agents might employ a hybrid strategy, retrieving some data up front for speed"

## Sections

Total: 4,500 words.

**S0. Opening and warm-up (300 words).** Teaches no new point. The win in one sentence, why it matters (the assistant must answer from long manuals, remember training status, and stay in budget), and two recall questions from record 0002 (what the loop repeats until, and what the model gets back after a tool call). Answers on demand. Example: none. Practice check: the two warm-up questions.

**S1. What a token is and what the window limits (600 words).** Points P1, P2, P3. Short simple explanation first (the window is the desk the model works at for one call, and tokens are what takes up the desk), then the detail. Example: an analogy from computing, RAM versus disk, applied to one assistant call, with a table listing what is on the desk for the question "How do I set up the laser cutter?" (system prompt, tool definitions, the student's message, a returned manual page, the answer). Figure: a stacked bar of one request's parts. Misconception box: "the model remembers" and "the window is its knowledge". Practice check (data-check, multiple choice): given a list of items in one assistant call, which ones count toward the window (the tool definitions are the tempting miss).

**S2. Between steps: the history is resent and cost grows (750 words).** Points P4, P5. Short explanation (each step is a fresh call that carries the whole history, so step 5 pays again for steps 1 to 4), then the detail on input and output billing and the one-line trade-off for caching. Worked example, 1 of 2: trace a 4-step loop for "Book the laser cutter for Friday" with made-up token counts per step, show the input size at each step growing and add them up (labelled made-up round rate; tell Riley to check the current rate on the pricing page). Figure: a bar per step showing the growing context. Misconception box: "cost is the length of my question plus the answer." Practice check (data-check): a new tool result of a 6,000-token manual page lands at step 2 of 6; which statement about total cost is right (it is paid as input at each later step, not once).

**S3. Bigger is not better: rot, clearing and compaction (550 words).** Points P6, P7. Short explanation, then the detail. Example: a cache or a log analogy from computing: the more you keep, the slower and noisier the lookup, so you evict. Apply to the assistant: after the manual page for step 2 has been used, clear it. Trade-off stated plainly: compaction is lossy. Misconception box: "a huge window means we can paste in every manual." Practice check (data-check): which of three plans for a long conversation risks losing a detail that matters later (the summary plan, with the reason).

**S4. Between sessions: memory lives outside the window (700 words).** Points P8, P9. Short explanation (the next visit starts with an empty desk, so what must last has to be written somewhere and loaded back), then the detail: what to save (training status per student, with a date), what not to save (whole transcripts), who controls it (the team's own code and storage), and the cost of loading notes (they use tokens at the start of every session). Example, 1 of 2: a student's training record as a small JSON file, which Riley can read from their Python skills: the assistant loads it at session start, adds a line when a student passes the laser-cutter training, and saves it. Contrast with a plain database lookup; point out which part is a fixed lookup by the program and which is the agent writing a note. Figure: two sessions side by side with a store between them. Practice check (data-check): which fact belongs in saved memory and which does not (a student's passed training versus the words of last Tuesday's chat).

**S5. Retrieval and finding the right page in a long manual (700 words).** Points P10, P11. Short explanation (do not load the whole manual; look up the few pages that matter, like using a database index instead of reading the whole table), then the detail on chunks and relevance, the up-front versus just-in-time choice, and the limit that chunks can lose which machine they belong to. Example, 1 of 2: question "What blade speed for acrylic on the band saw?" with three candidate chunks from two machines' manuals, showing the right chunk and a look-alike chunk from the wrong machine, and a fix (keep the machine name with each chunk). Example, 2 of 2: the same request done up front versus just in time, with a time and token comparison in words. Practice check (data-check): choose the design for a given case (a short fixed safety sheet every student needs, versus 40 long manuals).

**S6. Worked example, then a faded design task (600 words).** Points P1 to P11 applied together (no new point). Worked example, 3 of 3 for the lesson: design the context and memory for the request "Can I use the laser cutter Friday?" for a student with partial training: what is in the system prompt, which tool results are kept or cleared, what is read from the saved record, what is retrieved from the manual, what is written back, and the rough token tally at each step. Then a faded task for the band saw booking, where Riley fills in the blanks for the later steps and the tally; solution on demand. Practice check: the faded task.

**S7. Summary, self-explanation and where to go next (300 words).** Three to five lines on the key ideas, a prompt for Riley to explain in their own words why the assistant's cost per request grows with each step and what they would save between sessions, a note on what the next lesson covers (tool descriptions, or workflows versus agents, per the mission's order), then Go further with the primary source and the other cited sources, and the reminder to ask questions in chat and to ask for a quiz with `/quiz`. Practice check: the self-explanation prompt.

Section budgets add up: 300 + 600 + 750 + 550 + 700 + 700 + 600 + 300 = 4,500.

**Left for later lessons (not dropped):** prompt-caching mechanics and prices, embeddings and vector search in depth, how to evaluate retrieval quality, and how to write tool descriptions.

**Community (Wisdom section):** the writer should point Riley to a community for testing the skill, found by search; none is chosen here.
