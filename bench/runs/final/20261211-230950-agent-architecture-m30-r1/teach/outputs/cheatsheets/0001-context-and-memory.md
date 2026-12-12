# Cheat sheet: context and memory in an agent

**Context window.** All the text the model sees in one call, including its own output. It is working memory, separate from training. Counted in tokens, and billed in tokens.

**What counts.** System prompt, every message, tool calls and results, documents, and tool definitions.

**Between steps.** Every step is a new model call. The program re-sends the whole history, so a longer history costs more at every later step.

**Illustration (made-up numbers).** Step 1: 1,530 tokens. Step 4: 2,830. Total billed over four calls: 8,120.

**Keep it small.**
- Tool result clearing: drop old raw tool results (lightest option).
- Compaction: summarize the history and continue from the summary.
- The program decides, not the model.

**Between sessions.** The window starts empty. Short-term memory is the window and the history list. Long-term memory is stored outside the model and loaded back by the program.

**Notes.** Keep them short and precise. A loaded note costs tokens at every step. A fixed fact, like a training status, fits a saved record looked up by student ID.

**Retrieval.** Fetch a few relevant pages instead of loading the manual.
- Up front: search before the model reasons. Good for precise questions.
- On demand: the agent searches and retries. Good for vague questions. Slower.
- Risk: it can miss. Give the assistant a way to say "not found".

**Sources.** Anthropic, Effective context engineering for AI agents; Claude API docs, Context windows; IBM, What is AI agent memory?
