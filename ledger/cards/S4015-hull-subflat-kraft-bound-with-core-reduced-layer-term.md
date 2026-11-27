---
id: S4015
aliases: [S4015]
kind: theorem
title: Kraft bound on subflats of the layer-cell hull with core-reduced layer term
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S4010, S4090]
assumes: []
concludes: []
related: [S3201, S2782, S2783]
proofs: [attacks/round35-repair/W2-L-note.md#s4015]
referees: [attacks/round36-referee/referee-N22.md]
superseded_by:
tags: [round35, layer-cell-hull, kraft, half-density-threshold]
lean:
statement_sha: d5ce725f87367fd7
---

## Statement

In the setting of [[S4010]], let $T\subseteq H$, $x_0\in\Omega_T^\circ$, let $F$ be an affine flat with $x_0\in F\subseteq F_*(T)$, $d'=\dim F$, and let $b$ be a cell exponent of $T$ on $F$. Then $|F\cap\Lambda_k|\le D_{k-r_1(T)}(d')$ and
$$\sum_{\substack{l\in(H\setminus T)\cup L\\A_l\cap F\ne\emptyset}}2^{-\mathrm{codim}_F(A_l\cap F)}\ge\frac{|F\cap\mathcal P_T|}{|F|}\ge2^{-b}-\frac{D_{k-r_1(T)}(d')}{2^{d'}},$$
and the right side exceeds $2^{-b-1}$ whenever $d'\ge d^+(b,k-r_1(T))$.

## Description

Route 46 Theorem 2.1(2) in its correct form. This is the true content of the sealed "Grassmannian hitting covering" of S3201 clause 2, and $d^+$ replaces the undefined $d_{\mathrm{tr}}$.

What was wrong with S3201. Clause 2 says every $d_0$-subspace of $V_*$ with $d_0\ge d_{\mathrm{tr}}^*$ meets the punctures, with $d_{\mathrm{tr}}^*=k+2$ at $|T|=2$. On the hull a flat may keep up to $D_{k-r_1}$ points in the layer, and the route's values at $|T|=2$, $k=3$ are $(10,11)$, not $5$. Example E1 of R19 ($k=1$, $n=6$, two pieces $\frac12$, $-\frac12(-1)^Q$ plus singletons) has an unpunctured flat of dimension $k+2$ inside $F_*(T)$, and both displayed sums are empty. Clause 4 builds a translate of codimension $r_*$, not $r_*+1$, and uses $b^*$ where S2824(2) needs the degree; S4016 is the correct form.

The route's first inequality (multiplicity sum plus $|F\cap U_{\le T_*}|/|F|$ dominates the Kraft sum) is not stated here: its $L$ part runs the wrong way when low pieces overlap on $F$.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4015.
- `attacks/round35-repair/referee-R19.md`, shared construction E1 and S3201.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3201 clause 2.
- 2026-10-30 attacks/round36-referee/Z2-report.md: the bound $|F\cap\Lambda_k|\le D_{k-r_1(T)}(d')$ is S2420(1) after core reduction, which stands; re-pointed to S4090.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N22.md`): Correct. Pivot coordinates vary on $F$, so avoid the $r_1(T)$ one-coordinates; injection into the radius $k-r_1$ ball; union bound, cell exponent and monotonicity of $d^+$ re-derived. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
