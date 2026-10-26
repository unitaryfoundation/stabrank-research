# Referee Updates for Route 24 (`S2140`–`S2150`) & New Cards (`S2240`–`S2244`)

Refereed by **Agent 29** (`attacks/round30-structure/29-referee-24-layer-protrusion.md`).

## 1. Recommended Status Updates for `S2140`–`S2150`

- **`S2140`** (`S2140_flat_layer_protrusion_bound.md`):
  - **Verdict:** `Correct`
  - **Action:** Promote `status: proved` $\to$ `status: refereed`.
- **`S2141`** (`S2141_flat_layer_degree_and_shadow_rigidity.md`):
  - **Verdict:** `Minor fix`
  - **Action:** Update `uses:` from `[S0052, S1901, S1920, S1921, S0621]` to `[S0047, S0052, S0065, S0820, S0821, S2140]`, fix the corresponding card numbers in Description, and specify $1\le k'\le k$ in Part 3. Then promote `status: proved` $\to$ `status: refereed`.
- **`S2142`** (`S2142_atom_polynomial_representation.md`):
  - **Verdict:** `Correct`
  - **Action:** Update `uses:` to `[S0420, S2101]` and promote `status: proved` $\to$ `status: refereed`.
- **`S2143`** (`S2143_single_cell_closure_and_linear_cut_barrier.md`):
  - **Verdict:** `Minor fix`
  - **Action:** Replace $-v_2(c_l)$ by $-v_\varpi(c_l)$ in $e_T = \min(\epsilon_T, \max_{l\in T}\max(0, -v_\varpi(c_l)))$ to match `S0052`, update `uses:` to `[S0047, S0052, S0065, S2102, S2141, S2142]`, and promote `status: proved` $\to$ `status: refereed`.
- **`S2144`** (`S2144_master_layer_cell_pruning_theorem.md`):
  - **Verdict:** `Gap` in Part (3) (Parts (1) and (2) are `Correct`).
  - **Action:** Change `status: proved` $\to$ `status: scoped`. Add scope note that Parts (1) and (2) are refereed and unconditional, while Part (3)'s downward induction requires either that all subflats $A_{T'}$ ($T'\supsetneq T$) have $\dim A_{T'}\le d_{\mathrm{cut}}$ or that $U_{\le d_{\mathrm{cut}}}$ includes the pairwise intersections $\bigcup_{l\ne l'}(A_l\cap A_{l'})$ (since outside-layer points $x\in(A_{T'}\setminus E_{\mathrm{sh}})\setminus\Lambda_k$ are not covered by the layer closure induction hypothesis).
- **`S2145`** (`S2145_unconditional_cell_closure_log_depth_s1908.md`):
  - **Verdict:** `Gap`
  - **Action:** Change `status: proved` $\to$ `status: scoped` (inherits the Part (3) gap of `S2144`; note that `S2104` is already unconditional for $\mu_0\le 4$ via `S2102` + `S0425` without `S1908`).
- **`S2146`** (`S2146_unconditional_bounded_overlap_reduction_s2106.md`):
  - **Verdict:** `Gap`
  - **Action:** Change `status: proved` $\to$ `status: scoped` (inherits the Part (3) gap of `S2144`; for $\mu_0=2$ and $\mu_0\le 4$, superseded by `S2243` and `S2244`).
- **`S2147`** (`S2147_codimension_pruning_ultra_high_deep_pieces.md`):
  - **Verdict:** `Gap`
  - **Action:** Change `status: proved` $\to$ `status: scoped` (or `superseded` by `S2240`). Section 4 (line 228) defines $E_{\mathrm{low}} = \operatorname{supp}(t_{\mathrm{low}})$ and applies `S0052` to bound $h_{E_{\mathrm{low}}}(k)$, which fails when $H_{\mathrm{sh}}\ne\emptyset$; Part (2) also invokes `S2144(3)`. Part (1) is repaired unconditionally off $U_{\le T_*}$ in `S2240`.
- **`S2148`** (`S2148_2adic_truncated_cell_closure_representation.md`):
  - **Verdict:** `Gap`
  - **Action:** Change `status: proved` $\to$ `status: superseded` (superseded by `S2243` and `S2244`, which prove an exact unconditional 2-adic pair-web replacement off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$ without `S2145` or the flawed $E_{\mathrm{low}}$).
- **`S2149`** (`S2149_bounded_high_deep_multiplicity_conjecture.md`):
  - **Verdict:** `Minor fix`
  - **Action:** Keep `kind: conjecture, status: open`, and replace $E_{\mathrm{low}}$ in the statement with the explicit low-dimension union $U_{\le T_*} = \bigcup_{\dim A_l\le T_*} A_l$ (with $T_* = a_N + \lceil 7k/2\rceil$).
- **`S2150`** (`S2150_high_deep_multiplicity_implies_goal.md`):
  - **Verdict:** `Minor fix`
  - **Action:** Update `uses:` to `[S0052, S2149, S2243, S2244]` (replacing `S2148` by `S2243`–`S2244` and noting $M \le n^{2+\epsilon}$ with $\epsilon < 1/2$ at $k=5$). Then promote `status: proved` $\to$ `status: refereed`.

## 2. New Cards Minted by Agent 29 (`S2240`–`S2244`)

- **`S2240`** (`S2240_ambient_congruence_and_deep_1cell_emptiness.md`): Ambient Congruence Law, Global Deep 1-Cell Emptiness Off $U_{\le T_*}$, and Protrusion Kraft Sum Rule (unconditionally repairs `S2147(1)`).
- **`S2241`** (`S2241_outside_layer_2cell_phase_locking_and_colevel_dichotomy.md`): Outside-Layer 2-Cell Phase-Ratio Locking, Mixed-Layer Valuation Cap $v_\varpi\in\{-1,-2\}$, and Deep 2-Cell Layer Confinement.
- **`S2242`** (`S2242_deep_2cell_single_atom_confinement_and_3overlap_forcing.md`): Deep 2-Cell Co-Level Locking, Single-Atom Confinement, and 3-Overlap Hyperplane/Quadric Forcing on Complement Atoms.
- **`S2243`** (`S2243_unconditional_2adic_pair_web_reduction_mu2.md`): Unconditional Exact 2-Adic Pair-Web Reduction at $\mu_0=2$ Off $U_{\le T_*}\cup\operatorname{Ov}_3(H_{\mathrm{deep}})$ (bypasses `S1908` and `S2144(3)` via empty 1-cells).
- **`S2244`** (`S2244_unconditional_repair_s2148_s2150_pair_slicing.md`): Unconditional Repair of `S2148` and `S2150` via Pair-Web Slicing (`\binom{n}{k} \le (M + \binom{|H_{\mathrm{deep}}|}{2})D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n)$).
