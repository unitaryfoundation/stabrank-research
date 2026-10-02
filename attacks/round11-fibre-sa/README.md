# Round 11: fibre annealer prototype (2026-09-17)

Upper-bound search in the slice picture of `writeup/tclass/note.tex`. Fix a signed Pauli $(Q,\epsilon)$, write $U\psi=A\otimes\lvert\beta\rangle+B\otimes\lvert\bar\beta\rangle$, take a decomposition $A=\sum_{i\le p}d_it_i$ on $n-1$ qubits, and anneal

- one fibre element $f_i\in\{0\}\cup\{\lambda Pt_i\}$ per term ($4\cdot2^{n-1}+1$ options, **heat-bath move** over the whole fibre, one small matmul),
- $k=r-p$ free $(n-1)$-qubit stabilizer states $u_j$ (**heat-bath move** over the whole neighbourhood $\{Pu,\ u+\lambda Pu,\ \text{gates on }u\}$, about $5\cdot4^{n-1}$ candidates evaluated in closed form),

with cost $\min_c\lVert B-\sum_id_if_i-\sum_jc_ju_j\rVert$. The kept slice is exact throughout. Every hit is reassembled on $n$ qubits and verified independently (least squares against $\psi$, exact stabilizer test on each term).

Run from `stabrank/` (needs `stabrank_core` for the stage-1 decomposition of $A$): `uv run python ../attacks/round11-fibre-sa/validate.py n r [n_dec] [n_seeds] [iters] 2>/dev/null`.

| file | purpose |
|---|---|
| `fibre_sa.py` | slicing Cliffords, fibre tables, exact stabilizer test, the annealer |
| `validate.py` | all signed-Pauli classes of $T^{\otimes n}$ at target rank $r$ |
| `campaign.py` | one slice, many decompositions of $A$ |
| `slice_coverage.py` | which slices $(Q,\epsilon)$ see a given decomposition, with the $(k,p)$ split |
| `oracle.py`, `tune.py` | feed the annealer the *right* decomposition of $A$ from a known solution |
| `plain_sa.py`, `hb_plain.py` | baselines without slicing (C++ SA; heat-bath SA) |
| `n7_smoke.py` | scaling check at $n=7$ |

## Results

**$n=3$.** Exhaustive: the weight-one $X$/$Y$ slices lift the unique decomposition of $T^{\otimes2}$ in exactly 4 of 289 ways (both lifts mixed); the cat slice $Z^{\otimes3}$ and the weight-one $Z$ slice lift in 0 ways. $4\times12=16\times3$ matches the 16 known decompositions.

**$n=4$, rank 4** (13 s, all 18 classes). Stage 1 reproduces the class table of Theorem 4.1 exactly: 4 classes with $\chi(A)=2$, 9 with $\chi(A)=3$, 5 not cheap. Hits in all 12 classes that can have them; none in the class of $IIIZ$ (cheap but lifts to nothing, as in the note) and none in the five forbidden classes. Median about 500 moves. **Rank 3: no hits** (negative control).

**$n=5$, rank 6** (54 s, 25 classes). Verified rank-6 decompositions through 15 classes, median about 1400 moves; e.g. weight-one $-X$ slice $13/24$ runs with $(p,k)=(4,2)$ and all four lifts mixed. The five classes with $p=3$ are exactly those of Theorem 4.2. **Rank 5: no hits** in any class (negative control). Almost every hit has all lifts mixed: optimal decompositions of $T^{\otimes5}$ are generically *not* adapted to a single Pauli.

