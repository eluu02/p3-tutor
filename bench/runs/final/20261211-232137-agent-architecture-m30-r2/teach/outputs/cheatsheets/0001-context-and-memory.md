# Cheat sheet: context and memory in an agent

- Token: a piece of text the model processes. Count depends on tokenizer, language and content; not the same as words.
- Context window: the limit on tokens the model can work with in one call. It is working memory for that call, not training knowledge.
- What counts: system prompt, every message, tool results, tool definitions, and the model's own answer.
- Between steps: every call resends the whole history. Input cost = sum over steps of the growing history, so cost grows faster than the step count. A tool result is billed again at every later call.
- Caching changes what you pay, not whether tokens count toward the window.
- Context rot: more context, worse recall. Aim for the smallest set of useful tokens.
- Clearing: remove old tool results (cheap when they can be fetched again). Compaction: summarise and continue; lossy, some detail is thrown away.
- Between sessions: the window starts empty. Save facts (e.g. training status, dated) in a file or database run by your code and load them back. Do not save whole transcripts.
- Notes: the agent writes facts outside the window and reads them back; loaded notes cost tokens every session.
- Retrieval: split manuals into chunks, find the few relevant chunks, load only those. Chunks can lose which machine they came from, so tag each with its machine name.
- Up front: fast, one call, no second chance. Just in time: loads only what is needed, slower, more calls. Hybrid: always-needed material up front, long material on demand.

Sources: Anthropic Engineering "Effective context engineering for AI agents"; Claude Docs "Context windows" and "Pricing"; Anthropic "Managing context on the Claude Developer Platform"; "Introducing Contextual Retrieval".
