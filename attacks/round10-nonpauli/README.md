# Round 10: non-Pauli killers for $\ket T^{\otimes n}$ (2026-09-16)

Question: can a linear map that is not a stabilizer operation remove more than one term per step from a decomposition of $\ket T^{\otimes n}$, at a cost the target can absorb? Tested exhaustively on all optimal decompositions for $n=2,3$.

## Facts established (exhaustive, `nonpauli.py`)

- $\ket T^{\otimes 2}$ has exactly **one** optimal decomposition: $T\otimes T=(\ket{00}+i\ket{11})+\omega(\ket{01}+\ket{10})$, $\omega=e^{i\pi/4}$. The two terms are the stabilizer basis of the $+1$ eigenspace $V_+$ of $C\otimes C$, where $C\propto XS^\dagger$ is the involutive Clifford with $C\ket T=\ket T$.
- $\ket T^{\otimes 3}$ has exactly **16** optimal (rank-3) decompositions. Each consists of one product state with three weight-1 stabilizers (e.g. $(\ket0+i\ket1)^{\otimes3}$), one GHZ-type state (e.g. $\ket{000}+\ket{111}$, stabilizers $ZZI,ZIZ,IZZ$) and one further $1$-uniform state (stabilizers $XXI,XIX,IXX$ with a quadratic phase). Counts of (weight-1, weight-2) stabilizers over all 48 terms: $\{(0,3):32,\ (3,3):16\}$.

## Maps tried and kill counts on every optimal decomposition of $\ket T^{\otimes 3}$

| map | kills (max over choices) | rank of survivors | net |
|---|---|---|---|
| Pauli projector $\Pi_{\epsilon Q}$ | 1 | 1 | $+1$ term, target halved |
| contraction with a 2-qubit stabilizer state $\langle B\rvert$ | 1 | 1 | $+1$ term, 2 qubits |
| $J_V^\dagger=\ket0\langle B_0\rvert+\ket1\langle B_1\rvert$, $V=\mathrm{span}(B_0,B_1)\ni T\otimes T$ (only two such $V$ exist: $V_+$ and its swap) | 0 | 2 doubled, 1 kept | $-2$ |
| contraction with $\phi=B_0+\lambda B_1$, any two stabilizer $B_i$, $\lambda$ chosen after seeing the decomposition | 1 | 1 | never better than $\lambda=0$ |

Reason the $J_V$ maps cannot win: they kill $s$ iff $\langle B_0\rvert s=\langle B_1\rvert s=0$, so their kill set is contained in that of the single contraction $\langle B_0\rvert$, while their survivors may double. Reason single-qubit $\Pi_{+C_i}=\ket T\!\bra T_i$ kills nothing: $\langle T\rvert_i s=s|_{x_i=0}+\bar\omega\, s|_{x_i=1}$ vanishes only if both restrictions vanish, since stabilizer amplitude ratios are fourth roots of unity.

## Dual side (`cert.py`, `cert2.py`)

- $n=3$: for **every** pair of stabilizer states there is a stabilizer $v\perp$ both with $\langle v,T^{\otimes3}\rangle\ne0$ (all 582660 pairs).
- $n=4$: 3000 random independent triples, and the 12 triples obtained from the three product decompositions $(B_0+\omega B_1)^{\otimes2}$ by dropping one term: always a stabilizer certificate (973 of them for each tight triple).

So at $n\le4$ non-stabilizer certificates are never needed, and non-Pauli killers never beat Pauli ones. Nothing here suggests a route past one term per step. Consistent with `attacks/round7` barrier catalogue; see [[project-round7-barriers]].

# Classification of optimal decompositions of $\ket T^{\otimes n}$, $n\le4$ (2026-09-16)

