# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, compaction, just-in-time retrieval and structured note-taking. Use for: deciding what an agent keeps in context and what it saves or fetches.
- [Docs: "Context windows" (Anthropic API docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What the context window is, what counts toward it, and how each turn re-sends earlier turns. Use for: tokens, the window limit, why every step re-reads the history.
- [Guidance: "Agent memory and state cost management" (AWS Well-Architected agentic AI lens)](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentcost03.html)
  Cost of resending full history, selective retrieval, pruning and memory lifecycle. Use for: keeping per-request cost within a small model budget.
- [Blog: "Agentic memory management" (Elastic Search Labs)](https://www.elastic.co/search-labs/blog/agentic-memory-management-elasticsearch)
  Short-term (session) versus long-term (cross-session) memory. Vendor blog: use for the definitions only.

## Wisdom (Communities)

None added yet.

## Gaps

- No source yet for a dependable token-to-word ratio or current prices; read the token counts the API reports instead.
