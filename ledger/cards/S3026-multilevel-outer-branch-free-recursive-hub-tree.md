---
id: S3026
aliases: [S3026]
kind: theorem
title: Multi-level outer-branch-free recursive additive hub-absorption tree and multiplicity escalation
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S2363, S2422, S2622, S2880, S2882, S2883, S2889, S3020, S3021, S3023, S3024, S3025]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: []
tags: [dicke, recursive-hub-tree, additive-hub-bound, multiplicity-escalation, outside-layer, round31]
superseded_by: S3883
statement_sha: a1cc8664b7886ce5
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $e_{\mathrm{sh}} \ge 0$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$. Let $\mathcal{H}$ be a finite rooted tree of affine flats with root $F_{\mathrm{root}} = \mathbb{F}_2^n$ and vertex set $\mathcal{V}(\mathcal{H})$ of size $|\mathcal{V}(\mathcal{H})| = B_{\mathrm{tot}} + 1$ ($B_{\mathrm{tot}} := |\mathcal{V}(\mathcal{H}) \setminus \{\mathrm{root}\}|$), where every non-root node $u \in \mathcal{V}(\mathcal{H}) \setminus \{\mathrm{root}\}$ with parent $p(u)$ is a proper intersection subflat $F_u = F_{p(u)} \cap \bigcap_{l \in T_u} A_l \subsetneq F_{p(u)}$ ($T_u \subseteq F_{\mathrm{prop}}^{\mathrm{deep}}(F_{p(u)})$, $r_u := |T_u| \ge 2$) that is hub-regular at threshold $T_*$ ([[S3021]], [[S3023]], [[S3024]]). At each node $u \in \mathcal{V}(\mathcal{H})$ with children $C(u)$, decompose $\Delta_3(F_u) := \Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_u)) = \Delta_3^{\mathrm{in}}(F_u) \sqcup \Delta_3^{\mathrm{out}}(F_u)$ ($\Delta_3^{\mathrm{in}}(F_u) := \Delta_3(F_u) \cap \Lambda_k$, $\Delta_3^{\mathrm{out}}(F_u) := \Delta_3(F_u) \setminus \Lambda_k$) and set $\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u) := \Delta_3^{\mathrm{in}}(F_u) \setminus \bigcup_{v \in C(u)} F_v$. Then:
1. **(Unconditional Multi-Level Outer-Branch-Free Additive Slicing Inequality):**
   $$\binom{n}{k} \le \sum_{u \in \mathcal{V}(\mathcal{H})} |L(F_u)| \cdot D_k(T_*) + \sum_{u \in \mathcal{V}(\mathcal{H})} \Big(\big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)\big| + h_{\Delta_3^{\mathrm{out}}(F_u)}(k)\Big) \le (B_{\mathrm{tot}} + 1) M \cdot D_k(T_*) + \sum_{u \in \mathcal{V}(\mathcal{H})} \Big(\big|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}(F_u)\big| + h_{\Delta_3^{\mathrm{out}}(F_u)}(k)\Big),$$
   with overhead strictly linear in $B_{\mathrm{tot}}$ and independent of $\mathrm{codim}_{F_{p(u)}}(F_u)$.
2. **(Multiplicity Escalation Along Root-to-Node Paths):** For any node $u \in \mathcal{V}(\mathcal{H})$ at tree depth $m \ge 0$ with root-to-$u$ path $\mathbb{F}_2^n = F_{u_0} \supsetneq F_{u_1} \supsetneq \dots \supsetneq F_{u_m} = F_u$,
   $$s_{\mathrm{full}}^{\mathrm{deep}}(F_u) \ge \sum_{j=1}^m r_{u_j} \ge 2m, \qquad \Delta_3(F_u) \subseteq \Big(F_u \cap \operatorname{Ov}_{s_{\mathrm{full}}^{\mathrm{deep}}(F_u) + 3}(H_{\mathrm{deep}})\Big) \setminus U_{\le T_*}(F_u) \subseteq \operatorname{Ov}_{3 + \sum_{j=1}^m r_{u_j}}(H_{\mathrm{deep}}) \setminus U_{\le T_*}(F_u).$$
3. **(Intrinsic Outside-Layer Discrepancy Confinement on Every Phantom-Regular Node at $e_{\mathrm{sh}} = 0$):** At $e_{\mathrm{sh}} = 0$, on every phantom-regular node $F_u \in \mathcal{V}(\mathcal{H})$ ([[S3021]]), every flat-closed cell $C_J^{F_{\mathrm{prop}}^H(F_u)} \setminus U_{\le T_*}(F_u)$ ($3 \le |J| \le \mu_0$) whose proper supersets in $F_{\mathrm{prop}}^H(F_u)$ have dimension $\le d_{\mathrm{cut}}^*(|J|+1)$ and that satisfies $\dim(F_u \cap A_J) > d_{\mathrm{cut}}^*(|J|)$ has $g_J^H \equiv 0$ on $F_u \cap A_J$ by [[S3020]](3), confining $\Delta_3^{\mathrm{out}}(F_u) \setminus \operatorname{Ov}_{\mu_0+1}(F_{\mathrm{prop}}^{\mathrm{deep}}(F_u))$ to intersection subflats of $F_u$ of dimension $\le d_{\mathrm{cut}}^*(3)$.

## Description

Generalizes [[S2889]] from a 1-level list of $B$ hubs to a multi-level recursive hub-absorption tree $\mathcal{H}$ of arbitrary depth $D \ge 1$. Because $h_S(k) = |S|$ for $S \subseteq \Lambda_k$, the in-layer discrepancy $\Delta_3^{\mathrm{in}}(F_u)$ at every node $u$ splits additively across its child hubs $v \in C(u)$ without outer coset branching, while the ambient deep multiplicity escalates to $\ge 3 + \sum_{j=1}^m r_{u_j}$ at depth $m$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 4.3 (Theorem 4.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R12.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Wrong. Clauses (1), (2) correct with root convention $F_{\mathrm{prop}}^{\mathrm{deep}}(F_{\mathrm{root}})=H_{\mathrm{deep}}$. Clause (3) false: $g_J\equiv0$ does not remove discrepancy; a 3-term null relati
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Wrong; clause (3) false by R12's counterexample, no successor; clause (1) is S3883 with the slicing inequality as hypothesis, clause (2) is S3884 for non-root nodes.
