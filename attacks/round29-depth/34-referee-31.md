---
route: 34
round: 29
role: referee of route 31 (rank of fan-chain 0/1 vectors)
---
# Route 34: referee of route 31

Status (2026-10-10, done): S1220 Correct after fixes; S1221 Correct after fixes; S1222 well-posed after a fix (stays `stated`); SETTLES.md agreed, with one addition (Section 5). The fixes are applied to `cards-31/`; old and new texts are in Section 6. No id from S1280 to S1299 used.

## 1. Verdict table

| card | claim | verdict |
|---|---|---|
| S1220 | paired edge count $\chi(t)\le M-\#\mathrm{spine}+u$ | **Correct after fixes**: proof re-derived (Section 2), scheme rebuilt from scratch and verified exactly at $M=6,10,22$ (Section 4). Fix: convention for $n_p$ when $N_p=\emptyset$; `uses` completed. |
| S1221 | builder fans: $\chi(t)\le M-(2L-1)$ ($s\ge2$), $\le M-1$ ($s=1$) | **Correct after fixes**: all three cases re-derived (Section 3), M = 6 re-verified with my own code. Fix: the Statement said "all $16$ vectors with $e^{\min}(V,t)=4$". There are $32$. The $16$ meant are those route 23 left open, and the other $16$ have $\chi(a)\le1$. The $s=L=1$ scope is reworded; `uses` completed; Evidence at M = 22 made precise. |
| S1222 | residual question | **Well-posed after a fix**, stays `stated`. The parenthetical "pairwise non-parallel, so that no parallel pairing reduces $u$" was false: an over-spending leaf can pair with a parallel non-over-spending leaf. It is replaced by the exact pairing count. The Description overclaimed that a no proves S0925 on chains. |
| SETTLES.md | S1063 answered no for the family; S0925 unchanged | **Agreed.** Addition: Theorem 2.1 alone answers S1063's first question no for **every** chain of S1063's class with $s\le L-1$, not only for the builder family. |

## 2. Re-derivation of Theorem 2.1 (S1220)

Setting: a chain with (i), (iii), any quadratics, independent pieces, $M=2\beta_0+2E$ (S1060). A $0/1$ vector $t$ is constant on cells (S0923; on a block at level $k<L$ the cells are its child flats and $N$, at level $L$ they are $Z_L\cap T$ and $N$). Spine = blocks with children. Every half-block leaf (pattern $\mathbf 1_Z$ or $\mathbf 1_N$) sits at level $L$. A childless block at level $<L$ carries a constant pattern, so it is a constant leaf.

