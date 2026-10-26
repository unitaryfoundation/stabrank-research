# Round 31 (Branch `argon`) — Sinha–Lovitz Integration & Super-Quadratic Lower Bound via Dicke States

## Objective
1. **Integrate Sinha–Lovitz (`literature/2610.06819v1.pdf`)** into the codebase (`LITERATURE.md`, `ledger/cards/`, `writeup/qup2.tex`):
   - State Rank–Extent bound $\xi(|v\rangle) \le (2k)^{4r}(2^{\lfloor k/r\rfloor+1}-1)\||v\rangle\|^2 \le 2^{12\sqrt{k\log_2(2k)}}\||v\rangle\|^2$ (Thm 1.1 / Thm 3.5 / Cor 3.6).
   - Clifford Rank–Norm & Stable-Rank Uncertainty bound $\Lambda_C(A)^2 \le 2^{12\sqrt{k\log_2(2k)}} 2^{-n}\|A\|_F^2$ and $\mathrm{sr}(A) \ge 2^n / \mathcal{B}(k)$ (Thm 1.2 / Thm 4.7 / Thm 5.2 / Cor 5.4).
   - Unconditional $\Omega(n^2/\log n)$ stabilizer rank and approximate stabilizer rank lower bounds for $\mathrm{MOD}_3$ and its Fourier transform (`S1702` + Sinha–Lovitz Cor 6.4/6.5).
   - Diagonal-Clifford simultaneous full-support reduction $F = H^{\otimes n}D$ ($\mathbb{E}_D[2^{t(H^{\otimes n}D|s\rangle)}] = 2 - 2^{t(s)-n} < 2$), replacing random full Cliffords in Sinha–Lovitz Prop B.1 / Thm B.2 with diagonal Cliffords and connecting to `S2107`.
2. **Attack a Super-Quadratic Lower Bound via Dicke States ($\chi(D^n_k) \ge n^{2+\epsilon}$, `S0045` / `S0622` $\implies$ `S0023`)** by combining:
   - Sinha–Lovitz's code merging (Lemmas 3.1–3.3) and Pauli block elimination (Lemma 3.4),
   - Our Round 30 outside-layer vanishing & pair-web reduction (`S2240`–`S2244`), $V^{\mathrm{acell}}$ pipeline (`S2260`–`S2263`), and $0/1$ depth & holonomy machinery (`S2200`–`S2206`),
   - Repairing the high-deep multiplicity bound `S2149` / `S2144(3)` and testing telescoping code-complement block elimination on $\mathbf{1}_{\Lambda_k}$.

---

## Strict Ledger & Multi-Agent Rules
- **DO NOT edit any file inside `ledger/` directly** and **DO NOT run `ledger/build.py`**.
- Write your full technical report to `attacks/round31-argon/NN-<slug>.md`.
- Write any proposed ledger cards as individual `.md` files inside `attacks/round31-argon/cards-NN/S2xxx-<slug>.md` using your assigned ID block (`S2300`–`S2619`).
- Card frontmatter rules (`ledger/README.md`):
  - `kind`: ONLY `definition`, `lemma`, `proposition`, `theorem`, `computation`, `conjecture`, `question` (NEVER `corollary`).
  - `status`: `stated`, `proved`, `refereed`, `refuted`, `open`, `deprecated`.
  - `priority`: ONLY `goal`, `high`, `normal`, `parked`, `archived` (NEVER `low`).
  - All `depends_on` IDs must exist in `ledger/cards/` or inside your own `cards-NN/` block.
- If running Python scripts, ALWAYS use `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 ...` per `scripts/README-MEMORY.md`.

---

## 16-Agent Allocation Table

