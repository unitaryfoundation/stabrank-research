# Referee T06: batch for line L03 (cards S4475-S4478)

Round 39, independent referee of `attacks/round39-fullsupport/L03-note.md`, Sections 2, 4, 5, 6. I did not write these proofs. Brief Facts 5 and 6 are not used by any of the four cards.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4475 | Correct | yes | Fibre parity degree bound, flat in odd fibres, Chevalley-Warning extension and both cases of the constant rechecked; normalisation preserves $r$; spread example recomputed; merged or zero-coefficient phases harmless. |
| S4476 | Correct | yes | Three inequalities rechecked: Gauss sum identity; MacWilliams product above $0.41$, $\log_2(1/0.59)=0.7612$; symmetric form consistent and diagonal correction solvable. Hand test at $n=1,3$. Needed vanishing clause is in note Prop 3.2, not sealed S4474. |
| S4477 | Correct | yes | Atoms partition the cube, $q_a+q_b$ has support $F_a\sqcup F_b$, RM(2,n) distance gives $k\le8$; identity and depth table $2,4,2,6,2,4,2$ recomputed for $k=2,\dots,8$. |
| S4478 | Correct | yes | All six matrices, inverses and adjugates recomputed: sums $0$, minors sum $0$, three determinants $1$. Tensor power by multiplicativity of $\sigma$; $\log_26/6=0.4308$. |

## Notes

**S4475.** Normalise: $q'_l=q_l+q_1+(q_l+q_1)(0)$ only changes $c_l$ by signs, and functions modulo constants are isomorphic to functions vanishing at $0$, so $r$ is unchanged. Repeated $q_l$, phases equal up to sign and zero coefficients do not matter: $F'$ is still at most $s$-sparse and no step uses independence or distinctness. $\pi(y)=\sum_U y^U\sum_x\prod_{i\notin U}(1+g_i(x))$ gives $\deg\pi\le r-\lceil n/2\rceil$, and $\pi(0)=1$ gives $2r\ge n$. Theorem 4.2: on $E$, $F'=\delta_0$ since each $y\in E$ is in the image and only $y=0$ has $x=0$ above it. Lemma 4.3: the degree count, $P_J(0)=0$, the vanishing for $|J|\ge e$ and the Moebius step all check. Corollary 4.4(b): $\sum_{j\le e-1}\binom kj\le(k+1)^{e-1}$ holds, and $K\ge1$ forces $K\le r/2e\le r/4$, so the sum is at most $r/2<r-k$. Edge cases: $n=0$ ($s\ge1$), $n=1$ ($r=1$, $s\ge2$), $s=2$ forces $n\le2$, $K=0$ is trivial. Spread: image and fibres $1,3,3,3,3,3$ recomputed, $\pi=1+|y|+\binom{|y|}2$, $K=1$, largest flat in the image has dimension 1. The superpolynomial remark in the Description checks.

**S4476.** First inequality: multiply by $\rho$ and sum; every Clifford phase is a scalar times an element of $\mathcal P_n$, including $i^{\ell}$ with $\ell$ read in $\{0,1\}$, since $\ell=(a\cdot x)^2$ mod 4. $|\mathcal P_n|=2^{2n+\binom n2}$ checked. Invertibility probability: formula rechecked against the counts $1,4,28,448,13888$; limit $0.41942$. $s=\lceil1.32N\rceil+1$ gives $0.7612\,s>N$, where $N=\binom n2+2n$. Lower bound: conditions at $l$ give dimension at least $n-l+1>l-1$ on the whole range; symmetry $u_j^T\bar B_lu_l=u_l^T\bar B_ju_j$ is exactly the imposed condition; $\bar Cu_l=\bar B_lu_l$ follows because the $u_i$ are a basis; $C\mapsto C+2\mathrm{diag}(d)$ leaves $\bar C$ unchanged and flips by $(-1)^{d\cdot u}$. Hand test $n=3$, $\phi_1=1$, $\phi_2=i^{x_1+x_2+x_3}$: $u_1=e_1$, $u_2=e_2$, $\rho=i^{2x_1+x_2}$ kills both. No conflict with $Q(n)\le2^{\lceil n/2\rceil}$ at $n\le5$. $n=0$: $\mathrm{cov}=1$, both bounds $1$. $n=1$: $\mathrm{cov}=2$.

**S4477.** The hypothesis gives $\mathbb F_2^n=F_0\sqcup F_1\sqcup\dots\sqcup F_k$. Identity: $(2k-2)/(2k-2)=1$ on $F_0$; $(k-2+1-(k-1))=0$ on $F_a$. The phases $1,\tau_1,\dots,\tau_k$ are distinct and independent, as $\det(J_k-I_k)=\pm(k-1)\ne0$, so the depth is that of a basis. $k=2$: constant term $0$, depth $2$; example on $n=2$: $q_1=x_1x_2$, $q_2=x_1+x_2$. For $n<2$ the distance inequality holds trivially. Max at $k=5$ only among $2\le k\le8$. Spread lines rechecked: $Q_4$ is $v=\omega^2u$, $Q_5$ is $v=\omega u$.

**S4478.** $(-1)^{S_{jk}x_jx_{3+k}}=1+iS_{jk}u_ju_{3+k}$ directly from $\varpi^2=2i$, so $\Omega_S$ is a sum over matchings, with coefficient the permanent, which is the minor mod 2. Sum in degree 0 is $6\equiv0$; degree 2 is the matrix sum $0$; degree 4 is $\mathrm I_3+\mathrm I_3=0$ on the adjugates; degree 6 is $3\equiv1$. The three stated inverses multiply out to $\mathrm I_3$ and sum to $\mathrm I_3$. $X$, $Y$ are symmetric. Tensor power on disjoint blocks: phases distinct, $|I|=6^t$. Solutions of size 4 at $D>n$ in the Description also check.

**`uses` corrections.** S4475: S0001 is never invoked; harmless. S4476: $\mathrm{fs}$ is defined in S2303(3), which is only in `related`; add S2303 to `uses`. S4477: "depth" is $e(B,t)$ of S0100, not in `uses`; add S0100; S0001 is never invoked. S4478: `uses` is exact. Chevalley-Warning, the RM distance and MacWilliams are classical.

## Flags

1. New cards taken as given: S4474 (used by S4476), S4470 (used by S4478). I rechecked the parts used; both are `proved`, unrefereed in this batch. S0001 and S0100 are definitions.
2. Sealed S4474 says only "$G=0$ or $v(G)=n+\mathrm{cork}\,\bar B$". S4476 needs more, namely $G\ne0$ for invertible $\bar B$ and $G=0$ when the character on the kernel is non-trivial. That is note Prop 3.2, proved there, but S4476's Description credits S4474. Whoever referees S4474 may wish to record this.
3. S4476 gives $\mathrm{fs}(\delta_0)\ge\lceil n/2\rceil+1$, stronger than the linear bound $n/3+1$ quoted in S2303's Description. No conflict.
