# Plan: O3, context and memory in an agent

**Objective O3:** "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."
**Requested minutes:** 30. **Total word budget:** 4,500 words of visible text (150 per minute).
**The win:** Riley can sketch, for the makerspace assistant, what sits in the context window at step 3 of a request, what gets saved as a note between visits, and how a 200-page manual reaches the model one page at a time. Riley can also say why each choice affects cost per request.

Riley-specific design notes (from MISSION.md, NOTES.md, PREFERENCES.md):
- Open each idea with a short plain explanation (at most 5 sentences), then the detailed one. Use 1 to 3 worked examples per new idea.
- Analogies come from other computer science, not from ML algorithms: RAM vs disk, a cache, a database index, a notes file, git history. No formulas.
- Riley has heard "token" and "context window" but cannot say what they limit or why they affect cost. Define token in one line, and tie it to cost.
- Learning record 0002 leaves open whether Riley sees that every step is a separate model call. This lesson depends on that fact, so the warm-up and section 2 must make it explicit. Quiz 0001 is ungraded, so do not rely on it.
- Warm-up recall: (a) the steps of the agent loop; (b) who runs a tool, the model or the program.

## Sources

1. PRIMARY: Anthropic Engineering, "Effective context engineering for AI agents": https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
   It covers the finite attention budget, what accumulates in an agent's context, compaction, tool result clearing, structured note-taking and just-in-time retrieval.
2. Claude API docs, "Context windows": https://platform.claude.com/docs/en/build-with-claude/context-windows
   It defines the context window, shows history accumulating turn by turn, lists what counts toward the window, covers context rot, and notes billing of history as input.
3. IBM, "What is AI agent memory?": https://www.ibm.com/think/topics/ai-agent-memory
   It covers short-term vs long-term memory, that models cannot remember by themselves, RAG as long-term memory, and retrieval and latency challenges.

The docs page names a product line and context sizes. Leave those out of the lesson; teach the concept only.

## Required points

P1: The context window is all the text the model can reference when it writes a response (instructions, history, tool results, and its own output). It is the model's working memory, and it is separate from what the model learned in training. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "The “context window” refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a “working memory” for the model."

P2: Everything in a request counts toward the window, and not only the conversation. The system prompt, every message, tool results, documents and tool definitions all count. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions."

