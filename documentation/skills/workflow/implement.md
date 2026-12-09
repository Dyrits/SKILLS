Derived from upstream `implement`, verified at revision `d81f3a1`.

The version-sensitive documentation check draws on Addy Osmani's MIT-licensed work. [Source-driven development](https://github.com/addyosmani/agent-skills/blob/8c99fa36d90068c82d547f7c12a9d67a3e95f4ee/skills/source-driven-development/SKILL.md).

## What it does

`implement` builds authorized work and commits it on the current branch. Its input is settled intended behavior, not an invitation to redesign the scope. It accepts shared specifications, a task, or an explicit user-approved living work batch.

It uses test-driven development at agreed seams, diagnoses a reported bug before editing code, and reports its verification evidence. It carries its own copies of the [test-first](./test-first.md) rules, the [debug](../upkeep/debug.md) diagnosis loop, and the project document contract. Run on its own, it keeps local documents current, with unfinished acceptance and evidence in working state, and records completed authorized agreements and deliveries in the changelog. Handed one task by a coordinating skill, it returns that evidence instead, so parallel implementers never write the same records.

It does not review its own work. The review runs once over the whole batch: [divide-and-conquer](./divide-and-conquer.md) runs it after merging and [iterate](./iterate.md) at its milestones. A standalone run ends with the starting commit, scope, agreement, and evidence a review such as [review-and-refactor](./review-and-refactor.md) starts from; it does not start one.

## When to reach for it

Type `/implement`, or let an agent hand it a task, such as one implementer in a parallel run. Use it when the behavior is agreed and the next step is code. Use [prototype](../shaping/prototype.md) only for a user-approved experiment answering an unresolved design question.

## Common questions

**Why does it not review its own work?**

So a batch gets one review, not one per task. Many parallel implementers each running a full review would multiply the cost without adding coverage, since the review compares the whole batch with its agreement.

**Do I need a standalone specification or published task?**

No. An explicit approved batch in working state can supply the agreement. Global and capability requirements still apply. A backlog candidate or unresolved draft is not authorization.

**Does passing the test suite mean acceptance is complete?**

Only for the behavior those tests establish. Appearance and interaction may need human judgment. Missing validation remains visible instead of becoming a delivery claim.

**Where do the test seams come from?**

From the capability's blueprint when your `AGENTS.md` names one: its seams and acceptance table are the agreed design. Without one, the agent states the seams it assumed before the first test, records them in its report, and proceeds; you can redirect them at any point. When the shape of the interface itself is in question, the agent settles it with you before writing tests, or reports it as a blocker when no one can answer.

**I passed `#2` and it started on the wrong task.**

An agent can resolve a bare number against another numbered list in context, such as a todo file or checklist. When you pass a task reference, `implement` fetches it from the configured tracker and states its title before starting, and asks when the reference is ambiguous. Check that the title is the task you meant; the issue URL or `owner/repo#2` removes the ambiguity.

**How does it check browser interaction?**

With whatever the harness offers: a browser tool, or a scripted run with a browser automation library the project already uses. When no way is available, the check is reported as could not run.

**When does it look up framework or API documentation?**

When the implementation depends on uncertain or version-sensitive behavior, it checks the official documentation for the project's version. It cites what it found and records any remaining uncertainty. Settled project behavior can be checked locally.

## It's working if

- The final report traces intended behavior to the originating agreement, ready for review.
- The commit includes verified work, and unfinished acceptance has evidence and a resumption pointer.
- Scope conflicts come back to you rather than becoming weaker requirements.

## Where it fits

This is the implementation chain step after [taskify](./taskify.md), following [specify](./specify.md), and before [review-and-refactor](./review-and-refactor.md). [iterate](./iterate.md) carries the same discipline for every batch. [divide-and-conquer](./divide-and-conquer.md) coordinates parallel work.
