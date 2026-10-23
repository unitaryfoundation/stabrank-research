# Referee Updates for Route 22 (`S2100`–`S2110`) and Related Cards

Per the Round 30 rules, `ledger/` was not modified directly. When merging `attacks/round30-structure/cards-30/`, apply the following referee verdicts, status promotions, and History updates from `attacks/round30-structure/30-referee22-acell-pipeline.md`:

---

## 1. `S2100` (`ledger/cards/S2100-cell-decoupling-boolean-moebius-inversion.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2161, S2162, S2163, S2260`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.1): Boolean Moebius inversion on the intervals [{l}, T] inside I(B), downward closure of nonempty intersections, exact pointwise evaluation at x in Omega_{T(x)}, reverse inequality by restriction to Omega_U, column/row reduction to nonsingular rho_T x rho_T submatrices, and the mu_4 / real invariant-factor and Hadamard bounds s(rho), s_R(rho) checked line-by-line. Status set to refereed.`

## 2. `S2101` (`ledger/cards/S2101-relative-enlargement-composition-and-flat-cell-splitting.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2161, S2162, S2163, S2260, S2261`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.2): monotonicity and subadditivity of r(V, W), pairwise disjointness of flat cells Omega_T = A_T and their disjointness from non-flat exact regions, integrality of t 1_{A_T} in L_{V_T}, maximality of |T| = mu cells (forcing |T| <= mu - 1 on non-flat cells), and the unconditional proof of S1908 for mu <= 4 general and mu <= 6 real checked line-by-line. Note: the single-flat cases at mu = 5 (general) and mu = 7 (real) isolated in (iii) are subsequently proved in S2161 and S2162. Status set to refereed.`

## 3. `S2102` (`ledger/cards/S2102-truncated-cell-closure-and-deep-web-pruning.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2161, S2162, S2163, S2260, S2262, S2263`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.3): downward closure of I_{<= mu}(B), exactness of the truncated Moebius sum g_{<= mu} outside H_mu(B) (since |T(x)| <= mu implies every T <= T(x) lies in I_{<= mu}(B)), absorption of the integral residual on H_mu(B) into Delta(H_mu(B)), and the shallow/deep split t = t_sh + t_W in (b) checked line-by-line. Unified with S2163, S2161, S2162 in S2260. Status set to refereed.`

## 4. `S2103` (`ledger/cards/S2103-affine-split-real-phase-cell-closure.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2162, S2163, S2260, S2261`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.4): disjoint partition A_l = A_{l,0} sqcup A_{l,1} along the affine imaginary exponent lambda_l, preservation of pointwise multiplicity at every x, count <= 2^{|T|} of affine-refined cells F_{T,a}, real Smith bound s_R(mu) up to mu = 6, and tensor-product composition via S1901 checked line-by-line. Subsequently sharpened in S2261 to r(V, V^acell) <= 4 < 2 log_2 6 at mu = 6 (giving C_0 = 2 for all mu_0 <= 6 at dim <= M^{3 mu_0}) and r(V, V^acell) <= 6 at mu = 7. Status set to refereed.`

## 5. `S2104` (`ledger/cards/S2104-cell-closure-layer-multiplicity-bound-k-over-2.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2144, S2145, S2260, S2263`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): application of S2102(b) to 1_{Lambda_k} combined with S0620 and S1620 at depth bar_e(mu), exclusion of mu = 0 for 0 < epsilon < k - 2, and the asymptotic derivation mu >= k/(2 + epsilon) - o(1) (including the k = 5, mu = 2 corollary) checked line-by-line. Upgraded with bar_e_acell(mu) <= s_R(mu) and bar_e(5) = 5 in S2263. Status set to refereed.`

## 6. `S2105` (`ledger/cards/S2105-Conj-bounded-deep-multiplicity-at-k-gt-2mu0.md`)
- **Verdict:** `Correct (well-posed conjecture)`
- **Status update:** stays `stated`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2149, S2260, S2263`
- **Append to `## History`:**
  - `2026-10-14 checked by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): well-posed (M = chi(D^n_k) ensures linear independence of pieces and well-definedness of v_varpi(b_l); existential quantification over rank-attaining decompositions avoids basis-dependence ambiguities). Stays stated.`

