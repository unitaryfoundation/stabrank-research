---
id: S3360
aliases: [S3360]
kind: theorem
title: "Global ambient sunflower-to-Wp exact stabilizer pullback theorem on F2^p and Odd(F2^p)"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S4150]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001, S0004]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-11]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N66.md]
tags: [Dicke, sunflower, W-state-pullback, ambient-pullback, multi-cell, z4-quadratic-phase, round32]
statement_sha: 755c9066540b6810
---

## Statement

Let $1 \le k \le n$ and let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ ($p \ge 2$) be **any** $p$-sunflower in $\Lambda_k(\mathbb{F}_2^n)$ (not assumed to lie in a single cell or a single flat) with core $S := \bigcap_{i=1}^p \mathrm{supp}(x_i)$ of size $r = |S| \in \{0, 1, \dots, k-1\}$ and pairwise disjoint non-empty petals $P_i := \mathrm{supp}(x_i) \setminus S$ ($1 \le i \le p$) of size $|P_i| = k - r \ge 1$. Set $v_0 := \mathbf{1}_S \in \mathbb{F}_2^n$ and $v_i := \mathbf{1}_{P_i} \in \mathbb{F}_2^n$ ($1 \le i \le p$), so $x_i = v_0 + v_i$. Define the full-cube affine isomorphism $\tilde{\iota} : \mathbb{F}_2^p \xrightarrow{\sim} \widetilde{F}_p := v_0 + \mathrm{span}_{\mathbb{F}_2}(v_1, \dots, v_p) \subseteq \mathbb{F}_2^n$ and its odd-hyperplane restriction $\iota : \mathrm{Odd}(\mathbb{F}_2^p) \xrightarrow{\sim} F_p := \mathrm{aff}_{\mathbb{F}_2}(x_1, \dots, x_p) \subseteq \widetilde{F}_p$ by
$$\tilde{\iota}(c) := v_0 + \sum_{i=1}^p c_i v_i \quad \big(c \in \mathbb{F}_2^p\big), \qquad \iota(c) := v_0 + \sum_{i=1}^p c_i v_i = \sum_{i=1}^p c_i x_i \quad \big(c \in \mathrm{Odd}(\mathbb{F}_2^p)\big).$$
1. **(Global Full-Cube Weight Identity and Exact $W_p$ Preimage):** For every $c \in \mathbb{F}_2^p$ (both odd and even $|c|$), $|\tilde{\iota}(c)| = r + |c|(k - r)$, which equals $k$ if and only if $|c| = 1$ ($c \in \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}$). In particular, $|\tilde{\iota}(0)| = r < k$ and $|\tilde{\iota}(c)| = k + (|c| - 1)(k - r) > k$ for all $|c| \ge 2$, so
   $$\tilde{\iota}^{-1}\big(\widetilde{F}_p \cap \Lambda_k(\mathbb{F}_2^n)\big) = \iota^{-1}\big(F_p \cap \Lambda_k(\mathbb{F}_2^n)\big) = \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}, \qquad \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} \circ \tilde{\iota} = \mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}.$$
2. **(Carry-Free $\mathbb{Z}_4$-Quadratic Stabilizer State Pullback):** Because $S, P_1, \dots, P_p \subseteq [n]$ are pairwise disjoint, each coordinate $\tilde{\iota}(c)_u \in \{0, 1, c_1, \dots, c_p\}$ ($u \in [n]$) is a single variable or constant with zero bit-addition carries in $\mathbb{Z}_4$. For every ambient stabilizer state $s_l = \tau_l \mathbf{1}_{A_l}$ ($\tau_l(x) = \kappa_l i^{q_l(x)}$), the pullback $s_l \circ \tilde{\iota} = (\tau_l \circ \tilde{\iota}) \mathbf{1}_{\widetilde{W}_l}$ on $\widetilde{W}_l := \tilde{\iota}^{-1}(\widetilde{F}_p \cap A_l) \subseteq \mathbb{F}_2^p$ is an exact $p$-qubit stabilizer state with $\mathbb{Z}_4$-quadratic form
   $$\big(q_l \circ \tilde{\iota}\big)(c) \equiv q_l(v_0) + \sum_{i=1}^p \widetilde{a}_i^{(l)} c_i + 2 \sum_{1 \le i < j \le p} \widetilde{B}_l(v_i, v_j)\, c_i c_j \pmod 4,$$
   where $\widetilde{a}_i^{(l)} \equiv \sum_{u \in P_i} a_u^{(l)} + 2\sum_{\substack{u < v \\ u, v \in P_i}} B_{uv}^{(l)} + 2\widetilde{B}_l(v_0, v_i) \pmod 4$.
