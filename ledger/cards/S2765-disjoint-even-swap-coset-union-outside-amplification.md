---
id: S2765
aliases: [S2765]
kind: proposition
title: "Disjoint even-swap coset union and quadratic outside-layer amplification into Lambda_{k+2}"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2560, S4113]
assumes: []
concludes: []
related: [S2760, S2761, S2762, S2764]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N09.md]
tags: [Dicke, even-swap-coset, outside-layer-protrusion, coset-partition, quadratic-amplification]
statement_sha: c7f0581d599ebabd
---

## Statement

Let $A_T \subseteq \mathbb{F}_2^n$ be an affine flat (or intersection flat) and let $C = C_v(A_T)$ be a column class of $A_T$ of size $s = |C| \ge k + 2$. Define the $\mathrm{Even}(C)$-saturation of $A_T \cap \Lambda_k$:
$$\mathcal{S}_C(A_T \cap \Lambda_k) := (A_T \cap \Lambda_k) + \mathrm{Even}(C) \subseteq A_T.$$
Then $\mathcal{S}_C(A_T \cap \Lambda_k) = \bigsqcup_{\alpha \in \mathcal{I}} E_\alpha$ is a disjoint union of $(s-1)$-dimensional even-swap cosets $E_\alpha = x_\alpha + \mathrm{Even}(C) \subseteq A_T$ satisfying $\mathcal{S}_C(A_T \cap \Lambda_k) \cap \Lambda_k = A_T \cap \Lambda_k$, and for every $1 \le m \le \lfloor (s - k)/2 \rfloor$:
$$\big|\mathcal{S}_C(A_T \cap \Lambda_k) \cap \Lambda_{k + 2m}\big| \ge \frac{\binom{s - k}{2m}}{\binom{k + 2m}{2m}} \, |A_T \cap \Lambda_k|.$$
In particular, at $m = 1$ ($\Lambda_{k+2}$) and summed over all outside layers (for $s \ge 2k$):
$$\big|\mathcal{S}_C(A_T \cap \Lambda_k) \cap \Lambda_{k+2}\big| \ge \frac{(s - k)(s - k - 1)}{(k + 2)(k + 1)} \, |A_T \cap \Lambda_k|, \qquad \big|\mathcal{S}_C(A_T \cap \Lambda_k) \setminus \Lambda_k\big| \ge \left(\frac{2^{s-1}}{\binom{s}{k}} - 1\right) |A_T \cap \Lambda_k|.$$

## Description

Partitions the $\mathrm{Even}(C)$-saturation of $A_T \cap \Lambda_k$ into pairwise disjoint $(s-1)$-dimensional even-swap cosets $E_\alpha = x_\alpha + \mathrm{Even}(C) \subseteq A_T$ and sums the single-coset protrusion bound `S2568(2)` across all active cosets to show that every in-layer point in $A_T \cap \Lambda_k$ generates $\Omega_k(s^2)$ amortized outside-layer points in $A_T \cap \Lambda_{k+2}$ and $\Omega_k(2^s / s^k)$ total outside-layer points in $A_T \setminus \Lambda_k$.

## Evidence

Proved in `attacks/round31-argon/24-swap-pair-subcube-protrusion.md` (Section 5, Proposition 5.2).

## History

- 2026-10-22 created and proved in round 31 by Agent 24.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N09.md`): Correct. Coset partition, ratio monotonicity at $r=k$, the $m=1$ case and the $s\ge2k$ tail all check by hand. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: the proof uses the coset counts of S2568(2), which stand on a general flat as S4113(2).
- 2026-10-30 N09 uses correction: S0001, S1640, S2140 are never invoked; attacks/round36-referee/Z6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
