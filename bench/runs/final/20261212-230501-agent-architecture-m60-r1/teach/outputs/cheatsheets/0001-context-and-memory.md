# Cheat sheet: context and memory in an agent

## Where does each thing live?

| Thing | Where | Lasts how long | Costs tokens when |
|---|---|---|---|
| System prompt, tool definitions | In the window, resent every call | Every call | Every step |
| Messages, tool calls, tool results | In the window, resent every call | This conversation (short-term) | Every step after they appear |
| Scratch plan | In the window only | One step | That step |
| Student facts (training status) | Long-term store, keyed by student | Across conversations | When loaded in |
| Notes the agent writes | File or database outside the window | Until changed | When loaded in |
| Manuals | Search store of chunks | Permanent | Only the chunks retrieved |

## Rules of thumb

- The model keeps nothing between calls; the program rebuilds the window each step.
- Bill for a request = sum of the input size at every step, not the final size.
- A tool result of N tokens that stays for k more steps costs N times k.
- Bigger window is not better: recall drops as it fills. Send the smallest useful set.
- Drop what you can fetch again or no longer need; keep what only this conversation knows.
- Facts that can change (training status) are read from the real record at the time of use; notes hold only what is cheap to have slightly wrong.
- Keep scratch (short-term) apart from stable facts (long-term).

## Retrieval checklist

1. Do the manuals fit the window (under about 200,000 tokens, about 500 pages)? Then retrieval is optional, but cost and recall still favour sending less.
2. Query is a code or model number: exact-word search. Loose question: search by meaning. Use both.
3. Check that chunks keep their context (machine name, section).
4. Load what every request needs up front; fetch the rest just in time.
5. Chunk preparation is a one-time cost; resending pages is a cost at every step.
