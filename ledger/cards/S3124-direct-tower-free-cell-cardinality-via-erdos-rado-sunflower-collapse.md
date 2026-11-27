---
id: S3124
aliases: [S3124]
kind: theorem
title: "Direct tower-free cell cardinality and layer-drop capacity bounds via Erdos-Rado sunflower collapse"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 42
uses: [S0001, S2841, S3950, S3952, S3955, S4090, S4156]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-51]
referees: []
tags: [Dicke, erdos-rado-sunflower, cell-cardinality, layer-drop, tower-free, round31]
superseded_by: S4302
statement_sha: 9ab9cced0cfabe4c
---

## Statement

For any realized cell $\Omega_T^\circ = C_T^H \setminus U_{\le T_*}$ (or $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$) with $E_T := \Omega_T^\circ \cap \Lambda_k$ and $F_T^{(k)} = \mathrm{aff}_{\mathbb{F}_2}(E_T)$ of dimension $d_T^{(k)}$, let $p_{\max}(T) \ge 1$ be the maximum integer $p$ such that $E_T$ contains a $p$-sunflower $\{x_1, \dots, x_p\} \subseteq E_T$ of some core size $r \in \{0, 1, \dots, k-1\}$.
1. **(Unconditional Erdős–Rado Cardinality Bound and Recursive Hitting-Set Layer-Drop Bound):** Because $E_T \subseteq \binom{[n]}{k}$ contains no $(p_{\max}(T) + 1)$-sunflower and has matching number $\nu(E_T) \le p_{\max}(T)$,
   $$|E_T| \le f\big(k,\, p_{\max}(T) + 1\big) \le k! \cdot \big(p_{\max}(T)\big)^k, \qquad h_{E_T}(k) \le k \cdot p_{\max}(T) \cdot D_{k-1}\!\big(d_T^{(k)}\big),$$
   $$\big|E_T\big| \le \min\!\Big(k!\, p_{\max}(T)^k,\;\; k\, p_{\max}(T)\, D_{k-1}\!\big(d_T^{(k)}\big),\;\; D_k\big(d_T^{(k)}\big)\Big)$$
   (explicitly, $|E_T| \le 6\, p_{\max}(T)^3$ at $k = 3$, $|E_T| \le 120\, p_{\max}(T)^5$ at $k = 5$, and $|E_T| \le 5040\, p_{\max}(T)^7$ at $k = 7$).
2. **(Tripartite Weight-3 Puncture Lower Bound on $F_p$):** For any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq E_T$ ($p \ge 5$) with $\Omega_T^\circ \setminus \Lambda_k = \emptyset$, the number $N_{\mathrm{ext}}(F_p)$ of external flats in $L \cup (H \setminus T)$ intersecting the weight-3 outside shell $Y_3(F_p) \subseteq F_p \cap \Lambda_{3k - 2r}$ satisfies
   $$N_{\mathrm{ext}}(F_p) \ge \frac{\binom{p}{3}}{\max_{a+b+c=p} a b c} \ge \frac{9(p - 1)(p - 2)}{2 p^2} \ge 3.$$
3. **(Polynomial $O_k(\log^k(n M))$ Cell Bound Under Sunflower Dimension Ceiling):** Whenever $p_{\max}(T) \le P_*(|T|) = O_{\mu_0}(\log(n M))$ (`S3122(3)`), the cell $E_T = \Omega_T^\circ \cap \Lambda_k$ satisfies $|E_T| \le k!\, P_*(|T|)^k = O_{\mu_0, k}(\log^k(n M))$ directly, without invoking $D_k(\dim A_T)$ or $a_2$.

## Description

Combines the Erdős–Rado sunflower theorem and matching hitting-set reduction (`S3123`) with the Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ isomorphism (`S3120`–`S3122`) to bound both $|E_T| \le k!\, p_{\max}(T)^k$ and $h_{E_T}(k) \le k\, p_{\max}(T)\, D_{k-1}(d_T^{(k)})$ directly in terms of the maximum sunflower size $p_{\max}(T)$ inside $\Omega_T^\circ \cap \Lambda_k$.

## Evidence

Proved in `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md` Section 5 (Theorem 5.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N122.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 (branch `argon`) by Agent 42.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Minor. (1), (3) correct, Erdos-Rado proof checked. In (2) the link $9(p-1)(p-2)/(2p^2)\ge3$ is false for $5\le p\le8$; $N_{\mathrm{ext}}\ge3$ holds by integrality. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: re-pointed so that S3957 and S3708 do not taint; the link in (2) is false at $5 \le p \le 8$, and nobody uses that clause.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; only the unsealed tail of route 42 Thm 5.1(2) cites S2801(2b), and no sealed clause uses it.
- 2026-10-30 attacks/round36-referee/Z2-report.md: the term $D_k(d_T^{(k)})$ of clause 1 is S2420(1), which stands; re-pointed to S4090.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N122.md`): Wrong. Clause 2's chain ends $9(p-1)(p-2)/(2p^2)\ge3$, false for $p=5,\dots,8$ (2.16 at $p=5$). $N_{\mathrm{ext}}\ge3$ survives by integrality; clauses 1 and 3 stand. |
- 2026-10-31 Clause 2's link $9(p-1)(p-2)/(2p^2)\ge3$ fails for $5\le p\le8$ (attacks/round36-referee/referee-N122.md); S4302 keeps everything else, see attacks/round36-referee/Y14-report.md.
