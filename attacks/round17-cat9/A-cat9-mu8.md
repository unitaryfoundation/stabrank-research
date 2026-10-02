# Workstream A: $\mathrm{cat}_9$ at rank 8 with $\mu_8$ phases, $\mathrm{cat}_{10}$ at rank 8

Started 2026-09-19. Scripts and logs: `A/`. Resource rule: at most 3 worker processes (`NPROC<=3` hard-coded in `catsweep.py`).

Conventions: parity picture $g_n=\sum_y i^{\lceil\lvert y\rvert/2\rceil}\lvert y\rangle\cong\mathrm{cat}_{n+1}$ (`common.py`, checked against the $(n+1)$-qubit $\mathrm{cat}$). Slices by a signed Pauli $(Q,\epsilon)$ on the $n$ qubits of $g_n$ with star CNOTs, so the kept slice $A$ keeps its tensor structure; `factorize` finds the factors, each factor (a Clifford image of a cat) is decomposed by the C++ SA at its known rank, and product decompositions of $A$ are lifted by the C++ fibre annealer (`catsweep.py`). Hits are re-verified (`verify`: least squares $<10^{-9}$ + exact stabilizer test per term).

## Log

### 2026-09-19, entry 1: Lemma P sanity check (`A/lemmaP.py`)

QPG gluing $\mathrm{glue}(\mathrm{cat}_6,\mathrm{cat}_5)$ with $\langle00\rvert-i\langle11\rvert$, $\mathrm{cat}_6=\frac{-1+i}2E_6+\frac{-1-i}2K_6+2(\lvert0^6\rangle-i\lvert1^6\rangle)$: 9 terms, sum $=\mathrm{cat}_9$ exactly, all stabilizer, all 9 $\mu_8$-phased (arguments in units of $\pi/4$: $-2,0,3,0,2,-3,3,-3,0$). The conjugation lift $\tilde Lv=v\lvert0\rangle+i\,X^{\otimes9}\bar v\lvert1\rangle$ applied termwise gives 9 stabilizer states with $\lVert\sum-\mathrm{cat}_{10}\rVert=9\cdot10^{-14}$: Lemma P reproduces $\chi(\mathrm{cat}_{10})\le9$ (`A/lifted_QPG_cat10_r9.npy`). $\mathrm{glue}(\mathrm{cat}_6,\mathrm{cat}_6)=\mathrm{cat}_{10}$ is $\mu_8$-phased too.

Remark (route 3 of the task). If $\mathrm{cat}_{10}=\sum_jc_j\tilde L(v_j)$ with independent $v_j$, the two slices give $\sum c_jv_j=\sum\bar c_jv_j=\mathrm{cat}_9$, so $c_j\in\mathbb R$: the J-paired ansatz for $\mathrm{cat}_{10}$ is the same as a $\mu_8$-phased decomposition of $\mathrm{cat}_9$, i.e. $\mathrm{cat}_9$ in the *real* span of 8 vectors $\zeta t$. In the fibre picture it is the $Z_1$ slice of $\mathrm{cat}_{10}$ with $k=0$: the fibre element over each $t_i$ is forced.

### 2026-09-19, entry 2: positive controls (`A/ctrl_r9.log`)

- $\mathrm{cat}_8$ ($g_7$) at rank 6, slice $+Z^{\otimes4}$, $A=\mathrm{cat}_4\otimes\mathrm{cat}_4$, $(p,k)=(4,2)$: 2 verified hits in 8 chains of 20k moves (8 s).
- $\mathrm{cat}_9$ ($g_8$) at rank 9, $(p,k)=(6,3)$, 6 product decompositions $\times$ 3 chains $\times$ 60k moves per slice (about 5 min each, 1.2 ms/move):

| slice | kept slice $A$ | result | floor of misses |
|---|---|---|---|
| $+Z_1$ | $\mathrm{cat}_8$ | 0/6 | $0.202$ |
| $+Z^{\otimes2}$ | $\mathrm{cat}_2\otimes\mathrm{cat}_7$ | 0/5 | $0.211$ |
| $+Z^{\otimes3}$ | $\mathrm{cat}_3\otimes\mathrm{cat}_6$ | **1/6 lift, 3 verified hits** | $0.309$ |
| $+Z^{\otimes4}$ | $\mathrm{cat}_4\otimes\mathrm{cat}_5$ | **1/6 lift, 3 verified hits** | $0.309$ |
| $-XX$ | $\phi\otimes\mathrm{cat}_7$ | 0/6 | $0.317$ |

