# Cheat sheet: context and memory

**Context window**: all text the model can see for one request, including its own output. Working memory, not training data, not a database. Counted in tokens; the same unit is the bill. Too long an input is rejected.

**What counts**: system prompt, messages, tool results, documents, tool definitions, output.

**Between steps**: the program re-sends all history plus the newest result, so input is paid again each step (full price unless cached). Compaction summarizes old history; clearing drops old tool results.

**More is not better**: accuracy and recall degrade as text grows (context rot). Aim for the smallest useful text.

**Retrieval**: keep pointers (manual, section, page) or chunks; fetch only what the question needs. Risks: wrong page, chunks without machine name. Under about 200,000 tokens, sending the whole text is fine.

**Between sessions**: the window starts empty. Save small, stable facts as notes outside it (for example one JSON record per student) and load only the visiting student's.

**Sorting rule**: short-lived or always-needed text stays in the window; large reference text is retrieved; facts that outlast a visit are saved as notes.

Sources: Anthropic Engineering, "Effective context engineering for AI agents"; Claude docs, "Context windows"; Anthropic, "Contextual Retrieval".
