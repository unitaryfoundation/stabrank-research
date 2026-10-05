#!/usr/bin/env bash
# Mirror the local working copy to the remote workspace on Perlmutter:
# commits travel by git bundle (incremental when the remote already has an
# ancestor, the whole HEAD otherwise), uncommitted changes under lean/
# travel as a patch plus a tarball of untracked files; the checkout (CFS)
# is then rsynced to the scratch copy where lake runs. Idempotent: the
# remote ends at the local HEAD with exactly the local lean/ working tree.
#
# Usage: tools/remote_sync.sh [--force]
#   --force  discard remote changes under lean/ (edits an agent made on
#            Perlmutter and did not bring back with tools/remote_pull.sh)
set -euo pipefail
. "$(dirname "$0")/remote_env.sh"
FORCE=0
[ "${1:-}" = "--force" ] && FORCE=1
HEAD=$(git -C "$LOCAL_REPO" rev-parse HEAD)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

# Remote state: absent, or its HEAD, whether lean/ of the checkout changed
# since the last sync or pull (fingerprint of the working-tree changes
# against the stamp those scripts leave in the workspace directory), and
# files edited in the scratch copy (newer there than in the checkout).
STATE=$(rssh bash -s -- "$REMOTE_ROOT" "$REMOTE_REPO" "$REMOTE_WS/.lean-sync-stamp" "$WS" <<'REMOTE'
set -e
if [ ! -d "$2/.git" ]; then echo absent; exit 0; fi
cd "$2"
echo "head $(git rev-parse HEAD)"
FP=$({ git diff HEAD -- lean; git ls-files -o --exclude-standard -z -- lean | sort -z | xargs -0 -r sha256sum; } | sha256sum | cut -c1-64)
STAMP=$(cat "$3" 2>/dev/null || echo none)
if [ "$FP" != "$STAMP" ]; then git status --porcelain -- lean | sed 's/^/dirty /'; fi
. "$1/env.sh"
case "$4" in (main) SLEAN=$LEAN_SCRATCH/stabrank-research/lean ;; (*) SLEAN=$LEAN_SCRATCH/ws/$4/stabrank-research/lean ;; esac
if [ -d "$SLEAN" ]; then
  rsync -aun --exclude .lake --exclude build --out-format='%n' "$SLEAN/" lean/ | grep -v '/$' | sed 's|^|dirty S  lean/|' || true
fi
REMOTE
)
RHEAD=$(printf '%s\n' "$STATE" | awk '$1=="head"{print $2}')
DIRTY=$(printf '%s\n' "$STATE" | grep -c '^dirty ' || true)
if [ "$DIRTY" -gt 0 ] && [ "$FORCE" -eq 0 ]; then
  echo "remote_sync: the remote workspace '$WS' changed under lean/ since the last sync ($DIRTY path(s); S = edited in the scratch copy):" >&2
  printf '%s\n' "$STATE" | grep '^dirty ' | sed 's/^dirty /  /' >&2
  echo "remote_sync: run tools/remote_pull.sh first, or --force to discard the changes" >&2
  exit 1
fi

# Commits: incremental bundle when the remote HEAD is known here.
MODE=none
if [ -z "$RHEAD" ]; then
  MODE=full
elif [ "$RHEAD" != "$HEAD" ]; then
  if git -C "$LOCAL_REPO" cat-file -e "$RHEAD^{commit}" 2>/dev/null; then
    MODE=incremental
  elif [ "$FORCE" -eq 1 ]; then
    MODE=full
  else
    echo "remote_sync: the remote HEAD $RHEAD is not known locally (commits made on Perlmutter?);" >&2
    echo "remote_sync: run tools/remote_pull.sh first, or --force to overwrite them" >&2
    exit 1
  fi
fi
case "$MODE" in
  full) git -C "$LOCAL_REPO" bundle create -q "$TMP/commits.bundle" HEAD ;;
  incremental) git -C "$LOCAL_REPO" bundle create -q "$TMP/commits.bundle" "^$RHEAD" HEAD ;;
esac

