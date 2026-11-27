---
id: S4160
aliases: [S4160]
kind: theorem
title: Telescoping coset split on a subflat - partition, outer annihilation, inner full-support merging
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S2360]
assumes: []
concludes: []
related: [S2881, S0543, S2242, S2342, S2525]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-2, attacks/round36-referee/referee-N14.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [round36, Dicke, telescoping-coset, intersection-hub, full-support-collapse]
lean:
statement_sha: fab4fd36fef32625
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$, let $F \subseteq \mathbb{F}_2^n$ be an affine flat, and let $A_* \subsetneq F$ be a proper affine subflat of relative codimension $m := \dim F - \dim A_* \ge 1$ defined inside $F$ by $m$ independent affine-linear equations $u_1 \cdot x = b_1, \dots, u_m \cdot x = b_m$. Let $F_j := \{x \in F : u_1 \cdot x = b_1, \dots, u_{j-1} \cdot x = b_{j-1},\, u_j \cdot x = b_j \oplus 1\}$ ($1 \le j \le m$) be the telescoping outer coset flats ([[S2360]](1)), and set $F_{\mathrm{full}}(A_*) := \{l \in [M] : A_* \subseteq A_l\}$ and $S_{\mathrm{in}}(A_*) := \{l \in [M] : \emptyset \ne A_l \cap F \subsetneq A_*\}$. Then:
1. **(Exact disjoint partition and additive layer split):** $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ is a disjoint affine flat partition with $\dim F_j = \dim F - j$,
   $$|F \cap \Lambda_k| = |A_* \cap \Lambda_k| + \sum_{j=1}^m |F_j \cap \Lambda_k|,$$
   and restricting the decomposition to $A_*$ and to each $F_j$ leaves every coefficient $c_l$ unchanged.
2. **(Outer coset branches):** For every $j \in \{1, \dots, m\}$, every piece $l \in S_{\mathrm{in}}(A_*)$ (and any $l \in F_{\mathrm{full}}(A_*)$ with $A_l \cap F = A_*$) satisfies $A_l \cap F_j = \emptyset$, and for every tuple $T \subseteq F_{\mathrm{full}}(A_*)$ with $\bigcap_{l \in T}(A_l \cap F) \subseteq A_*$,
   $$\bigcap_{l \in T} (A_l \cap F_j) \subseteq A_* \cap F_j = \emptyset.$$
3. **(Inner hub branch):** On $A_*$, every piece $l \in F_{\mathrm{full}}(A_*)$ satisfies $A_l \cap A_* = A_*$ and has full support on $A_*$, so the proper-subflat pieces on $A_*$ are restricted to $\mathcal{P}_{\mathrm{prop}}(A_*) := \{l \in [M] \setminus F_{\mathrm{full}}(A_*) : \emptyset \ne A_l \cap A_* \subsetneq A_*\}$. Any equivalence class $I_\alpha \subseteq F_{\mathrm{full}}(A_*)$ of pieces with constant relative phases $\overline{\tau_u}\tau_v|_{A_*} \equiv \zeta_{uv} \in \mu_4$ merges identically on $A_*$ into the single full-support piece $(\sum_{v \in I_\alpha} c_v \zeta_{u_\alpha v})\tau_{u_\alpha}|_{A_*}$.
4. **(Shallow pair merge with a witness point):** Suppose $c_l \in \mathbb{Q}(i)$ and the $\tau_l$ are $\mu_4$-valued, and let $R = \mathbb{Z}_{(2)}[i]$, $\varpi = 1+i$, $e \ge 0$. If $l_1, l_2 \in F_{\mathrm{full}}(A_*)$ have $\overline{\tau_{l_1}}\tau_{l_2}|_{A_*} \equiv \zeta_{12}$, and some $x \in A_{l_1} \cap A_{l_2}$ has $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = \zeta_{12}$ and $c_l \in \varpi^{-e} R$ for every other piece $l$ with $x \in A_l$, then $c_{l_1} + c_{l_2}\zeta_{12} \in \varpi^{-e} R$.

## Description

Successor of S2881.

What was wrong: the tail of S2881(3) put $c_{l_1} + c_{l_2}\zeta_{12}$ in $\varpi^{-e_{\mathrm{sh}}} R$ for every active deep pair of depth $\ge e_{\mathrm{sh}}+3$, with $\zeta_{12}$ the constant ratio on $A_*$. That fails when $A_*$ misses the active cell. Referee N14 gives $n=4$, $k=2$, $T_*=2$, $e_{\mathrm{sh}}=0$, $A_*=\{x_1=0\}$, where the sum is $2\varpi^{-3}$.

What changed: clauses 1, 2 and the class merge are kept. The citation of the refuted S2363(1) is gone: the zero-loss clause is multiplication by $\mathbf{1}_{A_*}$. The tail is now clause 4, with a witness point. Taking $e = e_{\mathrm{sh}}$ and $x \in A_* \cap C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ gives the form N14 states. A point $x$ of the cell outside $A_*$ gives the case where $\zeta_{12}$ is the S2242 atom phase.

Dropped from `uses`: S2525 (never invoked), S2242 and S2342 (served only the failing tail), S0543 (only names the partition, which S2360(1) states).

Proof of 4. At $x$, $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \ne l_1, l_2,\, x \in A_l} c_l \tau_l(x) \in \varpi^{-e} R$. Also $\tau_{l_2}(x) = \zeta_{12}\tau_{l_1}(x)$, and $\tau_{l_1}(x)$ is a unit of $R$. Clauses 1 to 3 are the proof of route 30 Theorem 2.1.

## Evidence

- `attacks/round31-argon/30-telescoping-coset-hub-elimination.md`, Theorem 2.1 and its proof.
- `attacks/round36-referee/referee-N14.md`, S2881: counterexample and standing clauses.

## History

- 2026-10-30 created in round 36 by agent Z9, successor of S2881.
- 2026-10-30 Created in round 36 by agent Z9, successor of S2881; see attacks/round36-referee/Z9-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. Partition and restriction are elementary; clause 4 is the pointwise equation at the witness $x$ divided by the unit $\tau_{l_1}(x)$, with $e \ge 0$ absorbing $\mathbf{1}_{\Lambda_k}(x)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
