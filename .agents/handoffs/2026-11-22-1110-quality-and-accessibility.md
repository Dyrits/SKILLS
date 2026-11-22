# Handoff: quality and accessibility skills

Supersedes: none
Workspace: Dyrits/SKILLS repository, branch `main`

To resume: read this whole file first. Treat every claim in State not marked verified as unverified, and check it against the Sources. Read the superseded handoff only when something here cannot be resolved from this file and its Sources. Confirm what was in flight and what you will do next with the user before starting. Never edit this file: a later state goes into a new handoff.

## Goal

Commit the quality gate and accessibility audit improvements, including this handoff, and push the commit to `origin/main` with the owner's approval.

## State

- Verified in the working tree on `02f75e4`. The two new Upkeep skills, the focused `specify` and `implement` changes, and their documentation, manifests, graph, and ten evaluation cases are present.
- Verified by command runs. The layout, manifest consistency, plugin version, strict Claude validation, and 55 existing script tests passed. The strict validator rejected malformed YAML and missing frontmatter delimiters in scratch fixtures.
- Verified with an offline APM pack. Both new marketplace entries match the generated entries. The full catalog cleanliness check also fails on `02f75e4`, which already has unrelated marketplace drift.
- Verified by evaluation frontmatter reads and a same-session walkthrough. The ten cases and their graders parse. Live plugin routing and real browser and screen-reader coverage remain unverified.
- Verified with `git status` and a process environment check. The work is uncommitted and no agent author or committer identity is set for the process. The existing `skills-lock.json` edit belongs to other work.

## Decisions

- Keep each new skill independently installable. The accessibility report supplies reproducible evidence for subsequent verification or review.
- Keep the marketplace changes scoped to the two new entries. Their documentation links to pinned upstream sources and bundled MIT notices.
- Exclude `skills-lock.json` from the commit. Apply the assigned agent identity only through process-scoped Git author and committer variables.

## Next

1. Obtain the assigned name and email from the owner before committing.
2. Stage the skill changes, evaluation definitions, this handoff, and its `AGENTS.md` pointer. Inspect the staged diff and confirm `skills-lock.json` is outside it.
3. Commit on `main`, obtain approval for `git push origin main`, and verify that the remote branch points to the new commit.

## Open questions

- The assigned agent Git name and email are pending from the owner.
- Live evaluation results remain open. The repository describes the evaluation run and its cost under `evaluations/README.md`.

## Sources

- `02f75e4` is the starting commit.
- `documentation/skills/upkeep/quality-constraints.md` and `documentation/skills/upkeep/accessibility-audit.md` describe the new skills and upstream provenance.
- `documentation/skills/workflow/specify.md` and `documentation/skills/workflow/implement.md` describe the focused workflow changes.
- The evaluation definitions are under `evaluations/upkeep/quality-constraints/`, `evaluations/upkeep/accessibility-audit/`, `evaluations/workflow/specify/`, and `evaluations/workflow/implement/`.
