# Plan: lesson 0001, context and memory in an agent

**Objective O3:** Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
**Requested minutes:** 30
**Total word budget:** 4,500 words of visible text (150 per minute)
**Lesson file:** lessons/0001-context-and-memory.html
**The win:** By the end, Riley can sketch, for the makerspace assistant, what sits in the context at each step of one request, what gets written to a per-student note between visits, and how the assistant finds the right page in a long manual, and can say what each choice costs in tokens.

Learner notes for the writer (from PREFERENCES.md, NOTES.md, MISSION.md):
- Each new idea: a short, simple paragraph first (at most 5 sentences), then the detailed one (at most 15 sentences). One idea at a time, 1 to 3 worked examples per new idea.
- Analogies only from other fields of computer science (RAM versus disk, a stateless HTTP request, a cache, a database index, a log file). No named ML algorithms, no formulas. Casual, direct tone.
- Riley knows the agent loop (record 0002) and that a model reads and writes text token by token (record 0001). Riley has heard "token" and "context window" but cannot say what they limit or why they affect cost. Riley has never called a model from code, so show tiny Python-shaped message lists, not SDK specifics.
- Mission constraint: small budget, so every section ends on what the choice costs. Mission success item: "decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual."
- Warm-up recall (from record 0002): trace "Is the laser cutter free on Friday?" through the loop, and say who runs the tool (the program, not the model). Quiz 0001 is not graded yet, so do not give away its answers. Keep the warm-up to recall of the loop only.
- Leave out product and version specifics (model names, window sizes, beta features, header names).

## Sources

1. PRIMARY: Anthropic Engineering, "Effective context engineering for AI agents", https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents. Covers context as a finite resource, context rot, just-in-time retrieval, compaction, and note-taking memory. Read in full via WebFetch.
2. Anthropic docs, "Context windows", https://platform.claude.com/docs/en/build-with-claude/context-windows. Covers what the window contains, how turns accumulate, context rot, compaction, billing of kept tokens.
3. Anthropic docs, "Memory tool", https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool. Covers memory across sessions, memory as a file store the application controls, safeguards (size, expiration, sensitive data), and the multisession progress-log pattern.
4. Anthropic, "Introducing Contextual Retrieval", https://www.anthropic.com/news/contextual-retrieval. Covers retrieval over chunks, when the whole knowledge base can just go in the prompt, and the lost-context failure of chunks.
5. Anthropic docs, "Token counting", https://platform.claude.com/docs/en/build-with-claude/token-counting. Covers counting tokens before sending, and that counts are estimates that differ by tokenizer.

## Required points

P1: The context window is everything the model can read when it writes one response, including the response itself; it is the model's working memory for that call, not what it learned in training. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."

