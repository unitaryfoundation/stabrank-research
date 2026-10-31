---
id: S2683
aliases: [S2683]
kind: theorem
title: Modulo-varpi^3 deep 4-cell classification with simultaneous linear and quadratic parity laws and 2+2 hierarchy splitting
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2342, S2680]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2405, S2684, S2686, S2687]
proofs: [attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4122
tags: [deep-4-cell, varpi3-expansion, dual-parity-law, 2plus2-hierarchy, equi-valuation-4cell, round31, wave2]
statement_sha: f55c47157a1956c7
---

## Statement

In the $\varpi^3$-normalized setting of [[S2680]], let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be ordered so that $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), with $A_T = \bigcap_{j=1}^4 A_{l_j} \ne \emptyset$ and $\tau_{l_j}(x) = i^{\tilde{\lambda}_{l_j}(x)}(-1)^{\tilde{q}_{l_j}(x)}$ ($\tilde{\lambda}_{l_j} : A_T \to \{0, 1\}$ affine linear, $\tilde{q}_{l_j} : A_T \to \mathbb{F}_2$ quadratic). Then:
1. **(Universal Modulo-$\varpi^3$ Expansion of 4-Term Sums in $\mu_4$):** For any four $\tau_j = i^{\tilde{\lambda}_j}(-1)^{\tilde{q}_j} \in \mu_4$ ($j \in [4]$), since $\tau_j \equiv 1 + i\varpi\tilde{\lambda}_j + \varpi^2\tilde{q}_j \pmod{\varpi^3 R}$ and $2i\varpi = \varpi^3 \equiv 0 \pmod{\varpi^3 R}$, we have
   $$\sum_{j=1}^4 \tau_j \equiv i\varpi\Big(\sum_{j=1}^4 \tilde{\lambda}_j \bmod 2\Big) + \varpi^2\Big(\sum_{j=1}^4 \tilde{q}_j \bmod 2\Big) \pmod{\varpi^3 R}.$$
   In particular, $\sum_{j=1}^4 \tau_j \in \varpi^3 R$ **if and only if both** $\sum_{j=1}^4 \tilde{\lambda}_j \equiv 0 \pmod 2$ **and** $\sum_{j=1}^4 \tilde{q}_j \equiv 0 \pmod 2$.
2. **(Type $(4)$ Equi-Valuation 4-Cells $e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}} + 3$ — Dual Linear & Quadratic Parity Laws):** At every point $x \in C_T^{\ge e-2} \setminus U_{\le T_*}$ (and in particular at every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$), the four phases satisfy **both** the affine linear parity hyperplane equation and the quadratic sign-parity equation:
   $$\tilde{\lambda}_{l_1}(x) + \tilde{\lambda}_{l_2}(x) + \tilde{\lambda}_{l_3}(x) + \tilde{\lambda}_{l_4}(x) \equiv 0 \pmod 2 \quad \text{AND} \quad \tilde{q}_{l_1}(x) + \tilde{q}_{l_2}(x) + \tilde{q}_{l_3}(x) + \tilde{q}_{l_4}(x) \equiv 0 \pmod 2.$$
   More generally, at every point $x \in C_T^{H_{\max}} \setminus U_{\le T_*}$ of a top-shell 4-cell ($T \subseteq H_{\max}$, $E_{\max} \ge 3$), the lower-shell multiplicities are locked via
   $$\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv \big|T_{E_{\max}-1}(x)\big| \pmod 2, \qquad \text{and when } T_{E_{\max}-1}(x) = \emptyset: \quad \sum_{j=1}^4 \tilde{q}_{l_j}(x) \equiv \big|T_{E_{\max}-2}(x)\big| \pmod 2.$$
3. **(Type $(2+2)$ 4-Cells $e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$ with Gap $\delta := e_1 - e_3 \ge 1$):** Since $\tau_{l_3}(x) + \tau_{l_4}(x) \in \varpi R$ everywhere on $A_T$, the lower pair contributes $\varpi^\delta(\tau_{l_3}(x) + \tau_{l_4}(x)) \in \varpi^{\delta+1} R$:
   - **(3a) If $\delta = 1$ ($e_3 = e_4 = e_1 - 1 \ge e_{\mathrm{sh}} + 1$):** At every $x \in C_T^{\ge e_1-1} \setminus U_{\le T_*}$, $\tau_{l_1}(x) + \tau_{l_2}(x) \in \varpi^2 R$, confining $x$ to the **even** affine hyperplane $H_{12}^{\mathrm{even}} = \{\ell_{12}(x) = 0\}$ (disjoint from the $\delta = 1$ 3-cell locus $H_{12}^{\mathrm{odd}}$). If $e_3 \ge e_{\mathrm{sh}} + 2$, reducing modulo $\varpi^3 R$ locks $\tilde{q}_{l_2}(x) - \tilde{q}_{l_1}(x) + 1 \equiv \ell_{34}(x) \pmod 2$ on $C_T^{\ge e_1-2} \setminus U_{\le T_*}$.
   - **(3b) If $\delta \ge 2$ ($e_3 = e_4 \le e_1 - 2$ and $e_1 \ge e_{\mathrm{sh}} + 3$):** Since $\delta + 1 \ge 3$, every $x \in C_T^{\ge e_1-2} \setminus U_{\le T_*}$ satisfies $\tau_{l_1}(x) + \tau_{l_2}(x) \equiv 0 \pmod{\varpi^3 R}$, confining the top pair to the **single anti-aligned atom** $Q_{12}(-1) = \{\tau_{l_2}(x) = -\tau_{l_1}(x)\}$. If in addition $c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$ and $e_3 \ge e_{\mathrm{sh}} + 3$, then subtracting $(c_{l_1} - c_{l_2})\tau_{l_1}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ forces $\tau_{l_4}(x) = -\tau_{l_3}(x)$ ($x \in Q_{12}(-1) \cap Q_{34}(-1)$) and $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$.

## Description

Upgrades the deep 4-cell classification [[S2404]] from modulo $\varpi^2$ to modulo $\varpi^3$ under canonical $\varpi^3$-phase normalization. Because $2i\varpi = \varpi^3$, any even-weight sum of $\tilde{\lambda}_j \in \{0, 1\}$ has $i\varpi \sum_{j=1}^4 \tilde{\lambda}_j \in \varpi^3 R$, so the $\varpi^2$-digit of $\sum_{j=1}^4 \tau_{l_j}(x)$ is purely $\sum_{j=1}^4 \tilde{q}_{l_j}(x) \pmod 2$, imposing a second independent parity constraint on equi-valuation 4-cells even when $\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2$ is constant on $A_T$. Also completes the classification of $(2+2)$ 4-cells for all gaps $\delta \ge 1$.

## Evidence

Proved in `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md` Section 4 (Lemma 4.1, Theorem 4.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N07.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 20.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route 20 names only the range S2500-S2507 as background; the proof is a direct reduction mod $\varpi^3$.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Wrong. (3b) last sentence fails on $C_T^{\ge e_1-2}$: a piece of depth $e_3-1$ makes $\tau_3+\tau_4$ of valuation 1. Explicit example in Notes. True on $C_T^{\mathrm{deep}}$. |
- 2026-10-30 Refuted, referee N07 example E3: (3b) last sentence fails off the deep cell. Successor S4122; attacks/round36-referee/Z5-report.md.
