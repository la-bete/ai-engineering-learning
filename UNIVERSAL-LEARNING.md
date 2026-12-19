# Universal Learning Skills

This repository now contains two compatible learning systems:

- The original AI Engineering from Scratch skills and the existing root `LEARNING.md` remain dedicated to that curriculum.
- The `*-anything` skills provide a subject-independent learning workflow for other topics.

## Start a new subject without disturbing AI Engineering progress

Create a separate workspace, for example:

```text
subjects/
└── python/
    ├── LEARNING.md
    ├── resources/
    │   ├── books/
    │   ├── repositories/
    │   └── documentation/
    ├── lessons/
    ├── exercises/
    ├── projects/
    ├── notes/
    └── assessments/
```

Open `subjects/python` as the Codex working folder. Add or link the books, repositories, documentation, and exercises you want the tutor to use. Then invoke:

1. `start-anything` — define your goal, inventory resources, create a curriculum and learning record.
2. `find-level-anything` — assess your starting point.
3. `learn-anything` — teach one interactive lesson at a time.
4. `guide-anything` — find the best source or lesson for a topic or problem.
5. `assess-anything` — test understanding and record mastery evidence.

Repeat the pattern for Go or any other subject by creating a separate folder such as `subjects/go`. Each folder has its own `LEARNING.md`, so progress remains independent.

## Design principles

- Resource-first: use the learner's supplied books, courses, repositories, standards, and documentation as the primary curriculum when suitable.
- Experience-aware: assess the learner's existing knowledge and skip only what they can demonstrate.
- Subject-neutral: adapt teaching and assessment methods to the discipline.
- Interactive: ask the learner to reason, explain, solve, build, or apply.
- Evidence-based: distinguish introduced, practised, mastered, and needs-review.
- Persistent: update the subject's own learning record after completed sessions.
- Non-destructive: never overwrite another subject's state or the original AI Engineering learning history.

## Codex

These skills live under `.agents/skills/` and are intended for Codex discovery when this repository or a subject workspace containing the skills is open. If you keep the skills in this repository and open a nested subject folder, confirm the host discovers parent-project skills in your Codex version. If it does not, open the repository root or copy/install the skill folders into the subject workspace's `.agents/skills/`.
