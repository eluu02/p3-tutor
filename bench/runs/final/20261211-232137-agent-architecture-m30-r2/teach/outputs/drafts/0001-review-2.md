# Review 2: drafts/0001-context-and-memory.html (revised)

## lesson-fact-checker (Findings: 1)

- Section 3, "Two ways to trim", Compaction bullet: "It frees the most room, but it is lossy: overly aggressive compaction can lose subtle but critical context…" (credited to Effective context engineering). The article does not say compaction "frees the most room" nor call it "lossy"; it describes compaction as distilling "the contents of a context window in a high-fidelity manner", and calls tool result clearing "one of the safest lightest touch forms of compaction". Fix: remove "It frees the most room", or state it as the lesson's own reasoning; say the article names tool-result clearing as a light form of compaction and that its warning is about "overly aggressive compaction".

## lesson-pedagogy-reviewer (Findings: 14)

- Section 1 check: the correct option is the only one with no "but not X" clause and is the union of the other lists. Make wrong options differ in kind, e.g. "Only the student's message and the answer", "Everything except the tool definitions, and also the model's training data", "Messages and tool results, plus the system prompt only on the first call"; keep the correct option's length and pattern similar.
- Section 2 check: "About 36,000" and "About 30,000" can be dropped by rereading the stem ("page arrives after call 2"). Build wrong numbers from real errors, or change the stem to "the page comes back from the tool during call 2". The correct 24,000 is the median of the five numbers; shift the set (e.g. 12,000, 18,000, 24,000, 36,000) so it is not central. Give every option a short gloss, or none.
- Section 3 check: the stem sentence "The manual pages never change, so fetching one again returns the same text" gives away the reasoning for the clearing option; drop it from the stem, or make the option "Clear old manual-page results, since pages can be fetched again". The correct option is the only one with "alone" and the only one discarding the original text; add "alone"/an absolute to a wrong option or have another option visibly discard material. "Keep the short safety sheet in the system prompt on every call" is off-topic; replace with a trimming plan that also looks safe, e.g. "Keep the last 10 messages word for word and drop everything before them". "Write the student's choices to a note, then clear old tool results" can be argued as a second answer (notes can omit a detail; calendar results can change); say in the option what is saved ("Copy the student's choices word for word into a note, then clear only the manual-page results") or reword the stem to "Which plan keeps only a lossy version and drops the original?".
- Section 4 check: remove "The manuals are always available through search" from the stem (it rules out the manual-page option up front); let the learner decide, or move the fact into the option. "A 2,000-token summary" can be ruled out on size; use "A three-line summary of last Tuesday's chat". "Student 4471 asked about the band saw's blade speed on 3 October" could be argued as useful; add a condition to the stem such as "Which one is a fact the assistant cannot get anywhere else and will need to act on next time?".
- Section 5 check: with "without exception", "each question needs only a few pages", "short"/"long" in the stem, the three wrong options can be dropped by rereading it. Reduce what the stem gives away (e.g. "A safety sheet that every answer depends on, and 40 manuals") and make wrong options plausible beliefs: "everything in the system prompt because the window is big enough", "everything retrieved, for consistency", "the sheet retrieved only when the question mentions safety". The correct option reads as the compromise (the lesson names "hybrid"); add a plausible mis-assigned hybrid, e.g. "The sheet retrieved when the question mentions safety, manual chunks up front".

## lesson-alignment-reviewer (Findings: 8)

- S2: cut the "Prompt caching (a later lesson) can make re-read input cheaper..." sentence, or move to "Go further".
- S3: cut the automatic-clearing clause ("which can be done automatically when the context approaches its token limit"), or move to "Go further" with the Managing context link.
- S4: cut "with your code (client-side) doing the work through tool calls" and "a directory in your own infrastructure" (vendor memory-tool framing).
- S5: trim "lightweight identifiers (file paths, stored queries, web links)" to file paths and section names.
- Warm-up Recall 2 ("who actually ran the tool?"): record 0002 says it is not yet checked whether Riley knows the program, not the model, runs each tool. Reword as a short explanation, or put the fact in the answer as new.
- S3 and summary: "lossy" is never defined; say in plain words "some detail is thrown away" before using it.
- S4: cut "also called agentic memory".
- S5: the only check tests up-front vs on-demand, not the chunk-loses-its-machine-name point that the opening and summary stress. Add a short check or practice sub-question on spotting the look-alike chunk and fixing it by tagging.
- Summary "Clearing is cheap": add the qualifier that this holds only when the source can be fetched again.

## lesson-quality-reviewer (Findings: 4)

Length: about 5,600 to 5,900 words by hand count, inside the fitting band; no finding. Section times sum to 30.

- Section 4, "Notes": opens with a definition. Put a plain two-sentence version first ("the agent jots down facts in a file and reads them back next time"), then the formal one.
- Section 5, "Up front or just in time": opens with the jargon-heavy paragraph; lead with the plain laser-lens example or a one-to-three-sentence simple version, then the detail.
- Section 4 detail: "(client-side)" is unexplained jargon in a long sentence; split into two short sentences and say "run by your own code, not by the model" (this overlaps the alignment finding on client-side).
- Section 2 `history` / `while True` code block: add a short line-by-line walkthrough (what `history.append`, the final-answer `break` check and `run_tool` each do).
