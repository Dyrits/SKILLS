# Handoff: refactor skill

Supersedes: none
Workspace: /Users/dgerrits/Codelab/Dyrits/SKILLS, branch `add-security-audit-skill`

To resume: read this whole file first. Treat every claim in State not marked verified as unverified, and check it against the Sources. Read the superseded handoff only when something here cannot be resolved from this file and its Sources. Confirm what was in flight and what you will do next with the user before starting. Never edit this file: a later state goes into a new handoff.

## Goal

Ship a `refactor` skill in `upkeep` that is this repository's equivalent of Anthropic's `code-simplifier` agent: refactor recently changed code for clarity with identical behavior. Done means the skill is registered, documented, proven at the package level, and pushed.

## State

- Verified by Git output: commit "Add the refactor skill to upkeep" (`53bf914`) on `add-security-audit-skill`, on top of `79003a1`, holds the skill, its registrations, its documentation page, and its proof.
- Verified by command output in an export holding only this work: `python3 scripts/check-skills.py` (44 skills), `python3 .agents/scripts/generate-skill-manifests.py --check`, `claude plugin validate . --strict`, and the `package.json` test scripts pass.
- Proof: `documentation/verification/2026-12-01-refactor.md`; C1 to C5 (package and registration) proven, C6 (behavior on real code) unproven, as no skill evaluation was run.
- Review: run inline by the same agent (no subagents available). One Standards finding, a garbled sentence in step 4 of `SKILL.md`, was fixed. No open Specifications findings against the user's request.
- Verified by `git status`: the working tree still holds unrelated, uncommitted review-history work (including hunks in the shared catalogue files and `AGENTS.md`); it was left untouched and is not part of this commit.

## Decisions

- Name `refactor`, not `simplify-code`: the user's word, and it avoids Claude Code's built-in `/simplify`. Recorded in this handoff and the documentation page.
- Do not split `review-and-refactor` into separate review and refactor skills: skills connect only through artifacts, and a split would lose the same reviewers verifying the refactor. `refactor` is the standalone single-pass counterpart instead. User-approved in conversation on 2026-12-01.
- `refactor` carries its own copy of the smell baseline from `review-and-refactor`, plus in-function rules (nesting, dead code, nested ternaries, comments); keeping the two copies aligned is repository maintenance.
- No `model:` field in the skill frontmatter: model choice belongs to the delegation rule, not the skill. User-confirmed.
- Project-specific rules from the upstream agent (function declarations, React Props types) were dropped, since skills ship to other repositories.

## Next

1. Optional: run a skill evaluation for C6 (a sample change with a behavior-preserving test suite) under `evaluations/upkeep/refactor/`.
2. When `review-and-refactor`'s smell baseline changes, update the copy in `skills/upkeep/refactor/SKILL.md`.

## Open questions

None.

## Sources

- Upstream agent: https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md
- Skill: `skills/upkeep/refactor/SKILL.md`; page: `documentation/skills/upkeep/refactor.md`
- Proof: `documentation/verification/2026-12-01-refactor.md`
- Counterpart: `skills/workflow/review-and-refactor/SKILL.md`
- Commit `53bf914` "Add the refactor skill to upkeep"
