# Review 1: drafts/0001-context-and-memory.html

## lesson-fact-checker (Findings: 4)
- Worked example 1: "A request that is too long is rejected (the API returns 'prompt is too long')" is too broad. Docs: rejected only if the input alone exceeds the window; on Claude 4.5+ input plus max_tokens over the window is accepted and stops with `stop_reason: "model_context_window_exceeded"`. Fix: "A request whose input alone is longer than the window is rejected".
- "The standard fix is compaction": docs call server-side compaction "the primary strategy" and it is in beta for Claude 4.6 and later models. Say "primary strategy"; optionally note beta.
- Figure 1 caption says about 1,500 tokens before the manual page, but blocks sum to 800 + 700 + 25 = 1,525. Worked example 1 step 1 leaves out the 25-token question and later steps leave out the model's own tool-call output. Make the numbers consistent or say they ignore those.
- Retrieval: "closest in meaning" is a paraphrase and omits that embedding search can miss exact matches (Contextual Retrieval article). Acceptable; optionally note it.

## lesson-pedagogy-reviewer (Findings: 8)
- Check "Which text counts toward the context window": correct option is the only list and longest; wrong options both start with "Only". Rewrite all three as lists of similar length and shape, with plausible partial lists (e.g. missing tool definitions, missing output).
- Check "Step 6 of a run costs more": correct option is longest and echoes lesson wording; wrong options are shorter. Make wrong options mechanism-shaped and equal length (e.g. "Each step re-reads only the newest result, which is longer each time"; "Each step adds a new copy of the system prompt, billed at a higher rate").
- Same check: "The model thinks more slowly..." can be ruled out from the stem (question is about cost); "Tool calls are billed at a higher rate" is unrelated to step number. Replace with real cost beliefs, e.g. "Later steps use a larger model that costs more", "The price per token rises as a run goes on".
- Check "Which situation most justifies retrieval": only the correct option has a size cue and repeats "send whole"; wrong options use absolutes ("almost never", "every single"). Give all three the same shape (content type plus size).
- Same check: wrong options rule themselves out ("short", "fits easily", "a few safety rules"). Make them tempting, e.g. "A 150-page manual that students ask about rarely", "A 40-page manual where every answer needs most pages".
- Same check: "Hundreds of manual pages" could fit under 200,000 tokens, so sending whole with caching is arguable. State the size, e.g. about 2 million tokens, well over the window.

## lesson-alignment-reviewer (Findings: 17)
1. Cut the API error detail ("prompt is too long") from worked example 1; Riley has not called a model from code.
2. Compaction/clearing: borderline, no check or practice covers it. Cut to one sentence or move to Go further; adjust the summary to match.
3. Prompt caching paragraph (200,000-token threshold, 2x latency, 90% cost): new topic, vendor-specific figures, product comparison is out of scope. Move to Go further; keep only "small stable text can be sent whole".
4. Chunk/semantic search: not explained but worked example 2 relies on it. Explain in one plain sentence or drop; keep the lost-context failure case, naming the idea not the product.
5. Figure 1 uses "tool definitions" and "system prompt" undefined. Define each in one clause.
6. Cost model not stated plainly: cost is input tokens plus output tokens, and input is paid again on every step. Add one explicit sentence.
7. "Context rot" term and its links go beyond a first lesson: explain plainly, move the term to Go further. Fix the typo "a effect".
8. "Stateless web server" assumes web knowledge: keep the RAM analogy, cut or gloss the web one.
9. "Database index" and "a database row" (s4, s5): no database background in NOTES.md; the disk/RAM analogy is enough.
10. "Just in time" and "lightweight identifiers" are source jargon: say "fetch the page when needed".
11. s5 worked example 3: heading says "Riley's student record" but JSON says "Sam". Make consistent.
12. Opening promises sorting with a cost reason, but the only sorting practice ("Your turn" in s5) gives no cost reason per item. Add a cost reason to each line of the solution.
13. "Today's calendar result" listed as "window only" is ambiguous. State that tool results land in the window and are not saved, or change the item.
14. Sort list is not built from the running request ("Can I use the laser cutter Thursday? What settings for 3 mm acrylic?"). Tie the items to it.
15. Summary should recap the sorting skill and the cost reason for the three places.
16. Summary lines on compaction/clearing go with finding 2.
17. Summary "small texts can just be sent whole": keep consistent once caching is moved out.

## lesson-quality-reviewer (Findings: 4)
Length is about 1,950 words (about 13 minutes, 1.3x). Near the upper limit (2,100); do not add words net. Trim wherever fixes add text.
- s2 has no worked example although it introduces new ideas. Add one (or label and walk through Figure 1 as the worked example), within the word limit.
- s4 worked example 2 mixes several ideas (comparison, failure case, 200,000-token threshold, caching). Keep comparison and failure case; move or cut threshold and caching.
- Short versions in s2 and s3 use jargon ("context window", "tokens", "RAM", "stateless web server"). Lead with plain wording; introduce technical terms in the detailed paragraph.
- Examples: scenario is makerspace (set by MISSION.md, keep it) but add at least one big-picture ML/DL parallel (e.g. a model's fixed input size, retrieval-augmented systems) alongside the CS analogies.
