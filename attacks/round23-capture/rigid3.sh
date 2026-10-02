#!/bin/bash
cd /home/ubuntu/cap
g++ -O3 -std=c++17 rigid3.cpp -o rigid3 && ./rigid3 > rigid3.log 2>&1
tail -30 rigid3.log