P3: Between steps, the program keeps nothing for the model. Each step is a new call that carries the whole history so far: earlier messages, tool calls and tool results. Every step is therefore a separate model call, and a longer history means more input tokens to pay for at every later step. (source: https://platform.claude.com/docs/en/build-with-claude/context-windows)
> "Input phase: Contains all previous conversation history plus the current user message"
> "Output phase: Generates a text response that becomes part of the input for the next turn"
> "the kept blocks are then part of later requests’ input and are billed as input tokens, like the rest of the conversation history."

P4: An agent loop keeps producing data that could matter for the next step, so its context grows with every tool call. Raw tool results are the biggest source, and the agent rarely needs them again. For the makerspace assistant, a manual page returned by a tool stays in the history unless the program removes it. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "An agent running in a loop generates more and more data that could be relevant for the next turn of inference"
> "once a tool has been called deep in the message history, why would the agent need to see the raw result again?"

P5: Limit and trade-off: a bigger window is not automatically better. As tokens pile up, the model recalls and uses the content less accurately ("context rot"), and every token also costs money. So the job is to curate what is in context, not to fill the window. Misconception to name: "if the window is huge, put the whole manual in every request." (source: https://platform.claude.com/docs/en/build-with-claude/context-windows, with the primary source)
> "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn’t automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*. This makes curating what’s in context just as important as how much space is available."
> (primary) "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
> (primary) "LLMs have an “attention budget” that they draw on when parsing large volumes of context."

P6: When a long run nears the limit, the program can shrink the context. Compaction summarizes the conversation so far and continues from the summary. Tool result clearing, the lightest touch, drops old raw tool results. Both are choices the program makes, not something the model does on its own. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "Compaction is the practice of taking a conversation nearing the context window limit"
> "One of the safest lightest touch forms of compaction is tool result clearing"

P7: Between sessions, the context window starts empty. The model cannot remember by itself, so anything that must survive a visit has to be stored outside the model and put back into context by the program. Short-term memory is the in-session context; long-term memory is stored information recalled across sessions. Misconception to name: "the assistant remembers Riley's classmates because they talked to it last week." (source: https://www.ibm.com/think/topics/ai-agent-memory)
> "Large language models (LLMs) cannot, by themselves, remember things."
> "Short-term memory (STM) enables an AI agent to remember recent inputs for immediate decision-making." It "does not retain information beyond the session."
> "Long-term memory (LTM) allows AI agents to store and recall information across different sessions."

P8: Notes are one form of long-term memory. The agent (through a tool the program runs) writes notes to storage outside the window, such as a student's training status, and the notes are pulled back into context at a later time. Trade-off: a note is only as good as what was written, and a note that is loaded costs tokens at every step it stays in context. So keep notes short and load only the relevant ones. The student's record is also a good example of a fixed fact: one lookup by student ID may serve better than anything fuzzy. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
> "the agent regularly writes notes persisted to memory outside of the context window."
> "These notes get pulled back into the context window at later times."

P9: Retrieval is how the assistant finds the right page in a long manual. Instead of loading all of it, the assistant retrieves the relevant pieces from a stored knowledge base and puts only those in context. Two ways: retrieve up front, before the model reasons (for example by embedding similarity), or let the agent fetch references on demand with tools during the run. (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents; and https://www.ibm.com/think/topics/ai-agent-memory for RAG as an LTM technique)
> "embedding-based pre-inference time retrieval to surface important context for the agent to reason over"
> "Rather than pre-processing all relevant data up front"
> "use these references to dynamically load data into context at runtime using tools."
> (IBM) The article names RAG as one of the most effective techniques for long-term memory: "the agent retrieves relevant information from a stored knowledge base to improve its responses." (Paraphrased in my fetch notes. Re-check the exact IBM wording before quoting it in the lesson, or cite the idea without quotation marks.)

P10: Limits of retrieval: it costs time and can miss. On-demand exploration is slower than pre-computed retrieval, and retrieval efficiency is one of the biggest challenges of memory design. Storing and loading too much slows responses. Retrieval trades a few small tokens for the risk of fetching the wrong page, so the assistant needs a clear way to say "I could not find it." (source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents and https://www.ibm.com/think/topics/ai-agent-memory)
> "runtime exploration is slower than retrieving pre-computed data."
> (IBM) "optimizing retrieval efficiency" is "one of the biggest challenges in AI memory design."
> (IBM) "storing excessive data can lead to slower response times"
> The last clause of P10 ("say I could not find it") is my design advice, not a sourced claim. Present it as advice, or drop it.

Not covered here, for the next lesson: sub-agents with clean context windows (the primary source says "specialized sub-agents can handle focused tasks with clean context windows" and "returns only a condensed, distilled summary of its work"). That belongs to multi-agent objectives. Also deferred: how embeddings work inside, and vector database choices (out of scope, and not needed for the decision Riley has to make).

## Sections

Budgets add up to 4,500 words.

1. **Opening and warm-up, 300 words.** Points: none new. The win, the tie to the makerspace assistant, and two recall questions with answers on demand (the loop's steps; who runs a tool). Example: "Is the laser cutter free on Friday?" from learning record 0002. Practice check: the warm-up questions.

2. **The context window is working memory, 700 words.** Points: P1, P2, P5. Short version first: the window is what the model sees right now, nothing else. One line to define a token and say tokens are what is counted and billed. Example: compare RAM and disk, and a tool definition plus the system prompt as "always loaded." Misconception box: "a huge window means I can paste in the whole manual." Show a rough count: a long manual against a small per-request budget (frame it as an illustration, with made-up round numbers labelled as such). Practice check: a `data-check` question asking which items count toward the window (system prompt, tool definitions, tool results), with the other options plausible but wrong.

3. **What is kept between steps: the growing history, 750 words.** Points: P3, P4. Short version: the program re-sends everything at each step, because each step is a new model call. Example (worked): trace "Can I use the 3D printer Thursday, and how do I load filament?" through 4 steps, listing what is in the input at each step and how the token count grows (illustrative numbers). Show a figure of the stacked history growing at each step. Link to the loop in `0002`. Practice check: a `data-check` question on why step 4 costs more than step 1, even though the model "just" asks for one more tool.

4. **Keeping context small: compaction and clearing, 550 words.** Points: P6, and P5 as the reason. Short version: the program decides what to drop or summarize. Example: a git history squashed into a summary vs deleting old build logs, as analogies for compaction and tool result clearing. Apply to the assistant: clear old manual pages once the answer is written. Practice check: a `data-check` question choosing which step to clear or keep (booking confirmation vs a raw manual page).

5. **Between sessions: notes as memory, 700 words.** Points: P7, P8. Short version: when the visit ends, the window is gone; only what was stored survives. Example 1: a student's training status (laser cutter: passed, band saw: not yet) saved as a short record the program loads at the start of the next visit. Example 2: a database row vs a free-text note, and when each fits. Misconception box: "the model remembers past chats." Include a table of short-term vs long-term memory for the assistant, with what lives where. Practice check: a `data-check` question asking what to save between visits and what to leave out (the training status vs the chat transcript), with a cost reason.

6. **Retrieval: finding the right page in a long manual, 700 words.** Points: P9, P10. Short version: do not load the manual; fetch the few pages that matter. Example: a database index vs scanning the whole table, and a search tool the model calls (up-front vs on-demand). Show a figure of the manual split into pages, a query, the top pages retrieved, and only those entering the context. State the trade-offs plainly: speed, wrong page, missing page. Practice check: a `data-check` question choosing up-front vs on-demand retrieval for a given request, with the reason.

7. **Worked example, then a faded task, 600 words.** Points: P1 to P10 applied together. Worked: design memory for "Book the laser cutter for me, and remind me what training I still need": what is in context, what is retrieved, what is loaded from the student's record, what is written back, and a rough cost note. Faded task: the same for "How do I change the bandsaw blade, and am I allowed to use it?", with the last steps left for Riley and the solution on demand.

8. **Summary, go further, closing, 200 words.** Points: none new. Three to five lines of key ideas, a prompt for Riley to explain in their own words what the assistant keeps in context, saves between sessions and retrieves, the primary source and two other sources, a community pointer, and the reminder to ask questions in the chat and to use `/quiz`. Next lesson: workflows vs agents, and multi-agent splits including sub-agents.

Practice questions in the lesson must differ from the quiz items; the quiz will get fresh questions on the same points.
