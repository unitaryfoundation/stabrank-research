---
id: S34763
aliases: [S34763]
kind: proposition
title: cleaning cost - any r-term covering family of D^n_3 has cleaning cost chi(D^n_3) +- r (Hamming large sets cost chi +- (n-2)); in a block-sieve scheme the cleaners active on a block B number >= chi(D^|B|_3) - 2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34132]
assumes: []
concludes: []
related: [S33563, S34671, S34135, S34761, S34762, S0351, S0309]
proofs: [attacks/round52-first-rungs/69-subcubic-third-layer.md]
referees: [attacks/round52-first-rungs/73-referee-69.md]
superseded_by:
tags: [Dicke, third-layer, junk, cleaning, barrier, restricted-class]
lean:
statement_sha: dd3fc472aa3d5f60
---

## Statement

(a) For every vector $\psi$, stabilizer states $u_1,\dots,u_r$ and scalars $c_j$: $|\chi(\psi-\sum_jc_ju_j)-\chi(\psi)|\le r$.

(b) Let $\mathcal B$ be a family of subsets of $[n]$, each of size $\ge3$, with pairwise intersections of size $\le2$. Let $H$ be a 3-graph with $H\supseteq\bigcup_{B\in\mathcal B}\binom B3$, and $\sum_{Q\in H}|\mathbf 1_Q\rangle=\sum_{B\in\mathcal B}\big(\tfrac12\mathbf 1_{O_B}+\tfrac i2S^{\otimes n}\mathbf 1_{O_B}\big)+\sum_{c\in C}c$ with $C$ a finite set of stabilizer states (with coefficients), $O_B$ the odd-weight vectors supported in $B$. For $B\in\mathcal B$ let $R_B=\bigotimes_{i\notin B}\langle0|_i$. Then for every $B\in\mathcal B$, $\#\{c\in C:R_Bc\ne0\}\ge\chi(D^{|B|}_3)-2$.

## Description

(a) is subadditivity both ways. It answers "what does it cost to clean the junk of a Hamming large set" ([[S33563]]): $\chi(D^n_3)\pm(n-2)$, i.e. exactly the original problem. The same holds for the global sieve pair ([[S34132]]), any $O(n)$ five-block flats ([[S34671]]), and every covering family of linear size. Covering the triples cheaply is never the difficulty.

(b) Proof: $R_B$ maps stabilizer states to stabilizer states or $0$. It sends the target to $\mathbf 1_{\binom B3}$ and the sieve pair on $B$ to $\mathbf 1_{\binom B3}+\mathbf 1_{E\cap2^B}$, where $E$ is the set of weights $7,11,15,\dots$. It sends the sieve pair on $B'\ne B$ to $0$: that pair is supported on weights $\equiv3$ mod 4 inside $B'$, and $|B\cap B'|\le2$. So the nonzero $R_Bc$ decompose $-\mathbf 1_{E\cap2^B}$, a copy of $-\mathbf 1_{E_{|B|}}$, and $\chi(\mathbf 1_{E_s})\ge\chi(D^s_3)-\chi(\mathbf 1_{\{|x|\equiv3\,(4)\}})\ge\chi(D^s_3)-2$.

Reading: in a block-sieve scheme the junk is a sum of pieces on subcubes that pairwise meet only in weights $\le2$, and each piece has the full third-layer rank of its block. One big block reproduces the problem inside it. Summing, $\sum_cK(c)\ge\sum_B(\chi(D^{|B|}_3)-2)$ with $K(c)$ the number of blocks on which $c$ is active, so a scheme beats the layer constant of its own blocks only if cleaners are shared by unboundedly many block subcubes. The hexad tile [[S34761]] has $K=3$.

## Evidence

`attacks/round52-first-rungs/69-subcubic-third-layer.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 by line 69.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/73-referee-69.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