| Agent | ID Block | Route File | Focus |
|---|---|---|---|
| 01 | `S2300–S2319` | `01-sinha-lovitz-mod3-lit.md` | Card Sinha–Lovitz Thm 3.5/4.7/5.2, prove $\mathrm{MOD}_3$ $\Omega(n^2/\log n)$ corollary via `S1702`, draft `LITERATURE.md` & `qup2.tex` updates |
| 02 | `S2320–S2339` | `02-diagonal-clifford-full-support.md` | Prove $F = H^{\otimes n}D$ diagonal-Clifford simultaneous full-support reduction ($\mathbb{E}_D 2^{t_i} < 2$) & link to `S2107` / `S0685` / `S1485` |
| 03 | `S2340–S2359` | `03-dicke-code-merging-multiplicity.md` | Combine `S2240` Kraft overlap law with Sinha–Lovitz Lem 3.2–3.3 code merging on $H_{\mathrm{deep}}$ to attack `S2149` ($\mu_0$ multiplicity on $\Lambda_k$) |
| 04 | `S2360–S2379` | `04-telescoping-block-elimination-dicke.md` | Telescoping Pauli/flat block elimination $I - P_{\mathcal{C}} = \sum_{j=1}^m (\prod_{i<j} P_{g_i}) Q_{g_j}$ on $\mathbf{1}_{\Lambda_k}$ (`S0745` / `S0712` / `S0543`) |
| 05 | `S2380–S2399` | `05-qup2-warning-sigma-clustering.md` | Synthesize `writeup/qup2.tex` Warning fibre bound & $\Sigma$-bias clustering with Sinha–Lovitz to sharpen code merging & QUP bounds |
| 06 | `S2400–S2419` | `06-outside-layer-3cell-protrusion.md` | Push `S2242`–`S2244` from $\mu_0=2$ to $\mu_0=3,4$ by analyzing $\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ via outside-layer vanishing on $A_T \setminus \Lambda_k$ |
| 07 | `S2420–S2439` | `07-repair-s2144-outside-layer-carry.md` | Repair `S2144(3)` downward-induction gap (`29-referee-24`) using direct outside-layer vanishing $(A_T \setminus \Lambda_k) \setminus U_{\le T_*}$ |
| 08 | `S2440–S2459` | `08-dicke-extent-subcube-projections.md` | Boost rank-extent on $|D^n_k\rangle$ via weight-shifted projections, $T$-gate transfer (`S0042`/`S0043`), and asymmetric product probes |
| 09 | `S2460–S2479` | `09-single-flat-l1-code-merging.md` | Attack `S2107` (L1 single-flat log law) for $\mu_4$ $M=6$ and general $M$ via Sinha–Lovitz code-overlap dichotomy & `S2262` |
| 10 | `S2480–S2499` | `10-punctured-cell-l2-kraft.md` | Attack `S2108` (L2 punctured cell law) by combining `S2220` subflat-puncture theorem with `S2240` Kraft codimension bounds |
| 11 | `S2500–S2519` | `11-loopy-hypergraph-01-depth.md` | Extend `S2204`–`S2206` cycle holonomy to 3-way cells & block elimination for the $0/1$ depth law `S0925` ($e^{\min}(V,t) \le C\log_2 M$) |
| 12 | `S2520–S2539` | `12-approx-degree-feature-clustering.md` | Attack `S1425` ($\deg_\epsilon(f) \le C\chi(f)^\beta$) by applying Sinha–Lovitz clustering directly to $\mathbb{F}_2$-polynomial features $(\mathbf{1}_{A_i}, \ell_i, q_i)$ |
| 13 | `S2540–S2559` | `13-dicke-k2-k3-outside-protrusion.md` | Attack `S0338` ($c^*_2>0$), `S0351` ($c^*_3>0$), `S1125` ($\chi(D^n_2) \ge n^{1+\epsilon}$) via massive outside-layer protrusion $2^d - \binom{d}{\le 2}$ |
| 14 | `S2560–S2579` | `14-extremal-flats-krawtchouk-fanout.md` | Krawtchouk/fanout stability of high-dim flats $A_l$ with large $|A_l \cap \Lambda_k|$ (`S2140`/`S2240`) to bound $> \mu_0$ overlaps on $\Lambda_k$ (`S2149`) |
| 15 | `S2580–S2599` | `15-referee-round30-waves22-31.md` | Audit & prepare exact patches for Round 30 Wave 22–31 cards (`S2120`–`S2283`) and referee updates from `cards-27`/`cards-30` |
| 16 | `S2600–S2619` | `16-computational-audit-dicke-sl.md` | Capped computational experiments (`scripts/run_capped.py`) testing $H^{\otimes n}D$ full-support reduction, Sinha–Lovitz code merging, and $H_{\mathrm{deep}}$ overlap structure on $\Lambda_k$ for small $n$ |


---

