# Review pass 1

## lesson-fact-checker

1. S5, "Elastic describes the ahead-of-time style this way: the model performs semantic retrieval against a store and injects the most relevant results into the prompt as context". Elastic's sentence is about retrieval the LLM triggers on demand ("When the LLM needs information beyond what's in the prompt or its built-in training ... it performs semantic retrieval against Elasticsearch and injects the most relevant results into the prompt as context"). That is not the ahead-of-time style. Fix: cite Elastic's pre-model pattern for ahead-of-time, or say Elastic describes model-triggered retrieval.
2. S5, paragraph ending "(AWS Well-Architected)": "Looking things up at runtime is slower than reading pre-computed data. An agent without proper guidance can waste context by misusing tools and chasing dead ends." come from the Anthropic article, not AWS. Fix: cite Anthropic for those two sentences and AWS for the coarse-retrieval sentence.
3. S2, "The AWS guidance contrasts the full-history approach with retrieval that is selective rather than bulk": AWS lists these as two separate bullets with no contrast. Fix: say AWS lists both, or drop "contrasts".
4. S4, "It also lives outside the context window": Elastic says "usually stored externally". Fix: "usually lives outside the context window".
5. S4, "Short-term memory ... is reset or cleared when that session ends": Elastic adds "unless it is explicitly saved elsewhere". Fix: add the exception.

Findings: 5

## lesson-pedagogy-reviewer

1. Section 2 Check yourself ("A request takes 6 loop steps..."): option "Drop the student's question from every later call" clashes with the stem's "without losing the answer". Fix: use a plausible cost-cutter that loses something less obviously, such as "Drop the calendar result from every later call".
2. Section 3 Check yourself ("The chat is near the limit and you must compact it..."): option "Every message, every lookup and every reply, kept word for word" clashes with "must compact". Fix: make it a real but weak summary, such as "Student wants the laser cutter; all lookups kept in full, constraints left out".
3. Section 5 Check yourself ("Pick the best style for each..."): option "(a) on demand; (b) always loaded; (c) loaded at start" assumes the 200-page manual is always loaded, which the lesson rules out. Fix: put the error on a less obvious item and keep the manual on demand in every option.
4. Section 1 Check yourself: the correct option is the only "All five" answer and the only one listing every item; the wrong option "Only the student's question and the reply" is the only one with an absolute. Fix: partial sets of similar size, such as "Question, tool result, reply and system prompt, but not tool definitions"; drop "Only".
5. Section 2 Check yourself: the wrong option is the only one with an absolute ("every"); the correct option is the only one with a condition ("once its setting is kept"). Fix: give wrong options similar conditions and remove "every".
6. Section 3 Check yourself: the wrong option has repeated absolutes, the correct option is longest and the only one with concrete specifics, and the vague "...; done" ending marks the other wrong option as weak. Fix: give all three options the same kind of detail, each wrong one missing a different needed fact.
7. Section 4 Check yourself ("Sort five facts..."): the correct option "Save 1 and 5; this visit 2 and 3; do not store 4" is a blend of the other two and the only one that sorts every fact sensibly. Fix: shuffle which facts each wrong option gets right.
8. Section 5 Check yourself: the correct option is built from the other two. Fix: vary each wrong option on a different item.
9. Section 2 Check yourself: "Trim one sentence out of the system prompt" is obviously small next to the 3,000-token page. Fix: make it a medium-size item, such as "Shorten the tool definitions by a third".
10. Section 4 Check yourself: option "Save 1 and 4; this visit 2; do not store 3 and 5" fails on its face (leaves fact 3 unplaced, discards "pending"). Fix: place all five facts and make the mistake subtler.
11. Section 5 Check yourself: option "(a) always loaded; (b) on demand; (c) on demand" can be argued, and the stem never defines "loaded at start" as its own style. Fix: rename styles ("kept in context", "loaded at visit start", "fetched when a question needs it"), or ask where each item belongs among the three boxes.
12. Section 4 Check yourself: fact 2 ("Today's Friday only request") is ambiguous. Fix: add "for this visit only".

Findings: 12 (the reviewer's report counted 13; 12 are listed above as the reviewer wrote them)

## lesson-alignment-reviewer

1. Whole lesson: section times add up to 35 minutes (3+5+5+5+5+5+5+2) but the requested length is 30. Cut about 5 minutes: the third example in s5, the table's last row, and one of the two analogies in each section.
2. s4: drop the "save note" tool option (tool definitions not yet met); move to "Go further".
3. s4: reduce the AWS lifecycle sentence to "keep notes small and delete stale ones" and drop the quotation, or move to "Go further".
4. s5: cut the table row "Setup (my reading)" (own inference, brings in tool-guidance design).
5. s5: state the two retrieval styles plainly and keep vendor attributions in "Go further" (comparing companies is out of scope).
6. s1 Example 1: the RAM/disk analogy is not shown to be known. Explain in one clause or swap for Python (variables versus a file on disk).
7. s2 Example 1 (web server and session cookie): not shown to be known. Explain plainly or cut.
8. s4 Example 1 (git commit message) and s5 Example 1 (database index): not shown to be known. Cut; keep the Python variables-versus-file comparison and the book index.
9. s1: cut "images and documents" and the error name "prompt is too long"; keep "a hard cap".
10. s1: "When the API answers, it reports the token counts" assumes API use. Rephrase to "the provider reports token counts", or move to "Go further".
11. s1: "the small pieces of text from your earlier lesson": record 0001 did not teach tokens. Drop the claim and give a short real explanation of a token.
12. s1 Example 2: add one sentence saying tool definitions are text sent to the model on every call.
13. s3: "attention budget" and "diminishing marginal returns" are jargon. Use plain wording.
14. Opening promises "sketch three boxes ... and say what each choice costs in tokens" but "Your turn" is fill-in-the-blank. Add a short task: sort the items into the three boxes and name the token cost of each choice. Also revise the Summary bullet on retrieval to say a fetched section costs its size in tokens on every later call until dropped, plus the time and wrong-page risks.

Findings: 14

## lesson-quality-reviewer

1. Length: hand count about 5,300 words (about 35 minutes), inside the band, but section headings claim 35 minutes in total while the meta tag and opening say 30. Trim claims to total 30 (for example Warm-up 2, sections 5, 5, 4, 4, 4, Practice 4, Summary 2).
2. Tone: S3 and S5 detailed versions and the AWS/Anthropic paraphrases in S2 and S4 read stiffly ("diminishing marginal returns", "Coarse retrieval returns large, low-relevance text...", "session state and durable memory accumulate without a defined lifecycle"). Restate in plain, casual wording; keep one short quote or citation per paragraph.
3. Jargon: "diminishing marginal returns", "attention budget", "semantic retrieval", "injects", "lifecycle", "durable memory" are not needed. Drop or gloss them.
4. Filler: Warm-up Recall 2 answer: "Keep that in mind, because it is the reason this whole lesson exists." Cut or replace with a concrete pointer.
5. Feedback: the Check yourself `data-why` feedback gives a verdict and a reason but no next step, and for wrong picks no gap. Add a short next step to each check answer.

Findings: 5
