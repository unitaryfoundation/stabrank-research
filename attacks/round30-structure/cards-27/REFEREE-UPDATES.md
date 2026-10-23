# Referee Updates for Route 23 Cards (`S2120`–`S2131`, `S1063`, `S1222`, `S0925`)

**Referee Report:** `attacks/round30-structure/27-referee23-poset-01-depth.md` (§1)
**Date:** 2026-10-14

All 12 cards `S2120`–`S2131` from Route 23 (`attacks/round30-structure/23-cell-01-rank.md`) pass mathematical refereeing and may be promoted from `status: proved` to `status: refereed` with `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`, subject to the frontmatter `uses:` and `Description` hygiene updates listed below (none of which touch `## Statement` or `statement_sha`).

---

## 1. Per-Card Verdicts and Frontmatter / Description Updates

### `S2120` (`S2120-cell-closure-exact-decomposition.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0100, S2100]` (replace `S1901`, which is the tensor-product lattice card; `S2100` is the cell-closure card).
  - `related: [S1901, S1902, S1903, S1908]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.1): Boolean Mobius inversion identity and direct-sum decomposition over disjoint realised cells verified; uses updated from S1901 to [S0100, S2100]. Status set to refereed.`

### `S2121` (`S2121-private-cell-rigidity.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S2100]` (move `S0663, S1040, S1901` to `related:`).
- **Notes / Description append:**
  - Note that in item 2 of the Statement, the local phase parameterization means $\tau_l(x) = \kappa_l i^{\lambda_l(x)}(-1)^{q_l(x)}$ (`23-cell-01-rank.md` line 62), so squaring $\tau_l(x) = 1$ on $C_{\{l\}}$ gives $(-1)^{\lambda_l(x)} = \kappa_l^{-2}$ constant on $C_{\{l\}}$, hence $\lambda_l$ is constant on $\mathrm{aff}_{\mathbb{F}_2}(C_{\{l\}})$.
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.2): unit pinning b_l in mu_4, affine hull constancy of lambda_l, and Reed-Muller >3/4 density threshold verified. Status set to refereed.`

### `S2122` (`S2122-two-way-cell-classification.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S2100]` (move `S0663, S1040, S1901` to `related:`).
- **Notes / Description append:**
  - Clarification on (2a): as proved in `23-cell-01-rank.md` Theorem 1.3(2a) (line 83 and line 100), on $C_T^{(1)} = O_T$ one has $(\tau_1(x), \tau_2(x)) = (1, 1)$ ($\omega(x) = 1$), while on $C_T^{(0)} = Z_T$ one has $\tau_2(x) = -\tau_1(x)$ ($\omega(x) = -1$ constant on $Z_T$, whereas $\tau_1(x) \in \mu_4$ itself may vary across $Z_T$).
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.3): rank-1 (cancellation and constant-sum) and rank-2 (depth-2 sieve, depth-1 Gaussian split, depth-0 unit pair) cases verified; clarification on (2a) phase variation on Z_T added to Notes. Status set to refereed.`

### `S2123` (`S2123-k-way-cell-cramer-bound.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S0420, S2100]` (move `S1040, S1901` to `related:`).
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.4): Cramer row-subtraction bound on the 0/1 target column verified. Status set to refereed.`

### `S2124` (`S2124-pinned-piece-theorem.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0100, S0420, S2100, S2120]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.5): exact glue sequence and local kernel support pinning verified. Status set to refereed.`

### `S2125` (`S2125-saturated-local-kernel-theorem.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0100, S0164, S0165, S2100, S2120, S2124]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.5): saturation of ker_R(N_T) and mod varpi^{Delta e} congruence verified. Status set to refereed.`

### `S2126` (`S2126-universal-bridge-forest-gluing.md`)
- **Verdict:** **Correct (Minor fix to Notes/Description)** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S0921, S1060, S2122, S2124]`
  - `related: [S0663, S0920, S0925, S1221, S2127, S2129, S2200, S2201, S2202, S2203]`
