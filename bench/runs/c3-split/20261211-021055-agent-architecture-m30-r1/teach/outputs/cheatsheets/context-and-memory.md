# Cheat sheet: context and memory in an agent

**Context window:** all the text the model can look at in one call (system prompt, messages, tool results, tool definitions, and its reply). Counted in tokens. Hard cap.

**Between steps:** the model keeps nothing. The program re-sends the history on every call, so you pay for it every call. A big tool result is carried in every later call.

**When it fills:** more context is not better (context rot). Aim for the smallest set of useful tokens. Compaction: summarize a chat near the limit, restart from the summary. Keep constraints, decisions and facts the next steps need.

**Between sessions:** the context is cleared. Save short notes outside it, load them at the start of the next visit, keep them small, delete stale ones.

**Retrieval:** find the right piece of a big store and load only that. Ahead of time (fast, maybe irrelevant) or just in time (slower, can chase dead ends). Often a hybrid. It can fetch the wrong page.

**Three boxes for the makerspace assistant**
| Box | Holds | Rule |
|---|---|---|
| In context | system prompt, tools, safety rules, small results | small and always needed |
| Saved | per-student training note | a few durable facts, load at visit start |
| Fetched | manual sections | big and sometimes needed |

Read token counts from the service you call; do not guess a ratio.
