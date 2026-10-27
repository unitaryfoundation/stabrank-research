#!/bin/bash
# Tar the JSON/log results (not the npz letter sets) and witnesses into
# ~/results.tgz for copying back to the laptop.
cd ~/stabrank/experiments/crossletters || exit 1
tar czf ~/results.tgz --exclude='*.npz' results witnesses 2>/dev/null || tar czf ~/results.tgz --exclude='*.npz' results
ls -la ~/results.tgz
exit 0
