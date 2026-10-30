# Round 32 (`krypton`) — Three-Thrust Parallel Campaign: Fixed-$k$ Dicke Overlap Closure, Unconditional Manuscripts in `writeup/`, and New Frontier Attacks

**Date:** 2026-10-26  
**Branch:** `krypton` (branched from `main` at `09d11b7`, 1,030 cards in `ledger/`)  
**Parallel Architecture:** 16 parallel subagents (`Agents 01–16`), card ID blocks `S3260` to `S3579` (20 IDs per agent).

---

## Strict Rules for All Subagents
1. **DO NOT edit any file inside `ledger/` directly** and **DO NOT run `ledger/build.py`**. Only the coordinator touches `ledger/` after the wave completes.
2. Write your route report to `attacks/round32-krypton/<NN>-<slug>.md` and your proposed ledger cards to `attacks/round32-krypton/cards-<NN>/S3xxx-<slug>.md` using only your assigned ID range.
3. **Card YAML Frontmatter Rules:**
   - `kind`: ONLY `definition`, `lemma`, `proposition`, `theorem`, `computation`, `conjecture`, `question` (**NEVER** `corollary` or `type`).
   - `status`: ONLY `proved`, `stated`, `open`, `refuted` (**NEVER** `verified`).
   - `priority`: ONLY `goal`, `high`, `normal`, `parked`, `archived` (**NEVER** `critical` or `low`).
   - `uses: [...]`: **NEVER** include `open` or `deprecated` cards in `uses:` (put `open` cards in `related:` or `assumes:`).
   - Never use `$` in `title:`. Include `date: 2026-10-26` and `round: attacks/round32-krypton`.
