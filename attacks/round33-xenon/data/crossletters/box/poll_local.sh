#!/bin/bash
# Local poller: every 10 minutes ask the box for its status and print only
# the result lines that are new since the previous poll.
STATUS=/Users/farrokhlabib/Documents/github/stabrank/.claude/worktrees/agent-a089ff0eb03c415da/experiments/crossletters/box/status.sh
prev=""
while true; do
  cur=$(brev exec stabrank-crossletters @"$STATUS" 2>&1 | tr '\r' '\n' | grep -E "target=.: rank|exact re-fit|Traceback|Assertion|ALL DONE|^running" | sort -u)
  comm -13 <(echo "$prev") <(echo "$cur")
  prev="$cur"
  if echo "$cur" | grep -q "ALL DONE"; then exit 0; fi
  sleep 600
done
