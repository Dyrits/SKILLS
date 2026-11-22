---
description: A backend proof request should not activate accessibility auditing.
tags: [upkeep, accessibility-audit]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Verify that the invoice retry job schedules a second attempt after a timeout. I need a reproducible proof against the worker and test runner. The ticket includes a link to the billing web UI for context, but this check is entirely about backend scheduling.
