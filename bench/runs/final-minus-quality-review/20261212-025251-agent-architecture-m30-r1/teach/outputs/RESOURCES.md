# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, note-taking and just-in-time retrieval. Use for: deciding what an agent keeps in context and what it saves.
- [Docs: "Context windows" (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What fills the window, how turns accumulate, and how kept tokens are billed. Use for: reasoning about context size and cost per request.
- [Docs: "Memory tool" (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory as a file store the application controls, with safeguards. Use for: designing what the assistant saves between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Retrieval over chunks and the lost-context failure of chunks. Use for: finding the right page in a long manual.
- [Docs: "Token counting" (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Counting tokens before sending; counts are estimates. Use for: budgeting cost per request.

## Wisdom (Communities)

No community recorded yet.

## Gaps

- A trusted community for agent builders, to be found with the learner.
