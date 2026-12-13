# Review 2 of drafts/0001-context-and-memory.html

## lesson-fact-checker (Findings: 2)

1. Section 2: "kept earlier content is billed as input tokens, like the rest of the conversation history" is stated in the docs only for kept thinking blocks. Scope it to thinking blocks, or present it as the lesson's own inference.
2. Section 3: the docs say it in two sentences, not one ("more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot"). Fix the sentence count or drop it.

Numbers all recheck correct (29,000; 60,000 vs 2,400; 10,960; about 250,960 and 23 times; 11,490).

## lesson-pedagogy-reviewer (Findings: 17)

1. Options contradicting the stem:
   - S3 check: "The model would remember the manuals for the student's next visit, so one paste would be enough" clashes with "paste all 400 pages into every request". Rewrite as a belief about the every-request paste, for example "Pasting all 400 pages every time is fine, because the model keeps the manuals between steps and only reads what it needs".
   - S5 check (Sam): the stem's "no chat ever mentioned it" rules out the transcript and longer-memory options. Drop the clause and say the training was discussed in a chat, or rewrite the two options so they do not depend on the old chat.
   - S4 check: the stem's hints "The calendar can be looked up again" and "the student's name is saved in the store" rule out two options without lesson knowledge. Remove or neutralise the hints.
2. Options standing out by form:
   - S1 check (step 3): the correct option "Only what the program puts into the step-3 input" names no concrete content and is the longest. Make all four name concrete contents.
   - S3 check: the correct option is the longest and the only one without an overclaim; the wrong options carry "only ... ignored ... stays the same", "one paste would be enough", "free". Use measured wording and equal length, for example "Caching lowers the price of repeated pages, so only recall is a concern".
   - S4 check: the correct option "The confirmed Friday 14:00 slot" is the only concrete value. Give each option a concrete value.
   - S5 check: the correct option mirrors the wrong "Save the whole chat transcript, then paste it in...". Vary sentence patterns.
   - S6 "One more": the correct option is the only one with a timing clause and the longest. Give the wrong options timings too.
   - S7 check 1: only the wrong option has an absolute word ("required"); only the correct one names both cost and recall. Soften and have each option mention cost or recall.
   - S7 check 2: the correct "Exact-word search" is the shortest; the wrong "Meaning search first, then exact-word search only if nothing is found" is longest and has "only". Equalise.
3. Options ruled out from the stem alone:
   - S7 check 2: "Browse the manual's table of contents by hand" is not a kind of search; use "Ask the model to recall the code from training".
   - S4 check: "The model's finished plan" is ruled out by "finished" and the stem never lists a plan; say "The model's plan for the next step" and mention it in the stem.
   - S6 Sort 1 and Sort 2: the stems restate the bin definitions ("Only the very next step uses it; after that it is finished", "Every later step of this chat needs it, and no other chat does"). Describe the item's situation instead.
4. More than one defensible answer:
   - S6 Sort 1 (half-finished plan): the next step is a separate call, so "Short-term" is defensible. Say the plan is used within the same call, or define "Context only" as "not carried past the next step".
   - S7 check 1: "Pasting is the better choice at this size, though retrieval would add some setup cost" is defensible at 150 pages (about 60,000 tokens). Make the stem concrete (for example a 20,000-token cap per request) or reword the option so it cannot be defended.
   - S3 check: "Caching makes the repeated pages free, so cost is not a concern, but recall is" has a defensible second half. Make the false part the main claim, for example "Caching removes the cost, so the only reason left is recall".

## lesson-alignment-reviewer (Findings: 17)

1. Sections serving the objective:
   - S2 caching aside: provider billing feature, vendor-flavoured, only used as a distractor. Move to "Go further" and drop it from the distractors, or explain it in one plain sentence.
   - S7 $1.02 estimate: the lesson says the figure is not Riley's; the "paid once, up front" point is enough. Cut it, and the matching parenthetical in "Go further".
   - S7 preparation step ("Cut into chunks and stored", plus cost): keep it as one line and cut the cost estimate.
   - S5/S6 framework and AWS vocabulary ("thread", "thread state", "checkpoints"): use "this conversation" and "all conversations"; move names to "Go further".
   - S4 "tool result clearing": keep the idea, drop the product-flavoured name.
2. Learner's level:
   - S1 "the 40 lines of tool descriptions you wrote": Riley has never written a tool definition. Explain ("the descriptions of each tool the assistant can use, which you will write later").
   - S3 "You already know the same shape from debugging ... 10,000-line log": not shown in NOTES. Frame as "imagine a job fails" or use the chatbot-homework experience.
   - S7 "`grep` across a folder": explain in a clause ("a search for an exact string, like Ctrl+F across all files") or use Python `in`.
   - S7 "(often called RAG)": never used again; cut or move to "Go further".
   - S5 "thread state" in the check option ("which the framework saves for you") and in S6 and Practice: Riley has never called a model from code. Reword as "this conversation's saved messages" and cut "framework" and "thread state".
   - S2 caching aside and S4 "Compaction": keep compaction only if defined next to the plain idea ("summarize and restart").
3. Opening and summary:
   - The opening does not mention choosing between exact-word and meaning search, trimming and summarizing, or the staleness risk of notes. Add a clause.
   - The opening says "sketch" a one-page plan; the practice is "fill in the plan". Soften to "fill in", or add a final prompt to write the plan as a page.
   - Summary "Next lesson: workflows versus agents": not taught or confirmed in NOTES. Cut, or say "your tutor will pick the next topic".
   - Summary "(context rot)": drop the label.

## lesson-quality-reviewer (Findings: 6)

1. Length fits: about 8,700 visible words (about 58 minutes, 0.97 times).
2. PREFERENCES.md:
   - S7 "In short" box uses "retrieval" and "chunks" before defining them. Say it plainly first ("look up only the few relevant paragraphs instead of loading the whole manual"), then name the terms.
   - Extra terms: drop "RAG", "thread-scoped", "cross-thread" and "structured note-taking" from the main text; keep only terms the plan needs.
   - S7 packs four ideas (about 1,240 words) under one 8-minute heading, and S6 stacks notes, stale notes, the AWS one-tier failure and a three-bin sort. Move "up front or just in time" into its own short subsection with a plain-first explanation, or trim it; trim S6.
   - No analogy connects to the learner's ML/DL background. Add one or two big-picture links (for example the window as a model's fixed-size input in S1; retrieval as a lookup outside the model's weights in S7), with no algorithm names or formulas.
   - S6 Sort 3 answer lacks a "Next step:" line; add "Next step: one more question on where this fact should be read from."
   - Warm-up Recall 1 and Recall 2 answers lack a "Next step:" line; add one to each.
