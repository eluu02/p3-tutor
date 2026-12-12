# Review 2: drafts/0001-context-and-memory.html (revised)

## lesson-fact-checker (Findings: 5)

1. S8: the article does not say just-in-time loading enables progressive disclosure; it says "Letting agents navigate and retrieve data autonomously also enables progressive disclosure" and "Agents can assemble understanding layer by layer." Fix: write that letting agents navigate and retrieve data autonomously also enables progressive disclosure, so the agent assembles understanding layer by layer.
2. S6: the Memory tool page says "The `/memories` path is a prefix that your handler maps onto real storage, such as a per-user directory or keys in a database." The lesson calls it "just a label" and says "per-student". Fix: say the path is a prefix the handler maps onto real storage, such as a per-user directory (here, per student) or keys in a database.
3. S3: "billed again" holds at full price only when prompt caching does not apply (Context windows: "prompt caching changes what you pay for those tokens, not whether they count"). Fix: add "at full price unless prompt caching applies".
4. S2 misconception box: "The model was never given your laser cutter's manual in training." is uncredited and not certain. Fix: "the model has no reliable copy of your manual from training, so the page must be in the window."
5. S4: "the model's grip on what is in the middle of a huge pile gets looser." Sources say recall decreases as token count grows, not that it is specific to the middle. Fix: drop "in the middle of".

Quotes and numbers: none.

## lesson-pedagogy-reviewer (Findings: 17)

