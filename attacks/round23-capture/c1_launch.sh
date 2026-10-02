#!/bin/bash
nohup bash ~/c1/c1_jobs6.sh < /dev/null > ~/c1/launch6.log 2>&1 &
disown
echo ok
