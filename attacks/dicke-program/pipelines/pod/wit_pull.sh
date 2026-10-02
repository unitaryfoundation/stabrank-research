#!/bin/bash
# Laptop side: copy the search outputs (run records, hits, best bases) and
# the budget log back from the pod into results/witnesses/search/.
set -u
HERE=$(cd "$(dirname "$0")/.." && pwd)
DEST=$HERE/results/witnesses/search
mkdir -p "$DEST/pod_logs"
rsync -az -e "ssh -p 22904 -i $HOME/.ssh/id_ed25519" root@213.173.105.71:/root/wit/out/ "$DEST/" || exit 1
rsync -az -e "ssh -p 22904 -i $HOME/.ssh/id_ed25519" root@213.173.105.71:/root/logs/wit_budget.log root@213.173.105.71:/root/wit/HITS.txt "$DEST/pod_logs/" 2>/dev/null
echo "pulled $(date -u +%FT%TZ): $(cat "$DEST"/runs_*.jsonl 2>/dev/null | wc -l | tr -d ' ') runs, $(ls "$DEST/hits" 2>/dev/null | wc -l | tr -d ' ') hits"
