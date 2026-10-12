# Route 31: stabilizer rank of route 23's full-depth 0/1 fan vectors

**Status (2026-10-10, done):** the obstruction dissolves. Every $0/1$ vector of route 23's fan spans has $\chi(t)<M$. At $M=6$: $\chi(t)\le5$, $\chi(a)=2$, $\chi(b)=3$, $3\le\chi(t)\le5$ (exact value open). At $M=10$: $\le9$. At $M=22$: $\le19$. Proved in general by the paired edge count (Theorem 2.1, S1220) and Corollary 2.2 (S1221: S1063 is answered no for that family). S0925 stays open; residual question S1222. Ids S1220 to S1222, cards in `cards-31/`.

## 1. The instance (M = 6, n = 6)
`scripts/r29_31_inst.py 5 1 2 1 3 7 h attacks/round29-depth/data/r29_31_M6.json` rebuilds route 23's spans exactly (`r29_23_fan.build`, same rng stream): 3 spans, $|\Sigma(V)|=6$, $a_{\max}=4$; $4+4+8=16$ vectors with $e^{\min}(V,t)=4$ and $\min(\mathrm{UB16},\mathrm{DP})=6$. `scripts/r29_31_show.py` describes them: level qubit $k$ = bit 5, $t=|0\rangle a+|1\rangle b$; in trials 0, 1 $a=\mathbf 1-\mathbf 1_{F}$ ($F$ a 3-flat), in trial 2 $a=\mathbf 1_{N_0}$ or $\mathbf 1_{Z_0}$ ($Z_0=F_1\sqcup F_2$ the root quadric); always $b=\mathbf 1_{Y_1}+\mathbf 1_{Y_2}$, $Y_j$ a level set of $(-1)^{\ell_1\ell_2+\ell_3}$ on the leaf $3$-flat $T_j$ ($8$ points, hull $5$). $\chi(a)=2$ in all cases.

**Observation (the cross-leaf merge; Proved, elementary).** A level set $Y$ of $\ell_1\ell_2+\ell_3$ on a $3$-flat $T$ is a frame: $4$ affinely independent points $p_0..p_3$. Its $6$ differences $p_i+p_j$ are distinct and are exactly the nonzero vectors of $\vec T$ except $\sigma=p_0+p_1+p_2+p_3$; each $d\ne\sigma$ splits $Y$ into a line of direction $d$ and a line of direction $d+\sigma$. Two lines of the same direction $d$ in disjoint flats form a $2$-flat. Hence if $d\in\vec T_1\cap\vec T_2\setminus\{0,\sigma_1,\sigma_2\}$, then
$$\mathbf 1_{Y_1}+\mathbf 1_{Y_2}=\mathbf 1_{L_1\cup L_2}+\mathbf 1_{L'_1}+\mathbf 1_{L'_2},\qquad \chi(b)\le3 .$$
In the $M=6$ spans $\dim(\vec T_1\cap\vec T_2)=2$ (the two root flats $F_1,F_2$ of $Z_0$ share a $2$-dim direction space; $T_j=F_j+c_j$), so $3$ nonzero common directions, at most $2$ excluded: such $d$ always exists. So $\chi(t)\le\chi(a)+\chi(b)\le2+3=5<6=M$.

**Computed 1.1 (M = 6).** `uv run --with numpy python -W ignore scripts/r29_31_ub_main.py attacks/round29-depth/data/r29_31_M6.json 1000 all`: for every $0/1$ vector of the three spans ($15,15,27$) an explicit decomposition (Lemma 2.1 scheme over all $\beta$, every $1$- or $2$-term form of every indicator piece, then greedy merging of two terms whose sum is $0$ or a stabilizer multiple), re-verified exactly (sum $=t$, every term a stabilizer multiple, `r29_31_lib.is_stab_multiple`). All $16$ not-excluded vectors ($e^{\min}=4$, old bound $6$): **$5$ terms**. (Old bound $5$ $\to$ $4$, old $4\to3$ as well.)

## 2. The paired edge count (general fans)

