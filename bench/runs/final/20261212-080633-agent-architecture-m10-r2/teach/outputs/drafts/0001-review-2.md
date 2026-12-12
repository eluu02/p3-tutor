# Review pass 2

## lesson-fact-checker (Findings: 3)
1. "Between steps": the source calls clearing old tool results "one of the safest lightest touch forms of compaction"; the lesson lists it beside compaction as a separate technique. Say it is the lightest form of compaction, or mark the two-way split as the lesson's simplification.
2. "Retrieval": the source never mentions an index (it describes lightweight identifiers such as file paths and links loaded via tools). Drop "an index plus" from the cited claim or mark it as the lesson's own illustration.
3. "Between steps" Example 2 (training job keeps only the checkpoint): unsourced analogy sitting in a paragraph about context trimming. Remove it or label it as an analogy.

## lesson-pedagogy-reviewer (Findings: 16)
- Section 3 check: option "In the context window, which stayed open all week" contradicts what was taught; use "In the context window, which the assistant reloaded from the chat transcript at the start of the visit". Give all three options the same structure (correct: "In a database outside the model, which the assistant reads at the start of each visit").
- Section 1 check: correct option is the only one opening with "Even if it fits" and the longest; give all three the same pattern and length (for example "Even if it fits, the model must still be retrained on the manuals", "Even if it fits, the manuals get stored in the model for good", "Even if it fits, recall of details gets less accurate as the window fills."). Replace "later chats slow down" with "The model will treat the manuals as instructions and ignore the student's question." Add to the stem "Assume all 40 manuals fit."
- Section 4 retrieval check: drop "All four pages, to be safe"; use three single-title options ("Lens cleaning", "Material settings", "Focus height"; or "Power and safety" as a second distractor). Make the stem explicit: "how high above the material the lens should be set".
- Section 4 notes check: make wrong options equally sensible ("Fetch the page on demand, and keep Sam's status in the window only"; "Keep all manuals in the window, and fetch Sam's status from a database"; replace "fetch Sam's status from the manual" with "from the model's own memory"). Change the data-why of the "Keep all manuals in the window, and keep a note on Sam" option to say the manuals crowd the window and hurt recall, not that the window is wiped.
- Section 2 check: correct option "The calendar results from the booking check" is the longest and the only tool output; shorten to "The calendar list from the check" and add a plausible raw-output distractor ("The student's earlier question about a different machine"), with options of similar length.

## lesson-alignment-reviewer (Findings: 9)
- Cut "Between steps" Example 2 (training job checkpoint): model training is out of scope and unrelated to the makerspace assistant.
- Explain or cut "stateless web server: state lives in a database" (one plain sentence, or cut). Cut or gloss "rolling buffer" ("a window that keeps only the most recent text"). Cut the "database lookup through an index instead of scanning the whole table" sentence; the book-index/shelf analogy already carries it.
- Summary: gloss "embedding search" ("searching by meaning") or drop the parenthetical.
- Optionally add one sentence linking window size to cost (MISSION: cost matters).
- Add a short prompt where Riley decides what the assistant should write down from a visit (the "decide what to save" skill), for example "list which facts from a visit the assistant should write down".
- Opening: add "and what to trim" to the promise about the context window.

## lesson-quality-reviewer (Findings: 2)
- Length OK (about 1,890 words, about 1.26x; try to trim toward 1,500).
- "The context window" stacks five things in three paragraphs (window, tokens, attention budget, RAM analogy, context rot); keep the first paragraph to the window itself with one worked example; move tokens/attention budget into the context-rot box or drop them.
- Tone: several passages are formal and citation-led ("Anthropic's engineers say...", "Anthropic says this pile must be cyclically refined", "the source calls choosing what to keep an art", "Its words: short-term memory is typically a rolling buffer..."). Restate in plain conversational wording and keep links as references only.
