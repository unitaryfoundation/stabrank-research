---
id: S46744
aliases: [S46744]
kind: conjecture
title: Conj CUT - every letter set S in Z_4^b has phi(Theta_S) <= phi(L_T)^b (|S|/4^b)^(d(B,C)) at every spectral point; true for tiling S and at quantum functionals, and with CONF it implies FULL
status: stated
priority: normal
date: 2026-12-07
round: attacks/auto-S43146-configuration-degenerations
uses: [S41561, S44023, S46740]
related: [S46741, S46742, S46743, S43102, S43146]
proofs: []
referees: []
superseded_by:
tags: [T-state, asymptotic-spectrum, tensor, open]
lean:
statement_sha: db9821a092643e5c
---

## Statement

With $\Theta_S$ as in [[S44023]], $L_T$ as in [[S46740]] and spectral points as in [[S41561]]: for every $b\ge1$, every nonempty $S\subseteq\mathbb Z_4^b$ and every spectral point $\phi$ on $\{A,B,C\}$, $\phi(\Theta_S)\le\phi(L_T)^b\,(|S|/4^b)^{d_\phi(B,C)}$.

## Description

**Evidence.**
- True for every $S$ that tiles $\mathbb Z_4^b$, at every spectral point ([[S46741]]).
- True for every $S$ at every quantum functional, by the dimension bound and $F^\theta(L_T)=2^{2-\theta_A}$. This rests on facts about quantum functionals (Christandl, Vrana and Zuiddam, arXiv:1709.07851) cited from memory (proof file, P8).

**What it would give.** Under CUT, [[S46741]](3) and [[S46742]] hold with $\delta(S)=0$ for every letter set, so CONF ([[S43146]]) implies FULL ([[S46743]]).

**First open case.** $S=\{0,1,2\}\subseteq\mathbb Z_4$, the cut of [[S43102]], where any two translates of $S^m$ meet, so Li's inequality does not apply. A version of Li's untwisting lemma for overlapping pieces would settle it.

## Evidence

Partial, as above.

## History

- 2026-12-07 stated by agent B (claim S43146, run 97, PR 199).
