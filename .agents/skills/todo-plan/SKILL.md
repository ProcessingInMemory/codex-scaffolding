---
name: todo-plan
description: Manage TODO.md and PLAN.md through todo-check, plan-check, and plan-run. Use for turning TODO tasks, questions, or analyses into concise reviewable answers or executable plans, applying feedback marked with > or -->, and executing approved plans with verified checkbox completion.
---

# Todo Plan

Use `TODO.md` as the work source and the existing case variant of `PLAN.md` as the review contract. Keep output proportional to the task; never add empty boilerplate sections.

## PLAN format

Keep each TODO entry and all related content together:

```markdown
# Status
review-needed | ready | running | completed | partially-completed | blocked

# Items

- [ ] Exact TODO text
  - Answer: concise conclusion and evidence
  - Open question: only when a user decision is required

- [ ] Exact implementation TODO text
  - Plan:
    1. Concrete action
    2. Verification command
```

Copy each covered checkbox exactly once under `Items`. Nest `Answer`, `Plan`, `Open question`, `Feedback`, and `Result` under the checkbox they concern; include only applicable fields. Do not create separate top-level sections for them. Do not repeat conclusions or generate empty placeholders, history, or timestamps. Reserve `>` and `-->` for user-authored feedback input.

Format every feedback exchange as a compact technical record:

```markdown
  - `F1` **Short topic**
    - **Feedback:** Exact user feedback
    - **Answer:** Direct response
    - **Decision:** Exact plan change
```

Use sequential `F1`, `F2` identifiers within each TODO item and a short topic that makes scanning easy. Keep `Feedback`, `Answer`, and `Decision` on consecutive nested-list lines with no blank lines. Do not combine separate feedback statements into one record.

## todo-check

1. Read `AGENTS.md`, `TODO.md`, and only the files needed to understand unchecked entries.
2. Copy covered entries unchanged under `Items`.
3. For questions or analyses, nest the direct conclusion and essential evidence under that checkbox as `Answer`; do not create a plan unless repository changes are requested.
4. For implementation or document work, nest concrete ordered actions and executable verification under that checkbox as `Plan`; do not implement them.
5. Nest only unresolved user decisions under the relevant checkbox as `Open question`.
6. Set `Status` to `review-needed` and stop.

During `todo-check`, edit only the plan file. Do not check TODO boxes or create deliverables.

## plan-check

1. Read `TODO.md`, the plan, repository rules, and only necessary context. Treat text after `-->` outside code fences, or a new user-authored `>` line, as feedback. Do not reprocess text already recorded in an `F<number>` feedback record.
2. Nest each feedback statement, response, and applied change under its relevant checkbox as an `F<number>` record, then remove the processed `>` or `-->` text from its original location. No processed feedback marker may remain elsewhere in the plan.
3. Update the checkbox's `Answer` or `Plan` without retaining obsolete or duplicated prose.
4. Set answer-only work to `completed` when fully answered with no open decision. Set executable work to `ready` when unambiguous. Otherwise use `review-needed`.
5. Stop without implementation or TODO checkbox changes.

## plan-run

1. Require `Status: ready`, no unresolved `Open question`, and an unambiguous `Plan`; otherwise nest a concise `Result` blocker under the affected checkbox.
2. Set `Status` to `running` and execute only the approved plan, following `AGENTS.md`. Apply TDD when required.
3. Run planned and repository-required checks.
4. Change a matching TODO checkbox from `[ ]` to `[x]` only after that entry is fully completed and verified. Never guess when source text changed or is ambiguous.
5. Nest concise outcomes as `Result` under each affected checkbox and set `Status` to `completed`, `partially-completed`, or `blocked`.

Resolve answer-only work during `todo-check` or `plan-check`; use `plan-run` only when an approved repository change remains.
