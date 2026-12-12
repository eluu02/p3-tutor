# Plan: O3 context and memory

**Objective O3:** Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
**Requested minutes:** 10. **Total word budget:** 1,500 words (150 per minute, practice and captions included).
**The win:** Given one real makerspace request ("Can I use the laser cutter Thursday? What settings for 3 mm acrylic?"), Riley can sort every piece of information into three places: kept in the context window, retrieved from the manual only when needed, or saved as a note for the next visit. Riley can also say why each choice affects cost.

Learner fit (PREFERENCES.md): a simple 5-sentence-or-fewer explanation first, then the detailed one; one to three worked examples; analogies only from other CS fields (RAM vs disk, cache, database index, a stateless web server with a session store, log files). No ML algorithm or formula talk. Tone casual and direct. Riley knows the agent loop (record 0002) and that a model takes text in and writes text out (record 0001), but not tokens or the context window.

## Sources

1. PRIMARY: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (Anthropic Engineering, "Effective context engineering for AI agents": finite context, context rot, just-in-time retrieval, notes outside the window, compaction).
2. https://platform.claude.com/docs/en/build-with-claude/context-windows (official docs: what the context window is, what counts toward it, how turns accumulate, overflow, compaction, multisession tip).
3. https://www.anthropic.com/news/contextual-retrieval (Anthropic: why retrieval over chunks is used, how it works, how chunking loses context, when to skip retrieval, caching cost).

## Required points

P1: The context window is all the text the model can see when it writes a response, its working memory for this one request; it is not the training data and it is not a database. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."

P2: Everything the model is sent counts toward the window and is measured in tokens: the system prompt, every message, tool results, documents, the tool definitions and the model's own output. A token is a small piece of text, the unit the window limit and the bill are counted in. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too."

P3: Between steps, the context is carried forward by the program, not by the model: each step sends all earlier history plus the new result, so a long agent run (each tool result such as a manual page is appended) grows the window step by step, and every step pays again for the whole history. Analogy: a stateless web server that gets the whole session sent with each request. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "**Progressive token accumulation:** As the conversation advances through turns, each user message and assistant response accumulates within the context window, and previous turns are preserved completely."
> "**Input phase:** Contains all previous conversation history plus the current user message"

P4: Limit and trade-off: more context is not automatically better. Accuracy and recall degrade as it grows (context rot), so the aim is the smallest set of useful text, which also keeps cost down on a small budget. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; second passage from https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
Likely misconception to name: "a bigger window means I can paste the whole manual and never think about it."

P5: What happens when the window fills: an over-long request is rejected, and the standard fix is compaction, which summarizes a conversation near the limit and continues with the summary; old tool results can also be cleared. Compaction and clearing are choices about what to throw away. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "If the input alone already exceeds the model’s context window, the API returns a 400 `invalid_request_error` (“prompt is too long”) on every model."
> "Compaction automatically summarizes earlier parts of the conversation on the server, so the conversation can continue past the context window limit."
> (primary) "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents,"

