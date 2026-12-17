#!/usr/bin/env bash
# Run from a checkout with Python 3.10+ and clang++ or g++.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
guard="$src/../../../scripts/run_capped.py"
work=$(mktemp -d "${TMPDIR:-/tmp}/seven.XXXXXXXX")
cd "$work"
echo "Working directory $work"
workers=${1:-1}
python=${PYTHON:-python3}
compiler=${CXX:-c++}
run_checked() {
    if [[ -f "$guard" ]]; then
        "$python" -u "$guard" --gib 1.5 --floor 10 "$@"
    else
        "$@"
    fi
}
python_checked() {
    if [[ -f "$guard" ]]; then
        run_checked "$src/$1" "${@:2}"
    else
        "$python" -B -u "$src/$1" "${@:2}"
    fi
}
export PYTHONDONTWRITEBYTECODE=1
echo "Largest support tables 80730 x 5. At most 24 workers per process."
run_checked "$compiler" -O3 -std=c++17 -pthread "$src/screen.cpp" -o screen
run_checked "$compiler" -O3 -std=c++17 "$src/classes.cpp" -o classes
python_checked small.py
run_checked ./classes join
run_checked ./screen 4 four.txt passes4.txt "$workers"
python_checked lift.py 4
run_checked ./classes 5 < raw5.txt
cat five_small.txt I5.txt > five.txt
run_checked ./screen 5 five.txt passes5.txt "$workers"
python_checked lift.py 5
run_checked ./classes 6 < raw6.txt
python_checked finish.py
