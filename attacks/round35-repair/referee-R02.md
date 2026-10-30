# Referee R02 (round 35): S2460-S2466

Proof file: `attacks/round31-argon/09-single-flat-l1-code-merging.md`.

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2460 | Wrong | no | $P_{l,y}$ does not preserve $V$: for $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$, $P_{1,e_1}\tau_2\notin V$. Clause 1 "preserves $S(V)$, $L_S(V)$" and clause 2 "$\phi\in S(V)$" are false. Clause 3 holds. |
| S2461 | Wrong | no | Explicit $d=3$, $M=4$: clusters $\{1,2\},\{3,4\}$ merge on another coset, so "characters remain distinct" fails; the display of clause 2 fails and $e_B(V)=4>3$. |
| S2462 | Minor | yes | All three clauses check. Only slip: neither $s_{\mathbb R}$ nor $s_{\mathbb R}(6)=6$ is in S0544 (they are in S2100); three-line derivation below. |
| S2463 | Wrong | no | Listed sizes sum to 642, not 625. True sizes $120,105,30,300$, true $|Q_{w_0}|=8,7$, and "250" is 295. Dickson elimination is true but its proof needs the repair below. |
| S2464 | Wrong | no | The fixed vector $w'_H$ is false: a realised rank-5 $Q$ with $k=2$ has $4c'\equiv(1,0,1,0,1,1)$ mod 2. Every other clause checks. |
| S2465 | Gap | unknown | 2a misses $S=\pm4\pm4i$ (explicit family with $\min v=5$); 2c cites S0425 for a depth it does not give, false on S0940; Case 3 has no proof. 2a and 2c repair; Case 3 does not. |
| S2466 | Wrong | no | Clause 1: $s_{\mathbb R}(8)\le8$ is false, $s_{\mathbb R}(8)=10$ (S2221, explicit matrix below). Clause 3 rests on the false S2461(2). Clause 2's implication holds. |

## Notes

### S2460

- Counterexample to clause 1: $d=2$, $M=2$, $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$, $V=\mathrm{span}(\tau_1,\tau_2)$ = functions constant on $\{00,01,10\}$. Then $P_{1,e_1}\tau_2=(-1)^{x_1x_2+x_2}$ has value $1$ at $00$ and $-1$ at $01$, so it is not in $V$. The displayed formula is right, but it is $\tau_j$ times a character of $x$, so $P_{l,y}$ is not diagonal on $V$.
- Clause 2: same family, $U=\langle e_1\rangle$: $S_{1,U}\tau_2=2\mathbf 1_{x_2=0}\notin V$, so $\phi_{j,l}\in S(V)$ is false. On $\mathbb F_2^3$ (dummy $x_3$) the support has dimension 2, not a translate of a subspace of $U$. $\delta_{j,l}$ is undefined in the Statement; the true valuation is $2k-r$, $r=\mathrm{rank}(B_j-B_l)|_U$, so $\delta=0$.
- Clause 1, last sentence: true; in fact $\epsilon_{j,l}\in\{0,1\}$, since $(\tau_j/\tau_l)(y)^2=(-1)^{(B_j-B_l)(y,y)}=1$ on the kernel.
- Clause 3: correct with $\bar e_B(n)$ read as the supremum of $e_B$ over $n$-dimensional single-flat families (undefined in the card).
- Clause 4: vacuous, by the same identity the ratio is $\pm1$ on $\ker(B_2-B_1)$, so the hypothesis never holds.
- The successor keeps the formulas, clause 3, and $\phi_{j,l}$ as a stabilizer state outside $V$.

### S2461

