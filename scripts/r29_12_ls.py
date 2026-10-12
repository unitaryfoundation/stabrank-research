"""Referee helper (route 12): list files matching prefixes, no shell globbing.
usage: python scripts/r29_12_ls.py DIR [PREFIX ...]"""
import os, sys
d = sys.argv[1]
pre = sys.argv[2:]
for f in sorted(os.listdir(d)):
    if not pre or any(f.startswith(p) for p in pre):
        print(os.path.join(d, f))