**$n=6$, rank 6.**
- Baselines fail: C++ plain SA $0/8$ runs (32 chains), unsliced heat-bath SA $0/10$; both stall at residual $\approx0.10$.
- Cat slice, fibres frozen at $f=0$, $(p,k)=(3,3)$: $10/10$ in under 1 s. This is the Qassim–Pashayan–Gosset construction found automatically.
- Mixed lifts: `slice_coverage.py` shows the known rank-6 decomposition is visible through $-XX$, $ZZ$, $-X^{\otimes4}$, $Z^{\otimes4}$, $\pm X^{\otimes6}$ with $(k,p)=(1,5),(2,4)$ and independent projections, so solutions exist in the search space. With the **right** decomposition of $A$ supplied (`oracle.py`), recovery is about $5\%$ per 0.5 s run for $k=1$ and $0/8$ for $k=2$; at $n=5$ the same test gives $10$–$90\%$. **Blind** campaigns (29–30 distinct decompositions of $A$ per slice, 3 seeds each) found nothing.
- With fibre moves switched on, the cat slice drifts away from $f=0$ and freezes at residual $0.142$.

**$n=7$ (scaling check only).** Cat slice, $p=6$, fibres frozen, $k=6$: verified rank-12 decomposition in about 10 s, $3/3$. A first $k=5$ attempt (8 decompositions of $\text{cat}_7$, 16 runs of 6000 moves) found nothing; best residual $0.121$.

## Reading

1. The construction is correct and complete enough to reproduce everything known for $n\le5$, including the negative results, in about a minute.
2. The slice picture turns $T^{\otimes6}$ at rank 6 and $T^{\otimes7}$ at rank 12 from instances where unstructured SA fails into sub-10-second searches, but only at the pure point $f=0$, i.e. the known construction.
3. The weak point is the frozen decomposition of $A$. At $n=6$ a mixed lift needs the right one of hundreds of decompositions of $A$ *and* a unique fibre configuration among $129^{p}$; the annealer finds such needles at $n=5$ but only marginally at $n=6$. Parameter tuning ($T_0$, $T_1$, move mix) did not change this.
4. Stage 1 is heuristic: "not cheap" in `validate.py` means the C++ SA failed three times, which is wrong for at least $+XXZZZ$ at $n=5$ (a rank-6 decomposition with a term killed there exists).
5. Decompositions whose surviving projections are dependent ($p>\dim W_A$; seen in `slice_coverage.py` for $n=5$) are outside the search space.

## Follow-up the same day: the three "next" items

**Items 1 + 2, joint form (`joint_sa.py`).** Every term is a pair of slices $(a,b)$; fibre moves redraw one slice from the fibre of the other, slice-preserving moves apply the same $(n-1)$-qubit operation to both; coefficients free, full least squares, so $p$, $k$ and dependent projections are all allowed. Works at $n=4$ ($3/10$) and $n=5$ ($3/10$, negative controls clean), **$0/30$ at $n=6$** (cat, $-XX$ and weight-one slices, 8000 moves): with $A$ free the problem is the unstructured one again and stalls at the same residual $\approx0.10$–$0.13$ as the plain SA.

**Item 1, recursive form (`recursive_stage1.py`).** On the pair slices the kept slice factorises, $A=\phi\otimes T^{\otimes(n-2)}$, and in the known rank-6 decomposition of $T^{\otimes6}$ the projected survivors are of the form $\phi\otimes(\text{decomposition of }T^{\otimes4})$ (`check_product.py`). So take the decompositions of $A$ from decompositions of $T^{\otimes(n-2)}$. At $n=5$: all 15 sampled decompositions of $T^{\otimes3}$ lift, 175 verified rank-6 hits in 3 s. At $n=6$: see the table below.

**Item 3 (`stabrank`: `cpp/src/fibre_engine.cpp`, bindings `fibre_anneal`, `fibre_table`, `tests/test_fibre_engine.py`).** The frozen-$A$ annealer in C++; the Pauli overlaps $\langle Pu,v\rangle$ over all $4^{m}$ Paulis are computed by fast Walsh–Hadamard transforms ($D^2\log D$ instead of $D^3$). Agrees with the Python prototype (`test_cpp.py`), 8–38 times faster: $0.05$ ms/move at $n=6$, $0.27$ ms/move at $n=7$ with $k=6$.

Oracle recovery at $n=6$ with the C++ engine (right decomposition of $A$ supplied, `oracle_cpp.py`): $k=1$: $10$–$65\%$ per 0.5 s run (was $5\%$); $k=2$: $0$–$40\%$ per 3 s run with $T\in[0.05,0.005]$ and 150000 moves (was $0/8$); hits occur near $T\approx0.02$. The $-XX$ instance with $k=2$ is still $0/20$.

