#!/bin/bash
# Sync the rank-5 pipeline to Perlmutter (NOTES.md 8.15). Run from the laptop.
#
#   bash attacks/dicke-program/pipelines/nersc/sync.sh [--build]
#
# Step 1 mirrors this pipelines directory (the research repo is the source of
# truth) into the public worktree's research/private_dicke (where the C++
# census kernel and the verify_challenge modules live; the Lean sources and
# the 26 MB five-qubit dictionary are left out). Step 2 rsyncs the worktree
# (code only: no .venv, build, .git, Lean, agent state) to
# $NERSC:/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank and
# writes the two commit hashes into GIT_COMMIT there. --build then runs
# nersc/build.sh remotely (editable install of the extension into venv-d72).
set -eu
PIPE=$(cd "$(dirname "$0")/.." && pwd)
WT=/Users/vincent.russo/Projects/genesis/stabrank/.claude/worktrees/agent-a24cea6592be30d0a
NERSC=${NERSC:-perlmutter.nersc.gov}
DEST=/global/cfs/cdirs/gen0030/vrusso/stabrank-dicke/repo/stabrank
rsync -a --delete --exclude lean --exclude __pycache__ --exclude 'data/dict_qubit_5.npz' --exclude paper \
  "$PIPE/" "$WT/research/private_dicke/"
RH=$(git -C "$PIPE" rev-parse HEAD); WH=$(git -C "$WT" rev-parse HEAD)
printf 'stabrank-research %s\nstabrank(private-dicke) %s\n' "$RH" "$WH" > "$WT/GIT_COMMIT"
# the worktree (code), with deletion, but never touching the pipeline directory below
rsync -az --delete -e ssh \
  --exclude .venv --exclude 'build/' --exclude .git --exclude __pycache__ --exclude .pytest_cache \
  --exclude lean_proofs --exclude 'research/private_dicke' --exclude .claude --exclude 'autoresearch/state' \
  --exclude 'research/constructions' --exclude 'research/h6_rank5' --exclude 'research/merges' \
  --exclude 'research/qutrit_m4_rank5' --exclude 'research/t3_rank7' --exclude 'docs/_site' --exclude '*.ipynb' \
  "$WT/" "$NERSC:$DEST/"
# the pipeline directory, without deletion: files generated on Perlmutter (census unit files, lists parts,
# partitions, records) stay; results/ is pulled back separately (nersc/pull.sh)
rsync -az -e ssh --exclude __pycache__ --exclude lean --exclude paper --exclude 'data/dict_qubit_5.npz' \
  --exclude 'results/' --exclude 'data/census5_D72_5_*' --exclude 'data/lists5_parts' --exclude 'data/lists5_D72.json' \
  "$PIPE/" "$NERSC:$DEST/research/private_dicke/"
echo "SYNC_DONE $(date -u +%FT%TZ) research $RH worktree $WH"
if [ "${1:-}" = "--build" ]; then
  ssh "$NERSC" "bash -lc 'bash $DEST/research/private_dicke/nersc/build.sh'"
fi
