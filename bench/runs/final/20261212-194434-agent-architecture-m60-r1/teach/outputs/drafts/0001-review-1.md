# Review 1: drafts/0001-context-and-memory.html

## lesson-fact-checker (Findings: 5)

1. Section 3, "Content that stays in the history is billed as input on every later request, like the rest of the conversation history (Context windows)". The page says this only about thinking blocks on models that keep them. It does not say it about tool results or content in general. Fix: say the whole input of each call, including the resent history, counts toward the window and is billed as input; or drop the credit (the page's "Input phase" bullet says the input contains "all previous conversation history plus the current user message").
2. Section 8, "'just in time' loading ... progressive disclosure: the agent navigates, step by step, from a contents list to a chapter to a page (Effective context engineering)". The article says navigation "also enables progressive disclosure" and describes discovering context step by step in a file system, "layer by layer". It does not mention a contents list, chapter or page. Fix: present that path as the lesson's own illustration.
3. Section 7, "Growth ... The docs advise tracking memory file sizes and capping how large a file can grow, so a huge note does not itself flood the window." The Memory tool page gives the advice but not the "flood the window" reason. Fix: attribute only the advice to the docs; mark the reason as the lesson's own.
4. Section 3, the quote "invalid request: prompt is too long" is not in the source, which reads: "the API returns a 400 `invalid_request_error` ('prompt is too long')". Fix: quote only "prompt is too long" and name `invalid_request_error` (HTTP 400).
5. Header "Lesson 1 · 60 minutes" and `p3-minutes` of 60, but the section times add up to 83 (5+6+9+10+7+8+9+8+11+7+3). Fix: make the stated section times add up to 60.

Checks 2 (conditions) otherwise accurate; section 3 and section 1 arithmetic correct; uncredited facts: none.

## lesson-pedagogy-reviewer (Findings: 18)

**1. No option contradicts the stem**
- Section 2 Check ("A student who trained on the laser cutter last week..."): "It can recall the training from the earlier visit" and "It knows from training which students visited" are ruled out by the stem's "The program sends only the system prompt, the tool descriptions and this question." Fix: make the stem ambiguous (a short greeting line and the question), or make wrong options plausible beliefs such as "The model keeps a hidden per-user memory that it consults for returning students" or "The conversation ID lets the model look up earlier sessions".
- Section 4 Check ("Your team says: 'Our model has a very large window...'"): "The call will fail because the manuals will not fit" contradicts "very large window". Fix: say the manuals fit; use "The call will be rejected, because a very large window still has a fixed limit".
- Section 8 Check (maximum thickness question): "The model forgot the manual, so it should read it again" contradicts the stem (a page was returned and used). Fix: "The model ignored the retrieved page and answered from its own training".

**2. No option stands out by its form**
- Section 1 Check: "The system prompt, the question and the tool result" is the only option not starting with "Only" and the only one listing every part. Fix: give wrong options the same shape, e.g. "The question and the system prompt, but not tool results".
- Section 2 Check: "Nothing, unless the program puts that record into the call" is the only hedged option and the only one not starting with "It". Fix: give each wrong option a condition of its own.
- Section 3 Check (five-step loop): "Drop the big tool result from the history after step 2" is the only option naming the 8,000-token item, and the longest. Fix: give each wrong option a lever tied to the big result (move it to the system prompt; ask the tool to return it twice as fast; cache it so it is billed less).
- Section 4 Check: "Recall gets worse as the window fills, and every step pays" is the only two-claim option. Fix: make every option single-claim or every option two-part.
- Section 6 Check: the three wrong options begin "In the ..."; the correct one is the only one beginning "In a record" and the only one with a verb pair ("stores and reloads"). Fix: same pattern for all, e.g. "In the student's record that the program saves".
- Section 7 Check: "Per-student storage plus path checks in the program" is the only combined option and the only one naming the program. Fix: make wrong options concrete program-side measures too (logging every file read; encrypting every record with one shared key).
- Section 8 Check: "Retrieval fetched the wrong page; cite it and re-check" is the only option answering both halves of the stem, and the only one with a semicolon. Fix: give each wrong option a cause and an action in one pattern.

**3. No option can be ruled out from the stem alone**
- Section 5 Check: "The list of tools the assistant is allowed to call" is off topic. Fix: replace with a conversation-only fact that is easy to recover, such as "The student's name, which is also saved in their record".
- Section 6 Check: "In the chat history of this week's session" is ruled out by "next week"; "In the model itself, after it is told the fact" is easy to drop. Fix: "In the chat history, which the app keeps and reloads", separated from the record by one detail.
- Section 7 Check: "A size cap on every saved memory file" and "Deleting records that nobody has read lately" are about growth and age, not access. Fix: wrong options about access (a separate password for each student; asking the model to ignore other students' names).
- Section 8 Check: "The student's saved record is out of date for this" and "The window was too small, so make it much larger" can be ruled out from the stem. Fix: wrong beliefs about retrieval ("The manual was split too small"; "The search worked, and the vinyl cutter's number is correct for this machine").
- Section 4 Check: "The model is unable to read pages inside large inputs" is absurd. Fix: "The model reads only the first part of a large input and ignores the rest".

**4. Exactly one defensible answer:** none

## lesson-alignment-reviewer (Findings: 21)

**1. Every section serves the stated objective**
- S3: prompt caching sentences ("Caching can change the price of repeated tokens, but cached prompt prefixes still occupy the window...") and the S4 option "The cost can be cached away, so it is not a worry" are a separate cost topic Riley has not been taught. Cut, or move to "Go further".
- S3: the quoted provider error string; the idea that the call fails or the answer is cut off is enough. Cut the quoted error.
- S6: the paragraph beginning "Anthropic's memory tool documentation describes a tool..." and the `/memories` path detail describe one vendor's product (comparing products is out of scope). State the mechanism alone; move the product reference to "Go further".
- S7: the Privacy and "Separation and path safety" bullets, the "Claude usually refuses to write sensitive information..." sentence, the misconception box ("The model decides what is private..."), and the last Check (path checks) are security hardening of a storage layer; deployment is out of scope. Keep Staleness, and Growth in one line. Replace the last check with one about saving versus not saving.
- S5: the 40-step worked example and the "must not forget" list go slightly past what is needed; consider trimming.
- S8: progressive disclosure and design (c) in the table add a second mechanism beside RAG; keep short, one worked contrast.
- S0: "The big picture in five sentences" has four sentences.

**2. Everything is taught at the learner's level**
- S0, S2-S8 lean on analogies NOTES does not show Riley has ("If you know computer architecture...", "An analogy from your computer-science background", log compaction, stateless web server, process memory versus database, cache or working set, JPEG, database table with a schema, index lookup versus full table scan, eager versus lazy loading). Cut, or give each a one-line plain explanation; keep at most one or two (RAM versus disk, the web server). Cut the "analogy limit" sentences unless the analogy stays.
- S4: "finite resource with diminishing marginal returns" and "attention budget" are quoted jargon with no plain gloss. Explain or drop; "context rot" is enough.
- S6 check answer: "the model's weights do not change from conversations"; weights are untaught. Use "the model itself does not learn from the chat".
- S2 and S3: "system prompt" and "tool descriptions" used undefined in the first example. Add a one-line definition at first use.
- S0 Recall 1 and 2: record 0002 says "the program, not the model, runs each tool" and "every step is a separate model call" are not yet checked, and quiz 0001 is ungraded. Reword as a refresher that states the answer rather than a recall.
- S1: "or even a raw byte", "the tokenizer", "Think of tokens as the bytes of text". Cut the byte reference.
- S7: "capping how large a file can grow" and "periodically deleting memory files that have not been accessed in a long time" are product-doc operational advice. Cut, or keep only that notes go stale and grow.

**3. The opening and the summary match the sections**
- Summary: "Anything that must survive sessions is saved by the program, with caps, expiry, per-student storage and path checks." promotes safeguards the opening never promised. Cut to "and kept up to date".
- Summary: "Clear old tool results or compact to stay in control" has little practice. Add to S9 or drop from summary.
- S9 "Your turn" item 4 ("The safety rules: it depends on size") has no single answer, and item 5 ("saved, and copied into context") is non-obvious. Replace item 4 with a clear-cut item or state the assumption.
- Time budget: sections sum to 83 minutes against 60.

## lesson-quality-reviewer (Findings: 5)

**1. Length**
- Whole lesson: about 10,300 visible words by hand estimate (about 69 minutes), inside the band. Section badges sum to 83, not 60; the header says "About 60 minutes". Fix: rescale the badges to sum to about 60.
- Sections falling short of their claim: S8 (about 1,180 words, claim 11 min), S2 (about 1,000, claim 9), S5 (about 890, claim 8), S6 (about 1,100, claim 9), Summary (about 230, claim 3), Warm-up (about 450, claim 5). Rescaling the badges resolves this; a model answer for the summary's "Say it in your own words" task is suggested.

**2. Follows PREFERENCES.md**
- Feedback: every Check yourself answer and the S9 "Your turn" solution give right/wrong plus reason but no next step. Fix: add a one-line next step after each.
- One idea at a time: S3 "The detail" packs history resend, billing per resend, caching and the overflow error; S7 packs notes, compaction interplay, growth, staleness, privacy and path safety. Fix: trim each to one idea; move the rest to "Go further".
- Tone: textbook-formal in places ("The mechanism, not the product, is what to take away."; "finite resource with diminishing marginal returns"); long near-verbatim documentation passages in S3, S4, S6, S7. Fix: paraphrase conversationally and keep the citation link.
- Short version jargon: S5 short version uses "compaction" and "lossy" with a brief gloss; S4 short version uses "window" before the section introduces it. Fix: lead with the plain idea and name the term afterward.
- Sentence limits apply to chat replies; noted, not a finding.
