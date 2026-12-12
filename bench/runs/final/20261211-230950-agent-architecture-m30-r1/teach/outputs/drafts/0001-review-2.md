# Review 2

## lesson-fact-checker (Findings: 3)

1. "Retrieval": "IBM lists retrieval efficiency among the biggest challenges of memory design" after "Each extra search is another model call". IBM says the difficulty is "optimizing retrieval efficiency, as storing excessive data can lead to slower response times"; it is a key difficulty, not one of the biggest, and IBM does not tie it to extra searches. Say IBM names retrieval efficiency as a key difficulty because storing excessive data slows responses; credit the extra-call cost to Anthropic's "runtime exploration is slower than retrieving pre-computed data" or present it as the lesson's own point. (The alignment reviewer also suggests cutting the IBM clause.)
2. "Retrieval": "Retrieval is one of the most effective techniques for long-term memory, according to IBM". IBM says "One of the most effective techniques for implementing LTM is retrieval augmented generation (RAG)". Name RAG, or drop the claim.
3. "Between sessions": "typically does not retain information beyond the session". IBM says it "does not retain information beyond the session". Drop "typically", or mark it as the lesson's own hedge.

## lesson-pedagogy-reviewer (Findings: 15)

1. s1: "The full 200-page manual, because the model needs it to answer" is contradicted by "no tool has been called". Make the stem neutral ("Before the model writes anything at step 1...") and make the wrong option a plausible belief, e.g. "The manual pages most likely to be needed, because the program pre-loads them".
2. s2: "The model's answer at step 4 is much longer..." is about output while the stem asks about input cost. Make it an input-side belief, e.g. "The step 4 question the student typed is longer than at step 1".
3. s3: three options clear the booking confirmation, which the stem rules out (calendar cannot look it up again; student asks about the booking). Only the correct option survives. Do not give away which item is needed; vary what is kept and why. Wrong options could be "Keep both raw pages, because the student may ask about them again" or "Replace the whole history with a summary, because it is the safest".
4. s5: "Load a large part of the manual, because fewer pages are missed" is ruled out by "you must stay within the small budget". Drop the budget phrase from the stem, or make the option moderate, e.g. "Load the 20 most likely pages up front".
5. s1: the correct option is the longest, the only multi-item list, uses "all", and option 1's "a short greeting" is an odd invented item. Make all four options parallel lists of similar length; one wrong option could be "The system prompt and the question; tool definitions load only when a tool is called".
6. s3: the correct option is the longest and the only one that keeps something. Balance lengths and give a wrong option a keep-and-clear shape.
7. s4: only the correct option has "short", echoing "small budget"; option 3 is the only wrong option combining two items. Use "short"/"small" in a wrong option, e.g. "A short summary of the whole chat", or drop the budget wording from the stem.
8. s5: the correct option is the only one that lets the agent act again ("refine the query") and echoes "vague"; option 2 is the only hedged one ("usually"). Add a wrong option with iteration but a different flaw, e.g. "On-demand search by the agent, because it never misses"; remove "usually" from option 2.
9. s4: "Only the student's name, because the model can work out the rest" is absurd. Use a plausible belief, e.g. "The student's name and ID only, because the status can be looked up in the manual".
10. s2: "The model stores earlier steps and bills for the storage" and "billed once, at a higher price, because it is first read" are implausible. Use realistic misconceptions, e.g. "The model re-reads its own memory of earlier steps, which takes more tokens as it grows".
11. s5: "A keyword search on the word 'print', read once, because it is quick" is near-absurd (matches most of a 3D-printing manual), and its data-why answers a different option ("answering without retrieval"). Rewrite the option or its data-why so they match.
12. s4: option 3 "A copy of the student's last booking and the pages they read" is defensible, since the lesson's table lists past bookings as long-term memory. Remove the booking from option 3, or have the stem say the student passed a safety check during the visit.
13. s5: option 2 "One up-front search..." is defensible (standard practice, hybrid, and its data-why concedes it "can work"). Tighten the stem to say the first search will probably miss, or make the flaw explicit, e.g. "One up-front search, reading only the top page".
14. s1: option 1 "The student's question and a short greeting..." is partly true; only "nothing else is sent yet" is wrong. Fix with finding 5.
15. (Counted in the above) Make sure no option contradicts the stem after the rewrites.

