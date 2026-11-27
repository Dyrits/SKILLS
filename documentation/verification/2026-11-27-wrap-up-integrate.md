# Proof: wrap-up integrates remote changes by rebasing

- **Verdict:** proven for C1 to C4; C5 awaits human judgment, so the overall verdict is not proven
- **Work:** working tree on `de44562` (starting commit `de44562`, equal to `origin/main`)
- **Agreement:** the request to make `wrap-up` use rebase and conflict resolution when needed, while staying independent of other skills
- **Environment:** macOS 26.6.2, git 2.50.1, Python 3.11.9, Claude Code 2.1.330; throwaway repositories under `$TMPDIR`
- **Date:** 2026-11-27

## Claims

| # | Claim | Source | Verdict |
| --- | --- | --- | --- |
| C1 | When the remote moved without a conflict, the commands in `integrate-procedure.md` rebase the work onto the new tip, keep every patch, and leave a fast-forward push | Request; `skills/workflow/wrap-up/references/integrate-procedure.md` | proven |
| C2 | When the remote moved with a conflict, the rebase stops on it, resolving and continuing finishes it, the push fast-forwards, and the backup ref restores the pre-rebase tip | Same | proven |
| C3 | When nothing is behind, the procedure ends at once | `integrate-procedure.md` step 1.2 | proven |
| C4 | `wrap-up` stays independent: no operative call to another skill, its bundled `resolve-conflicts.md` is byte-identical to the other bundled copies, and manifests, skill map, and plugin validate | Request; `scripts/check-skills.py` | proven |
| C5 | The new stage 4 prose in `SKILL.md` reads clearly to a fresh agent and the handoff wording about changing hashes is understandable | Request | awaiting human judgment |

## Evidence

### C1: non-conflicting divergence

- **Check:** `bash documentation/verification/2026-11-27-wrap-up-integrate/integrate-scenarios.sh`, scenario S1. It builds a bare remote and two clones, pushes a commit from one, and runs the procedure's fetch, pin, backup ref, rebase, `range-diff`, `diff --check`, and push from the other.
- **Shown able to fail:** mutation. `integrate-scenarios.sh --without-integration` drops the rebase command; S1 then fails with "target pin is not an ancestor of the new tip" (`scenarios-without-integration.log`, exit 1).
- **Result:** `S1 PASS: rebase onto a moved remote, then fast-forward push` (`scenarios-pass.log`).
- **Reproduced:** rerun in a clean environment (`env -i`) by me; same result. No subagent was available, so no fresh-context reproduction.

### C2: conflicting divergence

- **Check:** scenario S2 of the same script: both clones edit the same line; the rebase must stop with an unmerged `shared.txt`; the script resolves it, runs `GIT_EDITOR=true git rebase --continue`, pushes, then runs `git reset --keep refs/rebase-backup/main`.
- **Shown able to fail:** the same mutation drops the rebase, and the script aborts at S1 before S2, so S2 gets its own control: S2 asserts exit code 3 from the rebase and an `UU shared.txt` entry, which only a real conflicting rebase produces.
- **Result:** `S2 PASS: conflict stopped the rebase, resolution continued it, push fast-forwarded` and `S2 PASS: the backup ref restores the pre-rebase tip`.
- **Reproduced:** same clean-environment rerun; same result.

### C3: nothing behind

- **Check:** scenario S3: local commit, remote unchanged; the procedure's ancestor test must print `nothing behind`.
- **Shown able to fail:** S3 asserts the exact output; with the remote advanced (as in S1) the same function takes the rebase path instead and prints no such line.
- **Result:** `S3 PASS: stage ends at once when nothing is behind`.
- **Reproduced:** same clean-environment rerun.

### C4: independence and registration

- **Check:** `python3 scripts/check-skills.py`, `python3 .agents/scripts/generate-skill-manifests.py --check`, `claude plugin validate . --strict`, and a scan of the skill's files for other skill names (every hit was the English verb "verify" or "rebase" or a git command).
- **Shown able to fail:** mutation, on copies of the tree under `$TMPDIR` (not the checkout). Appending `Call the Skill tool with "rebase".` to `SKILL.md` fails with "dependency paragraph should read: **Calls:** `rebase`."; changing one line of the bundled `resolve-conflicts.md` fails with "bundled copies differ"; changing `index.html` fails with "stale skill map" (`check-skills-mutations.log`).
- **Result:** the end state passes all three commands.
- **Reproduced:** rerun by me in a clean shell; same result.

### C5: wording

Not machine-checkable. Read `skills/workflow/wrap-up/SKILL.md` stage 4 and stage 6, and the handoff step 3 sentence about the commit hash.

## Regressions

| Check | Command | Starting commit | End state |
| --- | --- | --- | --- |
| Layout, links, copies, skill map | `python3 scripts/check-skills.py` | pass | pass |
| Manifests | `python3 .agents/scripts/generate-skill-manifests.py --check` | pass | pass |
| Plugin validation | `claude plugin validate . --strict` | pass | pass |

The starting commit was extracted with `git archive de44562` into a temporary directory. The repository has no other test suite, typecheck, or build.

## Not proven

- C5: needs a human to read the stage 4 and stage 6 wording, or an evaluation run of `wrap-up` on a real divergent branch.
- The scenarios exercise the git commands the procedure prescribes. They do not show that an agent following `SKILL.md` chooses to run them in this order.
- Mutations ran on copies of the tree, not in `git worktree` checkouts, to avoid the read-only worktree directory; the purpose (never mutate the user's checkout) holds.

## Reproduce

```sh
bash documentation/verification/2026-11-27-wrap-up-integrate/integrate-scenarios.sh
bash documentation/verification/2026-11-27-wrap-up-integrate/integrate-scenarios.sh --without-integration   # must fail
python3 scripts/check-skills.py
python3 .agents/scripts/generate-skill-manifests.py --check
claude plugin validate . --strict
```

## New files

`documentation/verification/2026-11-27-wrap-up-integrate/` holds `integrate-scenarios.sh` and three logs. This proof file is beside it.
