# Review 1

## lesson-fact-checker

Findings: 3
1. s2 Example 2: the docs' "billed as input tokens, like the rest of the conversation history" sentence is about thinking blocks only (Context windows page). The lesson credits it for tool-result re-billing. Fix: credit only that tool results count toward the window; present re-billing of tool results as the lesson's own reasoning, or cite the thinking-block sentence for what it covers.
2. s4: "The docs recommend each new session opens by reading the memory files..." is from the Memory tool page's "Multisession software development pattern" and drops "the code base". Fix: say it is a pattern the docs describe for multi-session software projects, or drop the "docs recommend" credit.
3. s5 Example 3: "Load all, cached is simpler and cannot miss a page" ignores the context rot caveat from s3. Fix: "cannot miss a page because of retrieval, though recall can still degrade in a long context".
Checks 3, 4, 5: none (quotes match, arithmetic adds up, uncredited facts hold).

## lesson-pedagogy-reviewer

Findings: 14
Check yourself "The context window and tokens":
- Wrong options start with "Only" and the correct one is the only broad one with no absolute word. Fix: give all four options similar shapes, e.g. "The system prompt and the student's question", "The tool result and the model's answer", "The tool definitions, the tool result and the model's answer", "The system prompt, the question and the model's training".
- "The tool result plus everything the model saw in training" is absurd. Use a real misbelief, such as "The tool result plus the notes saved from earlier visits".
Check yourself "What is kept between steps" (8,000-token result added just before call 2, 5-call request):
- "Five times, in calls 1 to 5, for 40,000 tokens" contradicts the stem timing. Make the stem less explicit about timing (the result arrives after the first call's answer) and make the wrong option "Five times, because the whole request re-sends everything", or change it to a plausible miscount such as "Three times, once per call after the one where it arrives".
- Options have uneven shapes ("Twice, once in and once out", "Once, at call 2"). Use a bare form for all, e.g. "Four times, for 32,000 tokens".
- "Twice, once in and once out, for 16,000 tokens" is a throwaway. Use a real misbelief such as "Twice: once when it arrives and once when the model reads it".
Check yourself "More context is not better" (before compacting):
- Correct option is the only one about the student; the wrong ones are about the assistant's own session activity. Make every option a fact about the student or the visit, e.g. "Sam asked about the bandsaw twice", "Sam prefers short answers", "Sam is not yet cleared for the 3D printer" (correct).
- "The first search for blade tension returned nothing useful" and "greeted the student" are trivial; same fix.
Check yourself "What is kept between sessions" (what goes in Sam's note):
- "Note holds nothing; the model will recall Sam from before" contradicts the stem. Use e.g. "Note holds only Sam's name; the model works out his training from the conversation".
- "Note holds Sam's training and the full laser cutter manual" is a throwaway. Make it plausible, e.g. "Note holds Sam's training and a summary of each manual he used".
Check yourself "Finding the right page" (150 pages):
- Wrong options carry loaded phrases ("feels like a lot", "see whether answers look right", "by hand"). Write each in a neutral register with a plausible reason, e.g. "Build retrieval first, because 150 pages will not fit in any window", "Load all 150 pages and use prompt caching", "Summarize each manual and keep only the summaries to save tokens".
- "Paste all 150 pages in and see whether answers look right" is a defensible first experiment. Add "without counting" or reword the stem to "What should you do before choosing a design?"

## lesson-alignment-reviewer

Findings: 17
- Time: section times add to 43 minutes (3+5+7+5+6+6+8+3), but the lesson says about 30. Cut about 13 minutes of content (tokenizer and prompt-caching asides, clearing and compaction detail, private-data bullet, Example 3 threshold, maybe Warm-up Recall 2), and correct the stated section times.
- s3 "Clearing old tool results": drop the named product feature "tool result clearing"; keep the idea.
- s3 "Compaction": cut "five most recently accessed files".
- s4 Example 2 third bullet (private data, validation, deleting stale files): cut or move to Go further. Keep the "Too big" bullet.
- s2 Example 2: cut the prompt caching sentence or move to Go further.
- s5 intro second paragraph: just-in-time pointers, memory-tool read-back and speed trade-off pack in a second concept that blurs with the worked example's "just-in-time lookup". Trim to one or two sentences or use the term consistently.
- s1 paragraph 3: cut the "30 percent more tokens" version detail; keep "count with the real counter".
- s1: RAM versus disk analogy assumes systems background. Explain in a clause or drop.
- s2 misconception box: add half a sentence on "stateless".
- s3 log rotation and cache analogies: cut or explain; the cache analogy is shaky (stale cache is not slower).
- s5 paragraph 1: database index versus table scan; explain in a clause or cut.
- s5 Example 3: cut the 200,000 token / 500 page threshold and the caching clause; keep "count your manuals against your window".
- s4 paragraph 1: cut the vendor tool design detail (create, read, update and delete; client-side); keep "your program does the saving".
- s2 pseudo-code: consider a neutral role name such as "tool" instead of "user".
- "Your turn": add a prompt asking what goes in and out of Priya's note.
- "Your turn": add a prompt asking whether to load or retrieve here, and why; optionally compare loading the 20-page result with retrieval in tokens.
- Summary: reword "fetched just in time" to match the body, and add that compaction loses details so must-survive facts go in notes.
