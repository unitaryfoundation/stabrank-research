# Round 17, workstream C: $\mathrm{cat}_{10}$ in the intransitive edge models ($D_5$, $C_5$ on $E(K_5)$)

Scripts and logs: `C/`. Run from `stabrank/` with `uv run python ../attacks/round17-cat9/C/<script>`.

## Setup and reductions (2026-09-19)

- Qubits $0..4$ = pentagon edges $(i,i+1)$, $5..9$ = pentagram edges $(i,i+2)$; $G=C_5$ (rotation) or $D_5$ (plus $v\mapsto-v$).
- **WLOG strictly invariant, Even-supported terms.** If $\mathrm{cat}_{10}=\sum c_ks_k$ with every ray $G$-invariant ($gs_k=\lambda_k(g)s_k$), averaging over $G$ kills the terms with $\lambda_k\ne1$ (the target is fixed), and $\Pi_{+Z^{\otimes10}}$ maps invariant stabilizer states to invariant stabilizer states or $0$. So projectively invariant terms never help and all terms can be taken supported in Even.
- **Dictionary by machine (`C/edgedict.py`).** Invariant subspaces $V\subseteq$ Even (closure of cyclic submodules under sums), invariant cosets $a+V$, and on each all $\mathbb Z_4$-valued quadratic forms $Q(y)=\sum d_iy_i+2\sum_{i<j}B_{ij}y_iy_j$ with $i^{Q}$ invariant: for each invariant diagonal functional $\lambda=\mathrm{diag}B$ the conditions are an affine system over $\mathbb F_2$ in $(B_{ij},e_i)$, $d_i=\lambda_i+2e_i$; all solutions enumerated; invariance asserted numerically on the full $2^{10}$ vector.

| $G$ | orbits on Even | invariant subspaces of Even | dictionary (rays) | span |
|---|---|---|---|---|
| $D_5$ | 68 | 14 | **510** | 68 (everything), $\mathrm{cat}_{10}$ in span |
| $C_5$ | 104 | 38 | **1950** | 104, $\mathrm{cat}_{10}$ in span |

Route 22's "68 classes" is the number of $D_5$-orbits on Even (correct); the number of invariant stabilizer rays is 510.

- **Six classes.** The $G$-fixed Paulis commuting with $Z^{\otimes10}$ are, modulo $Z^{\otimes 10}$, $Z_C=Z^{j_C}$, $X^{\otimes10}$, $Y'=iX^{\otimes10}Z_C$; they pairwise anticommute, and (checked by machine) every dictionary element is stabilised by exactly one of $\pm Z_C,\pm X,\pm Y'$: 6 classes of 85 ($D_5$), resp. 325 ($C_5$), each spanning exactly the corresponding eigenspace (dim 34, resp. 52). No other invariant Pauli projector kills anything (an invariant sign change on an invariant isotropic $W$ is a character of the coinvariants, i.e. of the fixed Paulis).
- **Class lemma.** If $\mathrm{cat}_{10}=\sum_{k\le r}c_ks_k$ in the model with $n_q$ terms in class $q$, then $P_q\mathrm{cat}_{10}$ ($P_q=(1+q)/2$) is a combination of $r-n_{-q}$ elements of class $q$. So with $\rho_q:=$ exact rank of $P_q\mathrm{cat}_{10}$ in class $q$: $\ n_{-q}\le r-\rho_q$, and $\rho_q\le r$ for every $q$.

## Log

### 2026-09-19, entry 1: tools and controls
- `C/ranksearch.py` (numpy) and `C/rs.cpp` (C++, same algorithm): "is $\psi$ in the span of $\le k$ dictionary rows": DFS over $k-2$ fixed rows with incremental Gram–Schmidt, last two rows by collinearity of residuals modulo $\psi$ (sort on a random projection, then a genuine span check). `C/project.py` optionally applies a random linear map to 12 dimensions first (true dependences survive; all candidates are re-verified in full dimension).
- Controls: planted random 5-term combination in $D_5$ class $+Z$ recovered (numpy); planted 8-term combination recovered by `rs` ($k=8$, 274 s); `rs` on the projected file reproduces the same hit list as on the full file. `C/qpg_control.py`: QPG's 9 glued terms are dictionary elements in both models and span $\mathrm{cat}_{10}$ (residual $2\cdot10^{-14}$); class pattern $(n_{+Y},n_{-Y},n_{+X},n_{-X},n_{+Z},n_{-Z})=(3,2,2,2,0,0)$.

