# Context and memory in an agent: cheat sheet

| Kind | Where it lives | Survives | Makerspace example |
|---|---|---|---|
| Context window (short-term) | text the model sees this call | one session | chat, tool results, fetched page |
| Retrieval | manual kept outside; load one page via a tool | the manual stays | fetch "Focus height" only |
| Notes / database (long-term) | storage outside the model | across visits | "Sam: laser trained" |

- The window is finite: more tokens means weaker recall (context rot). Aim for the smallest useful set.
- Between steps: drop old raw tool results; compact (summarize and restart) when near the limit. Choose what to keep: name and machine yes, 30-line calendar dump no.
- Between sessions: the model keeps nothing. Save to storage, read back at the start of a visit.
- Retrieval costs an extra step, and a wrong page means a wrong answer.
- Sources: Anthropic, "Effective context engineering for AI agents"; IBM, "What is AI agent memory?"
