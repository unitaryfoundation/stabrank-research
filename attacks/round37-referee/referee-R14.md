# Referee R14 (round 37)

Cards: S0720, S0723, S0724. Verdicts written before reading any card's History or any referee file. No script was run: every number below was recomputed by hand. Throughout, $O_n$ is the odd-weight coset, $e_2(x)=\binom{|x|}2\bmod2$, $e_3=\binom{|x|}3\bmod 2$.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0720 | Correct | yes | The even subspace minus $\{0,\mathbf 1\}$ is exactly the six weight-2 points. Coefficients $\pm1$, $\chi=2$ by S4201, so depth $0$ in a rank-attaining span. |
| S0723 | Correct | yes | Witness pair checked at weights 1, 3, 5. Lower bound: S4200, and independently S0180 plus a hand exclusion of $\Lambda_3=A_1\triangle A_2$ by degree, sizes and hyperplane counts. |
| S0724 | Correct | yes | Depth: witness plus S4200. $\lvert\Sigma(V)\rvert=3$ and $R/\varpi^2$ recomputed by hand. Uniqueness follows from S0371; reproved by hand below without S0371, since its certificate is private. |

## Clauses that stand

All clauses of all three cards stand.

## `uses` corrections

- S0720: none.
- S0723: S0180 is invoked by round 25 Prop 5.1 (Lemmas 1.1, 1.2) and not listed; reachable through S0181. S0101 serves only the span computation, not the sealed text. Neither affects the S4200 proof of the lower bound.
- S0724: none needed. S0101 serves only the description of the exchange; the sealed clauses need S0100, S0371, S4200, S4230.

## Notes

### S0720

1. $E$ the even subspace of $\mathbb F_2^4$: its 8 points are $0$, $\mathbf 1$ and the six weight-2 vectors. So $\mathbf 1_{\Lambda_2}=\mathbf 1_E-\mathbf 1_B$ with $B=\{0,\mathbf 1\}\subset E$ a 1-flat.
2. $\chi=2$: S4201 at $(4,2)$, or directly from $\lvert\Lambda_2\rvert=6$ and the identity. The span has dimension 2, $e(B,t)=0$, and $e\ge0$ by S0100.
3. Span: $\Sigma(V)=\{\mathbf 1_B,\mathbf 1_E,(-1)^{\mathbf 1_B}\mathbf 1_E\}$ (ratio $\pm i$ would need $B$ a hyperplane of $E$). So three rays, $L_S=L_V$, exps $[0,0]$, as in route 06 Computed 3.1.
4. The unsealed Description sentence "the only cell with $k\ge2$ and $n\le8$ at which the layer has exchange depth 0" is false as written: $\mathbf 1_{\Lambda_2}=\mathbf 1_{\{110,101\}}+\delta_{011}$ on $\mathbb F_2^3$ has $\chi=2$, depth 0. It needs $k\le n/2$, and route 06 section 4 does not prove it at $(7,2)$, $(8,2)$, $(8,3)$. It does not touch the Statement.

### S0723

1. Upper bound: $\frac12(1-(-1)^{e_2})$ on $O_6$ is $0,1,0$ at weights $1,3,5$. $\chi\ge2$ since $\lvert\Lambda_3\rvert=20$. Coefficients $\pm\frac12$ have $v=-2$.
2. Span of the pair: atoms $\Lambda_3$ and $\Lambda_1\cup\Lambda_5$, sizes 20, 12. Stabilizer rays need support $O_6$ and ratio in $\mu_4$; ratio $\pm i$ needs a hyperplane of 20 points. So $\lvert\Sigma\rvert=2$, determinant $2$, exps $[0,2]$, $e^{\min}(V,t)=2$.
3. Lower bound by S4200 (cell $(6,3)$), or by hand as follows, which is route 05 Prop 5.1 with one step filled in. By S0180 a rank-2 decomposition is a same-flat pair of depth exactly 2, or has $S=A_1\triangle A_2$ (types N, X).
4. Exclude $S=A_1\triangle A_2$. On $\mathbb F_2^6$, $\mathbf 1_S=e_3$ has degree 3. Parallel flats give $\lvert S\rvert$ a power of 2; otherwise degree is the larger codimension, and two 3-flats give $\lvert S\rvert\le16$. So $\dim A_2=3$, $\dim A_1\ge4$, and $2^{a}+8-2\lvert C\rvert=20$ forces $a=4$, $\lvert C\rvert=2$.
5. Then a 4-flat holds 14 weight-3 points. Parity puts it in $O_6$, as a hyperplane $\{\sum_{i\in T}x_i=c\}$, $\lvert T\rvert\le3$. The counts are $10,10$ ($\lvert T\rvert=1$), $12,8$ ($\lvert T\rvert=2$), $10,10$ ($\lvert T\rvert=3$). Never 14. The same count gives $m(S)\le3$, which Prop 5.1 asserts without proof of the upper bound.
6. Route 05's size list ($16+16-12$, $16+8-4$, $16+4-0$) is complete under its bound $\lvert A_j\rvert\le16$.

