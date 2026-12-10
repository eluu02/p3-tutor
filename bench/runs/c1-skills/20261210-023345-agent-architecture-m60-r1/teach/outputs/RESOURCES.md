# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite budget, context rot, trimming, structured note-taking, just-in-time retrieval. Use for: what to keep in context and how to manage it.
- [Docs: "Context windows" (Anthropic Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How tokens count toward the window, compaction and context editing. Use for: current window sizes and rules.
- [Article: "Building effective agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
  The augmented model (retrieval, tools, memory), workflows versus agents. Carries a note that tooling has changed since Dec 2024. Use for: architecture choices.

## Wisdom (Communities)

- [Hacker News discussion of the context-engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioners debating context tradeoffs; uneven quality. Use for: seeing real disagreements.
- Local: makerspace staff. Use for: real student questions to test retrieval.

## Gaps

- A high-trust, non-vendor source on retrieval evaluation (chunking, top-k testing) is still missing.
