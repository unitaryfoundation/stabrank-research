#!/bin/sh
# Run every stage of exact_certify.py in order; stop at the first failure.
cd "$(dirname "$0")/../.." || exit 1
for st in "$@"; do
  echo "=== stage $st $(date +%T)"
  uv run --extra challenge --extra test python research/private_dicke/exact_certify.py "$st" || { echo "FAILED at $st"; exit 1; }
done
echo "=== done $(date +%T)"
