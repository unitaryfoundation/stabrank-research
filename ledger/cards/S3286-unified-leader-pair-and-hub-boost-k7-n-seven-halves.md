---
id: S3286
kind: theorem
status: refuted
referees: []
title: Unified Leader-Pair and Hub-Absorption Boost to chi(D^n_7) = Omega(n^(7/2) / (log n)^(3/2))
tags:
  - dicke-state
  - stabilizer-rank
  - leader-pair-absorption
  - hub-absorption
  - k5
  - k7
uses:
  - S2140
  - S2803
  - S3000
  - S3001
  - S3003
  - S3004
  - S3005
  - S3025
  - S3090
  - S3106
  - S3282
  - S3284
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S3644
statement_sha: 664640ecf01c74bb
---

# S3286: Unified Leader-Pair and Hub-Absorption Boost to $\chi(D^n_7) = \Omega_\delta(n^{7/2}/(\log n)^{3/2})$

## Statement

Let $k \in \{5, 7\}$ (so $v_3(k) = 0$ and $\lfloor k/2 \rfloor = (k-1)/2 \in \{2, 3\}$). Let $\mathcal{P}_{\mathrm{non\text{-}hub}}^{\mathrm{hi}}(H) := \bigl\{\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2} : \dim A_{12} > d_2^* \text{ and } A_{12} \notin \mathcal{P}_{\mathrm{hub}}\bigr\}$ be the family of non-hub-regular high-dimension deep pairs, and let $\mathcal{R}_{\mathrm{non\text{-}hub}}^{(3)}(H)$ denote the residual union of surviving ambient-low $\delta \le 2$ 3-cell slices $\Omega_{T, a}^\circ \subseteq U_{\le T_*^{(3)}+2}(A_{12})$ whose leader pair $\{l_1, l_2\}$ lies in $\mathcal{P}_{\mathrm{non\text{-}hub}}^{\mathrm{hi}}(H)$ and is not absorbed by low pair flats $\mathcal{P}_{\mathrm{lo}}^{\max}$ (`S2803(1)`) or hub-regular pairs $\mathcal{P}_{\mathrm{hub}}$ (`S3004`, `S3025(1)`).

Suppose there exists $\delta \in (0, 1]$ such that for every hyperplane family $H$ of size $M$ in $\mathbb{R}^n$,
$$\bigl|\mathcal{R}_{\mathrm{non\text{-}hub}}^{(3)}(H) \cup \mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr| \le (1 - \delta)\binom{n}{k} + O\bigl(M^2 (\log n)^{(k-1)/2}\bigr).$$
Then:
1. At $k = 7$, the weight-7 Dicke state $D^n_7$ satisfies
   $$\chi(D^n_7) = \Omega_\delta\!\left(\frac{n^{7/2}}{(\log n)^{3/2}}\right) \quad \left(\text{and in fact } \Omega_\delta\!\left(\frac{n^{7/2}}{(\log n)^{3/4}}\right)\right) = \omega(n^{3.49}),$$
   sharpening `S3106` both by restricting the leader-pair condition to non-hub-regular high pairs $\mathcal{P}_{\mathrm{non\text{-}hub}}^{\mathrm{hi}}(H)$ and by improving the logarithmic factor via $D_7(d_2^*) = \Theta((\log n)^3)$ (`S2140`).
2. At $k = 5$, the weight-5 Dicke state $D^n_5$ satisfies
   $$\chi(D^n_5) = \Omega_\delta\!\left(\frac{n^{5/2}}{\log n}\right) \quad \left(\text{and in fact } \Omega_\delta\!\left(\frac{n^{5/2}}{(\log n)^{1/2}}\right)\right) = \omega(n^{2.49}).$$

## Proof Sketch

Synthesizes `S3000`, `S3001(2)`, `S3003`, `S3004`, `S3005`, `S3025(1)`, `S3090`, `S3106`, and `S3284`. Low pairs and 2-cells cost at most $(M + \binom{M}{2}) D_k(d_2^*) = O(M^2 (\log n)^{(k-1)/2})$ (`S2140`), while ambient-high 3-cells and $\delta \ge 3$ 3-cells vanish at zero cost. Balancing $M^2 (\log n)^{(k-1)/2} \gtrsim \delta n^k$ yields the stated bounds. See Theorem 6.2 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): omits the cubic hub-pair and low-triple costs S3284 itself charges; $(\log n)^{3/4}$ is an arithmetic error

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-0203-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: cubic costs moved into the remainder, $k=5$ reduces to S0045, $k=7$ clause dropped as useless, rates lose the false $D_k$.
