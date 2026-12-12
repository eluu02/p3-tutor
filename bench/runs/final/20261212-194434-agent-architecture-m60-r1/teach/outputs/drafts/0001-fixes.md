# Fixes for lesson 0001

## Pass 1 (review file: drafts/0001-review-1.md)

### lesson-fact-checker
- S3 history billing credit: fixed; now says the whole input of each call, resent history included, counts toward the window and is billed as input, with no thinking-block credit.
- S8 progressive disclosure: fixed; the article is credited for "step by step, layer by layer", and the contents list, chapter and page path is marked as the lesson's own illustration.
- S7 growth reason: fixed; only the size-cap advice is credited to the docs, the load-cost reason is marked "our own reason".
- S3 error quote: fixed; only "prompt is too long" is quoted, with `invalid_request_error` and HTTP 400 named.
- Time badges: fixed; now 3+4+6+8+5+5+6+5+8+7+3 = 60.

### lesson-pedagogy-reviewer
- S2 check: stem made open; wrong options are now beliefs a learner could hold (name match, hidden memory, searching old sessions), all in the same "It ..." shape with a condition.
- S4 check: "will not fit" option removed; options are now single-claim (fixed limit, reads only first part, billed once, rot); correct one no longer stands out as two-part.
- S8 check: stem no longer contradicted; options now cause-then-action with a semicolon each.
- S1 check: all options share the "The question ..." shape; correct one is no longer the only full list.
- S3 check: every option names the 8,000-token result and a lever for it (move, speed up, shorten answer, drop).
- S6 check: all options use "In the ..., which ..." pattern; chat-history option now a belief that the model carries it over.
- S7 check: replaced entirely (see alignment); new check is about what to save, with same-shape options.
- S5 check: off-topic tool-list option replaced by the student's name that is also in the record.
- S8 check option sets: wrong beliefs about splitting and a correct-looking vinyl number added.

### lesson-alignment-reviewer
- S3 caching sentences and S4 caching option: cut. P4's limit about caching is gone from the lesson, as the plan's own "Not covered" note says caching is not taught; the P4 core (cost on every resend) is kept.
- S3 quoted error: reduced to the confirmed phrase plus error name (fact-check finding 4 asked to keep it).
- S6 vendor paragraph and `/memories` detail: rewritten to state the mechanism only, with a generic "label the program maps onto real storage". P7 is still taught.
- S7: privacy, path-safety, misconception box and path-check question: the box and the question are cut and the check replaced; the privacy and path-safety points are kept in one shortened bullet because P9 requires them and findings may not cut a required point. Growth kept in one line, staleness kept; the product-doc "delete old files" advice is cut.
- S5: 40-step title shortened, "must not forget" list cut.
- S8: progressive disclosure kept short; table kept because P11 needs design (c).
- S0: heading no longer says "five sentences".
- Analogies: cut computer architecture, log compaction, JPEG, cache, schema, eager/lazy, table scan; kept RAM vs disk (with a one-line gloss) and the stateless web server; replaced others with plain everyday comparisons (meeting minutes, book index, form).
- S4 jargon ("finite resource with diminishing marginal returns", "attention budget"): replaced with plain wording; "context rot" kept.
- S6 check answer: now says the model itself does not learn from the chat.
- S2/S3 undefined terms: system prompt and tool descriptions defined at first use (S1 check and S2).
- S0 recalls: turned into stated refreshers, not recalls.
- S1 byte and tokenizer references: cut.
- Summary promoting safeguards: cut to "kept up to date". Clearing old results stays in the summary, since S5 and S9 practise it.
- S9 items 4 and 5: item 4 now states its assumption (a short 10-line list); item 5 replaced by the badge remark with a clear answer.

### lesson-quality-reviewer
- Length and badges: badges rescaled to 60; text trimmed, visible words about 8,800 by hand estimate.
- Feedback: every Check yourself answer and the S9 solution now ends with a "Next step" line.
- One idea at a time: S3 detail lost caching; S7 lost the compaction interplay, the misconception box and the path-safety bullet.
- Tone and near-verbatim passages: paraphrased in S3, S4, S6, S7; citations kept.
- Short-version jargon: S5 short version now leads with the plain idea and names compaction afterward; S4 short version left, since the window is introduced in section 2.
- Summary model answer: added behind "Show a model answer".

## Pass 2 (review file: drafts/0001-review-2.md; applied in the finish step directly into the final lesson)

### lesson-fact-checker
- S8 progressive disclosure: fixed; now "letting agents navigate and retrieve data autonomously also enables progressive disclosure... layer by layer".
- S6 /memories: fixed; now "a prefix that your program maps onto real storage, such as a per-user directory (here, one per student) or keys in a database".
- S3 billed again: fixed; added "at full price unless prompt caching applies" with one line that caching does not change window occupancy.
- S2 misconception: fixed; "no reliable copy of your manual from training".
- S4 "in the middle of": dropped.

### lesson-pedagogy-reviewer
- S1 check: rebuilt as four options of similar size (three "everything except X" wrong beliefs, one all four).
- S2 check: stem says no memory tool is set up; options share the "It knows ... because ..." shape; the implausible hidden-memory and arguable self-search options replaced.
- S3 check: input-side options (table format, shorter question) replace the off-topic and output-side ones.
- S4 check: stem says the manuals fit; options softened ("tends to", "cheaper after the first call"); fixed-limit option replaced by "size is the only limit".
- S5 check: neutral wording on every option; wrong options are recoverable facts without giveaway cues.
- S6 check: chat-history option says the model itself keeps it; system prompt option says "the program edits during the session".
- S7 check: short quoted options of equal specificity.
- S8 check: every option has two parts; the clashing options reworded as the reviewer proposed.

### lesson-alignment-reviewer
- S3 error code: cut, "prompt is too long" kept. S5 product term: now "drop old tool results", with the docs' name in brackets once.
- S7 path-check clause and docs references: cut from S7 and moved to Go further; privacy kept as "program enforces, per student". "Usually refuses" claim cut. Size cap, staleness and privacy kept, so P9 is still taught.
- S9: added the sentence that a tool result is fetched on demand but sits in the window while used.
- S3 web server: added a plain-language sentence. S4 "attention": replaced by "ability to find details". S7 example student renamed Jo; "three matter here". S6 memory tool create/read/update/delete: generic in S6, product detail in Go further.
- S8 "just in time" and "progressive disclosure": kept (P11 names them) but each glossed in one line.
- Warm-up softened. Summary staleness: recap says "with a date"; S9 solution item 5 also says to date it.

### lesson-quality-reviewer
- S7 and S8 trimmed and loosened with contractions; S3 detail shortened.
- Analogies: log compaction (S5), typed fields vs free-text column (S7), database index (S8), each with one plain gloss and its limit; PREFERENCES.md decides over the alignment worry about Riley's background.
