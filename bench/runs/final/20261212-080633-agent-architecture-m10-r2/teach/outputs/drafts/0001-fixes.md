# Fixes for lesson 0001

## Pass 1

- fact-checker, Between sessions: IBM quote now attached to short-term memory. Fixed.
- fact-checker, Between sessions: short-term memory is "typically a rolling buffer or a context window". Fixed.
- fact-checker, Section 1: "a effect" fixed ("an effect called context rot").
- fact-checker, Section 1: "may answer worse"; answer now says "more tokens draw on the attention budget". Fixed.
- fact-checker, Section 2 and RAM: "so" before quotes removed (paraphrased); RAM wiped "when the session ends". Fixed.
- pedagogy, context window check: options replaced with flaw-shaped beliefs (cannot accept that many tokens; stored in the model for good). Fixed.
- pedagogy, between steps check: three parallel options, new stem, status option clearly needed. Fixed.
- pedagogy, between sessions check: stem reworded, option lengths matched. Fixed.
- pedagogy, retrieval and notes check: options replaced with the suggested ones. Fixed.
- alignment, retrieval taxonomy and quoted terms: cut from body; hybrid moved to Go further in one sentence. Fixed.
- alignment, hybrid and IBM "excessive data": cut from body. Fixed.
- alignment, window section quotes: kept one plain attention-budget sentence, cut "diminishing marginal returns"; kept context rot. Fixed.
- alignment, token: defined in one sentence, tied to the budget; "costs more" reworded to "spends far more of the budget". Fixed.
- alignment, weights wording: now "does not change or learn during a chat". Fixed.
- alignment, runtime exploration: replaced by "fetching on demand takes an extra step". Fixed.
- alignment, RAM vs disk: half-sentence glosses added. Fixed.
- alignment, opening promise: reworded; index worked example and a new check (question to one page) added. Fixed.
- alignment, summary: first bullet lists window contents; extra-step cost stated in the body. Fixed.
- quality, length: trimmed to roughly 1,500 words. Fixed.
- quality, CS examples: RAM, checkpoint pipeline, stateless server, database index added. Fixed.
- quality, jargon: embedding quote removed; tokens and attention budget glossed; context rot explained plainly before the name. Fixed.
- quality, one idea at a time: retrieval and notes each have their own heading and Short version. Fixed.
- quality, tone: most quotes paraphrased; kept the "smallest possible set of high-signal tokens" quote. Fixed.
- quality, feedback: each data-why and answer ends with a next step. Fixed.

## Pass 2 (applied in finish)

All pass 2 findings applied; see `review-records/0001-teach.md`. One left: extra raw-output distractor in the Between steps check.

Required points: P1 to P9 all still taught (P7 hybrid reduced to a Go further sentence; trade-off and wrong-page point stay in the body).