**Spine.** Take $\beta_p=n_p$ on every spine block, any fixed value if $N_p=\emptyset$. Then $t\mathbf 1_{T_p}=n_p\mathbf 1_{T_p}+\sum_j(h_{p,j}-n_p)\mathbf 1_{F'_j}$ holds exactly, with no correction on $N_p$. The root costs $\le1$ (namely $n_0\mathbf 1_{T_0}$). A non-root spine block $b$ costs one edge group $(g_b-n_{p})\mathbf 1_{F_b}+n_b\mathbf 1_{T_b}$, which is $\le1$ by S1060 Lemma 1.1: values in $\{0,\pm1\}$ on the two hyperplane cosets of the flat $S_b$. The budget is $2$ per block, so the spine saves $\#\mathrm{spine}$. This agrees with S1061 with all spine constants $\beta_p=n_p$, where every spine term is $1-0$.

**Leaves, unpaired.** Constant leaf ($t=z_j$ on $T_j$): $\beta_j=z_j$, one edge group, cost $\le1$. Half-block leaf $t\mathbf 1_{T_j}=\mathbf 1_{Y_j}$: $\beta_j=0$, edge $(g_j-n_p)\mathbf 1_{F_j}$, which is $0$ or $\pm\mathbf 1_{F_j}$, at level $L-1$ only. The residual is $\mathbf 1_{Y_j}=\frac12\mathbf 1_{T_j}+\frac12s_j$ with $s_j=2\mathbf 1_{Y_j}-\mathbf 1_{T_j}=\pm(-1)^{q_j}\mathbf 1_{T_j}$. This is a stabilizer state because $Y_j$ is a level set of $u'_j=e_j(-1)^{q_j}$, $q_j$ quadratic. The cost is $\le3$. It is $\le2$ if $g_j=n_p$, or if $Y_j$ is flat ($\mathbf 1_{Y_j}$ one state), or if $T_j\setminus Y_j$ is flat ($\beta_j=1$: edge $(g_j-n_p)\mathbf 1_{F_j}+\mathbf 1_{T_j}$, one state, residual $-\mathbf 1_{T_j\setminus Y_j}$). Budget $2$. So an unpaired leaf over-spends by $\le1$, and only when it is counted in $u$. This is exactly S1061's leaf count.

**The two fusions.** Let $F_j\parallel F_{j'}$ be parent cells of two distinct leaves. Both lie at level $L-1$, since both leaves are at level $L$ in every case where a fusion is used. They are disjoint, being distinct cells. So $F_{j'}=F_j+c$ with $c\notin\vec F_j$, and $F_j\sqcup F_{j'}=F_j+\{0,c\}$ is a flat in which they are the two cosets of a hyperplane.
- Edges: $\epsilon\mathbf 1_{F_j}+\epsilon'\mathbf 1_{F_{j'}}$ with $\epsilon,\epsilon'\in\{0,\pm1\}$ is $0$, one indicator, or (both nonzero) $\epsilon\,\mathbf 1_{F_j+\{0,c\}}\cdot i^{2\lambda}$ with $\lambda$ the affine coset indicator and $i^{2\lambda}=\epsilon'/\epsilon$ on $F_{j'}$. That is one stabilizer state with a Clifford phase (route 16 Lemma 2.1 = S0921). The fusion is used only for half/half pairs, where the edges sit at level $L-1$ alone, so the two edge terms really are $\pm\mathbf 1_{F}$ on one level.
- Halves: $\vec T_j=\vec F_j$ by (i), so $T_j\parallel T_{j'}$. The two are disjoint (distinct blocks), so $\frac12(\mathbf 1_{T_j}+\mathbf 1_{T_{j'}})=\frac12\mathbf 1_{T_j\sqcup T_{j'}}$ is one state.

"Parallel" (equal direction spaces) is the right condition, and it is sharp: two disjoint flats of equal dimension have a flat union iff they are parallel. If $\vec F\ne\vec F'$ with $|F|=|F'|$, the hull of $F\cup F'$ has more than $2|F|$ points.

Pair costs: half/half $\le$ fused edge $1$ + fused halves $1$ + $s_j,s_{j'}$, total $4$; half/constant $\le3+1$; constant/constant $\le2$. The budget is $4$ per pair. Summing, with subadditivity of $\chi$ and the fact that distinct terms are added as vectors (no cancellation is needed), gives $\chi(t)\le M-\#\mathrm{spine}+u$. **Correct.**

*Remark (what the best pairing gives).* Call a leaf *over-spending* if it is counted in $u$ when unpaired. Parallelism is an equivalence relation on leaves. Within a class, every over-spending leaf can be paired, with another over-spending leaf or with any other leaf of the class, unless the class consists of an odd number of over-spending leaves and nothing else. So $\min_{\text{pairings}}u$ equals the number of such classes. This is the exact form of the residual condition (Section 5).


## 3. Re-derivation of Corollary 2.2 (S1221)

**The family** (`scripts/r29_23_fan.py` `build`, read in full). The root block is $T_0=\mathbb F_2^m$ at level $0$ with $q_0=\ell_0\ell_1+\ell_2$ (shifted). The rejection loop forces $\ell_0,\ell_1,\ell_2$ independent: $\ell_0=\ell_1$ makes $Z_0$ a flat; $\ell_2\in\{\ell_0,\ell_1,\ell_0+\ell_1\}$ makes one of the two level sets a flat; both cases are rejected. The two root flats come from `partition_flats` and are the two strands. Levels $1..L-1$ use `half` (one child flat per block). At level $L-1$ each strand flat is split by `split` (repeated halving by random hyperplanes) into $s=2^h$ cells, and each cell is translated to a leaf with $q=\ell_1\ell_2+\ell_3$, the forms independent on $\vec T$. The pieces are linearly independent: restricted to one leaf $T\times\{L\}$, only $B_T$ ($\pm\mathbf 1_T$) and $u'_T$ ($\pm(-1)^q\mathbf 1_T$, $q$ nonconstant) are nonzero, so peel level by level down to the root pair $\mathbf 1,(-1)^{q_0}$. Hence $M=2+2(2(L-1)+2s)=4L-2+4s$, and $\#\mathrm{spine}=1+2(L-1)=2L-1$. Both agree with the dumps: blocks $=3,5,11$ and spine $=1,1,3$ at $M=6,10,22$ (Section 4).

**$s\ge2$.** The last halving of each cell list splits a flat $G$ into the two cosets of a hyperplane of $G$. The two siblings are parallel and both are parent cells of leaves. `split` outputs the $s$ cells as $s/2$ such sibling pairs. This is a perfect parallel pairing, so $u=0$ and $\chi\le M-(2L-1)$. **Correct.**

**$s=1$, $L\ge2$.** There are two leaves, so $u\le2\le2L-2$ and $\chi\le M-1$. **Correct.** This uses nothing about the builder: it holds for every chain with at most $2L-2$ leaves.

**$s=L=1$, $m=5$.** In coordinates where $(\ell_0,\ell_1,\ell_2)$ are the first three coordinates, $Z_0=Q\times\mathbb F_2^2$ with $Q=\{000,010,100,111\}\subset\mathbb F_2^3$. $Q$ is a frame (its sum is $001\ne0$), so it contains no $2$-flat. A $3$-flat inside $Z_0$ projects onto a flat inside $Q$, of size $\le2$, with fibres of size $\ge4$. So it is $\{p,q\}\times\mathbb F_2^2$, and its direction space contains $K=0\times\mathbb F_2^2=\ker\ell_0\cap\ker\ell_1\cap\ker\ell_2$, $\dim K=2$. The two root flats are $\{p,q\}\times\mathbb F_2^2$ and $\{r,s\}\times\mathbb F_2^2$. Since $p+q+r+s\ne0$, $\vec F_1\cap\vec F_2=K$ exactly. This is confirmed on all three spans: $\dim=2$ (Section 4).
- *Frames.* A level set of $x_1x_2+x_3$ on a $3$-flat is the graph of $x_1x_2$ over $\mathbb F_2^2$, which is $4$ affinely independent points (sum $(0,0,1)\ne0$). For a frame $p_0..p_3$ the six differences are distinct: equal differences with a shared index force equal points, and with disjoint pairs they force $\sigma=0$. None of them is $\sigma$. So they are $\vec T\setminus\{0,\sigma\}$, and $d=p_i+p_j$ splits $Y$ into lines of directions $d$ and $d+\sigma$. **Correct.**
- *Line merge.* $d\in K\setminus\{0,\sigma_1,\sigma_2\}$ exists, since $K$ has $3$ nonzero vectors (found: $2,1,3$ such $d$ in trials $0,1,2$). The lines $L_1=\{x,x+d\}\subset T_1$ and $L_2=\{y,y+d\}\subset T_2$ are disjoint, so $L_1\cup L_2=x+\langle d,x+y\rangle$ is a $2$-flat. Hence $\mathbf 1_{Y_1}+\mathbf 1_{Y_2}=\mathbf 1_{L_1\cup L_2}+\mathbf 1_{L'_1}+\mathbf 1_{L'_2}$ and $\chi(b)\le3$. If only one leaf is a frame, or a leaf is $0$ or a full $3$-flat, then $\chi(b)\le3$ trivially. **Correct.**
- *Level 0.* $a=n_0\mathbf 1_{N_0}+g_1\mathbf 1_{F_1}+g_2\mathbf 1_{F_2}$. Its $8$ possible values are $0$, $\mathbf 1_{F_j}$, $\mathbf 1$ (one term), $\mathbf 1_{F_1}+\mathbf 1_{F_2}$, $\mathbf 1-\mathbf 1_{F_j}$, and $\mathbf 1_{N_0}=\mathbf 1_{\{\ell_0=0,\ell_2=1\}}+\mathbf 1_{\{\ell_0=1,\ell_2=\ell_1+1\}}$ (two terms). So $\chi(a)\le2$. **Correct.**
- $t=|0\rangle a+|1\rangle b$, and $|k\rangle\otimes$(stabilizer) is a stabilizer state, so $\chi(t)\le\chi(a)+\chi(b)\le5=M-1$. **Correct.**

**Lower bounds over $\mathbb C$.** S0180 is stated over $\mathbb Q(i)$, while $\chi$ (S0001) is over $\mathbb C$. For a $0/1$ target $\mathbf 1_S$ ($S$ not a flat) the trichotomy holds over $\mathbb C$, as follows. Write $b=c_1\tau_1\mathbf 1_{A_1}+c_2\tau_2\mathbf 1_{A_2}$.
1. If $A_1\setminus A_2\neq\emptyset$, it lies in $S$ (a point there carries $c_1\tau_1\neq0$, and every nonzero value of $b$ is $1$), so $c_1\in\mu_4$; likewise for $A_2\setminus A_1$.
2. If both differences are nonempty, the values on $A_1\cap A_2$ are sums of two elements of $\mu_4$. Their moduli lie in $\{0,\sqrt2,2\}$, so they are $0$, and $S=A_1\triangle A_2$.
3. If $A_1\subsetneq A_2$, then $c_2\in\mu_4$. On $A_1$, $c_1\tau_1$ has constant modulus and takes values in $\{-c_2\tau_2,\ 1-c_2\tau_2\}$, of moduli $1$ and $\{0,\sqrt2,2\}$. So either $S=A_2\setminus A_1$, or $S\supseteq A_2$ is a flat.
4. If $A_1=A_2=A$, put $\varphi=\tau_2/\tau_1$ and $w=-c_1/c_2$. Then $\varphi=w$ off $S$, and $|c_2(\varphi-w)|=1$ on $S$ forces $\varphi\equiv-w$ on $S$ or $\varphi\in\{\pm iw\}$ on $S$. The first case says that $(-1)^{\mathbf 1_S}$ is a Clifford phase on $A$, i.e. $\deg_A\mathbf 1_S\le2$. In the second, $S=\{\varphi/w\text{ odd power of }i\}$ is the zero set of an affine form mod $2$, hence a flat.

So $\chi(\mathbf 1_S)\le2$ iff $S$ is a flat, or $S\triangle A$ is a flat for some flat $A$, or $\deg_A\mathbf 1_S\le2$ on some flat $A\supsetneq S$. That is what `r29_31_chib.py` and my `rank2_witness` test, over all $2451$ flats of $\mathbb F_2^5$. Then $\chi(t)\ge\chi(b)$ by S0373(1). **Correct**, with the over-$\mathbb C$ step now written out; S1221's Description records it.


## 4. Exact checks (commands and outputs)

New scripts (mine, written from scratch). Exact Gaussian-integer and Fraction arithmetic throughout. The stabilizer test is route 26's `r26_04_amax.is_stabilizer`, not route 31's `r29_31_lib`.
- `scripts/r29_34_lib.py`: vector ops, `is_stab_mult`, my own enumeration of all flats of $\mathbb F_2^m$ (subspaces, then cosets: $2451$ for $m=5$), the ANF degree, `rank2_witness` (the over-$\mathbb C$ trichotomy of Section 3), and the $\le2$- and $3$-term (2-flat plus two lines) decompositions.
- `scripts/r29_34_m6.py`: rebuilds $V$ from the dumped pieces; recomputes $\Sigma(V)$ by `r29_02_rays.sigma_amax_rays`; enumerates **all** $0/1$ vectors of $V$ over $2^{|\text{atoms}|}$ atom patterns, using exact coordinates in the piece basis and their depth (with $|\Sigma(V)|=M$ the piece basis is the only stabilizer basis, so this depth is $e^{\min}(V,t)$); decomposes the two slices.
- `scripts/r29_34_m10.py` and `scripts/r29_34_gen.py`: the bare scheme of Theorem 2.1 (no greedy merging), built from the piece supports for any $L$.

**(a) M = 6.** `uv run --with numpy python scripts/r29_34_m6.py attacks/round29-depth/data/r29_31_M6.json`, a few seconds.
- All three spans have $|\Sigma(V)|=6$, $a_{\max}=4$, and $15,15,27$ nonzero $0/1$ vectors with depths $\{0,2,4\}$.
- **Depth-$4$ vectors: $8,8,16$ (total $32$, not $16$).** The ones with a non-flat level-$0$ slice are $4,4,8$ (total $16$), and they are **exactly route 31's not-excluded list** (`True` in all three). The other $16$ have $a$ a $3$-flat or $\mathbf 1$ ($4$ terms) or $a=0$ ($3$ terms, so $\chi(t)=\chi(b)=3$ for these four vectors of trial 2).
- On every leaf, $T_j=F_j+c_j$ with $|F_j|=|T_j|=8$, $\dim(\vec T_1\cap\vec T_2)=2$, both $Y_j$ are frames, and the number of free common directions $d$ is $2$, $1$, $3$.
- For each of the $16$: $a$ has the rank-$2$ witness `symdiff (8,16)` or `(16,8)`; $b$ is non-flat with **no** rank-$2$ witness against all $2451$ flats (so $\chi(b)=3$); the decomposition has **$5$ terms**, the sum is exact, and every term is a stabilizer state. Max over all $32$: $5=M-1$.

**(b) M = 10.** `uv run --with numpy python scripts/r29_34_m10.py attacks/round29-depth/data/r29_31_M10.json`, all dumped vectors ($47,47,47,99$), failures $0$. The not-excluded vectors get $8$ (trials 2, 4), $8$ or $9$ (trials 3, 5). Every vector has $\le9=M-1$, and the bare Theorem 2.1 scheme already reaches route 31's numbers. The same script on M6 gives up to $6$ terms (trials 0, 1) and $7$ (trial 2). That is the theorem's $M-1+u$ with $u\le2$, which shows that at $s=L=1$ the line merge is really needed. `r29_34_gen.py` gives identical histograms on both dumps.

**(c) M = 22, every dumped $0/1$ vector.** Watchdog `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_34_gen.py attacks/round29-depth/data/r29_31_M22.json all` (log `attacks/round29-depth/logs/r29_34_gen_M22_all.log`, peak $0.26$ GiB). All $15$ spans have $11$ blocks, $8$ leaves and spine $3$. That is $32193$ dumped vectors (route 16's meet-in-the-middle enumeration, every hit exact, completeness not certified, S1062), failures $0$, max terms $17$ to $19$ per span, never above $M-\#\mathrm{spine}=19$. This includes the excluded full-depth vectors (up to $19$ in trial 5), which route 31's run did not treat. The not-excluded subset alone (log `r29_34_gen_M22.log`, mode `notexcl`) gets $17$ to $19$, against route 31's $16$ to $19$ with greedy merging.

**Route 31's scripts (read; what each certifies).** `r29_31_inst.py` dumps route 23's spans and vectors (same builder, same rng). `r29_31_ub(_main).py` gives upper bounds by explicit decompositions (scheme over all $\beta$, then all $1$/$2$-term forms, then greedy merge), checked by `r29_31_lib.is_stab_multiple` with float tolerance on dyadic values. `r29_31_pair.py` runs the Theorem 2.1 scheme plus merging. `r29_31_chib.py` is the S0180 test, a lower bound. All of these are consistent with my independent re-runs above. I did not re-run the box lift test (`r29_31_b3*`); it was not completed and nothing depends on it.


## 5. S1222 and SETTLES.md

**What the cards claim about rank attainment.** S1221 claims $\chi(t)<M$ for every $0/1$ vector of the covered spans: $s\ge2$; $s=1,L\ge2$; and $s=L=1$ with $m=5$. That is exactly "no $0/1$ vector in these spans is rank-attaining", nothing more. At $M=6$ the exact value is left open, correctly labelled: $3\le\chi(t)\le5$ for route 23's $16$ open vectors, and $3\le\chi(t)\le4$ for the other $16$ of depth $4$ ($=3$ when $a=0$). The box lift test is reported as not completed and is used nowhere. Nothing about $e^{\min}(t)$ or S0627 is claimed. That is right: $V$ is simply not a rank-attaining span of these $t$.

**S1222.** The question is well-posed and the reduction is right: by Theorem 2.1, a chain counterexample (independent pieces) needs $\min_{\text{pairings}}u\ge\#\mathrm{spine}$. The old Statement's gloss was false. It required "$\ge\#$spine over-spending leaves with pairwise non-parallel parent cells", and claimed that then no pairing reduces $u$ below $\#\mathrm{spine}$. Counterexample to the gloss: two over-spending leaves with non-parallel cells, each parallel to a constant leaf, pair off completely ($u=0$). The correct count is the class count of Section 2 (Remark), which is a consequence of $\chi(t)=M$. The Statement is rewritten to say so. Its Description claimed "a negative answer would prove S0925 for every chain satisfying (iii)". That overclaims, since the question fixes $e^{\min}=2(L+1)$ and intermediate depths are not covered. Corrected.

**SETTLES.md.** Agreed in substance: S1063 is answered no for the builder family, and S0925 is unchanged. Notes added there:
1. The $m=5$ scope at $s=L=1$.
2. Theorem 2.1 alone answers S1063's first question no for **every** chain in S1063's class with $s\le L-1$, since $u\le2s<2L-1=\#\mathrm{spine}$. So S1063 stays `stated`, with the residual $s\ge L$, unpairable case = S1222.
3. The $32$-versus-$16$ count at $M=6$.

The route file itself (`31-fan-rank.md` Sections 1, 5) says "$16$ vectors with $e^{\min}(V,t)=4$". Section 1 qualifies this correctly ("and $\min(\mathrm{UB16},\mathrm{DP})=6$"); Section 5 and the Hand-back drop the qualifier. That is harmless, since all $32$ have $\chi\le5$, and I did not edit the route file.

## 6. Edits applied (old and new text)

All edits are in `attacks/round29-depth/cards-31/`. Each card's History line repeats the old text.

**S1220.** Statement, old: "and $g_j\ne n_{p(j)}$ (the value of $t$ on the non-child cell of the parent)." New: "and $g_j\ne n_{p(j)}$ (the value of $t$ on the cell $N_{p(j)}$ of the parent; if $N_p=\emptyset$, $n_p\in\{0,1\}$ may be fixed arbitrarily and the bound holds for each choice)." Description: notes that parallelism is the exact condition, and gives the exact minimum of $u$ over pairings (classes with an odd number of over-spending leaves and nothing else). Frontmatter: `status: refereed`, `referees`, and `uses` += S0921, S0923 (removed from `related`). Evidence: referee runs added.

**S1221.** Statement, old (two passages):
- "... and $\chi(t)\le M-1$ if $s=1$; for $s=1$, $L=1$ this requires the root space $\mathbb F_2^5$ ($m=5$, the $M=6$ instance on $6$ qubits) and a root quadric $q_0=\ell_0\ell_1+\ell_2$ with $\ell_0,\ell_1,\ell_2$ independent (so that both root flats and both leaves are $3$-flats). In particular no $0/1$ vector of such a span is rank-attaining."
- "For all $16$ vectors of the three $M=6$ spans with $e^{\min}(V,t)=4$: $\chi(a)=2$ and $\chi(b)=3$ for the two level slices, and $3\le\chi(t)\le5$."

New:
- "... and $\chi(t)\le M-1$ if $s=1$ and $L\ge2$. If $s=L=1$ and the root space is $\mathbb F_2^5$ (... the builder makes the root quadric ... independent ...), then $\chi(t)\le M-1=5$; for $s=L=1$ and $m\ge6$ nothing is claimed. In particular no $0/1$ vector of a span covered by these bounds is rank-attaining."
- "The three $M=6$ spans of `scripts/r29_31_inst.py 5 1 2 1 3 7 h` contain $32$ vectors with $e^{\min}(V,t)=4$. For the $16$ of them that route 23's bounds leave open ($\min(\mathrm{UB16},\mathrm{DP})=6$), ... $\chi(a)=2$ and $\chi(b)=3$, and $3\le\chi(t)\le5$. The other $16$ have $\chi(a)\le1$, $\chi(b)=3$ and $3\le\chi(t)\le4$."

Also for S1221: the Description gains the reason for $\chi(a)\le2$ and the over-$\mathbb C$ remark. Frontmatter: `status: refereed`, `referees`, and `uses` += S0100, S1062 (S1062 removed from `related`). Evidence: "every full-depth vector at $M=22$" became "every not-excluded full-depth vector", and the referee runs were added.

**S1222.** Statement, old: "Is there a same-mode sign chain satisfying (i) and (iii) of [[S0920]], and a $t\in V\cap\{0,1\}^{2^n}$ with $e^{\min}(V,t)=2(L+1)$ and $\chi(t)=M$, in which at least $\#\mathrm{spine}$ leaves $j$ are half-block and doubly non-flat with $g_j\ne n_{p(j)}$ and have parent cells $F_j$ pairwise non-parallel (so that no parallel pairing in the sense of [[S1220]] reduces $u$ below $\#\mathrm{spine}$)? Is there a family of such chains with $L\to\infty$?"

New: "Is there a same-mode sign chain satisfying (i) and (iii) of [[S0920]], with linearly independent pieces, and a $t$ ... with $e^{\min}(V,t)=2(L+1)$ and $\chi(t)=M$? [definitions of over-spending and parallel leaves] By [[S1220]] such a pair $(V,t)$ has at least $\#\mathrm{spine}$ parallel classes of leaves that consist of an odd number of over-spending leaves and no other leaf. Is there a family of such pairs with $L\to\infty$?"

Also for S1222: the Description was rewritten (exact class count; what a no gives; the garbled sentence removed). `referees` set; status stays `stated`.

**SETTLES.md.** Referee notes appended (Section 5). Route 31's text is unchanged.

## 7. Hand-back

Status: done. Ids S1280 to S1299 unused. Fixes are applied in `cards-31/`; old and new texts are in Section 6 and in each card's History.

1. **S1220 (Theorem 2.1): Correct after fixes, `refereed`.**
   - Both fusions re-derived. Parallel parent cells $F\sqcup F'$, and parallel leaves $T\sqcup T'$ (since $\vec T=\vec F$), are flats split into two hyperplane cosets. So $\epsilon\mathbf 1_F+\epsilon'\mathbf 1_{F'}$ and $\frac12(\mathbf 1_T+\mathbf 1_{T'})$ are each one Clifford-phase state.
   - Parallelism is the exact condition.
   - The spine wastes one dimension per block, exactly as in S1061 with $\beta=n$.
   - Fix: convention for $N_p=\emptyset$; `uses` += S0921, S0923.
   - New, exact: $\min_{\text{pairings}}u$ = the number of parallel classes made of an odd number of over-spending leaves and nothing else.
2. **S1221 (Corollary 2.2): Correct after fixes, `refereed`.**
   - Sibling pairs from `split`'s last halving give $u=0$. For $s=1$, $L\ge2$, $u\le2$.
   - For $s=L=1$, $m=5$: every $3$-flat in $Z_0=Q\times\mathbb F_2^2$ is a line of the frame $Q$ times $\mathbb F_2^2$. So $\vec F_1\cap\vec F_2=K$, of dimension $2$, a free common direction exists, and the line merge gives $\chi(b)\le3$, with $\chi(a)\le2$.
   - The lower bound $\chi(b)\ge3$ needed S0180 over $\mathbb C$ (the card is over $\mathbb Q(i)$). I re-derived the trichotomy over $\mathbb C$ for $0/1$ targets.
   - Fix: the Statement said "all $16$ vectors with $e^{\min}=4$"; there are $32$. The $16$ meant are route 23's open ones; the other $16$ have $\chi(a)\le1$ and $\chi\le4$. The $s=L=1$ scope is reworded ($m=5$ only), the M = 22 evidence is precise, and `uses` += S0100, S1062.
3. **S1222: well-posed after a fix, stays `stated`.**
   - The old parenthetical ("pairwise non-parallel, so no pairing reduces $u$") was false: an over-spending leaf can pair with a parallel non-over-spending leaf. It is replaced by the exact class count.
   - Description: a no excludes full depth only; it does not prove S0925 on chains.
4. **SETTLES.md: agreed.** Notes added: Theorem 2.1 alone answers S1063's first question no for **every** chain of S1063's class with $s\le L-1$. Keep S1063 `stated` with a pointer to S1221 and S1222. S0925 is unchanged.
5. **Exact checks, independent code** (`scripts/r29_34_lib.py`, `r29_34_m6.py`, `r29_34_m10.py`, `r29_34_gen.py`; route 26's stabilizer test):
   - $M=6$: $|\Sigma(V)|=6$ and $a_{\max}=4$ recomputed, and all $0/1$ vectors enumerated. The $16$ open ones are route 31's list exactly; each has a verified $5$-term decomposition, $\chi(a)=2$, and no rank-$2$ form for $b$ against all $2451$ flats.
   - $M=10$: every $0/1$ vector has $\le9$ terms with the bare scheme.
   - $M=22$: all $32193$ dumped vectors (excluded ones included) have $\le19=M-\#\mathrm{spine}$, with $0$ failures (watchdog log `logs/r29_34_gen_M22_all.log`, $0.26$ GiB).
6. **Open, correctly labelled:** the exact $\chi(t)$ at $M=6$ ($3$, $4$ or $5$). It is not needed for S0925.
