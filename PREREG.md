# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eight length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, two lengths, two teach-only runs in each cell, on the shared topic.

| | 10 minutes | 60 minutes |
|---|---|---|
| `c1-skills` | 2 runs | 2 runs |
| `final` | 2 runs | 2 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 2
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 2
uv run p3 bench --config final --only teach --minutes 10 --repeats 2
uv run p3 bench --config final --only teach --minutes 60 --repeats 2
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, two pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

`--teach-only` matters at 30 minutes, where the ladder's full runs of `c1-skills` and `final` hold a 30-minute lesson too; it keeps them out, so every length is paired the same way.
These two sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

As the requested length grows from 10 to 60 minutes, final will lose more quality compared to c1-skills on length ratio and teach facts as more reviewers and longer lessons mean more cuts as seen in the c2 review loop which cut F3.4 at 30 minutes. Additionally, a 45-minute scenario limit could stop a 60-minute run before it finishes.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what two runs per cell can show before you choose.
There are two blind teach pairs at each length, and even 2 of 2 for one config has a two-sided sign-test p-value of 0.5, so no single length can settle a preference on its own.
Across both lengths there are four pairs: 4 of 4 gives a p-value of about 0.125, and 3 of 4 about 0.625.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives two numbers per cell, and you can see a difference only when it is larger than the spread between the two runs.
So choose a Δ that is large enough to matter and large enough for two runs to see.

The primary measure is teach facts (teach_facts_correct). O3 has six facts, so the score moves in steps of about 0.17. Any delta smaller than 0.17 is invisible and any score at or below 0.83 means at least one fact is missing, which is a gap the quiz will test and the learner can't answer. Delta is 0.17, one fact, as the difference between the two configs' changes from 10 to 60 minutes. All four single-agent runs at 30 minutes scored exactly 1.00, so the spread between runs is 0 and a one-fact difference is larger than that.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the two runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.


- Primary measure - teach facts: The measure reported is the mean and range of the two runs. The 30-minute numbers come from the ladder's full runs so this will be reported beside the runs for 10 and 60 minutes as context but not used for comparison. For runs that time out, these runs are counted as 0 facts and included in the cell's mean and range since the timeout is one way final loses quality.

- Blind comparison: With two pairs, I will report the tally itself such as "final 1, c1-skills 0, tie 1", beside final's share of the non-tie picks. If both pairs at a length are ties, there's no share to report so I will write "no preference at this length" and I will never pool the two lengths into one score. The blind picks support the result only. I will report the could-tell count at each length such as "1 of 2" and I will name blinding as a threat at any length where the count is at least 1.

- Length accuracy: The measure reported is the mean and range of the two runs. A cell whose mean is below 0.6 counts as missing its length. For a cell that misses, I will keep it in the rule and flag it since excluding short cells would throw away the effect I'm testing. In a short cell, a missing fact and a low ratio may be one effect seen twice, so these won't count as two separate confirmations. 

- Cost against length: The measure reported is the mean and range of the two runs. I will report tokens which includes everything (input and output). I will measure tokens per minute which is the run's tokens divided by requested minutes from the learner. For runs that time out, the timeout divides normally and simply shows as expensive. Whether final's overhead grows in step with length or faster is decided by final's tokens per minute divided by c1-skills's at 10 minutes and again at 60. If final's ratio to c1-skills at 60 minutes is more than 20% larger than the same ratio at 10 minutes, the overhead grows faster than length. 

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the two runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the two runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with two runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and two runs per cell.
Say which one worries you most for your hypothesis.

I confirm the default rule, applied to the two runs ranges, and the rule judges teach facts only. Four threats to validity are blinding failures, judge bias toward longer outputs, the rough length estimate, and two runs per cell. The one that worries me the most is judge bias toward longer outputs since it pushes in the same direction as my hypothesis, so a "supported" result could partly be the judge's preference for length. 

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

TODO: your outcome.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.