Conventions of route 23 Section 1 (S1060): a chain with (i), (iii), budget $M=2\beta_0+2E$; spine = root and non-leaf blocks; for a leaf $j$ with parent $p$: parent cell $F_j\subseteq Z_p$ at level $L-1$, leaf $T_j=F_j+c_j$, $g_j=t|_{F_j}$; *half-block* leaf: $t\mathbf 1_{T_j}=\mathbf 1_{Y_j}$, $Y_j$ a level set of $u'_j$; *constant* leaf: $t$ constant ($=z_j$) on $T_j$ (by route 16 Lemma 3.1 these are the only patterns). A *parallel pairing* is a set of disjoint pairs $\{j,j'\}$ of leaves with $F_j,F_{j'}$ parallel (same direction space).

**Theorem 2.1 (paired edge count). Proved.** For every $0/1$ vector $t\in V$ and every parallel pairing,
$$\chi(t)\ \le\ M-\#\text{spine}+u,\qquad u=\#\{\text{unpaired half-block leaves }j\text{ with }Y_j,\ T_j\setminus Y_j\text{ non-flat and }g_j\neq n_{p(j)}\}.$$
*Proof.* Route 23's scheme with $\beta_p=n_p$ on every spine block (no corrections): root $n_0\mathbf 1_{T_0}$ ($\le1$), each non-root spine block its edge group ($\le1$, Lemma 1.1 = S1060): spine cost $\le\#$spine, budget $2\#$spine. Constant leaf: $\beta_j=z_j$, residual $0$, edge $\le1$. Half-block leaf: $\beta_j=0$, edge $(g_j-n_p)\mathbf 1_{F_j}$ ($0$ or $\pm\mathbf 1_{F_j}$), residual $\mathbf 1_{Y_j}=\frac12\mathbf 1_{T_j}+\frac12 s_j$, $s_j=2\mathbf 1_{Y_j}-\mathbf 1_{T_j}=\pm(-1)^{q_j}\mathbf 1_{T_j}$ a stabilizer state; cost $\le3$, and $\le2$ if $g_j=n_p$ or a level set is flat. For a pair $\{j,j'\}$: $F_j\sqcup F_{j'}$ and $T_j\sqcup T_{j'}$ are flats (disjoint parallel flats $A$, $A+c$ form the flat $A+\{0,c\}$, in which they are the two cosets of a hyperplane). Hence $\epsilon\mathbf 1_{F_j}+\epsilon'\mathbf 1_{F_{j'}}$ ($\epsilon,\epsilon'\in\{0,\pm1\}$) is $0$ or one stabilizer state (route 16 Lemma 2.1: $\pm1$ on two hyperplane cosets), and $\frac12(\mathbf 1_{T_j}+\mathbf 1_{T_{j'}})$ is one. Pair costs: half/half $\le1+(1+2)=4$; half/constant $\le3+1=4$; constant/constant $\le2$. Budget $4$ per pair, $2$ per unpaired leaf, which overspends by at most $1$, and only when counted in $u$. Sum and use subadditivity of $\chi$. $\square$

**Corollary 2.2 (route 23's fans are never rank-attaining for 0/1 vectors). Proved.** In the family of `r29_23_fan.build` ($2$ strands, $L\ge1$ levels with half steps, at level $L-1$ each strand flat split by repeated halving into $s=2^h$ cosets, leaves $T=F+c$ with $u'=e(-1)^{\ell_1\ell_2+\ell_3}$), $M=4L-2+4s$, $\#\text{spine}=2L-1$, and every $0/1$ vector $t\in V$ has
- $s\ge2$: $\chi(t)\le M-(2L-1)$ (the two cosets of the last halving are parallel siblings: a perfect parallel pairing, $u=0$);
- $s=1$, $L\ge2$: $\chi(t)\le M-(2L-1)+2\le M-1$;
- $s=1$, $L=1$, $m=5$, $q_0=\ell_0\ell_1+\ell_2$ with $\ell_0,\ell_1,\ell_2$ independent (the $M=6$ instance). Every $3$-flat inside $Z_0=\{\ell_2=\ell_0\ell_1\}$ lies in $\{\ell_0=c\}$, $\{\ell_1=c\}$ or $\{\ell_0+\ell_1=c\}$, so its direction space contains $K=\ker\ell_0\cap\ker\ell_1\cap\ker\ell_2$, which has dimension $2$. Then: $\chi(t)\le\chi(a)+\chi(b)\le2+3=5=M-1$ (Section 1: $a=n_0\mathbf 1_{N_0}+g_1\mathbf 1_{F_1}+g_2\mathbf 1_{F_2}$ is $0/1$ with $\chi(a)\le2$ in every case, $Z_0=F_1\sqcup F_2$ and $N_0$ are unions of two flats; $b$ = two leaf patterns, each $0$, a $3$-flat or a frame, $\chi(b)\le3$ by the cross-leaf line merge).

