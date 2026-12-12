# Plan 0001: Context and memory in an agent

**Objective O3:** Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
**Requested minutes:** 60. **Total word budget:** 9,000 visible words (150 per minute).
**Learner:** Riley, senior design team, makerspace assistant (answers from long machine manuals, books equipment, must remember each student's training status between visits, small model budget). Knows the agent loop (record 0002). Does not know tokens or the context window.
**Tangible win:** Riley can take the makerspace assistant and sort every piece of information into one of three places (kept in context, saved between sessions, or retrieved on demand), and defend each choice with a reason about cost, accuracy and what survives a restart.

**Style notes for the teach skill (from PREFERENCES.md):** each section opens with a short, simple, jargon-light explanation (at most five sentences), then the detailed explanation (at most fifteen sentences), then one to three worked examples. Analogies come from other fields of computer science (RAM and disk, caches, databases, indexes, log compaction), kept at the big-picture level; no ML algorithms or formulas. Casual, direct tone. Any token or dollar figures in the worked examples must be labelled as made-up round numbers, because the sources give no price for the sponsor's model.

## Sources

1. PRIMARY: Anthropic Engineering, "Effective context engineering for AI agents" - https://anthropic.com/engineering/effective-context-engineering-for-ai-agents - attention budget, context rot, just-in-time retrieval, compaction, note-taking, trade-offs.
2. Claude Platform Docs, "Context windows" - https://platform.claude.com/docs/en/build-with-claude/context-windows - what the window is, what counts toward it, how history accumulates each turn, compaction, overflow.
3. Claude Platform Docs, "Memory tool" - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool - memory across sessions is files your application stores; limits and safeguards.
4. Claude Platform Docs, "Glossary" - https://platform.claude.com/docs/en/about-claude/glossary - tokens, context window, RAG.

Notes: sources 2 to 4 are one vendor's docs, so the lesson must teach the ideas generally and not name product models or versions (the mission rules out comparing companies and products).
The fetch tool returned the engineering post only as short verbatim fragments, so its quotes below are fragments; the writer should open the page to cite in context.

## Required points

P1: A token is the small chunk of text (a word, part of a word, a character) that a model reads and writes; the window and the bill are both counted in tokens, not words or pages. (source: https://platform.claude.com/docs/en/about-claude/glossary)
> "Tokens are the smallest individual units of a language model, and can correspond to words, subwords, characters, or even bytes (in the case of Unicode)."
> "For Claude, the number of characters a token represents depends on the model and the language."

P2: The context window is everything the model can see when it writes one response, input plus its own output; it is the model's working memory, not what it learned in training. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."

P3: Between steps, the model keeps nothing by itself: the program resends the whole history (goal, earlier tool calls, tool results) on every model call, so the "memory" within a task is just the list the program builds and passes in. Limit: the window is finite, and going over it fails or cuts off the answer. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Input phase: Contains all previous conversation history plus the current user message"
> "Progressive token accumulation: As the conversation advances through turns, each user message and assistant response accumulates within the context window, and previous turns are preserved completely."
> "If the input alone already exceeds the model’s context window, the API returns a 400 `invalid_request_error` (“prompt is too long”) on every model."

P4: Cost follows tokens, and because history is resent, every step of a loop pays again for everything already in context; a long tool result costs on every later step, not once. Limit: caching changes the price of repeated tokens but not whether they take up the window. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "the kept blocks are then part of later requests’ input and are billed as input tokens, like the rest of the conversation history."
> "Cached prompt prefixes still occupy the context window: prompt caching changes what you pay for those tokens, not whether they count."

P5: Bigger is not automatically better: as the context fills, the model recalls it less accurately (context rot), so what you put in matters as much as how much fits. Misconception to name: "a huge window means we can paste in whole manuals and be done." (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents, and https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> "LLMs have an “attention budget” that they draw on when parsing large volumes of context."
> "Every new token introduced depletes this budget by some amount."
> "the model's ability to accurately recall information from that context decreases"
> "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*. This makes curating what’s in context just as important as how much space is available."

P6: Within one long session you keep the window under control by clearing old tool results or by compaction (summarising the conversation and starting a fresh window with the summary). Limit: compaction is lossy and can drop a detail that matters later. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Compaction is the practice of taking a conversation nearing the context window limit,"
> "overly aggressive compaction can result in the loss of subtle but critical context"
> Context windows doc: "Tool result clearing: Clear old tool results in agentic workflows" (https://platform.claude.com/docs/en/build-with-claude/context-windows)

P7: Between sessions the model remembers nothing; anything that must survive (such as a student's training status) has to be written to storage that the application owns, and read back at the start of the next session. The model only asks for reads and writes; the program carries them out. (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
> "The memory tool lets Claude store and retrieve information across conversations in a directory of memory files. Claude can create, read, update, and delete files that persist between sessions, building up knowledge over time without keeping everything in the context window."
> "The memory tool operates client-side: Claude requests file operations, and your application runs them. You control where and how the data is stored through your own infrastructure."
> "The `/memories` path is a prefix that your handler maps onto real storage, such as a per-user directory or keys in a database."

P8: Notes are memory written on purpose: the agent (or the program) saves short, structured facts outside the window and reads back only what the current task needs, which keeps the window small and makes long work resumable. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "the agent regularly writes notes persisted to memory outside of the context window."
> "Like Claude Code creating a to-do list, or your custom agent maintaining a NOTES.md file"
> Memory tool doc: "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand. This keeps the active context focused on the current task" (https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)

P9: Limits and costs of saved memory: it can go stale or grow without bound, it can hold private data, and the program must protect it. For Riley: cap file sizes, expire old entries, keep it per student, validate paths, and never rely on the model alone to decide privacy. Memory the model wrote is only as accurate as what it chose to write. (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
> "Track memory file sizes and cap how large a file can grow."
> "Periodically delete memory files that haven’t been accessed in a long time."
> "Claude usually refuses to write sensitive information to memory files. For stronger guarantees, add validation that strips sensitive data before your handler writes the file."
> "Your application runs every file operation Claude requests, so these safeguards are your responsibility:"

P10: Retrieval (RAG) finds the few relevant passages in a large store at query time and puts only those into the context, so a long manual does not have to be loaded whole; it grounds answers in the source and can cite it. Limit: it is only as good as the knowledge base and the lookup; if the wrong passage is fetched, the model answers from the wrong page. (source: https://platform.claude.com/docs/en/about-claude/glossary)
> "In RAG, a language model is augmented with an external knowledge base or a set of documents that is passed into the context window. The data is retrieved at runtime when a query is sent to the model, although the model itself does not necessarily retrieve the data (but can with tool use and a retrieval function)."
> "RAG can be particularly useful for tasks that require up-to-date information, domain-specific knowledge, or explicit citation of sources. However, the effectiveness of RAG depends on the quality and relevance of the external knowledge base and the knowledge that is retrieved at runtime."

P11: Two ways to get information in: load it up front (fast, but fills the window and risks rot) or keep light references and fetch on demand with tools ("just in time"); the second is cheaper in context and lets the agent narrow down step by step, but it is slower and the agent can waste steps on dead ends. For a manual: keep a table of contents or page index in context and fetch the one section needed. (source: https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "maintain lightweight identifiers (file paths, stored queries, web links, etc.)"
> "use these references to dynamically load data into context at runtime using tools."
> "Letting agents navigate and retrieve data autonomously also enables progressive disclosure."
> "runtime exploration is slower than retrieving pre-computed data."
> "an agent can waste context by misusing tools, chasing dead-ends"

P12: Three kinds of memory, three homes, one decision rule: what the model needs for this step lives in the context; what must outlive the session lives in storage the app owns; what is large and only sometimes needed lives in a searchable store and is retrieved. Do not mix them up: the window is not storage, and retrieval is not memory of the student. Misconception to name: "the assistant remembers the student because the chat is long." (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool, with the P2, P7, P10 passages)
> "compaction keeps the active context small without client-side bookkeeping, and memory preserves the information that must survive summarization."
> "Memory lives entirely in your application."

## Sections

Analogy map for the teach skill (big picture only): context window = RAM (fast, small, wiped on restart); saved notes = disk or database; retrieval = an index lookup instead of a full table scan; compaction = log compaction or lossy compression; just-in-time loading = lazy versus eager loading; resending history = a stateless web server that gets the full session in every request. Say each analogy's limit in one line (for example, RAM does not get worse at reading as it fills; a context window does).

### S0. Opening and warm-up (600 words)
Points: none new. Win statement; tie to the mission criterion "decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual"; two recall questions from record 0002 (answers on demand): who runs a tool, and is each step a separate model call. Preview of the three places (context, saved, retrieved).
Practice check: the two warm-up recalls.

### S1. Tokens: the unit of everything (800 words)
Points: P1.
Example: the line "Is the laser cutter free on Friday?" and one manual page, each shown split into rough chunks, with a rough token count labelled an estimate. One-line analogy: tokens are like bytes for text, the unit memory and bills are counted in.
Practice check: `data-check`: which of these is counted in tokens (the question, the tool result, the system prompt, all of them).

### S2. The context window: the model's working memory (1,000 words)
Points: P2.
Example: draw the window as a box holding system prompt, tool descriptions, the student's question, tool results and the answer, for the Friday laser-cutter request. Analogy: RAM versus disk.
Practice check: `data-check` on what is and is not in the window (a student's last visit is not, unless the program puts it there).
Misconception placed here: "the model learned the manuals, so it knows them" (training data versus working memory).

### S3. Between steps: the history is resent, and every resend costs (1,100 words)
Points: P3, P4.
Example (worked, with made-up round numbers labelled as such): a three-step booking loop where one 5,000-token manual section sits in the history; count it at steps 2, 3 and 4 and compare total input tokens with a version that drops it after use. Analogy: a stateless server that gets the whole session in each request.
Practice check: `data-check`: predict which change cuts the cost most (shorter answer, dropping the old tool result, a shorter system prompt, fewer steps), in a made-up scenario.
Also states the overflow limit in one sentence.

### S4. Context rot: more is not better (800 words)
Points: P5.
Example: the assistant is given the whole 300-page laser cutter manual versus the two pages on focus settings; which is more likely to give the right focus setting and why. Analogy: a cache or working set that stays useful only when small; say where it breaks (a cache does not misread what it holds).
Practice check: `data-check` on the "huge window" misconception, with the wrong option made tempting.
Misconception placed here: "a bigger window means we can skip design."

### S5. Keeping one long session under control (900 words)
Points: P6.
Example: a 40-step session helping a student plan a project; show clearing old tool results, then compaction to a summary, and a detail (the student said the machine badge expires Friday) that a careless summary loses. Analogy: log compaction and lossy compression.
Practice check: `data-check`: which fact is safest to leave to a summary and which must be saved or kept verbatim.

### S6. Between sessions: the model remembers nothing, the program does (1,000 words)
Points: P7.
Example: trace a student returning a week later: session 1 ends, the window is gone, session 2 starts empty, the program reads the student's record and puts one line into the context. Include a small Python sketch (a dict or JSON file keyed by student id, read at the start, written at the end) that Riley can read with what they already know, every line explained. Analogy: session state in a database versus process memory.
Practice check: `data-check`: where "Riley completed laser cutter training on March 3" must live to be there next week.

### S7. Notes as memory, and what they cost (900 words)
Points: P8, P9.
Example: two designs for the training status: (a) the model writes free-text notes per student; (b) the program writes a structured record after a check-in and the model only reads it. Compare on staleness, privacy, size, and who is trusted. Analogy: a database table with a schema versus a free-text log.
Practice check: `data-check` on which safeguard stops one student reading another's record (per-student storage and path checks in the program, not a polite instruction to the model).
Misconception placed here: "the model decides what is private" (the doc says the application is responsible).

### S8. Retrieval: finding the right page in a long manual (1,100 words)
Points: P10, P11.
Example: the question "What is the max material thickness on the laser cutter?" asked of a 300-page manual set: (a) load everything, (b) retrieve the top few passages by search, (c) keep a table of contents in context and let the agent open the right section by tool; compare tokens, speed, and the failure of each (wrong passage fetched, slow extra steps). Analogy: an index lookup versus a full table scan; eager versus lazy loading.
Practice check: `data-check`: what happens when retrieval returns the page for the wrong machine, and what the assistant should do about it.
Misconception placed here: "retrieval is the same thing as memory of the student."

### S9. Worked example and faded practice: sort the assistant's information (600 words)
Points: P12 (all earlier points applied).
Worked example: sort five items into context, saved or retrieved, with a reason for each: the system prompt and tool descriptions, today's question, the student's training status, the laser cutter manual, last week's booking chat. Faded practice: Riley sorts five new items (a student's skill-level notes, the calendar results for Friday, the 3D printer manual, the safety rules, the student's name) with the reasons faded out; solution on demand.
Practice check: the faded task itself.

### S10. Summary, explain-it-back, go further (200 words)
Points: recaps P1 to P12 in three to five lines; a prompt to explain in their own words to a teammate why the assistant should not paste the manual into every request; the primary source (source 1), the other cited sources (2 to 4), a community to test the skill (for the teach skill to choose and verify), the reminder to ask questions in chat and to use `/quiz`.

Word total: 600 + 800 + 1,000 + 1,100 + 800 + 900 + 1,000 + 900 + 1,100 + 600 + 200 = 9,000.

## Not covered here (next lessons)
Fixed workflows versus agents, multi-agent splits, and writing tool descriptions are other objectives. How embeddings and vector search work inside is out of scope: the lesson treats retrieval as "a lookup that returns the best few passages", at the big-picture level the learner prefers and without the math the mission excludes. Prompt caching appears only as P4's limit and is not taught.

## Cautions for the lesson writer
- The quiz must use fresh questions; do not reuse the S1 to S9 checks.
- The sources name specific models, context sizes and prices; leave them out, since the mission excludes comparing products and the figures date quickly. Teach that sizes and prices vary by model and are looked up in the model's documentation and token counter.
- Mark any token or cost figure in an example as an illustrative round number.
