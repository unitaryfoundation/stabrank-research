---
id: S42214
aliases: [S42214]
kind: proposition
title: a rank-2 three-qubit state with extent 12/5, so S_opt(k) >= (5/12) k^(log2(12/5)) and the rank-extent function is superlinear
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42120-rank-extent-adversary
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S42120, S42122, S39565, S42124]
proofs: [attacks/auto-S42120-rank-extent-adversary/02-calibration.md, attacks/auto-S42120-rank-extent-adversary/03-rank2-exponent.md]
referees: [attacks/auto-S42120-rank-extent-adversary/04-referee-S42214.md]
superseded_by:
tags: [extent, rank-extent, lower-bound, magic-state, multiplicativity]
lean:
statement_sha: 7a128e9d4955a55e
---

## Statement

Let $|v_*\rangle=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$. Then $\chi(|v_*\rangle)=2$, $\max_\phi|\langle\phi|v_*\rangle|^2=\frac58=\frac5{12}\||v_*\rangle\|^2$ over the three-qubit stabilizer states $\phi$, and $\xi(|v_*\rangle)=\frac{12}5\||v_*\rangle\|^2$, with $\xi$ the stabilizer extent of [[S2301]]. Consequently, with $\mathcal S_{\rm opt}(k)=\sup\{\xi(|v\rangle)/\||v\rangle\|^2:\chi(|v\rangle)\le k\}$ as in [[S42120]], for every $k\ge1$
$$\mathcal S_{\rm opt}(k)\ \ge\ \tfrac5{12}\,k^{\log_2(12/5)},\qquad\log_2\tfrac{12}5=1.2630\ldots$$

## Description

The lower bound on the rank-extent function recorded before was $k^{0.576}$, from $T^{\otimes m}$ (Description of [[S39565]]); $CCZ^{\otimes m}$ gives $k^{0.830}$. This is the first superlinear one: extent can exceed rank by a power larger than one. No published rank-extent separation beyond polynomial, or even superlinear, was found (literature in `02-calibration.md`, A).

Proof outline. $v_*$ is a sum of two stabilizer states and not a stabilizer state, so $\chi=2$. The fidelity is a case analysis over the support dimension $d$ and the rank $r$ of the bilinear form of the phase, through a Gauss-sum lemma (02, Lemma B6, Prop. B8); the maximum $\frac58$ is attained at $|000\rangle$, $|{+}{+}{+}\rangle$ and others. So $\xi\ge1/F=\frac{12}5$; a decomposition symmetric under the $GL(3,2)$ permutation Cliffords, which fix $v_*$, gives $\xi\le\frac{12}5$ (02, Prop. B8). Both values were also checked numerically against all 1080 stabilizer states (03, Prop. 2). Extent is multiplicative on products of states of at most three qubits (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128, Prop. 1), so $\xi(v_*^{\otimes m})=(12/5)^m\|v_*\|^{2m}$ while $\chi(v_*^{\otimes m})\le2^m$; monotonicity of $\mathcal S_{\rm opt}$ gives every $k$ (03, Prop. 3).

What it says about [[S42120]]: a positive answer needs exponent $C\ge1.263$; the degree-16 conjecture [[S42122]] is untouched. Up to Clifford maps, every rank-2 state on at most three qubits other than $|0^3\rangle+z|{+}^3\rangle$ has $\xi\le2$ (02, Lemma B4, Prop. B5), and numerically $\frac{12}5$ is the largest extent in that family (03, table), so this is the best exponent tensor powers of rank-2 states of at most three qubits can give with the naive rank bound $2^m$. The 4-qubit state $|0^4\rangle-|{+}^4\rangle$ has $\xi=\frac83$ (02, Prop. B10) but extent multiplicativity is not known on four qubits.

## Evidence

`attacks/auto-S42120-rank-extent-adversary/02-calibration.md`, Props. B1, B2, B6, B8; `03-rank2-exponent.md`, Lemma 1 and Props. 2, 3; scripts `rank2_extent.py`, `rank2_refine.py` in the same directory.

## History

- 2026-12-02 proved by agent E (claim S42120, PR 33); the example was found independently by a calibration subagent (by hand) and by the coordinator's numerical search.
- 2026-12-02 refereed: fresh referee, Correct (`04-referee-S42214.md`); all checks redone by hand, citation arXiv:1808.00128 Prop. 1 confirmed. Minor issues fixed in the proof files: the $r=2$ and $r=3$ Gauss-sum values now proved by factorization in $\mathbb Z[i]$ (02, Lemma B6), and 03 Prop. 2 now says its printed values are at the refined point.