**Blind $n=6$ runs with everything combined** (C++ engine, $T\in[0.05,0.005]$, 150000 moves per chain):

| stage 1 | slice | result |
|---|---|---|
| C++ SA on $A$ directly, 60–70 distinct decompositions | $-XX$, $ZZ$; $(p,k)=(5,1),(4,2)$ | 0 lift |
| recursive, 90 distinct decompositions of $T^{\otimes4}$ (of 449), 4 chains | $ZZ$, $(4,2)$ | 0 lift (15 min) |
| recursive, restricted to the equal-$\lvert c_j\rvert$ (orthogonal) family: 8 distinct found in 2206 SA samples, 8 chains | $ZZ$, $(4,2)$ | **1 of 8 lifts: verified rank-6 decomposition of $T^{\otimes6}$, 4 mixed lifts + 2 killed** (`hits_rec2_T6_pZZIIII_r6.npy`, 4 min) |

The restriction to the orthogonal family was suggested by the known solution (all $\lvert d_i\rvert$ equal on the $ZZ$ slices), so the last row is guided, not fully blind. Two lessons: which decomposition of $A$ is used matters far more than annealing effort, and the SA sampler is biased away from the decompositions that lift (8 of the 49 orthogonal ones in 2206 samples), so stage 1 should enumerate (the 449 are known; `ProjectionLevels.subspaces` gives them for any 4- or 5-qubit $A$) rather than sample.

## $n=7$: $\chi(T^{\otimes7})\le10$ (2026-09-17, `n7/`)

Published bound: $\chi(T^{\otimes7})\le12$ (Qassim–Pashayan–Gosset, Table 1). All runs: C++ engine, $p=6$, $T\in[0.05,0.002]$, fibre-move probability $0.5$, 4 chains per decomposition of $A$.

| slice, stage 1 | $(p,k)$ | rank | result |
|---|---|---|---|
| cat $Z^{\otimes7}$, decompositions of $\text{cat}_7$ | $(6,5)$ | 11 | 0/40 lift, residual floor $0.082$ |
| $ZZ$ pair, $A=\phi\otimes T^{\otimes5}$, rank-6 decompositions of $T^{\otimes5}$ from the C++ SA | $(6,5)$ | 11 | **29/40 lift, 64 verified hits** (8 min) |
| same | $(6,4)$ | 10 | **1/60 lifts, 2 verified hits** (16 min) |

Calibration (`n7/oracle7.py`): known rank-12 decompositions are recovered from the right decomposition of $A$ in $33$–$100\%$ of 20 s runs.

Verification (`n7/verify_exact.py`, independent of the annealer): every term is rescaled to entries in $\{0,\pm1,\pm i\}$ exactly and is stabilized by exactly $2^7$ Paulis (integer arithmetic on $\mathbb Z_4$ phases); $\sum_jc_jv_j=T^{\otimes7}$ is solved exactly over $\mathbb Q(\omega)$ as a rational linear system and checked on all $128$ amplitudes. The rank-10 decomposition is in `n7/T7_rank10_exact.json` (supports $128,128,128,128,32,8,8,8,8,8$; coefficients in $\mathbb Q(\sqrt2,i)$).

Structure (`n7/analyze_hit.py`): relative to $Z_1Z_2$ all six lifts are mixed and four terms are killed; the decomposition of $T^{\otimes5}$ that lifts has $\lvert c\rvert^2=(0.0126,0.0732,0.0732,0.1464,0.1464,0.4268)$ and supports $(2,8,32,32,32,32)$.

Follow-up on the family (`n7/targeted.py`, stage 1 filtered to that $\lvert c\rvert^2$ pattern): rank 10 lifts for 3 of 20 family members (against 1 of 60 unfiltered), all exactly verified; **rank 9: 0 of 20** with 8 chains of 300000 moves each, residual floor $0.0767$. Not tried yet at rank 9 or 10: the $-XX$ pair slice, $p=7$ (non-optimal decompositions of $T^{\otimes5}$), weight-one slices with $A\propto T^{\otimes6}$, other families.