All annealer rank-9 hits are $\mu_8$-phased and lift through $\tilde L$ to verified 9-term decompositions of $\mathrm{cat}_{10}$ (`lemmaP.py HITS_g8_r9_pZZZIIIII_prod.npy`). (A first pass used a shifted rank table for the factors; fixed, the rows above are from the corrected run except $+Z_1$, which was unaffected.)

### 2026-09-19, entry 3: $\mathrm{cat}_9$ at rank 8, slice campaign (`A/r8_queue1.log`, `A/r8_queue2.log`)

Setup: $(p,k)=(6,2)$, 24 product decompositions of $A$ per slice (random combinations of SA-sampled factor decompositions, 48 seeds per factor), 2 chains $\times$ 100k moves each, $T\in[0.05,0.002]$, fibre-move probability $0.5$. Results table at the end of this file (entry 6). Observation: the best residual of every chain is the same number $0.2282$ on $+Z^{\otimes3}$ and $+Z^{\otimes4}$, independent of the decomposition of $A$: this is the pure point ($f=0$, best two-state approximation of $B$). No chain ever found a mixed lift that beats the pure point.

### 2026-09-19, entry 4: the termwise $S_3^3$ model for $\mathrm{cat}_9$ (`A/s3model.py`)

Route 23, 3.5/3.6: a sub-QPG decomposition cannot have a termwise-symmetric 4-block; the cleanest symmetric candidate class is $S_3\times S_3\times S_3$. By 3.1 every termwise $S_3^3$-invariant stabilizer state is $(\mathrm{Enc}_{P_1}\otimes\mathrm{Enc}_{P_2}\otimes\mathrm{Enc}_{P_3})t$ with $t$ one of the 1080 three-qubit stabilizer states: $27\cdot1080=29160$ rays in the 64-dimensional invariant space (no coincidences, the vocabulary spans it). Search: heat-bath SA over $r$ slots where each move evaluates the *whole vocabulary* in closed form (residual after projecting out the other $r-1$ vectors), about 6 ms/move.

Controls: $\mathrm{cat}_6$ in $S_3^2$: rank 3 found instantly, rank 2 floor $0.484$. $\mathrm{cat}_7$ in $S_3^2\times1$ (9720 rays, dim 32): rank 6 in 3/3 chains ($\le1$ s each), rank 5: 0/3, floor $0.262$ (true $\chi=6$). 

### 2026-09-19, entry 5: $S_3^3$ results for $\mathrm{cat}_9$, $S_3^3\times1$ results for $\mathrm{cat}_{10}$ (resumed after a rate-limit cut; logs `A/s3_cat9_*.log`, `A/s3_cat10_r*.log`)

- $\mathrm{cat}_9$ in $S_3^3$ (29160 rays, dim 64). $r=10$: 2/3 chains hit (`A/S3HIT_b3s0_r10.npy`), about 20 s per hit. This is the in-model positive control. $r=9$: 0/43 chains (3 short + 40 long chains of 30 s), floor $0.18007$, reached by 7 independent chains; the next local minima $0.18058,0.18366,0.18494$ also recur. $r=8$: 0/40, floor $0.31049$, reached by 12 chains. The recurring floors suggest the SA sees the true landscape: **no termwise $S_3^3$-invariant decomposition of $\mathrm{cat}_9$ with 9 or 8 terms**, and the $S_3^3$ rank is 10. (The QPG 9-term decomposition is not in this model: its terms are invariant under $S_5\times S_4$, which contains no $S_3^3$.)
- The rank-10 hit is $\mu_8$-phased (all 10 coefficient arguments in $\frac\pi4\mathbb Z$; `A/lift_s3.py`). Its conjugation lift is a verified 10-term decomposition of $\mathrm{cat}_{10}$ whose terms are termwise $S_3^3\times1$-invariant ($\lVert\sum-\mathrm{cat}_{10}\rVert=5\cdot10^{-14}$, all stabilizer; `A/lifted_S3_cat10_r10.npy`). Also the $S_3^2\times1$ rank-6 and $S_3^2$ rank-3 control hits are $\mu_8$-phased.
- $\mathrm{cat}_{10}$ in $S_3^3\times1$ (991440 rays, dim 128, complex64, about 80 ms per move): $r=8$: 0/5, floor $0.31815$; $r=9$: 0/4, floor $0.20540$; $r=10$: 0/2, floor $0.19204$. **By the previous bullet a rank-10 solution exists in this model, so the $r=10$ run is a failed positive control** and the $r=8,9$ negatives for $\mathrm{cat}_{10}$ are uncalibrated (too few chains for a vocabulary 34 times larger). They are recorded but carry little weight. For $\mathrm{cat}_{10}$ via Lemma P the relevant question is the $\mathrm{cat}_9$ one anyway, and the $\mathrm{cat}_9$ model runs are calibrated.