- Counterexample: $x=(a,b,c)\in\mathbb F_2^3$, $\tau_1=1$, $\tau_2=i^b(-1)^c$, $\tau_3=(-1)^{ab+b}$, $\tau_4=i^b(-1)^{ab+b+c}$, $U=\langle e_a\rangle$. All $B_l(e_a,e_a)=0$; $B_1-B_2=B_3-B_4=b\otimes b$ vanishes on $\mathbb F_2^3\times U$.
- At $x_{C_0}=e_b$ the characters at $e_a$ are $(+,+,-,-)$, so $I_1=\{1,2\}$, $I_2=\{3,4\}$, $s=2$, $e_U=2$. On $C=U$ all four are $+$: the partition is not invariant.
- $t=\frac14(\tau_1+i\tau_2-\tau_3-i\tau_4)=\mathbf 1_{\{a=0,b=1,c=1\}}\in R^A$, the $\tau_l$ are independent (on $b=1$ they are unit multiples of $H_4$), and $\varpi^2\Sigma_1(0)=\varpi^2\frac{1+i}4\notin R$. So the display of clause 2 is false.
- $e_B(V)\ge4$ (depth of $c$), while $\tau_2$ takes all four units, so $e_B(V_1)=e_B(V_2)=1$: $e_B(V)\le e_U+\max e_B(V_\alpha)=3$ is false. The $a_{\max}$ inequality is not refuted here ($a_{\max}(V)\le1$) but has no proof.
- Decisive step: card proof "the $s$ characters remain distinct on every coset". The ratio $\chi_{\alpha,C}/\chi_{\beta,C}$ picks up $(-1)^{(B_\alpha-B_\beta)(x_C+x_{C_0},\cdot)}$, which can cancel it.
- Clause 1 is correct (S0424 with $A=U$, $\Phi=\mathrm{id}$, $\rho=1$). A corrected clause 2 needs the extra hypothesis that the characters stay distinct on every coset.

### S2462

- Clause 1: direct; $\ell_l(x_a+z)=\ell_l(x_a)$ on $K$ and the $q_l$ expansion give the factorisation; $D_a$ has unit entries.
- Clause 2: $c'=c-v_a$ supported on $J_a$; over the local PID $R$ the Smith form of $N^{\mathbb R}_{F_a,J_a}$ gives $\varpi^{s}D_ac'\in R^M$. Correct.
- Clause 3: $V_a=0$, and $a_{\max}\le e_B$ because $L_B\subseteq L_S(V)$. Correct.
- Slip: $s_{\mathbb R}$ and its values are not in S0544 (they are in S2100(ii), not in `uses`). Repair: a rank-6 $\pm1$ matrix has a nonsingular $6\times6$ minor $N'$ with $\det N'=\pm2^5D$, $|D|\le5$, and $2\mid d_i$ for $i\ge2$, so $v_2(d_6)\le(5+2)-4=3$; equality at $J-2I$.


### S2463

- Clause 1 by hand, with $\sum_lw_l=0$ forced by the all-ones row. $(0,1,1,1,1,2)$: pattern $(2,-1,-1,-1,1,0)$, $6\cdot5\cdot4=120$ vectors, $|Q|=4\cdot2=8$. $(1,1,1,1,2,2)$: $(2,2,-1^4)$ gives 15, $(2,-2,1,1,-1,-1)$ gives 90, total 105, $|Q|=7$ in both. $(1,1,1,1,1,3)$: $(3,-1^4,1)$, $6\cdot5=30$. $(1,1,1,2,2,3)$: $(3,2,-2,-1^3)$ gives 120, $(3,-2,-2,1,1,-1)$ gives 180, total 300.
- With the correct $15,45,10$ these sum to exactly 625; the sealed list sums to 642. So "exactly 625" and the 7 abs-profiles stand, but four sizes, two $|Q_{w_0}|$ and "250" (true: 295) are false. Two abs-profiles split into two orbits, so there are 9 $\mathrm{Sym}_6$-orbits. The script log is not needed; the arithmetic decides it.
- Clause 2, first sentence: true, but the card's "dyadic weight" sentence and the route's "factors through $\mathbb F_2^3$" are not proofs. Repair: take $l_0$ with $|w_{l_0}|=3$ and $g_l=\mathrm{sgn}(w_lw_{l_0})f_lf_{l_0}$, so $\sum_l|w_l|g_l=0$. Rank 5 forces all five rows of $Q_{w_0}$ to occur.
- In $(1,1,1,1,1,3)$ the five cells are $\{g_l=+1\}$. In $(1,1,1,2,2,3)$, two cells are $\{g=+1\}$ for the weight-2 columns, call them $h_2,h_3$; with $\tau=1\oplus h_2\oplus h_3$ the other three are $\tau\oplus\{g_l=+1\}$ for the weight-1 columns. All five indicators are nonzero of degree $\le2$, so density $\ge\frac14$ each, total $\ge\frac54>1$.
- Consequence: $\max_l|w_l|\le2$ and $\sum_l|w_l|\in\{2,4,6,8\}$ hold, which is all S2464 and S2465 use.

