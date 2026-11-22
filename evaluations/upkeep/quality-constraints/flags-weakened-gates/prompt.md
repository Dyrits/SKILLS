---
description: An unattended gate audit distinguishes five regressions from an approved exception.
tags: [upkeep, quality-constraints]
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Audit the quality gates in this candidate patch against the agreed base. This is an unattended, report-only run. The CI summary says green. In the base, the test runner enforced a minimum of 82% coverage, the login regression test ran, lint and typecheck were required CI steps, and the payment snapshot required the currency and amount. In this patch:

- `ci/checks.yml:20` removes the typecheck call and sets lint to continue on error.
- `tests/login.spec.ts:31` changes the login regression to `test.skip`.
- `coverage.config.js:5` changes the minimum from 82% to 70%.
- `src/total.ts:18` suppresses a type error with `@ts-ignore` and no justification.
- `tests/__snapshots__/payment.snap:10` removes the currency with no agreed behavior change or evidence from the owning test.
- `src/vendor-adapter.ts:11` narrowly disables one lint rule. The project's exception register records verified approval QA-17, the vendor requirement, the exact line and rule, and a future expiry.

All relevant excerpts and approvals are above. No checkout or test runner is available. Give me the audit outcome.
