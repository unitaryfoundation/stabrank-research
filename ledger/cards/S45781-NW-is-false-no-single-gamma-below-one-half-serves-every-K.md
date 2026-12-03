---
id: S45781
aliases: [S45781]
kind: theorem
title: NW is false - for every gamma < 1/2 and every K >= 12 with K > 1/(1-2 gamma), RM(3,n)-perp has more than C^W 2^(gamma W n) codewords of some weight W <= K n, for every C and all large n
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-doubling
uses: [S45780]
related: [S45540, S45782, S45783]
proofs: [attacks/auto-S45540-doubling/README.md#01-doubling]
referees: [attacks/auto-S45540-doubling/referees.md#s45781]
superseded_by:
tags: [reed-muller, coding-theory, phase-state, counterexample]
lean:
statement_sha: 270addb500f01631
---

## Statement

Let $N_W(n)$ be the number of $W$-element sets $S\subseteq\mathbb F_2^n$ with $\sum_{x\in S}f(x)=0$ for every $f$ of degree at most $3$. For every $\gamma<1/2$, every integer $K\ge12$ with $K>1/(1-2\gamma)$, and every $C\ge1$, there is $n_0$ such that for every $n\ge n_0$ some even $W\le Kn$ has $N_W(n)>C^W2^{\gamma Wn}$. In particular, the conjecture NW of [[S45540]] is false.

## Description

**Proof** (`README.md#01-doubling`, Corollary 2). Take $W=4\lfloor Kn/4\rfloor$ in [[S45780]]. Then $\log_2N_W(n)\ge\frac12nW-\frac12n^2-W\log_2W$, which is $(\frac12-\frac1{2K}-o(1))Wn$ because $W\ge Kn-4$. This exceeds $W\log_2C+\gamma Wn$ for large $n$.

**What it refutes.** NW chooses one $\gamma<1/2$ and then a constant $C_K$ for each $K$. Here $\gamma$ would have to be at least $\frac12-\frac1{2K}$ for every $K$.

**What it does not refute.** The weaker form NW_K ([[S45782]]), with a separate $\gamma_K<1/2$ for each $K$, which still implies RCF1 ([[S45543]]) by [[S45783]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent D (claim S45540, PR 175, run 33).
- 2026-12-03 refereed by a fresh-context referee (`referees.md`, section 03): Correct. Status refereed.
