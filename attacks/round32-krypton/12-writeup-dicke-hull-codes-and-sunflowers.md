# Round 32 (`krypton`) — Agent 12: Writeup of Dicke Layer-Hull Codes, Singleton Pinning, and Sunflower Pullbacks

- **Manuscript File**: [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../writeup/dicke_hull_codes_and_sunflowers.tex) (29 pages, compiles cleanly with `pdflatex` with zero errors and zero undefined references)
- **Manuscript Title**: *Affine Flats on Hamming Slices: Layer-Hull Distance-4 Quotient Codes, Zero-Support Singleton Pinning, and Sunflower Pullbacks to the $W$ Layer*
- **Synthesis Ledger Cards**: `S3480`–`S3485` in [`attacks/round32-krypton/cards-12/`](cards-12/)
- **Date**: 2026-10-26

---

## 1. Executive Summary

This route compiles and unifies the foundational algebraic, coding-theoretic, and combinatorial structural theorems proved in Round 31 (`argon`, Waves 1–3) for arbitrary-weight Dicke states $|D_k^n\rangle$ ($k \ge 2$) and the intersections of affine flats $A = a_0 + V \subseteq \mathbb{F}_2^n$ with Hamming slices $\Lambda_k = \{x \in \mathbb{F}_2^n : |x|=k\}$.

Every theorem, proposition, and lemma in [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../writeup/dicke_hull_codes_and_sunflowers.tex) is **100% unconditionally proved** (status `proved` or `refereed` in the `stabrank-research` ledger) with complete, self-contained mathematical proofs requiring no external ledger references to read. Open conjectures and dead-end hypotheses are excluded from all theorem environments.

The manuscript organizes over 70 proved ledger cards from Round 31 Waves 1–3 (`S2560`–`S2568`, `S2720`–`S2765`, `S2801`, `S2820`–`S2844`, `S2960`–`S2964`, `S3040`–`S3044`, `S3120`–`S3145`, `S3180`–`S3187`) into **six structural pillars** across Sections 1–6:

