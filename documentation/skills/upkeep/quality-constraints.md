Sources for this adaptation are Addy Osmani's `constraint-driven-development` and Garry Tan's gstack gate-integrity review. Both sources use MIT. [Constraint-driven development](https://github.com/addyosmani/agent-skills/blob/8c99fa36d90068c82d547f7c12a9d67a3e95f4ee/skills/constraint-driven-development/SKILL.md), [gstack gate integrity](https://github.com/garrytan/gstack/blob/54723680fcaf10f6664fda5647de04075e845ba9/review/gate-integrity.md), [Osmani notice](../../../skills/upkeep/quality-constraints/references/addy-osmani-mit.md), [gstack notice](../../../skills/upkeep/quality-constraints/references/gstack-mit.md).

## What it does

`quality-constraints` records the criteria a project has agreed to enforce and checks whether a patch weakens the checks that protect them. It records observed baselines with their provenance so maintainers can decide whether to adopt them as targets.

## When to reach for it

Use `/quality-constraints` to set a measurable acceptance threshold or to investigate a passing run after changes to tests, checks, or snapshots. It inspects what existing checks actually enforce. [Setup](./setup.md) configures project tooling and [codify](./codify.md) documents coding conventions.

## Common questions

**What happens when nobody is available to pick a target?**

The skill records the missing decision, applies established criteria, and continues work that can be checked independently.

**Can a suppression or snapshot update be legitimate?**

Yes. An exception needs a specific reason and whatever approval the project requires. A snapshot update needs evidence that the new output matches the agreed behavior.

## It's working if

- Every agreed criterion has a scope and a check. The record identifies any criterion whose enforcement is unverified.
- Changes that let a former failure pass have a cited finding or a supported disposition.
- The report identifies checks that ran and any comparisons or decisions still open.

## Where it fits

This is a standalone upkeep skill. Its criteria and findings can inform specifications and the evidence used in [review and refactor](../workflow/review-and-refactor.md).
