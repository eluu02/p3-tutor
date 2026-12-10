# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited resource, attention budget, compaction, note-taking, just-in-time retrieval, sub-agents. Use for: what to keep in context, what to save, how to keep it small.
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, context rot, compaction. Use for: exact definitions and current limits (check the page for model sizes).
- [Article: "Contextual Retrieval" (Anthropic)](https://anthropic.com/research/contextual-retrieval)
  Chunking, embeddings, keyword search (BM25) and giving chunks their context; figures are Anthropic's own tests. Use for: designing manual search.

## Wisdom (Communities)

- [Hacker News thread on the context engineering article](https://news.ycombinator.com/item?id=45418251)
  Open practitioner comments, not vetted. Use for: seeing disagreements and counter-examples.
- Local: your design review, instructor and team
  Use for: testing your three-way sort of context, notes and search.

## Gaps

- A moderated forum for agent builders that I have vetted.
- A beginner-friendly source on measuring retrieval quality.
