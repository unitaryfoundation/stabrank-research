#!/bin/bash
nohup bash ~/e53/e53_jobs.sh < /dev/null > ~/e53/launch.log 2>&1 &
disown
echo ok
