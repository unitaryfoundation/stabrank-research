---
id: S41806
aliases: [S41806]
kind: proposition
title: Tripartite stabilizer cap and transport to the partial-swap rectangle
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S41567, S41801, S41802, S41805]
related: [S41568, S41569, S41803]
proofs: [attacks/round65-exponent/exponent-proof.md#s41806-the-stabilizer-price-cap-and-two-copy-transport, attacks/round65-exponent/exponent-proof.md#s41807-a-bound-in-terms-of-the-code-rate]
referees: [attacks/auto-S41807-referee-partial-swap-chain/05-referee-S41806.md]
tags: [T-state, lower-bound, asymptotic-spectrum, round65]
statement_sha: 9ba5c21a8f91e2a7
---

## Statement

Let $P$ be the compatible raw Euclidean price of [[S41801]], with $P(X)=W\log_2 F(X)$ at a planar set of sites of semiperimeter $W$. For $0<w<1$ put $z=\sqrt{1-w^2}$ and place the registers $A,B,C$ at $(w,z),(-w,z),(0,0)$. This triangle has $W_3=1+w$. For every stabilizer state $s$ of widths $(k,k,\ell)$,

$$
P(s)\le 2wk+(1-w)\ell .
$$

Take $0<u<1$, $v=\sqrt{1-u^2}$ and $W_4=2(u+v)$. Suppose the grouped swap space $H$ of [[S41804]] has dimension $r$, and its rectangle error $E=\sum_{0\ne h\in H}2^{-\lambda d(h)}$ from [[S41802]] is less than one. Here $d(h)$ counts elementary pairs swapped and $\lambda=2(1-v)/(u+v)$. For $\ell=2k-r+1$ and any $0<\eta<1$, put $D_\eta=\sqrt{1-2\eta(uw+vz)+\eta^2}$. Then

$$
\log_2\chi(T^{\otimes m(2K+L)})\ \ge\
\frac{2k(1-D_\eta)/\eta+
 W_4\log_2(1-E)/(2\eta)-2wk-(1-w)\ell}{1+w}
-\log_2(2k+1).
$$

## Description

Assign weight $w$ to every qubit in $A$ or $B$, and $1-w$ to every qubit in $C$. On each binary EPR pair the weights sum to its edge length. On each GHZ triple they sum to $1+w$, its triangle semiperimeter. Local qubits have zero price. Apply the tripartite stabilizer normal form [[S41567]] to obtain the cap.

Choose the small character sector of [[S41802]] and take its unphased purification $U$ from [[S41805]]. Shrink the witness triangle by $\eta$ about the origin and place a second copy at its antipode. Contract the two label legs at the origin. The remaining legs give the character projector since the normalized Bell vectors are real. Each of its four data legs travels to the corresponding rectangle terminal using $k$ binary wires of length $D_\eta$. Compatibility of raw prices across placements and monotonicity under local contraction give

$$
2\eta P(U)+4kD_\eta\ \ge\ P(\Pi_\sigma)
\ \ge\ 4k+W_4\log_2(1-E).
$$

Choose the prepared $V_h$ given by [[S41805]] for this triangle. In an exact stabilizer decomposition of $V_h$, each nonzero summand has spectral value at most $2^{(2wk+(1-w)\ell)/(1+w)}$. Subadditivity therefore lower-bounds $\log_2\chi(V_h)$ by $\log_2 F(V_h)$ minus the cap divided by $1+w$. Clifford gates, stabilizer ancillas and Pauli postselection take each input stabilizer to a stabilizer or zero, so $\chi(T^{\otimes m(2K+L)})\ge\chi(V_h)$.

## Evidence

`attacks/round65-exponent/exponent-proof.md` gives the triangle cap and the four wire lengths. [[S41568]] is the equal-budget spectral rank comparison.

## History

- 2026-11-27 Recorded the finite-size inequality with the triangle scale, rectangle error and hash loss explicit.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/05-referee-S41806.md`, fresh-context subagent, agent B's pull request 21): Correct; the triangle cap, the transport distance for all four legs, the two-copy contraction and the final rank inequality checked, with [[S41567]] and [[S41801]] used within their hypotheses. Minor: the Statement takes $m$, $K$, $L$ and the character from [[S41804]] and [[S41805]], and the final inequality is derived at the start of the next section of the note, so that section was added to `proofs`. Status set to refereed.
