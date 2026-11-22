Source for this adaptation is Addy Osmani's MIT-licensed `accessibility-engineering`. [Accessibility engineering](https://github.com/addyosmani/agent-skills/blob/8c99fa36d90068c82d547f7c12a9d67a3e95f4ee/skills/accessibility-engineering/SKILL.md), [copyright and license notice](../../../skills/upkeep/accessibility-audit/references/addy-osmani-mit.md).

## What it does

`accessibility-audit` checks rendered web interfaces for barriers, confirms reported violations, and ranks them by their impact on users. It records automated and manual results and rechecks fixes when remediation is in scope.

## When to reach for it

Use `/accessibility-audit` for a page, component, or journey that needs accessibility evidence. Include the interaction states that matter, such as an open dialog or a form with errors.

## Common questions

**What can I conclude from a clean automated report?**

The named tool found zero issues in the tested states. Keyboard operation, screen-reader announcements, and conformance require further evidence.

**How does the report handle an unavailable scanner or screen reader?**

It identifies the affected checks as unrun or incomplete and records what is needed to finish them.

## It's working if

- Each confirmed finding has a location, user impact, and reproduction steps.
- The report names the rendered states and checks actually exercised, with results and evidence.
- A fix has fresh evidence for the affected behavior, with any remaining checks still open.

## Where it fits

This is a standalone upkeep skill. Its report gives [verify](../workflow/verify.md) and [review and refactor](../workflow/review-and-refactor.md) reproducible accessibility evidence.