Scripts `t4_step1.py` … `t4_step4.py` (pickles in the session scratchpad). Method: if a term $s_1$ of a rank-$r$ decomposition is killed by $\Pi_{\epsilon Q}$, the other terms project to $\epsilon$-eigenstates of $Q$, and only $1080$ of the $36720$ four-qubit stabilizer states are $\epsilon$-eigenstates of a given $Q$. So every optimal decomposition projects to a rank-$(r-1)$ decomposition of $\Pi_{\epsilon Q}T^{\otimes4}$ inside a $1080$-state family; enumerate those exhaustively, lift through the fibres $\{s:\Pi_{\epsilon Q}s\propto t\}$ (about $33$ states each), allow residuals of rank $1$ or $2$ in the $-\epsilon$ eigenspace, and close under the symmetry group $\langle C_i,\ S_4,\ K\rangle$ ($C=XS^\dagger$ fixes $\ket T$; $K=S^{\otimes4}\circ\mathrm{conj}$ antiunitary). Signed Paulis fall into $18$ classes under this group.

## Results

- $\chi(T^{\otimes2})=2$: **1** optimal decomposition. $\chi(T^{\otimes3})=3$: **16**, forming 2 orbits of size 8, coefficients $|c|^2=\frac{2\pm\sqrt2}{4}$. 
- $\chi(\ket T^{\otimes4})=4$ **exactly** (computer proof: the four Pauli classes whose projected target has rank 2 lift to no rank-3 decomposition; every other class has projected rank $\ge3$). Previously known: $\le4$ (Bravyi–Smith–Smolin), $\ge3$ (opus5 branch).
- $\ket T^{\otimes4}$ has **449** optimal decompositions in **19 orbits** (sizes $3,6,16^{\times8},24,32^{\times6},48^{\times2}$). Confirmed by the complete subspace-level enumeration (`t4_complete.py`, `t4_close.py`): **225** four-dimensional stabilizer-spanned subspaces containing $T^{\otimes4}$ in **9 orbits** (sizes $3,6,16,16,24,32,32,48,48$); 209 contain exactly 4 rays, 16 contain 8 rays; independent 4-subsets give exactly the 449.
- Only **124** of the $36720$ stabilizer states ever occur: 32 product states, 32 full-support entangled states, 32 with support $8$, 16 two-point states $\ket x+\lambda\ket{\bar x}$, 12 pair$\otimes$pair states.
- **49** decompositions are into four mutually orthogonal stabilizer states with all $|c_j|^2=1/4$ (orbits 0, 1, 9, 10; orbit 0 is the three products of the $n=2$ decomposition). Every other decomposition contains a two-point term.
- Every decomposition has at least two terms with $|c_j|^2=1/4$. The full set of $|c_j|^2$ values is $\{\tfrac14,\tfrac38,\tfrac12,\tfrac34,1,\tfrac{3\pm2\sqrt2}{4},\tfrac{3\pm2\sqrt2}{8}\}$; a product stabilizer state occurs only with an irrational coefficient $\tfrac{3\pm2\sqrt2}{4}$ or $\tfrac{3\pm2\sqrt2}{8}$.
- **Forbidden stabilizers.** No term of any optimal decomposition has a stabilizer in the classes of $IIIZ$ (so no term is $\ket0$ or $\ket1$ on a qubit), $+IIXX$, $IIXZ$, $IXXZ$, $IXZZ$, $IZZZ$ (projected rank $\ge4$, or rank 3 lifting to nothing).

Orbit table (coefficients sorted by modulus; "supp" = support size):

