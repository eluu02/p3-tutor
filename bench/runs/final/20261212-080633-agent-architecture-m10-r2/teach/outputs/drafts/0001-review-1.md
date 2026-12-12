# Review pass 1

## lesson-fact-checker (Findings: 5)
1. Section "Between sessions": the IBM quote "does not retain information beyond the session" is about short-term memory, not about lacking a memory component. Attribute it to short-term memory.
2. Section "Between sessions": IBM says short-term memory is typically implemented with a rolling buffer or a context window; it is not defined as the context window. Reword.
3. Section 1 misconception box: grammar "a effect" -> "an effect".
4. Section 1 example: "answers worse" -> "may answer worse". Check answer: "every extra token also uses up the finite attention budget" -> "more tokens draw on the attention budget".
5. Section 2: "so" before the compaction quotes invents a causal link; the source says "as". Use "as" or reorder. Also the RAM analogy: context is wiped at session end, not "when the program ends"; reword.

## lesson-pedagogy-reviewer (Findings: 9)
- Context window check ("Someone proposes buying the largest window"): option "Nothing, since a larger window means equally accurate recall" contradicts the stem; replace with a flaw-shaped belief such as "The window cannot hold 40 manuals at all, so the loading fails". Option "reads only the first pages and ignores the rest" is the only absolute and is dismissible by common sense; replace with "The model cannot accept that many tokens in one call" / "reads the whole window but pays less attention to the middle".
- Between steps check ("The chat is getting long"): correct option is the only one starting with "A", with a number and "already used". Make all three parallel ("The student's name from the start of the chat", "The machine the student asked about", "The calendar results from the booking check"). Reword the stem to "Which item can be dropped from the window without losing anything the assistant still needs?" and make the name option clearly needed (for example "The student's training status they just stated").
- Between sessions check ("Sam leaves"): option "In the context window, waiting for Sam's next visit" is contradicted by the stem; reword the stem to "Next week Sam returns. Where was..." . The correct option is the longest with a second clause; shorten ("In a database outside the model") or match the others.
- Retrieval and notes check: "Load every manual each step, and trust the chat history" is absurd and the only absolute; use "Keep all manuals in the window, and keep a note on Sam". The swapped option mirrors the correct one; use "Fetch the page on demand, and fetch Sam's status from the manual".

## lesson-alignment-reviewer (Findings: 13)
- Retrieval section: cut the up-front vs just-in-time taxonomy and the quoted terms ("embedding-based pre-inference time retrieval", "lightweight identifiers"); keep "load just the needed page via an index plus a fetch step"; move the rest to "Go further".
- Cut the hybrid design from the body (or move to "Go further"). Cut the IBM "excessive data can slow responses" side point.
- Context window section: keep one plain sentence on the attention budget and cut the quotes ("diminishing marginal returns"); keep "context rot".
- Define "token" in one sentence (window measured in tokens; more tokens cost more, tie to the budget). Explain why the first option "costs more" or drop it.
- Reword "The model's weights do not change during a chat" to "The model does not change or learn during a chat".
- Explain or cut "runtime exploration"/"pre-computed": say "fetching on demand takes an extra step".
- RAM vs disk: add half a sentence ("RAM = fast temporary memory; disk = saved files") or leave.
- The opening promises "how it finds the right page"; either reword to "how it loads only the needed page instead of the whole manual", or add a worked example (an index of page titles; the model picks "Focus height" and calls a fetch-page tool). Add or adjust a check that practises getting from a question to one page.
- Summary: add "what sits in the window: instructions, chat, tool results, retrieved pages" to the first bullet; state the extra-step cost explicitly in the retrieval section body so the recap is taught.

## lesson-quality-reviewer (Findings: 7)
- Length OK (about 1,730 words, 1.16x).
- Examples: frame at least one example per section from an ML or other CS setting where the makerspace case is not needed (for example a pipeline that keeps only the checkpoint it needs, or a cache hierarchy).
- Jargon: paraphrase "embedding-based pre-inference time retrieval" in plain words; gloss "tokens" and "attention budget"; say what context rot is in plain words before naming it.
- One idea at a time: give retrieval and notes each their own short-then-detailed pass (separate "Short version" for each).
- Tone: paraphrase most stacked quotations in casual language; keep a quote only where the exact wording matters.
- Feedback: end each `data-why` feedback and revealed answer with a next step (for example "Re-read the context rot box, then try again").
