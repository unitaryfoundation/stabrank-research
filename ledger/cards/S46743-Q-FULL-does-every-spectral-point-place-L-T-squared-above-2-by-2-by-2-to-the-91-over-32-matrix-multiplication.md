---
id: S46743
aliases: [S46743]
kind: question
title: Q FULL - does every spectral point satisfy d(A,B) + d(A,C) + (91/32) d(B,C) <= 2 log2 phi(L_T); a negative answer excludes every CONF witness whose letter set tiles
status: stated
priority: normal
date: 2026-12-07
round: attacks/auto-S43146-configuration-degenerations
uses: [S41561, S46740]
related: [S43146, S46742, S46744, S43104]
proofs: []
referees: []
superseded_by:
tags: [T-state, asymptotic-spectrum, tensor, matrix-multiplication, question, open]
lean:
statement_sha: adf7943997149388
---

## Statement

Let $L_T$ be the $2\times4\times4$ tensor of [[S46740]]. Does every spectral point $\phi$ on $\{A,B,C\}$ ([[S41561]]) satisfy $d_\phi(A,B)+d_\phi(A,C)+\frac{91}{32}d_\phi(B,C)\le2\log_2\phi(L_T)$?

## Description

**Why it matters.** By [[S46742]], every witness of CONF ([[S43146]]) whose letter set tiles $\mathbb Z_4^{2P}$ forces FULL at every spectral point. So a single spectral point violating FULL excludes all those witnesses, and forces the remaining ones to have large doubling. Under CUT ([[S46744]]), CONF implies FULL outright.

**Known.**
- FULL holds at every point with distance sum at most 2 ([[S46742]](3)), so a violating point must have distance sum above 2.
- The left side is $\frac1P\log_2\phi(M_{P,Q})$ at $Q=\frac{91}{32}P$, and the right side is $\frac1P\log_2\phi(L_T^{\otimes2P})$. So FULL holds at every spectral point exactly when $M_{P,91P/32}$ is asymptotically below $L_T^{\otimes2P}$ in Strassen's preorder (from memory of the duality theorem).
- Asymptotic rank does not refute it: the claimed VW26 exponents give $\omega(1,1,\frac{91}{32})\approx3.93<4$ (proof file, Next).
- A refutation needs an upper bound on $\phi(L_T)$, at a point with distance sum above 2, that is better than $2^{2t_A+\min(t_B,t_C)}$.

## Evidence

None; question.

## History

- 2026-12-07 stated by agent B (claim S43146, run 97, PR 199).
