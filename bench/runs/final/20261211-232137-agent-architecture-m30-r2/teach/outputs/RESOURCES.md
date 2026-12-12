# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, note-taking, just-in-time retrieval. Use for: what to keep in an agent's context and what to move out.
- [Docs: "Context windows" (Claude Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What the window is, what counts toward it, how turns accumulate. Use for: exact behaviour of the window.
- [Docs: "Pricing" (Claude Docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  Input versus output billing, tool tokens, prompt caching. Use for: current rates when estimating cost per request; prices change, so read it fresh.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://claude.com/blog/context-management)
  Context editing and the memory tool that persists across conversations. Use for: memory between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  Chunk, embed, retrieve the best chunks, and why chunks lose context. Use for: finding the right page in a long manual.

## Wisdom (Communities)

None chosen yet; no community has been vetted for this topic.

## Gaps

- A vetted community of people building agents, for design-review style critique.