P2: The window is measured in tokens, not words or pages, and everything counts toward it: the system prompt, every message, tool results, documents, the tool definitions, and the model's own output. Token counts depend on the model's tokenizer, so estimate with the real counter instead of guessing from word counts. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too."
Supporting (source: https://platform.claude.com/docs/en/build-with-claude/token-counting):
> "The token count is an **estimate**. In some cases, the actual number of input tokens used when creating a message might differ by a small amount."
> "The same input text produces approximately 30 percent more tokens than on earlier models. ... Recount prompts against the model you plan to use rather than reusing counts measured against earlier models."
Note for the writer: define "token" in one plain sentence as a small piece of text the model reads and writes (record 0001 already says it writes one token at a time); do not add numbers of words-per-token that no source here gives.

P3: Between steps, the model keeps nothing by itself: the program sends the whole history again on every call, so each step's input is all previous turns plus the new message, and the output of one step becomes part of the input of the next. In the agent loop this means every tool result stays in the history and is re-read at every later step. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Progressive token accumulation: As the conversation advances through turns, each user message and assistant response accumulates within the context window, and previous turns are preserved completely."
> "Input phase: Contains all previous conversation history plus the current user message"
> "Output phase: Generates a text response that becomes part of the input for the next turn"
Link to record 0002: every loop step is a separate model call, and the program, not the model, holds the history.

P4: Cost grows with context: tokens that stay in the history are billed as input again on later requests, so a long manual page pasted into step 1 is paid for at every later step; caching can change the price of repeated tokens but they still fill the window. Cost per request is therefore a context-size decision. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "On models that keep previous thinking blocks, the kept blocks are then part of later requests’ input and are billed as input tokens, like the rest of the conversation history."
> "Cached prompt prefixes still occupy the context window: prompt caching changes what you pay for those tokens, not whether they count."
Note for the writer: the first quote is about thinking blocks; use it only for "kept tokens are re-billed as input like the rest of the history", and make the worked example's arithmetic Riley's own (a small made-up token count, plain multiplication, no pricing numbers).

P5: A bigger window is not a fix: as the context fills, the model recalls details less accurately ("context rot"), so what you keep matters as much as how much fits. Treat context as a finite resource with diminishing returns. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> "the model’s ability to accurately recall information from that context decreases."
Supporting (source: https://platform.claude.com/docs/en/build-with-claude/context-windows):
> "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*. This makes curating what’s in context just as important as how much space is available."
Misconception to name: "if the window is huge, just paste everything in."

P6: Ways to keep a long run inside the window: clear old tool results that are no longer needed, or compact (summarize the conversation near the limit and continue from the summary plus recent items). Trade-off: compaction is lossy, and cutting too aggressively can drop a detail that matters later. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Compaction is the practice of taking a conversation nearing the context window limit"
> "The agent can then continue with this compressed context plus the five most recently accessed files."
Supporting (source: https://platform.claude.com/docs/en/build-with-claude/context-windows):
> "Tool result clearing: Clear old tool results in agentic workflows"
Note for the writer: the fetched summary says compaction can lose details if overdone; the lesson states this trade-off as the cost of compaction and tells Riley that the safe place for facts that must survive is notes (P7), as the memory-tool doc says: "memory preserves the information that must survive summarization."

P7: Between sessions, nothing carries over unless the application saves it: when a conversation ends, the context is gone. Memory means notes written outside the context window and read back into it later; the model asks to write or read them, and the application runs the operation against storage the developer controls. (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
> "The memory tool lets Claude store and retrieve information across conversations in a directory of memory files. Claude can create, read, update, and delete files that persist between sessions, building up knowledge over time without keeping everything in the context window."
> "The memory tool operates client-side: Claude requests file operations, and your application runs them. You control where and how the data is stored through your own infrastructure."
Supporting (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents):
> "the agent regularly writes notes persisted to memory outside of the context window."
> "These notes get pulled back into the context window at later times."
Misconception to name: "the assistant will remember a student because we talked to it before." Anchor for Riley: a model call is like a stateless request; the notes are the database.

P8: A note is only useful if it is loaded at the start of the next session, kept small and kept correct: read the notes first, record progress as you go, update before the session ends, and cap file size, expire old notes and keep sensitive data out. For the makerspace, a per-student training-status record is a small structured note, and it costs tokens every time it is loaded. (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
> "Each new session opens by reading those memory files. This restores the project state without re-exploring the code base or retracing earlier decisions."
> "Track memory file sizes and cap how large a file can grow."
> "Periodically delete memory files that haven’t been accessed in a long time."
> "Claude usually refuses to write sensitive information to memory files. For stronger guarantees, add validation that strips sensitive data before your handler writes the file."
Note for the writer: keep the code level to "load note, put it in the context, save updated note"; do not teach the tool's six commands or path-traversal details. Mention only that the application, not the model, must guard what is stored.

P9: Retrieval is how the assistant finds the right page in a long manual: split the manuals into chunks ahead of time, then fetch only the relevant chunks into the context for the question, instead of loading all manuals. This is the usual answer when the knowledge does not fit in the window. (source: https://www.anthropic.com/news/contextual-retrieval)
> "RAG is a method that retrieves relevant information from a knowledge base and appends it to the user's prompt."
> "For larger knowledge bases that don't fit within the context window, RAG is the typical solution."
> "Break down the knowledge base (the “corpus” of documents) into smaller chunks of text."
Analogy allowed: a database index, or a search over a filesystem. Do not name embedding or ranking algorithms (Riley asked for big picture only).

P10: Retrieval has limits and a choice attached: if the whole knowledge base is small enough, putting it all in the prompt (with caching) is simpler and may be cheaper, and retrieval costs extra building and can miss. Chunks can lose the context they came from (which machine, which section), so a retrieved chunk can mislead; and an agent that fetches on demand is slower than pre-loaded data. (source: https://www.anthropic.com/news/contextual-retrieval)
> "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)"
> "Prompt caching makes this approach faster and cheaper, but as the knowledge base grows, a more scalable solution is needed."
> "traditional RAG solutions remove context when encoding information."
Supporting (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents):
> "runtime exploration is slower than retrieving pre-computed data."
Note for the writer: the 200,000-token figure is the source's rule of thumb for one product era; present it as "check whether all your manuals fit in the window before building retrieval" and have Riley count tokens for the real manuals, not trust the number. This gives Riley a real design decision.

P11: Just in time, not up front: keep lightweight pointers (a manual name, a page or section id, a file path) in the context and load the content only when the model asks for it with a tool; this ties retrieval, notes and the loop together. Trade-off: slower and more tool calls, so each extra step re-sends the history (P3). (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Rather than pre-processing all relevant data up front"
> "agents built with the “just in time” approach maintain lightweight identifiers"
> "runtime exploration is slower than retrieving pre-computed data."
Supporting (source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool):
> "Rather than loading all relevant information up front, an agent records what it learns in memory files and reads them back on demand. This keeps the active context focused on the current task"

## Sections (total 4,500 words)

### S0. Opening and warm-up (250 words)
Points: none new (recall of record 0002 only).
Content: title, 30 minutes, the win in one sentence, one or two sentences tying it to the manuals and training status, a mini map of the three places information can live (context, notes, manuals).
Example: none.
Practice: warm-up recall, answers on demand. Q1: name the four steps of one trip round the loop for "Is the laser cutter free on Friday?" Q2: who actually runs the calendar tool, the model or the program? (Do not reuse quiz 0001 wording.)

### S1. What the context window is, and what a token is (650 words)
Points: P1, P2.
Short simple explanation first, then detailed. Define token once. Show a small picture: a bar labelled "context window" filled with system prompt, tool definitions, history, tool results, and the answer being written (inline SVG, with a title and a figcaption).
Example 1: list what is inside the window for the first call of "How do I change the blade on the bandsaw?" (system prompt, three tool definitions, the question). Example 2: the same call after the tool returns a 20-page manual section; show how the share of the window changes. Analogy: RAM versus disk (allowed, from computer science).
Practice (data-check block, hidden answer): which of these counts toward the window: the tool definitions, the model's own answer, the tool result, or all three? Equal-length options, right answer not first. Feedback for each wrong option.

### S2. What is kept between steps: the whole history, re-sent every call (750 words)
Points: P3, P4.
Short simple explanation, then detailed. Misconception box: "the model remembers the earlier steps." Show in Python-shaped pseudo-code a `messages` list that the program appends to on each loop step and sends whole each time, linking to the agent loop.
Example 1: trace a 4-step request, listing the input of each call and how it grows. Example 2: a cost walk-through with made-up token counts (a 6,000-token manual page returned at step 2 is re-read at steps 3, 4 and 5, so it is paid for four times); then the one lever: do not fetch whole pages when a paragraph will do. Analogy: a stateless web request that carries its whole session each time.
Figure: stacked bars for steps 1 to 4 showing the input growing.
Practice (data-check): a tool returns 8,000 tokens at step 2 of a 5-step request; roughly how many times does the assistant pay to read it? Options with equal wording length. Feedback explains each wrong count.

### S3. More context is not better: context rot, clearing and compaction (650 words)
Points: P5, P6.
Short simple explanation, then detailed. Misconception box: "with a huge window I can paste in all the manuals."
Example 1: the assistant has read three long manuals in one session and starts mixing up the settings of two machines (describe as a plausible symptom of context rot, not a measured result). Example 2: clearing old tool results versus compaction; what each keeps and loses; show a compacted summary that dropped the student's training status, and why that is the bug that notes (S4) prevent. Analogy: log rotation, or a cache eviction policy (CS analogies, no ML).
Practice (data-check): which fact is safe to lose in compaction and which must be saved elsewhere? Equal-length options.

### S4. What is kept between sessions: notes as memory (650 words)
Points: P7, P8.
Short simple explanation, then detailed. Misconception box: "it remembered me last week, so it will remember me next week" (the model does not; the program must save and reload). Analogy: the model call is a stateless service, the notes file is its database row.
Example 1: Riley's per-student note for "Sam": a small JSON record with machines trained on, dates, and open items; session start loads it, the end saves it. Example 2: what goes wrong: the note is stale (the student passed the test yesterday but the note says no), or too big (re-billed every request), or holds private data it should not. Show the three safeguards in one line each: cap, expire, strip sensitive.
Figure: timeline of two visits showing the context emptying between them and the note carrying over.
Practice (data-check): which item belongs in the note, and which should be looked up fresh each time (the booking calendar)? Equal-length options; point out that facts that change fast should be fetched by a tool, not remembered.

### S5. Finding the right page: retrieval over a long manual (650 words)
Points: P9, P10, P11.
Short simple explanation, then detailed. Misconceptions box: "retrieval always returns the right page" (chunks lose context) and "retrieval is always needed" (the manuals may fit in the window; count them first).
Example 1: the offline step: split the laser cutter manual into chunks labelled with machine and section; the online step: the question fetches 3 chunks. Example 2: the failure: a chunk that says "set power to 40 percent" with no machine name, retrieved for the wrong machine; the fix in one sentence (keep the machine and section name with each chunk). Example 3: a decision: count the tokens of all manuals; if they fit, compare "load all, cached" with "retrieve", and decide on cost, speed and risk of missing. Analogy: a database index versus a full table scan.
Practice (data-check): the manuals total 150 pages and the budget is tight; which first step is best? Equal-length options; tempting wrong option "build retrieval first", feedback explains that counting tokens comes first.

### S6. Worked example, then a faded practice task (600 words)
Points: P3, P4, P7, P8, P9, P10, P11 (applied).
Worked example (about 300 words): design the context for one request, "Can Sam use the laser cutter, and book it Friday at 3?" Step by step: what is in the system prompt, what the start-of-session note load adds, which tool calls happen, what retrieval returns, what the context holds at each step, what is saved at the end, and a rough token tally per step. Name every step so the faded task can reuse it.
Faded task (about 300 words): the same design for a different request ("What setting do I use for 3 mm acrylic on the laser, and am I allowed to use the 3D printer yet?") with the first step filled in and the rest blank; solution on demand (not a data-check). The solution must be consistent with the worked example's steps.

### S7. Summary, self-explanation prompt and go further (300 words)
Points: recap of P1 to P11 in five lines at most.
Content: three to five lines of key ideas; a prompt to explain in their own words, "what is in the context, what is in the notes, and what is in the manuals" for the makerspace assistant, before moving on; what the next lessons cover (tool descriptions, workflow versus agent, multi-agent); go further with the primary source (Source 1) and two to four other sources (2 to 5), a community suggestion for testing the skill (a forum or community for building LLM applications, chosen by the writer from a search result seen in session), and the reminder that Riley can ask follow-up questions in chat and ask for a quiz on this lesson with `/quiz`.

Budget check: 250 + 650 + 750 + 650 + 650 + 650 + 600 + 300 = 4,500.

## Scope note
All 11 points fit in the 30 minutes at core depth. Not covered, left to later lessons: tool descriptions and how the model chooses a tool (the next objective), prompt caching mechanics and pricing tables, multi-agent contexts (sub-agents with clean contexts), and the details of how retrieval ranks chunks (out of scope by the learner's preference for big picture, and the model internals are out of scope in MISSION.md). Cross-session notes for several agents are not covered.
