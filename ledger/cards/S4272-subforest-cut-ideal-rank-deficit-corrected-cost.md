---
id: S4272
aliases: [S4272]
kind: theorem
title: Subforest cut-ideal rank deficit for bridge forests with the cost bound restricted to flat or full child zones
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0100, S0921, S2200]
assumes: []
concludes: []
related: [S2202, S2203, S4273, S0030, S2127]
proofs: [attacks/round30-structure/27-referee23-poset-01-depth.md, attacks/round36-referee/referee-N69.md, attacks/round36-referee/Y11-note.md#n1]
referees: [attacks/round36-referee/referee-N118.md]
superseded_by:
tags: [bridge-forest, order-ideal, truncated-spine, rank-deficit, zero-one-target, round36]
lean:
statement_sha: df58048816a6b134
---

## Statement

Let $\mathfrak F=(\mathcal F,\{B_p\},\{F_b\},B)$ be a coordinate-free bridge forest in $\mathbb F_2^n$ (`S2200`) of dimension $M=\dim V=2|V(\mathcal F)|$, and let $t=\sum_{p\in V(\mathcal F)}(x_ps^{\mathrm{br}}_p+y_ps_p)\in V\cap\{0,1\}^{2^n}$. Let $\mathcal I\subseteq V(\mathcal F)$ be any **order ideal** ($b\in\mathcal I\setminus\mathcal R\implies p(b)\in\mathcal I$), partitioned into an interior $\mathcal I^\circ\subseteq\{p\in\mathcal I:\mathrm{ch}_{\mathcal F}(p)\subseteq\mathcal I\}$ and cut boundary $\partial\mathcal I=\mathcal I\setminus\mathcal I^\circ$. Split $B=W_{\mathcal I}\sqcup W_{\mathcal F\setminus\mathcal I}$ and $t=t_{\mathcal I}+t_{\mathcal F\setminus\mathcal I}$.

Suppose every block $p\in\mathcal I^\circ$ is cell-constant for $t$ ($t|_{N_p}\equiv n_p\in\{0,1\}$ and $t|_{F_b}\equiv g_b\in\{0,1\}$ for all $b\in\mathrm{ch}(p)$), and every boundary block $p\in\partial\mathcal I$ has $t|_{N_p}\equiv n_p\in\{0,1\}$ and $t|_{F_b}\equiv g_b\in\{0,1\}$ for all $b\in\mathrm{ch}(p)\cap\mathcal I$. Then:

1. **(Exact decoupling):** The upper sum $t_{\mathcal F\setminus\mathcal I}$ vanishes identically on $\bigsqcup_{p\in\mathcal I^\circ}B_p$ and on $\bigsqcup_{p\in\partial\mathcal I}\big(N_p\sqcup\bigsqcup_{b\in\mathrm{ch}(p)\cap\mathcal I}F_b\big)$, where $t_{\mathcal I}=t$.
2. **(Cut-ideal rank-deficit bound):** Let $Z_p^{\mathrm{cut}}=\bigsqcup_{b\in\mathrm{ch}(p)\setminus\mathcal I}F_b$, $R^{\mathrm{cut}}_p(t)=(t_{\mathcal I}-n_p)\mathbf 1_{Z_p^{\mathrm{cut}}}$ and $c^{\mathrm{cut}}_p(t)=\chi(R^{\mathrm{cut}}_p(t))$ for $p\in\partial\mathcal I$. Then
   $$\chi(t_{\mathcal I})\le|\mathcal I|+\sum_{p\in\partial\mathcal I}c^{\mathrm{cut}}_p(t),\qquad\chi(t_{\mathcal F\setminus\mathcal I})\le2|V(\mathcal F)\setminus\mathcal I|,\qquad M-\chi(t)\ge|\mathcal I^\circ|+\sum_{p\in\partial\mathcal I}\big(1-c^{\mathrm{cut}}_p(t)\big).$$
   Moreover $c^{\mathrm{cut}}_p(t)\le2$ whenever $\mathrm{ch}(p)\cap\mathcal I=\emptyset$ or $Z_p^{\mathrm{cut}}$ is a single flat or empty, and $c^{\mathrm{cut}}_p(t)\le1$ whenever $Z_p^{\mathrm{cut}}$ is a single flat or empty and $\tau_p$ is constant on $Z_p^{\mathrm{cut}}$. If $c^{\mathrm{cut}}_p(t)\le2$ for all $p\in\partial\mathcal I$, then also
   $$M-\chi(t)\ge|\mathcal I^\circ|-\beta^{\mathrm{nf}}(\partial\mathcal I),\qquad\beta^{\mathrm{nf}}(\partial\mathcal I):=\#\{p\in\partial\mathcal I:c^{\mathrm{cut}}_p(t)=2\}\le|\partial\mathcal I|.$$
3. **(Single-child flatness on cut-boundary blocks):** For every $p\in\partial\mathcal I$ with $\mathrm{ch}(p)\cap\mathcal I=\emptyset$ on which $\{\tau_p\ne\tau_{p,0}\}=Z_p=\bigsqcup_{b\in\mathrm{ch}(p)}F_b$, if $|\mathrm{ch}(p)|\le1$ and $\tau_p|_{Z_p}$ is constant, then $Z_p$ is empty or a single affine flat $F_b$, so $c^{\mathrm{cut}}_p(t)\le1$ and $p$ is not counted in $\beta^{\mathrm{nf}}(\partial\mathcal I)$.

## Description

Successor of [[S2202]], refuted in round 36 on the flag of referee N69, confirmed by agent Y11. What was wrong: the root sealed $c^{\mathrm{cut}}_p(t)\le2$ for every order ideal, and with it the last inequality. When $\mathrm{ch}(p)\cap\mathcal I\ne\emptyset$ and $Z_p^{\mathrm{cut}}$ is not a flat, the proof treats $\mathbf 1_{Z_p^{\mathrm{cut}}}$ as if it were $\mathbf 1_{B_p}$. Counterexample: $n=6$, $M=32$, $t=\mathbf 1_{O\times0}$ with $O$ the odd-weight $x\in\mathbb F_2^5$, with five singleton children cut off at the weight-one points; $R^{\mathrm{cut}}_p=W_5\otimes|0\rangle$ has rank $3$ ([[S0030]]), and the last inequality reads $8\ge10$ (`attacks/round36-referee/Y11-note.md`, N1).

What changed: the cost bound holds on the two listed cases, and the last inequality is conditional on it. Level cuts, the only cuts [[S2203]] uses, have $\mathrm{ch}(p)\cap\mathcal I=\emptyset$ on the boundary, so they are unaffected. Clauses 1 and 3 and the first three bounds are the root's.

Proof of the cost bounds. On $Z_p^{\mathrm{cut}}$ only $s^{\mathrm{br}}_p$ and $s_p$ of $W_{\mathcal I}$ are active, so $R^{\mathrm{cut}}_p(t)=((\gamma_px_p-n_p)+y_p\tau_p)\mathbf 1_{Z_p^{\mathrm{cut}}}$. If $Z_p^{\mathrm{cut}}$ is a flat or empty this is at most two stabilizer states, and one if $\tau_p$ is constant there. If $\mathrm{ch}(p)\cap\mathcal I=\emptyset$, then $Z_p^{\mathrm{cut}}=Z_p$ and $t_{\mathcal I}-n_p$ vanishes on $N_p$, so $R^{\mathrm{cut}}_p(t)=(t_{\mathcal I}-n_p)\mathbf 1_{B_p}=(\gamma_px_p-n_p)\mathbf 1_{B_p}+y_p\tau_p\mathbf 1_{B_p}$. The rest is route 27 Theorem 2.4; edge terms have $\chi\le1$ as in [[S0921]].

`uses` drops S1060, S2126, S2127, S2201 from the root: the proof of Theorem 2.4 invokes none of them as a step.

## Evidence

- `attacks/round30-structure/27-referee23-poset-01-depth.md`, Section 2.3 (Theorem 2.4): decoupling, regrouping, bounds.
- `attacks/round36-referee/referee-N69.md`, S2509 note B and flag on S2202.
- `attacks/round36-referee/Y11-note.md`, N1: the counterexample rechecked against S2200.

## History

- 2026-10-31 created in round 36 by agent Y11 as the successor of S2202.
- 2026-10-31 Created by Y11 as the successor of S2202. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. Decoupling, regrouping and counts rederived against sealed S2200. Cost bounds hold in exactly the listed cases; the last inequality is conditional, so counterexample B no longer applies. Clause 3 follows from clause 2. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
