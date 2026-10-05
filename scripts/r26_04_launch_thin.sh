#!/bin/bash
# launcher for route 04 thin-family searches on the box (avoids pkill/pgrep self-matching)
cd ~/stabrank-research
nohup python3 scripts/r26_04_thin.py 5 5 300000 203 mu4 5 > logs/r26_04_thin_5_5_mu4.log 2>&1 &
nohup python3 scripts/r26_04_thin.py 5 6 300000 204 mu4 5 > logs/r26_04_thin_5_6_mu4.log 2>&1 &
