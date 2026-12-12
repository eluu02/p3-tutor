# Review 1

## lesson-fact-checker (Findings: 6)

1. Section "Between steps": the quote "billed as input tokens, like the rest of the conversation history" is said in the docs only about kept thinking blocks, not earlier content in general. Drop the quote; use the docs' input-phase line: "Input phase: Contains all previous conversation history plus the current user message."
2. Section "Between steps": "The biggest contributors are raw tool results" has no support in the Anthropic article. Remove "biggest contributors", or credit only the article's question about why the agent needs to see the raw result again.
3. Section "Keeping context small": "two standard moves, both described by Anthropic". The article calls tool result clearing "one of the safest lightest touch forms of compaction", so clearing is a kind of compaction. Say compaction is the practice and clearing its lightest form.
4. Section "Retrieval": "two ways to get the pages in" leaves out the hybrid the article also describes. Write "two main ways" or add the hybrid.
5. Section "Between sessions": short-term memory "does not retain information beyond the session"; IBM says "typically". Add "typically".
6. Section "Keeping context small": the paraphrase of "one of the safest lightest touch forms of compaction" drops "touch". Restore "lightest touch" if the wording is kept.
Also: Figure 2's red page bar is 94 px wide but at the chart's scale 800 tokens is about 88 px (drawing inaccuracy).

## lesson-pedagogy-reviewer (Findings: 17)

1. s3 "Which clearing choice is best?": option "Clear nothing, because dropping anything risks a mistake" declines to clear. Make it a real clearing belief, e.g. "Clear only the booking confirmation, because it is the oldest item".
2. s4 "What should your program save ... given the small budget?": "The full chat transcript, so no detail is ever lost" clashes with the small budget. Use "The last ten messages of the chat".
3. s4: "Nothing, because the model remembers the student" clashes with "What should your program save". Use "Only the student's name, because the model can work out the rest".
4. s5 "Which retrieval fits best?": "No retrieval; the model answers from what it learned in training" clashes with the stem. Name a retrieval, e.g. "A keyword search on the word 'print', read once".
5. s1: the correct option "The system prompt, the tool definitions and the question" is the only one with no trailing reason clause and works as a combination option. Give every option the same shape, with a reason clause on the correct one.
6. s1: "Only the student's question ..." is the only absolute ("Only", "nothing else"). Soften it, e.g. "The student's question and a short greeting".
7. s3: "Clear nothing, because ..." is the only option with a "because" clause and the only absolute. Remove the absolutes and clause, or give every option a reason.
8. s4: the wrong options carry the absolutes ("no detail is ever lost", "Nothing", "every manual page"); the correct one is the only moderate one, and its word "short" echoes "small budget". Make the wrong options moderate, e.g. "The last session's chat, trimmed" and "The five most-used manual pages".
9. s4: only two options have reason clauses, apart from the correct option's fragment. Use one pattern for all four.
10. s5: the correct option is the only one with no reason clause and the only one combining two actions ("reading pages and trying again"). Give every option two parts, or none.
11. s5: "always finds" and "no page can be missed" are the only absolutes, both in wrong options. Change to "usually finds" and "fewer pages are missed".
12. s2: "Every tool result is billed twice, once to fetch and read" ends mid-thought and reads as a draft. Complete it, e.g. "...and once more when the answer is written".
13. s1: "The training data the model learned from, as its memory" is off topic and easy to drop. Use a plausible wrong belief, e.g. "The student's earlier visits, which the model keeps from last time".
14. s2: "Later steps are charged at a higher rate per token" is not a belief most learners hold, and "far more input" points to quantity. Use a quantity belief, e.g. "The model's answer at step 4 is much longer".
15. s4: "A copy of every manual page used in the visit" is the only option not about the student. Use "A copy of the student's last booking and the pages they read".
16. s5: "Load the whole manual, so no page can be missed" can be dismissed from the stem. Add "within the small budget" to the stem, or soften the option.
17. s3: "Clear the confirmation and the pages once the answer is out" can be argued, since the booking is in the calendar and can be re-fetched. Add to the stem that the student will ask about the booking next, or that the calendar tool cannot re-fetch it. Also s2: "billed twice" is partly true because old results are re-billed at every later step; reword it to a clearly wrong claim, e.g. "Each tool result is billed once, at a higher price, when it is first read".

## lesson-alignment-reviewer (Findings: 18)

1. Section time labels add up to 42 minutes (3+6+7+5+6+6+6+3) against the 30 requested. Fix the labels; cut the embedding bullet in "Retrieval", the "Efficiency" bullet quoting IBM, and trim Worked example 1's per-step arithmetic, or shorten "Keeping context small" to the clearing idea alone.
2. "Retrieval", up-front bullet: the embedding definition goes beyond what the objective needs. Cut it or move it to "Go further".
3. "Keeping context small": compaction goes slightly beyond "what is kept between steps". Keep tool-result clearing; trim compaction to one sentence or move it to "Go further".
4. "Between sessions" Example 2: the table-lookup versus fuzzy-search design choice is beyond "notes as memory". Shorten to one sentence on keeping notes short and precise, or move it to "Go further".
5. "Go further", "Test it with others": the Reddit suggestion does not serve the objective. Optional or cut.
6. "Between steps": the "by value instead of by reference" analogy assumes background not in NOTES.md. Use the Python picture of a list re-sent whole, or cut it.
7. "The context window is working memory": the disk/RAM analogy needs one clause of explanation or a cut.
8. "Keeping context small": the git commits and CI build logs analogies assume knowledge not shown. Replace with everyday examples or cut.
9. "Retrieval": the database index analogy is not in the learner's background. Cut or explain.
10. "Between sessions" Example 2 and the worked example: say "a saved record you look up by student ID" instead of "a lookup by student ID in a table".
11. "The context window is working memory": "context rot" and "attention budget" are jargon. Gloss "context rot" as "the model answers worse as the window fills" and cut or explain "attention budget".
12. "Retrieval": RAG is named but not used again. Cut it or move it to "Go further".
13. "Between steps": the "input phase" billing wording is API detail. Paraphrase: you pay for every token sent on every call.
14. "Between sessions": "writing a note is a tool call ... save_note" assumes tool-definition knowledge. Add a clause saying the assistant is given a save tool, as it is given a calendar tool.
15. "Between steps" closing sentence: "from your earlier agent loop trace" is acceptable only if record 0002 includes a trace. Confirm it, or refer to the warm-up.
16. Opening: "sketch ... what sits in the context window at step 3" has no practice asking for it. Add a short "Your turn" prompt (list the window at step 3 for the bandsaw request) or change "sketch" to "say". Also the opening says "one page at a time" but the text loads the top three pages together; change the opening to "only the few relevant pages".
17. Opening promises how each choice changes the cost of a request, but the note choice has only a "dozen tokens" remark. Add a one-line cost for the note choice in the "Your turn" solution, or soften the promise.
18. Compaction is not named in the opening or the summary except in the last clause of summary bullet 2; and the mission box says "defend them at your design review" with no practice that asks for a justification. Add compaction to the opening, and reword the mission box to "explain" or add "give a reason for each choice" to the practice.

## lesson-quality-reviewer (Findings: 2)

1. "Keeping context small": compaction is new but has no worked example. Add a short one, e.g. a few-line summary replacing a 10-step history, with token counts.
2. "The context window is working memory": the new idea of the window and tokens has only a prose size comparison. Add a small worked count, e.g. listing what makes up the 1,530 tokens of a first request.
Also noted (no finding): the lesson is about 4,600 words, about 31 minutes, which fits. The section heading minute labels add up to 42 and should be corrected.
