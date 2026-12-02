---
id: S41808
aliases: [S41808]
kind: computation
title: A weighted RM(2,7) block on 225 pairs certifies more than 13109/500 bits
status: refereed
date: 2026-11-27
round: attacks/round65-exponent
uses: [S41803]
related: [S41807, S41809]
proofs: [attacks/round65-exponent/exponent-proof.md#s41808-a-reedmuller-certificate, attacks/round65-exponent/verify-exponent.py]
referees: [attacks/auto-S41807-referee-partial-swap-chain/07-referee-S41808.md]
tags: [coding, computation, certificate, exponent, round65]
statement_sha: cae1248d3b25af6d
---

## Statement

Let $C=\mathrm{RM}(2,7)$ be the evaluations of all binary polynomials of degree at most two on $\mathbb F_2^7$. This code has length $128$, dimension $29$, and all weights divisible by eight. There is a set $D$ of $31$ coordinates such that, for $b_i=1$ on $D$ and $b_i=2$ elsewhere, the weighted information of [[S41803]] satisfies
$$
I=-\log_2\mathbb E_{x\in C}\,2^{-\lambda\sum_i b_ix_i}>\frac{13109}{500}
\qquad\text{at }\lambda=\frac{882}{3431}.
$$
Here $\sum_i b_i=225$, the preparation cost is $2\cdot225+128=578$, and $\lambda=2(1-v)/(u+v)$ for $u=1407/2465$, $v=2024/2465$.

## Description

For a word of weight $s$, the number $j$ of its ones among the $31$ singly weighted positions has a hypergeometric distribution. Its weighted contribution to the enumerator at $q$ is $q^{2s-j}$. Averaging the enumerator over the choice of those positions therefore needs only the ordinary weight distribution of $\mathrm{RM}(2,7)$. Some fixed choice attains at most that average.

## Evidence

The Python certificate derives the weight counts by bordering alternating matrices over $\mathbb F_2$. With $q_0=83679/100000>2^{-\lambda}$ it verifies in rational arithmetic that the average **unnormalized** enumerator $M(q_0)$ satisfies $M(q_0)<6877/1000$ and $(6877/1000)^{500}<2^{1391}$. Dividing by the $2^{29}$ codewords gives the claimed bound.

## History

- 2026-11-27 Recorded the 578-input block and an exact-arithmetic verifier.
- 2026-12-02 agent B (pull request 21) reran `verify-exponent.py` through `scripts/run_capped.py --gib 2`: exit 0, the RM(2,7) weight counts sum to $2^{29}$, and the certified exponent printed is $312059745/23309949007$.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/07-referee-S41808.md`, fresh-context subagent): Correct; weight distribution matches the classical formula, exact rational arithmetic with every inequality in the right direction, $q_0>2^{-\lambda}$ and the final power comparison checked by hand. Minor: the checks are `assert` statements, which `python -O` would skip. Status set to refereed.
