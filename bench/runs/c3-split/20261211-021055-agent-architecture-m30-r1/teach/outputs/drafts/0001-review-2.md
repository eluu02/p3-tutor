# Review pass 2

## lesson-fact-checker

1. Section 5 detailed version: "So the most effective design is often a hybrid: retrieve some data up front for speed, and let the agent look up the rest on demand." The Anthropic article says "the most effective agents might employ a hybrid strategy". Fix: write "the most effective agents might employ a hybrid strategy", or "a hybrid is a common choice".

Findings: 1

## lesson-pedagogy-reviewer

1. s2 "A request takes 6 loop steps...", first option mentions a "calendar result" and "slot" the stem never gives; its `data-why` cites the 3,000-token page, making the contrast obvious. Fix: use an item that exists in the stem, e.g. "Drop the student's question from later calls, since the model has already started answering".
2. s2: the correct option is the only one with a safeguard clause ("once its setting is kept"); wrong options are bare cuts; the first wrong option has a trailing "while its slot is still unbooked" clause. Fix: give every option a similar clause (e.g. "Drop the used page, once its setting is kept"; "Drop the system prompt after step 1, once the model has started"; "Shorten the tool definitions by a third, keeping the names"). Also put the sizes in the stem (e.g. tool definitions are 600 tokens) so the intended answer is the only defensible one.
3. s1 "For the call above, which items count...": the correct option is the only full list with no "but not X" clause. Fix: make the options different sets of items in the same shape.
4. s3 "The chat is near the limit...": the correct option is the only one with positive content and no hedge; wrong options say "left out", flagging them as defective; option 2 keeps all lookups "in full", ruling it out against "must compact". Fix: make each wrong option a plausible compact summary that is wrong for a subtler reason (e.g. keeps lookup results but not the rule behind them), similar length.
5. s4 "Sort five facts...": the correct option is the only one saying "do not store 4" and the only one handling all five; "Save 1 and 4" / "Save 1, 3 and 5" put a word-for-word transcript in the saved box, which can be ruled out as bulk. Fix: write all options as "Save ...; this visit ...; leave out ..."; replace the transcript mistake with a plausible belief (e.g. "Save 1, 2 and 5"); clarify fact 3 as cheap to re-fetch.
6. s5 "Place each item in a box...": the correct option is the only one using all three box names; box names overlap ("loaded at visit start" vs "kept in context"; the note could be "fetched"); box names map one-to-one onto the three items. Fix: define the boxes by where the item lives between visits (e.g. "in the system prompt on every call", "saved outside, loaded when the visit starts", "stored outside, fetched on a question"), add a wrong option using all three boxes, and tweak names so they do not map one-to-one.

Findings: 14 (consolidated above into 6 groups)

## lesson-alignment-reviewer

NOTE FOR THE WRITER: the plan's required points P5 (context rot) and P6 (compaction) must stay taught. Apply the findings below by shrinking, simplifying or moving detail to "Go further", not by deleting a required point.

1. Section 3 (rot and compaction) is a fourth topic beside the three boxes: add compaction to the opening promise (and the practice), or fold it into Section 2 as a short note. Move the "agent loop ... cleaned up again and again" paragraph and compaction detail to "Go further". The Check yourself on compaction and the "browser with 200 tabs" example can stay only if compaction is kept in the opening promise.
2. Section 2 Example 1 (session cookie): the learner's web experience is only an API call; keep only if explained in plain terms, otherwise cut since the Python variables analogy covers it.
3. Section 5: trim the "ahead of time" versus "just in time" comparison and table to one short paragraph, or move the table to "Go further".
4. Section 5 "Retrieval always finds the right page": keep short; it leans on a "confident number" hallucination point not taught here.
5. Header meta and Warm-up Recall 1: record 0002 is not yet checked (quiz 0001 ungraded). Rewrite Recall 1 as a short explanation or label it "check what you remember" without assuming it is known; Recall 2's answer pre-empts the gap.
6. Section 1: "the request is refused" and "your provider reports the token counts for each call" assume API familiarity. Cut "refused", keep "hard cap"; add one line or cut.
7. Section 1: "the definitions of the tools" is used as a window item and as a check option, but the learner has never seen a tool definition. Add one sentence saying what it is (text that tells the model what tools exist).
8. Section 2: "token cost grows linearly with session length" is slightly off for re-sent history (per-call input grows linearly, total grows faster). Cut "linearly" or say "the total input grows faster each step".
9. Section 2 check option 1 mentions a "calendar result" while the setup talks about a manual page: make consistent.
10. Section 4: Elastic definitions: keep one sentence or move to "Go further". The JSON note `updated` field and "delete stale ones": one sentence only.
11. Section 5 jargon: "relevance-scored result", "lightweight identifiers (file paths, stored queries, web links)", "pre-computed data", "hybrid". Rewrite in plain words.
12. Practice "Your turn" step 7 asks for three headings plus a token-cost label for every item: split or shorten.
13. Time budget: sections sum to 30 minutes with no time for the "Say it in your own words" prompt and five checks; trim to fit.
14. Opening promises "what each choice costs in tokens", but Section 5 gives no token figures for retrieval (only time and wrong-page cost). Add token figures to the retrieval comparison, or soften the promise. Reword Summary bullet 5 to match.
15. Summary "Say it in your own words" mixes dropping used results and compaction: align with the opening's skill (placing items and costing them).
16. Summary "Next up": check against MISSION.md (multi-agent objective omitted; minor).

Findings: 20 (consolidated above into 16)

## lesson-quality-reviewer

1. Section 5 Example 1 "A book index" is not a computer science example (PREFERENCES.md: examples from other CS fields). Swap for a CS analogy such as a database index or hash-table lookup, keeping the point that you still read the page you land on.
2. Every second example in Sections 2, 3, 4 and the Practice is a makerspace scenario; keep it as the applied case but pair it with a CS example in every section (Section 5 needs one: same fix as 1).
3. Section 3 teaches two ideas (context rot and compaction) in one short/detailed pair and one check, against "one idea at a time". Fix: give each idea its own short and detailed pair, or split the check so one question covers rot and one covers compaction.

Findings: 3
