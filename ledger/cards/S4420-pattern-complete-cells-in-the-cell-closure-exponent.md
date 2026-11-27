---
id: S4420
aliases: [S4420]
kind: theorem
title: Pattern-complete cells in the cell-closure exponent, by ordered subtraction
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S0710, S2100, S2101, S3807]
assumes: []
concludes: []
related: [S2488, S2107, S1908, S2481, S2485, S3805, S4241, S4244, S4312]
proofs: [attacks/round38-prove/P11-note.md#s2488]
referees: [attacks/round38-prove/referee-Q20.md]
superseded_by:
tags: [cells, reduction, pattern-complete, kraft-slicing, single-flat, round38]
lean:
statement_sha: 67b332e9306b0e9d
---

## Statement

Use the notation of [[S2100]] for a finite family $B$ of unit-entry stabilizer states spanning $V\subseteq\mathbb Q(i)^{2^n}$, of multiplicity $\mu\ge1$. For a realised $T$ fix $j_0\in T$, put $h_j=\tau_j/\tau_{j_0}$ on $A_T$, and for $S\subseteq A_T$ let $\mathcal P(S)=\{(h_j(x))_{j\in T}:x\in S\}$. Let $F_*=\mathrm{aff}_{\mathbb F_2}(\Omega_T)$, $K_0=\{y\in\mathrm{dir}(F_*):h_j(x+y)=h_j(x)\ \forall x\in F_*,\ j\in T\}$, $d=\dim F_*-\dim K_0$, $V_{F_*}=\mathrm{span}\{\tau_j\mathbf 1_{F_*}:j\in T\}$, $V_T=\mathrm{span}\{\tau_j\mathbf 1_{A_T}:j\in T\}$, $B_l=A_T\cap A_l$.

1. If $U\le\mathrm{dir}(F_*)$ has $U+K_0=\mathrm{dir}(F_*)$, then $\mathcal P(x_0+U)=\mathcal P(F_*)$ for every $x_0\in F_*$. If $F\subseteq F_*$ is an affine flat with $\mathrm{dir}(F)+K_0=\mathrm{dir}(F_*)$, $S_{\mathrm{low}}\sqcup S_{\mathrm{high}}=\{l\notin T:B_l\ne\emptyset\}$, $F\cap B_l=\emptyset$ for $l\in S_{\mathrm{low}}$, and $\sum_{l\in S_{\mathrm{high}},\,B_l\cap F\ne\emptyset}2^{-\mathrm{codim}_F(B_l\cap F)}<2^{-d}$, then $\Omega_T$ contains an affine flat $W$ of dimension $d$ with $\mathcal P(W)=\mathcal P(F_*)$, so $\mathcal P(\Omega_T)=\mathcal P(F_*)$.
2. If $\mathcal P(\Omega_T)=\mathcal P(F_*)$ and $t=\sum_lc_ls_l\in L_V$, then $g_T:=\sum_{j\in T}c_j\tau_j\mathbf 1_{F_*}\in L_{V_{F_*}}$ and $\dim V_{F_*}=\rho_T$.
3. Let $f\ge0$ be an integer. If every realised $T$ satisfies $\epsilon_T\le f$, or $\mathcal P(\Omega_T)=\mathcal P(A_T)$ and $a_{\max}(V_T)\le f$, then $\varpi^fL_V\subseteq L_S(V^{\mathrm{cell}})$.
4. Let $f(\mu)=2\lceil\log_2\mu\rceil$. Suppose $a_{\max}(V_T)\le f(\mu)$ for every realised $T$ with $\mathcal P(\Omega_T)=\mathcal P(A_T)$, flat cells included, and every realised non-flat $T$ has one of: $|T|\le4$; all ratios real on $\Omega_T$ and $|T|\le6$; $|T|=5$ and $\mu\ge9$; $\mathcal P(\Omega_T)=\mathcal P(A_T)$; $\epsilon_T\le f(\mu)$. Then $r(V,V^{\mathrm{cell}})\le f(\mu)$.

## Description

The proved part of [[S2488]]. Clauses 1 and 2 are its clauses 1 and 2, with the undefined symbols written out and the single-flat law left out of clause 2: under [[S2107]], $\varpi^{2\lceil\log_2\rho_T\rceil}g_T\in L_S(V_{F_*})$. Clause 4 is its clause 3 where a proof exists. The hypothesis of [[S2481]](2) gives $\epsilon_T\le f(\mu)$, and [[S2107]] gives the $a_{\max}$ hypothesis, so under [[S2107]] clause 4 is sealed S2488(3) at $\mu\notin\{6,7,8\}$, with pattern completeness read on $A_T$ and the Kraft hypothesis read as [[S2481]](2).

Clause 3 is [[S2101]](ii) with non-flat cells added. The cells with $\mathcal P(\Omega_T)=\mathcal P(A_T)$ are cleared in order of increasing $|T|$: a cell's sum on $A_T$ is integral by pattern completeness, and it disturbs only cells $U\supsetneq T$, keeping their form. The remainder goes through the Moebius inversion of [[S2100]]. Subtracting all $g_T$ at once would fail, since they overlap.

Not covered: non-real cells with $|T|=5$ at $\mu\in\{6,7,8\}$ (at $\mu=6$ sealed S2488(3) would say that S2107 implies S1908 there); cells complete only on $F_*\subsetneq A_T$, where $V_{F_*}\not\subseteq V^{\mathrm{cell}}$; the bound of [[S2481]](3) outside its odd branch.

## Evidence

`attacks/round38-prove/P11-note.md`, section S2488. Route 10, `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 5.3.

## History

- 2026-10-31 created in round 38 by agent P11, partial result for S2488.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q20.md`): Correct. Clause 1 by S3807 or a point count; ordered subtraction keeps integrality, vanishing on cleared cells and the column form; Moebius of S2100 closes clause 3; every case of clause 4 checked against $s$, $s_{\mathbb R}$, $f
- 2026-10-31 Created in round 38 from S2488: clauses 1, 2 and a proved form of clause 3 by ordered subtraction; see attacks/round38-prove/P11-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
