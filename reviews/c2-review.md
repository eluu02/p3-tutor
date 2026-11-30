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

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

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