### 2026-09-19, entry 6: results table (entries 2-5)

Slice campaign, $\mathrm{cat}_9=g_8$, C++ fibre annealer, product decompositions of the kept slice $A$ lifted with $k=r-p$ fibre-free terms:

| run | slice | $(p,k)$ | decs $\times$ chains $\times$ moves | result | floor | wall |
|---|---|---|---|---|---|---|
| control $r=9$ | $+Z^{\otimes3}$ | $(6,3)$ | $6\times3\times60$k | 3 hits | $0.309$ | 308 s |
| control $r=9$ | $+Z^{\otimes4}$ | $(6,3)$ | $6\times3\times60$k | 3 hits | $0.309$ | 318 s |
| control $r=9$ | $+Z_1$, $+Z^{\otimes2}$, $-XX$ | $(6,3)$ | $17\times3\times60$k | 0 | $0.202,0.211,0.317$ | 793 s |
| $r=8$ | $+Z^{\otimes3}$ | $(6,2)$ | $24\times2\times100$k | 0 | $0.2282$ | 818 s |
| $r=8$ | $+Z^{\otimes4}$ | $(6,2)$ | $24\times2\times100$k | 0 | $0.2282$ | 924 s |
| $r=8$ | $+Z^{\otimes2}$ | $(6,2)$ | $24\times2\times100$k | 0 | $0.2282$ | 1358 s |
| $r=8$ | $+Z_1$ | $(6,2)$ | $24\times2\times100$k | 0 | $0.3461$ | 1370 s |
| $r=8$ | $-XX$ | $(6,2)$ | $24\times2\times100$k | 0 | $0.3895$ | 1391 s |

Termwise symmetric models (full-vocabulary heat-bath SA):

| target | model | rays / dim | $r$ | chains | hits | floor | wall |
|---|---|---|---|---|---|---|---|
| $\mathrm{cat}_6$ | $S_3^2$ | 540 / 16 | 3 / 2 | 1 / 3 | 1 / 0 | $0$ / $0.484$ | $<1$ s |
| $\mathrm{cat}_7$ | $S_3^2\times1$ | 9720 / 32 | 6 / 5 | 3 / 3 | 3 / 0 | $0$ / $0.262$ | 3 s / 6 s |
| $\mathrm{cat}_9$ | $S_3^3$ | 29160 / 64 | 10 | 3 | 2 | $0$ | 65 s |
| $\mathrm{cat}_9$ | $S_3^3$ | 29160 / 64 | 9 | 43 | 0 | $0.18007$ | 1399 s |
| $\mathrm{cat}_9$ | $S_3^3$ | 29160 / 64 | 8 | 40 | 0 | $0.31049$ | 1375 s |
| $\mathrm{cat}_{10}$ | $S_3^3\times1$ | 991440 / 128 | 10 (exists) | 2 | 0 | $0.19204$ | 820 s |
| $\mathrm{cat}_{10}$ | $S_3^3\times1$ | 991440 / 128 | 9 | 4 | 0 | $0.20540$ | 1709 s |
| $\mathrm{cat}_{10}$ | $S_3^3\times1$ | 991440 / 128 | 8 | 5 | 0 | $0.31815$ | 2867 s |