## 7. `S2106` (`ledger/cards/S2106-bounded-deep-multiplicity-k-gt-2mu0-implies-goal.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2146, S2150, S2263`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): algebraic derivation from S2104 under S2105 at k >= max(3, 2 mu_0 + 1), absorption of polylogarithmic factors by the 2/(3 mu_0) exponent margin, and reduction to S0622 and S0023 via S0623 checked; assumes/concludes dependency hygiene verified. Status set to refereed.`

## 8. `S2107` (`ledger/cards/S2107-Conj-single-flat-log-law-L1.md`)
- **Verdict:** `Correct (well-posed conjecture)`
- **Status update:** stays `stated`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2160, S2161, S2162, S2164, S2261, S2262`
- **Append to `## History`:**
  - `2026-10-14 checked by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): well-posed single-flat log law (L1), necessary for S1908. Note: the first open cases listed in Description are now settled in round 30 route 25 — M = 5 with general mu_4 phases is proved in S2161 (a_max <= 4 < 2 log_2 5), and M = 6, 7 with real phases are proved in S2162 (a_max <= 4 at M = 6 and a_max <= 6 = 2 ceil(log_2 7) at M = 7). Thus S2107 is now proved unconditionally for all M <= 5 (general mu_4) and all M <= 7 (real). Stays stated for general M.`

## 9. `S2108` (`ledger/cards/S2108-Conj-local-nonflat-cell-smith-log-law-L2.md`)
- **Verdict:** `Correct (well-posed conjecture)`
- **Status update:** stays `stated`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2161, S2162, S2163, S2165, S2260, S2262`
- **Append to `## History`:**
  - `2026-10-14 checked by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): well-posed non-flat exact-region bound (L2). Note: route 25 (S2165) subsequently proved S2108 at |T| = 5 (mu = 6, general mu_4) whenever Omega_T contains an unpunctured rank-preserving subflat, and for all odd |T| (including |T| = 5 at mu = 6 and |T| = 7 at mu = 8) whenever a separating character subflat F <= A_T is punctured in at most one point. Stays stated in general.`

## 10. `S2109` (`ledger/cards/S2109-local-laws-S2107-and-S2108-imply-cell-closure-S1908.md`)
- **Verdict:** `Correct`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2161, S2162, S2163, S2260, S2261`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): immediate from S2101(ii), with the converse S1908 => S2107 holding on single-flat spans where V^cell = V and mu = M; assumes/concludes dependency hygiene verified. Status set to refereed.`

## 11. `S2110` (`ledger/cards/S2110-end-to-end-cell-closure-pipeline-and-tower-multiplicity.md`)
- **Verdict:** `Correct (with minor note on (c) for mu >= 14)`
- **Status update:** `status: refereed`
- **Add to `referees:`** `[attacks/round30-structure/30-referee22-acell-pipeline.md]`
- **Add to `related:`** `S2260, S2261, S2262, S2263`
- **Append to `## History`:**
  - `2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): (a) polynomial truncated cell count + S1908 => S0622 and S0023 via S2102(b), S0620, S1620, S0623 checked; (b) composition of V^cell with DL(P) via S0986(ii) checked; (c) r-independence of the cell-closure upper bound and the consequence mu >= m for large r under S1906 checked. Minor note on (c): the displayed upper bound (mu + 1)(2K + 2)^mu holds verbatim for e = min(s_R(mu), bar_e(mu)) (which equals min(2 mu, s_R(mu), bar_e(mu)) for all 1 <= mu <= 13), while for mu >= 14 where e = 2 mu < s_R(mu) invokes S1902 the r-free upper bound is (5(K + 1))^mu (or (4K + 1)^mu by S2262(3)); both are completely independent of r and n, so the large-r conclusions mu >= m and mu >= 2^{m-1} + 1 under S1908 are unaffected. Furthermore, S2263(2) sharpens the small-m bounds of (c) from mu >= 6 to mu >= 7 at m = 3 and from mu >= 7 to mu >= 8 at m = 4. Status set to refereed.`
