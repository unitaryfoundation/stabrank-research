#!/usr/bin/env python3
"""Round 29 route 32: idle timer (waits SECONDS) while the box job runs.  Usage: r29_32_wait.py SECONDS"""
import sys
import time

time.sleep(int(sys.argv[1]))
print("waited", sys.argv[1], "s")