| orbit | size | $\lvert c_j\rvert^2$ | terms | orthogonal pairs |
|---|---|---|---|---|
| 0 | 3 | 1/4,1/4,1/4,1/4 | pair$\otimes$pair $\times4$ | 6 |
| 1 | 6 | 1/4,1/4,1/4,1/4 | pair$\otimes$pair $\times4$ | 6 |
| 2 | 16 | 1/2,1/4,1/4,1/4 | supp8, supp8, supp2, supp8 | 5 |
| 3 | 16 | 1/2,1/4,1/4,(3-2√2)/4 | product, supp2, supp8, supp8 | 3 |
| 4 | 16 | (3+2√2)/4,1/2,1/4,1/4 | supp8, product, supp8, supp2 | 3 |
| 5 | 16 | 1,1/4,1/4,(3-2√2)/4 | product, supp8, supp2, supp8 | 4 |
| 6 | 16 | (3+2√2)/4,1,1/4,1/4 | supp8, product, supp8, supp2 | 4 |
| 7 | 16 | 3/8,3/8,1/4,1/4 | supp16, supp16, supp8, supp2 | 4 |
| 8 | 16 | (3+2√2)/8,1/4,1/4,(3-2√2)/8 | product, supp8, supp2, product | 4 |
| 9 | 16 | 1/4 $\times4$ | supp8 $\times4$ | 6 |
| 10 | 24 | 1/4 $\times4$ | pair$\otimes$pair, supp8, pair$\otimes$pair, supp8 | 6 |
| 11, 12 | 32, 32 | 1/2,1/2,1/4,1/4 | supp8, supp8, supp2, supp2 | 4 |
| 13 | 32 | 3/4,1/2,1/4,1/4 | supp8, supp16, supp8, supp2 | 3 |
| 14 | 32 | 1,3/4,1/4,1/4 | supp16, supp8, supp2, supp8 | 4 |
| 15 | 32 | 3/4,1/4,1/4,(3-2√2)/4 | product, supp2, supp8, supp16 | 3 |
| 16 | 32 | (3+2√2)/4,3/4,1/4,1/4 | supp16, product, supp8, supp2 | 3 |
| 17 | 48 | 1/2,1/4,1/4,1/4 | supp8, supp2, pair$\otimes$pair $\times2$ | 5 |
| 18 | 48 | 1/2,1/4,1/4,1/4 | supp8, supp2, supp8, supp8 | 5 |

Next step: $n=5$ needs the same reduction inside $36720$-state eigenspace families (rank-4 search there is heavy; apply the reduction twice with two commuting Paulis to get into $1080$-state families). $\chi(T^{\otimes5})\in\{4,5,6\}$ is open.

# Forbidden-Pauli tables for the stabrank annealer (2026-09-16)

`export_forbidden.py` (run from `stabrank/` with `uv run python ../attacks/round10-nonpauli/export_forbidden.py`) writes `tables/forbidden_T{n}_rank{r}.npy` in the code convention of `stabrank.pauli_filter`: a projector class $(Q,\epsilon)$ with $\chi(\Pi_{\epsilon Q}T^{\otimes n})\ge r$ forbids the term-side signed Pauli $(Q,-\epsilon)$ and its whole symmetry orbit. The stabrank branch `pauli-filter` (in `stabrank/`, commit `da154b3`) adds the filter to the SA engine.

| table | source | marked signed Paulis | effect |
|---|---|---|---|
| `forbidden_T4_rank4` | 5 classes of projected rank $\ge4$ plus $IIIZ$ | 232 | keeps all 124 vocabulary states, rejects 99.6% of $\Stab_4$ |
| `forbidden_T5_rank4` | the 20 classes of projected rank $\ge4$ | 1920 | sound for rank-4 searches (none exist) |
| `forbidden_T5_rank5` | classes with projected rank $\ge5$ (stage 3, partial) | 680 so far | sound for the open rank-5 search |
| `forbidden_T6_rank5` | weight-one ($\chi(T^{\otimes5})\ge5$) plus padded $n=5$ classes | 1692 so far | sound for a rank-5 search on $T^{\otimes6}$ |

`sa_t5.py filtered|unfiltered N` runs the annealer for a rank-5 decomposition of $T^{\otimes5}$ with or without the table. Caveat: with a strict table the generator's rejection sampling dominates the run time; a generator that samples the allowed vocabulary directly would fix that.

# Rank-5 lift for $\ket T^{\otimes5}$ (2026-09-16, in progress)