4. **Memory Cap for Scripts:** All Python scripts MUST be executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 ...` per `scripts/README-MEMORY.md`.

---

## Agent Assignments (`Agents 01–16`, Cards `S3260–S3579`)

### Thrust A (`Agents 01–08`): Closing Residual Overlap Loci ($\mathcal{E}_4^{\mathrm{pruned}}(H)$ at $k = 7$, $\mathrm{Ov}_5^{\mathrm{pruned}}(H)$ at $k = 9$, $\mathcal{E}_2^{\mathrm{pruned}}(H)$ at $k = 5$) & Single-Flat $M = 7, 8$
- **Agent 01 (`01-ambient-subflat-zero-crosstalk-4cells-k7.md`, `S3260–S3279`)**: Extend `S3000` (ambient relative-phase subflat zero-crosstalk identity $A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}) = \Omega_{T,a}^\circ$) from $m = 3$ to $m = 4$ and general $3 \le m \le 8$, closing the low-hull/high-flat puncture gap of `S2941–S2942` at $k = 7, 9$.
- **Agent 02 (`02-hub-absorption-on-k7-pruned-ov4.md`, `S3280–S3299`)**: Combine `S3000` + `S3025` (heavy pair $A_{12} \to \mathrm{Ov}_5$ & triple $A_{123} \to \mathrm{Ov}_6$ hub absorption) + `S3093`/`S3102` at $k = 7$ and $k = 9$.
- **Agent 03 (`03-three-regime-cone-swap-rest-on-ov4-k7.md`, `S3300–S3319`)**: Apply `S3182` (Three-Regime Cone / Shifted-Cone / Rest Decomposition), `S3184` (multi-epoch free-cone subcube cascade), and `S3141`/`S3144` (Hull RREF Joint Incidence Bound) directly to $\mathcal{E}_4^{\mathrm{pruned}}(H)$ at $k = 7$ and $\mathcal{E}_2^{\mathrm{pruned}}(H)$ at $k = 5$.
- **Agent 04 (`04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md`, `S3320–S3339`)**: Extend `S3085–S3086` (Exact Unit-Pivot Shift Identity with zero $\varpi$-adic valuation loss) from 2–3 forests to 2–3–4 hypergraphs at $k = 5, 7$.
- **Agent 05 (`05-symplectic-lagrangian-ov4-ov5-cascade.md`, `S3340–S3359`)**: Extend `S3060–S3066` (Symplectic Isotropy & Sibling Coefficient Locking) to 4-cells and 5-cells on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$.
- **Agent 06 (`06-sunflower-w-pullback-and-erdos-rado-on-ov4.md`, `S3360–S3379`)**: Apply `S3120–S3125` (Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ Isomorphism and Codimension-2 Outside-Subflat Restriction) to multi-cell overlaps $\mathrm{Ov}_3 / \mathrm{Ov}_4$.
- **Agent 07 (`07-unit-modulus-phantom-immune-downward-cascade.md`, `S3380–S3399`)**: Chain `S3164` (Unit-Modulus Phantom-Immune Indicator $P_T^{\in \mu_4}$) with `S2981` (Anchor Difference Formula) and `S3200–S3205` (Grassmannian Slicing).
- **Agent 08 (`08-single-flat-l1-m7-m8-corank1-weight6-completion.md`, `S3400–S3419`)**: Close the remaining corank-1 weight-$\ge 6$ subcase of Single-Flat Log Law `S2107` at $M = 7, 8$ (`S2902`, `S2904`, `S3224`).

### Thrust B (`Agents 09–12`): Self-Contained LaTeX Manuscripts in `writeup/`
- **Agent 09 (`09-writeup-mod3-and-dicke-extent-rank-paper.md`, `S3420–S3439`, writes `writeup/mod3_dicke_extent_rank.tex`)**: Publication-ready LaTeX paper on unconditional $\Omega(n^2/\log n)$ stabilizer rank for $\mathrm{MOD}_3$, $\widehat{\mathrm{MOD}}_3$, and full-support/growing-$k$ Dicke states (`S1702`, `S2300–S2305`, `S2440–S2443`, `S2545`, `S2603`).
- **Agent 10 (`10-writeup-diagonal-clifford-and-intrinsic-qup.md`, `S3440–S3459`, writes `writeup/diagonal_clifford_intrinsic_qup.tex`)**: Publication-ready LaTeX paper on the Diagonal-Clifford Simultaneous Full-Support Reduction $F = H^{\otimes n}D_B$ and Intrinsic $n$-Qubit Proof of the Rank–Extent Theorem and QUP (`S2320–S2324`, `S2360`, `S2380–S2385`, `S2523`, `S2600–S2601`).
- **Agent 11 (`11-writeup-2adic-flat-web-and-single-flat-log-law.md`, `S3460–S3479`, writes `writeup/flat_web_slicing_and_log_law.tex`)**: Self-contained LaTeX manuscript on 2-Adic Stabilizer Flat-Web Slicing, Spanning-Tree Pair/3-Cell Collapse, Zero-Crosstalk Hull Peeling, and the $\mu_4$ Single-Flat Log Law (`S2342–S2346`, `S2465`, `S2620–S2624`, `S2802`, `S2900–S2906`, `S3000`, `S3085`).
- **Agent 12 (`12-writeup-dicke-hull-codes-and-sunflower-geometry.md`, `S3480–S3499`, writes `writeup/dicke_hull_codes_and_sunflowers.tex`)**: Self-contained LaTeX manuscript on the Combinatorial & Coding-Theoretic Geometry of Affine Flats on Dicke Layers (`S2560–S2562`, `S2760–S2763`, `S2820–S2825`, `S2840–S2844`, `S3120–S3125`, `S3140–S3145`, `S3180–S3187`).

### Thrust C (`Agents 13–16`): New Frontier Directions & Round 32 Referee/Computational Audit
- **Agent 13 (`13-diagonal-clifford-walsh-dicke-attack.md`, `S3500–S3519`)**: Combine the Diagonal-Clifford Full-Support Reduction (`S2322–S2324`) with Dicke States via $\Psi_{B,k}(z) = \langle z | H^{\otimes n}D_B | D^n_k\rangle$ to bypass proper subflats completely.
- **Agent 14 (`14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, `S3520–S3539`)**: Attack `S0925` (Logarithmic 0/1 Depth Over All Rank-Attaining Spans) and `S1322` (No Deep Lossless 0/1 Lifts) using `S2620`, `S3085–S3086`, and `S3160–S3162`.
- **Agent 15 (`15-referee-wave3-and-round32-audit.md`, `S3540–S3559` + `REFEREE-PROMOTIONS.md`)**: Flagship Referee Audit of all 135 Wave 3 cards (`S2940–S3247`) and frontier synthesis.
- **Agent 16 (`16-computational-round32-k7-ov4-and-m8-audit.md`, `S3560–S3579`, writes `scripts/round32_krypton_audit.py`)**: Capped Computational Verification Suite (`run_capped.py --gib 4 --floor 6`) for Round 32 (`krypton`).