## Wave 2 (16-Agent Attack on Fixed-$k$ Super-Quadratic Dicke Lower Bound, `S2620–S2939`)

### Core Target
Prove $\chi(D^n_k) \ge n^{2+\epsilon}$ for **fixed $k \ge 3$** (specifically $k = 3$ and $k = 5$), which implies $\chi(T^{\otimes n}) = \Omega(n^{2+\epsilon})$ via `S0302`–`S0303` / `S0623` $\implies$ `S0023`.
By `S2346` (Component-Collapsed Deep-Pair Elimination Theorem), for every fixed $k \ge 3$ with $T_* = a_2 - 1 + \lceil 5k/2\rceil = O(k\log n)$ and $e_{\mathrm{sh}} = 0$, we have the **unconditional exact inequality**:
$$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) + D_{k-1}(n).$$
More generally, by `S2422(2)` (at $e_{\mathrm{sh}} = 0$, where $H_{\mathrm{deep}} = H_{>0}$), on every flat-closed cell $T$ with $|T| \le \mu_0$ and $\dim A_T > d_{\mathrm{cut}}(|T|) = O_{\mu_0, k}(\log n)$, we have $g_T^H \equiv 0$ on $100\%$ of $A_T$, so $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$!
Every Wave 2 agent must focus strictly on **fixed $k$** ($k \in \{2, 3, 4, 5, 7\}$) and the elimination/bounding of $h_{\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$ and $h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k)$.

### Wave 2 Strict Card Frontmatter Rules
- Use `uses: [...]` (NEVER `depends_on:`).
- Do NOT put any `open` or `deprecated` card in `uses:` — put `open` cards in `related: [...]`.
- Include `proofs: [attacks/round31-argon/NN-<slug>.md]` and `created: 2026-10-22`.
- Never use `$` in `title:`.

