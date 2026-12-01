Fork-specific skill with no upstream equivalent in the fork this repository follows. It is an independent equivalent of the `code-simplifier` agent in Anthropic's [claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md), written from that agent's described behavior rather than copied. Three differences: it runs as a skill in your session instead of a dedicated agent, it takes its style rules from your project's documented standards instead of rules baked into the prompt, and it shares the smell baseline of [review-and-refactor](../workflow/review-and-refactor.md) so both skills name problems the same way.

## What it does

`refactor` rewrites recently changed code so it is easier to read and maintain, and keeps its behavior identical. It looks for the smells in Fowler's catalogue (_Refactoring_, ch. 3) and a few in-function ones (deep nesting, dead code, nested ternaries, comments that restate the code). It runs the project's tests and checks before and after the edits, reads each final hunk to confirm behavior is unchanged, and leaves the edits uncommitted. It reports anything it noticed but did not change because the change would alter behavior.

By default the scope is the code changed in your working tree. A clean tree makes it ask for a commit or branch range, and a wider scope needs your say-so.

## When to reach for it

Type `/refactor`, or an agent can reach for it when a task fits, for example after a feature works and reads as tangled. It edits files, runs checks, and never commits.

| The situation | The move |
| --- | --- |
| Code you just wrote works but is hard to follow | `refactor` |
| You want a change reviewed against its behavior agreement and the standards, then refactored and checked by the reviewers | [review-and-refactor](../workflow/review-and-refactor.md) |
| The whole architecture needs restructuring | [improve-codebase-architecture](./improve-codebase-architecture.md) |
| Nothing documents how code is written here | [codify](./codify.md) |

## Refactor or review-and-refactor

Both apply the same smell baseline and keep behavior unchanged. `review-and-refactor` adds what `refactor` leaves out: a fixed starting commit, independent Standards and Specifications reviewers, a check against the behavior agreement, and the same reviewers verifying the result. Use `refactor` for a quick single pass on your own recent changes; use `review-and-refactor` when the change must also be shown to match what was agreed.

## Common questions

**Which style rules does it follow?**
Your project's. It finds the conventions file, style guide, and formatter and linter configuration through `AGENTS.md`. A documented rule overrides a smell. With none documented, it matches the surrounding code. It does not impose rules such as function declarations over arrow functions, which belong to one project's conventions.

**Will it change what my code does?**
It is not meant to. A suggestion that needs a behavior change goes into the report as a finding, and a failing check after an edit sends that edit back.

**Why does it ask for a range on a clean tree?**
It has no recent changes to find. Tell it a commit, branch range, file, or directory.

## It's working if

- The diff shows flatter code, clearer names, and less duplication, and no hunk changes what the code does.
- The report names the smell behind each change.
- The checks that passed before still pass.
- The edits are uncommitted and limited to the files you scoped.
- Behavior-changing ideas appear in the report, for you to decide.

## Where it fits

Standalone upkeep: run it after the code works, before you commit or open a review. [review-and-refactor](../workflow/review-and-refactor.md) is the reviewed counterpart in the delivery flow, and [codify](./codify.md) writes the conventions this skill follows.
