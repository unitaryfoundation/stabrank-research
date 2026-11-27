---
id: S3775
aliases: [S3775]
kind: theorem
title: nonvanishing indicator on the full hull of an active m-cell has degree at most 3m-4
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S3760, S3774]
related: [S2980, S2981, S2985, S3769]
proofs: [attacks/round35-repair/recard-35-report.md#6-4]
referees: [attacks/round36-referee/referee-N18.md]
superseded_by:
tags: [project-b, parity-sub-hull, reed-muller]
statement_sha: 63bd4ba701314d74
---

## Statement

In the setting of [[S3760]], every active cell $T$ with $m=|T|\ge2$ has $D_T^*\le3m-4$, for arbitrary $c_l\in\mathbb C\setminus\{0\}$.

## Description

Not in route 35. The sealed S2981(1) claims this bound; the route proves $3(m-1)$ (Theorem 1.1(1)(b)) and reaches $3m-4$ only at $m=2,3$ on deep cells, [[S3767]] and [[S3769]]. The S2981 proof summary does not prove it. The statement is nevertheless true, by the proof below.

If [[S3774]](1) holds, $D_T^*=0$. Otherwise take $S$ from [[S3774]](2) and apply [[S2620]](1) to $\mathcal S=\mathbb C\setminus\{0\}$ on the flat $F_*(T)$, with $\rho=\rho_T(F_*(T))$. If $\rho\le m-1$, then $D_T^*\le3(\rho-1)\le3m-6$. If $\rho=m$, take $I(T)=T$ and $l_0\in S$. The linear forms $\lambda_{l_0,j}$ of [[S2620]] are the direction parts of $\lambda_{l_j}\oplus\lambda_{l_0}$, and $\bigoplus_{j\in S\setminus\{l_0\}}\lambda_{l_0,j}$ is the direction part of $\bigoplus_{l\in S}\lambda_l$ because $|S|-1$ is odd, so it vanishes. As $S\setminus\{l_0\}\ne\emptyset$, this is a nontrivial relation, $r_{\lambda,\mathrm{rel}}\le m-2$, and $D_T^*\le2(m-1)+(m-2)$.

## Evidence

`attacks/round35-repair/recard-35-report.md`, section 6.4. Needs an independent referee: this proof is new in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35. Supplies a proof of the $D_T^*\le3m-4$ clause of S2981(1), which route 35 does not prove.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N18.md`): Correct. Identification of forms in S2620 recomputed; the even relation drops $r_{\lambda,\mathrm{rel}}$ to $m-2$ at $\rho=m$; S2620(1) bound rederived by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
