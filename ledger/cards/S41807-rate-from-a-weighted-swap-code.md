---
id: S41807
aliases: [S41807]
kind: theorem
title: Exact T-rank exponent from the weighted enumerator of a divisible code
status: refereed
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0300, S41803, S41804, S41805, S41806]
related: [S41808, S41809, S41810]
proofs: [attacks/round65-exponent/exponent-proof.md#s41807-a-bound-in-terms-of-the-code-rate]
referees: [attacks/auto-S41807-referee-partial-swap-chain/06-referee-S41807.md]
tags: [T-state, lower-bound, exponent, spectral-point, coding, round65]
statement_sha: abe8de35448e5c5b
---

## Statement

Let $C\subseteq\mathbb F_2^L$ be a binary linear code with all weights divisible by eight, and let $b_1,\ldots,b_L$ be positive integers. Set $K=\sum_i b_i$, $T_0=2K+L$, and $\tau=T_0/K$. For $0<u<1$, put $v=\sqrt{1-u^2}$, $\lambda=2(1-v)/(u+v)$, and
$$
I=-\log_2\mathbb E_{x\in C}\,2^{-\lambda\sum_i b_ix_i},
$$
with the expectation uniform on $C$. If $0<I'<I$, $R=I'/K$, and $0<v/(1+u-R)<1$, then the exact stabilizer-rank exponent of [[S0300]] satisfies
$$
c_T\ \ge\ \frac{(1-u)R}{\tau(1+u-R)}.
$$

## Description

This is the part of the proof that can be reused with another code. The weighted enumerator controls how many independent swap signs survive [[S41803]], while $T_0$ counts the magic states spent per block [[S41804]]. Compressing the Bell labels saves qubits at the third party [[S41805]]. The tripartite stabilizer bound in [[S41806]] turns those saved qubits into a rank gap.

For $m$ blocks, take $r=\lfloor m I'\rfloor$. First send $m$ to infinity at fixed triangle scale $\eta>0$, so the nonidentity swaps and the logarithmic hashing cost disappear after division by $m$. Then send $\eta$ to zero. If $w$ is half the base of the unit-side isosceles triangle and $t=\sqrt{1-w^2}/(1+w)$, the resulting lower bound times $\tau$ is $u-1+2vt-(1+u-R)t^2$. Its maximizer $t=v/(1+u-R)$ is admissible by hypothesis. The limit defining $c_T$ exists by [[S0300]].

## Evidence

The proof and the two limits are worked out in the Round 65 proof note.

## History

- 2026-11-27 Extracted the general rate formula from the partial-swap argument.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/06-referee-S41807.md`, fresh-context subagent, agent B's pull request 21): Correct; both limits ($m$, then $\eta$), the change of variable and the closed form $(1-u)R/(\tau(1+u-R))$ checked. Minor: the note uses $K$ for two different quantities. Status set to refereed.
