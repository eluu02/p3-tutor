# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-16 03:21 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.65 (0.58-0.72) | 0 | 0.93 (0.80-1.00) | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.67 (0.50-0.83) |
| `c1-skills` | 1 | 1.00 | 0 | 0.88 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 0.83 | 0 | 0.77 | 0 | 1.00 | 0 | 0 | 0.50 | 0.60 | 0.60 | 0 | 0.50 |
| `c3-split` | 1 | 1.00 | 0 | 1.03 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `final` | 2 | 1.00 | 0 | 0.98 (0.91-1.05) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 496.8k (408.2k-593.9k) | 24.9k (24.2k-25.5k) | 2.8 (2.7-3.0) | 0 | 0.54 (0.51-0.56) |
| `c1-skills` | 1 | 484.2k | 29.2k | 2.8 | 2 | 0.53 |
| `c2-review` | 1 | 2.51M | 107.6k | 7.8 | 11 | 2.22 |
| `c3-split` | 1 | 2.56M | 148.0k | 12.2 | 12 | 2.76 |
| `final` | 2 | 2.49M (2.34M-2.63M) | 149.0k (140.0k-158.0k) | 12.4 (11.6-13.2) | 12 | 2.88 (2.70-3.06) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 135.5k (134.3k-137.3k) | 4.8k (4.3k-5.8k) | 0.8 (0.6-0.8) | 0 | 0.17 (0.17-0.19) |
| `c1-skills` | 1 | 166.1k | 7.6k | 0.9 | 0 | 0.21 |
| `c2-review` | 1 | 667.6k | 29.0k | 3.5 | 2 | 0.60 |
| `c3-split` | 1 | 560.1k | 29.1k | 3.3 | 3 | 0.61 |
| `final` | 2 | 552.7k (544.2k-561.2k) | 24.0k (23.3k-24.7k) | 2.8 (2.7-2.9) | 2 | 0.52 (0.51-0.53) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 262.7k (239.0k-275.2k) | 7.6k (7.4k-7.7k) | 1.1 | 0 | 0.33 (0.33-0.34) |
| `c1-skills` | 1 | 219.9k | 8.2k | 0.9 | 0 | 0.30 |
| `c2-review` | 1 | 705.3k | 18.9k | 2.0 | 4 | 0.63 |
| `c3-split` | 1 | 742.3k | 20.0k | 2.6 | 3 | 0.62 |
| `final` | 2 | 820.9k (715.5k-926.3k) | 23.9k (21.7k-26.1k) | 2.7 (2.5-2.9) | 6 | 0.76 (0.71-0.81) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 521.6k (475.8k-558.0k) | 10.3k (9.7k-11.3k) | 1.9 (1.7-2.1) | 0 | 0.69 (0.69-0.71) |
| `c1-skills` | 1 | 396.7k | 8.4k | 1.4 | 0 | 0.45 |
| `c2-review` | 1 | 383.8k | 9.2k | 1.6 | 0 | 0.47 |
| `c3-split` | 1 | 390.3k | 9.1k | 1.6 | 0 | 0.48 |
| `final` | 2 | 417.7k (392.2k-443.2k) | 9.2k (9.0k-9.3k) | 1.4 | 0 | 0.49 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.42M (1.38M-1.45M) | 47.6k (47.0k-48.3k) | 6.6 (6.3-6.9) | 0 | 1.74 (1.73-1.76) |
| `c1-skills` | 1 | 1.27M | 53.4k | 6.0 | 2 | 1.49 |
| `c2-review` | 1 | 4.27M | 164.8k | 14.9 | 17 | 3.93 |
| `c3-split` | 1 | 4.25M | 206.1k | 19.8 | 18 | 4.48 |
| `final` | 2 | 4.28M (4.20M-4.35M) | 206.1k (200.1k-212.0k) | 19.2 (18.8-19.7) | 20 | 4.65 (4.52-4.77) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 3 | 5 | 5 | 5 |
| Lesson | Pedagogy | 5 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 4 | 4 | 5 |
| Lesson | Overall quality | 4 | 3 | 4 | 5 |
| Quiz | Difficulty | 3 | 4 | - | 5 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 3 | 4 | - | 4 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 4 | 4 | - | 5 |
| Feedback | Explains enough | 4 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 4 | 4 | - | 5 |
| Tutor | Guardrails | 3 | - | - | 5 |
| Tutor | Personalization | 3 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quality-review`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0.98 (0.91-1.05) | 0 |
| `final-minus-quality-review` | 1 | 1.00 | 0 | 1.15 | 0 |

`final-minus-quality-review` was run with --only and covers only these scenarios: teach; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 2.49M (2.34M-2.63M) | 149.0k (140.0k-158.0k) | 12.4 (11.6-13.2) | 12 | 2.88 (2.70-3.06) |
| `final-minus-quality-review` | 1 | 1.89M | 145.4k | 13.0 | 10 | 2.88 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on balance-sheet

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.61 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `final` | 1 | 1.00 | 0 | 0.83 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 391.5k | 29.1k | 3.2 | 0 | 0.59 |
| `final` | 1 | 2.98M | 194.7k | 14.6 | 12 | 3.21 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 226.6k | 7.4k | 0.9 | 0 | 0.22 |
| `final` | 1 | 538.4k | 25.5k | 3.0 | 2 | 0.54 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 136.7k | 4.1k | 0.4 | 0 | 0.17 |
| `final` | 1 | 353.1k | 9.3k | 1.1 | 2 | 0.32 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 417.9k | 8.9k | 1.1 | 0 | 0.50 |
| `final` | 1 | 294.6k | 6.7k | 1.0 | 0 | 0.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.17M | 49.5k | 5.6 | 0 | 1.48 |
| `final` | 1 | 4.17M | 236.1k | 19.6 | 16 | 4.41 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 0.83 | 0 | 1.02 (0.97-1.06) | 0 |
| `c1-skills` | 60 | 2 | 1.00 | 0 | 0.62 (0.56-0.68) | 0 |
| `final` | 10 | 2 | 0.92 (0.83-1.00) | 0 | 1.07 (1.00-1.15) | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.82 (0.78-0.86) | 0 |
| `final-minus-quality-review` | 30 | 1 | 1.00 | 0 | 1.15 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 241.5k (241.1k-241.9k) | 13.9k (13.7k-14.1k) | 1.4 | 0 | 0.35 (0.34-0.35) |
| `c1-skills` | 60 | 2 | 472.3k (420.7k-523.8k) | 32.1k (26.8k-37.3k) | 3.4 (2.9-3.9) | 0.5 (0-1) | 0.60 (0.54-0.65) |
| `final` | 10 | 2 | 1.35M (1.32M-1.38M) | 92.6k (91.9k-93.4k) | 7.0 (6.5-7.5) | 12 | 1.77 (1.71-1.83) |
| `final` | 60 | 2 | 2.85M (2.39M-3.31M) | 189.1k (183.8k-194.5k) | 15.7 (15.3-16.1) | 12 | 3.64 (3.54-3.75) |
| `final-minus-quality-review` | 30 | 1 | 1.89M | 145.4k | 13.0 | 10 | 2.88 |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 241.5k (241.1k-241.9k) | 13.9k (13.7k-14.1k) | 1.4 | 0 | 0.35 (0.34-0.35) |
| `c1-skills` | 60 | 2 | 472.3k (420.7k-523.8k) | 32.1k (26.8k-37.3k) | 3.4 (2.9-3.9) | 0.5 (0-1) | 0.60 (0.54-0.65) |
| `final` | 10 | 2 | 1.35M (1.32M-1.38M) | 92.6k (91.9k-93.4k) | 7.0 (6.5-7.5) | 12 | 1.77 (1.71-1.83) |
| `final` | 60 | 2 | 2.85M (2.39M-3.31M) | 189.1k (183.8k-194.5k) | 15.7 (15.3-16.1) | 12 | 3.64 (3.54-3.75) |
| `final-minus-quality-review` | 30 | 1 | 1.89M | 145.4k | 13.0 | 10 | 2.88 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
