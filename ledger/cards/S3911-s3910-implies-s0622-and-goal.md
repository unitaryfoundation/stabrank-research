---
id: S3911
aliases: [S3911]
kind: theorem
title: S3910 implies chi(D^n_7) >= c (n / log n)^(7/3), hence S0622 and S0023
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S0302, S0623, S3907, S3908, S4170]
assumes: [S3910]
concludes: [S0622, S0023]
related: [S3104, S3103, S3909, S3643, S3628]
proofs: [attacks/round35-repair/W2-G-note.md#sec-5]
referees: [attacks/round37-referee/referee-R20.md]
superseded_by:
tags: [reduction, dicke-layer, k7, super-quadratic, 4-overlap]
lean:
statement_sha: 7d4c99de555bb83b
---

## Statement

If S3910 holds with constants $\delta,C,n_0$, then
$$\chi(D^n_7)\ge c_\delta\Big(\frac n{\log_2n}\Big)^{7/3}\qquad\text{for all large }n,\quad c_\delta=\tfrac12(\delta/2)^{1/3}56^{-7/3}.$$
In particular S0622 holds with $k=7$ and every $\epsilon<\frac13$, and S0023 follows by S0623.

## Description

Successor of S3104.

What was wrong with S3104. Its proof feeds the layer-count bound of S3103 into S3102, and S3102 is proved only with the Hilbert function. Closure-to-containment was missing. The rest of the proof checks (R16). S3104 also has the literal slip $\Omega(n^{7/3}/\log^{7/3}n)=\Omega(n^{2.333\dots})$ and quotes S0302 in a form it does not have.

What changed. The hypothesis is S3910. S3907 and S3908 replace S3102, at the thresholds of S3103. The bound is stated with its logarithm.

Proof. Let $M\le\chi(D^n_7)+Cn^2$ be the rank of the modified decomposition. Case (a): S3907 at $T_*\ge24$, with $2\binom{|H_{\ge3}|}2|H_{\ge1}|\le M^3$. Case (b): S3908 at $T_*^{(2)}\ge31$, with $\mathrm{Ov}_4(H_{\ge3})\setminus U\subseteq\mathcal E_4^{\mathrm{cut}}(H)$ and monotonicity of $h$. In both, $\delta\binom n7\le2M^3D_7(a_N+24)\le2M^3(8\log_2n)^7$ for large $n$. Hence $M\ge(\delta/2)^{1/3}(n/56\log_2n)^{7/3}$ and $\chi(D^n_7)\ge M-Cn^2$.

Rate at the magic state. With S0302, $n=\lfloor m/4\rfloor+1$ and monotonicity of $\chi(T^{\otimes m})$ under projection, $\chi(T^{\otimes m})=\Omega_\delta((m/\log m)^{7/3})$.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 5. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3104.
- 2026-10-30 $k=7$: only the rationality remark, S4170(2); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R20.md`): Correct. Both cases give $\delta\binom n7\le2M^3D_7(a_N+24)$; constant $c_\delta$ recomputed exactly; $\chi\ge M-Cn^2$ absorbs the factor $\frac12$; S0622 and S0623 follow. Q(i) rank-attaining input is S4170(2). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
