---
id: S2947
aliases: [S2947]
slug: leader-triple-and-pair-absorption-of-low-4cells-kraft-exclusion
kind: theorem
title: Hierarchical leader-pair and triple absorption of low-dimension 4-cells and high-triple Kraft exclusion
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0052, S0065, S2140, S2343, S2345, S2803, S2940, S2941, S2943]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2108, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [low-pair-absorption, low-triple-absorption, kraft-exclusion, deep-4-cell, ov4, round31, wave3]
superseded_by: S3844
statement_sha: dd1a1db181530170
---

## Statement

In the setting of `S2941` with cutoff $T_*^{(4)}$, fix any codimension threshold $c_* \ge 1$ and define the triple-flat and pair-flat dimension cutoffs
$$d_3^* := T_*^{(4)} + c_* + 1, \qquad d_2^* := d_3^* + c_* = T_*^{(4)} + 2c_* + 1.$$
Then:

1. (**Simultaneous absorption of all 3-cells and 4-cells on low-dimension pairs $\dim A_{12} \le d_2^*$: collapsing $\binom{M}{4} + \binom{M}{3} \to \binom{M}{2}$**) For any pair $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ with $\dim A_{12} \le d_2^*$, every $m$-cell $T_m \supseteq \{l_1, l_2\}$ ($m \ge 3$, in particular every 3-cell and 4-cell containing $\{l_1, l_2\}$) satisfies $\Omega_{T_m}^\circ \subseteq A_{T_m} \subseteq A_{12}$. Thus the single pair flat $A_{12}$ simultaneously covers
   $$\bigcup_{m \ge 3} \ \bigcup_{\substack{T_m \in \binom{H_{\mathrm{deep}}}{m} \\ T_m \supseteq \{l_1, l_2\}}} \Omega_{T_m}^\circ \;\subseteq\; A_{12}$$
   at total degree-$k$ closure capacity $h_{A_{12}}(k) = D_k(\dim A_{12}) \le D_k(d_2^*)$.

2. (**Simultaneous absorption of all 4-cells on low-dimension triples $\dim A_{123} \le d_3^*$: collapsing $\binom{M}{4} \to \binom{M}{3}$**) For any triple $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ with $\dim A_{123} \le d_3^*$, every fourth piece $l_4 \in H_{\mathrm{deep}} \setminus T_3$ satisfies $\Omega_{T_3 \cup \{l_4\}}^\circ \subseteq A_{T_3 \cup \{l_4\}} \subseteq A_{123}$. Thus the single triple flat $A_{123}$ simultaneously covers $\Omega_{T_3}^\circ \cup \bigcup_{l_4 \in H_{\mathrm{deep}}\setminus T_3} \Omega_{T_3 \cup \{l_4\}}^\circ$ at total closure capacity $h_{A_{123}}(k) = D_k(\dim A_{123}) \le D_k(d_3^*)$.

3. (**Automatic Kraft subcriticality of low-dimension 4-cells inside high-dimension triples $\dim A_{123} > d_3^*$**) Let $T_3 = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ have $\dim A_{123} > d_3^* = T_*^{(4)} + c_* + 1$. For every $l_4 \in H_{\mathrm{deep}} \setminus T_3$ and $a \in W_{T_3 \cup \{l_4\}}^{\mathrm{act}}$:
   - If $\dim F_*(T_3 \cup \{l_4\}, a) > T_*^{(4)}$, then $\Omega_{T_3 \cup \{l_4\}, a}^\circ$ is pruned at zero cost by `S2941`;
   - If $\dim F_*(T_3 \cup \{l_4\}, a) \le T_*^{(4)}$, then inside $A_{123}$, the parity hull $F_*(T_3 \cup \{l_4\}, a) \subseteq A_{123}$ has codimension $\ge c_* + 2$. Since $|W_{T_3 \cup \{l_4\}}^{\mathrm{act}}| \le 4$ by `S2943`(2), the total Kraft weight inside $A_{123}$ of all low-dimension 4-cell parity hulls extending $T_3$ satisfies
     $$\sum_{l_4 \in H_{\mathrm{deep}}\setminus T_3} \ \sum_{\substack{a \in W_{T_3 \cup \{l_4\}}^{\mathrm{act}} \\ \dim F_*(T_3 \cup \{l_4\}, a) \le T_*^{(4)}}} \frac{\big|F_*(T_3 \cup \{l_4\}, a)\big|}{|A_{123}|} \;\le\; 4 M_{\mathrm{deep}} \cdot 2^{-(c_* + 2)} \;\le\; 2^{-4} = \frac{1}{16} \qquad \big(\text{for } c_* \ge \lceil\log_2 M_{\mathrm{deep}}\rceil + 4\big).$$

## Description

Extends the leader-pair absorption and Kraft exclusion theorem `S2803` from 3-cells to 4-cells. Low-dimension pair flats ($\dim A_{12} \le d_2^*$) absorb all 3-cells and 4-cells containing $\{l_1, l_2\}$ into a single flat of capacity $\le D_k(d_2^*)$; low-dimension triple flats ($\dim A_{123} \le d_3^*$) absorb all 4-cells containing $\{l_1, l_2, l_3\}$ into a single flat of capacity $\le D_k(d_3^*)$; and inside any high-dimension triple flat ($\dim A_{123} > d_3^*$), all low-dimension 4-cells have combined Kraft density $\le 1/16$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 5, Theorem 5.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R08.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Wrong. (3) uses S2943(2) without its hypothesis $e_1\ge e_{\mathrm{sh}}+3$. Counterexample at $e_1=e_{\mathrm{sh}}+1$, $M_{\mathrm{deep}}=8$, $c_*=7$: Kraft sum $5/64>1/16$. (1), (2) hold. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Wrong; containments are S3844, clause 3 is S3845 with bound $8M_{\mathrm{deep}}2^{-(c_*+2)}\le\frac18$ in general.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
