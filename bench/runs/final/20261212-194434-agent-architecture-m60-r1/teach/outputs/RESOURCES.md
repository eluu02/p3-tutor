# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on the attention budget, context rot, just-in-time retrieval, compaction and note-taking. Use for: deciding what an agent keeps in context and what it fetches or saves.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What the window is, what counts toward it, how history grows each turn, and what happens on overflow. Use for: cost and size reasoning about one long session.
- [Docs: "Memory tool" (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory across sessions as files the application stores, with limits and safeguards. Use for: designing what the assistant saves between visits.
- [Docs: "Glossary" (Claude Platform)](https://platform.claude.com/docs/en/about-claude/glossary)
  Short definitions of tokens, context window and RAG. Use for: quick term checks.

## Wisdom (Communities)

- None chosen yet; the lesson names one for testing the skill.

## Gaps

- A vendor-neutral source on retrieval over long documents (chunking, ranking) for the manuals.
