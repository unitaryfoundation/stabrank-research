#!/bin/bash
nohup bash ~/e53/e53_jobs5.sh < /dev/null > ~/e53/launch5.log 2>&1 &
disown
echo ok
