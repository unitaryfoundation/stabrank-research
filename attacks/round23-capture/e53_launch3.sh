#!/bin/bash
nohup bash ~/e53/e53_jobs3.sh < /dev/null > ~/e53/launch3.log 2>&1 &
disown
echo ok