Case analysis for $r=5$: $k\le 5-\chi(A_Q)$, so $k=1$ (4-dim projected subspaces, any class with $\chi(A_Q)\le4$) or $k=2$ (3-dim projected subspaces, the five classes with $\chi(A_Q)=3$; their subspaces have exactly 3 rays, so the two extra directions are two killed rays and the residual must have rank exactly 2). Kernels in stabrank (`lift_one_kill`, `lift_two_kills`, branch `pauli-filter`); drivers `t5_lift5.py`, `t5_lift5_k2.py`; fibre elements pruned by `tables/forbidden_T5_rank5.npy`.

| branch | classes | subspaces | pruned residuals | hits |
|---|---|---|---|---|
| $k=2$ | $-XX$, $ZZ$, $\pm X^{\otimes5}$, $Z^{\otimes5}$ | 16,16,1,1,16 | $5.5\cdot10^5$ (of $1.3\cdot10^7$) | **0** |
| $k=1$ | $\pm XXX$, $XZZ$, three weight-1 | 7,7,1,225,225,225 | $\approx3.3\cdot10^8$ (2% of raw) | **0** |
| $k=1$ | remaining stage-3 classes and stage-3b (4-dim subspaces over the rank-3 targets) | pending | | |

**Result (2026-09-16, 17:11): all lifts empty, so $\chi(\ket T^{\otimes5})=6$** (upper bound from QPG), and by monotonicity $\chi(\ket T^{\otimes6})=6$. Final $k=1$ table: 25 classes, subspace counts up to 374 081 ($Z^{\otimes5}$), 445 473 bases there, fibre products pruned to $10^{-5}$–$10^{-2}$ of raw, zero hits everywhere (`t5_lift5_all.log`). The last five classes were enumerated with the C++ `ProjectionLevels` (stabrank branch `pauli-filter`), 20–300x faster than the Python code and validated against it on all classes where both ran.

# $\chi(\mathrm{cat}_7)\ge5$ (2026-09-17)

6-qubit picture of $\mathrm{cat}_7=\Pi_{+Z^{\otimes7}}T^{\otimes7}$ (`cat7_prep.py`); its 8190 signed Paulis form 12 orbits under $\langle S_7, C_iC_j, K\rangle$ (stim tableaux). Exact ranks of the 5-qubit projections (`cat7_exact*.py`, C++ level 5 with 2.4M states, projector orbit representatives via Schreier generators `cat7_sym.py`):