So **no $0/1$ vector of any span of this family is rank-attaining**, for every $L$ and $s$: Question 5.1 of route 23 (S1063) has answer **no** for this family, and the obstruction to S0925 dissolves. The merge is exactly the "global argument across leaves" route 23 asked for: the leaf halves $\frac12\mathbf 1_{T}$ of parallel leaves fuse, and so do the edges $\pm\mathbf 1_F$ of parallel parent cells.

*Remark 2.3 (what is left of Question 5.1; Sketch).* Theorem 2.1 holds for any chain with (i), (iii) and any leaf quadratics. A fan escapes it only if many doubly non-flat half-block leaves with $g_j\ne n_p$ cannot be paired in parallel, i.e. their parent cells are pairwise non-parallel; with $\#$spine $=2L-1$ one needs $u\ge2L-1$ such leaves. In a partition of $Z_p$ into flats, same-dimension cells are often but not always parallel; whether a non-pairable fan can carry full depth is the residual form of S1063 (proposed card S1222).

## 3. Exact rank at M = 6: lower bounds

**Proved (S0180 + exhaustive flats).** For all $16$ not-excluded vectors, $\chi(b)=3$ and $\chi(a)=2$: `uv run --with numpy python scripts/r29_31_chib.py attacks/round29-depth/data/r29_31_M6.json` tests all three rank-$2$ shapes of S0180 (difference $A_2\setminus A_1$ of codimension $\ge2$; symmetric difference of incomparable flats; degree-$2$ indicator on a flat $\supsetneq S$) against all $2451$ flats of $\mathbb F_2^5$: $a$ is a symmetric difference ($\mathbf 1_{A}+\mathbf 1_{B}$, $A$ a $3$-flat, $B$ a $4$-flat), $b$ has none (largest flat inside $\mathrm{supp}\,b$ has $4$ points, the merged $2$-flat). Hence $3\le\chi(t)\le5$ (restriction, S0373(1)).

## 4. Is chi(t) = 3? (slice lemma with $b$)

Since $\chi(b)=3$, S0373(4) with the slices exchanged says: $\chi(t)=3$ iff some $3$-term decomposition $b=\sum c_jv_j$ lifts, $a=\sum c_j\mu_jP_jv_j$ ($\mu_j\in\{0\}\cup\mu_4$, $P_j$ Pauli on $5$ qubits). `scripts/r29_31_b3_main.py` (box) lists **all** $3$-dimensional stabilizer spans containing $b$ by `r28_03_spans.spans(b,S,3)`. Completeness: some ray of $V$ covers a fixed $x_0\in\mathrm{supp}\,b$; because $\chi(b)=3$, $\mathrm{span}(b,s_1)$ contains no second ray, so the rest of $V$ is a class of $\ge2$ rays with equal canonical image mod $\mathrm{span}(b,s_1)$. The group $D$ of diagonal Clifford phases trivial on $\mathrm{supp}\,b$ fixes $b$ and every point ($|D|=256$, $8$ generators), so $s_1$ runs over $D$-orbit representatives of the rays covering $x_0$ ($17481$ of $1640925$), and the spans found are closed under $D$ afterwards. Then every independent triple of rays, exact coefficients, and all $129^3$ twist lifts are tested (hash meet-in-the-middle, exact verification; `r28_03_lift.lifts`). **Not completed.** Launched on the box for trial 0, vector 0 (`ssh stabrank-r28 'cd ~/stabrank-research && nohup python3 -u scripts/r29_31_b3_main.py data 0 0 8 > logs/r29_31_b3_t0v0.log 2>&1 < /dev/null &'`). The setup ran ($2423520$ rays, $|D|=256$, $17481$ orbit representatives at $182$ s). The span step then needed about $8.6$ GB per worker, and the box was at load $60$ from other jobs, so the estimate was over $10$ h. I stopped it after about $5$ min with no span results. Scripts `r29_31_b3.py`, `r29_31_b3_main.py`, `r29_31_stab5.py`, `r29_31_data.py` are on the box for a rerun on a quiet box (chunk the residual to cut memory; adding affine symmetries of $\mathrm{supp}\,b$ would shrink the orbit count further).

