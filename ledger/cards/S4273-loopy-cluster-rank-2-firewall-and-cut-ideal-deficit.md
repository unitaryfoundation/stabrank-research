---
id: S4273
aliases: [S4273]
kind: theorem
title: Loopy cluster rank-2 firewall, cell constancy on each cell, and the cut-ideal rank deficit
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0100, S0921, S2500, S2508, S3809, S4190]
assumes: []
concludes: []
related: [S2509, S4272, S0925, S2203, S2205, S2507, S2510]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md, attacks/round36-referee/referee-N69.md]
referees: [attacks/round36-referee/referee-N118.md]
superseded_by:
tags: [loopy-hypergraph, cut-ideal, rank-deficit, zero-one-target, round36]
lean:
statement_sha: cfa2f822b827f35c
---

## Statement

Let $\mathfrak H=(\mathcal G,\{B_p\},\{F_b\},\{C_p\})$ be a loopy cluster bridge hypergraph in $\mathbb F_2^n$ (`S2508`) of dimension $M=\sum_{p\in V(\mathcal G)}r_p$ ($r_p=|C_p|\ge2$), and let $t=\sum_{p\in V(\mathcal G)}\sum_{j=1}^{r_p}c_{p,j}s_{p,j}\in V\cap\{0,1\}^{2^n}$. Put $e(C_p):=\max_j(-v_\varpi(c_{p,j}))$.

1. **(Rank-2 firewall):** If the phase ratio of the two pieces of some 2-way cell of $\mathcal G_2(N_p)$ is non-constant on that cell, then $e(C_p)\le2$.
2. **(Constancy that survives):** If $e(C_p)\ge3$, then $t$ is constant, with value in $\{0,1\}$, on each 2-way cell of $N_p$; when $r_p=2$ this gives $t|_{N_p}\equiv n_p\in\{0,1\}$. If $b\in\mathrm{ch}(p)$ and $T=\{s_{p,1},s_{p,j},s_{b,1}\}$ is a realised 3-cell with $\Omega_T\subseteq F_b$, $e_k:=-v_\varpi(c_{b,1})\ge1$ and $e(C_p)\ge e_k+2$, then $t$ is constant, with value in $\{0,1\}$, on $\Omega_T$.
3. **(Cut-ideal rank deficit):** Let $\mathcal I\subseteq V(\mathcal G)$ be downward closed ($b\in\mathcal I\setminus\mathcal R\implies p(b)\in\mathcal I$), partitioned into an interior $\mathcal I^\circ\subseteq\{p\in\mathcal I:\mathrm{ch}_{\mathcal G}(p)\subseteq\mathcal I\}$ and cut boundary $\partial\mathcal I:=\mathcal I\setminus\mathcal I^\circ$. Split $B=W_{\mathcal I}\sqcup W_{\mathcal G\setminus\mathcal I}$ ($W_{\mathcal I}=\bigsqcup_{p\in\mathcal I}C_p$) and $t=t_{\mathcal I}+t_{\mathcal G\setminus\mathcal I}$. Suppose every $p\in\mathcal I^\circ$ has $t|_{N_p}\equiv n_p\in\{0,1\}$ and $t|_{F_b}\equiv g_b\in\{0,1\}$ for all $b\in\mathrm{ch}(p)$, and every $p\in\partial\mathcal I$ has $t|_{N_p}\equiv n_p\in\{0,1\}$ and $t|_{F_b}\equiv g_b\in\{0,1\}$ for $b\in\mathrm{ch}(p)\cap\mathcal I$. Put $Z_p^{\mathrm{cut}}:=\bigsqcup_{b\in\mathrm{ch}(p)\setminus\mathcal I}F_b$ and $c^{\mathrm{cut}}_p(t):=\chi\big((t_{\mathcal I}-n_p)\mathbf 1_{Z_p^{\mathrm{cut}}}\big)$. Then
   $$\chi(t_{\mathcal I})\le|\mathcal I|+\sum_{p\in\partial\mathcal I}c^{\mathrm{cut}}_p(t),\qquad\chi(t_{\mathcal G\setminus\mathcal I})\le\sum_{q\in V(\mathcal G)\setminus\mathcal I}r_q,$$
   $$M-\chi(t)\ \ge\ \sum_{p\in\mathcal I^\circ}(r_p-1)+\sum_{p\in\partial\mathcal I}\big(r_p-1-c^{\mathrm{cut}}_p(t)\big).$$
   If $\mathrm{ch}(p)\cap\mathcal I=\emptyset$, then $c^{\mathrm{cut}}_p(t)\le r_p$. If $c^{\mathrm{cut}}_p(t)\le2$ for all $p\in\partial\mathcal I$, in particular if every $p\in\partial\mathcal I$ has $r_p=2$ and $\mathrm{ch}(p)\cap\mathcal I=\emptyset$, then also
   $$M-\chi(t)\ge\sum_{p\in\mathcal I^\circ}(r_p-1)-\beta^{\mathrm{nf}}(\partial\mathcal I),\qquad\beta^{\mathrm{nf}}(\partial\mathcal I):=\#\{p\in\partial\mathcal I:r_p=2\text{ and }c^{\mathrm{cut}}_p(t)=2\}\le|\partial\mathcal I|.$$