## lesson-alignment-reviewer (Findings: 13)

1. "Retrieval": "and a hybrid of the two" is named but never taught or practised. Cut it or move it to "Go further".
2. "Example 2: a fixed fact or a free-text note?" and the worked example's "Nothing is searched, since a fuzzy search could return the wrong student": a storage-type design choice beyond the objective, and "fuzzy search" is never explained. Keep one short sentence without "fuzzy search", or move it to "Go further".
3. "The trade-offs", Speed bullet: the IBM clause "retrieval efficiency among the biggest challenges" is a vague appeal to a source. Cut it.
4. Section 1: "disk", "RAM" and "runtime that sits in memory before your code even starts" are not shown in NOTES.md. Explain in one plain sentence or simplify.
5. Section 1: "tool definitions ... are 1,200" is used as a cost item before saying what a tool definition is. Add a half-sentence ("the text that tells the model each tool's name and inputs") or point back to the earlier loop lesson.
6. Section 5: quoted phrases "knowledge base", "pre-computed data", "Runtime exploration", "light references, such as a file path or a search query" are uninterpretable to the learner. Explain in plain words or drop them.
7. Section 5, Figure 3 and "Top 3 pages come back": search is a black box. Add one sentence that the lesson does not cover how the search works, or that it returns the best-matching pages.
8. Section 1: "context rot" and "attention" lean on model internals (out of scope). Cut "attention" and keep the plain claim that accuracy drops as the window fills.
9. Opening: "how that history is kept small by clearing or compacting it" but practice covers clearing only. Add a short question on when to summarise rather than clear, or reword the opening.
10. Opening promises a cost reason for each choice, but the summary's notes bullet gives no cost reason and the retrieval bullet says only "price of time". Add the token-cost reason to those two bullets.
11. Summary bullet 3: "short note or a row"; "row" is never taught. Say "short note or saved record".
12. Figure 1 shows step 3 of the 3D printer request with "Manual search + result", but the worked example's step 3 holds "page titles". Align them or relabel the figure's boxes.
13. Practice is only about 4 minutes for a six-part design plus the checks, which looks tight. Consider shortening content, not practice.

## lesson-quality-reviewer (Findings: 5)

1. Examples preference ("only from other fields of computer science"): "Like keeping meeting minutes instead of the full recording" and "Like throwing away the scratch paper once the answer is written down" are not computer science. Use e.g. a log rolled up into a summary or checkpoint for compaction, and evicting a cache or freeing a buffer once read for clearing.
2. Explanations preference (short simple first, avoid jargon): the lead paragraph is one sentence of about 75 words packing four ideas. Split into short sentences. Paraphrase quoted phrases in plain words, or add a one-line plain restatement: "the next turn of inference" (Between steps), "pre-processing all relevant data up front", "light references... dynamically load data into context at runtime", "Runtime exploration is slower than retrieving pre-computed data" (Retrieval).
3. Density preference (one idea at a time): "The context window is working memory" packs window definition, analogy, what counts, tokens, the context-rot misconception and a cost illustration into about 775 words; "Between sessions" packs short- versus long-term memory, notes, fixed-fact versus free-text, and two weak points. Give tokens and cost their own short step, and trim or split the fixed-fact versus free-text choice.
4. Tone preference (casual and friendly): no contractions; textbook register ("The Anthropic engineering team puts it as:", "It is tempting because bigger sounds safer"). Use contractions and chattier phrasing (minor).
5. Feedback preference (what was right, wrong, why, gaps, next steps): the Check yourself reveals give "Yes."/"Not quite." plus the reason but no next step. Add a short next-step line to each reveal (minor).
Whole lesson length: about 4,600 words, about 31 minutes, fits.
