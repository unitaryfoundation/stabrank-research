---
id: S4350
aliases: [S4350]
kind: theorem
title: Low pairs and low triples absorb the residual atoms of the shifted telescoped web
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S2260, S2940, S3621, S3920, S4342]
assumes: []
concludes: []
related: [S3335, S3625, S3641, S3644, S4343, S4351]
proofs: [attacks/round38-prove/P04-note.md#s4350]
referees: [attacks/round38-prove/referee-Q07.md]
superseded_by:
tags: [round38, layer-slicing, hilbert-function, low-triple, jump-cells]
lean:
statement_sha: d104433a1b31ee83
---

## Statement

In the setting of S4342, with $D_k$ as in S0041 and $h$ the Hilbert function of a subset of $\mathbb{F}_2^n$ (S0047), let $t_2, t_3 \ge -1$ be integers. Put
$$\mathcal{P}_{t_2} := \{P \in \tbinom{H_{\mathrm{deep}}}{2} : A_P \ne \emptyset,\ \dim A_P \le t_2\}, \qquad \mathcal{S}_{t_3} := \{S \in \tbinom{H_{\mathrm{deep}}}{3} : A_S \ne \emptyset,\ \dim A_S \le t_3\}.$$
Let $\mathcal{F}(t_2, t_3)$ be the set of $(Q,a) \in \mathcal{R}_3 \cup \mathcal{R}_4$ such that $Q$ contains no member of $\mathcal{P}_{t_2} \cup \mathcal{S}_{t_3}$, let $\mathcal{J}(t_2, t_3) := \bigcup_{(Q,a) \in \mathcal{F}(t_2, t_3)}\Omega_{Q,a}^\circ$, let $J''$ be the number of Hadamard atoms in $\mathcal{F}(t_2, t_3)$ and $J'$ the number of the others. Then:

1. $\binom{n}{k} \le |L|\,D_k(T_*) + |\mathcal{P}_{t_2}|\,D_k(t_2) + |\mathcal{S}_{t_3}|\,D_k(t_3) + h_{\mathcal{J}(t_2,t_3)}(k) + h_{\mathcal{O}}(k)$, where an empty family contributes $0$.
2. $h_{\mathcal{J}(t_2,t_3)}(k) \le J'\,D_k(T^\flat(k, e_{\mathrm{cut}})) + J''\,D_k(T_\#(e_{\mathrm{sh}} + 4))$.
3. If $t_3 \ge T^\flat(k, e_{\mathrm{cut}}) + 2$, then $\mathcal{F}(t_2, t_3)$ contains no 3-atom.

## Description

The hierarchical form of S4343, and route 04 Theorem 5.1(4) in sound form. It is S3641 and S3644 for the shifted web of S4342: the threshold is lower by $k$ dimensions at non-Hadamard atoms, clean atoms leave the remainder, and of $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U$ only the set $\mathcal{O}$ stays. The pair and triple budgets are free: $t_2 = -1$ or $t_3 = -1$ switches one off.

Proof: a residual atom lies in $A_Q$, which lies in $A_Z$ for every $Z \subseteq Q$, so it is absorbed or stays in $\mathcal{J}$. Then $E \subseteq U \cup \bigcup_{\mathcal{P}_{t_2}} A_P \cup \bigcup_{\mathcal{S}_{t_3}} A_S \cup \mathcal{J} \cup \mathcal{O}$. S4342(1) and S3621 give $\binom{n}{k} \le h_E(k)$, and $h$ is subadditive. Clause 2: unselected atoms have $\dim A_{Q,a} \le T_\#(e(Q,a))$, with S4342(2). Clause 3: $\dim A_S \le \dim A_{S,b} + 2$, because $A_{S,b}$ is cut out of $A_S$ by two affine equations.

The term $h_{\mathcal{J}}$ cannot be bounded through the count of cells alone at $k = 7$: S3569. No card bounds $\mathcal{O}$.

## Evidence

`attacks/round38-prove/P04-note.md`, sections 0 and S4350.

## History

- 2026-10-31 created in round 38 by agent P04, part of the true core of S3335.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q07.md`): Correct. Each residual atom lies in $A_Z$ or in $\mathcal{J}$, so $E \subseteq U \cup B \cup \mathcal{J} \cup \mathcal{O}$. Lemma 0 is S3621 with S4342(1). Clause 2 is the definition of $\mathcal{R}_m$ with S4342(2). Clause 3 is 
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