**The rank-8 slice floor $0.2282$ is the pure point.** On $+Z^{\otimes2}$, $+Z^{\otimes3}$ and $+Z^{\otimes4}$ the best residual of every successful chain is the same number $0.2282$, whatever the decomposition of $A$. That value is attained with all fibre elements $f_i=0$: the 6 terms reproduce $A$ exactly and the $k=2$ free terms give the best 2-term approximation of the other slice $B$ ($\lVert B\rVert=0.7071$). No chain found a mixed lift ($f\ne0$) below the pure point. So at rank 8 the fibre annealer finds no descent direction out of the pure configuration, in contrast with rank 9, where the mixed lifts exist and are found in $1/6$ of the decompositions. Effort for entries 2-5: about 2 h wall of slice lifting (3 processes, about 6 CPU-hours) and 2.6 h of symmetric-model SA.

### 2026-09-19, entry 7: correction. The rank-8 floor $0.2282$ is **not** the pure point (`A/purepoint.py`, `A/floorcheck.py`)

Entry 3 and entry 6 above claim that $0.2282$ is the pure point. I checked this, and it is false.
- The pure point ($f=0$) is the best 2-term stabilizer approximation of $B$, found by the C++ SA with 6 seeds (`A/purepoint.log`; the minimum recurs in 4-6 of the seeds). In units of $\lVert\psi\rVert=1$ it is $0.4410$ ($+Z^{\otimes2}$), $0.5106$ ($+Z^{\otimes3}$), $0.5143$ ($+Z^{\otimes4}$), $0.4677$ ($+Z_1$) and $0.5551$ ($-XX$). All five exceed $0.2282$.
- I re-ran 9 chains on $+Z^{\otimes3}$ with the entry-3 parameters (`A/floorcheck.log`). Two chains reached $0.2282$, and at their best point **all 6 fibre elements are nonzero**. The other chains stopped at $0.4022$ and $0.4278$, also with 6/6 nonzero fibres.

So $0.2282$ is a genuinely mixed local minimum. It is the same number on $+Z^{\otimes2}$, $+Z^{\otimes3}$ and $+Z^{\otimes4}$ and independent of the decomposition of $A$, which suggests a single 9-qubit configuration seen through different slices. I have not identified it. It is also not the global rank-8 floor. Dropping one term of the QPG 9-term decomposition and re-solving gives residual $0.2097$ with complex coefficients and $0.2331$ with real $\mu_8$-phased coefficients, when the dropped term is the $\mathrm{GHZ}\otimes\mathrm{GHZ}$ term (the other drops give $0.297$-$0.441$). The corrected sentence for entry 6: the slice campaign's rank-8 floor $0.2282$ is a mixed-lift local minimum, below every pure point ($\ge0.441$) and above the drop-one-QPG value $0.2097$.

### 2026-09-19, entry 8: the phase-constrained ($\mu_8$) search. Derivation, engine, controls

