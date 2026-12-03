# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Lesson 0001 (context and memory) has been written but not yet checked: no evidence yet that Riley can say what the context window limits, why it affects cost, or when to use notes versus retrieval.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory.html`, objective O3, 30 minutes) teaches the context window, what is kept between steps and sessions, notes and retrieval, using the makerspace assistant. A cheat sheet is in `cheatsheets/context-and-memory.html`.
- PREFERENCES.md asks for a short plain explanation first, then the detail, one to three worked examples per new idea, a casual tone, and examples from other fields of computer science. Lesson 0001 follows this with RAM and disk, log files and call stacks as the analogies.
- Next in the mission: workflows versus agents, then when several agents pay off (sub-agents are introduced in the primary source for lesson 0001).
