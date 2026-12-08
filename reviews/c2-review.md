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

**Run:** bench/runs/c2-review/20261203-032008-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

The problem of conditions stated loosely from c1's live lesson is now fixed. Here, the answer to the six-tool-calls question says "Everything so far is still there unless your program clears or compacts it.", which is stated exactly right. The judge found every fact correct but misses F3.4 with the note, the lesson "never says that a larger window does not remove the need to manage context, and it does not mention caching.", which is counted against alignment rather than in here.

#### Pedagogy

Rating: 5

The Check yourself questions now contain distractors that are beliefs that a learner would hold. For example, the question "A booking request takes six tool calls. Which statement about the context at call six is correct?" contains similar answer options which vary slightly, so no answer is given away and each answer is a real misconception that a learner might have.

#### Alignment with the learning goal

Rating: 4

The alignment reviewer made the most cuts to the lesson content. Overall the alignment stays on O3 besides the missing F3.4 fact mentioned in the technical correctness and facts review.

#### Overall quality

Rating: 3

The lesson did not improve from c1 with a final cost of $2.22 and 2.5M tokens. The reviewers fixed sourcing issues and self check quizzes with obvious answers, but content was cut such that the facts present is 5 of 6, rather than 6 of 6 in c1, bringing the rating down. Additionally, the cost of $2.22 and 2.5M tokens is about five times the cost of c1's $0.53 cost and 0.48M tokens, further bringing the rating down.

### Quiz

#### Difficulty

Rating: 4

Quiz distractors are now less obvious and are tagged with a misconception. In the quiz, q5 was the only one with a slightly obvious answer with one open-ended request answer and the rest as concrete one-path requests, which the reviewer flagged, but the quiz skill left it, saying "they are meant to be known short paths", so the issue from c1 still remains, bringing the rating down.

#### Coverage of the lesson's core

Rating: 5

The quiz questions use the same split as in c1 with half of the questions covering who owns the control flow and the other half covers when a workflow is a better choice. No issues here.

#### Wording and possible misreadings

Rating: 4

Correct options no longer give themselves away. The c1 giveaway for q3 was rephrased as "always does the same four things in the same order" in c2. This still hints at a fixed workflow bringing the rating down, but the answer options between the two fixed workflows are similar and contain a real misconception, so no issues on that part.

#### Writing quality

Rating: 5

The key's rationales explain every distractor, for example q3's rationale says "Option d reaches the right design for a false reason: workflows can call models inside steps". Each short answer has three accepted alternatives and a rule for partial credit, for example q4's "Saying only that an agent is more expensive, without the reason, is partial." No issues here.

#### Alignment with the learning goal

Rating: 5

All six quiz questions are tagged O4 and set in the makerspace. q4's "Your sponsor gave you a small model budget" ties directly to the learner's mission. No issues here.

### Feedback

#### Useful

Rating: 4

The fix from c1 is in place, so now every wrong or partial answer ends with a concrete next step. The issue bringing the rating down is a missing s2 grades file since feedback that doesn't arrive isn't useful. This was caused by the grade loop ending its turn while waiting for the reviewer's second pass. I chose to weigh feedback quality on s1 more than one failed delivery, so the rating is a four rather than three.

#### Explains enough

Rating: 5

The summary now names each gap in plain words, for example "In q5 you said the result goes back to the model but not why: so the model can use it to choose its next step or write the final answer". Wrong answers still name the misconception in words before giving its id, and the grade reviewer's second pass also added a plain verdict at the start of wrong answers.

#### Personalized to how I like things explained

Rating: 4

The feedback plainly states what is right and wrong with a short and simple explanation before going into detail. There's no flattery and phrases like "It's tempting because" are close to casual but I won't dock rating for this. The rating drops since none of the s1 feedback uses an analogy from my courses or other fields of computer science. Every example is from the makerspace which is fine.

### Compared with the previous step

TODO

### What the next step should fix

For the lesson, no content relating to objectives or facts should be cut. For example, F3.4 is missing with the judge note saying "never says that a larger window does not remove the need to manage context, and it does not mention caching". A planner subagent may be created to list every point an objective needs before anything is written and no reviewer can cut one. Additionally, the cost doesn't pay off, as teach went from $0.53 and 0.48M tokens to $2.22 and 2.5M tokens with an overall quality drop, so the split should cost no more than c2. Finally, for final, the grade loop must write its grades file before it ends its turn, since grade-s2 ended with "I'm waiting for its second report before I write the final files" and the learner got no feedback.
