#!/bin/sh
R="uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10"
L=attacks/round7/logs
D=attacks/round7/data
$R scripts/r16_gridexpand.py $D/r16_g5-5-4.npz /tmp/r16_exp_554.npz > $L/r16_expand_554.log 2>&1
$R scripts/r16_exact.py 14 /tmp/r16_exp_554.npz                     > $L/r16_exact_m14_86.log 2>&1
$R scripts/r16_gridexpand.py $D/r16_g555.npz /tmp/r16_exp_555.npz   > $L/r16_expand_555.log 2>&1
$R scripts/r16_exact.py 15 /tmp/r16_exp_555.npz                     > $L/r16_exact_m15_147.log 2>&1
$R scripts/r16_verify.py 15 /tmp/r16_exp_555.npz                    > $L/r16_verify_m15.log 2>&1
echo ALLDONE > $L/r16_final3.log