3. **(Exact Ambient Pullback Decomposition of $|W_p\rangle$ on $\mathbb{F}_2^p$ and $g_{p-1}$ on $\mathrm{Odd}(\mathbb{F}_2^p)$):** Pulling back any exact ambient decomposition $\mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \sum_{l=1}^M c_l s_l$ along $\tilde{\iota}$ (resp. $\iota$) yields an exact stabilizer decomposition of the $p$-qubit $W$-state $\mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}$ on $\mathbb{F}_2^p$ (resp. on $\mathrm{Odd}(\mathbb{F}_2^p)$):
   $$\mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}(c) = \sum_{\substack{l \in [M] \\ \widetilde{F}_p \cap A_l \ne \emptyset}} c_l \, (\tau_l \circ \tilde{\iota})(c) \, \mathbf{1}_{\widetilde{W}_l}(c) \quad \forall c \in \mathbb{F}_2^p, \qquad \mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}(c) = \sum_{\substack{l \in [M] \\ F_p \cap A_l \ne \emptyset}} c_l \, (\tau_l \circ \iota)(c) \, \mathbf{1}_{W_l}(c) \quad \forall c \in \mathrm{Odd}(\mathbb{F}_2^p).$$

## Description

Removes the single-cell hypothesis of `S3120` by proving that for *any* $p$-sunflower $\{x_1, \dots, x_p\} \subseteq \Lambda_k(\mathbb{F}_2^n)$ (even when $x_1, \dots, x_p$ lie in $p$ distinct cells of $\mathrm{Ov}_\mu$), the pullback of the ambient stabilizer decomposition of $\mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)}$ along $\tilde{\iota} : \mathbb{F}_2^p \xrightarrow{\sim} \widetilde{F}_p = \mathbf{1}_S + \mathrm{span}(\mathbf{1}_{P_1}, \dots, \mathbf{1}_{P_p})$ is an exact $p$-qubit stabilizer decomposition of the $p$-qubit $W$-state $\mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}$ with explicit carry-free $\mathbb{Z}_4$-quadratic phases.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 1 (Theorem 1.1) and verified across 450 random $\mathbb{Z}_4$-quadratic forms in `scripts/r32_06_sunflower_ov4_w_pullback_check.py`.

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06); every step checked. Remark: weight identity and carry-free $\mathbb Z_4$ pullback checked coefficient by coefficient; uses padded
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the proof repeats the one-line argument and S2841 is in `uses`; the drop is required, since S3950 uses S3360 and keeping S3120 is a cycle.
- 2026-10-30 Sealed text and route 06 section 1 use no layer hull; the edge came from S3120. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Uses the form $\widetilde B_l$ of S2843(1), which stands in S4150(1); attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N66.md`): Minor. All clauses recomputed, including the $\mathbb{Z}_4$ formula. Symbols $a_u, B_{uv}, \widetilde{B}_l, W_l$ are not defined in the sealed text. Route's "or 0 if $\widetilde{W}_l = \emptyset$" was dropped. |
- 2026-10-31 Per attacks/round36-referee/referee-N66.md, these are never invoked by Theorem 1.1, which is exactly the sealed Statement; S0030 belongs to Theorem 1.2 only.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