| Agent | ID Block | Route File | Focus |
|---|---|---|---|
| 17 | `S2620–S2639` | `17-s2422-zero-vanishing-lowdim-cells.md` | Exploit `S2422(2)` outside-layer zero-vanishing ($g_T^H \equiv 0$ for $\dim A_T > d_{\mathrm{cut}}(|T|)$) and bound low-dim cells $\dim A_T \le d_{\mathrm{cut}}$ via `S2420` $D_k(d_{\mathrm{cut}}) = O(\log^k n)$ + Kraft codimension drop |
| 18 | `S2640–S2659` | `18-iterated-component-collapse-3cells.md` | Extend `S2342`–`S2343` component-collapse reparametrization from 2-cells to deep 3-cells (`S2401`–`S2403`) at $k=3, 5$ without $\binom{M}{3}$ blowup |
| 19 | `S2660–S2679` | `19-top-shell-valuation-induction.md` | Valuation-stratified top-shell induction on $H_{\max} = \{l : -v_\varpi(c_l) = E_{\max}\}$ using `S2400` + `S2506` (odd $|T \cap H_{\max}| \in \{1, 3, 5\}$ empty off $U_{\le T_*}$!) |
| 20 | `S2680–S2699` | `20-top-shell-4overlap-parity-hyperplane.md` | Exploit emptiness of $|T \cap H_{\max}| = 3$ on the top valuation shell $H_{\max}$: component collapse on $H_{\max}$ leaves only $\mathrm{Ov}_4(H_{\max})$ and lower-shell intersections; prune via `S2404` |
| 21 | `S2700–S2719` | `21-column-class-meet-3way-k3.md` | Apply `S2560`–`S2562` 3-part flat decomposition ($C_0(A), \mathcal{P}(A), d_{\mathrm{code}}(A)$) to 3-way intersections $A_{123} = A_{l_1}\cap A_{l_2}\cap A_{l_3}$ at $k=3$ (`S0351`) |
| 22 | `S2720–S2739` | `22-origin-containing-vs-avoiding-dichotomy.md` | Exploit the $0 \in A_l$ vs $0 \notin A_l$ dichotomy in `S2562`: flats with $0 \notin A_l$ lose the leading $\binom{s_0}{k}$ term, while all flats with $0 \in A_l$ share the common outside-layer point $x = 0 \notin \Lambda_k$ |
| 23 | `S2740–S2759` | `23-lower-weight-shells-pinning.md` | Weight-0, Weight-1 ($\Lambda_1$), and Weight-2 ($\Lambda_2$) outside-layer pinning of free cones $\mathbb{F}_2^{C_0(A_l)}$ for high flats meeting $\Lambda_3$ and $\Lambda_5$ |
| 24 | `S2760–S2779` | `24-swap-pair-subcube-protrusion.md` | Exploit `S2568` + `S2362` even-swap parity subcubes $x_0 + \mathrm{Even}(C_v)$ protruding into $\Lambda_{k+2}$ and $X_i X_j$ invariance to bound swap-heavy flat overlaps on $\Lambda_k$ |
| 25 | `S2780–S2799` | `25-local-sl-punctured-kraft-slicing.md` | Combine `S2545` local single-flat Sinha–Lovitz bound with `S2480`–`S2483` punctured-flat slicing on $A_T \setminus \Lambda_k$ for fixed $k$ |
| 26 | `S2800–S2819` | `26-point-anchored-hyperplane-ov3.md` | Apply `S2483`–`S2484` point-anchored hyperplane-coset elimination and Multiplicity-Kraft rule directly to $\mathrm{Ov}_3(H_{\mathrm{deep}})$ on $\Lambda_k$ |
| 27 | `S2820–S2839` | `27-layer-hull-compression-k2-k3.md` | Layer-hull compression $A_l^{(k)} = \mathrm{aff}(A_l \cap \Lambda_k)$ (`S2540`–`S2544`) applied to $H_{\mathrm{deep}}$ at $k=2$ (`S0338`) and $k=3$ (`S0351`) |
| 28 | `S2840–S2859` | `28-affine-plane-3point-protrusion-k3-k5.md` | Extend `S2542` 3-point affine-plane protrusion ($y = x_1 + x_2 + x_3 \in A_T \setminus \Lambda_k$) to odd $k = 3, 5$ to force outside-layer points inside dense cells $C_T^{\mathrm{deep}}$ |
| 29 | `S2860–S2879` | `29-quadric-atom-bent-cover-obstruction.md` | Symplectic/bilinear phase rank on deep intersections (`S2340`–`S2341`, `S2402`): prove that $A_{l_3}$ cannot cover a non-flat quadric complement $A_{12} \setminus Q_{12}(\zeta_{12})$ when $r_{12} > 0$ |
| 30 | `S2880–S2899` | `30-telescoping-coset-hub-elimination.md` | Telescoping coset decision tree (`S2363` + `S2525` + `S0543`) eliminating heavy intersection hubs $A_*$ on $\Lambda_k$ with zero 2-adic dilution |
| 31 | `S2900–S2919` | `31-single-flat-l1-m7-m8-s2108.md` | Push `S2107` mod-2 fibre real-rank reduction (`S2462`–`S2466`) from $M=6$ to $M=7, 8$ (`S2221` $\mathrm{PG}(2,2)$) and combine with `S2485` for `S2108` |
| 32 | `S2920–S2939` | `32-computational-wave2-dicke-ov3.md` | Capped computational suite (`scripts/round31_wave2_dicke_ov3.py`) testing top-shell parity ($|T \cap H_{\max}| \in 2\mathbb{Z}$), component collapse, 3-point protrusion, and quadric-atom cover on $n=6..9, k=2,3$ |


---

## Wave 3 (16-Agent Synthesis & Attack on $\mathrm{Ov}_3 / \mathrm{Ov}_4$ Cascade for Fixed $k = 3, 5, 7$, `S2940–S3259`)

### Objective
Chain together the six Wave 2 breakthroughs:
1. **Valuation-Free Relative-Phase Degree $\le 3(|T|-1)$ & Hybrid Sinha–Lovitz Support (`S2620`–`S2624`, `S2781`–`S2783`, `S2882`, `S2920`)**;
2. **Universal Codimension-$\ge 2$ Hull Puncture Immunity (`S2842`, `S2801`) & Zero-Crosstalk Elimination of High-Dimension Pure 3-Cells (`S2802`–`S2805`)**;
3. **Shifted-Cutoff Shell Collapse (`S2640`–`S2645`), Top-Shell Valuation Induction (`S2660`–`S2671`), & Global $\delta \ge 3$ 3-Cell Extinction (`S2680`–`S2687`)**;
4. **Symplectic Quadric-Atom Obstruction Across All Gap Regimes $\delta \ge 1$ (`S2860`–`S2865`)**;
5. **Lower-Shell $\Lambda_{\le 2}$ Free-Cone Annihilation (`S2740`–`S2745`), Zero-Support Singleton Pinning $E_{\ker}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$ (`S2760`–`S2765`), & Layer-Hull Free-Cone Vanishing (`S2820`–`S2826`)**;
6. **Direct Subflat 2-Adic Full-Support Absorption & Outer-Branch-Free Additive Hub Coverage (`S2880`–`S2890`) + Unconditional $\mu_0 = 8$ Single-Flat & Punctured-Cell Ceiling (`S2900`–`S2906`)**.

