---
id: S3305
kind: theorem
status: deprecated
referees: []
title: "Master Wave 4 Synthesis for k=5 (S0045) and k=3 (S0351): Simultaneous Regime I + II Elimination and Hull/Grassmannian Regime-III Reduction (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - fixed-k5
  - fixed-k3
  - three-regime-cascade
  - grassmannian-hull-slicing
  - wave4-synthesis
uses:
  - S3090
  - S3092
  - S3142
  - S3145
  - S3163
  - S3166
  - S3182
  - S3187
  - S3204
  - S3205
  - S3206
  - S3300
  - S3301
related:
  - S0023
  - S0045
  - S0351
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3649
statement_sha: 4bb2e1f0306ec7ae
---

## Statement

Let $k \in \{3, 5\}$, $c_* = k \log_2 n$, and let $\Phi$ be a stabilizer decomposition of $D^n_k$ with $M = |H_{\ge 1}|$ heavy pieces of codimension $1 \le c_l \le c_*$.

1. **Master Reduction for $k = 5$ (`S0045` $\implies$ `S0023`):**
   Combining Shifted-Cutoff 2–3 Forest Collapse (`S3090`, which reduces all 2-cells and 3-cells to $\mathrm{Ov}_4(H_{\ge 2})$ at zero high-hull crosstalk) with the Origin-Agnostic Adaptive Free-Cone Cascade (`S3300`, $\alpha = (4\delta_0/M)^{1/5}$) eliminates **both** Regime I ($\mathrm{Ov}_4^{\mathrm{cone}}$) **and** Regime II ($\mathrm{Ov}_4^{\mathrm{shift}}$) on the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ whenever $\alpha n_R = \omega(\log n)$ (which holds for $R \le 1$ and $M = o((n/\log n)^{5/2})$). Every remaining point of $\mathrm{Ov}_4(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$ lies in the free-cone-free Regime-III locus $\mathrm{Ov}_4^{\mathrm{rest}}$, where each 4-tuple hull $W_{T'}^{(5)}$ has $s_0^{\mathcal{Q}_R}(W_{T'}^{(5)}) = 0$, local Grassmannian dimension $u \in \{0, 1, 2, 3\}$ on $S = \mathrm{supp}(x)$ (`S3204`), and Steiner degree-drop capacity (`S3301(2)`).

2. **Master Reduction for $k = 3$ (`S0351` $\implies$ `S0023`):**
   On $\mathrm{Ov}_3(H_{\ge 1})$ at $R = 0$ ($\alpha = (3\delta_0/M)^{1/3}$), Theorem 2.1 (`S3300`) eliminates both Regime I ($\mathrm{Ov}_3^{\mathrm{cone}}$) and Regime II ($\mathrm{Ov}_3^{\mathrm{shift}}$) whenever $s_0(W_l) \le \lfloor \alpha n \rfloor$ (while any piece with $s_0(W_l) > \lfloor \alpha n \rfloor$ triggers an exact Dicke self-reduction or origin-avoiding drop-out step), confining the remaining overlap to the free-cone-free distance-$\ge 4$ hull quotient code locus (`S3145`, `S3205`) with local dimension $u \in \{0, 1\}$.

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 5, Theorem 5.1.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: compound bundle; S3204/S3205 cited for content they lack
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: sound part is S3649 at $k\in\{3,5\}$; rests on S3090, S3092 (R15), S3205 (R20), S3187 (R19).
