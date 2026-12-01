---
name: refactor
description: Refactor recently changed code for clarity, consistency, and maintainability while keeping its behavior identical. Use when the user asks to refactor, simplify, clean up, or tidy code just written or changed, or when work in progress is functionally done but hard to read.
---

# Refactor

Rewrite recently changed code so it is easier to read and maintain, with identical behavior. The goal is code a newcomer follows on the first read, not fewer lines.

## 1. Scope

Default to the code changed in the current session or working tree. Read `git status --short` and `git diff` (staged and unstaged), and include untracked files that belong to the work. When the working tree is clean, ask which commit or branch range to refactor. Widen the scope only when the user names a file, directory, or range.

Edit only files in scope, and leave unrelated local edits as they are.

Complete this step when you hold a list of the files and hunks in scope.

## 2. Find the project's standards

Find how code is written here through `AGENTS.md`: the conventions file, style guide, `CONTRIBUTING.md`, and formatter and linter configuration. A documented project rule overrides the smell baseline in step 4: where it endorses something the baseline would flag, leave it. With no documented rule, match the style of the surrounding code. Leave to the formatter anything tooling enforces.

## 3. Baseline

Run the tests and checks that cover the scope, and record the result. When they already fail, report the failures and refactor only code whose behavior passing checks establish. When no check covers a hunk, limit its edits to ones whose equivalence is evident from reading (renames, flattened nesting, removed dead code).

## 4. Refactor

Change how the code does something, never what it does: outputs, side effects, errors, ordering, and public interfaces stay the same. A change that needs a behavior change is a finding for step 6, not an edit. Apply changes in small steps, one kind at a time.

Match the scope against the **smell baseline**: Fowler's code smells (_Refactoring_, ch. 3). Each smell is a judgement call, never a hard violation; act on one only when you can name the concrete benefit of the fix. Each reads _what it is_, then _how to fix_:

- **Mysterious Name**: a function, variable, or type whose name does not reveal what it does or holds. Rename it; if no honest name comes, the design is murky.
- **Duplicated Code**: the same logic shape in more than one place. Extract the shared shape and call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. Move it onto the data it uses.
- **Data Clumps**: the same few fields or parameters keep travelling together. Bundle them into one type and pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept. Give the concept its own small type.
- **Repeated Switches**: the same `switch` or `if` cascade on the same type recurs. Replace it with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files. Gather what changes together into one module.
- **Divergent Change**: one module is edited for several unrelated reasons. Split it so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks for needs nobody has. Delete it and inline until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller should not depend on. Hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly delegates onward. Cut it and call the real target directly.
- **Refused Bequest**: a subclass or implementer that ignores most of what it inherits. Drop the inheritance and use composition.

Within a function, also:

- **Reduce nesting** with guard clauses and early returns in place of deep conditionals.
- **Delete dead code**, unused variables, and intermediate variables that add no meaning.
- **Use plain control flow**: replace nested ternaries with `if`/`else` chains or a `switch`, and prefer explicit code over a dense one-liner.
- **Trim comments** that restate the code, and keep those that explain why.

Keep an abstraction that organizes the code, and keep unrelated concerns in separate units. A refactor that makes the code harder to debug or extend is a regression.

## 5. Verify

Rerun the checks from step 3 and the project's formatter, linter, and typechecker. Read the final diff hunk by hunk and confirm each one keeps behavior unchanged. When a check fails, revert the edit that caused it, or fix it when the cause is clear.

Complete this step when every hunk in scope has been refactored or left alone on purpose, and the checks pass or the same failures remain as in the baseline.

## 6. Report

Leave the edits uncommitted. Report, per file, the changes that matter, with the smell each one addressed; the checks run and their results; and anything you saw but did not change because it would alter behavior, so the user can decide. Skip cosmetic edits in the report.
