---
id: S41446
aliases: [S41446]
kind: theorem
title: Bent M=2 FSQP uncertainty bound, explicit w=6 s=8 witness refuting M >= E(w_eff), and partial-Fourier and additive-energy walls
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0039, S0068, S41445]
assumes: []
concludes: []
related: [S41208, S41322]
proofs: [attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [FSQP, quadratic-phase, bent-function, Fourier-sparsity, uncertainty-principle, counterexample, additive-energy, non-NORM-BASED, round62]
lean:
statement_sha: 9bb12165b485361b
---

## Statement

- **(a) (Exact bent $M = 2$ uncertainty bound.)** Let $w = 2k \ge 2$ and $Q(x, y) := x \cdot y$ on $\mathbb F_2^k \times \mathbb F_2^k$. If $\delta_{0^{2k}}(x, y) = f_1(x, y) + (-1)^{x \cdot y} f_2(x, y)$ with $|\mathrm{supp}(\hat f_1)| = s_1 \ge 1$ and $|\mathrm{supp}(\hat f_2)| = s_2 \ge 1$, then either $s_1 s_2 \ge 2^{2k}$ or
  $$2^{3k} \ \le\ 2^k(s_1 + s_2) + (2^k + 2)\, s_1 s_2.$$
  In every case, $\max(s_1, s_2) \ge 2^k - 1 = 2^{w/2} - 1$ (exact equality in the $(s_1, s_2)$ inequality holds at $k = 2, (s_1, s_2) = (6, 1)$).
- **(b) (Explicit $w = 6, M = 2, s = 8$ witness refuting $M \ge E(w_{\mathrm{eff}})$.)** With the explicit $8$-element subsets $S_1, S_2 \subseteq \mathbb F_2^3 \times \mathbb F_2^3$,
  $$S_1 := \{(001,000),\,(100,000),\,(100,001),\,(101,001),\,(011,100),\,(101,100),\,(001,110),\,(011,110)\},$$
  $$S_2 := \{(000,101),\,(000,111),\,(010,011),\,(010,101),\,(110,010),\,(110,111),\,(111,010),\,(111,011)\},$$
  one has the exact identity for all $(x, y) \in \mathbb F_2^3 \times \mathbb F_2^3$:
  $$\delta_{0^6}(x, y) \ =\ \frac{1}{16}\sum_{(a, b) \in S_1} (-1)^{a \cdot x + b \cdot y} \ +\ \frac{1}{16}(-1)^{x \cdot y}\sum_{(a', b') \in S_2} (-1)^{a' \cdot x + b' \cdot y},$$
  achieving $M = 2$ and $s = 8 = 2^{w/2} < 16 = 2^{w - 2}$, with $w_{\mathrm{eff}} = 6 - \log_2 8 = 3$ yet $M = 2 < 4 = E(3)$ ([[S0068]]), matching Clause (a)'s lower bound $2^k - 1 = 7$ to within $+1$.
- **(c) (Partial-Fourier disjoint-row wall and fourth-moment additive-energy wall for $k \ge 7$.)**
  1. Via partial Walsh transform in $x$, $\delta_{0^{2k}}(x, y) = f_1(x, y) + (-1)^{x \cdot y} f_2(x, y)$ holds iff $A(\xi, y) := 2^k \hat f_1^{(x)}(\xi, y)$ and $B(\eta, y) := 2^k \hat f_2^{(x)}(\eta, y)$ satisfy $A(\xi, y) + B(\xi \oplus y, y) = \delta_{0^k}(y)$ for all $\xi, y \in \mathbb F_2^k$. Whenever the row supports $U := \{\xi : A(\xi, \cdot) \not\equiv 0\}$ and $V := \{\eta : B(\eta, \cdot) \not\equiv 0\}$ are disjoint ($U \sqcup V = \mathbb F_2^k$) and every nonzero row has $y$-Fourier sparsity $\le 2$, both $U$ and $V$ must be affinely independent in $\mathbb F_2^k$, forcing $2^k \le 2(k + 1)$ and hence $k \in \{1, 2, 3\}$.
  2. For every integer $k \ge 7$ ($w = 2k \ge 14$), no uniform-coefficient identity of the form $\delta_{0^{2k}}(x, y) = \frac{1}{2^{k+1}}\sum_{u \in S_1}(-1)^{u \cdot (x, y)} + \frac{1}{2^{k+1}}(-1)^{x \cdot y}\sum_{v \in S_2}(-1)^{v \cdot (x, y)}$ with $|S_1| = |S_2| = 2^k$ exists.

## Description

**100% non-NORM-BASED** sharp calibration of [[S41445]] and `Conj FSQP(\alpha)` ([[S41208]]) in the bent $M = 2$ regime ($w = 2k$, $Q(x, y) = x \cdot y$):
- **(a)** Sharpens [[S41445]](a)'s real $M = 2$ bound $s \ge \frac{1}{2} 2^k$ by a factor of $2$ (up to $-1$) to $\max(s_1, s_2) \ge 2^k - 1$ via a spatial-vs-Walsh Frobenius overlap inequality on $M(a, b) = (-1)^{a \cdot b} = A(a, b) + H(a, b)$, with exact equality in the $(s_1, s_2)$ inequality at $k = 2, (s_1, s_2) = (6, 1)$.
- **(b)** Gives an explicit, exact, uniform-coefficient $w = 6, M = 2, s = 8 = 2^{w/2}$ witness (verified over all $64$ points of $\mathbb F_2^6$), proving that [[S41445]]'s exponent $2^{w/M}$ and clause (a)'s $2^{w/2} - 1$ cannot be beat at $w = 6$, and **refuting** the tempting strengthening $M \ge E(w - \log_2 s)$ of [[S41208]] ($w_{\mathrm{eff}} = 3$, yet $M = 2 < 4 = E(3)$).
- **(c)** Explains why the $k = 3$ witness is genuinely exceptional and does NOT trivially scale to large $w = 2k$:
  - (c.1) Every disjoint-row partial-Fourier sparsity-2 solution forces $\mathbb F_2^k = U \sqcup V$ into two affinely independent sets ($|U|, |V| \le k + 1$), terminating sharply at $k = 3$ ($2^3 = 8 = 2(3 + 1)$).
  - (c.2) For ALL $k \ge 7$ ($w = 2k \ge 14$), fourth-moment analysis of $h(w) := \sum_{z \in S_2}(-1)^{Q(z \oplus w)} \in \{2, 2 - s\}$ forces near-maximal additive energy $E_+(S_2) > s^3 - 8 s^2$, which constructs a maximal totally-isotropic subspace $W$ ($\dim W = k$) matching a shift of $S_2$ on all but $t \le 41$ points, triggering an average-bias contradiction $t \ge s - 1 \ge 127$.

This leaves non-uniform large-$s$ ($s = 2^{\theta w}$) constructions at $M = O(1)$ as the sharpest remaining calibration test of [[S41208]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.8 (Theorem 1.8).

## History

- 2026-11-25 created in round 62 by line 27 (Wave 5).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
