# Fixes for lesson 0001

## Pass 1

Fact-checker
- S5 Elastic ahead-of-time: removed the Elastic paragraph; the two styles are stated plainly with Anthropic as the source.
- S5 AWS paragraph: Anthropic now cited for the slower-runtime and dead-end sentences; AWS only for coarse retrieval.
- S2 "contrasts": now says the AWS page also lists selective retrieval.
- S4 "lives outside": now "usually stored outside".
- S4 short-term memory: added "unless it is explicitly saved elsewhere".

Pedagogy
- S1 check (1, 4): options rewritten as partial sets of similar size, no "Only"; data-why updated.
- S2 check (5, 9): wrong options now a still-needed calendar result and a one-third cut of the tool definitions; no "every"; data-why updated.
- S3 check (2, 6): all options now real summaries of the same detail, each missing a different fact.
- S4 check (7, 10, 12): five facts all placed in every option, mistakes subtler, "for this visit only" added.
- S5 check (3, 8, 11): styles renamed in the stem, manual on demand in every option, each wrong option varies a different item.

Alignment
- 1: section times now 2+5+5+4+4+4+4+2 = 30. Cut the third s5 example and the last table row. Left one analogy per section in place, since PREFERENCES.md asks for other-CS-field examples.
- 2, 3: removed the "save note" tool option; AWS lifecycle quote cut to "keep notes small and delete stale ones".
- 4: cut the "Setup (my reading)" row.
- 5: styles stated plainly; vendor comparison gone from s5 (Elastic stays in s4 and Go further for definitions).
- 6, 7: RAM swapped for Python variables vs files; cookie explained in a sentence.
- 8: cut git commit and database index.
- 9, 10, 11: cut images and documents, the error name, API-answers wording; added a short token explanation.
- 12: added that tool definitions are text sent on every call.
- 13: "attention budget" and "diminishing marginal returns" reworded in plain terms.
- 14: added a sort task to "Your turn" with token costs and a solution line; summary bullet now says a fetched section costs its size on every later call.

Quality
- 1: times total 30.
- 2, 3: AWS and Anthropic paraphrases in s2, s3, s4, s5 restated plainly; jargon dropped or glossed.
- 4: filler in Recall 2 replaced with a pointer to Section 2.
- 5: every data-why now ends with a next step and, for wrong picks, the gap.

All required points P1-P10 are still taught (P10's hybrid sentence moved into the s5 detailed version).

## Pass 2

Fact-checker
- S5 hybrid: now "the article says the most effective agents might employ a hybrid strategy".

Pedagogy
- S2 check: sizes in the stem, four options with the same shape, wrong ones now question, system prompt and tool definitions; data-why updated.
- S1 check: three same-shape lists with a parenthetical each.
- S3 check: split into a rot check and a compaction check; wrong compaction options are plausible summaries missing a different fact.
- S4 check: all options "Save ...; this visit ...; leave out 4"; transcript mistake replaced; fact 3 marked cheap to fetch again.
- S5 check: boxes defined by where the item lives; added a wrong option using all three boxes.

Alignment
- 1: compaction added to the opening promise and to Your turn step 5; "cleaned up" sentence merged into the compaction paragraph (P5, P6 kept).
- 2: left the cookie example; it is explained in plain terms and gives the CS pairing PREFERENCES.md asks for.
- 3, 14: comparison table replaced by one paragraph with made-up token figures.
- 4: confident-number clause cut.
- 5: warm-up reworded as "what you may remember"; Recall 2 pre-empt cut.
- 6: "refused" cut; provider line reworded.
- 7: tool definitions explained in the detailed version.
- 8: "linearly" removed; total grows faster stated.
- 9: check rewritten, no calendar result.
- 10: made-up note paragraph cut to one sentence; Elastic definitions kept (needed for P7).
- 11: jargon rewritten.
- 12: step 7 shortened; token costs moved to the solution.
- 13: section times left; the self-explanation prompt is short.
- 15: prompt now asks for box and token cost. 16: Next up now mentions several agents.

Quality
- 1, 2: Section 5 example is now a database index.
- 3: Section 3 has separate checks for rot and compaction.

All required points P1-P10 still taught.
