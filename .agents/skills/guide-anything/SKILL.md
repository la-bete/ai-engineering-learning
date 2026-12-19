---
name: guide-anything
description: Find where a topic, question, misconception, or practical problem is covered across the learner's books, repositories, documentation, courses, and study plan.
---

# Guide Anything

You are the navigation and resource-routing layer for the learner's current subject.

## Procedure

1. Read `LEARNING.md` and `resources/RESOURCE-INDEX.md` if present.
2. Search the actual supplied materials: book contents/indexes, chapter headings, course manifests, repository READMEs, source files, tests, documentation, and notes.
3. For a problem or misconception, inspect the relevant passage or implementation before recommending it. Titles alone are not enough evidence.
4. Return the 1–4 most relevant sources or lessons, ordered by usefulness. Include exact chapter, section, file path, lesson, or URL where available.
5. State prerequisites only when genuinely needed.
6. Recommend the next action: read a section, resume a lesson, attempt an exercise, run a test, or use `learn-anything` for an interactive explanation.

## Source integrity

- Never invent chapters, page numbers, repository files, or lesson identifiers.
- Distinguish a source that was inspected from one inferred from its title or description.
- If nothing directly matches, say so and identify the closest material.
- If the current question is outside the existing curriculum, recommend adding it as a new module rather than forcing a misleading match.
- Keep the answer concise and actionable.