### 2026-09-19, entry 2: $D_5$ is decided. $\chi_{D_5}(\mathrm{cat}_{10})=9$ exactly
Class ranks (exact, `C/classrank_D5_*.log`, `C/rs_D5_*`):

| $q$ | $+X$ | $-X$ | $+Y'$ | $-Y'$ | $+Z_C$ | $-Z_C$ |
|---|---|---|---|---|---|---|
| $\rho_q$ | 6 | 6 | 6 | 6 | **9** | $\ge7$ |
| optimal decompositions | 2 | 2 | 2 | 1 | | |

$P_{+Z_C}\mathrm{cat}_{10}=\mathrm{cat}_5\otimes\mathrm{cat}_5$ (blocks $C\mid P$): $\le7$ false ($2.9\cdot10^7$ leaves), $\le8$ false (**all** $3.8\cdot10^8$ leaves = every 6-subset of the 85 class states + collision, 3 workers, 8 min, 0 hits), $\le9$ true (QPG). By the class lemma an 8-term decomposition would give $\rho_{+Z_C}\le8$. **So no termwise $D_5$-invariant (even projectively invariant) 8-term decomposition of $\mathrm{cat}_{10}$ exists; the model rank is exactly 9.**

Independent second proof (`C/lift.py`): $n_{\pm X},n_{\pm Y'}\le2$, $n_{\pm Z}\le1$, sum $8$ $\Rightarrow$ some $q\in\{\pm X,\pm Y'\}$ has $n_{-q}=2$, so $P_q$ of the decomposition is one of the (1–2) optimal 6-term decompositions of $P_q\mathrm{cat}_{10}$, each term being itself or one of its exactly 4 preimages $s'$ with $P_qs'\propto s$; the last two terms come from class $-q$ (collision). All $5^6$ lifts of all 7 optimal decompositions: 0 solutions. Positive control of this pipeline at $K=9$, $q=-Y'$: exactly one solution among 15625 lifts, and it is QPG's decomposition.

### 2026-09-19, entry 3: $C_5$ class ranks and lifts (runs of the previous session, logged now)
Files `C/C5_<q>_p12.bin` (class $q$, 325 rays, projected to 12 dimensions by `C/project.py`; all candidates re-verified in full dimension), `C/rs_C5_<q>_k6.log`: full enumeration of all 6-subsets, $4.45\cdot10^8$ leaves each, 53–58 min single-threaded.

| $q$ | $+X$ | $-X$ | $+Y'$ | $-Y'$ | $+Z_C$ | $-Z_C$ |
|---|---|---|---|---|---|---|
| hits of `rs` at $k=6$ | 2 | 2 (entry 4) | 2 | 1 | **0** | **0** |
| $\rho_q$ in $C_5$ | 6 | 6 | 6 | 6 | $\ge7$ | $\ge7$ |

A hit count of 1 or 2 (and not $\ge 20$ = maxhits) means $\rho_q=6$ exactly: a 5-term decomposition would make every one of its $320$ supersets a hit; `lift.py` also asserts that all 6 coefficients are nonzero. Zero hits over the full enumeration means $\rho_q\ge7$. The $C_5$ optimal decompositions of $P_q\mathrm{cat}_{10}$, $q\in\{\pm X,\pm Y'\}$, consist entirely of $D_5$-invariant rays (checked: `C/d5check.log`, also for QPG's 9 terms), i.e. they are the $D_5$ optimal decompositions; $C_5$ adds no new optimal ones.

Lifts at $K=8$ (`C/lift_C5_<q>_K8.log`; every class-$q$ ray has exactly 4 preimages under $P_q$ in the four classes $\ne\pm q$, so $5^6=15625$ lifts per optimal decomposition, then rank $\le2$ of the remainder in class $-q$):

