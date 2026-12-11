# Plan 0001: context and memory in an agent

**Objective O3:** Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
**Requested minutes:** 30. **Total word budget:** 4,500 (150 words per minute, everything visible counted).
**Tangible win:** Riley can sketch, for the makerspace assistant, three boxes (what stays in context, what is saved between visits, what is fetched from the manuals on demand), say why each item goes in its box, and say what each choice costs in tokens.

Learner notes that shape the plan (from MISSION.md, NOTES.md, PREFERENCES.md):
- Riley knows the agent loop (record 0002) and that a model writes text one token at a time (record 0001). Riley has heard "token" and "context window" but cannot say what they limit or why they affect cost. Riley has not met memory or retrieval.
- Mission skill: "decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual", on a small model budget.
- Preferences: each new idea gets a short, simple explanation first (at most 5 sentences, little jargon), then a detailed one (at most 15 sentences); one idea at a time; 1 to 3 worked examples per new idea; examples from other CS fields (RAM and disk, caches, web sessions and cookies, database indexes, git, compilers), no specific ML algorithms or formulas; casual, direct tone.
- Warm-up recall questions should come from records 0001 and 0002 (the loop: model asks, program runs the tool, result returns; every step is a separate model call).

## Sources

1. PRIMARY. https://anthropic.com/engineering/effective-context-engineering-for-ai-agents ("Effective context engineering for AI agents", Anthropic Engineering). Covers context as a finite resource, context rot, the loop generating more data, compaction, just-in-time retrieval, structured note-taking, the speed trade-off and the hybrid strategy.
2. https://platform.claude.com/docs/en/build-with-claude/context-windows (Anthropic API docs, "Context windows"). Covers the definition of the context window, what counts toward it, and how each turn's input contains all earlier turns.
3. https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentcost03.html (AWS Well-Architected agentic AI lens, "Agent memory and state cost management"). Covers the cost of resending full history, selective retrieval, pruning, and memory lifecycle.
4. https://www.elastic.co/search-labs/blog/agentic-memory-management-elasticsearch (Elastic Search Labs). Covers short-term (session-scoped) versus long-term (cross-session) memory and retrieval of long-term memory into the prompt. Vendor blog, so use it only for the definitions.

Note for the writer: passages below are quoted as the fetch returned them, some are fragments. Source 2's page also names specific products and model versions; leave those out. Do not state a token-to-word ratio or prices; no source read gives a dependable one, and the lesson should tell Riley to read the token counts the API reports.

## Required points

P1: The context window is all the text the model can look at when it writes a reply, its working memory for this one call; it is not the huge body of training data. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."

P2: It is measured in tokens (small pieces of text), and everything the model is sent counts toward it: the system prompt, every message, tool results, documents and tool definitions, plus the reply. So a pasted manual page or a verbose tool result uses the same limited space as the student's question. Limit: the window is a hard cap; going over fails or cuts off the reply. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too."
> "If the input alone already exceeds the model’s context window, the API returns a 400 `invalid_request_error` (“prompt is too long”) on every model."