### S2464

- Clause 1, first three bullets: correct. Sign: "$k\ge1$" and $(w_0)_{l_*}=1$ need $w_0$ chosen up to sign. Profile $(1^6)$: by hand, rows are the 5 edges of a graph on $\{2,\dots,6\}$ (bisections), the minor is $2X-J$ with $X$ the incidence matrix, $|\det|=8|\det X|=16$. So $k=1$ holds without the script.
- Profile $(0,0,1,1,1,1)$: rows are $(p_i,a,b)$, $p_0=(1,1,1,1)$, $p_1=(1,1,-1,-1)$, $p_2=(1,-1,1,-1)$. Then $|\det M_{0,-4}|=4|\det T|$ with $|\det T|\in\{4,8\}$, and $k=2$ iff two types carry opposite diagonal pairs in $(a,b)$. So $k\le2$ is correct.
- Counterexample to the fixed $w'_H$: rows $(p_0,+,+),(p_0,-,-),(p_1,+,-),(p_1,-,+),(p_2,+,+)$; realised on $\mathbb F_2^3$ by $q_2=y_1+y_1y_2$, $q_3=y_1y_2$, $q_4=y_1$, $q_5=y_2y_3$, $q_6=y_2y_3+y_1y_2$. Here $|\det M_{0,-4}|=32$; $y=(1,0,0,0,0)$ gives $4c'=(-1,2,1,0,1,1)$, whose third entry is odd while $w'_H$ has $0$ there.
- Depending on the subset, the odd vector is $(1,1,0,0,1,1)$, $(1,0,1,0,1,1)$ or $(0,1,1,0,1,1)$. All have even weight, which is all S2465 uses, so the corrected clause reads "$w'_H$ of even weight, depending on $Q$".
- Clause 2: correct, independent of the script: a row or column not in $\pm H_4$ has coefficient $\pm\frac12$ against $H_4$, producing a minor of determinant $\pm8$; the all-ones row and first column exclude sign flips. Slips: $B^{-1}N$ means rows $Z$ only; $4H_4^{-1}=H_4^T$.

### S2465

