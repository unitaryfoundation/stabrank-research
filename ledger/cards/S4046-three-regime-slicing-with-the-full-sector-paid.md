---
id: S4046
aliases: [S4046]
kind: theorem
title: Three-regime slicing on a coordinate subcube with the full-support sector paid
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2880, S3797, S3993, S4041]
assumes: []
concludes: []
related: [S4006, S3187, S3744, S4047]
proofs: [attacks/round35-repair/W3-B-note.md#sec-4, attacks/round35-repair/W2-K-note.md#sec-6]
referees: [attacks/round36-referee/referee-N94.md]
superseded_by:
tags: [Dicke, three-regime-slicing, coordinate-subcube, round35]
lean:
statement_sha: 94d1c9bff75b591e
---

## Statement

Let $k\ge2$ and let $\mathbf 1_{\Lambda_k^n}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be a decomposition as in [[S2880]] at $e_{\mathrm{sh}}=0$, in the notation of [[S3797]]. Let $\mathcal Q=\mathbb F_2^S\times\{0\}$, $|S|=n_{\mathcal Q}>T_*$, satisfy the hypotheses of [[S4041]](2) at $F=\mathcal Q$, with $\rho$ as there. Let $\mathcal F:=\{A_l\cap\mathcal Q\}_{l\in F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q)}$, with $\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal F)$, $\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal F)$, $\mathrm{Ov}_3^{(\ge2)}(\mathcal F)$ as in [[S3993]]. Put $\Delta_3:=\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q))$, $\Delta_3^{\mathrm{in}}:=\Delta_3\cap\Lambda_k$, $\Delta_3^{\mathrm{out}}:=\Delta_3\setminus\Lambda_k$, $\Delta_3^{\mathrm{in},(\ge2)}:=\Delta_3^{\mathrm{in}}\cap\mathrm{Ov}_3^{(\ge2)}(\mathcal F)$. Then
$$\binom{n_{\mathcal Q}}k\le\big(|L(\mathcal Q)|+\rho\big)D_k(T_*)+\big|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal F)\big|+\big|\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal F)\big|+\big|\Delta_3^{\mathrm{in},(\ge2)}\big|+h_{\Delta_3^{\mathrm{out}}}(k).$$

## Description

Corrected form of S4006. What was wrong with S4006: it has $|L(\mathcal Q)|D_k(T_*)$ in place of $(|L(\mathcal Q)|+\rho)D_k(T_*)$, from S2883(2), and it is false: at $n=12$, $k=2$ (`attacks/round35-repair/referee-X2.md`, Example E, $\mathcal Q=\mathbb F_2^{12}$) every term on its right vanishes and the left is 66.

What changes: the hypothesis $a_{\mathrm{full}}(\mathcal Q)\le2$ replaces the threshold in $a_{\mathrm{full}}(\mathcal Q)$, and $\rho$ is paid. Since $|L(\mathcal Q)|+\rho\le M$, bounds on $M$ are kept.

Proof: S4041(2) at $F=\mathcal Q$, then the rest of S4006's proof, unchanged: subadditivity of $h$, $h_X(k)\le|X|$, and the partition of S3993.

## Evidence

- `attacks/round35-repair/W3-B-note.md`, section 4.
- `attacks/round35-repair/W2-K-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent W3-B, corrected form of S4006.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N94.md`): Correct. S4041(2) at $\mathcal Q$, subadditivity, $\Delta_3\subseteq\mathrm{Ov}_3$ by definition, and the S3993 partition. S2883(2) of the older proof is not needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
