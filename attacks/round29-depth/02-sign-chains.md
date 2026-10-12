# Route 02: long sign chains on more qubits

**Status (2026-10-10): done.** Sign chains keep gaining depth: exact $a_{\max}=2L$ for half-flip chains with $L+1\le10$ levels ($M=4L+2$, up to $16$ qubits), $A(22)\ge10$ refutes S0426 (three independent checks); route 03's two-strand values re-computed and confirmed for $L\le8$; route 03's room law $a_{\max}\le2(m-2)$ refuted at $m=6$ ($a_{\max}=10$ on $9$ qubits). New exact enumerator `scripts/r29_02_rays.py`. Cards S0640 to S0642 in `cards-02/`. Ids S0640 to S0659.

## 1. Setup and conventions (from round 28 route 02)

Conventions of [[S0100]], [[S0392]]: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$; pieces are int arrays ($-1$ off the support, $k$ = value $i^k$); $a_{\max}(V)$ = exponent of $L_V/L_S(V)$, exps = its elementary-divisor exponents, exps_B those of $L_V/L_B$ (presented depth). Sign chains as in Definition 2.3 of `attacks/round28-amax/02-bounds.md` ([[S0562]]); levels $k=0..L$ on $\mathbb F_2^m\times\{k\}$, $k$ in binary on $r=\lceil\log_2(L+1)\rceil$ qubits, $n=m+r$; presented depth $2(L+1)$; structure lines as printed by `r28_02_chain.py` (`('T',k,sizes,|Z_k|)`, `('F',k,sizes)`).

## 2. The exact ray enumerator (scripts/r29_02_rays.py)

### 2.1 Algorithm and correctness

