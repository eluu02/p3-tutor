# Plan: context and memory in an agent

**Objective O3:** "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."
**Requested minutes:** 60
**Total word budget:** 9,000 visible words (150 per minute)
**The win:** Riley walks away able to sketch a one-page memory plan for the makerspace assistant: what stays in context at each step of a request, what is saved per student between visits, and how a question finds the right page of a long manual. Riley can also estimate roughly why a long request costs more than a short one.

Learner constraints that shape the plan (from MISSION.md, NOTES.md, PREFERENCES.md):
- Riley has met the agent loop (record 0002) and the model as text in, text out (record 0001), but cannot yet say what "token" or "context window" limit or why they affect cost.
- Budget is small, so every section ties back to cost per request.
- Explain simple first (at most 5 sentences), then detailed; one idea at a time; one to three worked examples for anything new.
- Examples come only from other fields of computer science (RAM and disk, caches, eviction policies, HTTP and sessions, databases and indexes, search, logs, version control). No ML algorithms or formulas. Embeddings appear only as "search by meaning", named in one sentence, with no mechanism.
- Out of scope: training, deployment and hosting, comparing vendors. Product names appear only inside quotations and are not taught.

## Sources

1. PRIMARY: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents - Anthropic Engineering, "Effective context engineering for AI agents": attention budget, context rot, just-in-time retrieval, compaction, structured note-taking, sub-agents.
2. https://platform.claude.com/docs/en/build-with-claude/context-windows - official docs: what the context window is, that every turn resends the history, what counts toward the window, compaction and tool-result clearing, and caching.
3. https://docs.langchain.com/oss/python/langgraph/persistence.md - framework docs: the split between thread-scoped checkpoints and a cross-thread store.
4. https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentrel03.html - AWS Well-Architected agentic AI lens: classify agent memory as short-term or long-term, and the failure when it is all in one tier.
5. https://www.anthropic.com/news/contextual-retrieval - Anthropic: when retrieval is needed, how chunks are searched, and its limits and cost.

## Required points

P1: The context window is all the text the model can look at when it writes a response, the output included. It is the model's working memory, not what it learned in training. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."

P2: The model keeps nothing between calls. Each step is a separate call, and the program makes the model "remember" by resending earlier turns and tool results as part of the next input. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Input phase: Contains all previous conversation history plus the current user message"
> "The input and output of turn 1 become part of the input of turn 2"

P3: Everything in the request counts toward the window, not just the chat: the system prompt, every message, tool results, tool definitions, and the model's output. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."

P4: Cost grows with the loop. Because each step resends the history, the early tokens are paid for again at every later step, so a request with many tool calls and big tool results costs far more than the sum of its parts looks. Caching changes what you pay for repeated tokens, not whether they fill the window. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "On models that keep previous thinking blocks, the kept blocks are then part of later requests’ input and are billed as input tokens, like the rest of the conversation history."
> "Cached prompt prefixes still occupy the context window: prompt caching changes what you pay for those tokens, not whether they count."

