# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes, because the bench starts the grade job with /grade and the guard means grading has to go through a subagent that something has to start.

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: Yes, because the bench starts the tutor job with /tutor, and this skill holds the leak check.

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: TODO
- Kept in final: Yes, because the bench starts the quiz job with /quiz, and in final, this skill also runs the quiz-reviewer loop.

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 4 (without) and the c1-skills full run (with)
- Review: TODO
- Kept in final: Yes, because every lesson goes through it, and in final, it runs the planner, the writer, and four reviewers.

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes, because on the shared topic, key agreement for final was 1.00 against 0.93 for the baseline, with 0 ambiguous items against 0.3.

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: Yes, because it checks feedback after the grader drafts it for gaps such as a missing next step.

### lesson-fact-checker

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 3 (without) and Round 4 (with)
- Review: TODO
- Kept in final: Yes, because it checks that each fact is credited to the right source.

### lesson-pedagogy-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 4 (without) and Round 5 (with)
- Review: TODO
- Kept in final: Yes, because it caught a Check yourself option that contradicted its own stem.

### lesson-alignment-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 5 (without) and Round 6 (with)
- Review: TODO
- Kept in final: Yes, because it catches detail beyond the lesson's scope.

### lesson-quality-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 6 (without) and the c2-review full run (with)
- Review: TODO
- Kept in final: Yes, because it reviews the lesson for fit on preferences which can't be seen in a score.

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes, because this subagent, with the writer, brought teach facts to 1.00 in c3-split from 0.83 and brought the length ratio to 1.035 from 0.77, which is closer to the target.

### lesson-writer

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: Yes, because it drafts, fixes, and finishes a lesson so the main conversation never reads the draft.

### grader

- Kind: subagent
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: Yes, because the grader is the only agent that can read the key with the guard on, so grading needs this and this resulted in misconception hit rate rising from 0.00 to 1.00.

### feedback

- Kind: skill
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 2 (without) and the final full run (with)
- Review: TODO
- Kept in final: Yes, because it works for my use case of computer science analogies, but may not fit for every learner.
