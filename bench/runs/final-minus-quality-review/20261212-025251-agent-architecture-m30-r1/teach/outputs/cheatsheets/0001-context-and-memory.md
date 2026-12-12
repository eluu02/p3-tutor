# Cheat sheet: context and memory in an agent

**Three places information lives:** context (read now), notes (saved between visits), manuals (looked up).

**Context window.** Everything the model reads for one call, including its own output. Counted in tokens. Holds: system prompt, tool definitions, all messages, tool results, the answer. Not training data. Count with the real token counter (an estimate), never from word counts.

**Between steps.** The model keeps nothing. The program re-sends the whole history each call. A tool result of size S, present for N later calls, costs S x N input tokens. Return paragraphs, not pages. Caching can lower the price, but tokens still fill the window.

**More is not better.** Recall degrades as context grows (context rot). Clear old tool results, or compact (summarize). Compaction is lossy: must-survive facts (training status) go in notes.

**Between sessions.** Context vanishes; only saved notes survive. The model asks, your program saves and loads: load note, put it in context, save updated note. Keep notes small, current, about slow-changing facts. Cap size, expire old notes, validate against sensitive data. Fast-changing facts (calendar) come from a tool.

**Finding the right page.** Retrieval: chunk manuals ahead of time, fetch a few chunks per question. Label every chunk with machine and section. First count tokens: if all manuals fit, loading everything may be simpler. Just-in-time loading (fetch on request) is a related approach; it is slower and each tool call re-sends history.

**Sources:** Anthropic docs on context windows, memory tool, token counting; Anthropic "Effective context engineering for AI agents"; "Introducing Contextual Retrieval".
