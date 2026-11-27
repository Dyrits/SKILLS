Fork-added skill: it has no upstream equivalent. It combines the procedures of `review-and-refactor`, `verify`, `hand-off`, `rebase`, and `resolve-merge-conflicts` with a commit and push, bundled as local copies so it runs installed alone.

## What it does

`wrap-up` takes finished work from the working tree to the remote in six stages: review and refactor, verify, commit, integrate, hand off, push. It replaces the sentence "review and refactor, verify, hand off, commit and push" that you would otherwise type to an agent.

Its defining constraint is that it ships only the work, to only the target. It pins the work's paths before editing, stages files by name so unrelated local edits stay out of the commit, and pushes without force to one branch. A **hold** (a failed claim, an open requirement finding, a secret in the staged diff, or work it cannot separate from unrelated edits) stops the commit and the push, while the handoff still records what held.

## When to reach for it

Type `/wrap-up`, or an agent reaches for it when you ask to wrap up or ship the work, or ask for the review, verification, handoff, commit, and push together. Your request is the authorization for the commit and the push of the target branch, and nothing else outward-facing.

It takes an optional fixed point to review from, and an optional remote or branch to push to. Without them it reviews from the merge-base with the branch's upstream (or the default branch) and pushes to the current branch's upstream.

| Your situation | Skill |
| --- | --- |
| Review and refactor only, with a report | [review-and-refactor](./review-and-refactor.md) |
| Prove the work behaves as intended, nothing more | [verify](./verify.md) |
| Write a handoff for another session | [hand-off](../productivity/hand-off.md) |
| All of those, then commit and push | This one |

## Stage order

| Stage | Leaves behind |
| --- | --- |
| 1. Review and refactor | Refactored code and Standards and Specifications findings, uncommitted |
| 2. Verify | A proof under the project's verification records, uncommitted |
| 3. Commit | One commit holding the work and its proof |
| 4. Integrate | The work rebased onto the target's current tip, conflicts resolved, checks rerun; skipped when nothing is behind |
| 5. Hand off | A handoff and its `AGENTS.md` pointer, with a second commit when handoffs are shared |
| 6. Push | The remote branch at your local `HEAD` |

Verification runs after the refactors so the proof covers the code that ships. The commit comes before the handoff so the handoff can cite the commit hash as verified.

## Common questions

**Why two commits?**

With shared handoffs, the handoff cites the work's commit hash, so it can only be written after that commit exists. Local-only handoffs stay uncommitted, so you get one commit.

**What if a check fails or a requirement is missing?**

It holds the commit and the push, writes the handoff anyway, and asks whether to commit and push regardless.

**What if the remote moved while I worked?**

Stage 4 fetches the target and, when it holds commits yours lacks, rebases the work's unpublished commits onto it, resolving conflicts by the intent of each side and rerunning the checks. A conflict it cannot settle from commit messages and specifications stops the push and asks you one precise question. The push is then a fast-forward.

**Does it force-push?**

No. It rebases only commits that are not on the remote yet, and it stops to ask when one already is. A second rejected push stops the run with the divergence shown.

**Will it commit my other local changes?**

No. It records the unrelated edits before starting and stages only named paths.

**How does it differ from Claude Code's bundled `/ship`?**

The bundled `/ship` opens a GitHub pull request, reviews it with `/code-review`, then watches the pull request for up to seven days and pushes fixes. `wrap-up` stops at the push: it adds a Specifications review, a reproducible proof, and a handoff, and it works on any host and any branch, including pushing directly to a branch you name. Use `/wrap-up` to finish and push work, then `/ship` or `/steward` when you want a pull request watched. Claude Code reserves the names `ship`, `ship-local`, and `steward`, so a skill with one of those names is not loaded; that is why this skill is not called `ship`.

## It's working if

- The report has one line per stage, with the proof's path, the handoff's path, and the commit hashes.
- `git status --short` afterward lists only the unrelated edits you had before.
- The remote branch tip equals your local `HEAD`.

## Where it fits

A standalone closing step after [implement](./implement.md), [iterate](./iterate.md), or [divide-and-conquer](./divide-and-conquer.md). It does not call those skills or the five it bundles (review, verification, handoff, rebase, and conflict resolution); it connects to the rest of the flow through the proof, the handoff, and the pointers in `AGENTS.md`.
