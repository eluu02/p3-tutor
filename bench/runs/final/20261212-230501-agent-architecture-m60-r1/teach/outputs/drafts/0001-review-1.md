# Review 1 of drafts/0001-context-and-memory.html

## lesson-fact-checker (Findings: 7)

1. Section 2: the docs say "billed as input tokens, like the rest of the conversation history" only about kept thinking blocks. The general claim that resent history is billed again each step is the lesson's own inference; present it as such, or cite pricing/caching docs.
2. Section 5: AWS BP01 supports classifying memory as short-term or long-term; it does not say "most applications need both". Delete that clause.
3. Section 7: the $1.02 per million document tokens is an estimate under stated assumptions (800-token chunks, 8k-token documents, 50-token instructions, 100 tokens of context per chunk). Name the assumptions or call it an estimate for that configuration.
4. Section 7 "In short" box and Summary: "needed" / "required" is stronger than the source ("as your knowledge base grows, you'll need a more scalable solution"). Use "the typical solution"; compaction and notes are also options.
5. Section 7 first paragraph: "do not fit within the context window ... retrieval is the typical solution" is not in the source; paraphrase the source or mark it as the lesson's gloss.
6. Practice, worked example "Rough cost": 500 tokens per page conflicts with the source's ratio (about 400 per page: 200,000 tokens for about 500 pages). At 400, 150 pages is about 60,000 tokens, total about 360,000, ratio about 21 times, not "25 to 30". Fix the figure or say it is deliberately above the source's ratio.
7. Practice, worked example step 2: 1,650 + 100 + 30 = 1,780, not 1,850. Recompute steps 3 to 5 from the stated components (step 3 would be 2,180) and the 16,850 sum. The other sums (section 2 examples, Figure 2, "Your turn" 11,490) are correct.

## lesson-pedagogy-reviewer (Findings: 20)

1. No option contradicts the stem:
   - S3 check (400 pages): "The model would refuse any input of that size" clashes with "say, they fit in the model's window". Make it a belief the stem leaves open, such as "The model reads only the first part of a long input, so the later pages would be ignored".
   - S7 check 1 (150 pages): "Retrieval is required, because manuals are long documents" contradicts the stem's "well under the size the source gives for skipping retrieval". Drop the size hint or change the option.
   - S5 check (Sam): "Keep Sam's training status in this chat's thread" assumes a single chat though Sam returns next week. Use "in the thread state, which the framework saves for you".
   - S4 check (booking finished): "A manual passage already used for an answer" assumes a manual lookup the scenario lacks; add the lookup to the scenario or swap the option.
2. No option stands out by its form:
   - S1 check (step 3): "Nothing at all from the earlier call" is the only non-list catch-all. Make all four the same kind of statement.
   - S3 check: the correct option is the only one with two reasons joined by "and"; wrong options carry extreme words ("refuse any", "permanently memorize every", "too cheap"). Balance them.
   - S4 check: distractors carry cue words ("raw", "finished", "already used"); the correct option is the only specific student fact. Neutralise wording; make one distractor a short fact too (for example "The student's name").
   - S5 check: the correct option is the only two-action design; the wrong ones are the lesson's own misconceptions. Add a plausible two-step wrong design (for example "Save the whole chat transcript, then paste it in at the start").
   - S6 sort 2 and sort 5: the correct options are the only ones that differ from bare bin names ("Long-term, read from the record", "Long-term, as a note"). Use bare bin names and test "read from the record" separately.
   - S7 check 1: the correct option is the only hedged, longest one. Add a hedged wrong option; equalise lengths.
   - S7 check 2 ('LC-60 E21'): the correct option is the longest and the only hedged combined one. Offer "Exact-word search" vs "Meaning search" plus a wrong combined option (for example "Meaning search first, then exact-word search only if nothing is found").
3. No option can be ruled out from the stem alone:
   - S7 check 2: "No search: put every chunk in the window" is not a kind of search; use a real kind such as "Browse the manual's table of contents by hand".
   - S3 check: "Caching would make the repeated pages too cheap" is ruled out by its form; use "free, so the cost problem goes away".
   - S3 check: "permanently memorize every page" is implausible; use "remember the manuals for the student's next visit".
   - S5 check: "Set a larger context window for every new chat" is absurd; use "a model with a longer memory, so Sam's old chat is still available".