Every $v\in V$ is a function of the exact signature $x\mapsto(s_1(x),\dots,s_M(x))$, so a ray $u\in\Sigma(V)$ is atom-constant and $\mathrm{supp}(u)$ is an affine flat that is a union of atoms inside $U=\bigcup_l\mathrm{supp}(s_l)$ ([[S0544]] uses the same fact). **Closed flats.** $\mathrm{cl}(S)$ = smallest flat containing $S$ that is a union of atoms (iterate: affine hull, then all atoms meeting it; fail if the hull leaves $U$). Every atom-union flat $F\subseteq U$ is reached from some $\mathrm{cl}(a_1)$ by successive $\mathrm{cl}(F'\cup a)$ (pick $a_{i+1}\in F\setminus\mathrm{cl}(a_1,\dots,a_i)$; the closures stay in $F$ and grow), so a BFS over closed sets with successors $\mathrm{cl}(F\cup a)$ lists all of them. **Rays on $F$.** $V_F=\{v\in V:v=0$ on the atoms outside $F\}$: rigorous zero filter mod $p=10^9+9$ ($i\mapsto\sqrt{-1}$ is a ring map $\mathbb Z[i]\to\mathbb F_p$, so rank mod $p\le$ rank over $\mathbb Q(i)$, and full rank mod $p$ forces $V_F=0$), else exact fraction-free Gaussian-integer elimination. Rays with support exactly $F$ = vectors of $V_F$ with a $\mu_4$ value on every atom of $F$, normalised to $1$ at the first pivot atom: exact DFS over the $d=\dim V_F$ pivot values with every completed atom row checked in $D\mu_4$ (integer arithmetic after clearing the denominator $D$) and the triangle bound $|\text{partial}|\in[D-R,D+R]$ on incomplete rows ($R$ = $\ell^1$ mass of the unassigned coefficients); leaves tested by `is_stabilizer`. Each ray is found once (unique support, unique normalisation). Exponents by `smith_exponents` (r26_04_amax). Script `scripts/r29_02_rays.py`; chains `scripts/r29_02_chain.py` (builder copied line for line from `r28_02_chain.build_chain`, plus records of $Z_k,\epsilon_k,G_k$). Per-level depths $e_Z(k)=e^{\min}(V,\epsilon_k\mathbf 1_{Z_k\times k})$ and $e_G(k)=e^{\min}(V,\epsilon_k\mathbf 1_{G_k\times k})$ (the virtual protrusion $w_{k-1}$) are exact: $e^{\min}(x)=\sum\mathrm{exps}(L_S)-\sum\mathrm{exps}(L_S+Rx)$ (both lattices have saturation $L_V$; rank check rejects $x\notin V$).

### 2.2 Validation (commands and outputs)

**Computed.** (a) Random spans vs the $5^M$ pivot routine `sigma_and_amax`: `uv run --with numpy python scripts/r29_02_rays.py selftest 1 30 4 2,3,4,5`, `... selftest 2 150 4,5 4,5,6,7 2`, `... selftest 3 150 4,5 4,5,6,7 4` (flats of dimension $\ge n-2$ resp. $\ge n-4$): $30+150+147$ spans, **0 mismatches** in $|\Sigma|$, exps and exps_B; the last run includes $a_{\max}\in\{0,1,2\}$ and spans with up to $\ge9$ extra rays. (b) Builder: `uv run --with numpy python scripts/r29_02_chain.py same_as_r28 3 100 121 3 5 same 0.8`: 43 chains, all states identical to `r28_02_chain.build_chain`. (c) S0560: `uv run --with numpy python scripts/r29_02_chain.py 1 40 1 9 3 4 free 0 1` (cross-check with `sigma_and_amax` on every chain, all $M\le9$): **0 mismatches**, histogram $\{(4,0):4,(6,0):9,(6,2):3,(6,4):12,(8,0):3\}$; the $12$ of $24$ chains with $M=6$, $a_{\max}=4$, $|\Sigma|=6$ match the referee's count in S0560's History. (d) S0561: `uv run --with numpy python scripts/r29_02_chain.py 2 53 104 14 3 5 same 0.7 0 0 0 52`: trial 52, $M=12$, $a_{\max}=6$, $|\Sigma|=14$, exps_B max $6$, $e_Z=[2,4,6]$, $e_G=[2,4]$, 29 closed flats, $<0.1$ s (same output on the box). (e) Against the round-28 restricted support enumeration, per trial $(M,a_{\max},|\Sigma|)$ compared by `scripts/r29_02_cmp.py`: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_02_chain.py 3 300 122 18 4 5 same 0.95` (log `attacks/round29-depth/logs/r29_02_val_L3_s122.log`, four levels, 7 qubits, $M\le18$) vs `attacks/round28-amax/data/r28_02_chain_L3_m5_same_s122.log`: **190 of 190 trials identical**; `... r29_02_chain.py 4 300 125 28 4 5 same 0.95` (log `r29_02_val_L4_s125.log`, five levels, 8 qubits, $M\le28$) vs `r28_02_chain_L4_m5_same_s125.log`: **147 of 147 identical** (including the $a_{\max}=6$ chain at $M=22$). Each chain takes $\le0.5$ s (round 28's routine needed the box).

## 3. Chain builder (scripts/r29_02_chain.py)

Arguments `L trials seed Mcap maxflats m same|free bias [check9] [Mmin] [fc] [only_trial]`, the first eight exactly as `r28_02_chain.py`. New: `fc` (default $0$ = the round-28 random choice of codimension $1$ or $2$ for the $\epsilon$-matching flip); `fc=21` = **halving chains**: codimension $2$ flip at level $0$ (so $Z_0=G_0\setminus P$ is a disjoint union of a $2^{m-1}$-flat and a $2^{m-2}$-flat), codimension $1$ flip at every later level (each $T$-flat loses exactly half), with `bias 1.0` and `same`. Then every $Z_k$ and every $G_{k+1}$ is a union of $\ge2$ disjoint flats of sizes $3\cdot2^j$ in total, never a flat, so the collapse conditions (C1), (C2) of round 28 Computation 2.5 never hold, and with two flats per level $M=2+4L$.

**Observation 3.1 (level 0 always collapses under matching). Proved (elementary).** If the level-$0$ quadratic is $\epsilon$-matching with flip set a subflat $P\subseteq T_a$, then $u_a-u'_a=2\mathbf 1_{P\times0}$ and $\mathbf 1_{P\times0}$ is a stabilizer state in $V$, so $\mathbf 1_{Z_0\cap T_a}=u_a-\mathbf 1_{P\times 0}\in L_S(V)$: the first level contributes $0$ instead of $2$. This is the $e_Z(0)=0$ seen in every deep chain below; it costs exactly $2$ in all of them.

**Computation 3.2 (headline). Computed.** `uv run --with numpy python scripts/r29_02_chain.py 5 40 3001 30 3 7 same 1.0 0 0 21` (laptop, 3 s): all $22$ six-level halving chains on $m=7$ ($10$ qubits) have $a_{\max}=10$: $M=22$ ($11$ chains), $24$ ($5$), $26$, $28$ ($1$ each), $30$ ($4$); $e_Z=[0,2,4,6,8,10]$, $e_G=[0,2,4,6,8]$, exps $=[0^{M-1},10]$, exps_B max $12$. Since $2\log_222=8.92<10$, **this refutes S0426** (subject to the independent checks of Section 4.3).

**Computation 3.3 (the law $a_{\max}=2L$). Computed.** Same family with the minimal $m=L+2$ (the smallest $Z_L$ piece is a point pair plus a point: sizes $[2,4]$ at the last $F$, $|Z_L|=3$), `maxflats 2`:
- `uv run --with numpy python scripts/r29_02_chain.py 4 6 3005 30 2 6 same 1.0 0 0 21`: 5 levels, $9$ qubits, $M=18$, $a_{\max}=8$, $|\Sigma|=31$ ($3$ of $3$ chains).
- `... 6 6 3002 30 2 8 same 1.0 0 0 21`: 7 levels, $11$ qubits, $M=26$, $a_{\max}=12$, $|\Sigma|=43$ ($2$ of $2$).
- `... 7 30 3003 40 2 9 same 1.0 0 0 21`: 8 levels, $12$ qubits, $M=30$, $a_{\max}=14$, $|\Sigma|=49$ ($8$ of $8$).
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_02_chain.py 8 12 3004 40 2 10 same 1.0 0 0 21` (log `logs/r29_02_halving_L8_m10.log`): 9 levels, $14$ qubits, $M=34$, $a_{\max}=16$, $|\Sigma|=55$ ($6$ of $6$).

In every chain: exps $=[0^{M-1},2L]$ (cyclic, $L_V/L_S\cong R/\varpi^{2L}$), exps_B $=[0^{M-1},2L+2]$, $e_Z=[0,2,\dots,2L]$, $e_G=[0,2,\dots,2L-2]$, $|\Sigma|=6L+7$, $e^{\min}(V,t)=2L$ for the chain target $t$. So with two flats per level, $M=4L+2$ and $a_{\max}=2L=(M-2)/2$: **linear in $M$**, and $a_{\max}>n$ (number of qubits) from $L=6$ on ($12>11$, $14>12$, $16>14$).

## 4. Computations

### 4.1 Table

**Computation 4.1 (half-flip chains, every $L$). Computed.** Box: `nohup bash -c "for L in 1..9; for d in 2 3: python3 -u scripts/r29_02_chain.py L 30 (3100+10L+d) 60 3 (L+d) same 1.0 0 0 21"`, log `~/stabrank-research/logs/r29_02_halving_scan.log` (coordinator: copy back). Every chain built has $a_{\max}=2L$ exactly (no exception in $\approx280$ chains); mode `same`, bias $1.0$, `fc=21`, maxflats $3$:

| levels | $m$ | qubits | $M$ (count) | $a_{\max}$ | $2\log_2 M_{\min}$ |
|---|---|---|---|---|---|
| 2 | 3, 4 | 4, 5 | 6 (60) | 2 | 5.2 |
| 3 | 4, 5 | 6, 7 | 10 (49), 12 (11) | 4 | 6.6 |
| 4 | 5, 6 | 7, 8 | 14 (41), 16 (7), 18 (8) | 6 | 7.6 |
| 5 | 6, 7 | 9, 10 | 18 (22), 20 (4), 22 (5), 24 (8) | 8 | 8.3 |
| 6 | 7, 8 | 10, 11 | 22 (22), 24 (1), 30 (2) | **10** | 8.9 |
| 7 | 8, 9 | 11, 12 | 26 (14), 28 (1), 36 (1) | **12** | 9.4 |
| 8 | 9, 10 | 12, 13 | 30 (13), 32 (4), 34 (1) | **14** | 9.8 |
| 9 | 10, 11 | 14, 15 | 34 (6) | **16** | 10.2 |
| 10 | 11, 12 | 15, 16 | 38 (7), 40 (1) | **18** | 10.5 |

Exps always $[0^{M-1},2L]$, exps_B max $2L+2$. Bold: $a_{\max}>2\log_2M$.

### 4.4 Random families (round-28 constructions, longer and wider)

**Computed.** Box, `python3 -u scripts/r29_02_chain.py L 2000 seed Mcap maxflats m mode bias` (fc $=0$: round-28 random codimension), logs `~/stabrank-research/logs/r29_02_chain_<tag>.log` (coordinator: copy back; runs marked * were still going at hand-back, counts as of then):

| levels | $m$ | qubits | maxflats, mode, bias, seed, Mcap | chains | exact $a_{\max}$ distribution | max (at $M$) |
|---|---|---|---|---|---|---|
| 5 | 6 | 9 | 3, same, 0.95, 2901, 45 | 559 | 0:367 2:64 4:64 6:52 8:12 | 8 ($M=20$ to $24$) |
| 5 | 7 | 10 | 3, same, 0.80, 2906, 45 | 235 | 0:71 2:67 4:50 6:33 8:14 | 8 ($18$ to $22$) |
| 6 | 5 | 8 | 4, same, 0.95, 2907, 45 | 269 | 0:268 2:1 | 2 |
| 6 | 6 | 9 | 4, same, 0.95, 2902, 45 | 623 | 0:610 2:5 4:2 8:4 10:2 | **10** ($30$, $32$) |
| 7 | 6 | 9 | 4, free, 0.90, 2908, 48 | 88 | 0:88 | 0 |
| 7 | 7 | 10 | 4, same, 0.95, 2903, 48 | 309 | 0:299 2:6 6:1 8:1 10:1 12:1 | **12** ($40$) |
| 8 | 7 | 10 | 4, same, 0.95, 2904, 48 | 71 | 0:71 | 0 |
| 9 | 7 | 11 | 4, same, 0.95, 2905, 48 | 6 | 0:6 | 0 |

exps_B max is always $2(L+1)$ (presented depth). Which levels collapse ($e_Z$ profile, printed per chain): in every deep chain $e_Z=[0,2,4,\dots]$ (level $0$ lost, Observation 3.1) or $[0,0,2,\dots]$ (also level $1$, when $F^0$ is a single flat, (C2)); the $a_{\max}=0$ chains have $e_Z\equiv0$: the collapse comes from the **bottom**, when the last levels consist of points and $2$-point flats and the target and its parents become rays (round 28's diagnosis). Random constructions mostly die this way at $m\le7$ beyond $6$ levels; the half-flip and two-strand constructions avoid it by design. The codimension-$2$ variant `fc=22` (`5 400 2911 60 6 5`, `6 400 2912 60 6 6`, `7 400 2913 60 6 7`, `same 1.0`) rarely survives the flat-count cap: $0$ chains in $400$ trials for $m=6,7$, and $11$ chains (all $a_{\max}=0$) for $m=5$ at hand-back; a run with `maxflats 6`, `6 3000 2914 60 6 6 same 0.95`, was still going (log `r29_02_chain_L6_m6_mf6.log`).

### 4.3 Independent checks of the record chains

`scripts/r29_02_verify.py L seed trial Mcap maxflats m mode bias fc [r28] [dump]` rebuilds one chain and runs: (A) this route's enumerator; (A') every $\mu_4$ atom-constant candidate is re-tested with the referee's Clifford test `r28_06_sigma.clifford_exponent` (accepted rays re-accepted, rejected ones not accepted); (B) round 28's restricted support enumeration `sigma_amax_support(restrict=True)` (all flats inside $U$ by recursive extension, Fraction nullspaces, brute-force $4^{d-1}$ patterns: independent of the closure BFS, the fraction-free elimination and the DFS); (C) the round-28 referee lattice code `r28_06_lattice.lattice_data` on the rays of (A) (Smith form of $\mathbb Z$-lattices in the real embedding: independent of `smith_exponents`); (E) for $n\le7$ the full referee pipeline `r28_06_sigma.analyse` (all subspaces of $\mathbb F_2^n$). **Computed:**

| chain (L seed trial m, fc 21, same, bias 1.0) | qubits | $M$ | (A) $|\Sigma|$, $a_{\max}$, $e^{\min}(t)$ | (A') | (B) | (C) $\mathbb Z_2$-invariants, $a_{\max}$, $e^{\min}(t)$ | (E) |
|---|---|---|---|---|---|---|---|
| 3 3006 1 5 (maxflats 2) | 7 | 14 | 23, 6, 6 | 4 rej., 0 acc.; 23/23 | -- | [3,3], 6, 6 | 23, 6, 6 (17609 flats, 8.6 s) |
| 4 3005 1 6 (maxflats 2) | 9 | 18 | 31, 8, 8 | 4, 0; 31/31 | 31, 8, 45 flats, 26 s, equal | [4,4], 8, 8 | -- |
| **5 3001 2 7 (maxflats 3)** | **10** | **22** | **37, 10, 10** | 4, 0; 37/37 | **37, 10, 55 flats, 535 s, equal** | **[5,5], 10, 10** | -- |
| 6 3002 0 8 (maxflats 2) | 11 | 26 | 43, 12, 12 | 4, 0; 43/43 | (box run pending) | [6,6], 12, 12 | -- |
| 8 3004 0 10 (maxflats 2) | 14 | 34 | 55, 16, 16 | 4, 0; 55/55 | -- | [8,8], 16, 16 | -- |

Commands: laptop `uv run --with numpy python scripts/r29_02_verify.py 5 3001 2 30 3 7 same 1.0 21 0 attacks/round29-depth/data/r29_02_chain_L5_s3001_t2.txt` (also `6 3002 0 30 2 8 ... data/r29_02_chain_L6_s3002_t0.txt`, `8 3004 0 40 2 10 ... data/r29_02_chain_L8_s3004_t0.txt`: the pieces are dumped there, one line per piece with its telescoping coefficient); (E): `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_02_verify.py 3 3006 1 30 2 5 same 1.0 21 2` (log `logs/r29_02_verify_L3_s3006_t1.log`); (B) on the box: `python3 -u scripts/r29_02_verify.py 5 3001 2 30 3 7 same 1.0 21 1` (log `~/stabrank-research/logs/r29_02_verify_L5_s3001_t2.log`), `... 4 3005 1 30 2 6 same 1.0 21 1` (`r29_02_verify_L4_s3005_t1.log`), `... 6 3002 0 30 2 8 same 1.0 21 1` (`r29_02_verify_L6_s3002_t0.log`). The target is $t=\pm\epsilon_L\mathbf 1_{Z_L\times L}$, $|Z_L|=3$, values $\pm1$, multiplicity $3$ in all.

### 4.2 Best chains (rebuildable)

Rebuild: `uv run --with numpy python scripts/r29_02_chain.py L trials seed Mcap maxflats m same 1.0 0 0 21 trial` (last argument = only that trial; trials $>$ trial), or `scripts/r29_02_verify.py` as in 4.3, or read the dumps in `attacks/round29-depth/data/`.
- **S0426 counterexample** (seed 3001, trial 2, `5 3 30 3 7`): 6 levels, $m=7$, $10$ qubits, $M=22$, $a_{\max}=10$, $|\Sigma|=37$: `[('T',0,[128],96), ('F',0,[32,64]), ('T',1,[32,64],48), ('F',1,[16,32]), ('T',2,[16,32],24), ('F',2,[8,16]), ('T',3,[8,16],12), ('F',3,[4,8]), ('T',4,[4,8],6), ('F',4,[2,4]), ('T',5,[2,4],3)]`.
- seed 3002, trial 0 (`6 .. 30 2 8`): 7 levels, $11$ qubits, $M=26$, $a_{\max}=12$, $|\Sigma|=43$; structure as above one level longer, starting `('T',0,[256],192)`.
- seed 3003, trial 4 (`7 .. 40 2 9`): 8 levels, $12$ qubits, $M=30$, $a_{\max}=14$, $|\Sigma|=49$.
- seed 3004, trial 0 (`8 .. 40 2 10`): 9 levels, $14$ qubits, $M=34$, $a_{\max}=16$, $|\Sigma|=55$, starting `('T',0,[1024],768)` and ending `('F',7,[2,4]), ('T',8,[2,4],3)`.
- Random families (Section 4.4): seed 2904... see the table; the best random chain is `7 2000 2903 48 4 7 same 0.95` trial 1954 ($7$ levels, $M=40$, $a_{\max}=12$).

**Anatomy (for route 03). Computed.** `uv run --with numpy python scripts/r29_02_anatomy.py 3 3006 1 2 5 same 1.0 21` (4 levels, $M=14$, $|\Sigma|=23$): besides the $14$ pieces, the $9$ extra rays are: the flip flat $\mathbf 1_{P\times0}$ ($8$ points, Observation 3.1); two rays on a $16$-flat of level $0$ outside $Z_0$ plus a $16$-flat of level $1$ (one with non-constant phase on level $0$); four rays on an $8$-flat of level $0$ plus an $8$-flat of level $1$ (non-constant phase on level $1$); and two rays on levels $1,2$ (a $4$-flat and an $8$-flat of level $1$ outside $Z_1$, each with a flat of the same size on level $2$). No extra ray touches level $3$. So the extra rays sit at the top (levels $0$ to $2$) and only the level-$0$ ones cost depth (Observation 3.1); every lower level keeps its $2$. $|\Sigma|$ is $21$ to $25$ for this $(L,m)$ and $6L+7$ in all the larger runs of Computation 3.3.

### 4.5 Independent check of route 03's two-strand chains (Theorem 3.2 of 03-catch-up.md)

**Computed.** `scripts/r29_02_check03.py m L trials seed rand` rebuilds route 03's chains with its own constructor `r29_03_halving.build` (same random stream) and evaluates them with this route's enumerator (A), per-level $e^{\min}(V,t_k)$, and the referee lattice code (C) on the target $t_L$. Laptop: `uv run --with numpy python scripts/r29_02_check03.py 5 2 6 1 rand`, `... 6 3 4 2 rand`, `... 7 4 2 3 rand`; box: `python3 -u scripts/r29_02_check03.py 8 5 4 4 rand; ... 9 6 3 5 rand; ... 10 7 2 6 rand; ... 11 8 2 7 rand` (log `~/stabrank-research/logs/r29_02_check03.log`, coordinator: copy back).

| $m$ | levels | qubits | $M$ | chains | $|\Sigma|$ | $a_{\max}$ (A) | $e^{\min}(t_k)$ | (C) $\mathbb Z_2$-inv., $a_{\max}$ |
|---|---|---|---|---|---|---|---|---|
| 5 | 3 | 7 | 10 | 6 | 12 | 6 | $[2,4,6]$ | [3,3], 6 |
| 6 | 4 | 8 | 14 | 4 | 18 | **8** | $[2,\dots,8]$ | [4,4], 8 |
| 7 | 5 | 10 | 18 | 2 | 24 | **10** | $[2,\dots,10]$ | [5,5], 10 |
| 8 | 6 | 11 | 22 | 4 | 30 | **12** | $[2,\dots,12]$ | [6,6], 12 |
| 9 | 7 | 12 | 26 | 3 | 36 | **14** | $[2,\dots,14]$ | [7,7], 14 |
| 10 | 8 | 13 | 30 | 2 | 42 | **16** | $[2,\dots,16]$ | [8,8], 16 |
| 11 | 9 | 15 | 34 | 2 | 48 | **18** | $[2,\dots,18]$ | [9,9], 18 |

**Every value agrees with route 03** ($M=4L+2$, $a_{\max}=2(L+1)$, $|\Sigma|=6L$, $\mathrm{exps}=[0^{M-1},2(L+1)]$) for the three chains it reported and for $L=5,6,7$ beyond them. Route 03's chains do not lose level $0$ (its $q_0=x_0x_1+x_2$ is not $\epsilon$-matching, so Observation 3.1 does not apply) and so gain $2$ over the half-flip chains at the same $M$: $a_{\max}=(M+2)/2$. They refute S0426 already at $M=14$ on $8$ qubits ($8>7.61$).

### 4.6 Maximal $a_{\max}$ against the base dimension $m$ (route 03's conjecture $a_{\max}\le2(m-2)$)

**Computed.** Maximum exact $a_{\max}$ over all chains of this route and of route 03 with base $\mathbb F_2^m$:

| $m$ | max $a_{\max}$ | attained by | $2(m-2)$ |
|---|---|---|---|
| 3 | 2 | half-flip $L=1$ | 2 |
| 4 | 4 | half-flip $L=2$ | 4 |
| 5 | 6 | half-flip $L=3$, two-strand $L=2$ | 6 |
| 6 | **10** | random chain `5 2000 2902 45 4 6 same 0.95` trial 591 ($6$ levels, $9$ qubits, $M=30$, $|\Sigma|=70$) | 8 |
| 7 | **12** | random chain `6 2000 2903 48 4 7 same 0.95` trial 1954 ($7$ levels, $10$ qubits, $M=40$) | 10 |
| 8 | 12 | half-flip $L=6$, two-strand $L=5$ | 12 |
| 9 | 14 | half-flip $L=7$, two-strand $L=6$ | 14 |
| 10 | 16 | half-flip $L=8$, two-strand $L=7$ | 16 |
| 11 | 18 | half-flip $L=9$ | 18 |

So **route 03's conjecture $a_{\max}\le2(m-2)$ is false** at $m=6$ and $m=7$: chains whose flips have codimension $2$ at some lower levels keep $3/4$ of a flat per level instead of $1/2$, buy more levels on the same base at the price of more flats ($M=30,40$), and reach $2(m-1)$. Trial 591 independently checked: (A') 70/70 rays re-accepted, 8 rejected candidates not Clifford; (C) $\mathbb Z_2$-invariants $[5,5]$, $a_{\max}=10$, $e^{\min}(t)=10$; (B) on the box agrees ($|\Sigma|=70$, $a_{\max}=10$, 206 atom-union flats, 62 s; log `r29_02_verify_L5_s2902_t591.log`). Trial 1954 ($m=7$): (A) $|\Sigma|=130$, $a_{\max}=12$; (C) $[6,6]$, $a_{\max}=12$, $e^{\min}(t)=12$; (B) agrees ($|\Sigma|=130$, $a_{\max}=12$, 207 flats, 647 s; log `r29_02_verify_L6_s2903_t1954_B.log`). Dump `data/r29_02_chain_L5_m6_s2902_t591.txt`. Structure: `[('T',0,[64],48), ('F',0,[16,32]), ('T',1,[16,32],24), ('F',1,[8,16]), ('T',2,[8,16],14), ('F',2,[2,4,8]), ('T',3,[2,4,8],10), ('F',3,[2,2,2,4]), ('T',4,[2,2,2,4],6), ('F',4,[2,2,2]), ('T',5,[2,2,2],3)]`, $e_Z=[0,2,4,6,8,10]$. Note $a_{\max}=10>9=n$ here. Whether $a_{\max}\le2m$ (or $\le C\cdot$#points) holds is open; the codimension-$2$ runs `fc=22` (Section 4.4) probe it.

## 5. Answer: does a_max stay <= 6?

**No. It tracks the number of levels, provided no level is too small** (Computed for $L\le9$; route 03's Theorem 3.2 (S0663) proves it for its two-strand chains, and Section 4.5 confirms that theorem's values for $L=2,\dots,8$ with independent code).
- *"Sign chains have $a_{\max}\le6$": Refuted (Computed).* $a_{\max}=8$ appears already in the round-28 constructions with $m=6$ ($9$ qubits, five levels, 12 of 559 chains), and the half-flip chains give $a_{\max}=2L$ for every $L\le9$.
- *S0426 ($A(M)\le2\log_2M$): Refuted (Computed, three independent checks).* $A(22)\ge10>8.92$ (10 qubits; Section 4.3). With route 03: $A(14)\ge8>7.61$. Along the half-flip family $A(4L+2)\ge2L$ ($L\le9$), along the two-strand family $A(4L+2)\ge2L+2$ ($L\le8$ computed, all $L$ by S0663): $A(M)$ is at least linear on these $M$.
- *Depth versus qubits.* $a_{\max}=2L$ on $n=L+2+\lceil\log_2(L+1)\rceil$ qubits: $a_{\max}\approx2n-2\log_2n$; $a_{\max}>n$ at $(n,a_{\max})=(9,10)$ (trial 591), $(11,12)$, $(12,14)$, $(14,16)$, $(15,18)$. In every family the depth is limited by **room** (how many levels fit before the level sets shrink to points), i.e. by the number of points per level, not by the lattice: the lattice $L_S$ catches up only at level $0$ (matching, Observation 3.1) and at small bottom levels.
- *Base dimension.* Route 03's room law $a_{\max}\le2(m-2)$ (S0669) is **refuted** at $m=6$ ($10$) and $m=7$ ($12$) by codimension-$2$ levels (Section 4.6). A weaker room law in terms of $2^m$ (S0669's Description: $\le2(2^m-2)$) is consistent with all data.
- *Not touched:* $A_{01}$ (our targets $t=\pm\mathbf 1_{Z_L}$ have $3$ points and rank $\le2$, so $V$ is far from rank-attaining), S0131 (the spans are not rigid: $|\Sigma|>M$), S0112, S0587.

For the dichotomy of the brief: its second horn holds unconditionally, in the strong form "dimension $O(n)$, depth about $2n$" (also route 03). The universal route through $A(M)$, or through any bound $a_{\max}\le f(n,M)$ with $f\le n^{1-\delta}$ at polynomial $M$, is dead; only target-specific levers ($A_{01}$ with rank attainment, the structure of $\mathbf 1_{\Lambda_k}$) remain.

## 6. Proposed cards

In `attacks/round29-depth/cards-02/` (ids S0640 to S0642 used), with `SETTLES.md`:
- **S0640** (computation, proved): half-flip sign chains have exact $a_{\max}=2L$ for $1\le L\le9$ at $M=4L+2$ on $L+2+\lceil\log_2(L+1)\rceil$ qubits; in particular $A(22)\ge10$, refuting S0426 independently of route 03.
- **S0641** (computation, proved): independent exact check of route 03's two-strand chains (S0662, S0663): $a_{\max}=2L+2$, $|\Sigma|=6L$ for $L=2,\dots,8$.
- **S0642** (computation, proved): a sign chain on base $\mathbb F_2^6$ ($9$ qubits, $M=30$) with $a_{\max}=10$, and one on $\mathbb F_2^7$ ($10$ qubits, $M=40$) with $a_{\max}=12$: refutes S0669 and $a_{\max}\le n$ at $n=9$.
- No card for Observation 3.1: it is the level-$0$ case of route 03's S0660 (Prop 4.1).

## Hand-back

**Results.**
1. **Exact enumerator (Computed, validated).** `scripts/r29_02_rays.py`: closed atom-union flats by BFS over closures, rigorous mod-$p$ zero filter, exact fraction-free $V_F$, exact DFS over $\mu_4$ pivot values. It matches `sigma_and_amax` on 327 random spans ($M\le7$, $4$ to $5$ qubits), the round-28 support routine on 337 chains (190/190, 147/147 per trial), S0560 (12 of 24 $M=6$ chains with $a_{\max}=4$, $|\Sigma|=6$) and S0561 ($a_{\max}=6$, 14 rays). $<1$ s per chain at $M\le40$, $n\le16$.
2. **Sign chains do not stop at 6 (Refuted, Computed).** Already the round-28 random constructions reach $8$ on $m=6$ (9 qubits), $10$ (trial 591, $m=6$, $M=30$) and $12$ (trial 1954, $m=7$, $M=40$).
3. **Half-flip chains: $a_{\max}=2L$ exactly for $L\le9$ (Computed, S0640),** $M=4L+2$, $n=L+2+\lceil\log_2(L+1)\rceil$; only level $0$ is lost (Observation 3.1 = level-0 case of route 03's S0660). The collapse in round 28 was from the bottom (levels shrinking to points), not a lattice catch-up.
4. **S0426 refuted (Computed, S0640):** $A(22)\ge10>8.92$, triple-checked (two independent ray enumerations, two independent lattice codes, referee Clifford test). Route 03 gives $A(14)\ge8$ by proof.
5. **Route 03's two-strand chains (S0663): all predicted values confirmed by independent code (Computed, S0641),** $L=2..8$: $a_{\max}=2L+2$, $|\Sigma|=6L$, $e^{\min}(t_k)=2(k+1)$.
6. **Room law S0669 ($a_{\max}\le2(m-2)$) refuted (Computed, S0642)** at $m=6,7$; and $a_{\max}\le n$ fails at $n=9$ ($10$).
7. **Answer to the route question:** $a_{\max}$ tracks the number of levels (2 per level beyond level 0), which is bounded by room in the base (points per level); per qubit, $a_{\max}\approx2n-2\log_2n$; in $M$, linear ($\approx M/2$).

**Dichotomy.** The second horn holds: spans of dimension $O(n)$ on $n$ qubits with $a_{\max}\approx2n$ exist. Any universal route through $A(M)$ or $a_{\max}\le f(n,M)$ with $f\le n^{1-\delta}$ is dead. Not touched: $A_{01}$ (chain targets have rank $\le2$, $V$ not rank-attaining), S0131 (not rigid), S0112, S0587.

**Next step.** (a) Does any rank-attaining span of a $0/1$ target contain a live chain (route 03's S0670)? A search: take $t=\mathbf 1_{Z_L}$-like targets with $\chi(t)=M$ and test whether chain spans attain rank. (b) A room law in terms of points ($a_{\max}\le2\log_{4/3}(\#\text{points})$ or similar) for sign chains. (c) Fold the levels into two slices to lower $n$ (would push $a_{\max}/n$ towards $2$ faster).

**Coordinator: box logs to copy back** (`~/stabrank-research/logs/`): `r29_02_halving_scan.log`, `r29_02_check03.log`, `r29_02_verify_L4_s3005_t1.log`, `r29_02_verify_L5_s3001_t2.log`, `r29_02_verify_L5_s2902_t591.log`, `r29_02_verify_L6_s3002_t0.log`, `r29_02_verify_L6_s2903_t1954.log`, `r29_02_verify_L6_s2903_t1954_B.log`, and all `r29_02_chain_*.log`. One (B) cross-check (`r29_02_verify_L6_s3002_t0.log`, 11 qubits) and two random runs (`r29_02_chain_L5_m5_fc22.log`, `r29_02_chain_L6_m6_mf6.log`) were still running at hand-back; their (A)/(C) values are already recorded.

**Needs.** Referee for S0640 to S0642 (rebuild from seeds or the dumps in `data/`). Route 04: S0642 gives $a_{\max}>n$ at $n=9$. Route 05: any gap/halving lemma must allow $a_{\max}$ linear in $M$ at multiplicity $3$.
