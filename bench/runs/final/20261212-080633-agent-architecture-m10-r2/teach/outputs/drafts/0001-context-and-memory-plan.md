# Plan: O3, context and memory in an agent

**Objective O3:** "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."
**Requested minutes:** 10. **Total word budget:** 1,500 (about 150 words per minute, everything visible counted).
**Tangible win:** Riley can say, for the makerspace assistant, what goes in the context window on each step, what is saved between visits (a student's training status) and how the assistant finds the right page in a long manual without loading the whole manual.

Builds on learning record 0002 (agent loop) and 0001 (model takes text in, writes text out). Quiz 0001 is not graded yet, so the warm-up should be a recall question, not a claim about the result.

## Sources

1. PRIMARY: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (Anthropic Engineering, "Effective context engineering for AI agents"; finite context, context rot, compaction, just-in-time retrieval, note-taking as memory, trade-offs.)
2. https://www.ibm.com/think/topics/ai-agent-memory (IBM, "What is AI agent memory?"; short-term vs long-term memory, models cannot remember by themselves.)

Note: a search-only pass also surfaced a survey (arXiv 2603.07379) and an Elastic blog; I did not open them, so no point rests on them. IBM's page says nothing on cost or stale information, so those are not points. Per-token pricing is not sourced here: the lesson should tie cost only to "context is a finite resource with diminishing returns", and any price figure needs a source found by the teacher before it is written.

## Required points

P1: The context window is everything the model can see in one call (instructions, conversation, tool results, retrieved text); it is a finite resource, and filling it is not free. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> "LLMs have an 'attention budget' that they draw on when parsing large volumes of context."

P2: Limit and misconception: a bigger window is not a fix; as the context fills, the model recalls information from it less accurately ("context rot"), so the goal is the smallest set of useful tokens, not everything. Dumping a whole manual in is the tempting wrong design. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "as the number of tokens in the context window increases, the model's ability to accurately recall information"
> "finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."

P3: Between steps, the loop keeps growing the context (each action and result adds to what the next call sees), so someone must decide what to keep; one safe trim is dropping old raw tool results, and the other is compaction (summarize and restart with the summary). (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "An agent running in a loop generates more and more data that could be relevant for the next turn of inference,"
> "this information must be cyclically refined."
> "Compaction is the practice of taking a conversation nearing the context window limit, summarizing its contents, and reinitiating a new context window with the summary."
> "once a tool has been called deep in the message history, why would the agent need to see the raw result again?"

P4: Limit of trimming: compaction can lose detail that matters later, so what to keep versus drop is a design decision (for example, keep a student's name and the machine asked about; drop a 30-line calendar dump). (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "The art of compaction lies in the selection of what to keep versus what to discard,"
> "overly aggressive compaction can result in the loss of subtle but critical context"

P5: Between sessions, nothing stays in the context window and the model does not remember on its own; anything the assistant must know next visit (training status) has to be stored outside the model and put back in. Misconception: "the chatbot remembers me". (source: https://www.ibm.com/think/topics/ai-agent-memory)
> "Large language models (LLMs) cannot, by themselves, remember things."
> "The memory component must be added."
> "it does not retain information beyond the session, making it unsuitable for long-term personalization or learning."
> "Long-term memory (LTM) allows AI agents to store and recall information across different sessions"

P6: Retrieval as memory for knowledge: instead of loading the whole manual, keep lightweight references or an index and load only the needed pages into context when needed (either searched up front, or fetched by a tool at run time). (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "many AI-native applications employ some form of embedding-based pre-inference time retrieval to surface important context"
> "maintain lightweight identifiers (file paths, stored queries, web links, etc.) and use these references to dynamically load data into context at runtime using tools."

P7: Trade-off of retrieval: fetching at run time costs extra steps and time, and a hybrid (some retrieved up front for speed, more fetched when needed) is often best. Retrieval is only as good as what it finds; a wrong page in means a wrong answer. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Of course, there's a trade-off: runtime exploration is slower than retrieving pre-computed data."
> "In certain settings, the most effective agents might employ a hybrid strategy,"
> "retrieving some data up front for speed, and pursuing further autonomous exploration at its discretion."
(IBM adds: "optimizing retrieval efficiency, as storing excessive data can lead to slower response times." Source: https://www.ibm.com/think/topics/ai-agent-memory)

P8: Notes as memory: the agent writes notes to storage outside the context window and pulls them back in later; this is how a student's training status survives between visits and how long tasks survive compaction. Limit: notes only help if the right ones are written and the right ones are read back, so storage is a design choice, not automatic. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory outside of the context window."
> "These notes get pulled back into the context window at later times."
(Second clause of the limit is the planner's inference from P4 and P6, and the teacher should state it as a design implication, not as the source's claim.)

P9: Short-term versus long-term memory is the vocabulary that sums it up: short-term is the context window of the current session, long-term is stored outside and survives sessions. (source: https://www.ibm.com/think/topics/ai-agent-memory)
> "STM is typically implemented using a rolling buffer or a context window"
> "Unlike short-term memory, LTM is designed for permanent storage"

## Sections

1. **Opening and warm-up (150 words).** Win sentence, tie to the manuals and training status. Warm-up recall: in the agent loop, what comes back after a tool runs and what happens next (record 0002). Points: none new. Example: the "Is the laser cutter free Friday?" trace from record 0002. Check: warm-up with answer on demand.

2. **The context window: what the model sees (300 words).** P1, P2. Short plain explanation first, then detail, per PREFERENCES. Example: pasting the whole laser cutter manual plus 20 turns of chat versus three relevant paragraphs; cost and accuracy both worse in the first. Avoid ML-algorithm analogies; a CS analogy such as RAM versus disk fits PREFERENCES. Figure: a box (window) with labelled contents. Check yourself (data-check): why not just buy the biggest window for the manual (misconception: bigger is safer).

3. **Between steps: what stays and what gets trimmed (300 words).** P3, P4. Example: a booking request where a calendar tool returns a long list; clear the raw list after the answer, and compact a long chat while keeping the student's name and the machine. Check yourself: which item is safe to drop and which is not.

4. **Between sessions: the model forgets, storage remembers (250 words).** P5, P9. Example: Riley's assistant on a second visit; a student's training status is saved in a small database, read back at the start of the session. Figure: two sessions with a store between them. Check yourself: where does "Sam passed the laser safety training" live after Sam leaves (misconception: inside the model).

5. **Retrieval and notes as memory (350 words).** P6, P7, P8. Example 1: a manual split into pages, the question "laser cutter focus height" finds one page and loads it; up front versus tool call at run time, and the hybrid. Example 2: the assistant writes a note "Sam: laser trained, saw table saw demo" and reads it next visit. Check yourself: pick the retrieval or notes design for a given need (manual lookup versus training status), with the trade-off named.

6. **Summary and own-words prompt (150 words).** Recap P1 to P9 in four lines, prompt: "Explain to a teammate what the assistant keeps in context, what it saves, and how it finds a manual page." Name what the next lesson covers (how retrieval finds the right page, such as embedding search, and tool descriptions) and point to the primary source.

Budget check: 150 + 300 + 300 + 250 + 350 + 150 = 1,500. All nine points have a section. Deliberately left to the next lesson: how embeddings or search rank pages and chunking choices (the objective asks only for retrieval as memory), and memory taxonomies (episodic, semantic, procedural).