P3: The model itself keeps nothing between calls. Each step of the loop is a new call, and the program must send the earlier conversation, including tool results, again as input. What the assistant "remembers" within a conversation is just what the program chooses to re-send. Misconception: "the model remembers the chat on its own." (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Input phase: Contains all previous conversation history plus the current user message"
> "Output phase: Generates a text response that becomes part of the input for the next turn"
> "Progressive token accumulation: As the conversation advances through turns, each user message and assistant response accumulates within the context window, and previous turns are preserved completely."

P4: Cost follows context size: sending the full history on every call makes the tokens paid per call grow as the session grows, and long sessions drift toward overflow. For a small budget, what you leave in the context at each step is a cost decision, and the agent loop (many calls per request) multiplies it. Limit: trimming saves money but can drop something the model needs later. (source: https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentcost03.html)
> "Full conversation history is injected into every invocation, causing token cost to grow linearly with session length and pushing long sessions toward context overflow."
> "Retrieval is selective rather than bulk, so the tokens spent per reasoning step reflect the context that actually matters to the current task."

P5: A bigger window is not a fix for everything: as the context fills, the model recalls less accurately ("context rot"), so context is a finite resource where each extra token has diminishing returns. The goal is the smallest set of useful tokens, not the most tokens. Misconception: "just paste the whole manual into the context." (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> "LLMs have an “attention budget” that they draw on when parsing large volumes of context."
> "Every new token introduced depletes this budget by some amount"
> (second source, same claim) "more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*." (https://platform.claude.com/docs/en/build-with-claude/context-windows)

P6: Because the loop keeps adding data every turn, what is in the context must be cleaned up over time. Compaction summarizes a conversation near the limit and starts a fresh window with the summary. Limit: a summary can drop a detail that mattered later, so the skill lies in choosing what to keep. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "An agent running in a loop generates more and more data that could be relevant for the next turn of inference"
> "this information must be cyclically refined."
> "Compaction is the practice of taking a conversation nearing the context window limit"
> "summarizing its contents, and reinitiating a new context window with the summary."
> "The art of compaction lies in the selection of what to keep versus what to discard"

P7: Memory within a session and memory across sessions are different things. Short-term memory is the session's context and is cleared when the session ends. Long-term memory persists across sessions, lives outside the context window, and is not put in every prompt. So a student's training status from last visit is lost unless the program saved it somewhere. (source: https://www.elastic.co/search-labs/blog/agentic-memory-management-elasticsearch)
> short-term memory "is session-scoped" and "exists within a single conversation or task and is reset or cleared when that session ends."
> Long-term memory "refers to information that persists across conversations or sessions."
> "long-term memory isn't automatically included in every prompt."

P8: Notes are the simplest long-term memory: the agent (or program) writes short notes to storage outside the context window and pulls the relevant ones back in later, for example the student's training status loaded at the start of a visit. Limits: the notes must be written, kept small and pulled back in or they do not help, and anything loaded costs tokens; stored notes need a lifecycle or they grow without bound. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory"
> "These notes get pulled back into the context window at later times."
> (limit, from https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentcost03.html) "Session state and durable memory accumulate without a defined lifecycle, leaving storage to grow indefinitely until a cost review forces reactive cleanup."

P9: Retrieval finds the right piece of a large store (a long manual) and puts only that piece into the context, instead of loading everything. Two styles: retrieve ahead of time, or keep lightweight pointers (file paths, stored queries, links) and let the agent load pages with tools when needed. Retrieval is also how stored notes come back in. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "agents built with the “just in time” approach maintain lightweight identifiers (file paths, stored queries, web links, etc.)"
> "use these references to dynamically load data into context at runtime using tools."
> (from Elastic) the LLM "performs semantic retrieval against Elasticsearch and injects the most relevant results into the prompt as context."

P10: Retrieval has trade-offs. Looking things up at runtime is slower than pre-computed data, and an agent without guidance can waste context on dead ends; coarse retrieval returns large, low-relevance text that costs tokens and hurts answers; the best design is often a hybrid (some data up front, the rest on demand), and the right balance depends on the task. Misconception: "retrieval always finds the right page." (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data."
> "Without proper guidance, an agent can waste context by misusing tools, chasing dead-ends"
> "the most effective agents might employ a hybrid strategy, retrieving some data up front for speed"
> "The decision boundary for the ‘right’ level of autonomy depends on the task."
> (from AWS) "Retrieval is coarse and indiscriminate, returning large, low-relevance context when a smaller, relevance-scored result set would preserve reasoning quality at a fraction of the cost."

## Sections

Total: 4,500 words. Every section follows the preferences: a short simple explanation (at most 5 sentences), then a detailed one (at most 15 sentences), then the example(s), then a "Check yourself" practice item built as the template's `data-check` block (answer hidden until a pick). Quiz items must be new; do not reuse these checks.

### S0. Opening and warm-up (300 words) - no new points
- The win, the time, and the tie to the mission (assistant answers from long manuals, remembers training status, small budget).
- Warm-up recall (answers on demand), from records 0001 and 0002: (a) in the loop, who runs the tool, the model or the program; (b) a model writes its reply one token at a time, so what does it need as input each time? The second question sets up P3.
- Example: none. Practice check: the two warm-up questions.

### S1. The context window and tokens (700 words) - P1, P2
- Short version: the window is the model's desk for one call, and everything on the desk is counted in tokens.
- Example 1 (other CS field): RAM versus disk. The program can only compute on what is loaded in RAM, however big the disk is; the window is RAM, the training and the manuals are disk.
- Example 2: the makerspace assistant's one call, with a list of what sits in the window (system prompt, tool definitions, the question, tool results, the reply) and a figure showing the window as a stack of labeled blocks of different sizes.
- Practice check: given a list of five items in a call (including a tool result containing a manual page), pick which ones count toward the window (all of them); feedback explains why the tool result and the tool definitions count.

### S2. What is kept between steps, and what it costs (700 words) - P3, P4
- Short version: the model forgets everything after each call; the program re-sends the history each step, and you pay for it each time.
- Example 1 (other CS field): a stateless web server and a login cookie; the server forgets each request, so the browser sends the session along every time. Likewise the program re-sends the history.
- Example 2: a three-step laser-cutter booking request, with a table of tokens sent at each step growing as tool results are added (use made-up round numbers, labeled as illustrative; do not give prices).
- Misconception box: "the model remembers the chat by itself."
- Practice check: a request takes 6 loop steps; which choice cuts cost most without losing the answer (drop a 3,000-token tool result the model has already used, versus other options); feedback names the trade-off in P4.

### S3. When the context fills: rot and compaction (650 words) - P5, P6
- Short version: more context is not better context; keep the useful tokens and summarize the rest.
- Example 1 (other CS field): a cache or a browser with 200 tabs; more open does not mean faster, and you close what you no longer need. Or a code review of a 5,000-line diff, where reviewers miss things.
- Example 2: compacting a long booking chat into a summary, showing one detail a bad summary loses (the student said "Friday only") and a good one keeps.
- Misconception box: "just paste the whole manual into the context."
- Practice check: pick what to keep versus drop when compacting a conversation, with feedback on the risk of dropping a constraint.

### S4. Between sessions: notes as memory (700 words) - P7, P8
- Short version: when a visit ends the context is gone; to remember a student, the program must save a note and load it next time.
- Example 1 (other CS field): a program's variables disappear when it exits, while a file or database row persists; a git commit message as a note to your future self.
- Example 2: the training-status note for one student, shown as a small JSON record (for example fields for laser cutter and 3D printer sign-offs and the date), with plain-English line-by-line explanation, loaded at the start of the next visit and updated at the end.
- Limits: what to save (a few facts, not whole chats), who writes it (the program versus the model), stale notes, and lifecycle (delete old ones).
- Practice check: sort five facts into "keep in this visit only", "save between visits" or "do not store"; feedback gives the reason for each.

### S5. Retrieval: finding the right page in a long manual (750 words) - P9, P10
- Short version: do not load the whole manual; look up the part you need and put only that in the context.
- Example 1 (other CS field): a database index or a book index; you jump to the page instead of reading the book. No algorithm detail.
- Example 2: the two styles on one question ("What speed do I set for 3 mm acrylic on the laser?"): pre-retrieved passages versus the agent holding a list of manual section links and calling a "load section" tool. Show a comparison table (speed, token cost, risk of dead ends, setup effort).
- Example 3: the hybrid for the assistant (the short safety rules always loaded, the rest on demand).
- Misconception box: "retrieval always finds the right page"; show a wrong-page case and what happens.
- Practice check: choose the style for three kinds of assistant data (safety rules, a 200-page manual, last visit's training note) and give the reason.

### S6. Worked example, then faded practice (450 words) - P1 to P10 applied
- Worked example: the three-box sketch for one student request ("I'm back for my second visit; can I use the laser cutter Friday, and what is the focus setting?"): which items sit in the context, which are saved, which are fetched, and the token cost of each choice, step by step.
- Faded practice: a similar request for the 3D printer with steps blanked out for Riley to fill; solution on demand.

### S7. Summary, self-explanation and go-further (250 words) - no new points
- Three to five lines recapping the three boxes and the cost rule; a prompt to explain in their own words why the model re-reads the history on every step; what the next lesson covers (what is left over: tool descriptions or workflow versus agent, per the mission); the primary source and two to four other sources; the closing reminder to ask questions and use `/quiz`.
- Community (Wisdom): the writer picks one found by search, or omits it if none is verified.

Section budgets: 300 + 700 + 700 + 650 + 700 + 750 + 450 + 250 = 4,500.

Scope note: nothing in O3 is deferred. Left out on purpose as unneeded for O3: how retrieval ranks passages (embeddings and vector search are an implementation detail the objective does not need; mention "search that finds relevant passages" only), prompt caching, thinking tokens, product-specific memory tools and model sizes.