### S0724

1. Upper bound: at odd weights $e_2=0,1,0,1$ for $1,3,5,7$, so $\mathbf 1_{\Lambda_3}=\frac12(\mathbf 1_{O_7}-(-1)^{e_2}\mathbf 1_{O_7})-\delta_{\mathbf 1}$. Lower bound: $\rho_2(\delta_{7,3})\ge4$ by degree 7 (one flat is a point), sizes $34,36$ (a 5-flat with $\ge29$ points of $S$) and hyperplane counts $15,20$; $20,15$; $19,16$ of $O_7$ (maximum 20). S4200(1) then gives depth $\ge2$.
2. $\Sigma(V)$: atoms $P=\Lambda_1\cup\Lambda_5$, $S=\Lambda_3$, $\{\mathbf 1\}$, sizes 28, 35, 1. Supports: $\{\mathbf 1\}$ or $O_7$ only. No hyperplane is a union of atoms, so phases are real, $(-1)^f$ with $f\in\{0,e_2\}$, since $\delta_{\mathbf 1}$ has degree 6 on $O_7$. Three rays. Matrix rows $(1,1,1),(1,-1,-1),(0,0,1)$: determinant $-2$, a unit 2-minor, so $L_V/L_S\cong R/2=R/\varpi^2$.
3. Uniqueness, route 06 Proved 2.2: a rank-attaining span has a stabilizer basis, all coefficients nonzero, hence an optimal decomposition; S0371 gives one. Valid. Hand proof without S0371: for rank-attaining $V$ take $B$ lattice-maximal (S0101); $D\le2$ by S4220, $D\ge2$ by S4200, so $D=2$. I rederived (L0) to (L2) of S4200.
4. Case $I_0=\{1,2,3\}$: (L0) makes the flats a split or triangle in a flat $G$, each of codimension $\le1$, pairwise intersections of codimension $\le2$. (L1), (L2) give $\deg_G\bar f\le3$ with $G\supseteq O_7$. But $\mathbf 1_S=e_2+\delta_{\mathbf 1}$ has degree 6 on $O_7$, and degree 7 on $\mathbb F_2^7$.
5. Case $I_0=\{1,2\}$, $A_1=A_2=A$. If $\lambda_3=1$, (L1) gives $A_3=H_1\triangle H_2$ of codimension $\le1$ in $A$, and (L2) gives $\deg_A\bar f\le2$; if $\lambda_3\ge3$ likewise. Both contradict degree 6. So $\lambda_3=2$, $H_1=H_2$, $\bar f=\mathbf 1_{Q_1}+\mathbf 1_{Q_2}+\mathbf 1_A+\mathbf 1_{A_3}$.
6. Degree 7 makes $A_3$ a point $p$ (else $\dim A\le2$ and a 5-flat holds $\ge28$ points of $S$, above 20). Then $A\supseteq O_7$, and degree $\le2$ on $A$ forces $A=O_7$, $p=\mathbf 1$.
7. Let $\tau=s_2/s_1$: on $P$, $\tau=\rho$ constant; on $S$, $\lvert\tau-\rho\rvert$ is constant. The branch $\tau/\rho=\pm i$ needs 35 points in a hyperplane. So $\tau/\rho=(-1)^{e_2}$. And $s_1$ is constant on $S$, hence real, $(-1)^q$ with $q$ quadratic vanishing on $S$.
8. Differencing the equations at triples $\{a,b,c\},\{a,b,d\}$ gives $a_i=a$, $a_{ij}=\beta+u_i+u_j$, and the $u$-part is $(u\cdot x)(e_1+1)$, which vanishes on $O_7$. So $q\in\{0,e_2+1\}$, both giving the witness pair. Hence $V$ is unique, and since $\lvert\Sigma(V)\rvert=3$ the decomposition is too.

## Flags outside the batch

- S0371: the uniqueness clause at $D^7_3$ now has the hand proof in note S0724 (3 to 8), resting on S0101, S4220, S4200 only; usable as evidence for that clause.
- S0725: route 06 2.3 says only uniqueness applies at $(8,4)$. Restriction to $\{x_8=1\}$ gives $\rho_2(\delta_{8,4})\ge\rho_2(\delta_{7,3})=5>3$, so S4200(1) gives $e^{\min}\ge2$ there without uniqueness.
- Route 06 section 4 is stale: with $\rho_2(\delta_{7,2})=7$ (S0766, as quoted in S4230, not opened) and restriction, every decomposition with at most 6 terms at $(7,2)$, $(8,2)$, $(8,3)$ has depth $\ge2$, so $\{0,1,2\}$ there narrows to $\ge2$ and depth 0 is excluded at those cells.
- S0720, S0723, S0724 Descriptions and route 06 still cite refuted S0342, S0346, S0349 by name; successors S4230, S4200, S4201 are already in `uses`.
- Route 05 Theorem 6.1 and route 06 cite the depth bound at rank 3 through S0183, which is refuted; the bound itself is S4220.