4. Exactly one defensible answer:
   - S6 sort 3 (booking dialogue so far): "Context only" is defensible; sharpen bins ("Context only: dropped after this one model call") or add that the student may return to the same chat.
   - S6 sort 4 (half-finished plan): "Short-term" is defensible since thread state holds all agent state; say the plan is only needed for this one step or define the bins.
   - S4 check: the confirmed slot can be re-fetched from the booking system; state that the booking system cannot be queried again, or reword to "which fact exists only in this conversation".
   - S7 check 1: "paste everything" is arguably simplest when the manuals fit; tell the learner in the stem to consider cost and recall.

## lesson-alignment-reviewer (Findings: 22)

1. Every section serves the objective:
   - Section times add up to 79 minutes (4+9+9+7+8+8+8+11+12+3) but the lesson is 60. Cut items or shorten S6 sort and S7 detail until it fits.
   - S2 caching aside: billing feature the objective does not need. Cut or move to "Go further".
   - S5 checkpointer/store framework terms: keep the short-term/long-term split, drop the framework terms from the body, keep the link in "Go further".
   - S6 AWS "single undifferentiated tier" paragraph and five-item sort: long, and the "Context only" bin duplicates S4. Shorten to about three items or fold into practice.
   - S7 contextual-retrieval fix and the $1.02 figure: vendor technique and price (comparing vendors is out of scope). Keep one sentence that preparing the index is a one-time cost; move the rest to "Go further".
   - S7 "BM25": name goes beyond the objective; say "exact-word matching".
   - Summary last bullet (workflows vs agents, multi-agent): belongs to later objectives and is not taught here. Cut or reduce to "next lesson: workflows versus agents".
2. Taught at the learner's level:
   - S1 "RAM versus disk" and "HTTP is stateless / session cookie": NOTES.md does not show Riley knows these. Explain briefly or keep only RAM.
   - S2 compiler analogy: assumes compiler knowledge; cut.
   - S3 "working set", "CPU cache", "thrashing": systems terms not shown; cut the cache bullet or explain.
   - S4 "eviction policies": simplify to "keep the last N versus keep what is needed"; keep the JPEG line.
   - S5 "session cookie versus a row in a database": shorten or explain.
   - S6 "README or handoff file", "cache goes stale": by S6 about eight outside analogies are used; cap at about three.
   - S7 "vector database", "embedding models", "RAG", "database index": never explained. Say "search by meaning"; keep RAG only as a name; drop or explain the index bullet (also in Check 2 feedback).
   - S7 "Where retrieval goes wrong": keep "chunks lose context" and "exact codes can be missed"; cut the cost paragraph and shorten "just in time" to two sentences, or move to "Go further".
   - Warm-up Recall 2 (who runs the tool): learning record 0002 says "Not yet checked" and quiz 0001 is ungraded; reframe as something to check.
   - S1 "images and documents": cut.
3. Opening and summary match sections:
   - Practice does not ask Riley to choose a search type; add a "Your turn" prompt such as how to search for a student who types 'LC-60 E21'.
   - Summary bullet 3 omits the rule that changeable facts such as training status are read from the real record, not a note. Add it.
   - Summary last bullet: cut (see above).

## lesson-quality-reviewer (Findings: 8)

1. Length: about 8,900 visible words (about 59 minutes), which fits. But `section-time` values sum to 79 minutes against 60 in the header. Rescale labels to about 60, or add words to short sections (warm-up about 2 of 4 min, summary about 1.8 of 3, S3 about 4.9 of 7, S4 about 4.8 of 8, S5 about 5.1 of 8, S2 about 5.6 of 9).
2. PREFERENCES.md:
   - S1, S3, S5 introduce new ideas without a worked example; add one each in the style of the S2 and S4 worked boxes. S6 and S7 also lack a labeled worked example; add one short worked box to each.
   - S7 names BM25, embedding models, vector database, semantic similarity; the preference is big-picture only. Use "exact-word matching" and "matching by meaning".
   - S7 packs too many ideas; split or cut the setup-cost paragraph. S6 mixes notes, staleness, AWS tiering and a five-item sort; move the AWS paragraph into the sort or cut it.
   - Tone: stiff, quote-heavy phrases ("The engineering source for this lesson says that...", "The docs are clear on what this does and does not do", "The AWS design guidance also asks you to...") and the filler closing "Anything unclear? Ask me in the chat; ..." should be plain, direct and trimmed.
   - Feedback: Check feedback ("Yes." / "Not quite." plus reason) and the "Show a solution" block give no next step; add a one-line next step after each.