| class (6-qubit picture) | orbit | $\chi(A')$ |
|---|---|---|
| $-X$, $+Z$, $+Z$ (one qubit; $\mathrm{cat}_6$ restrictions) | 84, 14, 42 | 3 |
| $\pm XXX$, $-XX$, $+Z$ (another qubit class) | 448, 448, 560, 70 | 4 |
| $+X$, $+XZ$, $+XX$, $+XZ$, $+XXZ$ | 84, 840, 560, 1680, 3360 | $\ge5$ |

Vocabulary argument (`cat7_vocab.py`): the term-side cheap set for rank 4 has 140 signed Paulis and contains **no** 6-qubit stabilizer group, so no rank-4 decomposition exists: $\chi(\mathrm{cat}_7)\ge5$ (previously $\ge3$). The rank-5 cheap set (1666 signed Paulis) contains exactly **1088** stabilizer groups (`cat7_vocab_enum.py`, canonical-augmentation enumeration; cross-checked: C++ signed groups of all 1088 states lie in the cheap set, 3000 sampler draws all in V). A rank-5 decomposition would use 5 of these states; up to symmetry one term is killed by one of the 7 cheap class representatives, and the exhaustive search (`cat7_rank5_V.py`: 4 independent survivors, or 3 survivors + 2 killed; `cat7_rank5_gap.py`: 4 dependent survivors + 1 killed) finds none. **Hence $\chi(\mathrm{cat}_7)=6$** (2026-09-17), with the QPG upper bound.

Consequence for $T^{\otimes7}$: the cat class and the weight-one classes both give projection lower bound $7$; $\chi(T^{\otimes7})\ge7$ needs projected rank $\ge6$ for the remaining 7-qubit classes (each a computation like this one).

## Files of the $\chi(\mathrm{cat}_7)=6$ proof (restored 2026-11-19)

Removed by the prune of 2026-10-27 (commit `2543a74`) because no card named them; restored unchanged from `2543a74~1` for ledger cards S0012 and S4584. Log labels are positional on the six qubits of the $U$-picture (`_` = $I$), e.g. `+_____X` = $+IIIIIX$.

| step | script | log |
|---|---|---|
| 6-qubit picture, 12 orbits of the 8190 signed Paulis | `cat7_prep.py` | (none; writes `cat7_prep.pkl`) |
| 5-qubit projector orbit representatives per class | `cat7_sym.py` | `cat7_sym.log` |
| exact $\chi(A')$ for the 12 classes | `cat7_exact.py`, `cat7_exact_par.py` | `cat7_exact.log` (5 classes), `cat7_exact_p___Z__.log`, `cat7_exact_p_X_X_X.log`, `cat7_exact_m_X_X_X.log` (rank 4), `cat7_exact_p___X_X.log`, `cat7_exact_p__X_XZ.log` ($\ge5$), `cat7_par_m___X_X.log` (rank 4), `cat7_par_p___XZ_.log` ($\ge5$) |
| rank 4 excluded | `cat7_vocab.py` (140 cheap, no group; no log kept), `cat7_rank4.py` (independent lift check) | `cat7_rank4.log` |
| vocabulary $\mathcal V_5$, 1088 groups | `cat7_vocab_enum.py` | `cat7_vocab_enum.log` |
| rank 5 excluded | `cat7_rank5_V.py` (4 independent survivors; 3 survivors + 2 killed), `cat7_rank5_gap.py` (4 dependent survivors + 1 killed; vocabulary cross-checks) | `cat7_rank5_V.log`, `cat7_rank5_gap.log` |

Totals: rank 3 for 3 classes (orbits $84+14+42=140$), rank 4 for 4 classes ($448+448+560+70=1526$, so $|\mathcal C_5|=1666$), rank $\ge5$ for 5 classes ($6524$); $140+1526+6524=8190$. The runs `cat7_exact_m___X_X` and `cat7_exact_p___XZ_` did not finish and were replaced by the `cat7_par_*` runs; the `cat7_split_*` and `cat7_lb*` runs (weaker bound $\ge4$) are not part of the proof and stay pruned.

Shared code: `rank4lib.py` (Clifford to $Z_{\rm last}$, slices; data directory `$RANK_DATA_DIR`), `cpp_levels.py`, `build_s5.py` (all $2\,423\,520$ five-qubit stabilizer states, `stab5.npy`, from `stab4.npy`). The data files `stab2.npy`, `stab3.npy`, `stab4.npy` and the pickles live in `$RANK_DATA_DIR`, outside the repository. `cat7_rank5_V.py` and `cat7_rank5_gap.py` read `cat7_exact_final.pkl`, the union of the 12 verdicts above, which no kept script writes.

C++ (`ProjectionLevels`, `pauli_filter`, signed-group codes, the allowed-state sampler): the `stabrank` package, branch `pauli-filter`, commits `5d31d3d`, `52b313c`, `3701faf` (2026-09-16/17), present only in the local checkout `~/Documents/github/analytic_rank/stabrank` (not pushed to `unitaryfoundation/stabrank` as of 2026-11-19), which also has uncommitted changes (fibre annealer, time-limited `subspaces_using_limited`). Scripts are run from that `stabrank/` directory. The C++ level 5 was validated against the Python enumeration on $T^{\otimes5}$ classes: `validate_cpp5.py`, `validate_cpp5.log`.

Arithmetic: double precision, tolerances $10^{-9}$ to $10^{-7}$; not redone in exact arithmetic.

$T^{\otimes5}$ rank-6 forbidden classes (`t5_rank6_forbidden.py`): for all 9 classes with projected rank $\ge5$ the one-level-down vocabulary test is inconclusive (4-qubit groups fit in their cheap sets); deciding projected rank 5 vs $\ge6$ needs the $m=5$ enumeration.
