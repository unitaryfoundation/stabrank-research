---
id: S3889
aliases: [S3889]
kind: theorem
title: Terminal subcube slicing on a free-cone cascade with incremental blocks counted from the first subcube
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2880, S3886, S3797, S4119]
assumes: []
concludes: []
related: [S3028, S3024]
proofs: [attacks/round35-repair/W2-F-note.md#sec-4, attacks/round35-repair/W2-F-note.md#sec-3]
referees: [attacks/round37-referee/referee-R02.md]
superseded_by:
tags: [round35, Dicke, free-cone-subcube, subcube-cascade, incremental-block]
lean:
statement_sha: 26910f8342b75776
---

## Statement

In the setting of [[S3797]], with $\varpi^3$-normalized coefficients as in [[S2880]] and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, let $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ ($R \ge 1$, $n_R > T_*$) be a chain of coordinate subcubes, and put
$$\Delta F_1 := F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_1), \qquad \Delta F_j := F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_j) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_{j-1}) \quad (2 \le j \le R), \qquad \Delta s_j := |\Delta F_j|.$$
Let $j_0 \in \{0, \dots, R\}$ be such that $g_{\mathrm{full}, \mathcal{Q}_{j_0}}^H \equiv 0$ on $\mathcal{Q}_{j_0}$ if $j_0 \ge 1$, and $g_{\mathrm{full}, \mathcal{Q}_j}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in \mathcal{Q}_j$ whenever $j_0 < j \le R$. If either $\Delta s_j \le 2$ for all $j_0 < j \le R$, or $\Delta s_j \le 3$ for all $j_0 < j \le R$ and $n_R \ge T_* + 3$, then
$$\binom{n_R}{k} \le |L(\mathcal{Q}_R)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k).$$

## Description

Corrected form of clause (2) of S3028. The sealed card defined $\Delta F_1$ as $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_1) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)$, which omits the deep pieces with $A_l = \mathbb{F}_2^n$. R12's example (all characters plus a null pair on $\mathcal{Q}_1$) then gives $\binom{n_1}{k} \le 0$. With $\Delta F_1 = F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_1)$, as in S3024, the block sizes control the whole full sector. The sealed "bad-locus degree $\le 3(\Delta s_j - 1)$" is dropped: under the hypothesis the bad locus is empty, and the conditional form is S3024(1). The phantom steps are now handled by one index $j_0$: a phantom step clears everything before it, so only the blocks after the last one count.

Proof: a phantom step is core-regular, since the deep sum equals minus a shallow sum. So each block after $j_0$ is congruent on its subcube. The pieces of $F_{\mathrm{full}}^H(\mathcal{Q}_{j_0})$ sum to zero on $\mathcal{Q}_R$; the later blocks are expanded as in S3886; the closure on $\mathcal{Q}_R$ finishes.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 4.
- `attacks/round35-repair/referee-R12.md`, S3028 note, counterexample to clause (2).

## History

- 2026-10-30 created in round 35 by agent W2-F, corrected form of S3028(2).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: the proof needs only a chain of coordinate subcubes, not the cascade of S2886; S2883 was notation.
- 2026-10-30 attacks/round36-referee/Z4-report.md: the phantom step uses clauses of S3021 that stand in S4119.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R02.md`): Minor. Block congruences, both $j_0$ cases and the closure on $\mathcal{Q}_R$ all check. Repairs: the rank-3 expansion cites refuted S0183 (use S4220's last clause), and the $j_0 \ge 1$ branch rests on Lemma 1.1, outside the li
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