P6: Retrieval as memory for long documents: instead of putting a whole manual in the window, keep lightweight pointers (manual name, section, page) or split the manual into chunks, and have a tool load only the relevant pieces into context at the moment they are needed. Analogy: a database index, or paging from disk into RAM. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "agents built with the “just in time” approach maintain lightweight identifiers"
> "use these references to dynamically load data into context at runtime using tools."
> (retrieval over chunks, https://www.anthropic.com/news/contextual-retrieval) "the vector database is used to find the most relevant chunks based on semantic similarity to the query."

P7: Retrieval limits and cost trade-off: chunking can strip the meaning around a passage (a chunk may not say which machine or which model it is about), so retrieval can return the wrong page; and retrieval is not always needed, because a small knowledge base can simply be sent whole, with prompt caching making that cheaper. Retrieval is a design choice made by size, not a default. (source: https://www.anthropic.com/news/contextual-retrieval)
> "These traditional RAG systems have a significant limitation: they often destroy context."
> "this chunk on its own doesn't specify which company it's referring to or the relevant time period."
> "If your knowledge base is smaller than 200,000 tokens"
> "reducing latency by > 2x and costs by up to 90%."
Also from the docs (caching does not shrink the window): "prompt caching changes what you pay for those tokens, not whether they count."

P8: Between sessions, nothing carries over by itself: each new session starts with an empty window. Anything the assistant must remember about a student (training status) has to be saved outside the window by the program and loaded back at the start of the next visit. Analogy: RAM is lost at power-off, so state is written to disk or a database. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The context window starts empty; each turn's blocks fill it from here down"

P9: Notes as memory: the agent writes short notes to storage outside the window as it works, then pulls the relevant ones back into the window later. Trade-offs: a note only helps if it is written, is short and findable, and is loaded when needed; every note loaded costs tokens again; so save facts that are small and stable (which trainings a student completed and on what date) and load only the student in front of you. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; tip from https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "the agent regularly writes notes persisted to memory outside of the context window."
> "These notes get pulled back into the context window at later times."
> "For agents that span multiple sessions, design your state artifacts so that context recovery is fast when a new session starts."

## Sections

Core vs next lesson: this lesson teaches the core of all nine points at concept level. Not covered (next lesson): writing the code to save and load notes, building a chunk index, picking chunk size, counting tokens in code, and tool-description writing (a later objective). Say so in the closing.

### S1. Opening and warm-up (150 words)
Points: none new (recall of record 0002 loop; frames the win and the mission tie: long manuals, remembering training status, small budget).
Example: none. Practice check: warm-up recall, answer on demand: "In the agent loop, what comes back after the model asks for an action, and where does it go?" (sets up that results go into the context).

### S2. The context window: what the model can see (300 words)
Points: P1, P2, P4.
Simple explanation first (at most 5 sentences): the model only knows what is in the text it is handed right now, like the variables currently in RAM; that handed text is the window, counted in tokens, and you pay per token.
Worked example 1: lay out one makerspace request's window as a labeled stack (system prompt, tool definitions, the question, a manual page returned by a tool, the answer) with rough token sizes marked as illustrative, showing the 3 mm acrylic question already uses space before the manual is touched. Include the misconception callout on "paste the whole manual" and context rot.
Practice check (data-check, multiple choice): which items count toward the window; the tempting wrong options are "only the student's message" and "only what the model writes".

### S3. Between steps: the history is re-sent (300 words)
Points: P3, P5.
Simple first: the model does not remember step 1 when it does step 2; the program sends everything again each time, like a stateless web server.
Worked example 2: the three-step run (check calendar, read manual page, book slot). Table of the window size at each step, each step re-sent in full (illustrative numbers), showing why a 50-page tool result paid at every later step blows up cost, and what compaction or clearing the old result does.
Practice check (data-check): a run's step 6 costs more than step 1 even though the question is short; choose why (history re-sent), with wrong options about "model gets slower at thinking" and "tool calls are priced higher".

### S4. Retrieval: finding the right page in a long manual (330 words)
Points: P6, P7.
Simple first: do not hand over the whole manual; keep an index and fetch only the pages the question needs, like a database index or loading a page from disk.
Worked example 3: the laser cutter manual question; show the two designs side by side (whole manual in window, or send it whole with caching if under about 200,000 tokens, vs search and load two chunks), with the cost and accuracy trade-off, then the failure case: a chunk reading "set power to 60%" with no machine name, retrieved for the wrong machine. Fix named: keep the manual and section name with each chunk (stated as a design idea, grounded in the chunk-loses-context passage).
Practice check (data-check): which situation justifies retrieval over sending the whole text; options equal length.
Misconception callout: "retrieval always finds the right page."

### S5. Between sessions: notes as memory (270 words)
Points: P8, P9.
Simple first: each visit starts with an empty window, so anything to remember must be written down outside it and read back, like saving state to disk or a database row.
Example (reuse the example 3 scenario to keep to three examples): Riley's student-status record, a small JSON dict like {"student": "...", "trainings": {"laser": "2026-10-03"}}, saved by the program when training is confirmed and loaded at the start of the student's next visit; show what is loaded (one student's record, not everyone's) and why (tokens, privacy not required but cost). Explain each line of the JSON in plain words, per PREFERENCES.
Practice check (faded, answer on demand): sort five items (student's training status, the laser manual, today's calendar result, the system prompt, the draft answer) into "window only", "retrieve when needed", "save between sessions".

### S6. Summary and go further (150 words)
Points: recap of P1 to P9 in three to five lines; own-words prompt: "explain to a teammate why the assistant does not paste the whole manual and how it remembers a student."
Go further: primary source (Anthropic Engineering post), then the context-windows docs and the Contextual Retrieval post. Closing reminder about asking questions in chat and `/quiz`; say the next lesson covers building the save/load and retrieval code.

Word budgets: S1 150 + S2 300 + S3 300 + S4 330 + S5 270 + S6 150 = 1,500.