### Remote runs (brev `fibre-sa`, 224 vCPUs; `n7/sweep.py`, `n7/queue.sh`, `n7/queue2.sh`; logs and hits in `n7/remote/`)

| job | result |
|---|---|
| $T^{\otimes7}$, $ZZ$ pair, $(p,k)=(6,4)$, 300 decompositions of $T^{\otimes5}$ × 4 chains × 200k moves (12.6 min) | 5/300 lift, 9 rank-10 hits |
| same slice, $(6,3)$, 300 × 6 chains × 300k moves (24 min) | **2/300 lift, 7 rank-9 hits: $\chi(T^{\otimes7})\le9$**, exact form in `n7/T7_rank9_exact.json` (supports $128^{\times4},16,16,8,8,4$) |

Lift rates by family of the $T^{\otimes5}$ decomposition (normalised sorted $\lvert d_i\rvert^2$): $(0.029,0.059,0.059,0.171,0.341,0.341)$: 2/3 at rank 10 and 2/2 at rank 9; $(0.038,0.038,0.038,0.221,0.221,0.443)$: 1/3 at rank 10; $(0.014,0.083,0.083,0.167,0.167,0.486)$: 2/17 at rank 10; the most common family $(0.007,0.085^{\times3},0.246,0.493)$ (over half of all SA samples): 0/159 and 0/163. `sweep.py` takes `FAMILY=...` to restrict stage 1 to one family.

Further remote jobs (`n7/remote/remote2.log`): $T^{\otimes7}$ rank 8, $ZZ$ pair, stage 1 restricted to the first family (59 decompositions × 12 chains × 400k moves): **0/59**, residual floor $0.142$. Second family at rank 9: 0/46. $T^{\otimes8}$ rank 11 through the weight-one slice with $A\propto T^{\otimes7}$ decomposed by the seven rank-9 hits ($p=9,k=2$, 60 chains each): 0/7, best miss $0.071$. Queue continues with the $T^{\otimes8}$ pair slice ($A=\phi\otimes T^{\otimes6}$) at ranks 11 and 10.

Final remote jobs (`n7/remote/remote4.log`, 224 vCPUs):

| job | result |
|---|---|
| $T^{\otimes6}$ rank 6, blind, $ZZ$ pair, 189 decompositions of $T^{\otimes4}$ × 8 chains | **8/189 lift, 25 hits** (3.5 min); $-XX$ pair: 2/192 |
| $T^{\otimes8}$ rank 11, $ZZ$ pair, $A=\phi\otimes T^{\otimes6}$: 200 cat-type decompositions; then 21 from the pool above | 0/200 (floor $0.072$); 0/21. All $T^{\otimes6}$ decompositions found so far are in one family $(0.1,0.1,0.2,0.2,0.2,0.2)$ |
| $T^{\otimes8}$ rank 11, weight-one $\pm X$, $A\propto T^{\otimes7}$ from the rank-9 hits, $k=2$ | 0/7, 0/7 |
| $T^{\otimes7}$ rank 8: $ZZ$ pair $(7,1)$, 400 decompositions | 0/400, floor $0.226$ |
| $T^{\otimes7}$ rank 8: $ZZ$ pair $(6,2)$, 600 decompositions in 38 families | 0/600, floor $0.142$ |
| $T^{\otimes7}$ rank 8: $-XX$ pair $(6,2)$, 400 decompositions | 0/400, floor $0.160$ |

State at the end of 2026-09-17: $\chi(T^{\otimes7})\le9$ (was 12), $\chi(T^{\otimes8})\le12$ unchanged. The rank-8 floors are an order of magnitude above the rank-9 and rank-10 near-misses, which suggests (but does not prove) that 9 is where this slice family bottoms out.

## Next