P5: More context is not automatically better. As the window fills, the model recalls less accurately (context rot), so the aim is the smallest set of useful tokens, not the biggest window. Misconception to name: "a bigger window means I can paste the whole manual in and be done". (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "the model’s ability to accurately recall information from that context decreases."
> "LLMs have an “attention budget” that they draw on when parsing large volumes of context."
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
(Corroborated in the docs: "more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*.")

P6: Between steps, the program decides what stays. Compaction summarizes a conversation near the limit and starts again from the summary; clearing old tool results is the lightest version. The trade-off is that a summary can drop a detail that later matters, so what to keep is a design choice. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents,"
> "The art of compaction lies in the selection of what to keep versus what to discard"
> "tool result clearing"

P7: Between sessions nothing is kept unless it is saved outside the context window. Frameworks separate short-term memory (state for one conversation thread) from long-term memory (a store shared across threads), and most applications need both. Misconception to name: "the assistant remembers students because the model remembers". (source: https://docs.langchain.com/oss/python/langgraph/persistence.md)
> "short-term, thread-scoped memory."
> "long-term, cross-thread memory."
> "a checkpointer tracks the current thread"
> "a store tracks durable information across threads"

P8: Notes are memory the agent writes down outside its context and reads back later. This gives persistent memory cheaply, but it only holds what was written, it must be loaded back (which spends tokens), and mixing it all in one pile lets stale scratch work sit beside stable facts and quietly lower quality, so notes should be classified (short-term scratch vs long-term facts). (sources: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents and https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentrel03.html)
> "the agent regularly writes notes persisted to memory outside of the context window."
> "This strategy provides persistent memory with minimal overhead."
> "Teams store all agent memory in a single undifferentiated tier, so retrieval returns stale intermediate reasoning alongside stable domain facts and degrades task quality silently."

P9: Retrieval means searching a large store (the manuals) at question time and putting only the best-matching pieces (chunks) into context. It is needed when the material does not fit the window, and is optional when it does: a knowledge base under about 200,000 tokens (about 500 pages) can go straight in the prompt. Search by meaning finds chunks whose sense matches the question. (source: https://www.anthropic.com/news/contextual-retrieval)
> "If your knowledge base is smaller than 200,000 tokens" (the page adds: about 500 pages, and then you can skip RAG)
> "For larger knowledge bases that don't fit within the context window, RAG is the typical solution."
> "the vector database is used to find the most relevant chunks based on semantic similarity to the query."

P10: Retrieval has limits and costs. A chunk cut out of a manual can lose what it refers to (which machine, which section), so it is found wrongly or misread; search by meaning can miss exact strings such as a machine model number or an error code, so exact-word search is combined with it; and preparing the chunks costs money up front. (source: https://www.anthropic.com/news/contextual-retrieval)
> "these traditional RAG systems have a significant limitation: they often destroy context."
> "While embedding models excel at capturing semantic relationships, they can miss crucial exact matches."
> "BM25 (Best Matching 25) is a ranking function that uses lexical matching to find precise word or phrase matches."
> "the one-time cost to generate contextualized chunks is $1.02 per million document tokens"

P11: Retrieval can happen up front or just in time. Pre-loading the relevant data is faster; letting the agent fetch what it needs while it works keeps context small but is slower, and a mix is common. Misconception to name: "retrieval always happens once, before the model starts". (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Rather than pre-processing all relevant data up front,"
> "runtime exploration is slower than retrieving pre-computed data."
> "retrieving some data up front for speed"

Deferred to the next lesson, not dropped: sub-agents with clean context windows ("specialized sub-agents can handle focused tasks with clean context windows.") belong to the multi-agent objective; the lesson names them in one line in the summary and links forward. Token pricing figures and model-specific window sizes are left out as product specifics.

## Sections

Total: 9,000 words. Every practice check is a `data-check` multiple-choice with feedback for each wrong option; none may be reused in the quiz.

### S0. Opening and warm-up (500 words)
- Points: none new (recall of records 0001 and 0002).
- Content: the title, the time, the win in one sentence, and the tie to the assistant (long manuals, remembering training status, small budget). Two recall questions with answers on demand: (a) what happens in each step of the agent loop; (b) who runs the tool, the model or the program (this brings back the quiz 0001 gap in NOTES.md).
- Example: the "Is the laser cutter free on Friday?" request from record 0002, reused as the running case through the whole lesson.
- Practice check: the two warm-up questions.

### S1. The context window is working memory, and the program resends it (1,100 words)
- Points: P1, P2, P3.
- Example: RAM versus disk (RAM is the fast, small space a program works in, and disk is the big store that lasts), and a stateless web request (the server forgets you unless the client sends the session back each time). Then the laser-cutter request drawn as a stack of inputs growing step by step, in an SVG figure.
- Practice check: given a four-step request, pick which of four things the model "remembers" at step 3 without the program resending it (the answer: nothing). Wrong options cover "its own earlier answer", "the tool result" and "the system prompt".

### S2. Why a long loop costs more: the history is paid for again each step (1,100 words)
- Points: P4.
- Example (worked, with invented round numbers marked as such): a 5-step manual question where the system prompt and tool definitions are 1,500 tokens, each tool result adds 2,000, and each step resends everything. Riley adds up the input tokens per step and sees the total is far more than the final window size. Analogy: a compiler that re-reads every earlier source file for every new line. The caching point goes in a margin note, as an optimization that changes the bill but not the window.
- Practice check: compute which of two designs is cheaper, one that returns a whole 30-page manual section from a tool and one that returns a 400-word passage, across 4 further steps.

### S3. A bigger window does not mean a better answer (800 words)
- Points: P5.
- Example: a CPU cache or working set that thrashes when it is too big to be useful (named as a loose analogy, with its limit stated), and searching a 10,000-line log by reading all of it versus filtering first. Misconception box: "just paste the entire manual in".
- Practice check: a team has a 400-page combined manual set that fits the window; pick the best reason to still not paste it all in every request (cost every step plus recall drop).

### S4. What stays between steps: trimming and summarizing (1,000 words)
- Points: P6.
- Example: eviction policies (keep the last N items versus keep what is still needed), and lossy compression as the cost of summarizing. Worked on the assistant: after a Friday booking is confirmed, the 2,000-token calendar dump is cleared and only "laser cutter booked Fri 14:00" stays.
- Practice check: choose what to keep, clear and summarize from a list of six items in a finished booking, with a reason for the one that is risky to drop (the student's confirmed slot).

### S5. What is kept between sessions: nothing, unless it is saved (900 words)
- Points: P7.
- Example: a session cookie versus a row in a database (the cookie dies with the browser session, the row lasts), and the thread versus store split, drawn as a figure with two boxes labelled "this conversation" and "all conversations". Riley places the assistant's data: current chat messages go in short-term, and each student's training status goes in a long-term store.
- Practice check: a student returns next week; pick which of four designs lets the assistant know their laser cutter training is done (the one that reads a store keyed by student), and why the one that "relies on the model" fails.

### S6. Notes as memory: write it down, then read it back (1,000 words)
- Points: P8.
- Example: a README or handoff file in a repo that a new teammate reads on day one, and a cache that goes stale when the source changes. The assistant case: a note such as "Sam: laser cutter training done, 3D printer not done" versus the authoritative training record. Teach the rule that facts that can change should be read from the real record by a tool at the time of use, with the note holding only what is cheap to be slightly out of date. This rule applies the staleness risk in the sources, and the lesson says so rather than citing it as a source claim. Name the one-pile failure from the AWS passage.
- Practice check: sort five candidate memories (student name, training status, the booking dialogue so far, a half-finished plan, a preferred machine) into context only, short-term, or long-term, with feedback per item.

### S7. Retrieval: finding the right page in a long manual (1,300 words)
- Points: P9, P10, P11.
- Example: `grep` across a folder versus a database index versus a search engine, which gives the idea of keyword match versus match by meaning without any model internals. Then a manual question on the assistant: "why does the laser cutter show error E21?" Riley sees that a meaning search may rank a generic "troubleshooting" chunk first, while an exact-string search finds "E21". The chunk "Set the power to 40%" with no machine name shows lost context. Then up front versus just in time: load the machine's safety summary at the start, and fetch other pages only when asked. Cost line: preparing chunks is a one-time cost, and the money saved comes from not resending the whole manual every step.
- Practice check: two questions. (1) The manuals total 150 pages: does retrieval have to be used? (No, under the stated threshold, though S2's cost argument still applies, so the answer must weigh both.) (2) Which kind of search fits a query that is a model number or error code.

### S8. Worked example, then practice: the assistant's memory plan (900 words)
- Points: P1 to P11 combined, applied.
- Worked example (about 450 words): step by step, a student asks to book the laser cutter after the training check. The plan lists what is in context at each step, what gets cleared, what is looked up in the store, what is retrieved from the manual and how, and a rough token total against a cost cap.
- Faded practice (about 450 words): the same sketch for a new request, "Can I use the vinyl cutter for a class project on Monday?", with the context list given, then the store and retrieval boxes half-filled, then the cost estimate left blank. The solution is on demand. Riley can also draft the reasoning they would give at the design review.
- Practice check: the faded task is the check.

### S9. Summary, own-words prompt, go further, closing (400 words)
- Points: recap of P1 to P11, with one line that points to the next lesson on workflows versus agents and on multi-agent work (sub-agents with clean contexts).
- Content: 3 to 5 line summary; the prompt "explain to a teammate why the assistant needs both a context plan and a saved store, in your own words"; the primary source (source 1) first, then sources 2 to 5; a community pointer (a forum for building agents with a high reputation, found by search when writing the lesson); the reminder to ask follow-up questions and to use `/quiz` when ready.
- Also: a cheat sheet in `cheatsheets/` with the table "where does each thing live" (context, thread state, store, notes, manual index) and the retrieval and cost checklist.
