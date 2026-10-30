---
id: S3285
kind: theorem
status: refuted
referees: []
title: Pruned Non-Hub Reduction of S3103 Settling S0622 and S0023 at chi(D^n_7) = Omega(n^(7/3) / log n)
tags:
  - dicke-state
  - stabilizer-rank
  - superquadratic-bound
  - overlap-4
  - overlap-5
  - k7
uses: [S2140, S3104, S3282, S3283, S3284]
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S3643
statement_sha: 35ab59c6b40edc92
related: [S0023, S0622, S3103]
---

# S3285: Pruned Non-Hub Reduction of `S3103` Settling `S0622` and `S0023` at $\chi(D^n_7) = \Omega_\delta(n^{7/3}/\log n)$

## Statement

Suppose there exists a constant $\delta \in (0, 1]$ such that for every hyperplane family $H$ of size $M \le n^{7/3}/\log n$ in $\mathbb{R}^n$, the Pruned Non-Hub Stratified 4-Overlap / 5-Overlap Remainder $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$ defined in `S3284` (for either $e_{\mathrm{cut}} = 0$ or $e_{\mathrm{cut}} = 2$ with shallow hyperplanes absorbed) satisfies
$$\bigl|\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr| \le (1 - \delta)\binom{n}{7} + O\bigl(M^3 (\log n)^3\bigr).$$
Then:
1. Target Hypothesis `S3103` holds unconditionally at $k = 7$;
2. The weight-7 Dicke state $D^n_7$ satisfies the superquadratic stabilizer rank lower bound
   $$\chi(D^n_7) = \Omega_\delta\!\left(\frac{n^{7/3}}{\log n}\right) = \omega(n^{2.33}),$$
   sharpening `S3104` by a factor of $(\log n)^{4/3}$ via the exact antidiametric pairing degree $D_7(d) = \sum_{j=0}^3 \binom{7}{2j}\binom{d-7+j}{j} = \Theta(d^3)$ (`S2140`);
3. Both the Fixed-$k$ Superlinear Dicke Rank Conjecture (`S0622`) and the Global Project Goal (`S0023`: $\chi(D^n_k) = \omega(n^{1.99})$) hold unconditionally at $k = 7$.

## Proof Sketch

By `S2140`, $D_7(d_3^*) = \Theta((\log n)^3)$. Substituting the hypothesis into the Master Pruned Rank Inequality `S3284(3)` yields $\operatorname{rk}(R) + O(M^3 (\log n)^3) \ge \delta \binom{n}{7} = \Theta(\delta n^7)$, hence $\max(\operatorname{rk}(R), M) = \Omega_\delta(n^{7/3}/\log n)$. See Theorem 6.1 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): "S3103 holds" does not follow from a bound on a smaller pruned set; sharpening is the false $D_7$; hypothesis uncarded (needs `assumes`)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-0203-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: S3103 holds is dropped, rate is $(\log n)^{7/3}$, hypothesis is now the Hilbert-count conjecture S3642, reaching S0622 by S3643, not S3103.
