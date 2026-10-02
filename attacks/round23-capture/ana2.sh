#!/bin/bash
cd /home/ubuntu/cap
python3 ana_sp.py 28 3 sp_k3_n28.txt > ana_sp_k3_n28.txt 2>&1
python3 ana_sp.py 24 3 sp_k3_n24.txt > ana_sp_k3_n24.txt 2>&1
python3 ana_sp.py 20 3 sp_k3_n20.txt > ana_sp_k3_n20.txt 2>&1
python3 ana_sp.py 16 3 sp_k3_n16.txt > ana_sp_k3_n16.txt 2>&1
grep -h "^M=" ana_sp_k3_n28.txt ana_sp_k3_n20.txt | cut -c1-200
