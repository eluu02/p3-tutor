# Review 1: drafts/0001-context-and-memory.html

## lesson-fact-checker (Findings: 4)

1. Section 1, "The detail": "a word, part of a word, or punctuation ... code or another language can use more tokens than plain English prose (Claude Docs, Pricing)". The Pricing FAQ says only: "Tokens are pieces of text that models process. How many tokens the same text produces depends on the model's tokenizer, the language, and the type of content." It does not say code or another language uses more tokens than English prose, nor list "a word, part of a word, or punctuation". Fix: keep the sourced sentence; drop the "code or another language uses more" claim or credit a source that states it; mark the word/part-of-word gloss as the lesson's own explanation.
2. Section 3, "Clearing": the source says context editing "automatically clears stale tool calls and results from within the context window when approaching token limits" (https://claude.com/blog/context-management). The lesson drops the trigger. Fix: add "when approaching token limits" (or state the idea without the feature name, see alignment review).
3. Section 5, "The detail": "finds the most relevant chunks based on semantic similarity" is stricter than the source, whose full approach also uses BM25 (exact-word matching) (https://www.anthropic.com/news/contextual-retrieval). Fix: limit the claim to embedding-based search, or mention exact-word matching too.
4. Section 1, Figure 1: bar widths are not proportional to the table (2,000-token page drawn at 280 px, should be about 333; 250-token answer at 60 px, should be about 42; 20-token message at 10 px, should be about 3). Fix: redraw to scale, or add "not to scale" to the caption. Arithmetic elsewhere checks out.

## lesson-pedagogy-reviewer (Findings: 21)

Section 1 check ("The assistant is about to make one model call..."):
- Correct option is the longest and the only one listing every item; wrong options each omit something. Make options similar in length and form.
- "Those two plus the system prompt, but not tool definitions" refers to "those two"; name the items in full.
- "Everything sent in, but not the answer the model writes" is the only one opening with "Everything", matching the correct option's feel; reword (e.g. "The full request, but not the text the model generates").
- "Only the student's question and the model's answer" can be ruled out by anyone; use a subtler wrong belief, e.g. "Everything except the system prompt, because it is set up once".

Section 2 check ("In a loop of 6 model calls, a tool returns a 6,000-token manual page after call 2..."):
- Options "paid in all six calls, about 36,000" and "paid once, 6,000" contradict the stem ("in the history for calls 3, 4, 5 and 6"). Drop that detail from the stem so the learner must work out which calls carry it, or make wrong counts come from beliefs the stem doesn't rule out.
- Correct option is the only one saying "later calls" and the only count that is neither "once" nor "all"; add wrong options with nearby counts (e.g. 18,000 or 30,000).
- "Caching removes the page from the window after one call" is the only non-count option; make it count-based, or cut it (the caching aside is being cut, see alignment review).

Section 3 check ("A long booking conversation is nearly full..."):
- Correct option is the only one that discards originals and continues "from the summary alone"; the wrong options contain safety words ("can fetch again", "short", "fixed"). Give wrong options similar-looking risks.
- Only 3 options; add a plausible fourth (e.g. "Drop the oldest messages and keep the newest ones").
- "Clear old manual-page results" could also lose a detail if the page changes on re-fetch; state in the stem that manuals do not change.

Section 4 check ("Which one belongs in the saved memory..."):
- Correct option is the only short, specific fact (name, ID, date); make wrong options equally concrete (e.g. "Student 4471 asked about the band saw on 3 October").
- "The full word-for-word text of last Tuesday's whole chat" can be ruled out by common sense; make it a plausible partial save (e.g. a 2,000-token summary of the chat).
- "The manual page the tool returned for yesterday's question" could be argued as worth saving; add to the stem that the manuals are always available through search.

Section 5 check ("The assistant has one short safety sheet..."):
- Correct option is the only hybrid; add a wrong hybrid (e.g. "The sheet retrieved on demand, and the manuals up front"), or make the correct option a single move.
- "Put the sheet and all 40 manuals in the system prompt" is absurd on its face; soften (e.g. "the 10 most-used manuals").
- "Only retrieved chunks, with no safety sheet in context" is ruled out by the stem's "every student needs"; make the stem silent on who needs it, or reword the option.
- "Fetch the sheet and the manual pages just in time" is defensible; strengthen the stem (e.g. "The sheet must be in every conversation without exception") so only the correct option meets it.

## lesson-alignment-reviewer (Findings: 21)

Time and scope:
- Section times add up to 40 minutes, but 30 were requested and the header says "About 30 minutes". Cut about 10 minutes of material: the prompt-caching aside, the dollar-cost paragraph, the Contextual Retrieval prefix detail, and one of the worked examples. Make the section times in headings add up to 30.
- s2 aside "Prompt caching": cut it and its distractor (or move to "Go further").
- s2 Worked example 1, second paragraph (dollar conversion): cut, or shorten to one sentence pointing to the pricing page. Also cut the closing paragraph on output tokens being priced differently, or move to "Go further".
- s3 "Clearing" bullet: state the idea without the product feature name; keep the link in "Go further" (mission lists comparing products as out of scope).
- s4 "The detail": the sentence about Anthropic's memory tool is a product feature; cut or move to "Go further".
- s5 Worked example 1: "This is the same idea as the context-adding step in the source article" - the learner has not read the article; cut.
- s5 "The detail": drop "semantic similarity" (the lesson defers how similarity is computed); say "the search returns the best few chunks".
- Worked examples: labels "1 of 2", "2 of 2" repeat in s2/s4 and s5, and the practice section says "third"; there are five or six, too many. Merge or cut to about three and number them consistently.

Learner level (notes show Python, lists/dicts, JSON, one web API project; no ML, no memory-hierarchy or database background):
- s1: RAM/disk analogy is not in notes as known; explain in one plain sentence or drop (see quality review: the desk framing should be replaced by computer-science examples, so keep a RAM-style explanation and define it plainly).
- s3: cache/eviction analogy, explain in plain words or cut.
- s5: both "database index / full table scan" analogies; cut or add a one-line explanation of an index.
- s1: "tokenizer" never defined; drop or gloss.
- s1: "System prompt" and "Tool definitions" appear in the table and Figure 1 before being introduced; add a one-sentence definition of each first.
- s2: "the point from quiz 0001" - quiz 0001 is ungraded; say plainly "each step is a separate model call" and cut the quiz reference.
- s5: "retrieval-augmented generation (RAG)" acronym not needed; parenthetical or "Go further".
- s3: the "attention budget" / "diminishing marginal returns" quote is not needed; cut.

Opening and summary:
- Opening promises "decide what stays in context" but the practice task never asks the learner to decide what to clear or keep; add a part (e) or soften.
- Opening promises "how it finds the right page in a long manual" but practice part (c) only asks whether to retrieve; extend to ask how (up front vs just in time, tag chunks with machine name).
- Summary bullet 3 (smallest useful set of tokens; clearing is cheap, compaction is lossy) is not promised in the opening; name trimming in the opening.
- Closing "Say it in your own words" does not cover keeping context or retrieval; add retrieval to the prompt.

## lesson-quality-reviewer (Findings: 2)

- Length: about 5,500 words by hand count (about 37 minutes, inside the fitting band). Fine, but see the alignment review: the section timings overrun, so trimming toward about 4,500 words is wanted.
- PREFERENCES: the desk analogy in the Section 1 short version, the "What is on the desk" heading and Section 4's short version ("empty desk") is not from computer science. Open the short version with a computer-science example instead (RAM and disk, explained plainly), and replace the "desk" wording everywhere.
- PREFERENCES: feedback after every Check yourself (`data-why` text and `.check-answer` paragraphs) states right/wrong and why but never a next step. End each with one short next step.
