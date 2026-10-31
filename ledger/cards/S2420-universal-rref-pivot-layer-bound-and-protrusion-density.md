---
id: S2420
aliases: [S2420]
kind: lemma
title: Universal RREF pivot coordinate bound on Dicke layer sections and outside-layer cell density
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0065, S2140]
assumes: []
concludes: []
related: [S0708, S2141, S2143, S2240, S4090]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#lem-11, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4090
tags: [dicke, layer-section, rref-pivot, protrusion, outside-layer, venn-cell]
statement_sha: e1a8ab0a1e9feb26
---

## Statement

Let $n \ge 1$, $0 \le k \le n$, and $D_k(d) := \sum_{j=0}^k \binom{d}{j}$.
1. **(Universal RREF Pivot Bound):** For every non-empty affine flat $A = x_0 + U \subseteq \mathbb{F}_2^n$ of dimension $d = \dim_{\mathbb{F}_2} U$, reduced row echelon form yields a subset $I \subseteq [n]$ of $|I| = d$ pivot coordinates such that the coordinate projection $\pi_I|_A : A \to \mathbb{F}_2^I$ is a bijection. Since $|\pi_I(x)| = \sum_{i \in I} x_i \le \sum_{i=1}^n x_i = |x| = k$ for every $x \in A \cap \Lambda_k$, the layer section $A \cap \Lambda_k$ injects into the radius-$k$ Hamming ball of $\mathbb{F}_2^I$, so unconditionally (with zero fanout hypotheses):
   $$|A \cap \Lambda_k| \le \sum_{j=0}^k \binom{d}{j} = D_k(d), \qquad |A \setminus \Lambda_k| \ge 2^d - D_k(d).$$
2. **(Outside-Layer Protrusion Density on Punctured Cells):** Let $\sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, fix $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H' \subseteq [M] \setminus L$. For any flat-closed active subset $T \subseteq H'$ ($T = \{l \in H' : A_l \supseteq A_T\}$) of dimension $d = \dim A_T$ such that $\dim(A_T \cap A_l) \le d_{\mathrm{cut}}$ for all $l \in H' \setminus T$, the outside-layer punctured cell $\Omega_T^{\mathrm{out}} := C_T^{H'} \setminus (\Lambda_k \cup U_{\le T_*}) = A_T \setminus (\Lambda_k \cup U_{\le T_*} \cup \bigcup_{l \in H' \setminus T} (A_T \cap A_l))$ satisfies
   $$|\Omega_T^{\mathrm{out}}| \ge 2^d - D_k(d) - |L| \cdot 2^{\min(d-1, T_*)} - |H' \setminus T| \cdot 2^{d_{\mathrm{cut}}}.$$
   In particular, for any integer $C \ge 1$, if $d \ge \max(T_*, d_{\mathrm{cut}}) + \lceil \log_2 M \rceil + C + 1$ and $2^d \ge 2^{C+1} D_k(d)$, then $|\Omega_T^{\mathrm{out}}| > (1 - 2^{-C}) 2^d$ (and $|\Omega_T^{\mathrm{out}}| > \frac{7}{8} 2^d$ at $C = 3$).

## Description

Provides an elementary, coordinate-projection proof of the section bound $|A \cap \Lambda_k| \le D_k(\dim A)$ via Gaussian elimination (RREF pivot coordinates) that requires neither polynomial degree arguments nor coordinate-fanout hypotheses, and combines it with subflat union bounds to lower-bound the density of the outside-layer punctured cell $\Omega_T^{\mathrm{out}} \subseteq A_T$ whenever all deeper subflats $A_{T \cup \{l\}}$ ($l \in H' \setminus T$) have dimension at most $d_{\mathrm{cut}}$.

## Evidence

Proved in `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md` (Section 1, Lemma 1.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N02.md`, under this card.

## History

- 2026-10-22 created in round 31 by Agent 07.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N02.md`): Wrong. First display of clause 2 fails for $d\le T_*$: a piece of $L$ containing $A_T$ costs $2^d$, not $2^{d-1}$. Explicit decomposition in Notes. Clause 1 and the "in particular" are proved. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: first display of clause 2 fails at $d\le T_*$ (example in attacks/round36-referee/referee-N02.md); clause 1 and the in-particular stand in S4090.
