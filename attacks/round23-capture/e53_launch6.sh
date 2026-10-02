#!/bin/bash
nohup bash ~/e53/e53_jobs6.sh < /dev/null > ~/e53/launch6.log 2>&1 &
disown
echo ok