## Description

Successor of [[S2509]], which round 36 refuted (referee N69). What was wrong, with two counterexamples in the referee file:

- Note A, $n=4$, $M=5$: a depth-4 halving block with $r_p=3$ has $t=0$ on one 2-way cell of $N_p$ and $t=1$ on the other. For $r_p\ge3$, $N_p$ is several cells with independent constants, so "$t|_{N_p}$ constant" is false.
- Note B, $n=6$, $M=32$: $c^{\mathrm{cut}}_p=3>2$ for a partial cut, which breaks the last inequality ($8\ge10$). This is the error of [[S2202]], inherited.

What changed: clause 1 keeps the rank-2 case and drops the rank-1 cycle case, which is vacuous: $s_{p,1}$ is active on all of $B_p$, so $\mathcal G_2(N_p)$ is a star and has no cycles. Clause 2 is the true part of the root's constancy claim. Clause 3 keeps the root's bounds; "$\le2$" is replaced by the two stated cases; $Z_p^{\mathrm{cut}}$, undefined in the root's text, is defined. On cuts with $\mathrm{ch}(p)\cap\mathcal I=\emptyset$ on the boundary, $c^{\mathrm{cut}}_p\le r_p$ also gives $M-\chi(t)\ge\sum_{\mathcal I^\circ}(r_p-1)-|\partial\mathcal I|$.

Proof. Every cell of $N_p$ contains $s_{p,1}$, the graph is connected, and on it only pieces of $C_p$ are active. Clause 1: on the rank-2 cell both coefficients have depth at most $2$ ([[S4190]](2); a zero coefficient leaves a unit or $0$); a rank-1 cell $\{s_{p,1},s_{p,j}\}$ has $c_{p,1}+c_{p,j}\omega_0\in\{0\}\cup\mu_4$ ([[S4190]](1)), so depth at most $\max(\cdot,0)$ spreads to all of $C_p$. Clause 2, first sentence: by clause 1 every cell of $N_p$ has rank 1, and [[S4190]](1) gives a constant. If $e(C_p)\ge1$, [[S2500]] ties every piece of $C_p$ at depth $e(C_p)$ through the star, and it excludes a 1-way cell on $N_p$; so for $r_p=2$, $N_p$ is one 2-way cell. Second sentence: [[S3809]](b) makes $s_{p,1}/s_{p,j}$ constant on $\Omega_T$; $s_{p,1}$ and $s_{b,1}$ are constant on $F_b$. Clause 3: route 11, proof of Theorem 4.2(2). If $\mathrm{ch}(p)\cap\mathcal I=\emptyset$, then $t_{\mathcal I}-n_p$ vanishes on $N_p$, so $(t_{\mathcal I}-n_p)\mathbf 1_{Z_p^{\mathrm{cut}}}=(t_{\mathcal I}-n_p)\mathbf 1_{B_p}$, a combination of $\mathbf 1_{B_p}$ and $s_{p,2},\dots,s_{p,r_p}$.

`uses` against the root: S2126, S2201, S2202, S2204 are dropped, S2500 added; S2200 comes through [[S2508]]. The label S2202 in route 11 is a pointer to a proof pattern, written out there.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Section 4.2 (Theorem 4.2).
- `attacks/round36-referee/referee-N69.md`, S2509: notes A and B, and "Clauses that stand".

## History

- 2026-10-31 created in round 36 by agent Y11 as the successor of S2509.
- 2026-10-31 Created by Y11 as the successor of S2509. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. Star argument with S4190 gives clause 1; S4190(1), S2500 and S3809(b) give clause 2; regrouping gives clause 3. The sealed text claims constancy only cell by cell and on $\Omega_T$, not on all of $N_p$ or $F_b$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
