#!/bin/bash
nohup bash ~/e53/e53_jobs2.sh < /dev/null > ~/e53/launch2.log 2>&1 &
disown
echo ok