1. **Section 1 — Introduction & Summary of Main Results**: Framing of the exact stabilizer rank $\chi(|D_k^n\rangle)$, support-size reduction (`S0001`), the affine flat slice functional $M_k(A) = |A \cap \Lambda_k|$, and a comprehensive 6-pillar roadmap (including Table 1 mapping each theorem to its section and ledger card IDs).
2. **Section 2 — Canonical 3-Part Flat Decomposition and Krawtchouk Fan-Out Geometry** (`S3480`): The canonical coordinate partition $[n] = C_0(A) \sqcup U_{\mathrm{free}}(A) \sqcup C_{\mathrm{rest}}(A)$ (`S2560`, `S3180`), the symmetrized direction-coset subgroup $G_{\mathrm{sym}}(A) \cong \mathbb{F}_2^{r(A)+q(A)}$ (`S2720`), the decoupled free-subcube/swap-class split bound (`S2561`), the centralized Krawtchouk coset identity and Parseval second-moment formula (`S2562`–`S2564`), and the codimension-$c$ origin-containing vs. origin-avoiding subflat dichotomy (`S2721`–`S2723`).
3. **Section 3 — Layer-Hull Compression, Parity Confinement, and Distance-4 Quotient Codes** (`S3481`, `S3482`): Layer-hull compression $A^{(k)} = \operatorname{aff}(A \cap \Lambda_k)$ preserving slice intersections (`S2820`), parity confinement $C_0(A^{(k)}) = \emptyset$ and odd-$k$ origin avoidance $0 \notin A^{(k)}$ (`S2821`), the pure 2-part hull decomposition (`S2824`), the distance-$\ge 4$ even hull quotient code $\bar{A}_0^{(k)}$ (`S2825`), the universal codimension-$(k+1)$ pivot-pinned outside-layer subflats $F_{I_+}(A^{(k)})$ (`S0425`, `S2420`, `S2541`), hull $(k-1)$-subset swap-class uniqueness (`S3140`), partial Steiner $(r-1,r,q)$-system packing and cross-layer exclusion (`S3141`), and the RREF information-set joint incidence bound (`S3142`, `S3242`).
4. **Section 4 — Upward Zero-Support Singleton Pinning and Odd-$k$ Even-Swap Pauli Contraction** (`S3483`): The upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0)$ and singleton layer pinning $E_{\ker}^{(0)}(x_0) \cap \Lambda_{\le k} = \{x_0\}$ (`S2960`, `S2961`), deeper-subflat $\Lambda_k$-avoidance $(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \cap \Lambda_k = \emptyset$ (`S2962`, `S3183`), monotone column-class growth and phantom-vacuum degree drop (`S2963`, `S2964`, `S3185`), unconditional arbitrary-$\mu_0$ swap/kernel pruning (`S3143`, `S3144`), and the odd-$k$ $(k+1)$-qubit even-swap Pauli contraction (`S2760`–`S2764`, `S2303`, `S2362`, `S2620`–`S2622`).
5. **Section 5 — Sunflower Disjoint-Pair Cell Collapse and Pullback to the $W$ Layer** (`S3484`): The majority-support 3-point weight identity $|x_1+x_2+x_3| = \sum_a |x_a| - 2|\operatorname{Maj}(x_1,x_2,x_3)|$ (`S2840`–`S2842`), universal codimension-1 puncture immunity and the codimension-$\ge 2$ cell-hull puncture law (`S2801`, `S2822`, `S2844`), the Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ affine isomorphism (`S3120`, `S3121`), non-zero syndrome column-rank codimension $\rho_{l'} \ge 2$ and the tripartite weight-3 cap $\le (p/3)^3$ (`S3122`), codimension-2 outside-subflat restriction on $F_p^{\{i_1,i_2\}}$ (`S3123`), remainder-free two-pair translation reflection (`S3244`), and the tower-free Erdős–Rado sunflower collapse to $\Lambda_1(\mathbb{F}_2^p)$ (`S3124`, `S3125`).
6. **Section 6 — Three-Regime Subcube Overlap Decomposition and Odd-$k$ Directional Star Elimination** (`S3485`): The three-regime cone / shifted-cone / weight-$\ge 2$ rest overlap decomposition on subcubes $\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)$ (`S3040`–`S3044`, `S2740`–`S2742`), the multi-epoch phantom-resetting free-cone subcube cascade (`S3181`, `S3182`), universal $\mathbb{Z}_4$-quadratic reconstruction on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ (`S2724`, `S3184`), universal odd-$k$ directional star reconstruction on $\Lambda_1 \cup \Lambda_2 \cup \Lambda_{k+1}$ (`S2725`, `S3184`), $k=7$ 35-way weight-3 pinning, and global hull compression of ambient free cones into hull swap classes (`S3187`).

---

## 2. Detailed Section-by-Section Mapping to Ledger Cards

### Section 2: Canonical 3-Part Flat Decomposition and Krawtchouk Fan-Out Geometry
| Manuscript Environment | Title / Mathematical Statement | Source Ledger Cards |
|---|---|---|
| Definition 2.1 (`def:3part`) | Canonical 3-Part Coordinate Decomposition $[n] = C_0(A) \sqcup U_{\mathrm{free}}(A) \sqcup C_{\mathrm{rest}}(A)$ | `S2560`, `S3180` |
| Proposition 2.2 (`prop:3part-factorization`) | Canonical 3-Part Flat Factorization $A = \{0\}^{C_0(A)} \times \mathbb{F}_2^{U_{\mathrm{free}}(A)} \times A_{\mathrm{rest}}$ | `S2560`, `S3180` |
| Definition 2.3 (`def:swap-quotient`) | Coordinate Equivalence Relation, Swap Classes $C_1,\dots,C_{q(A)}$, and Reduced Quotient Flat $\bar{A} \subseteq \mathbb{F}_2^{q(A)}$ | `S1640`, `S2560`, `S2720` |
| Proposition 2.4 (`prop:gsym`) | Symmetrized Direction-Coset Subgroup $G_{\mathrm{sym}}(A) \cong \mathbb{F}_2^{r(A)+q(A)}$ and Exact Coset Weight Generating Function | `S2720`, `S2723` |
| Theorem 2.5 (`thm:split-bound`) | Decoupled Free-Subcube and Swap-Class Split Bound $M_k(A) \le \max_{r,q,\{s_\alpha\}} \sum_{j=0}^k \binom{r}{j} M_{k-j}^{\mathrm{swap}}(s_1,\dots,s_q)$ | `S1640`, `S2561` |
| Theorem 2.6 (`thm:krawtchouk`) | Centralized Krawtchouk Coset Identity and Parseval Second-Moment Formula | `S2562`, `S2563` |
| Corollary 2.7 (`cor:extremal-rigidity`) | Extremal 1-Fan-Out Spectral Rigidity $M_k(A) = \binom{r_0}{k} \iff a_0 \in \Lambda_0 \cup \Lambda_n$ and $V = \operatorname{span}(e_i : i \in U)$ | `S2564`, `S2566` |
| Proposition 2.8 (`prop:subflat-dichotomy`) | Origin-Containing vs. Origin-Avoiding Subflat Dichotomy under Codimension-$c$ Slicing | `S2721`, `S2722` |

### Section 3: Layer-Hull Compression, Parity Confinement, and Distance-4 Quotient Codes
| Manuscript Environment | Title / Mathematical Statement | Source Ledger Cards |
|---|---|---|
| Definition 3.1 (`def:layer-hull`) | Layer-Hull Flat $A^{(k)} = \operatorname{aff}(A \cap \Lambda_k) = x_0 + W^{(k)}(A)$ | `S2820` |
| Lemma 3.2 (`lem:hull-slice`) | Slice Preservation under Layer-Hull Compression $A^{(k)} \cap \Lambda_k = A \cap \Lambda_k$ | `S2820` |
| Theorem 3.3 (`thm:hull-confinement`) | Layer-Hull Parity Confinement ($W^{(k)}(A) \subseteq \operatorname{Even}(\mathbb{F}_2^n)$, $C_0(A^{(k)}) = \emptyset$) and Odd-$k$ Origin Avoidance ($0 \notin A^{(k)}$) | `S2821` |
| Theorem 3.4 (`thm:hull-2part`) | Pure 2-Part Hull Decomposition $A^{(k)} = \{1\}^{C_{\mathrm{fix}}^{(1)}(A^{(k)})} \times A_{\mathrm{rest}}^{(k)}$ and Free-Cone Compression into Swap Pairs | `S2824`, `S3187` |
| Theorem 3.5 (`thm:dist4-quotient`) | Distance-4 Even Hull Quotient Code $\bar{A}_0^{(k)} \subseteq \operatorname{Even}(\mathbb{F}_2^{q^{(k)}(A)})$ ($d_{\min}(\bar{A}_0^{(k)}) \ge 4$) | `S2825` |
| Theorem 3.6 (`thm:pivot-pinned`) | Universal Codimension-$(k+1)$ Pivot-Pinned Outside-Layer Subflats $F_{I_+}(A^{(k)}) \cap \Lambda_k = \emptyset$ | `S0425`, `S2420`, `S2541`, `S2824` |
| Theorem 3.7 (`thm:hull-swap-uniqueness`) | Hull $(k-1)$-Subset Swap-Class Uniqueness $\operatorname{Ext}_{\widetilde{A}}(S) = C_{w(S)}(A^{(k)}) \setminus S$ and Disjointness | `S3140` |
| Corollary 3.8 (`cor:steiner-packing`) | Partial Steiner $(r-1,r,q)$-System Packing and Cross-Layer Exclusion in $\bar{A}^{(k)}$ | `S3141` |
| Theorem 3.9 (`thm:rref-incidence`) | RREF Information-Set Joint Incidence Bound $m_{k'-1} + (k-r_1)m_{k'} \le s_{\max}^{(k)}(A)\binom{d^{(k)}(A)}{k-r_1-1}$ | `S3142`, `S3242` |

### Section 4: Upward Zero-Support Singleton Pinning and Odd-$k$ Even-Swap Pauli Contraction
| Manuscript Environment | Title / Mathematical Statement | Source Ledger Cards |
|---|---|---|
| Definition 4.1 (`def:upward-kernel`) | Upward Zero-Support Kernel Subflat $E_{\ker}^{(0)}(x_0) = x_0 + V_{\ker}^{(0)}(x_0)$ | `S2960` |
| Theorem 4.2 (`thm:singleton-pinning`) | Upward Zero-Support Singleton Layer Pinning $E_{\ker}^{(0)}(x_0) \cap \Lambda_{\le k} = \{x_0\}$ and Codimension Bound $\operatorname{codim}_A(E_{\ker}^{(0)}(x_0)) \le \mu_0(x_0)$ | `S2960`, `S2961` |
| Theorem 4.3 (`thm:deeper-avoidance`) | Deeper-Subflat $\Lambda_k$-Avoidance $(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \cap \Lambda_k = \emptyset$ and Codimension Bound $\mu_0(x_0) + |T'|$ | `S2962`, `S3183` |
| Proposition 4.4 (`prop:monotone-column`) | Monotone Column-Class Growth $\mu_0(A^{(t)}) \le \mu_0(A^{(t-1)})$ and Exact Drop Criteria | `S2963` |
| Proposition 4.5 (`prop:phantom-drop`) | Phantom-Vacuum Support Invariance and Degree Drop $\operatorname{deg}(P_{E_{\ker}^{(0)}(x_0)}) \le d(A) - \mu_0(x_0)$ | `S2964`, `S3185` |
| Theorem 4.6 (`thm:uncond-swap-pruning`) | Unconditional Arbitrary-$\mu_0$ Swap-Pair and Zero-Block Kernel Pruning $\operatorname{codim}_A(E_{\mathrm{prune}}(x_0)) \le \mu_0(x_0) + 1$ | `S3143`, `S3144` |
| Theorem 4.7 (`thm:odd-k-pauli`) | Odd-$k$ $(k+1)$-Qubit Even-Swap Pauli Contraction $\langle\Psi|P_{I_+\cup\{a,b\}}|\Psi\rangle = 0$ and Subcube Protrusion Elimination | `S2760`–`S2764`, `S2303`, `S2362`, `S2620`–`S2622` |

### Section 5: Sunflower Disjoint-Pair Cell Collapse and Pullback to the $W$ Layer
| Manuscript Environment | Title / Mathematical Statement | Source Ledger Cards |
|---|---|---|
| Lemma 5.1 (`lem:maj-weight`) | Majority-Support 3-Point Weight Identity $|x_1+x_2+x_3| = |x_1|+|x_2|+|x_3| - 2|\operatorname{Maj}(x_1,x_2,x_3)|$ and Affine Plane Classification | `S2840`, `S2841`, `S2842` |
| Proposition 5.2 (`prop:codim2-immunity`) | Universal Codimension-1 Puncture Immunity and Codimension-$\ge 2$ Cell-Hull Puncture Law $\operatorname{codim}_{\mathbb{F}_2^s}(H_C) = s-1 \ge 2$ | `S2801`, `S2822`, `S2844` |
| Theorem 5.3 (`thm:sunflower-pullback`) | Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ Affine Isomorphism $\Phi^{-1}(A_F \cap \Lambda_k) = A_p \cap \Lambda_1(\mathbb{F}_2^p)$ | `S3120`, `S3121` |
| Theorem 5.4 (`thm:syndrome-rank`) | Non-Zero Syndrome Column-Rank Codimension $\rho_{l'} \ge 2$, Remainder Prohibition, and Tripartite Weight-3 Cap $\le (p/3)^3$ | `S3122` |
| Theorem 5.5 (`thm:codim2-outside-subflat`) | Codimension-2 Outside-Subflat Restriction $F_p^{\{i_1,i_2\}} \cap \Lambda_1(\mathbb{F}_2^p) = \emptyset$ with $\operatorname{codim}_{A_F}(\Phi(F_p^{\{i_1,i_2\}})) = 2$ | `S3123` |
| Proposition 5.6 (`prop:2pair-reflection`) | Remainder-Free Two-Pair Translation Reflection $(x+v_0)|_{Q_1\cup Q_2} = \mathbf{1}_{Q_1\cup Q_2} + x|_{Q_1\cup Q_2}$ | `S3244` |
| Theorem 5.7 (`thm:erdos-rado-sunflower`) | Tower-Free Erdős–Rado Sunflower Collapse to $\Lambda_1(\mathbb{F}_2^p)$ for Bounded-Size Hypergraphs | `S3124`, `S3125` |

### Section 6: Three-Regime Subcube Overlap Decomposition and Odd-$k$ Directional Star Elimination
| Manuscript Environment | Title / Mathematical Statement | Source Ledger Cards |
|---|---|---|
| Theorem 6.1 (`thm:3regime-subcube`) | Three-Regime Subcube Overlap Decomposition of $\Lambda_k^{(0)}(W_T) = \bigcap_{l \in T} \Lambda_k^{(0)}(W_l)$ (Cone, Shifted-Cone, and Weight-$\ge 2$ Rest Regimes) | `S3040`–`S3044`, `S2740`–`S2742` |
| Proposition 6.2 (`prop:multi-epoch-cascade`) | Multi-Epoch Phantom-Resetting Free-Cone Subcube Cascade | `S3181`, `S3182` |
| Lemma 6.3 (`lem:z4-recon`) | Universal $\mathbb{Z}_4$-Quadratic Reconstruction of $|\psi\rangle^{\otimes d}$ on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ | `S2724`, `S3184` |
| Theorem 6.4 (`thm:odd-k-star`) | Universal Odd-$k$ Directional Star Reconstruction on $\Lambda_1 \cup \Lambda_2 \cup \Lambda_{k+1}$, $k=7$ 35-Way Weight-3 Pinning, and Global Hull Compression | `S2725`, `S3184`, `S3187` |

---

## 3. Proposed Synthesis & Packaging Ledger Cards (`attacks/round32-krypton/cards-12/`)

To index this manuscript in the research ledger DAG cleanly without modifying `ledger/` directly, six synthesis theorem cards (`S3480`–`S3485`) have been created in [`attacks/round32-krypton/cards-12/`](cards-12/):

| Card ID | File | Kind | Status | Priority | Summary |
|---|---|---|---|---|---|
| `S3480` | [`S3480-canonical-three-part-flat-gsym-krawtchouk-synthesis.md`](cards-12/S3480-canonical-three-part-flat-gsym-krawtchouk-synthesis.md) | `theorem` | `proved` | `high` | Master synthesis of Section 2: Canonical 3-part coordinate decomposition, $G_{\mathrm{sym}}(A)$ coset weight enumerator, decoupled split bound, centralized Krawtchouk identity & Parseval second moment, and codimension-$c$ subflat dichotomy. |
| `S3481` | [`S3481-layer-hull-parity-confinement-distance4-quotient-code-synthesis.md`](cards-12/S3481-layer-hull-parity-confinement-distance4-quotient-code-synthesis.md) | `theorem` | `proved` | `high` | Master synthesis of Section 3 (Part I): Layer-hull compression $A^{(k)} = \operatorname{aff}(A \cap \Lambda_k)$, parity confinement $C_0(A^{(k)})=\emptyset$, odd-$k$ origin avoidance, pure 2-part hull decomposition, distance-$\ge 4$ even hull quotient code $\bar{A}_0^{(k)}$, and universal codimension-$(k+1)$ pivot-pinned outside-layer subflats. |
| `S3482` | [`S3482-hull-swap-uniqueness-rref-joint-incidence-steiner-synthesis.md`](cards-12/S3482-hull-swap-uniqueness-rref-joint-incidence-steiner-synthesis.md) | `theorem` | `proved` | `high` | Master synthesis of Section 3 (Part II): Hull $(k-1)$-subset swap-class uniqueness, partial Steiner $(r-1,r,q)$-system packing and cross-layer exclusion in $\bar{A}^{(k)}$, and the RREF information-set joint incidence bound. |
| `S3483` | [`S3483-zero-support-singleton-pinning-deeper-avoidance-swap-pruning-synthesis.md`](cards-12/S3483-zero-support-singleton-pinning-deeper-avoidance-swap-pruning-synthesis.md) | `theorem` | `proved` | `high` | Master synthesis of Section 4: Upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0)$, singleton layer pinning $E_{\ker}^{(0)}(x_0) \cap \Lambda_{\le k} = \{x_0\}$, deeper-subflat $\Lambda_k$-avoidance, monotone column-class growth, phantom-vacuum degree drop, unconditional arbitrary-$\mu_0$ swap/kernel pruning, and odd-$k$ $(k+1)$-qubit even-swap Pauli contraction. |
| `S3484` | [`S3484-sunflower-w-layer-pullback-syndrome-rank-codim2-immunity-synthesis.md`](cards-12/S3484-sunflower-w-layer-pullback-syndrome-rank-codim2-immunity-synthesis.md) | `theorem` | `proved` | `high` | Master synthesis of Section 5: Majority-support 3-point weight identity, codimension-$\ge 2$ cell-hull puncture law, Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ affine isomorphism, non-zero syndrome column-rank codimension $\rho_{l'}\ge 2$ and tripartite weight-3 cap $\le (p/3)^3$, codimension-2 outside-subflat restriction, remainder-free two-pair translation reflection, and tower-free Erdős–Rado sunflower collapse. |
| `S3485` | [`S3485-three-regime-subcube-overlap-and-odd-k-directional-star-synthesis.md`](cards-12/S3485-three-regime-subcube-overlap-and-odd-k-directional-star-synthesis.md) | `theorem` | `proved` | `high` | Master synthesis of Section 6: Three-regime subcube overlap decomposition of $\Lambda_k^{(0)}(W_T)$, multi-epoch phantom-resetting free-cone subcube cascade, universal $\mathbb{Z}_4$-quadratic reconstruction on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$, universal odd-$k$ directional star reconstruction on $\Lambda_1 \cup \Lambda_2 \cup \Lambda_{k+1}$, $k=7$ 35-way weight-3 pinning, and global hull compression of free cones. |
