# Review 2: drafts/0001-context-and-memory.html

Length note: the quality reviewer counts about 2,040 visible words (1.36x), just inside the 1.4 limit. Trim roughly 150 words net while applying these fixes; the lesson must end at or under about 1,900 words.

## lesson-fact-checker (Findings: 5)
- "Earlier turns are preserved completely (docs)": docs say previous turns are preserved completely in standard behaviour, but on some models previous thinking blocks are stripped. Say "text turns" or leave thinking out explicitly.
- "The input is paid again on every step" / "every step pays again for the whole history": cached prefixes are billed differently. Say "paid again, at full price unless cached".
- Worked example 2: "a 50-page document of 60,000 tokens" conflicts with the lesson's own ratios (about 500 tokens per page; Contextual Retrieval: 200,000 tokens is about 500 pages). Use about 20,000 tokens, or about 150 pages.
- Notes: "A note helps only if it is written, short, findable and loaded when needed" is stated as fact with no source. Cite one or present it as the lesson's own rule of thumb.
- "About 2 million tokens is far beyond the window" depends on the model. Say "beyond even a 1M-token window".

## lesson-pedagogy-reviewer (Findings: 5)
- Check "Which text counts toward the context window": correct option is longest and the only one listing everything; wrong options are it minus one item. Make options differ in kind: wrong options add a plausible non-member (e.g. "The model's training data", "The student's earlier sessions"), and all options list the same number of items.
- Check "Step 6 of a run costs more": correct option is the only one that is not a change in model or price. Write distractors as beliefs about the history/cost with the same length and sentence pattern as the correct option.
- Same check: "Later steps switch to a larger model" and "The price per token rises the longer a run goes" are implausible. Replace with beliefs a learner could hold, e.g. "The model's answers get longer at each step, and output costs more", "Tool calls are billed at a higher rate than the first message".
- Check "Which situation most justifies retrieval": the correct option is simply the biggest, so size gives it away. Make sizes unordered: a wrong option large but always fully needed (e.g. a 400-page manual of about 200,000 tokens where every answer uses most pages); the correct option moderate but sparse (e.g. a 600-page set where each answer needs two pages). Keep each option's size unambiguous against the lesson's rule.

## lesson-alignment-reviewer (Findings: 9)
- Cut the compaction/clearing sentence from the Worked example 2 box (keep a one-line pointer in Go further). Move "input alone longer than the window is rejected" next to the window-limit sentence in "The context window", or cut it.
- Cut "Language-model systems that look things up this way are often called retrieval-augmented" (or move to Go further).
- Go further, Context windows bullet: cut the "beta for newer models" note. If compaction stays, explain it in one plain sentence.
- Go further: "Caching changes what you pay..." is never introduced; keep only with a one-line explanation, or cut.
- Go further, Contextual Retrieval bullet: drop "latency" and the "over 2x / up to 90%" figures; point to the source without figures, or cut.
- Retrieval: "closest in meaning" assumes ML knowledge; add a short clause such as "the search tool handles how; the next lesson builds one".
- Between steps: the web-server analogy is not shown to be known; keep only with a clause of explanation, or use the plain statement.
- Retrieval section: add one sentence saying what retrieval saves in tokens, so cost is taught for all three places.
- Add a one-line rule at the end of "Between sessions", before "Your turn" (short-lived or always-needed text stays in the window; large reference text is retrieved; facts that outlast a visit are saved as notes), so the summary recaps something already taught.

## lesson-quality-reviewer (Findings: 6)
- Between steps, short version: "client" is jargon. Use "the program sends the whole session again each time."
- Retrieval: cut the "retrieval-augmented" sentence (see above).
- Go further: define or drop the unexplained terms (context rot, server-side compaction, caching, latency).
- The context window, detail paragraph: too many ideas. Split it into two short steps: the window and its limit first, then what counts toward it.
- Worked example 2 box: move compaction and rejection out (see above).
- Retrieval, detail paragraph: two designs (pointers with a fetch tool; chunk search by meaning) but only chunk search has a worked example. Give the pointer design a one-line example, or keep only one design here.
