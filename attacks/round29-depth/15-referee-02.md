**Status (2026-10-10, done):** route 02's three computation cards stand. S0640 Correct after fixes (finite computation; $T^0$ wording), S0641 Correct after fixes (`uses`), S0642 Correct; all SETTLES entries Correct, S0669 refuted confirmed. Independent code `scripts/r29_15_ref.py`; ids S0900 to S0919 unused.

# Route 15: referee of route 02 (sign-chain computations)

## Verdict table

| item | verdict | note |
|---|---|---|
| S0640 (half-flip chains, $a_{\max}=2L$, $L\le9$; $A(22)\ge10$) | **Correct after fixes** (applied) | values reproduced for every $L=1..9$ with independent code; Statement is a finite existential computation (say so); "two flats per partition" is false for $T^0=\{G_0\}$; Evidence command lacked the seed |
| S0641 (two-strand chains, $L=2..8$) | **Correct after fixes** (applied) | all values reproduced, $L=2..8$; add S0101 to `uses` ($e^{\min}$) |
| S0642 (base $\mathbb F_2^6$: $a_{\max}=10$; base $\mathbb F_2^7$: $12$) | **Correct** | both chains rebuilt with the round-28 constructor itself, Definition 2.3 verified from the pieces, $70$ / $130$ rays, $R/\varpi^{10}$ / $R/\varpi^{12}$ |
| SETTLES: S0426 refuted | **Correct** | $10>2\log_222=8.92$ |
| SETTLES: S0669 refuted | **Correct** (coordinator's status confirmed) | both chains are sign chains (Section 3); $10>8$, $12>10$ |
| SETTLES: S0388 note | **Correct** | finite data give only $C\ge18$; refutation is route 03's (S0663, S0666) |
| SETTLES: S0663, S0106 history notes | **Correct** | |

## 1. What each card states vs what was computed

- **S0640.** The Statement "for every $1\le L\le9$ there is a sign chain ..." is an existential claim over nine values of $L$; it is established by exhibiting one chain per $L$ (finite exact computation), not by a proof for general $L$ (the general-$L$ theorem for a related family is S0663). The Statement does not say this; it should. Witnesses with $m=L+2$, $M=4L+2$ (all re-computed here, Section 2): $L=1$ s3112 t0 ($m=3$), $L=2$ s3122 t1 ($m=4$, $M=10$), $L=3$ s3006 t1 (maxflats 2, $m=5$), $L=4$ s3005 t1, $L=5$ s3001 t2, $L=6$ s3002 t0, $L=7$ s3003 t4, $L=8$ s3004 t0, $L=9$ s3192 t2 ($m=11$, maxflats 3); all `same 1.0 0 0 21`. Qubits $n=m+\lceil\log_2(L+1)\rceil=L+2+\lceil\log_2(L+1)\rceil$: $4,6,7,9,10,11,12,14,15$, as stated. One inaccuracy: "two flats per partition" fails for the level-$0$ partition $T^0=\{G_0\}$ (one flat); with $|T^0|=1$ and two flats in every $F^k$ and $T^k$ ($k\ge1$), $M=2+2L+2L=4L+2$ as stated. "(also on $n+1$)" is true trivially ($V\otimes e_0$) and by the $m=L+3$ data. Corrected Statement (written into the card's Description): *For each $L\in\{1,\dots,9\}$ there is a sign chain ([[S0562]]) on base $\mathbb F_2^{L+2}$ with $L+1$ levels, $T^0=\{G_0\}$ and exactly two flats in every other partition ($T^k$, $k\ge1$, and $F^k$), multiplicity $3$, spanning $V$ with $\dim V=4L+2$ on $n=L+2+\lceil\log_2(L+1)\rceil$ qubits and $L_V/L_S(V)\cong R/\varpi^{2L}$, so $a_{\max}(V)=2L$ (exact finite computation, one explicit chain per $L$, listed in the Evidence). In particular $A(22)\ge10>2\log_222$ and $A(4L+2)\ge2L$ for $L\le9$.*
- **S0641.** Statement matches the computation exactly (route 03's constructor, the listed `m L trials seed rand` runs; $m=L+3$; $\dim V=4L+2$, $|\Sigma|=6L$, cyclic $L_V/L_S\cong R/\varpi^{2L+2}$, $e^{\min}(V,t_k)=2(k+1)$ for all $k$). Reproduced for every listed run (Section 2.3). It goes beyond S0663 in two exact respects (cyclicity of $L_V/L_S$, all level targets), which is fine for a computation card.
- **S0642.** Statement matches exactly: chain 1 has $6$ levels on $\mathbb F_2^6$ ($n=9$), $M=30$, $|\Sigma|=70$, $L_V/L_S\cong R/\varpi^{10}$; chain 2 has $7$ levels on $\mathbb F_2^7$ ($n=10$), $M=40$, $|\Sigma|=130$, $L_V/L_S\cong R/\varpi^{12}$; multiplicity $3$. Consequences: $2(m-2)=8<10$, $10<12$ (S0669 false), $a_{\max}=10>9=n$. Single explicit witnesses, so no finiteness caveat is needed.

## 2. Independent reproduction

### 2.1 Script `scripts/r29_15_ref.py` (own code; imports nothing from `r29_02_rays`, `r28_02_exact_support`, `r26_04_amax`, `r28_06_*`)

Only the *constructors* are borrowed (`r28_02_chain.build_chain` for `fc=0`, `r29_02_chain.build_chain_rec` for `fc=21`, `r29_03_halving.build` for two-strand chains); everything they output is re-checked. Steps, all exact:
1. Pieces from route 02's dump (own parser; dyadic float coefficients read as exact Fractions) or rebuilt; `dumpcompare` checks rebuilt $=$ dump.
2. Target $t=\sum c_b b$ over $\mathbb Q(i)$ with Fractions: integrality, support, values.
3. **Definition 2.3 of S0562**, checked from the pieces alone (Section 3).
4. Atoms = classes of equal exact signature on $U$; atom matrix $P$ ($K\times M$); exact left kernel $Y$ ($YP=0$), so $V$ in atom coordinates is exactly $\{z:Yz=0\}$.
5. **Atom-union flats, direction method.** A flat $S\subseteq\mathbb F_2^{m}\times\mathbb F_2^r$ projects onto a label flat $P$, and its slices are $c(y)+D$ for one subspace $D\le\mathbb F_2^m$ with $c$ affine mod $D$. The script runs over all subspaces $D$ (RREF enumeration, $\dim D\le\log_2\max_y|U_y|$), keeps at each level $y$ the cosets of $D$ that lie in $U_y$ and contain the level-$y$ slice of every atom they meet, then over all label flats $P\subseteq$ used labels and all affine choices of slices, and finally checks globally that every atom meeting $S$ lies in $S$. Complete by construction (every atom-union flat has this form; its slices satisfy the per-level test). Feasible for $m\le8$. Validated against brute force over **all** flats of $\mathbb F_2^n$ (`xflat`): $n=7$ ($55=55$), $n=8$ ($53=53$), identical sets.
6. **Rays on $S$**: exact RREF basis of $\{z\in\mathbb Q(i)^{A_S}:Y_{A_S}z=0\}$, all $4^d$ $\mu_4$-values of the free coordinates (a ray has unit values everywhere, so this is complete), unit test on the pivot coordinates, normalisation to $1$ on the first atom, then own Clifford test on the points ($e\equiv c+\sum a_jy_j+2\sum b_{jl}y_jy_l \bmod 4$ in flat coordinates).
7. **Smith exponents over $R=\mathbb Z[i]_{(1+i)}$**, own elimination mod $2^{2048}$ (global minimal-valuation pivot, exact division by $\varpi^e$ via $x\bar p/2^e$ times an odd inverse, precision tracked). exps of $L_V/L_S$ from the ray columns, exps_B from the piece columns, $e^{\min}(V,t)=\sum\mathrm{exps}(L_S)-\sum\mathrm{exps}(L_S+Rt)$ after checking $Yt=0$.
8. Alternative flat search `bfs` (own closure search, as an independent implementation of route 02's idea, for $m\ge9$); `both` runs both and compares the flat sets.

### 2.2 Results (laptop; commands in Section 5)

| chain | builder / source | $n$ | $M$ | $K$ | flats | $\lvert\Sigma\rvert$ | exps | $a_{\max}$ | exps_B max | $e^{\min}(t)$ | route 02 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| half-flip $L=3$ s3006 t1 $m=5$ | rec, fc21 | 7 | 14 | 16 | 55 | 23 | $[0^{13},6]$ | 6 | 8 | 6 | 23, 6, 6 |
| half-flip $L=3$ s3133 t4 $m=6$ | rec, fc21 | 8 | 18 | 22 | 53 | 28 | $[0^{17},6]$ | 6 | 8 | 6 | (scan) $6$ |
| half-flip $L=4$ s3005 t1 $m=6$ | rec, fc21 | 9 | 18 | 19 | 45 | 31 | $[0^{17},8]$ | 8 | 10 | 8 | 31, 8, 45 flats |
| **half-flip $L=5$ s3001 t2 $m=7$** | rec = dump | 10 | 22 | 23 | 55 | **37** | $[0^{21},10]$ | **10** | 12 | 10 | 37, 10 |
| **base $\mathbb F_2^6$, $L=5$ s2902 t591** | r28 builder = dump | 9 | 30 | 34 | 206 | **70** | $[0^{29},10]$ | **10** | 12 | 10 | 70, 10, 206 flats |
| **base $\mathbb F_2^7$, $L=6$ s2903 t1954** | r28 builder | 10 | 40 | 44 | 207 | **130** | $[0^{39},12]$ | **12** | 14 (sum 16) | 12 | 130, 12, 207 flats |

All: target integral with $\pm1$ values (3, 6, 3, 3, 3, 5 points), $t\in V$, rank of the pieces $=M$, every piece found among the rays, multiplicity $3$, Definition 2.3 satisfied. Rejected $\mu_4$ candidates (distinct up to $\mu_4$): $4,4,4,4,8,49$; route 02 reports $4$ and $8$ where it says. The $m=7$ chain, $L_V/L_S\cong R/\varpi^{12}$, is not presented-cyclic ($L_V/L_B$ has exponent sum $16$).

Two-strand chains (route 03's constructor, S0641), `two m L trials seed rand`: $m=5,L=2$: 6 chains, $n=7$, $M=10$, $|\Sigma|=12$, exps $[0^9,6]$, $e^{\min}(t_k)=[2,4,6]$; $m=6,L=3$: 4 chains, $n=8$, $M=14$, $18$ rays, $a_{\max}=8$, $[2,4,6,8]$; $m=7,L=4$: 2 chains, $n=10$, $M=18$, $24$ rays, $a_{\max}=10$, $[2,\dots,10]$. All as in S0641.

Per-level depths (own Smith code, $Z_k$ and $\epsilon_k$ re-derived from the pieces by the Definition 2.3 checker): $e^{\min}(V,\epsilon_k\mathbf 1_{Z_k\times k})=[0,2,4,6,8,10]$ for the $L=5$ half-flip chain and for the base-$\mathbb F_2^6$ chain, $[0,2,\dots,12]$ for the $L=6$ dump, $[0,2,\dots,16]$ for the $L=8$ dump: level $0$ is lost, every later level gains $2$, as route 02 says (Observation 3.1).

### 2.3 Larger chains (own closure search `bfs`, laptop dumps and box)

Completeness of the closure search (my implementation, `closure_flats`): for an atom-union flat $F\subseteq U$, choose atoms $a_1\in F$, $a_{i+1}\in F\setminus\mathrm{cl}(a_1,\dots,a_i)$; $\mathrm{cl}$ (iterate: affine hull of all points of the current atoms, then all atoms meeting it; fail if the hull leaves $U$) is monotone and every closure of atoms inside $F$ stays inside $F$ (the hull of points of $F$ lies in $F$, and $F$ is a union of atoms), so the chain ends at $F$, and the search from every $\mathrm{cl}(a)$ with successors $\mathrm{cl}(G\cup\{b\})$ visits it. The same argument proves route 02's `AtomFlats.all_closed` complete (its `closure` is the same map; its early exit when $2^{\dim}>|U|$ is sound). Agreement direction vs closure: identical flat sets on every chain where both ran ($n=9$: $45$, $206$; $n=11$: $65$ for half-flip $L=6$, $m=8$, $417199$ subspaces; $n=11$: $51$ for two-strand $L=5$).

| chain | $n$ | $M$ | chains | flats | $\lvert\Sigma\rvert$ | exps | $e^{\min}(t)$ | exps_B |
|---|---|---|---|---|---|---|---|---|
| half-flip $L=6$ s3002 t0 dump (laptop, bfs) | 11 | 26 | 1 | 65 | 43 | $[0^{25},12]$ | 12 | max = sum = 14 |
| half-flip $L=6$ s3002 t0, t2 (box, both) | 11 | 26 | 2 | 65 | 43 | $[0^{25},12]$ | 12 | 14 |
| half-flip $L=7$ s3003, m 9 (box, bfs), trials 4,5,7,14,15,17,24,28 | 12 | 30 | 8 | 75 | 49 | $[0^{29},14]$ | 14 | 16 |
| half-flip $L=8$ s3004 t0 dump (laptop) + trials 0,2,3,4,7,10 (box) | 14 | 34 | 6 | 85 | 55 | $[0^{33},16]$ | 16 | 18 |
| half-flip $L=9$ s3192 $m=11$ maxflats 3 (box), trials 2,18,24 / 7 | 15 | 38 / 40 | 3 / 1 | 95 | 61 | $[0^{M-1},18]$ | 18 | 20 |
| two-strand $m=8,L=5$ seed 4 (box, both) | 11 | 22 | 4 | 51 | 30 | $[0^{21},12]$ | $[2,\dots,12]$ | |
| two-strand $m=9,L=6$ seed 5 (box, bfs) | 12 | 26 | 3 | 61 | 36 | $[0^{25},14]$ | $[2,\dots,14]$ | |
| two-strand $m=10,L=7$ seed 6 | 13 | 30 | 2 | 71 | 42 | $[0^{29},16]$ | $[2,\dots,16]$ | |
| two-strand $m=11,L=8$ seed 7 | 15 | 34 | 2 | 81 | 48 | $[0^{33},18]$ | $[2,\dots,18]$ | |

Every chain: Definition 2.3 satisfied (half-flip), multiplicity $3$, target integral, $t\in V$, all pieces among the rays. So $a_{\max}=2L$ for every $L=1..9$ (half-flip, $32$ chains checked here) and $a_{\max}=2L+2$, $|\Sigma|=6L$ for $L=2..8$ (two-strand, all $23$ chains of S0641's runs). Smith exponents are those of the ray matrix over $R$, computed by own code, so independent of `smith_exponents` and of `r28_06_lattice`.

## 3. Definition 2.3 of S0562 for the m=6, m=7 chains (S0669 refutation)

Both chains were rebuilt with the **round-28 constructor** `r28_02_chain.build_chain` (not route 02's copy; for chain 1 the rebuild equals route 02's dump exactly), so they are sign chains in the sense of the code S0562 cites. Independently, `check_def23` verifies Definition 2.3 from the pieces alone (base $=$ low $m$ bits, level $=$ high bits): every piece lives on one level or on two consecutive levels; level $0$: $T^0=\{G_0\}$, $G_0=\mathbb F_2^m$, $\epsilon_0\equiv1$, $u^0=\mathbf 1_{G_0\times0}$, $u'^0$ on the same support; every $u'^k_a$ is $\pm1$-valued on a flat $T^k_a$ and passes the Clifford test, so it is $(-1)^{q}$ with $q$ quadratic; the $T^k_a$ partition $G_k$; $Z_k=\{\epsilon_k=(-1)^{q}\}$ recomputed; every $B^k_j$ has a level-$k$ part $F^k_j$ that is a flat with constant sign equal to $\epsilon_k$, and a level-$(k+1)$ part that is a translate $F^k_j+c_j$ with constant sign $e_j$; the $F^k_j$ partition $Z_k$, the translates are pairwise disjoint and their union is $G_{k+1}$ (then $\epsilon_{k+1}=e_j$, used for the next level); coefficients are exactly $c_k=(-1)^k2^{k-L-1}$ on the level-$k$ single-level pieces and on $B^{k-1}$; multiplicity $\le3$ (it is $3$); the exact sum is $\pm\epsilon_L\mathbf 1_{Z_L\times L}$ (support equal to $Z_L\times L$, constant ratio); $M=\#u^0+\#u'+\#B$. **No errors** for chain 1 (structure `T0 [64] 48, F0 [16,32], T1 [16,32] 24, F1 [8,16], T2 [8,16] 14, F2 [2,4,8], T3 10, F3 [2,2,2,4], T4 6, F4 [2,2,2], T5 3`; $1+15+14=30$) and chain 2 (`T0 [128] 96, F0 [32,64], T1 48, F1 [16,32], T2 32, F2 [8,8,16], T3 18, F3 [2,4,4,8], T4 12, F4 [2,2,4,4], T5 9, F5 [1,2,2,4], T6 5`; $1+20+19=40$; target $5$ points, values $\pm1$). Chain 2 contains $0$-dimensional flats (a single point in $F^5$ and $T^6$); Definition 2.3 allows them ("flats"). The same check passes on all $32$ half-flip chains.

**S0669** (every sign chain on base $\mathbb F_2^m$ has $a_{\max}\le2(m-2)$): false at $m=6$ ($10>8$) and $m=7$ ($12>10$). **The coordinator's `refuted` is confirmed.** Suggested Evidence/History addition: "independently re-checked by round 29 route 15 (`attacks/round29-depth/15-referee-02.md`): Definition 2.3 verified from the pieces, chains rebuilt with `r28_02_chain.build_chain`, $70$/$130$ rays and $R/\varpi^{10}$, $R/\varpi^{12}$ by a fourth, independent enumeration". Note: S0669's Evidence counts `r29_12_load02.py` as a third enumeration; it calls the round-28 support routine, i.e. the same method as route 02's check (B). The present check is the first fully separate one for chain 2.

## 4. Frontmatter hygiene

- All three: `kind: computation`, `round` right, ASCII titles, math in `$...$`, no `lean:` lines, ids inside S0640 to S0659. `uses` cards exist and are definition/refereed: S0100 (def), S0101 (refereed), S0392 (def), S0562 (def), S0662 (def, refereed).
- S0640: `uses` complete (S0101 for $e^{\min}$, S0392 for $A$). Evidence command `r29_02_chain.py 5 3 30 3 7 ...` drops the seed: it is `5 3 3001 30 3 7 same 1.0 0 0 21` (fixed).
- S0641: Statement uses $e^{\min}(V,t_k)$: add S0101 (fixed).
- S0642: fine.
- `proofs:` pointed at the route file only; added the scripts and this referee script for the computations (fixed in all three).
- Route file (not edited, other route's file): Section 4.2 writes trial 1954 as `7 2000 2903 48 4 7`; the first argument is $L=6$ (7 levels), as in Section 4.6 and S0642. Section 4.1's table header "levels" is $L+1$; consistent.

## 5. Commands and outputs

Laptop (`uv run --with numpy python scripts/r29_15_ref.py ...`, each $<2$ s unless noted):
- `xflat 3 3006 1 2 5 same 1.0 21`: "n=7 direction method 55 flats, brute force over all flats of F_2^n 55, equal: True"; `xflat 3 3133 4 3 6 same 1.0 21`: $n=8$, $53=53$, equal.
- `build 3 3006 1 2 5 same 1.0 21`; `build 3 3133 4 3 6 same 1.0 21`; `build 4 3005 1 2 6 same 1.0 21`; `scan 4 3005 6 2 6 same 1.0 21 3 both`; `scan 1 3112 30 3 3 same 1.0 21 3`; `scan 2 3122 30 3 4 same 1.0 21 3` (outputs in the tables; $L=1$: $|\Sigma|=13$, $[0^5,2]$; $L=2$: $M=10$: $17$ or $19$ rays, $[0^9,4]$; $M=12$: $19$ rays, $[0^{11},4]$).
- `build 5 3001 2 3 7 same 1.0 21 dumpcompare attacks/round29-depth/data/r29_02_chain_L5_s3001_t2.txt`: "rebuilt chain == dump: True", "|Sigma|=37 exps(L_V/L_S)={0: 21, 10: 1} a_max=10 exps_B max=12 (sum 12) t in V=True e_min(t)=10".
- `build 5 2902 591 4 6 same 0.95 0 dumpcompare attacks/round29-depth/data/r29_02_chain_L5_m6_s2902_t591.txt` (round-28 builder): "rebuilt chain == dump: True", "|Sigma|=70 exps(L_V/L_S)={0: 29, 10: 1} a_max=10".
- `dump attacks/round29-depth/data/r29_02_chain_L5_s3001_t2.txt 5 7`, `dump ..._L5_m6_s2902_t591.txt 5 6 both`, `dump ..._L6_s3002_t0.txt 6 8 bfs`, `dump ..._L8_s3004_t0.txt 8 10 bfs`: dump-only path (no builder), same values, per-level depths as in 2.2.
- Watchdog: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_15_ref.py build 6 2903 1954 4 7 same 0.95 0` (log `attacks/round29-depth/logs/r29_15_ref_m7.log`, peak 0.04 GiB, 1.1 s of evaluation): "|Sigma|=130 exps(L_V/L_S)={0: 39, 12: 1} a_max=12 exps_B max=14 (sum 16) t in V=True e_min(t)=12", Def 2.3 "errors=none multiplicity=3".
- `two 5 2 6 1 rand`, `two 6 3 4 2 rand`, `two 7 4 2 3 rand` (route 03's constructor).

Box (`rsync -a scripts/r29_15_ref.py stabrank-r28:~/stabrank-research/scripts/`, then `nohup python3 -u scripts/r29_15_ref.py ARGS > logs/r29_15_<tag>.log`): `scan 6 3002 30 2 8 same 1.0 21 2 both` (`r29_15_hf_L6.log`, 66 s per chain for the direction method over $417199$ subspaces), `scan 7 3003 30 2 9 same 1.0 21 8 bfs` (`r29_15_hf_L7.log`), `scan 8 3004 12 2 10 same 1.0 21 6 bfs` (`r29_15_hf_L8.log`), `scan 9 3192 30 3 11 same 1.0 21 4 bfs` (`r29_15_hf_L9.log`), `two 8 5 4 4 rand both` (`r29_15_two_L5.log`), `two 9 6 3 5 rand bfs`, `two 10 7 2 6 rand bfs`, `two 11 8 2 7 rand bfs` (`r29_15_two_L6.log` to `r29_15_two_L8.log`). Coordinator: copy these eight logs back. Ids S0900 to S0919: none used.

## Hand-back

1. **S0640: Correct after fixes (applied; status `refereed`).** $a_{\max}=2L$ reproduced for every $L=1,\dots,9$ ($32$ half-flip chains, $n=4$ to $15$, $M=6$ to $40$), always $L_V/L_S\cong R/\varpi^{2L}$, $L_V/L_B\cong R/\varpi^{2L+2}$ at $M=4L+2$, $e^{\min}(V,\epsilon_k\mathbf 1_{Z_k})=0,2,\dots,2L$. The S0426 counterexample (L5 s3001 t2, $n=10$, $M=22$): $37$ rays, $R/\varpi^{10}$, $e^{\min}(t)=10$; rebuild equals the dump. Fixes: the Statement is a **finite exact computation** (one witness per $L$, now listed in Evidence) and "two flats per partition" is false for $T^0=\{G_0\}$; corrected Statement written at the end of the Description (coordinator: if the card is not yet sealed, consider replacing the Statement by it before the first build); seed missing in an Evidence command; scripts added to `proofs`.
2. **S0641: Correct after fixes (applied; `refereed`).** All $23$ two-strand chains of the seven runs reproduced: $|\Sigma|=6L$, cyclic $R/\varpi^{2L+2}$, $e^{\min}(t_k)=2(k+1)$, $L=2..8$ ($n$ up to $15$). Fix: S0101 in `uses`.
3. **S0642: Correct (`refereed`).** Base $\mathbb F_2^6$ chain: $70$ rays, $R/\varpi^{10}$ on $9$ qubits; base $\mathbb F_2^7$ chain: $130$ rays, $R/\varpi^{12}$ on $10$ qubits. Both rebuilt with the round-28 constructor; Definition 2.3 of S0562 verified from the pieces (Section 3).
4. **SETTLES.md: all five entries Correct.** S0669 `refuted` (coordinator's status) **confirmed**: both counterexamples are sign chains; suggested Evidence line in Section 3. S0426 refuted ($10>8.92$).
5. **Method (independent of `r29_02_rays`, `r28_02_exact_support`, `r26_04_amax`, `r28_06_*`):** `scripts/r29_15_ref.py`. Own atoms and exact left kernel; atom-union flats by the direction method (subspace $D$ of the base, label flat, affine slice map; complete by construction; equal to brute force over all flats of $\mathbb F_2^n$ at $n=7,8$) and by an own closure search for $m\ge9$ (completeness argued in 2.3, which also proves route 02's `AtomFlats` complete; the two agree wherever both ran, up to $n=11$); rays by exact RREF plus $4^d$ $\mu_4$ enumeration and own Clifford test; Smith form over $R$ by own elimination mod $2^{2048}$.
6. Box logs to copy back: `~/stabrank-research/logs/r29_15_hf_L6.log` to `r29_15_hf_L9.log`, `r29_15_two_L5.log` to `r29_15_two_L8.log`. Laptop log `attacks/round29-depth/logs/r29_15_ref_m7.log`. Ids S0900 to S0919 unused. No ledger file edited.
