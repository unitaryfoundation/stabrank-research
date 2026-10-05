# Shared settings of remote_sync.sh, remote_build.sh, and remote_pull.sh
# (the Perlmutter build host). Sourced, never run. Override with the
# STABRANK_REMOTE_* environment variables.
#
#   STABRANK_REMOTE_HOST  ssh host (default perlmutter.nersc.gov)
#   STABRANK_REMOTE_ROOT  the lean directory on the host
#   STABRANK_REMOTE_WS    workspace name (default main). The workspace main
#                         is $REMOTE_ROOT itself; any other name is
#                         $REMOTE_ROOT/ws/<name>, created on first sync, so
#                         that agents working on different modules build in
#                         separate checkouts (one lake build per checkout at
#                         a time; the Mathlib and public-library builds are
#                         shared).
#
# Sources live in git checkouts under $REMOTE_ROOT (CFS); the Lean projects
# that are actually built are rsync copies under $LEAN_SCRATCH of the
# remote env.sh ($PSCRATCH/lean, Lustre), laid out the same way, because
# Lake needs file locks and the DVS mount of CFS on compute nodes refuses
# them. Scratch is purged after eight weeks without access; remote_sync.sh
# recreates it from CFS and refetches the Mathlib cache when it is gone.
REMOTE_HOST="${STABRANK_REMOTE_HOST:-perlmutter.nersc.gov}"
REMOTE_ROOT="${STABRANK_REMOTE_ROOT:-/global/cfs/cdirs/gen0030/vrusso/lean}"
WS="${STABRANK_REMOTE_WS:-main}"
case "$WS" in
  main) REMOTE_WS="$REMOTE_ROOT" ;;
  *[!A-Za-z0-9_-]*|"") echo "remote_env: bad workspace name '$WS'" >&2; exit 2 ;;
  *) REMOTE_WS="$REMOTE_ROOT/ws/$WS" ;;
esac
REMOTE_REPO="$REMOTE_WS/stabrank-research"
REMOTE_LEAN="$REMOTE_REPO/lean"
LOCAL_LEAN="$(cd "$(dirname "$0")/.." && pwd)"
LOCAL_REPO="$(git -C "$LOCAL_LEAN" rev-parse --show-toplevel)"
# ssh with the login banner suppressed and the connection shared for ten
# minutes (NERSC logins are slow); use "rssh bash -s arg... <<'EOF'" to run
# a script remotely with positional arguments, rscp for copies.
SSH_OPTS=(-q -o BatchMode=yes -o ServerAliveInterval=60 -o ControlMaster=auto
  -o ControlPersist=600 -o "ControlPath=$HOME/.ssh/stabrank-cm-%r@%h:%p")
rssh() { ssh "${SSH_OPTS[@]}" "$REMOTE_HOST" "$@"; }
rscp() { scp "${SSH_OPTS[@]}" "$@"; }
