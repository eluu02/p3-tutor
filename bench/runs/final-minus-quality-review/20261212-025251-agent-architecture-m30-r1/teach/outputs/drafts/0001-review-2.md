# Review 2

## lesson-fact-checker

Findings: 5
1. s3 Clearing bullet: the docs say only "Tool result clearing: Clear old tool results in agentic workflows", not that the aim is to stay inside the window; the same page calls server-side compaction "the primary strategy for context management". State what the docs say.
2. s5 second paragraph and Summary: just-in-time loading is not "the same idea" as RAG; the engineering post presents it as a strategy that augments retrieval systems, with hybrids. Present it as a related approach credited separately, or cut it.
3. s3 Compaction: "the summary plus recent items" generalizes Claude Code's "five most recently accessed files". Word it as the summary only, or credit Claude Code for the files.
4. s4 "Two more safeguards": the docs say Claude "usually refuses" to write sensitive data; for stronger guarantees the application should validate. Say "usually refuses, but for a guarantee your application must validate before writing".
5. s4 misconception box: "If it seemed to remember, your program loaded something into the context" is too absolute; with the memory tool the model asks for a read and the program serves it. Reword to "your program either loaded something, or served a memory read the model asked for".
Checks 3, 4, 5: none.

## lesson-pedagogy-reviewer

Findings: 15
Section 1 check (call 2, "with no notes loaded"):
- Option "...plus the notes saved from earlier visits" contradicts the stem's "no notes loaded". Change the stem to "with the training note loaded in some calls" or drop "no notes loaded".
- Correct option is the longest and a strict superset of two others; make distractors similar in length and different in kind (omit tool definitions; omit the answer; add training data).
- The marked answer omits the model's own tool request from call 1, though Figure 1 and Example 2 say it counts, and the stem says "complete". Add it to the correct option or change "complete".
Section 2 check (5-call request, 8,000-token result):
- "Five times, for 40,000 tokens, because the whole request re-sends everything" clashes with the result arriving after call 1. Use a belief that does not contradict the stem, e.g. "Five times, because every call in the request is billed for it once it exists", or move the arrival before call 1 and add a "Six times" distractor.
- Correct option is longest and the only one spelling a range; give each wrong option a comparably specific clause.
Section 3 check (before compacting, Sam):
- Correct option is the only state-of-affairs and the only "not yet"; write all four as states or permissions, with plausible non-blocker distractors, "not yet" on only one.
- "Sam asked about the bandsaw twice" and "first question was about blade tension" are plain trivia; use distractors that could be held as important, e.g. "Sam is working on a bandsaw project", "Sam booked the laser for Friday".
- "Sam prefers short answers" is arguably note-worthy; change the stem to "which fact would cause a wrong or unsafe action if lost", or use a plainly low-stakes fact.
Section 4 check (what goes in Sam's note):
- Options 1 and 2 are mirror images; make a distractor with a different mix, e.g. "Note holds Sam's training and Friday's slots; a tool fetches the manual page".
- "Note holds only Sam's name; the model works out his training from the conversation" is absurd and ignores the "looked up fresh" half; replace with e.g. "Note holds everything about Sam, including Friday's slots; no tool needed, to save calls".
- "Note holds Sam's training and a summary of each manual he used" is arguably acceptable; make it clearly worse (full text of each manual) or change the stem to "which split avoids a growing note and a stale copy".
Section 5 check (150 pages):
- Three options are designs, not "a step before choosing one". Change the stem to "Which design should you pick for 150 pages on a tight budget?" and put count-first in the correct option, e.g. "Load them all only if a token count shows they fit, otherwise retrieve".
- Remove the absolute "any window" ("150 pages will not fit in any window"); soften to "150 pages is too long to put in a prompt, so retrieval is needed".
- Make the other options similarly step-like or design-like, same register.

## lesson-alignment-reviewer

Findings: 18
- Cut the "Clearing old tool results" bullet to one clause or move it to Go further; keep compaction only as the reason notes exist. Trim the matching Summary bullet 2.
- Move "just in time" (second retrieval pattern, "same idea used on demand") to Go further or cut it; remove from worked example Step B ("just-in-time lookup") and from Summary bullet 4.
- Cut the thinking-blocks quote in s2 Example 2; reduce prompt caching to one plain sentence or move it to Go further; also cut caching from s5 Example 3 and from the quiz distractor.
- Cut "Two more safeguards" line in s4 or move to Go further.
- s5 Example 2: keep the label-every-chunk fix but drop the source's "traditional retrieval removes context when encoding" framing.
- Summary's closing preview of other objectives: keep to one line.
- s1: tokenizer estimate caveat is a product detail; say a counter exists and is approximate, move the docs detail to Go further.
- s1: "RAM versus disk" analogy is inaccurate (training is not a program on disk); replace it or flag it as rough.
- s4 "stateless service... the notes are the database" assumes database knowledge; add a clause or drop. s5 "database index versus full table scan": explain in a clause or cut.
- s5 Example 3 "Load all, cached" option: cut or explain caching.
- "Your turn" is too much for the time (steps B to F plus load-vs-retrieve in about 5 minutes); reduce to steps B to E and the note question, and move the load-versus-retrieve comparison to a separate prompt. Fix lettering: the prompt lists B to F but the solution labels Step E "end of session"; make the inputs consistent with the solution (Step A is 1,090 tokens).
- Simplify the "Load or retrieve?" solution: drop "unless you have counted and the manuals fit", which contradicts the question's framing.
- s3 Example 1: keep the "plausible symptom, not a measured result" caveat and keep the example short.
- Opening promises "what each choice costs in tokens"; add one token-cost question for notes or soften the promise.
