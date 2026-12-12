# Cheat sheet: context and memory in an agent

**Token.** The chunk of text a model reads and writes. The window and the bill are both counted in tokens. All parts of a call count: system prompt, tool descriptions, question, tool results and the answer. Sizes and prices vary by model; look them up and use the provider's token counter.

**Context window.** Everything the model can see for one response, including its own answer. It is working memory (like RAM), not training. If it isn't in the window, the model can't use it.

**Between steps.** The program resends the whole history on every call. A big tool result is paid for again at each later step. If the input is past the window, the call is rejected.

**Context rot.** A fuller window means less reliable recall, even when it fits. Aim for the smallest set of tokens that contains the answer.

**Long sessions.**
- Drop old tool results once used.
- Compact: summarise and start a fresh window. Lossy. Anything that exists only in the chat must be kept verbatim or saved.

**Between sessions.** The model remembers nothing. The program writes a record and reads it back at the next session start, then copies one line into the window. The model asks, the program does.

**Saved notes: watch for** growth (cap size), staleness (date each fact), privacy (the program enforces, per student), and accuracy (a note is only as good as what was written). Safety-relevant facts: the program or staff writes, the model reads.

**Retrieval (RAG).** Search a big store, put only the best few passages in the window, cite the page. Only as good as the lookup: a wrong page gives a confident wrong answer, so check that the machine matches.

**Just in time.** Keep a contents list in context, fetch one section by tool. Cheaper in context, but slower and can chase dead ends.

**The sorting rule**

| Item | Home | Why |
|---|---|---|
| Needed for this step, small | Context | Model must see it now |
| Must outlive the session | Saved (program's storage) | A restart wipes the window |
| Large, needed sometimes | Retrieved | Cost per step and context rot |

Tool results are fetched on demand but sit in the window while used, then can be cleared.

**Mix-ups to avoid:** "the model learned our manuals", "a huge window means no design", "a long chat is memory", "retrieval is memory of the student".
