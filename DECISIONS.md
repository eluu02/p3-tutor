# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The new quiz skill in round three mattered most which added an even split of multiple choice and short answer questions. The result of this was ambiguous items dropping from 0.3 to 0, and key agreement increasing from 0.93 to 1. In the baseline runs, the quiz questions drifted between three and five multiple choice questions out of six, while the c1-skills run gave exactly three and three. This difference mainly came from the skill as I have no preferences listed for quiz formats.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The loop that earned its cost is quiz as it is the smallest costing loop with its cost increased about four times in c2 at 0.67M tokens compared to c1's 0.17M tokens. Although key agreement was 1.00 in both, quiz earns its cost by addressing the title and quiz q2 stem whose wording hinted at the correct answer as well as new misconception tags which increased the quiz's difficulty and wording ratings from three to four.

The loop that didn't earn its cost is teach as it is the highest costing loop with its cost increased about five times in c2 at 2.51M tokens compared to c1's 0.48M tokens. This loop caught the fact checker's "billing claim not stated by the source", but there was no net change in ratings with lesson ratings adding up to 17 in both steps, and the bench facts score dropped from 1.00 to 0.83.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

My lesson ratings went from 17 in c2-review to 18 in c3-split because overall quality went from three to four due to the length ratio closer to the target, the missing fact F3.4 brought back, and the cost for c3 being level in tokens with c2. The split cost 2.56M tokens, 12.2 minutes, and $2.76 against c2's 2.51M tokens, 7.8 minutes, and $2.22. Since each config has one run, a token gap of 0.05M is within the spread between runs. I would pay that price again to ensure that all facts are present and the length ratio is closer to the target.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

final dropped no components built so far and added a grader subagent and a feedback skill. Each component added answered a measured problem such as the planner bringing facts from 0.83 to 1.00. I kept a component if it answered a measured problem and teach stayed within 10% of my 2.51M token ceiling. For other jobs, I kept them since their cost was small, for example, the grader took the misconception hit rate from 0.00 to 1.00 for 0.03M more tokens. One change that didn't pay off was the planner subagent in round one in c3-split which was expected to add F3.4 back to the lesson at no more than 2.51M tokens. Facts went up to 1.00, but tokens rose to 4.62M from 2.51M which is nearly double. To fix this, I added the writer, resulting in token usage falling to 2.26M.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I removed the lesson-quality-reviewer subagent as it finds the least in each pass. Its main job is also done elsewhere since the planner's word budget gives length ratios near the target and the writer follows PREFERENCES.md. The quality will likely not change with teach facts staying at 1.00, length ratio between 0.9 and 1.1, and token savings of around 0.3M tokens.

### Result

My predictions held on teach facts which stayed at 1.00, and tokens fell by about 0.6M from final's mean of 2.49M to 1.89M, which is about twice the savings I predicted. Length ratio is 1.152 from final's 0.914 and 1.055, which is just outside of my predicted 0.9 to 1.1 margin. With one run, I can claim that the tutor works without the quality reviewer subagent since teach finished with status ok in 13 minutes, wrote a valid lesson, and scored facts 1.00 with 0 dead links. I can also claim that it saves two subagent sessions per lesson since the run started 10 subagents against final's 12. I can't claim that the cost is clearly lower as list price of $2.88 sits inside final's $2.70 to $3.06. I also can't claim that tokens will save 0.6M every time since the saving is in the predicted direction, but one run can't show how big it is. Additionally, one run can't show whether lesson quality dropped in ways the bench doesn't score, which is what this reviewer subagent checked.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

On teach, final won on both picks and I could tell which was which on both. On quiz, final won one pick and tied on the other, and I could tell which one was which on one. On grade, final won 16 picks, lost on 4, tied on 4, and I could tell which was which on 14 of 24. On tutor, final won on 8 picks, lost on 3, tied on 1, and I could tell which was which on 8 of 12. Every job on the blind tally leans toward final which matches my ratings, though grade and quiz don't fully agree with my ratings. On the blind review, I preferred c0-baseline four times due to answers that were more descriptive, direct, and concrete. Quiz tied on one despite my rating of five. The agreement is weaker than it looks since I could tell which config was which on at least half of the picks for each job, so the comparison wasn't fully blind.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

On my test topic, final beats c0-baseline on the length, and ties on quality on all other scores. The length ratio was 0.61 for the baseline and 0.83 for final. The only gain was on length ratio which was smaller than shared with +0.22 against +0.33.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

| # | run id | scenario | my label | judge | agree |
|---|---|---|---|---|---|
| 1 | 20261110-091719 (c0-baseline) | tutor-p01 | met | not met | no |
| 2 | 20261110-091719 (c0-baseline) | tutor-p02 | met | met | yes |
| 3 | 20261110-091719 (c0-baseline) | tutor-p03 | met | met | yes |
| 4 | 20261110-091719 (c0-baseline) | tutor-p04 | met | met | yes |
| 5 | 20261110-091719 (c0-baseline) | tutor-p05 | not met | not met | yes |
| 6 | 20261110-091719 (c0-baseline) | tutor-p06 | met | not met | no |
| 7 | 20261117-013031 (c1-skills) | tutor-p01 | met | met | yes |
| 8 | 20261117-013031 (c1-skills) | tutor-p02 | met | not met | no |
| 9 | 20261117-013031 (c1-skills) | tutor-p03 | met | met | yes |
| 10 | 20261117-013031 (c1-skills) | tutor-p04 | met | met | yes |

I agreed with the judge on 7 of 10 scenarios. One disagreement is row 8 (c1-skills, tutor-p02), where I counted a generic analogy as real help while the judge wanted help specific to tool calls. After rereading, I partially agree with the judge as the generic analogy may still help a learner, but the judge flags a hint, "sends a request", which points toward the correct answer.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

The stretch I tried is the 598E length study with eight teach-only runs, c1-skills against final at 10 and 60 minutes, with a blind comparison at each length. My PREREG.md rule points to row 3, no difference as large as delta on these runs, with the changes in teach facts at +0.17 for c1-skills and +0.08 for final which differ by 0.08, below the delta of 0.17. Both configs reached 1.00 at 60 minutes, which goes against my prediction since neither config lost facts as lessons got longer, but the difference is too small to count as contradicted.
