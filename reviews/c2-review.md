# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261126-225901-agent-architecture-m30-r1, quiz

**My thoughts:**

The same issues for quiz question wording still stand from my major review of c1-skills. For q1, the correct option is the only one that starts its answer differently, allowing a learner to pick the odd one out. For q2, the title includes wording that is accepted in the key, allowing a learner to copy the answer from it. I want the quiz reviewer to check that no multiple choice option stands out by its form and no answer wording is repeated in the title or anywhere else the learner might see. 

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: q1's correct option was the only one that started differently and q2's answer was in the quiz title, so a quiz-reviewer now checks a draft in drafts/ for options that stand out by form and for answer wording in the title or other items (plus the c1 review's checks on restated stems and real-misconception distractors), and the quiz skill revises at most twice before writing quizzes/, keys/ and review-records/NNNN-quiz.md once.

### Round 2

**Run:** bench/runs/_live/20261127-000716-agent-architecture-m30-r1, quiz and grade-s1

**My thoughts:**

The reviewer subagent fixed the title that stated the key idea and possible answers that give away the right answer. For example, q2's options now come in pairs with two options starting with "An agent" and the other two starting with "A workflow", so no single option starts differently as it did in round one. The key now includes more distinct misconceptions instead of mapping multiple answers to one misconception which is a good addition. This run used 515.6k tokens in 3.3 minutes for the quiz against 211.9k and 1.2 minutes in round one's run. I want the grade reviewer's main check to be that every wrong or partial answer ends with a concrete next step.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: In grade-s1 the wrong and partial items ended on an explanation or a topic pointer rather than a next step, so a grade-reviewer now checks a draft in drafts/ for a concrete next step on every wrong or partial item (plus the c1 review's check that every gap is named in plain words), and the grade skill revises at most twice before writing grades/ and review-records/NNNN-sN-grade.md once.

### Round 3

**Run:** bench/runs/_live/20261127-085344-agent-architecture-m30-r1, grade-s1 and teach

**My thoughts:**

With the grade reviewer, feedback for each wrong or partially correct answer now includes a concrete next step for studying. The reviewer caught next steps that are a general habit or that asked to edit the answer which are not concrete or useful in determining what to study next. Additionally, it caught a missing gap in the summary. The cost increased in grading at 385.5k tokens and 1.3 minutes versus 127.0k tokens and 0.5 minutes in round two. I want the teach reviewer to check that every claim credited to a source states what the source says, with its conditions stated exactly. For example, the "Keeping context small" section lists three tools (clear old tool results, compaction, sub-agents), but the cited article names compaction, structured note-taking and multi-agent architectures, and calls tool result clearing a form of compaction.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-fact-checker.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson's "Keeping context small" section credited the context engineering article with three tools it does not list, so a lesson-fact-checker, the first of four teach reviewers, now checks every claim in a draft in drafts/ against the source it cites, with conditions stated exactly, and the teach skill revises at most twice before writing lessons/ and review-records/NNNN-teach.md once.

### Round 4

**Run:** bench/runs/_live/20261130-200505-agent-architecture-m30-r1, teach

**My thoughts:**

The only change was the tutor's config and the lesson it wrote. For the config, the teach skill now drafts a lesson and runs the fact-checker on the draft, then writes the lesson once with a review record. The lesson's differences are run-to-run variations rather than the fact checker's doing. The fact checker found no problems and removed nothing, so no major changes were made. The "three tools" statement was removed but I can't credit the reviewer since this is a new lesson. The cost in the fact checker increased to 607.4k tokens in 2.9 minutes from 471.3k tokens in 2.3 minutes for the run in round three. I want a pedagogy reviewer to check that no "Check yourself" question option can be ruled out from the stem alone, or by its form or by contradicting the stem. For example, the second "Check yourself" question in the lesson rules out at least one answer since the question states "A tool result of 1,000 tokens is added at step 2" and a possible answer states "because it is present from the first call".

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-pedagogy-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The second Check yourself had an option that contradicts its stem ("present from the first call" against "added at step 2"), so a lesson-pedagogy-reviewer, the second of four teach reviewers, now checks every Check yourself in the draft for options a learner can rule out by contradicting the stem, by their form, or from the stem alone, and the teach skill runs it beside the fact-checker in the same capped loop.

### Round 5

**Run:** bench/runs/_live/20261130-203233-agent-architecture-m30-r1, teach

**My thoughts:**

The pedagogy reviewer findings led the skill to rewrite every option set with parallel shapes and make the wrong options real beliefs. In the lesson, question two's "help" versus "hurt" options are good parallel options. This came at a cost of 1.73M tokens and 6.4 minutes from 607.4k tokens and 2.9 minutes for round four. I want the alignment reviewer to ensure that every section serves the stated objective and is taught at the learner's level. The Mythos line, "in beta for Claude 4.6 and later models (and Claude Mythos Preview)", is content that is beyond the scope of the lesson.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-alignment-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson carried detail beyond its scope (the model and beta-status line in the compaction aside), so a lesson-alignment-reviewer, the third of four teach reviewers, now checks that every section serves the stated objective at the learner's level and that the opening and summary match the sections, and the teach skill runs it beside the other two and lets its cuts win over details a fact-check added.

### Round 6

**Run:** bench/runs/_live/20261202-150146-agent-architecture-m30-r1, teach

**My thoughts:**

The alignment reviewer made the biggest changes by cutting out several pieces of less relevant or out of scope content. It cut a table, list of commands, a Claude Code and NOTES.md example, etc. It also fixed section times so they add up to 30, but the lesson still is estimated to read in 23 minutes, and every run in this step has come in between 0.68 and 0.76 on length. The cost increased to 2.91M tokens and 8.1 minutes with three reviewers from 1.73M and 6.4 minutes with two reviewers in the last round. This is the biggest jump so far. Cutting commands was good as it strays from the idea to describe ways to operate the vendor's tool and the reviewer did remove the model-specific detail it was built to catch. The Claude Code and NOTES.md examples being cut are over-cutting as they are concrete examples of the topic. Overall, the alignment reviewer harmed more than it helped since it cut concrete examples that may be useful to the learner, even if more irrelevant content is cut. Another harm was swapping OS and database analogies for Python ones which my preferences don't ask for. I want an overall-quality reviewer to check that the length of the lesson fits the requested minutes and the lesson follows PREFERENCES.md as a whole.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-quality-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Every lesson in this step read short of its 30 minutes (0.68 to 0.76) and the alignment cuts swapped analogies PREFERENCES.md did not ask for, so a lesson-quality-reviewer, the last of four teach reviewers, now checks the draft's estimated length against the requested minutes, section by section, and its fit to every stated preference, and the teach skill adds length only from each section's own topic and lets the learner's preferences win over alignment cuts on examples and analogies.

## Major review

**Run:** bench/runs/c2-review/TODO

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

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