# Working-tree changes under lean/: tracked as a binary patch, untracked as
# a tarball (ignored paths such as lean/.lake and lean/build excluded).
git -C "$LOCAL_REPO" diff --binary HEAD -- lean > "$TMP/lean.patch"
git -C "$LOCAL_REPO" ls-files -z --others --exclude-standard -- lean > "$TMP/untracked.list"
if [ -s "$TMP/untracked.list" ]; then
  (cd "$LOCAL_REPO" && tar czf "$TMP/untracked.tgz" --null -T "$TMP/untracked.list")
fi
NPATCH=$(grep -c '^diff --git' "$TMP/lean.patch" || true)
NUNTR=$(tr -cd '\0' < "$TMP/untracked.list" | wc -c | tr -d ' ')
(cd "$TMP" && tar cf sync.tar $(ls commits.bundle lean.patch untracked.tgz 2>/dev/null))
rscp "$TMP/sync.tar" "$REMOTE_HOST:$REMOTE_ROOT/sync-$WS.tar"

rssh bash -s -- "$REMOTE_ROOT" "$REMOTE_WS" "$REMOTE_REPO" "$HEAD" "$MODE" "$WS" <<'REMOTE'
set -e
ROOT=$1; WSDIR=$2; REPO=$3; HEAD=$4; MODE=$5; WS=$6
STAGE=$(mktemp -d "$ROOT/.sync-$WS.XXXX")
trap 'rm -rf "$STAGE" "$ROOT/sync-$WS.tar"' EXIT
tar xf "$ROOT/sync-$WS.tar" -C "$STAGE"
mkdir -p "$WSDIR"
# The path dependency ../../stabrank/lean_proofs of lean/lakefile.toml
# resolves through this directory: the public checkout itself in the main
# workspace, a symlink to it elsewhere.
[ -e "$WSDIR/stabrank" ] || ln -s "$ROOT/stabrank" "$WSDIR/stabrank"
[ -d "$REPO/.git" ] || git init -q "$REPO"
cd "$REPO"
if [ -f "$STAGE/commits.bundle" ]; then git fetch -q "$STAGE/commits.bundle" HEAD; fi
if git rev-parse -q --verify HEAD >/dev/null; then
  git reset -q --hard
  git clean -fdq -- lean
fi
git checkout -q -B main "$HEAD"
if [ -s "$STAGE/lean.patch" ]; then git apply --binary "$STAGE/lean.patch"; fi
if [ -f "$STAGE/untracked.tgz" ]; then tar xzf "$STAGE/untracked.tgz"; fi
{ git diff HEAD -- lean; git ls-files -o --exclude-standard -z -- lean | sort -z | xargs -0 -r sha256sum; } | sha256sum | cut -c1-64 > "$WSDIR/.lean-sync-stamp"
# Scratch copies, where the builds run: the public project (its .lake holds
# the Mathlib cache, refetched if scratch was purged), then this workspace.
. "$ROOT/env.sh"
PUB=$LEAN_SCRATCH/stabrank/lean_proofs
mkdir -p "$PUB"
rsync -a --delete --exclude .git --exclude .lake "$ROOT/stabrank/lean_proofs/" "$PUB/"
if [ ! -d "$PUB/.lake/packages/mathlib" ]; then
  echo "remote_sync: no Mathlib cache on scratch, fetching it (several minutes)"
  (cd "$PUB" && LEAN_NUM_THREADS=4 nice -n 19 lake exe cache get > "$ROOT/logs/cache_get_$(date +%Y%m%d-%H%M%S).log" 2>&1)
fi
case "$WS" in main) SWS=$LEAN_SCRATCH ;; *) SWS=$LEAN_SCRATCH/ws/$WS ;; esac
SLEAN=$SWS/stabrank-research/lean
mkdir -p "$SLEAN/.lake"
[ -e "$SWS/stabrank" ] || ln -s "$LEAN_SCRATCH/stabrank" "$SWS/stabrank"
rsync -a --delete --exclude .lake --exclude build "$REPO/lean/" "$SLEAN/"
ln -sfn "$PUB/.lake/packages" "$SLEAN/.lake/packages"
REMOTE
echo "synced workspace $WS at ${HEAD:0:7} ($MODE bundle, $NPATCH patched file(s), $NUNTR untracked file(s))"
