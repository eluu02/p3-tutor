# Review record: lesson 0001 (context and memory, O3, 30 minutes)

Passes run: 2 (the limit). The final lesson was written after the second round of fixes and was not reviewed a third time.

## Pass 1 (draft of about 3,650 words)

- lesson-fact-checker (5): MCP omitted from the context list; clearing described as separate from compaction; billing claim not stated by the source; "API requests" qualifier missing; compaction summary wording not exact. Fixed: wording and quotes aligned to the sources; billing claim rewritten as "priced per token, check the pricing page".
- lesson-pedagogy-reviewer (9), all in the four Check yourself questions: options started with different subjects, only the correct option carried a hedge or two ideas, and some distractors could be ruled out from the stem. Fixed: options rewritten to the same shape and length, with `data-why` updated.
- lesson-alignment-reviewer (13): product details (command list, 1M window, benchmark percentages, BM25, just-in-time paragraph) cut or moved to Go further; the decision rule added before the worked examples; the 80-page-manual contradiction with the 200k rule fixed; the opening and summary matched to the sections; the section minutes made to sum to 30.
- lesson-quality-reviewer (8): length was short, so worked examples were added to the window, steps, notes and retrieval sections. Casual voice added. A "Next:" step added to each `data-why`. BM25 and the percentages dropped. Left: the makerspace examples stay, since the mission is the makerspace assistant. CS analogies used: RAM and disk, a log file, a call stack, a search index.

## Pass 2 (revised draft of about 3,950 words)

- lesson-fact-checker (2): the RAG steps omitted storing embeddings, so a vector-database step was added; "about 20 words" corrected to "about a dozen words".
- lesson-pedagogy-reviewer (14): options reworked again so distractors are beliefs a learner could hold ("the model updated itself", "a server stored the chat", "answer from training alone"), with parallel endings and the stem naming the criterion ("as small as possible"). Left: no option can be made fully symmetric.
- lesson-alignment-reviewer (8): the memory-tool sentence shortened to a parenthetical link, the Claude Code quote and the revenue example cut, the "search index" and API wording removed, "your tutor works the same way" cut, and a clear-or-compact practice item (d) added. Left: the 200,000-token rule of thumb stays, because it is tied to the lesson's own 400-tokens-per-page figure and used in worked example 2.
- lesson-quality-reviewer (2): context rot split from cost with its own example; plain-language openers added to both fixes. Practice section extended with worked example 3 and item (d).
