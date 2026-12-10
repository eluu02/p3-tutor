# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261203-032008-agent-architecture-m30-r1, full run

**My thoughts:**

This run is the lesson as c2-review makes it, before any split. The lesson's length ratio of 0.773 is within the margin of 0.6 to 1.5. The lesson is self-contained, and its links are live. The gap is the missing F3.4 from c2, and in pass one, the alignment reviewer cut context-window detail, such as the 1M window. The cost in tokens should be no more than c2's 2.51M teach tokens. I want a planner subagent that lists every point an objective needs before anything is written, and marks those points so no reviewer can cut them.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: F3.4 was missing after the alignment reviewer cut context-window detail, so a lesson-planner now lists every required point the objective needs, with its source, before any writing, and the teach skill keeps every listed point through the review fixes.

### Round 2

**Run:** bench/runs/_live/20261210-221030-agent-architecture-m30-r1, teach only

**My thoughts:**

The lesson now covers F3.4 after adding the planner subagent, increasing teach facts to 1.00 from 0.83 in round one. Additionally, the length ratio is closer to the requested length at 0.924 from 0.773 in round one. The downside is cost increased from 2.51M tokens in round one to 4.62M tokens, which is almost double and the opposite of the request from round one to not cost more than c2's tokens. I want a writer subagent that writes the draft from the plan, applies the reviewers' fixes, and writes the final lesson, so cache reads are reduced and the full lesson never sits in the main conversation.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Teach tokens nearly doubled to 4.62M, so a lesson-writer now drafts the lesson from the plan, applies the reviewers' fixes and writes the final lesson, and the teach skill only passes paths and findings, to cut the cache reads of a main conversation that held the draft.

### Round 3

**Run:** bench/runs/_live/20261210-223514-agent-architecture-m30-r1, teach only

**My thoughts:**

The writer subagent did reduce cache reads and token usage from round two. Now, the cost in tokens is just under c2's at 2.26M tokens compared to c2's 2.51M tokens. The downside is the time more than doubled this run at 20.9 minutes from 9.3 minutes in round two, as well as list price increasing to $3.06 from $2.83 in round two. The majority of the increase in time was due to idling past when the lesson and NOTES.md were done about 12 minutes in. I want the teach skill to wait for each subagent's report instead of ending its turn.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: The session sat idle for about 9 minutes after the lesson was done because it started subagents in the background and scheduled a 20-minute wakeup to wait for them, so the teach skill now starts every subagent in the foreground and never ends its turn or schedules a wakeup while one runs.

## Major review

**Run:** bench/runs/c3-split/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
