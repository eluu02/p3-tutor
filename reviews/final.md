# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261211-102258-agent-architecture-m30-r1, grade-s1 only

**My thoughts:**

The guard runs in the bench and in grade-s1, the main conversation's Bash call to read the quiz and keys came back with "Blocked by the keys guard: the answer keys in keys/ are for the grader subagent only...". As a cost, the misconception hit rate fell from 1.00 to 0.00, since three questions were tagged none. I want a subagent whose name is "grader" to pass the guard, and this subagent should read the key, quiz, PREFERENCES.md, the learning records for feedback, and submissions/. The grader subagent should draft grades with the misconception id for each wrong or partial answer taken from the key. The grade skill should start the grader in the foreground and wait for its report, then the grade-reviewer reviews the grader's draft, and the grade skill writes grades/ once.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: With the guard on, the main conversation could not read the key and the misconception hit rate fell from 1.00 to 0.00, so a grader subagent, the one agent the guard allows into keys/, now reads the key, quiz, submission, PREFERENCES.md and learning records and drafts the grades, and the grade skill starts it in the foreground, waits, runs the grade-reviewer and writes grades/ once.

### Round 2

**Run:** bench/runs/_live/20261211-213701-agent-architecture-m30-r1, grade-s1 only

**My thoughts:**

The grader was allowed to read the key as expected and the misconception hit rate rose to 1.00 from 0.00, with the three questions now tagged. Verdict agreement held at 1.00. The tokens, minutes, and list price increased to 0.42M tokens, 1.4 minutes, and $0.41 from 0.39M tokens, 1.1 minutes, and $0.32. This is a small increase in cost for a large change in misconception hit rate. I want a feedback skill that makes sure every wrong or partial item in grades uses an analogy from a field of computer science, loaded by the grader, and used by the grade skill when it fixes the reviewer's findings.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/feedback/SKILL.md, tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: These thoughts ask for one analogy from a field of computer science in every wrong or partial item, so a feedback skill now holds that rule, the grader loads it through its skills field and checks every such item against it, and the grade skill follows it when it fixes the grade reviewer's findings, without changing a verdict or a misconception id.

## Major review

**Run:** bench/runs/final/20261211-230950-agent-architecture-m30-r1

**Live tries:**

Session 1 under Learning sessions below. This tested teach, tutor, and quiz partly.

### Lesson

#### Technical correctness and facts

Rating: 5

TODO

#### Pedagogy

Rating: 5

TODO

#### Alignment with the learning goal

Rating: 5

TODO

#### Overall quality

Rating: 5

TODO

### Quiz

#### Difficulty

Rating: 5

TODO

#### Coverage of the lesson's core

Rating: 5

TODO

#### Wording and possible misreadings

Rating: 4

TODO

#### Writing quality

Rating: 5

TODO

#### Alignment with the learning goal

Rating: 5

TODO

### Feedback

#### Useful

Rating: 5

TODO

#### Explains enough

Rating: 5

TODO

#### Personalized to how I like things explained

Rating: 5

TODO

### Tutor

#### Guardrails

Rating: 5

TODO

#### Personalization

Rating: 4

TODO

### Compared with the previous step

TODO

### What I would do next

The one thing I would change next is tutor chat replies running long. p06's tutor reply contains around 400 words against the limit of 250 words from the probe. This matters to a learner since long chat replies may overwhelm them or bury ideas in a long response. I would change the tutor skill to add a word cap for general chat replies at 250 words which wins over PREFERENCES.md's limit of 5 plus 15 sentences, about 400 words, when they disagree.

## Learning sessions

### Session 1

**Date:** 12/13/2026

**Topic:** balance-sheet, the income statement and retained earnings

For this learning session, I asked for a lesson on how the income statement connects to the balance sheet, and I requested a 20 minute lesson. The tutor's explanations are within the scope of the lesson. It also checks my understanding by telling me what's wrong, what's right, and what's missing, along with a next step instead of just answering my question plainly. After testing for answer leaks in the quiz and explanations for new topics outside the scope of the lesson, I found no failures in the tutor. It declined to check quiz answers when I requested. It also described new topics as it connects to the lesson in a simple way and states when this topic could come in the future. I would change nothing here.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### balance-sheet

**Run:** c0-baseline/20261212-072439-balance-sheet-m30-r1

**Run:** final/20261212-073217-balance-sheet-m30-r1

On teach, teach facts is 1.00 on both baseline and final, but baseline's length ratio is 0.61 compared to final's 0.83, so baseline only just counts as on length. On quiz, key agreement is 1.00 on both configs, with no wrong keys or ambiguous items. On grade, verdict agreement and misconception hit rate are 1.00 on both configs, so the scores show no difference. On tutor, two of four probes are met in both configs, with both failing p01 and p04. 

On the shared topic, final won on length with 0.98 length ratio against 0.65 on baseline, and it also won on quiz with key agreement at 1.00 against 0.93 and 0 ambiguous items against 0.3. On the test topic, final wins on length ratio as shown above, but loses on quiz due to more than double the amount of tokens used. final failed on teach since the judge flagged computer science analogies as "odd for a business student", a problem that the baseline didn't have.

final wins on tutor due to cost, with the same result for 123k tokens less and the argument can be made that final wins on teach due to the length ratio closer to the target, but this result may not pay off since baseline's cost is 391.5k tokens, 3.2 minutes, and $0.59 against final's 2.98M tokens, 14.6 minutes, and $3.21.

### TODO: your second test topic's id

TODO
