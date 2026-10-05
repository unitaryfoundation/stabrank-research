#!/usr/bin/env bash
# Bring back what changed under lean/ in the remote workspace on
# Perlmutter (in its checkout or its scratch copy): files added or modified
# there relative to the remote HEAD are copied into the local working copy
# (deletions are reported, not applied), and commits made there that are
# unknown here are fetched into the local ref
# refs/remotes/perlmutter/<workspace>.
#
# Usage: tools/remote_pull.sh [--dry-run] [--force]
#   --dry-run  list what would be copied
#   --force    overwrite local files that themselves have uncommitted changes
set -euo pipefail
. "$(dirname "$0")/remote_env.sh"
DRY=0; FORCE=0
for a in "$@"; do
  case "$a" in
    --dry-run) DRY=1 ;;
    --force) FORCE=1 ;;
    *) echo "usage: tools/remote_pull.sh [--dry-run] [--force]" >&2; exit 2 ;;
  esac
done
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

STATE=$(rssh bash -s -- "$REMOTE_REPO" "$REMOTE_ROOT" "$WS" <<'REMOTE'
set -e
cd "$1"
# Files edited in the scratch copy (newer there) come into the checkout
# first, where git status sees them.
. "$2/env.sh"
case "$3" in (main) SLEAN=$LEAN_SCRATCH/stabrank-research/lean ;; (*) SLEAN=$LEAN_SCRATCH/ws/$3/stabrank-research/lean ;; esac
if [ -d "$SLEAN" ]; then rsync -au --exclude .lake --exclude build "$SLEAN/" lean/; fi
echo "head $(git rev-parse HEAD)"
git status --porcelain -- lean | sed 's/^/status /'
git status --porcelain -z -- lean | tr '\0' '\n' | awk 'substr($0,1,2) !~ /D/ {print substr($0,4)}' | xargs -r -d '\n' sha256sum | sed 's/^/hash /'
REMOTE
)
RHEAD=$(printf '%s\n' "$STATE" | awk '$1=="head"{print $2}')
printf '%s\n' "$STATE" | grep '^status ' | sed 's/^status //' > "$TMP/status" || true
printf '%s\n' "$STATE" | grep '^hash ' | sed 's/^hash //' > "$TMP/hashes" || true

# Commits unknown here.
if ! git -C "$LOCAL_REPO" cat-file -e "$RHEAD^{commit}" 2>/dev/null; then
  LHEAD=$(git -C "$LOCAL_REPO" rev-parse HEAD)
  rssh bash -s -- "$REMOTE_REPO" "$LHEAD" <<'REMOTE' > "$TMP/remote.bundle"
set -e
cd "$1"
if git cat-file -e "$2^{commit}" 2>/dev/null; then
  git bundle create -q - "^$2" HEAD
else
  git bundle create -q - HEAD
fi
REMOTE
  if [ "$DRY" -eq 0 ]; then
    git -C "$LOCAL_REPO" fetch -q "$TMP/remote.bundle" "+HEAD:refs/remotes/perlmutter/$WS"
  fi
  echo "remote commits fetched to refs/remotes/perlmutter/$WS (remote HEAD ${RHEAD:0:7}); merge or cherry-pick them by hand"
fi

# Working-tree changes: paths whose remote content differs from the local
# file are copied; deletions are reported only.
: > "$TMP/copy.list"
while IFS= read -r line; do
  [ -z "$line" ] && continue
  case "${line:0:2}" in
    *D*) echo "deleted on the remote, not applied locally: ${line:3}" ;;
  esac
done < "$TMP/status"
while read -r h p; do
  [ -z "$p" ] && continue
  if [ -f "$LOCAL_REPO/$p" ] && [ "$(shasum -a 256 "$LOCAL_REPO/$p" | cut -c1-64)" = "$h" ]; then continue; fi
  printf '%s\n' "$p" >> "$TMP/copy.list"
done < "$TMP/hashes"
if [ ! -s "$TMP/copy.list" ]; then
  echo "nothing to pull from workspace $WS (remote HEAD ${RHEAD:0:7})"
  exit 0
fi
if [ "$FORCE" -eq 0 ]; then
  CONFLICT=0
  while IFS= read -r p; do
    if [ -n "$(git -C "$LOCAL_REPO" status --porcelain -- "$p")" ]; then
      echo "local uncommitted change would be overwritten: $p" >&2; CONFLICT=1
    fi
  done < "$TMP/copy.list"
  [ "$CONFLICT" -eq 1 ] && { echo "remote_pull: commit or stash them, or --force" >&2; exit 1; }
fi
if [ "$DRY" -eq 1 ]; then
  sed 's/^/would copy: /' "$TMP/copy.list"
  exit 0
fi
rscp "$TMP/copy.list" "$REMOTE_HOST:$REMOTE_WS/.pull-$WS.list"
rssh bash -s -- "$REMOTE_REPO" "$REMOTE_WS" "$WS" <<'REMOTE' > "$TMP/pull.tgz"
set -e
cd "$1"
tar czf - -T "$2/.pull-$3.list"
rm -f "$2/.pull-$3.list"
# The remote state is now known locally: stamp it for remote_sync.sh.
{ git diff HEAD -- lean; git ls-files -o --exclude-standard -z -- lean | sort -z | xargs -0 -r sha256sum; } | sha256sum | cut -c1-64 > "$2/.lean-sync-stamp"
REMOTE
(cd "$LOCAL_REPO" && tar xzf "$TMP/pull.tgz")
sed 's/^/pulled: /' "$TMP/copy.list"