Even when it finishes, this test only bounds $\chi(t)$ from below ($\ge4$ if no lift). Excluding $4$ terms would need non-optimal decompositions of a slice ($\chi(a)=2<4$, $\chi(b)=3<4$). **Exact value: open, $3\le\chi(t)\le5$. It is not needed for S0925.**

## 5. Verdict for M = 6

**Proved:** every $0/1$ vector of the three $M=6$ spans has $\chi(t)\le5<M$ (Corollary 2.2, third case; explicit decompositions verified, Computed 1.1). In particular none of the $16$ vectors with $e^{\min}(V,t)=4$ is rank-attaining in $V$, so these spans are **not** rank-attaining spans of $0/1$ targets and say nothing against S0925. Exact: $\chi(a)=2$, $\chi(b)=3$ (Proved), $3\le\chi(t)\le5$.

## 6. M = 10 and M = 22

**Computed 6.1.** `uv run --with numpy python -W ignore scripts/r29_31_pair.py attacks/round29-depth/data/r29_31_M10.json q 4` (spans of `r29_23_dp.py 6 1 2 2 6 3 h`, dumped by `r29_31_inst.py 6 1 2 2 6 3 h .../r29_31_M10.json`: $4$ spans, $M=10$, $\#$spine $=1$). Every $0/1$ vector (all $47,47,47,99$) gets an exactly verified decomposition with $\le9=M-1$ terms; the $16,32,16,32$ not-excluded vectors ($e^{\min}=4$ in trials 2 to 4, $2$ in trial 5) get $8$ or $9$. This matches Corollary 2.2 ($s=2$: $\chi\le M-1$).

**Computed 6.2.** $M=22$ ($L=2$, $s=4$, $10$ qubits, $\#$spine $=3$): watchdog `scripts/r29_31_inst.py 8 2 2 4 16 29 h attacks/round29-depth/data/r29_31_M22.json` (log `logs/r29_31_inst.log`: the same $15$ spans as route 23, $256$ to $1024$ not-excluded vectors of depth $6$ in $11$ of them), then watchdog `scripts/r29_31_pair.py attacks/round29-depth/data/r29_31_M22.json q 2 deep` (log `logs/r29_31_pair_M22.log`, peak $0.46$ GiB). In all $11$ spans with not-excluded vectors, every full-depth ($e^{\min}=6$) vector gets an exactly verified decomposition with $16$ to $19$ terms; the maximum is $19=M-3$ (trials 9, 13), and most vectors have $17$ or $18$. Corollary 2.2 predicts $\le19$; the greedy merge sometimes beats it.

## 7. Consequences for S0925, S0627

- S1063 (route 23 Question 5.1): **answered no** for route 23's whole family (all $L$, $s$): Corollary 2.2. Card S1221. What remains is the unpairable-fan case, S1222.
- S0925: stays `stated`; the only explicit linear-depth obstruction found so far is gone. The new lever is global but still elementary: fuse parallel leaves. The spine count of S1060 and S1061 plus Theorem 2.1 reduces any chain counterexample to S1222.
- S0627 and $e^{\min}(t)$ over all rank-attaining spans: nothing to check. These $t$ have $\chi(t)<\dim V$, so $V$ is not among their rank-attaining spans. Their own rank-attaining spans have dimension $\le5$ (or $\le M-1$) and were not enumerated.
- Not used: the $\mathbb F_2$ shadow rank. It applies only to depth $\le1$ decompositions (S0346(1)), and no lower bound here needed it.

## Commands and logs

All runs start from the repo root. New scripts: `r29_31_inst.py` (dump of route 23's spans and their not-excluded vectors, using the same builder and rng as `r29_23_dp.py`), `r29_31_show.py`, `r29_31_lib.py` (exact stabilizer-multiple test), `r29_31_ub.py` + `r29_31_ub_main.py` (all-$\beta$ / all-forms merged decompositions), `r29_31_pair.py` (Theorem 2.1 scheme + merging), `r29_31_chib.py` (S0180 rank-$2$ test), `r29_31_b3.py`, `r29_31_b3_main.py`, `r29_31_stab5.py`, `r29_31_mkdata.py` → `r29_31_data.py` (box lift test, not completed).
- Direct: `uv run --with numpy python scripts/r29_31_inst.py 5 1 2 1 3 7 h attacks/round29-depth/data/r29_31_M6.json`; `... r29_31_inst.py 6 1 2 2 6 3 h .../r29_31_M10.json`; `... r29_31_show.py .../r29_31_M6.json`; `... -W ignore scripts/r29_31_ub_main.py .../r29_31_M6.json 1000 all`; `... -W ignore scripts/r29_31_pair.py .../r29_31_M6.json l 4`; `... -W ignore scripts/r29_31_pair.py .../r29_31_M10.json q 4`; `... r29_31_chib.py .../r29_31_M6.json`.
- Watchdog (`--gib 4 --floor 6`): `r29_31_inst.py 8 2 2 4 16 29 h .../r29_31_M22.json` (log `logs/r29_31_inst.log`, peak $0.18$ GiB); `r29_31_pair.py .../r29_31_M22.json q 2 deep` (log `logs/r29_31_pair_M22.log`). An earlier direct run of `r29_31_ub_main.py` on M10 was too slow and was stopped (superseded by `r29_31_pair.py`).
- Box: the four uploads (one rsync each) and the stopped launch of Section 4. No box log worth copying (setup lines only: rays $2423520$, $|D|=256$, $8$ generators, $17481$ reps at $182$ s).

## Hand-back

Status: done. Route 23's obstruction to S0925 **dissolves**: no fan vector is rank-attaining. S0925 stays open. Ids S1220 to S1222, cards in `cards-31/`, `SETTLES.md`.

1. **M = 6 (Proved + Computed).** All $16$ vectors with $e^{\min}(V,t)=4$ in the three spans have $\chi(t)\le5<6$.
   - Mechanism: the level-$1$ slice $b=\mathbf 1_{Y_1}+\mathbf 1_{Y_2}$ is two frames in leaf $3$-flats whose direction spaces share a $2$-dim subspace. Two lines of a common direction $d\ne\sigma_1,\sigma_2$ fuse into one $2$-flat, so $\chi(b)\le3$, and $\chi(t)\le\chi(a)+\chi(b)\le2+3$.
   - Exact: $\chi(a)=2$, and $\chi(b)=3$ via S0180 against all $2451$ flats. So $3\le\chi(t)\le5$.
   - Explicit $\le5$-term decompositions of every $0/1$ vector are verified exactly.
2. **Theorem 2.1 (Proved; S1220), the paired edge count.** It holds in every chain with (i), (iii) and arbitrary quadratics, for every parallel pairing of leaves: $\chi(t)\le M-\#\mathrm{spine}+u$, where $u$ counts the unpaired, doubly non-flat, half-block leaves with $g\ne n_p$.
   - Parallel parent cells fuse their edges $\pm\mathbf 1_F$.
   - Parallel leaves fuse their halves $\frac12\mathbf 1_T$.
   - So a leaf pair never over-spends, and the spine still wastes one dimension per block.
3. **Corollary 2.2 (Proved; S1221).** Route 23's whole fan family (all $L$, $s=2^h$) has $\chi(t)\le M-(2L-1)$ for $s\ge2$ and $\le M-1$ for $s=1$. So **S1063 is answered no** for that family.
4. **Computed.** Every bound holds, with exactly verified decompositions:
   - $M=10$: every $0/1$ vector has $\le9$ terms.
   - $M=22$: all full-depth vectors of the $11$ unexcluded spans have $16$ to $19$ terms, against the bound $19=M-3$.
5. **Not done.** The exact $\chi(t)$ at $M=6$ ($3$, $4$ or $5$).
   - The box lift test that would give $\chi(t)\ge4$ is set up and correct by construction (Section 4). It needed more than $10$ h on the loaded box ($8.6$ GB per worker), so I stopped it.
   - Excluding $4$ terms needs non-optimal slice decompositions and was not attempted.
   - The exact value does not matter for S0925.
6. **S0627 and e_min(t):** nothing to check. These $V$ are not rank-attaining for their $t$.
7. **Residual question (S1222).** Can a chain carry at least $\#$spine over-spending leaves with pairwise non-parallel parent cells and still be rank-attaining at full depth? A no would prove S0925 for all chains satisfying (iii).
8. **Needs.** A referee for Theorem 2.1 and Corollary 2.2 (counting proofs, about 1 page). A rerun of `r29_31_b3_main.py` on a quiet box, only if the exact rank is wanted.
