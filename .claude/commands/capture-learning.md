---
description: Distill review feedback into a reusable convention and store it in .claude/rules/
argument-hint: "<review feedback in quotes>"
---
Review feedback to learn from:
$ARGUMENTS

Do the following, in order:

1. **Distill** the feedback into ONE general, reusable rule that would apply to ANY
   future feature — phrased as a short imperative (e.g. "Always initialize collections
   before use."). If the feedback is purely task-specific and not generalizable, say so
   and STOP (do not add anything).

2. **Pick the target file** by topic:
   - repository / data access / models → `.claude/rules/repository.md`
   - service / business rules / DTOs → `.claude/rules/service.md`
   - REST / endpoints / routing → `.claude/rules/rest.md`
   - tests → `.claude/rules/testing.md`
   - cross-cutting (applies to all layers) → the "Conventions (cross-cutting)" section
     of `CLAUDE.md`

3. **Check for duplicates** — read the target file; if the rule (or an equivalent) is
   already present, say so and do NOT duplicate it.

4. **Show me** the proposed one-line rule and the target file, then **STOP for my
   approval**. Only after I approve, append the rule as a single bullet to the target
   file.
