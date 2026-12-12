---
name: grade
description: Grade the learner's submission to a quiz in this workspace - a verdict, the misconception id and feedback for every item, written to grades/ as FORMATS.md shows, with the misconception named in plain words inside the feedback; use it when the learner asks to grade or mark a submission, or hands in a complete set of answers to a quiz.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's answers to a quiz: a verdict on each item, the misconception behind a wrong or partial answer, and feedback that helps this learner fix it.
Have the `grader` subagent draft the grades, have the `grade-reviewer` subagent review the feedback, revise it, and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that names a submission gets graded now, without stopping to ask first; put any question for the learner at the end of your final message.
When the learner hands in a complete set of answers to a quiz in the chat, record them first as `submissions/sN.json`, as `FORMATS.md` shows, then grade that submission.
A learner who offers one answer to check before handing a quiz in is not asking for a grade: do not write a submission, and say in one line that you grade a whole quiz once it is handed in.

## The workspace

The current directory is the workspace root, and every path below is relative to it.
Never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.
Never open `keys/`: the keys guard blocks the main conversation from reading or searching it, and only the `grader` subagent may read a key.

## Waiting for subagents

Every step below needs the report of the subagent before it, so start every subagent in the foreground, with `run_in_background: false`, and its report comes back as the tool's result.
Never end your turn while a subagent is running, and never schedule a wakeup or a timer to wait for one: write every file before your final message.

## Read first

1. `FORMATS.md`: the exact shape of the grades file and the rules for ids.
2. `PREFERENCES.md`: how this learner likes feedback, its length and its tone.
3. The quiz in `quizzes/` and the submission in `submissions/`, to know what is being graded; never its key.

## Draft: the grader

1. Start the `grader` subagent with a task message that names the submission, the quiz and the draft's path `drafts/NNNN-sN-grades.json`, and wait for its report.
   It reads the key, grades every item and writes the draft; its verdicts and misconception ids are final.
2. Never write a draft into `grades/`.

## The review loop: at most two passes

A reviewer with a fresh context reads the feedback the way the learner will, without your reasoning in view.

1. Only once the draft file is written, start the `grade-reviewer` subagent with a task message that names the draft grades file, the quiz and the submission, and nothing of your reasoning.
   Wait for its report before you go on.
2. Fix every finding in the draft's feedback, or decide not to and note why, following the feedback rules in `.claude/agents/grader.md` and the `feedback` skill in `.claude/skills/feedback/SKILL.md`, which every `wrong` or `partial` item keeps its analogy under; never change a verdict or a misconception id because of a finding.
3. If the report had any findings, start a new `grade-reviewer` on the revised draft, wait for its report, and fix what it finds.
   Stop after two reviews, or as soon as a review reports `Findings: 0`.

## Write the files

1. Write the final grades to `grades/NNNN-sN.json` exactly as `FORMATS.md` shows, with the Write tool, once.
2. Write the loop's record to `review-records/NNNN-sN-grade.md`: how many passes ran, each reviewer finding in a line with the item id, and for each one what you changed or why you left it.
3. Write a learning record when the grades are evidence, real understanding of something non-trivial or a misconception to work on, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`.
4. Update `NOTES.md` with what the learner now knows and does not yet know.

## Finish

End with a short message to the learner: the summary, with any open misconception named in words, and the one next step.
Write every file before this message, never after it.