- Replace the sampled stage 1 by the exact enumeration (`ProjectionLevels.subspaces`) wherever $A$ has at most 5 qubits, and rank the decompositions of $A$ by orbit so that one representative per orbit of the stabilizer of the slice is lifted.
- For $n=7$ the analogue is: pair slices with $A=\phi\otimes T^{\otimes5}$ ($p=6$, decompositions of $T^{\otimes5}$ from the fibre annealer at $n=5$, which produces them in seconds), $k\le5$; and the cat slice with all decompositions of $\text{cat}_7$.
- The $-XX$ slice with $k=2$ is still not recovered even with the right decomposition; understand why (it may need a second fibre element over the same $t_i$, which is outside the search space).

## Pauli-pair (uniform lift) campaign, 2026-09-17/18 (`n7/pair_*.py`, `n7/pairsym.py`, `n7/pairhalf.py`, logs in `n7/pair_*.log`, `n7/pairlogs/`)

Framework (note, Section "Uniform lifts"): $T^{\otimes(b+1)}=\sum_{i\le r}c_i(a_i+\omega\mu_iP_ia_i)$ gives $\chi(T^{\otimes(n+b)})\le r\chi(T^{\otimes n})$; equivalently a $(b+2)$-qubit $B$ of rank $r$ with $(\langle T|\otimes I)B\propto T^{\otimes(b+1)}$. QPG is $(r,b)=(3,4)$ ($B=\mathrm{cat}_6$); $\chi(T^{\otimes(n+4)})\le3\chi(T^{\otimes n})$ follows (`n7/pair_recursion.py`, exact rank-9 decomposition of $T^{\otimes7}$ in `n7/T7_rank9_recursion.npy`). Targets that beat $0.3963$: $T^{\otimes6}$ as 3 pairs ($0.317$), $T^{\otimes7}$ as 5 pairs ($0.387$), $T^{\otimes8}$ as 6 pairs ($0.369$).

Tools: `fold_qubits` option added to `stabrank` `run_sa_pauli_expansion` (least squares against the $\langle T|^{\otimes w}$-folded terms); `pairsym.py` = termwise $G$-invariant $B$ (vocabulary of invariant stabilizer states in the $\chi_T$ eigenspace, folded, swap local search); `pairhalf.py` = symmetric base state, arbitrary Pauli translate.

Results (all negative; residual$^2$ floors; positive controls: folded SA finds $T^{\otimes5}$ as 3 pairs at 6 qubits in ~10 s, `pairsym` finds it instantly):

| search | ansatz | result |
|---|---|---|
| folded SA, control (8,1,6), known solution $\mathrm{cat}_6\otimes T^{\otimes2}$ | 4 schedules, 16 seeds | 0 hits, floors 0.10–0.19 |
| folded SA, warm start from 5 of the 6 known terms | 6 seeds, incl. $T_0=0.003$ | 0 hits; at low $T$ stuck at 0.100: the move set has no gradient toward a specific 8-qubit term |
| `pairsym` $T^{\otimes7}$, 5 pairs | $S_5\times S_2$, $S_4\times S_3$, $S_5$ (3000 restarts) | 0.061, 0.067, 0.059 |
| `pairsym` $T^{\otimes6}$, 3 pairs | $S_4\times S_2$, $S_3\times S_3$, $S_4$ | 0.206, 0.179, 0.116 |
| `pairsym` $T^{\otimes8}$, 6 pairs | $S_5\times S_3$, $S_4\times S_4$ | 0.081, 0.115 |
| `pairsym`, large groups | $S_7$, $S_6$ (8 qubits); $S_8$, $S_7$, $S_6\times S_2$ (9 qubits) | target not in the folded span |
| `pairhalf` $T^{\otimes7}$, 5 pairs | $S_4\times S_3$ bases, 274k pair-vectors | stopped by the user before reporting (memory pressure at ~2 GB per run) |

Not tried: an exact treatment of "$T^{\otimes6}$ as 3 pairs" (decidable: enumerate the optimal decompositions of $T^{\otimes6}$); a fibre-style pair annealer (fix base states, anneal only Pauli translate and phase per term), which is the fix the folded SA needs.
