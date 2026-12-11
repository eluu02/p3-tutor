# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Quiz 0001 s2 is graded (grades/0001-s2.json); s1 is still ungraded.
  - Knows: the loop defines an agent (q1); the model outputs a tool request with arguments (q2); the program feeds the result back as the next input (q5); counts model calls correctly (q4).
  - Open: M4 (believes the model runs tools itself; showed in q4 reasoning) and M6 (believes an agent needs no stopping condition; q3 wrong).
  - Partial: tool choice relies on the whole description (name, purpose, parameters), not the name alone (q6).
  - Next: a sketch of one makerspace request with each step labelled "model" or "program", plus stop conditions, then tool descriptions.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