| $q$ | optimal decs | lifts | solutions | time |
|---|---|---|---|---|
| $+X$ | 2 | 31250 | 0 | 215 s |
| $+Y'$ | 2 | 31250 | 0 | 212 s |
| $-Y'$ | 1 | 15625 | 0 | 108 s |
| $-Y'$, $K=9$ (control) | 1 | 15625 | **1** = QPG | 1149 s |

The control run (`C/lift_C5_-Y_K9_control.log`) finds exactly one 9-term solution, rays `[143, 148, 404, 399, 1565, 1853, 4, 1438, 1918]`, verified by least squares (residual $<10^{-9}$), coefficients $(-1\pm i),\pm\frac i2,4,\frac12,\frac12$ up to the order printed: QPG's decomposition.

### 2026-09-19, entry 4: a Clifford symmetry, the missing class $-X$, and the $C_5$ decision
**Symmetry (Proved, checked by machine: `C/sym.py`, `C/sym_D5_control.log`).** $U=(SX)^{\otimes10}$ commutes with all qubit permutations and $U Z^{\otimes10}U^\dagger=Z^{\otimes10}$ (each qubit gives $SXZXS^\dagger=-Z$, and $10$ is even), so $U$ preserves Even; $(U\psi)(y)=i^{\lvert y\rvert}\psi(\bar y)$ with $\bar y$ the complement, and $U\,\mathrm{cat}_{10}=i\,\mathrm{cat}_{10}$ for our target $\mathrm{cat}_{10}(y)=i^{\lvert y\rvert/2}$ ($y\in$ Even), since $i^{\lvert y\rvert}i^{(10-\lvert y\rvert)/2}=i^5i^{\lvert y\rvert/2}$. It is a $G$-equivariant Clifford, so it permutes the invariant stabilizer rays. On the fixed Paulis (restricted to Even): $X^{\otimes10}\mapsto Y^{\otimes10}=-X^{\otimes10}$, $Z_C\mapsto-Z_C$, $Y'\mapsto Y'$. Machine check in both models: $U$ is a bijection of the dictionary (510 resp. 1950 rays) and the class map is $+X\leftrightarrow-X$, $+Z_C\leftrightarrow-Z_C$, $\pm Y'$ fixed. Consequences: $\rho_{-X}=\rho_{+X}$ and $\rho_{-Z_C}=\rho_{+Z_C}$ in each model, with the optimal decompositions in bijection. **In $D_5$ this upgrades $\rho_{-Z_C}\ge7$ to $\rho_{-Z_C}=9$.** (It also explains why $\pm X$ always look alike while $+Y'$ and $-Y'$ differ: 2 vs 1 optimal decompositions.)

Positive controls for `sym.py`: in $D_5$ the images of the two $+X$ optimal decompositions are exactly the two $-X$ decompositions found independently by `rs` (`rs_D5_-X_k6.log`: rays `[3,47,262,270,357,381]`, `[3,111,285,286,318,381]`); in $C_5$ the images `[3,143,958,990,1341,1437]`, `[3,399,1053,1054,1182,1437]` (`C/sym_C5_-X_decs.log`) are exactly the two hits of the independent run `C/rs_C5_-X_k6.log` (class indices `0 1 85 101 276 324`, `0 65 132 133 197 324`; full enumeration, $4.45\cdot10^8$ leaves, 2884 s, hits $=2$), so the $-X$ list is complete by two independent routes.

**Lift at $q=-X$, $K=8$** (`C/lift_C5_-X_K8.log`): 2 optimal decompositions, 31250 lifts, **0 solutions** (138 s).

**Theorem ($C_5$ model rank).** There is no 8-term decomposition of $\mathrm{cat}_{10}$ into $C_5$-invariant (even projectively invariant) stabilizer states on $E(K_5)$; with QPG, $\chi_{C_5}(\mathrm{cat}_{10})=9$.

