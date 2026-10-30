---
id: S3511
title: Symplectic clustering of high-overlap computational-basis flats in the Walsh QUP regime
kind: proposition
status: refuted
referees: []
priority: normal
tags: [dicke, stabilizer-rank, qup, outside-protrusion, symplectic]
uses: [S2303, S2324, S3508, S3510]
related: [S2240, S2241, S2545, S0001, S3741, S3742]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3740
statement_sha: 7b0cf2f020afcf8c
---

## Statement

Let $s_1, s_2$ be two computational-basis stabilizer pieces in a decomposition of $|D^n_k\rangle$ whose support flats $A_1, A_2 \subseteq \mathbb{F}_2^n$ have codimensions $t_{0,1}, t_{0,2} \le c$ and whose quadratic forms $Q_1, Q_2$ differ by rank $r_{12} \le r_0$ on $U_1 \cap U_2$ (as forced for outside-protrusion cancellation on high-dimensional flats in `S2303`). Then for every diagonal Clifford $D_B$ ($B \in \mathrm{Sym}_n(\mathbb{F}_2)$), their Walsh bilinear forms $M^{(1)}, M^{(2)}$ satisfy
$$
\mathrm{rk}_{\mathbb{F}_2}\big(M^{(1)} - M^{(2)}\big) \le 4c + r_0 = O(1),
$$
so the corresponding full-support Walsh states $\hat{\tau}_1, \hat{\tau}_2$ have inner product magnitude $|\langle \hat{\tau}_1 | \hat{\tau}_2 \rangle| \in \{0, 2^{-\mathrm{rk}(M^{(1)} - M^{(2)})/2}\}$ bounded away from $0$ when non-orthogonal, placing them in the low-distance clustering regime ($\Sigma > 1/2$, Case 2) of the QUP dichotomy (`S2324`).

## Proof

Since $\dim(U_1 \cap U_2) \ge n - t_{0,1} - t_{0,2} \ge n - 2c$ and $\dim(\widetilde{U}_1 \cap \widetilde{U}_2) \ge n - (t_{0,1} + t_1(B)) - (t_{0,2} + t_2(B))$, applying `S3510` on $W = \widetilde{U}_1 \cap \widetilde{U}_2$ gives $\mathrm{rk}_{\mathbb{F}_2}(M^{(1)} - M^{(2)}) \le 2(t_{0,1} + t_{0,2}) + r_{12} \le 4c + r_0$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13): proof drops $t_1(B)+t_2(B)$; counterexample $n=2$, $Q_1=\mathrm{diag}(1,0)$, $Q_2=0$, $B=\mathrm{diag}(0,1)$: rank $2>1$; corrected form needs $+2(t_1(B)+t_2(B))$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-13-15-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-13-15-report.md: rank bound gains $2(t_1(B)+t_2(B))$ (S3740); overlap clause true (S3741); $\Sigma>1/2$ needs $0<r<2s$ (S3742); the S2303 citation is dropped.