**1. No option contradicts the stem**
- S8 (maximum thickness): "The search worked, and the vinyl cutter's number is correct for this machine; keep the answer" clashes with the stem (the page returned is the vinyl cutter's, for a laser cutter question). Fix: "The search worked: both machines list a maximum thickness, so the number is close enough; keep the answer".
- S8: "The model ignored the retrieved page and used its own training; add a stronger prompt line" clashes with the stem (the model answers with the page's number). Fix: "The model read the right page but misquoted it; add a prompt line to quote exactly".
- S3 (five-step loop): "Shorten the final answer, leaving the 8,000-token result in place" clashes with the stem (the question is about input tokens; the final answer is output). Fix: an input-side option such as "Shorten the student's question from 20 tokens to 10".
- S4: "The call will be rejected, because a very large window still has a fixed limit" assumes the manuals do not fit. Fix: say in the stem that the manuals fit, or reword to "The call will be rejected once the history grows past the window".

**2. No option stands out by its form**
- S1: the correct option "The question, the system prompt and the tool result" is the union of two wrong options and the only one listing all three parts; "The question, and nothing else" is the only absolute. Fix: build every option as a set of two or three parts; match the correct option's size or add a wrong belief such as "everything except the model's own answer".
- S2: the three wrong options each assert a mechanism; the correct one is the only one starting "It knows nothing" and the only one with "unless". Fix: same shape for all, e.g. "It knows nothing, because each call starts empty" against "It knows it, unless the program removes the record".
- S4: the correct option is the only one phrased as a degree ("less reliably"); two wrong options carry absolutes. Fix: soften the wrong options ("tends to skip the middle", "the manuals are cheaper after the first call") or put an absolute in the correct one.
- S5: every wrong option carries a recoverability cue ("already read", "fetched ten steps earlier", "also saved in their record"); the correct option has none. Fix: neutral qualifier on the correct option, and make each wrong option a fact actually at risk but less so (e.g. a calendar booking the student only mentioned).
- S7: the correct option is short, specific and quoted (name, date, signer); the wrong options are bulk. Fix: equally specific short wrong options, e.g. "'Riley asked about 3 mm plywood'", "'Friday 2 pm slot is free'".
- S8: the correct option is the longest and the only one with two actions. Fix: give every option two parts, or shorten the correct one to "The search returned the wrong machine's page; re-check it".

**3. No option can be ruled out from the stem alone**
- S3: "Ask the tool to return the 8,000-token result twice as fast" is off topic. Fix: "Ask the tool to format the 8,000 tokens as a table".
- S6: "In the system prompt, which stays the same for all students" is ruled out by the per-student fact. Fix: "In the system prompt, which the program edits to add Riley's status".
- S5: "The student's name, which is also saved in their record" gives away that it is recoverable. Fix: "The student's name".
- S2: "It recalls the visit, because the model keeps a hidden memory for each returning student" is implausible. Fix: "It recalls the visit, because the chat app keeps the old conversation open".

**4. Exactly one defensible answer**
- S2: "It can look up the old session itself, because the model can search past sessions on its own" is arguable given S6's memory tool. Fix: say in the stem that no memory tool is configured, or reword to "without any tool or program involvement".
- S6: "In the session's chat history, which the model carries into next week" is arguable because a program could save and reload chat history. Fix: say "which ends with the session" in the stem, or word it as the model itself keeping it.
- S4: "strongest objection" is open to argument (resend cost is also strong; a fixed limit is arguable for 180,000 tokens). Fix: state that the manuals fit, and ask for the objection that holds even then.

## lesson-alignment-reviewer (Findings: 13)

**1. Every section serves the stated objective**
- S3: "`invalid_request_error`, HTTP 400" is an API specific. Keep "the request is rejected".
- S5: "tool result clearing: removing old tool results in agentic workflows" is a product term. Say "drop old tool results"; keep "compaction" as the one new term. (Minor.)
- S7: "check every path the model asks for, so a request can never reach another student's record" is implementation security. Keep "the program enforces privacy, per student"; cut the path-checking clause or move it to "Go further".
- S7: "the docs advise tracking file sizes and capping how large a file can grow" is product guidance. Keep the idea that notes grow and cost tokens to load; cut the docs reference.
- S9 item 2, "Friday's calendar results: context": the lesson defines "retrieved on demand" as a large store searched for passages, so the learner is never told how to place tool-fetched data. Add a sentence to the rule such as "Tool results are fetched on demand but live in the window while used", or swap the item.

**2. Everything is taught at the learner's level**
- S3: "a lot like a stateless web server... the client sends the full session state" is not shown to be known. Add one plain sentence or cut.
- S4: "attention" is a model-internals term (no ML background; model math out of scope). Replace with "the model's ability to find details"; drop "attention budget" wording, including in the Go further blurb.
- S7: "Three matter for Riley" is ambiguous because the example student is also named Riley. Rename the example student and say "three matter here".
- S7: "The docs say Claude usually refuses to write sensitive information, but 'usually' is not a guarantee" is a product behaviour claim. Cut it; state that the program, not the model, enforces privacy.
- S6: "The model can be given a way to create, read, update and delete such files... (Memory tool)" is product-specific. Move to "Go further".
- S8: "just in time loading" and "progressive disclosure" are jargon on top of the contents-list example. Keep the contents-then-chapter-then-page idea; cut the two names or explain in one line.
- Warm-up: "Two ideas from the agent-loop session carry straight into this lesson" overstates what is known (record 0002; quiz 0001 ungraded). Soften to "the next two points matter here".

**3. The opening and the summary match the sections**
- Opening: the "sort every piece" promise is weakened by the calendar placement gap (see S9 item 2).
- Summary bullet 3, "kept up to date": staleness is thinly taught with no practice. Keep the recap light or add a practice item on dating or expiring a fact.

## lesson-quality-reviewer (Findings: 3)

**1. Length:** none. About 9,300 visible words (about 62 minutes, ratio about 1.03); section badges sum to 60.

**2. Follows PREFERENCES.md**
- S7 detail runs to about 18 sentences, and S3 and S8 to 16-17. The limit is scoped to chat replies, so low severity; split into two ideas or trim to 15.
- S5 ("like working from the minutes of a long meeting"), S7 ("a form with fixed fields versus free writing") and S8 ("like using a book's index") are not computer-science analogies. Replace with computer-science ones (log compaction or checkpoint; typed schema versus free-text field; database index). Low severity.
- Tone: mostly formal textbook register ("The practical consequence is that...", "Neither is free.", "Two consequences follow."). Loosen with more direct second-person phrasing and contractions, especially in the "detail" paragraphs.