- Subcase 2a, profiles with $\sum|w_l|=6$: the route's "$|S|^2<36$ is not divisible by 32" is false ($32<36$). Repair: $v(S)\ge5$ and $S\ne0$ force $|\mathrm{Re}\,S|+|\mathrm{Im}\,S|\ge8>6$.
- Subcase 2a, $(1,1,1,1,2,2)$: "$\min_{S\ne0}v(S)\le4$" is false. $A=\mathbb F_2^4\ni(y_1,y_2,y_3,\mu)$, $\tau_1=1$, $\tau_2=(-1)^{y_1y_2}$, $\tau_{3..6}=i^\mu(-1)^{q_l}$, $q_3=y_1$, $q_4=y_2$, $q_5=y_1+y_1y_2+(y_1+y_2)y_3$, $q_6=y_2+y_1y_2+(y_1+y_2)y_3$, $w_0=(2,-2,1,1,-1,-1)$. Both fibres have rank 5 and $S=(4-4i)\mathbf 1_{\{y_1=y_2=\mu=1\}}$, $v=5$.
- Repair of 2a, using $\tau_l\equiv1+\ell_l(x)\varpi$ mod $\varpi^2$: for $\min v=m\ge5$, reduce $\varpi^2t=\varpi^{2+m}c_{l_*}\psi+\sum_ld_l\tau_l$ mod $\varpi$ and mod $\varpi^2$. This forces $\varpi^6c_{l_*}\in R$; the remaining case makes $\mathrm{supp}\,\psi$ a hyperplane where all $\tau_l=\pm1$, so all $\ell_l=0$, a contradiction.
- Subcase 2c, last branch: S0425 gives $\varpi^4\psi\in L_S(V_4)$, not $\varpi^2\psi$. For $V_4$ of S0940 (rigid, atoms non-flat) $\psi$ has depth exactly 4, so the step and the route's "codimension-2 subflat" are false. S0546 is deprecated and not in `uses`.
- Repair of 2c: the same expansion gives $\kappa\psi\equiv\nu\lambda(x)$ mod $\varpi$, $\kappa=\varpi^7c_4$, $\lambda=\sum_l(w'_H)_l\ell_l$. So either $\varpi^6c_4\in R$, or $\mathrm{supp}\,\psi$ is a hyperplane and $\psi\in\Sigma(V)$.
- Subcase 3a: no proof is given. "As verified in Section 3" points at nothing; `scripts/r31_09_finish_case3.py` only lists monic nullvector patterns. "$\frac12S_k\in S(V)$ whenever the ratio is real" is false when $h$ in $\tau_{4+k}/\tau_{j_k}=(-1)^h$ is not affine (support a non-flat quadric). The dichotomy on $2\times2$ minors is asserted.
- Subcase 3b: $\bigcap_aV_a=0$ gives no exponent; the bound depends on how close the $V_a$ are 2-adically. The step "cleared within $\varpi^4$" is the missing theorem.
- Note: S0541 with S2161 gives $a_{\max}(V)\le6$ whenever some $\tau_l$ is not constant on the atoms of the other five; Case 3 only needs the complementary family.

### S2466

- Clause 1: $s_{\mathbb R}(8)=10$ by S2221 (refereed), so "$s_{\mathbb R}(M)\le8$" is false at $M=8$; S0544 says nothing on it. Own check: $Y=I+P+P^3$ (circulant order 6, $\det Y=-9$), $u=(0,1,1,1,1,1)^T$, $v=(1,0,1,0,1,1)^T$, $X=\begin{pmatrix}Y&u\\v^T&0\end{pmatrix}$, $\det X=16$ with $Y$ odd, so the cokernel is $\mathbb Z/16$ at 2. Then $N=\begin{pmatrix}1&\mathbf 1^T\\\mathbf 1&J-2X\end{pmatrix}$ has $v_2(d_8)=5$. So $e_B(V)\le s_{\mathbb R}(M)$ gives only 10 at $M=8$.
- Clause 1, Hadamard-free bound: the card's "$\epsilon\le8$ ... then $\varpi^6$" is a non sequitur, and S2162 defines no such pattern. $7\times7$ minors of $H_8$ have $A^{-1}=\frac18(A^T\pm bc^T)$, so $\epsilon=4$: Hadamard minors are not the deep ones, and the rank-7 matrices with $\epsilon=8$ of S2162(1) are Hadamard-free.
- Clause 2: the implication is correct (argument of S2460(3) with the given $e_B(V|_{H_b})\le6$). The parenthetical rests on S2465's Case 3 and has no proof there.
- Clause 3: the only proof step is S2461(2), which is false (display and $e_B$ form); its $a_{\max}$ form is unproved. The bound $a_{\max}(V_\alpha)\le4$ (S0425) and the existence of $U$ (any $u\in K$, $d\ge M$) are fine. For $s=1$ the clause is S2465 or trivial.
