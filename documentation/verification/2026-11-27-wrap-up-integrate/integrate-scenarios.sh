#!/usr/bin/env bash
# Exercises the git commands that integrate-procedure.md prescribes, in throwaway repositories.
# Usage: bash integrate-scenarios.sh [--without-integration]
# Needs: git 2.38 or later. Writes only under a fresh temporary directory.
# With --without-integration the rebase step is dropped, which must make scenario 1 fail.
set -euo pipefail
export GIT_CONFIG_COUNT=0 GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
export GIT_EDITOR=true
mode="${1:-}"
root="$(mktemp -d "${TMPDIR:-/tmp}/wrap-up-integrate.XXXXXX")"
trap 'rm -rf "$root"' EXIT

setup() { # $1 scenario name: bare remote, a clone for the work, a clone for someone else
  git init -q --bare -b main "$root/$1.git"
  git clone -q "$root/$1.git" "$root/$1-me" 2>/dev/null
  git -C "$root/$1-me" commit -q --allow-empty -m base
  printf 'one\ntwo\nthree\n' > "$root/$1-me/shared.txt"
  git -C "$root/$1-me" add shared.txt && git -C "$root/$1-me" commit -q -m "add shared"
  git -C "$root/$1-me" push -q origin main
  git clone -q "$root/$1.git" "$root/$1-other" 2>/dev/null
}

integrate() { # $1 scenario: the procedure's stage 1 and the rebase command of stage 2
  cd "$root/$1-me"
  git fetch -q origin
  pin=$(git rev-parse origin/main); start=$(git rev-parse HEAD)
  if git merge-base --is-ancestor "$pin" HEAD; then echo "nothing behind"; return 0; fi
  oldbase=$(git merge-base "$start" "$pin")
  git update-ref refs/rebase-backup/main "$start"
  if [ "$mode" = "--without-integration" ]; then return 0; fi
  GIT_EDITOR=true git -c rebase.updateRefs=false rebase --no-autostash "$pin" || return 3
}

# Scenario 1: the remote moved with a non-conflicting commit.
setup s1
echo work > "$root/s1-me/work.txt"; git -C "$root/s1-me" add work.txt; git -C "$root/s1-me" commit -q -m "my work"
echo theirs > "$root/s1-other/theirs.txt"; git -C "$root/s1-other" add theirs.txt; git -C "$root/s1-other" commit -q -m "their work"; git -C "$root/s1-other" push -q origin main
integrate s1
cd "$root/s1-me"
git merge-base --is-ancestor "$pin" HEAD || { echo "S1 FAIL: target pin is not an ancestor of the new tip"; exit 1; }
git range-diff "$oldbase..$start" "$pin..HEAD" | grep -q "my work" || { echo "S1 FAIL: range-diff lost the patch"; exit 1; }
git diff --check "$pin..HEAD"
git push -q origin main || { echo "S1 FAIL: push rejected"; exit 1; }
[ "$(git ls-remote origin main | cut -f1)" = "$(git rev-parse HEAD)" ] || { echo "S1 FAIL: remote tip differs from HEAD"; exit 1; }
echo "S1 PASS: rebase onto a moved remote, then fast-forward push"

# Scenario 2: the remote moved with a conflicting commit; resolve, continue, push, undo path.
setup s2
sed -i.bak 's/two/two-mine/' "$root/s2-me/shared.txt"; rm "$root/s2-me/shared.txt.bak"; git -C "$root/s2-me" commit -qam "my edit"
sed -i.bak 's/two/two-theirs/' "$root/s2-other/shared.txt"; rm "$root/s2-other/shared.txt.bak"; git -C "$root/s2-other" commit -qam "their edit"; git -C "$root/s2-other" push -q origin main
set +e; integrate s2; code=$?; set -e
cd "$root/s2-me"
[ "$code" = 3 ] || { echo "S2 FAIL: the rebase did not stop on the conflict"; exit 1; }
git status --short | grep -q '^UU shared.txt' || { echo "S2 FAIL: no unmerged path"; exit 1; }
printf 'one\ntwo-theirs and two-mine\nthree\n' > shared.txt
git add shared.txt && GIT_EDITOR=true git rebase --continue >/dev/null
[ -z "$(git status --porcelain)" ] && [ ! -d .git/rebase-merge ] || { echo "S2 FAIL: rebase unfinished"; exit 1; }
git merge-base --is-ancestor "$pin" HEAD
git push -q origin main || { echo "S2 FAIL: push rejected"; exit 1; }
[ "$(git ls-remote origin main | cut -f1)" = "$(git rev-parse HEAD)" ] || { echo "S2 FAIL: remote tip differs from HEAD"; exit 1; }
echo "S2 PASS: conflict stopped the rebase, resolution continued it, push fast-forwarded"
git reset -q --keep refs/rebase-backup/main
[ "$(git rev-parse HEAD)" = "$start" ] || { echo "S2 FAIL: backup ref did not restore the start"; exit 1; }
echo "S2 PASS: the backup ref restores the pre-rebase tip"

# Scenario 3: nothing behind.
setup s3
echo work > "$root/s3-me/work.txt"; git -C "$root/s3-me" add work.txt; git -C "$root/s3-me" commit -q -m "my work"
out=$(integrate s3)
[ "$out" = "nothing behind" ] || { echo "S3 FAIL: expected 'nothing behind', got '$out'"; exit 1; }
echo "S3 PASS: stage ends at once when nothing is behind"
