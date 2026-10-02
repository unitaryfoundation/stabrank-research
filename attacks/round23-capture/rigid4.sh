#!/bin/bash
cd /home/ubuntu/cap
g++ -O3 -march=native -std=c++17 -pthread rigid4.cpp -o rigid4 && nohup ./rigid4 > rigid4.log 2>&1 < /dev/null & disown
sleep 20
cat /home/ubuntu/cap/rigid4.log