### Strict Multi-Agent Rules
- **DO NOT edit any file inside `ledger/` directly** and **DO NOT run `ledger/build.py`**.
- Focus strictly on **fixed $k$** ($k \in \{3, 5, 7\}$).
- Use `uses: [...]` (NEVER `depends_on:`), and NEVER include `open` or `deprecated` cards in `uses:` (put `open` cards in `related: [...]`).
- Include `proofs: [attacks/round31-argon/NN-<slug>.md]` and `created: 2026-10-22` / `date: 2026-10-22`. Never use `$` in `title:`.
- Always run Python scripts via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 ...`.

| Agent | ID Block | Route File | Focus |
|---|---|---|---|
| 33 | `S2940–S2959` | `33-zero-crosstalk-4cell-extension-k5-k7.md` | Extend `S2802` zero-crosstalk residual pruning from 3-cells ($\mathrm{Ov}_3 \setminus \mathrm{Ov}_4$) to 4-cells ($\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$) and $m$-cells ($m \le 8$) using `S2902`/`S2905` ($\mu_0=8$ single-flat/acell closure) at $k=5, 7$ |
| 34 | `S2960–S2979` | `34-singleton-pinning-downward-cascade.md` | Chain `S2761` ($E_{\ker}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$ and $(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \cap \Lambda_k = \emptyset$ for all $T' \supsetneq T$) with `S2620`/`S2622` to eliminate the $\Lambda_k$ obstruction on all deeper punctures inside $E_{\ker}^{(0)}(x_0)$ |
| 35 | `S2980–S2999` | `35-codim2-hull-kraft-ov4-pruning.md` | Combine `S2842`/`S2801` ($\mathrm{codim}_{F_*(T)}(F_*(T)\cap A_{l'}) \ge 2$ for all $l' \notin T$) with `S2621` Reed–Muller degree $3(|T|-1)$ on $F_*(T) = \mathrm{aff}(\Omega_T^\circ)$ to double the codimension drop per step in downward induction |
| 36 | `S3000–S3019` | `36-leader-pair-absorption-k3-k5.md` | Close the high-dimension leader-pair branch $\mathcal{P}_{\mathrm{lead}}^{> d_2^*}$ in `S2803`/`S2805` by combining `S2682` ($\delta \ge 3$ extinction) + `S2644` ($e_3 \in \{e_1-1, e_1-2\}$) + `S2883` (full-support hub absorption on $A_{12}$) to collapse $\binom{M}{3} \to \binom{M}{2}$ at $k=3, 5$ |
| 37 | `S3020–S3039` | `37-hub-absorption-tree-ov3-ov4.md` | Apply `S2883` + `S2889` (outer-branch-free additive hub coverage) recursively to heavy pairs $A_{12}$ and heavy triples $A_{123}$ so that $l_1, l_2, l_3$ become full-support on $A_*$ and are annihilated mod $\varpi$ by Ax–McEliece |
| 38 | `S3040–S3059` | `38-lower-shell-free-cone-global-elimination.md` | Combine `S2741`–`S2743` ($\Lambda_{\le 2}$ 3-term vanishing propagation) with `S2724`–`S2727` ($\Lambda_0 \cup \Lambda_1$ pinning) and `S2821` (hull free-cone vanishing) to eliminate the $\binom{s_0}{k}$ free-cone branch globally across $H_{\mathrm{deep}}$ |
| 39 | `S3060–S3079` | `39-symplectic-isotropy-tree-code-merging.md` | Combine `S2861`–`S2865` (symplectic rank drop $\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12}$ vs $\mathrm{Ov}_4$ forcing) with Sinha–Lovitz code merging (`S2300`, `S2341`) when $r_{12}$ is small across a cluster of deep flats |
| 40 | `S3080–S3099` | `40-shifted-cutoff-iterated-shell-slicing-k5.md` | Combine `S2643` (shifted-cutoff collapse at $e_{\mathrm{cut}}=2$) and `S2669`–`S2671` ($\binom{n}{5} \le |L|D_5(a_2+12) + h_{\mathcal{E}_2}(5)$) with `S2802` and `S2683` (4-cell dual parity law) to prune $\mathcal{E}_2$ at $k=5$ |
| 41 | `S3100–S3119` | `41-fixed-k7-superquadratic-dicke-reduction.md` | Analyze `S2805` + `S2624` + `S2906` at **fixed $k = 7$** (where $\binom{n}{7} = \Theta(n^7)$, so even a cubic $\binom{M}{3} D_7(T_*)$ bound gives $M = \tilde{\Omega}(n^{7/3}) \gg n^2$ (`S0622` $\implies$ `S0023`)!): isolate the exact condition on $\mathrm{Ov}_4$ at $k=7$ |
| 42 | `S3120–S3139` | `42-sunflower-disjoint-pair-cell-collapse.md` | Combine `S2840`–`S2844` (disjoint-pair translation bijection $(x_1+x_2)+E_T \subseteq A_T^{(k)} \setminus \Lambda_k$ and $p$-sunflower subflats) with `S2822`–`S2825` to bound $|\Omega_T^\circ|$ directly without $a_2$ tower dependence |
| 43 | `S3140–S3159` | `43-distance4-hull-quotient-code-ov3-k3.md` | Combine `S2821` (distance-$\ge 4$ even hull quotient code $\bar{A}_0^{(k)}$ and $s_{\max}^{(k)}$ bound) with `S2763` ($s_{\max}(A_T) = O(\log n)$ via singleton pinning) to prove $|A_T \cap \Lambda_k| \le O(\log n) D_{k-1}(d^{(k)}(A_T))$ on every active cell |
| 44 | `S3160–S3179` | `44-phantom-cluster-deletion-and-rank-drop.md` | Exploit `S2622(3)` (Zero-Sum Phantom Cluster Cancellation: whenever $g_{T'}^H \equiv 0$ on $A_{T'}$, $T'$ cancels identically at every point of $A_{T'}$!) to delete phantom clusters from active cells on $A_{T'}$ and reduce effective multiplicity |
| 45 | `S3180–S3199` | `45-free-cone-subcube-self-reduction-induction.md` | Develop the inductive self-reduction on $\chi(D^n_k)$ from `S2884`–`S2886` ($\chi(D^n_k) \ge \chi(D^{s_0}_k) + |\mathrm{cl}_{\mathrm{fc}}(T) \cap H|$) combined with `S2720` ($s_0 + s_{\max} + d_{\mathrm{code}} \le d+1$) and `S2764` (even-swap contraction) |
| 46 | `S3200–S3219` | `46-point-anchored-grassmannian-ov4-elimination.md` | Combine `S2780`–`S2784` (point-anchored Grassmannian slicing & codim-1 hyperplane intersection forcing into $\mathrm{Ov}_{|T|+s}$) with `S2842` (codim-$\ge 2$ on $F_*(T)$) to sharpen the Multiplicity-Kraft budget on $\mathrm{Ov}_3$ and $\mathrm{Ov}_4$ |
| 47 | `S3220–S3239` | `47-referee-round31-wave1-wave2-key-chains.md` | Referee audit of the flagship Round 31 Wave 1 & Wave 2 cards (`S2300`–`S2304`, `S2322`, `S2342`–`S2346`, `S2400`–`S2403`, `S2420`–`S2422`, `S2620`–`S2624`, `S2761`, `S2802`, `S2842`, `S2883`, `S2902`), preparing referee promotions |
| 48 | `S3240–S3259` | `48-computational-wave3-chained-pipeline.md` | Capped computational verification (`scripts/round31_wave3_chained_check.py`) testing `S2761` singleton pinning on $E_{\ker}^{(0)}(x_0)$, `S2802` zero-crosstalk 3-cell hull dimension, `S2821` distance-4 hull quotient code, and `S2622(3)` phantom cluster deletion |
