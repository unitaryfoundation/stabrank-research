---
id: S3304
kind: theorem
status: refuted
referees: []
title: "Sharpened Pruned Reduction of S3103 and R<=2 Subcube Cascade Synthesis for k=7 (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - fixed-k7
  - superquadratic-bound
  - subcube-cascade
  - wave4-synthesis
uses: [S3104, S3184, S3300, S3301, S3302, S3303]
related: [S0023, S0622, S3103]
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3642
statement_sha: 8b05eb5a81086a62
---

## Statement

1. **Irreducible Pruned Core of `S3103` on $\mathbb{F}_2^n$:**
   After applying Shifted Cutoff $e_{\mathrm{cut}} = 2$ (`S3093`), Zero-Crosstalk High-Hull 4-Cell Elimination (`S2941`), Domino Collapse (`S2952`), Low-Triple Absorption (`S2947`), and Heavy-Hub Absorption (`S3025`), the residual 4-cell locus $\mathcal{E}_4^{\mathrm{strat}}(H)$ in `S3103` is strictly contained in
   $$\mathcal{E}_4^{\mathrm{pruned}}(H) := \mathcal{E}_4^{\mathrm{cut}}(H) \cap \left(U_{\le T_*^{(4)}} \;\cup\; \Big(\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\mathrm{res}}(H) \cap \big(\mathrm{Ov}_5(H_{\ge 1}) \setminus U_{\le T_*^{(4)}}\big)\Big)\right),$$
   where every 4-cell $T_4 \in \mathcal{T}_{4, \mathrm{jump, unpaired}}^{\mathrm{res}}(H)$ must simultaneously be $\Lambda_7^n$-realized, have all 3-subsets $T_3 \subset T_4$ of high dimension $\dim A_{123} > d_3^* = \Theta(\log n)$, be domino-unlinked in $F_{\le 2}$, and be hub-irregular on $\mathrm{Ov}_5(H_{\ge 1})$. Thus proving $|\mathcal{E}_4^{\mathrm{pruned}}(H)| \le (\frac{1}{2} - \delta_0)\binom{n}{7}$ for $M \le c(n/\log n)^{7/3}$ implies `S3103` $\implies$ `S0622` $\implies$ `S0023` ($\chi(D^n_7) = \Omega(n^{7/3}/\log^{7/3} n) \gg n^2$).

2. **Three-Regime Subcube Cascade Reduction at $k = 7$ ($R \le 2$ Steps $\implies \Omega((n/\log n)^{7/3})$):**
   Under the Origin-Agnostic Adaptive Free-Cone Cascade (`S3300`) with $R \le 2$ steps ($n_R \ge (\mu \delta_0/M)^{2/7} n$), **both** Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}$) **and** Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}$) on $\mathcal{Q}_R$ are unconditionally bounded by $\le (\delta_0 + o(1))\binom{n_R}{7}$ for $M = o((n/\log n)^{7/3})$, reducing the entire $k = 7$ problem on $\mathcal{Q}_R$ to Regime III ($\mathrm{Ov}_\mu^{\mathrm{rest}}$).

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 4, Theorem 4.3.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): inclusion $\mathcal E_4^{\mathrm{strat}}\subseteq\mathcal E_4^{\mathrm{cut}}\cap\dots$ is backwards (S3102(2)); treats "eliminated at zero cost" as "empty"

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-0203-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: clause 1 inclusion is backwards; the route to S0622 is S3642, S3643; Regimes I, II are S3649 with the $s_1$ hypothesis visible and a factor $\mu$ restored.
