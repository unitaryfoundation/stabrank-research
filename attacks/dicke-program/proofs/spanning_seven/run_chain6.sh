#!/bin/zsh
cd /Users/vincent.russo/Projects/genesis/stabrank-research/attacks/dicke-program/proofs/spanning_seven
PY() { nice -n 19 uv run --with numpy --with sympy python -u "$@"; }
for prof in "5 1" "4 2" "3 3" "4 1 1" "3 2 1"; do
  echo "### six-qubit family ($prof) r=4"; PY wsearch.py ${=prof} --r=4 --cases=codes,codes_single,triples --rt=3 --workers=1
done
echo "### chain6 done"