- **Notes / Description append:**
  - Reconcile the two coordinate-free bridge-forest presentations: Definition 2.3a and Theorem 2.3 of `23-cell-01-rank.md` use pairwise disjoint block flats $\{B_p\}_{p \in V(\mathcal{F})}$, disjoint child footprints $F_b \subseteq B_p$ ($b \in \mathrm{ch}(p)$) with $B_b = F_b + c_b$, and bridge states $s^{\mathrm{br}}_b = \alpha_b \mathbf{1}_{F_b} + \gamma_b \mathbf{1}_{B_b}$ on $S_b = F_b \sqcup B_b$ (allowing arbitrary number of children and arbitrary codimension of $F_b \subseteq B_p$, unified in `S2200`), whereas the Statement of `S2126` writes the single-child/half-flat form where $B_{F_b}$ is supported on $N_p \sqcup F_b$. In Case B of item 1, when $t|_{N_p} \equiv 0$, $t|_{N_p} \equiv n_p = 0 \in \{0,1\}$ is already constant on $N_p$, and cell-constancy on $F_b$ is guaranteed directly by `S2124` (`23-cell-01-rank.md` Theorem 2.3(2)) whenever $-v_\varpi(x_b) > 2$ and $N_p \ne \emptyset$.
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.6): forced cell-constancy dichotomy and universal 0/1 edge-gluing identity verified in both the disjoint-block model (Def 2.3a of route file, S2200) and the half-flat model. Status set to refereed.`

### `S2127` (`S2127-truncated-spine-edge-theorem.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S0562, S0920, S0921, S0923, S1060]`
  - `related: [S0925, S1063, S1221, S1222, S2126, S2128, S2129, S2131, S2202]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.7): basis partition W_{<= k0} cup W_{> k0}, vanishing of t_{> k0} on levels < k0 and on N_p x {k0}, edge gluing on levels <= k0, and single-child flatness of Z_p for k0 < L verified. Status set to refereed.`

### `S2128` (`S2128-fan-chains-never-attain-rank.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S0920, S1062, S2127]`
- **Notes / Description append:**
  - Note that for the two-strand spine fan chains of `S1063` ($\beta_0 = 2$ or $\beta_0 = 1, \beta_1 = \dots = \beta_{L-1} = 2$ with affine or quarter steps at internal levels), applying `S2127` at $k_0 = L - 1$ gives $\beta^{\mathrm{nf}}_{L-1} = 0$ and $\chi(t) \le M - (2L - 3) \le M - 1 < M$ for all $L \ge 2$ (`23-cell-01-rank.md` Corollary 2.6, line 248), and at $k_0 = L - 2$ gives $\beta^{\mathrm{br}}_{L-2} = 0$ for arbitrary internal quadratics whenever $L \ge 2$ (single-strand) or $L \ge 3$ (two-strand).
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.7): both single-strand and two-strand spine fan bounds verified for all L >= 2 and s >= 1. Status set to refereed.`

### `S2129` (`S2129-same-mode-chain-log-depth-bound.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0001, S0100, S0920, S0923, S2127]`
  - `related: [S0627, S0925, S1063, S1221, S1222, S2126, S2128, S2131, S2203]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.7): inductive doubling S_{k0} >= 2^{k0} beta_0 from S2127 across all cut levels 1 <= k0 <= L' and bound e^{min}(V,t) <= 2(L'+1) <= 2 log_2 M verified. Status set to refereed.`

### `S2130` (`S2130-carry-cell-interface-localization.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0100, S0164, S0165, S2100, S2120, S2122, S2124]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.8): dual representation of c_j, vanishing of local cell exponent on pure-W_j cells for j < e - e_loc, and interface intersection law verified. Status set to refereed.`

### `S2131` (`S2131-valuation-prefixes-in-truncated-spines.md`)
- **Verdict:** **Correct** (`status: refereed`).
- **Frontmatter update:**
  - `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`
  - `uses: [S0100, S0164, S0165, S0920, S0923, S2127]`
- **History append:**
  - `- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.8): level valuation bound -v(b_l) <= 2(L - k + 1), inclusion W_{e-2r-1} subseteq W_{<= L-r}, and carry rank bound verified. Status set to refereed.`
