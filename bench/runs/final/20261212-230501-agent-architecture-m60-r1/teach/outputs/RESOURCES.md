# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Attention budget, context rot, just-in-time retrieval, compaction and structured note-taking. Use for: deciding what an agent keeps in context and what it writes down.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What the window is, how every turn resends the history, what counts toward it, and how caching changes cost. Use for: token and cost questions about a loop.
- [Docs: Persistence (LangGraph)](https://docs.langchain.com/oss/python/langgraph/persistence.md)
  Thread-scoped checkpoints versus a cross-thread store. Use for: designing memory within a session versus between sessions.
- [Guidance: Agentic AI lens, agent memory (AWS Well-Architected)](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentrel03.html)
  Classifying agent memory as short-term or long-term. Use for: justifying a memory design at a design review.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  When retrieval is needed, how chunks are searched, its limits and cost. Use for: finding the right page in a long manual.

## Wisdom (Communities)

No community has been added yet; ask the learner whether they want one (for example, their design team or a campus group).

## Gaps

- A high-trust source on evaluating retrieval quality for a small document set.
