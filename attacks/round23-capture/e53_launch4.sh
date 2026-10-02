#!/bin/bash
nohup bash ~/e53/e53_jobs4.sh < /dev/null > ~/e53/launch4.log 2>&1 &
disown
echo ok