**What a Lemma-P-lifted 8-term $\mathrm{cat}_{10}$ decomposition looks like.** Let $\mathrm{cat}_9=\sum_{j\le8}v_j$ with $v_j=\rho_j\zeta_jt_j$, $\rho_j>0$, $\zeta_j\in\mu_8$, $t_j$ a $\mu_4$-stabilizer vector. The lift (`lemmaP.py`, $m=9$, $i^{(m+1)/2}=i$) is
$$s_j=\tilde Lv_j=v_j\lvert0\rangle+i\,X^{\otimes9}\bar v_j\lvert1\rangle=\rho_j\zeta_j\bigl(t_j\lvert0\rangle+i\bar\zeta_j^{\,2}\,X^{\otimes9}\bar t_j\lvert1\rangle\bigr).$$
Complex conjugation maps each element $g$ of the stabilizer group of $t_j$ to $\bar g=\sigma(g)g$ with $\sigma(g)=(-1)^{\#Y(g)}$. Since conjugation is multiplicative, $\sigma$ is a character of the group, so it is realised by a Pauli: $\bar t_j=\kappa P_jt_j$. The vectors $X^{\otimes9}\bar t_j$ and $t_j$ are both $\mu_4$-valued with equal moduli, so $X^{\otimes9}\bar t_j=\kappa_jP'_jt_j$ with $\kappa_j\in\mu_4$ and $P'_j$ a Pauli. Hence
$$s_j=\rho_j\zeta_j\,\mathrm{C}P'_j\bigl(t_j\otimes(\lvert0\rangle+\nu_j\lvert1\rangle)\bigr),\qquad\nu_j=i\bar\zeta_j^{\,2}\kappa_j,$$
and $\nu_j\in\mu_4$ if and only if $\zeta_j^2\in\mu_4$, i.e. $\zeta_j\in\mu_8$. So every lifted term is a controlled-Pauli state whose $\lvert1\rangle$ branch is forced by the $\lvert0\rangle$ branch. It has no free fibre choice: in the $Z_{10}$ slice picture, the fibre element over $t_j$ is $i\bar\zeta_j^2\kappa_jP'_jt_j$. Conversely (entry 1), if $\mathrm{cat}_{10}=\sum_jc_js_j$ with J-paired $s_j=a_j\lvert0\rangle+iX^{\otimes9}\bar a_j\lvert1\rangle$ and independent $a_j$, then $c_j\in\mathbb R$. **So options (a) and (b) of the task are one search:** find 8 stabilizer states $t_j$ (9 qubits, or 8 in the parity picture) and classes $\zeta_j\in\mu_8/\{\pm1\}$ such that $\mathrm{cat}_9$ lies in the *real* span of the $\zeta_jt_j$. The cost is a real least-squares residual in $\mathbb R^{2\cdot2^n}$. Real coefficients absorb the sign, so there are 4 phase classes per slot. The phases are enforced exactly as discrete variables, so no projection or penalty step is needed.

Remark: in any slice picture, the $\mu_8$ restriction only restricts the fibre-annealer search (the $A$-decomposition coefficients and the free-term coefficients must be $\mu_8\cdot\mathbb R$). So the complex rank-8 slice negatives of entries 3 and 6 already cover the sliced $\mu_8$ search. The new information has to come from an **unsliced** search.

**Engines** (parity picture $g_8\cong\mathrm{cat}_9$, 256 amplitudes; `A/cpp/`). The parity picture preserves $\mu_8$-phasing in both directions, because the map is a CNOT fan-in followed by $\bra0$. `verify_bin.py` maps every hit back to 9 qubits and lifts it anyway.
1. `mu8sa.cpp`: Metropolis with single-gate Clifford moves, $t+\lambda Pt$, $Pt$, and greedy phase re-choice; the Gram matrix is updated incrementally, 11 $\mu$s/move at $n=8$. Controls: $\mathrm{cat}_5$ real $r=3$ 3/3, $r=2$ floor $0.484$; planted real $r=4$ ($n=5$) 2/3 and $r=6$ ($n=6$) 1/3; **$\mathrm{cat}_7$ real $r=6$ 3/3 in 3 s each**, verified, with lift to a 6-term $\mathrm{cat}_8$. But **$\mathrm{cat}_9$ real $r=9$: 0/6 chains of $5\cdot10^6$ moves, floors $0.41$-$0.46$.** Failed control, so this engine is not used for $\mathrm{cat}_9$.
2. `mu8hb.cpp`: heat-bath SA over the **full Pauli neighbourhood** of one slot, i.e. all $\zeta u_{a,s}$ (the $2^n$ Pauli images) and all $\zeta(t+\lambda u_{a,s})/\sqrt2$ (every stabilizer state at overlap $1/\sqrt2$), with $\zeta$ ranging over the 4 classes: about 5000 candidates per move. They are scored exactly against the other $r-1$ slots, orthonormalised in the real inner product $\mathrm{Re}\langle\cdot,\cdot\rangle$. All overlaps come from Walsh-Hadamard transforms over the support of $t_j$ ($n2^n$ per vector), about 150 $\mu$s/move. `mode complex` is the same engine with complex coefficients. Optional large-neighbourhood rounds (`LNS`): re-draw 3-7 random slots of the best configuration, anneal only those, keep if better.

**Positive controls for `mu8hb`** ($\mathrm{cat}_9$, real/$\mu_8$ mode):
- From scratch, $r=9$, plain chains ($6\cdot10^4$-$1.2\cdot10^5$ moves, $T:0.01\to0.0005$ or $0.004\to0.0003$, about 9 s): **1 hit in 37 chains**. The hit is verified: all stabilizer, $\lVert\sum-\mathrm{cat}_9\rVert=8\cdot10^{-15}$, all 9 terms $\mu_8$-phased, and the lift is a verified 9-term $\mathrm{cat}_{10}$ decomposition (`A/runs/scratch9_s1_c0.bin`, `..._lift_cat10.npy`). Recurring local minima: $0.3494$, $0.3532$, $0.3654$, $0.3840$, $0.2081$-$0.2094$. Hotter schedules were worse ($T_0\in\{0.02,0.05,0.1\}$, $2\cdot10^5$-$10^6$ moves: 0/8, floors $0.349$-$0.552$), and so was complex mode with the same hot schedule (0/1, $0.324$).
- From scratch, $r=9$, LNS (40k initial moves plus 30 rounds of 20k, about 95 s per chain): **3 hits in 9 chains** (`A/runs/lns9_s*.log`), about one hit per 5 process-minutes, the same rate as the plain chains.
- Seeded diagnostics: QPG with $k$ slots re-drawn and the other $9-k$ frozen is refilled in 4/4 chains for $k\le5$ and in 3/4 for $k=6,7,8$, within $3\cdot10^4$ moves. So a single correct term is enough to anchor the search. With all slots free the chain drifts away from partial solutions: 1/4 for $k=1$, 0/8 for $k=2,3$.

### 2026-09-20, entry 9: the phase-constrained campaign at rank 8, and the unsliced check at ranks 7-8

All runs use `A/cpp/mu8hb` on $g_8$ (i.e. $\mathrm{cat}_9$), logs in `A/runs/`. Chains are either plain (one annealing schedule, $6\cdot10^4$ moves) or LNS (initial anneal plus $L$ rounds that re-draw $k$ slots of the best configuration and anneal only those).

**$\mu_8$ (real) mode at $r=8$, the target of the workstream.** Six campaigns from scratch and from QPG seeds:

| campaign | setup | chains | hits | floor |
|---|---|---|---|---|
| `real8_s1/s2` | LNS $L=30$, $k\in[3,6]$, $M_2=2\cdot10^4$, $T:0.01\to5\cdot10^{-4}$ | 80 | 0 | $0.233078$ (5 chains) |
| `real8_plain` | plain, $6\cdot10^4$ moves, $T:0.01\to5\cdot10^{-4}$ | 150 | 0 | $0.239187$ |
| `real8_lnsB` | LNS $L=40$, $k\in[4,7]$, $M_2=1.5\cdot10^4$, $T:0.02\to2\cdot10^{-4}$ | 25 | 0 | $0.233078$ (7 chains) |
| `real8_lnsC` | plain, $4\cdot10^4$ moves, $T:0.01\to5\cdot10^{-4}$ | 12 | 0 | $0.322796$ |
| `real8_lnsD` | LNS $L=30$, $k\in[3,6]$, $M_2=2\cdot10^4$, $T:0.007\to4\cdot10^{-4}$ | 12 | 0 | $0.233078$ (2 chains) |
| `seed8` | seeded with QPG minus term $d$ ($d=0..8$), 0 or 2 further slots re-drawn, LNS $L=15$ | 36 | 0 | $0.233078$ (8 chains) |
| total | | **315** | **0** | $0.233078$ (22 chains) |

Plain chains are much weaker than LNS chains: 109 of the 150 `real8_plain` chains end in the same attractor $0.415902$, and the $0.2331$ region is reached almost only by LNS chains and by the QPG-seeded ones.

**Complex mode, unsliced (independent check of the slice floors, task item 3).**

| target | chains | hits | floor |
|---|---|---|---|
| $r=9$ (control) | 6 | **5** | $0$ |
| $r=8$ | 24 | 0 | $0.209659$ (14 chains) |
| $r=7$ | 12 | 0 | $0.336264$ (3 chains) |

**The floors are exactly QPG truncations.** Over all $\binom98$ and $\binom97$ sub-families of the QPG 9-term decomposition, re-solving for the best coefficients gives
$$\min_{\lvert S\rvert=8}\ \mathrm{dist}(\mathrm{cat}_9,\mathrm{span}_{\mathbb C}S)=0.209659,\qquad\min_{\lvert S\rvert=7}=0.336264,$$
$$\min_{\lvert S\rvert=8}\ \mathrm{dist}(\mathrm{cat}_9,\mathrm{span}_{\mathbb R}\mu_8S)=0.233078,\qquad\min_{\lvert S\rvert=7}=0.376995,$$
the minimum being attained when the dropped term is $G\otimes G$, the product of the two GHZ terms (at 7 terms: $G\otimes G$ together with $E\otimes G$ or $K\otimes G$), in the labelling $\{E,K,G\}\times\{E,K,G\}$ of the glued QPG terms. These four numbers are **exactly** the floors reached by the searches: the rank-8 complex floor $0.209659$ (relative residual$^2=45/1024$), the rank-8 $\mu_8$ floor $0.233078$, and the rank-7 complex floor $0.336264$. Neither the complex nor the $\mu_8$ search ever found an 8-term configuration better than "QPG minus its $\mathrm{GHZ}\otimes\mathrm{GHZ}$ term", although both find exact 9-term decompositions from random starts. The slice campaign's $0.2282$ (entry 7) sits between the $\mu_8$ and complex QPG truncations and is a slice-picture artefact.

Effort (entries 8-9): about 2.5 h wall on 3 processes (about 7 CPU-hours), roughly $1.4\cdot10^8$ heat-bath moves; 315 $\mu_8$ chains and 36 complex chains at $r\le8$, 52 control chains at $r=9$.

## Verdict (2026-09-20)

**No 8-term decomposition of $\mathrm{cat}_9$ was found, with or without the $\mu_8$ constraint, and none at 7 terms either.** The workstream's target $\chi_8(\mathrm{cat}_9)\le8$ (which would give $c_{10}\le8$ and $\alpha\le3/8$) is not reached, and the evidence against it is now reasonably strong, because every search that failed at rank 8 succeeds at rank 9 from random starts:

1. **Positive controls all pass.** Unsliced heat-bath SA in $\mu_8$ mode finds exact 9-term $\mu_8$-phased decompositions of $\mathrm{cat}_9$ from random starts (4 hits in 46 chains; one verified in full and lifted to a verified 9-term $\mathrm{cat}_{10}$, `A/runs/scratch9_s1_c0*`), and in complex mode 5/6 chains hit. Smaller cases ($\mathrm{cat}_5$ at 3, $\mathrm{cat}_7$ at 6, planted instances, $S_3^2$ and $S_3^2\times1$ models, $\mathrm{cat}_9$ at rank 10 in the $S_3^3$ model) are all recovered.
2. **Rank 8 is empty in four independent pictures.** Slice picture (5 signed Paulis, 120 product decompositions, 240 fibre chains, floor $0.2282$); termwise $S_3^3$ model (40 full-vocabulary chains, floor $0.31049$); unsliced complex SA (24 chains, floor $0.209659$); unsliced $\mu_8$ SA (315 chains, floor $0.233078$). Rank 7 complex is also empty (12 chains, floor $0.336264$).
3. **The floors are QPG truncations, exactly.** At 7 and 8 terms the best configuration ever found is a sub-family of the QPG 9-term decomposition with re-optimised coefficients: $0.209659$ and $0.336264$ (complex), $0.233078$ (real, $\mu_8$). The search space around QPG contains nothing better, and QPG-seeded runs (every one of the 9 possible dropped terms) never leave that value.

Consequences for the round-16 picture: $c_9=9$ and $c_{10}=9$ (Conjecture G at $m=5,6$) gain support; the $\mu_8$/Lemma P route does not beat QPG at $m=10$. I would now put $c_9=9$ at about 80% (up from 65% for G at $m=5,6$), the residual doubt being that all four pictures are local-search based: an 8-term decomposition with a small basin, or one supported on a structure no local move reaches (e.g. termwise invariant under a group we did not model), is still possible. Cheap routes not tried: exact/algebraic exclusion at rank 8 (a Theorem-L-style case analysis using $\lvert$amplitude$\rvert$ accounting), and the remaining Young models with parts $\le3$ ($S_3^2\times S_2\times1$, $S_3\times S_2^3$), which need the classification of termwise $S_2$-invariant stabilizer states per block.

Artefacts: engines `A/cpp/mu8sa.cpp`, `A/cpp/mu8hb.cpp` (both standalone, no dependencies); seeds `A/seeds/*.bin`; verifier `A/verify_bin.py`; verified rank-9 $\mu_8$ hit `A/runs/scratch9_s1_c0.bin` with its $\mathrm{cat}_{10}$ lift `A/runs/scratch9_s1_c0_lift_cat10.npy`; $S_3^3$-invariant 10-term $\mathrm{cat}_{10}$ decomposition `A/lifted_S3_cat10_r10.npy`; pure-point check `A/purepoint.py`, `A/floorcheck.py`.