*Proof.* By the reductions of the setup, WLOG all terms are strictly invariant and Even-supported, and each lies in exactly one of the six classes. Suppose $\mathrm{cat}_{10}=\sum_{k=1}^{8}c_ks_k$, $c_k\ne0$, $n_q$ terms in class $q$. (A shorter decomposition is excluded the same way: with $r\le7$ the bounds below give $\sum_qn_q\le4(r-6)+2\max(0,r-7)<r$.) The class lemma with $\rho_{\pm X}=\rho_{\pm Y'}=6$, $\rho_{\pm Z_C}\ge7$ gives $n_{\pm X},n_{\pm Y'}\le2$ and $n_{\pm Z_C}\le1$. Hence $n_{+X}+n_{-X}+n_{+Y'}+n_{-Y'}\ge6$ with each summand $\le2$, so some $-q$ with $q\in\{\pm X,\pm Y'\}$ has $n_{-q}=2$. Apply $P_q$: the two class-$(-q)$ terms die, each of the other six maps to a nonzero class-$q$ ray (a term in one of the four classes $\ne\pm q$ is stabilised by a Pauli anticommuting with $q$), and $P_q\mathrm{cat}_{10}$ is a combination of these six. As $\rho_q=6$, they are pairwise distinct with nonzero coefficients, i.e. an optimal decomposition of $P_q\mathrm{cat}_{10}$; each term is either that ray itself (if in class $q$) or one of its exactly 4 preimages, with coefficient forced. The remainder then lies in the span of 2 class-$(-q)$ rays. The lift search enumerates exactly this for all optimal decompositions (lists complete: full `rs` enumerations) and all four $q$: 0 solutions. $\square$

The same run at $K=9$ recovers QPG (control), so the pipeline is live at the boundary.

### 2026-09-19, entry 5: other subgroups (route 22) — dictionaries too large for an exhaustive search
Subgroups of $F_{20}$ acting on $E(K_5)$: $C_1,C_2,C_4,C_5,D_5,F_{20}$. $F_{20}$ is excluded (no span, route 22), $D_5$ and $C_5$ are decided above. For $C_4=\langle x\mapsto2x\rangle$ (edge orbits of sizes $4,4,2$; swaps $C$ and $P$): 140 orbits on Even, 322 invariant subspaces, and the dictionary enumeration (`C/edgedict.py C4`, `C/dict_C4.log`) completed with **375540** invariant rays (65536 on the full Even alone); the process was stopped during the list-to-array conversion at 2.9 GB RSS (cap 5 GB), so span membership was not computed. For $C_2=\langle x\mapsto-x\rangle$: 272 orbits on Even, 13506 invariant subspaces; its dictionary contains the $C_4$ one, so it has $>3.7\cdot10^5$ rays. At these sizes an exhaustive 8-term search (or a class-lemma reduction: for $C_4$ the fixed Paulis $Z_{O_1},Z_{O_2},X^{\otimes10}$ commute pairwise, so there is no anticommuting triple and the projection trick does not collapse the problem) is far out of reach on this laptop. **Not attempted; these models are open.** They are in any case weak symmetry (orbits of size $\le4$), close to the unconstrained problem of workstream A.

## Verdict (2026-09-19)
| model | invariant rays | $\rho_{\pm X}$ | $\rho_{\pm Y'}$ | $\rho_{\pm Z_C}$ | model rank of $\mathrm{cat}_{10}$ |
|---|---|---|---|---|---|
| $D_5$ on $E(K_5)$ | 510 | 6 | 6 | **9** (both signs) | **9** (two independent proofs) |
| $C_5$ on $E(K_5)$ | 1950 | 6 | 6 | $\ge7$ | **9** (class lemma + complete lifts) |
| $F_{20}$ | | | | | $\mathrm{cat}_{10}\notin$ span (route 22) |
| $C_4$, $C_2$ | 375540, $>3.7\cdot10^5$ | | | | open (too large) |

Every termwise (or projectively) invariant decomposition of $\mathrm{cat}_{10}$ under $C_5$ or $D_5$ on the edges of $K_5$ needs 9 terms; QPG's decomposition is optimal in both models, and it is the unique 9-term solution in the $q=-Y'$ lift branch. **The intransitive edge models cannot give $\chi(\mathrm{cat}_{10})\le8$.** Effort: about 5 CPU-hours total; all negatives are complete enumerations (no residual floors involved: every candidate is decided by an exact span test at $10^{-9}$ after Gram–Schmidt in dimension 12 or 34/52).
