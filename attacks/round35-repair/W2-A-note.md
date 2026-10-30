# Round 35, W2-A note: proofs for the successors of S2361-S2363, S2460-S2466, S2883(2)

Date 2026-10-30. Only what is not already in routes 04, 09, 30, or in the referee files R01, R02, R12. Read, not run: no script was executed. Throughout $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$ as in S0100, so $2=-i\varpi^2$, $4=-\varpi^4$, and every unit of $\mu_4$ is $\equiv1\pmod\varpi$.

## 1. Code merging (S3780) {#sec-1}

Route 04 Lemma 2.1 proves the homomorphism, its kernel, the two cases and $\dim\mathcal C_{12}=2^n/|H_1\cap H_2|$. Two lines are not there.

*Smallest code.* A Pauli $g$ with $gv=v$ for all $v\in\mathcal C_i$ lies in $H_i$: from $gP_{\mathcal C_i}=P_{\mathcal C_i}$ and $P_{\mathcal C_i}=|H_i|^{-1}\sum_{h\in H_i}h$, linear independence of the Paulis gives $gH_i=H_i$. So a stabilizer code containing $\mathcal C_1+\mathcal C_2$ has its group inside $H_1\cap H_2$, hence contains $\mathcal C_{12}$.

*Isotropic bound.* $|G_i|=|H_i|=2^n/d_i$ and $|G_1+G_2|\le2^n$ give $|G_1\cap G_2|\ge2^n/(d_1d_2)$, so $\dim\mathcal C_{12}\le2^{n+1}/|G_1\cap G_2|\le2d_1d_2$. The sealed $2d_1d_2/2^n$ is an arithmetic slip (R01).

## 2. Pauli action and contraction (S3781, S3782) {#sec-2}

S3781 is route 04 Theorem 3.1(1), proved there over the ring above. Two additions.

*Fibres.* The route takes $F_J=\{x_J=0\}$. With $y_J$ arbitrary the same line works: for $i_0\in J\subseteq\mathrm{supp}(a)$ the coordinate $x_{i_0}$ is non-constant on $\tilde A$ when $a\notin U$, so $\tilde A\cap\{x_J=y_J\}$ has dimension $\le d$.

*Which $\gamma$ occurs.* For $a\in U$ write $g\phi=\omega\phi$ on $A$. Then $g^2=I$ gives $\omega(x)\omega(x\oplus a)=1$. With $\omega=\zeta_0(-1)^\ell$, $\ell$ affine: if $\zeta_0=\pm i$ then $\ell$ cannot be constant, as $\zeta_0^2=-1$. So $\gamma=\varpi$ occurs only with $\ell$ non-constant; a constant ratio gives $\gamma\in\{0,2\}$ (R01).

S3782 is route 04 Theorem 3.1(2), first and third bullets. The route's equality $\dim V_X=\dim\mathrm{aff}-\ell$ is proved only as $\ge$, and only $\ge$ is sealed in S3782. R01 checked the contraction identity.

## 3. Closure on a flat with an exceptional set (S3783) {#sec-3}

This is the proof of round 24 route 04 Theorem 4.2 (S0052), and of route 04 (round 31) Theorem 4.1(1), written for a set $E$. The same pairing is S3620 and W2-F Lemma 1.1; the form here keeps the ceiling, so that it also covers the threshold $a-1+\lceil\frac k2(e+3)\rceil$ at $k\ge3$.

Let $y\in S\setminus E$ and suppose $p_1$ has degree $\le k$, $p_1|_E=0$, $p_1(y)=1$. Take a product $p_2$ of at most $a$ affine forms with $p_2(y)=1$ and $p_2=0$ on $(S\setminus E)\setminus\{y\}$ (the isolation lemma behind S0047), put $W=F\cap\{p_2=1\}$ and $p=p_1p_2$, $0/1$-valued. Points of $S\cap E$ die by $p_1$, the rest of $S\setminus E$ by $p_2$, so $\sum_{x\in F}p(x)\mathbf 1_S(x)=1$. Since $p=0$ on $E$ and $G=\mathbf 1_S$ on $F\setminus E$,
$$1=\sum_{x\in F}p(x)G(x)=\sum_sb_s\sum_{x\in A_s\cap W}\tau_s(x)p_1(x).$$
$A_s':=A_s\cap W$ is empty or a flat of dimension $d'\ge\max(0,\dim A_s-a)$. On it $p_1=\frac12(1-(-1)^{p_1})$, and round 24 route 04 Lemma 4.1 gives $v(\sum_{A_s'}\tau_s)\ge d'\ge\lceil2d'/k\rceil$ and $v(\sum_{A_s'}\tau_s(-1)^{p_1})\ge\lceil2d'/k\rceil$ (valuations are integers). So the inner sum has valuation $\ge\lceil2(\dim A_s-a)/k\rceil-2$, and each term has valuation $\ge1$ by hypothesis. Then $1\in\varpi R$, a contradiction. Hence $y\in\mathrm{cl}_k(E)$.

For $S\subseteq\Lambda_k$: $S\subseteq\mathrm{cl}_k(E)$ gives $h_S(k)\le h_E(k)$, and $h_S(k)=|S|$ since degree-$k$ monomials separate points of $\Lambda_k$.

Sufficient forms of the hypothesis, with $e=\max(0,-v(b_s))$, $d=\dim A_s$:
- route form: $d+\frac k2v(b_s)\ge a+\frac{3k}2$ is $2(d-a)/k+v(b_s)\ge3$. So route Theorem 4.1(1) is the case $S=\Lambda_k\cap F$, $a=a_N$, $E=U(F)$, $G=\sum_{s\notin X(F)}$.
- $d\ge a+\frac k2(e+3)$, for every $k\ge2$.
- $d\ge a-1+\lceil\frac k2(e+3)\rceil$, for $k\ge3$: then $2(d-a)/k\ge e+3-2/k>e+2$, so the ceiling is $\ge e+3$. At $k=2$ this fails by one (R12).

## 4. Tree leaf bound (S3784) {#sec-4}

R01 checks the inline potential argument of S2363(2). A direct count: let $e=\lceil(M_0-I_*)/r_{\min}\rceil\ge1$. A code child has $M\le I_*$, so it is a leaf. Along a root-to-leaf path $F^0,\dots,F^s$ the edges $1,\dots,s-1$ are complement edges, so $M(F^{s-1})\le M_0-(s-1)r_{\min}$. As $F^{s-1}$ is internal, $M(F^{s-1})>I_*$, whence $s-1<(M_0-I_*)/r_{\min}$ and $s\le e$. Every edge adds at most $m_*$ to the codimension, so $t_{\max}\le m_*e$. If $\ell(h)$ bounds the leaves below a node of height $\le h$, then $\ell(h)\le1+m_*\ell(h-1)$, $\ell(0)=1$, so $\ell(e)\le(m_*+1)^e$. Each leaf has $M\le I_*$. For $M_0\le I_*$ the root is the only leaf and the sealed exponent may be negative: this is the range added.

## 5. Signed Pauli action and the hyperplane split (S3785, S3786) {#sec-5}

Notation of route 09 Section 1: $\tau_l=i^{\ell_l}(-1)^{q_l}$, $\tau_l(0)=1$, $B_l=B_{q_l}\oplus\ell_l\otimes\ell_l$, $\tau_l(x+y)=\tau_l(x)\tau_l(y)(-1)^{B_l(x,y)}$, $(P_{l,y}f)(x)=\tau_l(y)^{-1}(-1)^{B_l(x,y)}f(x+y)$.

*Group and formula.* Bilinearity of $B_l$ and the shift law give $P_{l,y}P_{l,z}=P_{l,y+z}$ and the displayed action on $\tau_j$ (route 09 Lemma 1.1). So each $P_{l,y}$ is a Pauli on $A$ with $P_{l,y}^2=I$, hence Hermitian, and $\{P_{l,y}:y\in U\}$ is an abelian group not containing $-I$. The action is $\tau_j$ times a character of $x$, not a scalar: $P_{l,y}$ need not preserve $V$ (R02).

*Subgroup sum.* Fix $l,j$, $\rho=\tau_j/\tau_l$, $\beta=B_j-B_l$, $U$ of dimension $k$, $\beta_U=\beta|_{U\times U}$, $r=\mathrm{rank}\,\beta_U$, $R_U=\mathrm{rad}\,\beta_U$, and $\psi_x(y)=\rho(y)(-1)^{\beta(x,y)}$ on $U$. Then $\psi_x(y+y')=\psi_x(y)\psi_x(y')(-1)^{\beta(y,y')}$, so $\psi_x|_{R_U}$ is a character, $\pm1$-valued since $\rho(y)^2=(-1)^{\beta(y,y)}=1$ on $R_U$. Write $U=R_U\oplus U'$ with $\beta$ non-degenerate on $U'$. Then
$$\sum_{y\in U}\psi_x(y)=\Big(\sum_{R_U}\psi_x\Big)\Big(\sum_{U'}\psi_x\Big).$$
The first factor is $0$ unless $\psi_x|_{R_U}\equiv1$, and then $2^{k-r}$. The second, $G_x\in\mathbb Z[i]$, has $|G_x|^2=2^r$ by non-degeneracy, so $G_x=(\text{unit})\varpi^r$. The points with $\psi_x|_{R_U}\equiv1$ form $F:=\{x:(-1)^{\beta(x,y)}=\rho(y)\ \forall y\in R_U\}$, empty or a flat of codimension $\mathrm{rank}(\beta|_{\mathbb F_2^d\times R_U})$. Hence $S_{l,U}\tau_j=\varpi^{2k-r}\phi$ with $\phi$ $\mu_4$-valued on $F$, zero off it. As $2^{-k}S_{l,U}$ is the projector of a Pauli group, $\phi$ is a stabilizer state (or zero). So the valuation is exactly $2k-r$; the $\delta$ of the sealed clause is $0$, and $F$ is not a translate of a subspace of $U$ in general.

*Hyperplane split (S3786).* Let $e$ be as in the card, $b$ with independence on $H_b$, $\xi=\zeta(-1)^b$. For $t=\sum c_l\tau_l\in L_V$, restriction to $H_b$ gives $\varpi^e(c_1+\xi c_2)\in R$ and $\varpi^ec_l\in R$ ($l\ge3$). Subtracting these terms from $\varpi^et$ leaves $\varpi^ec_2(\tau_2-\xi\tau_1)=-2\xi\varpi^ec_2\,\phi$, $\phi=\tau_1\mathbf 1_{H_{1-b}}=\frac12(\tau_1-\xi^{-1}\tau_2)$. This $\phi$ is a stabilizer state in $V$, $H_{1-b}\ne\emptyset$, and the remainder lies in $R^A$; as $\phi$ has unit entries, it lies in $R\phi$. So $\varpi^et\in L_S(V)$. This is the inline proof of S2460(3) with $\bar e_B$ replaced by the local exponent.

## 6. Coset cluster decoupling (S3787) {#sec-6}

$U$ common isotropic means $B_l|_{U\times U}=0$ for all $l$. Then $\chi_{l,C}(z)=(-1)^{B_l(x_C,z)}\tau_l(z)$ is a character of $U$, $\pm1$-valued, independent of the representative $x_C$, and $\tau_l(x_C+z)=\tau_l(x_C)\chi_{l,C}(z)$.

Under hypothesis (H) of the card, on each coset $C$ the classes $I_\alpha$ carry one character $\chi_{\alpha,C}$ each, and these $s$ characters are distinct. For $t=\sum c_l\tau_l\in L_V$ and $t_\alpha=\sum_{l\in I_\alpha}c_l\tau_l$,
$$t(x_C+z)=\sum_\alpha t_\alpha(x_C)\chi_{\alpha,C}(z)\in R\quad(z\in U),$$
so S0424 (with $A=U$, $\Phi=\mathrm{id}$, $\rho=1$) gives $\varpi^{e_U}t_\alpha(x_C)\in R$. Replacing $x_C$ by $x_C+z$ multiplies this by a sign, so $\varpi^{e_U}t_\alpha\in R^A$, that is $\varpi^{e_U}t_\alpha\in L_{V_\alpha}$. Then $\varpi^{e_U+a}t_\alpha\in L_S(V_\alpha)\subseteq L_S(V)$ for $a=\max_\alpha a_{\max}(V_\alpha)$, and summing over $\alpha$ gives the bound. For $e_B$ use the same line with the basis $\{\tau_l\}$. The sealed proof asserted distinctness on every coset without proof, and R02's example shows it can fail: the hypothesis is needed for this proof. With $s\le2$, $|I_\alpha|\le4$, S0425 gives $2+4=6$.

## 7. Rank-5 nullvector enumeration and elimination (S3788, S3789) {#sec-7}

The enumeration below replaces the script log; it needs no computer.

*Bound.* Let $w$ be primitive with $\sum w_l=0$, and $Q_w$ of rank 5. Five independent rows have signed $5\times5$ minors $(m_l)=16kw$, $k\in\mathbb Z_{\ge1}$, with $16\mid m_l$, $|m_l|\le48$ (Hadamard). So $|w_l|\le3$.

*Reduction to the support.* Let $w'$ be $w$ on its support of size $s$, and $r(w')$ the rank of $\{v\in\{\pm1\}^s:v\cdot w'=0\}$. Coordinates off the support are free, so $\mathrm{rank}\,Q_w=r(w')+6-s$ and we need $r(w')=s-1$. Also $\sum|w_l|$ is even, $\gcd=1$, and $w'$ has a zero-sum signing.

*Exhaustion.* Writing multisets of absolute values, those with even sum, $\gcd1$, and a zero-sum signing are the following; each excluded one has a forced extra relation or too few rows.

| $s$ | multiset | signing | outcome |
|---|---|---|---|
| 2 | $11$ | $(1,-1)$ | keep |
| 3 | $112$, $123$ | $(1,1,-2)$, $(1,2,-3)$ | only $\pm\mathbf 1$: rank 1 |
| 4 | $1111$ | $(1,1,-1,-1)$ | keep |
| 4 | $1113$, $1223$ | $(3,-1,-1,-1)$, $(3,1,-2,-2)$ | only $\pm\mathbf 1$ |
| 4 | $1122$, $1133$, $2233$ | $(a,-a,b,-b)$ | $v_1=v_2$, $v_3=v_4$: rank 2 |
| 5 | $11112$ | $(2,1,-1,-1,-1)$ | keep |
| 5 | $11123$ | $(3,1,-2,-1,-1)$ | 3 rows |
| 5 | $11233$ | $(3,2,-3,-1,-1)$ | 2 rows |
| 5 | $12333$ | $(3,3,-3,-2,-1)$ | 3 rows |
| 5 | $11222$ | $(2,2,-2,-1,-1)$ | $v_4=v_5$ forced mod 4: rank $\le3$ |
| 5 | $12223$ | $(3,2,-2,-2,-1)$ | 3 rows |
| 5 | $22233$ | $(3,3,-2,-2,-2)$ | only $\pm\mathbf 1$ |
| 6 | $111111$, $111113$, $111122$, $111223$ | see table below | keep |
| 6 | $111133$ | $(3,1,1,-3,-1,-1)$ | $v_1=v_4$ (other terms $\le4<6$): rank $\le4$ |
| 6 | $222233$ | $(3,2,2,-3,-2,-2)$ | $v_1=v_4$ (other terms are in $\{0,\pm4,\pm8\}$): rank $\le4$ |
| 6 | $111333$ | $(3,3,-3,-1,-1,-1)$ | $v_4=v_5=v_6$ (mod 3): rank $\le3$ |
| 6 | $113333$, $223333$ | $(3,3,a,-3,-3,-a)$ | $v_3=v_6$ (mod 3): rank $\le4$ |
| 6 | $112222$ | $(2,2,1,-2,-2,-1)$ | $v_3=v_6$ (mod 4): rank $\le4$ |
| 6 | $112233$ | $(3,3,-2,-2,-1,-1)$ or $(3,2,1,-3,-2,-1)$ | 5 rows, rank 4 in both |
| 6 | $122223$ | $(3,2,1,-2,-2,-2)$ | 4 rows |
| 6 | $122333$ | $(3,3,1,-3,-2,-2)$ | 3 rows |

Not zero-summable, hence absent: $13$, $233$, $1333$, $23333$, $133333$.

*Survivors.* Each signing below has rank exactly $s-1$ (the rows are listed by solving $v\cdot w=0$; R02 lists the counts). Numbers are up to global sign.

| profile | signing | vectors | $|Q_w|$ |
|---|---|---|---|
| $(0,0,0,0,1,1)$ | $(1,-1)$ | 15 | 16 |
| $(0,0,1,1,1,1)$ | $(1,1,-1,-1)$ | 45 | 12 |
| $(0,1,1,1,1,2)$ | $(2,1,-1,-1,-1)$ | 120 | 8 |
| $(1,1,1,1,1,1)$ | $(1,1,1,-1,-1,-1)$ | 10 | 10 |
| $(1,1,1,1,2,2)$ | $(2,2,-1^4)$: 15; $(2,-2,1,1,-1,-1)$: 90 | 105 | 7 |
| $(1,1,1,1,1,3)$ | $(3,1,-1^4)$ | 30 | 5 |
| $(1,1,1,2,2,3)$ | $(3,2,-2,-1^3)$: 120; $(3,1,1,-2,-2,-1)$: 180 | 300 | 5 |

Total $625$. The first five profiles hold $295$ vectors.

*Elimination (S3789, R02's repair).* Let $f_l=(-1)^{q_l}$, $\sum_lw_lf_l=0$ pointwise, $|w_{l_0}|=3$, $g_l=\mathrm{sgn}(w_lw_{l_0})f_lf_{l_0}$. Then $3+\sum_{l\ne l_0}|w_l|g_l=0$. Rank 5 and $|Q_w|=5$ force all five rows to occur on $\mathbb F_2^m$. Let $k_l=\frac12(1+g_l)$; each $k_l$ is an $\mathbb F_2$-polynomial of degree $\le2$.

Profile $(1,1,1,1,1,3)$: exactly one $g_l$ is $+1$ at each point, so the five $k_l$ are the indicators of a partition into five non-empty sets.

Profile $(1,1,1,2,2,3)$: with weight-2 columns $2,3$ and weight-1 columns $4,5,6$, the rows are $R_1$: $g_2=+,g_3=-,g_4=g_5=g_6=-$; $R_2$: the same with $2,3$ swapped; $R_3,R_4,R_5$: $g_2=g_3=-$ and exactly one of $g_4,g_5,g_6$ is $-$. Then $\mathbf 1_{R_1}=k_2$, $\mathbf 1_{R_2}=k_3$, and with $\sigma=1\oplus k_2\oplus k_3$, $\mathbf 1_{R_{2+j}}=\sigma\oplus k_{3+j}$. All have degree $\le2$.

In both cases five non-zero polynomials of degree $\le2$ with disjoint supports each have density $\ge\frac14$ (Reed-Muller minimum distance, S2421), total $\ge\frac54>1$. So neither profile is realised.

## 8. Sign matrices: parity dichotomy and rank-5 Smith forms (S3790, S3791) {#sec-8}

Fact used: all $2\times2$ minors of a $\pm1$ matrix are even, and an $n\times n$ $\pm1$ determinant is divisible by $2^{n-1}$. So over $\mathbb Z_{(2)}$ the Smith form of a nonsingular $n\times n$ $\pm1$ matrix is $(d_1,\dots,d_n)$ with $v_2(d_1)=0$, $v_2(d_i)\ge1$ for $i\ge2$.

*S3790.* Rank $\rho\le3$: a nonsingular $\rho\times\rho$ minor has $|\det|=2^{\rho-1}$ (divisibility and Hadamard: $1$; $2$; $4$). Rank 4: a nonsingular $4\times4$ minor has $|\det|\in\{8,16\}$. If some minor has $|\det|=2^{\rho-1}$, its columns lie in the parity lattice $L_\rho$ of index $2^{\rho-1}$, so they are a basis of it: $2\mathbb Z^\rho\subseteq L_\rho$ gives $2B^{-1}$ integral, and each column of $N$ on the rows of $B$ lies in $L_\rho$. Rows of $B$ span the row space, so the integer vectors $e_c-\sum f_{l,c}e_l$ lie in $\ker N$.

Otherwise $\rho=4$ and every nonsingular $4\times4$ minor is Hadamard. Fix one, $B$, on rows $Z$ and columns $I$. For another column $c$ on $Z$, $y=B^{-1}c=\frac14B^Tc$ has $\|y\|=1$ and entries in $\{0,\pm\frac12,\pm1\}$. Four entries $\pm\frac12$ would give, by an exchange, a minor of determinant $\pm8$; so $c=\pm$ a column of $B$ on $Z$. The transpose argument gives every row $=\pm$ a row of $Z$ on $I$, hence on all columns, as $Z$ spans the row space. With an all-ones row in $Z$ and a constant column in $I$ (possible: extend them to a row and a column basis) the signs are all $+$.

*S3791.* Part (a) is the bound of section 7 for $M_0$. Part (b): for $|w_{l_*}|=1$, $A=A_{l_*}$ has $v_2(\det A)=4+v_2(k)$. If $k$ is odd the Smith valuations are $(0,1,1,1,1)$, so $2A^{-1}$ is $2$-integral. If $k=2$ they are $(0,1,1,1,2)$: writing $A=U\mathrm{diag}(d)W$, $4A^{-1}\equiv pq^T\pmod2$ with $p,q\ne0$ the reductions of a column of $W^{-1}$ and a row of $U^{-1}$. Row $0$ of $A$ is $\mathbf 1^T$, so $\mathbf 1^TA^{-1}=e_0^T$, $\mathbf 1^T(4A^{-1})\equiv0$, hence $\mathbf 1\cdot p\equiv0$.

Part (c), $k=1$ on $(1^6)$. Let $w=\mathbf 1_I-\mathbf 1_J$, $|I|=|J|=3$. Rows orthogonal to $w$ are $\pm\mathbf 1$ or $\pm(\mathbf 1-2e_i-2e_j)$, $i\in I$, $j\in J$. Subtracting the all-ones row, $|\det A_l|=16|\det E_l|$, $E_l$ with rows $\mathbf 1$ and four edge vectors $e_i+e_j$ of a bipartite graph $G$ on $I\sqcup J$, column $l$ deleted. A cycle would make the rows dependent, so $G$ is a forest with two components $C_1,C_2$. Negating the columns of $J$ turns edges into a totally unimodular network matrix whose kernel off $l\in C_2$ is spanned by $\mathbf 1_{C_1}$; expanding along the first row gives $|\det E_l|=\big||C_1\cap I|-|C_1\cap J|\big|$. A tree meets both sides or is a single vertex, so with $|I|=|J|=3$ this difference is at most $1$. It is non-zero, so $k=1$.

## 9. The case M = 6 (S3792, S3793) {#sec-9}

*Two expansions.* With $\tau_l=i^{\ell_l}(-1)^{q_l}$, $\tau_l(0)=1$: $\tau_l\equiv1\pmod\varpi$ and $\tau_l\equiv1+\varpi\ell_l\pmod{\varpi^2}$, since $i\equiv1+\varpi$, $-1\equiv1\pmod{\varpi^2}$.

*Size.* If $0\ne z\in\mathbb Z[i]$ and $v(z)\ge5$, then $z=4(1+i)u$ and $|\mathrm{Re}\,z|+|\mathrm{Im}\,z|\ge8$. For $S=\sum(w_0)_l\tau_l$ the left side is $\le L_1:=\sum|(w_0)_l|$.

*Lemma 9.1.* Let $\tau_1,\dots,\tau_M$ be as above, $0\in K$, $S=\sum(w_0)_l\tau_l$ with $S|_K=0$, $S\not\equiv0$, $m=\min_{S(x)\ne0}v(S(x))$, $\psi=\varpi^{-m}S$, and suppose $\varpi^f t=\kappa\psi+\sum_ld_l\tau_l$ on $A$ with $t\in R^A$, $f\ge1$, $\kappa\in R$, $d\in R^M$. Then $\kappa\in\varpi R$. If moreover $f\ge2$, then $\kappa/\varpi$ is a non-unit or $\{x:\psi(x)\in R^\times\}$ is an affine hyperplane of $A$ not containing $0$.

*Proof.* Mod $\varpi$: $\kappa\psi(x)+D\equiv0$ with $D=\sum d_l$. At $0$, $\psi=0$, so $D\equiv0$; where $\psi$ is a unit, $\kappa\equiv0$. Write $\kappa=\varpi\kappa_1$, $D=\varpi D_1$. Mod $\varpi^2$: $\kappa_1\psi(x)+D_1+\sum d_l\ell_l(x)\equiv0\pmod\varpi$. At $0$: $D_1\equiv0$. So $\kappa_1\psi\equiv\lambda:=\sum\bar d_l\ell_l\pmod\varpi$, a linear form. If $\kappa_1$ is a unit, $\{\psi\text{ unit}\}=\{\lambda=1\}$. $\square$

*S3792, rank 6.* S2462(3) with $s_{\mathbb R}(6)=6$ (S2100).

*Rank 5.* Translate and renormalise so that $K=F_0$ has rank 5 ($f\mapsto\bar\tau_1(\cdot+x_a)f(\cdot+x_a)$ preserves $R^A$ and stabilizer states). Let $N=N_K^{\mathbb R}$, $w_0$, $S$ as above; $S\not\equiv0$ by independence. S3789 gives one of the five profiles, so $\max|w_0|\le2$, $L_1\le8$. Take $l_*$ with $|(w_0)_{l_*}|=1$, $\gamma=c_{l_*}/(w_0)_{l_*}$, $c'=c-\gamma w_0$, $t'=t-\gamma S$. On $K$, $t'=t$, so $Ac'_{-l_*}=t|_Z\in R^5$ with $A=A_{l_*}$ of S3791. In all cases $v_2(\det A)\le5$ gives $4A^{-1}$ $2$-integral: $\varpi^4c'\in R^6$.

Case $(0,0,0,0,1,1)$. $S=\pm(\tau_a-\tau_b)$ has $m\le2$, and $\varpi^4\gamma S\in R^A$, so $\varpi^6\gamma\in R$.

Case $k$ odd, other profiles. $\varpi^2c'\in R^6$, so $\varpi^2\gamma S\in R^A$ and $\varpi^{2+m}\gamma\in R$. If $L_1\le6$ then $m\le4$: done. If $L_1=8$, $m\le6$ with $S(A)\subseteq\{0,\pm4\pm4i,\pm8,\pm8i\}$ for $m\ge5$. Apply Lemma 9.1 with $f=2$, $d=\varpi^2c'$, $\kappa=\varpi^{2+m}\gamma$. For $m=5$: $\kappa\in\varpi R$ gives $\varpi^6\gamma\in R$. For $m=6$: if $\kappa/\varpi$ is a non-unit, $\varpi^6\gamma\in R$. Otherwise $H=\{\psi\ne0\}$ is a hyperplane missing $0$ and on it $S(x)\in\{\pm8,\pm8i\}$, so all six terms align: $\tau_l(x)=\mathrm{sgn}((w_0)_l(w_0)_1)$ on $H$, as $\tau_1=1$. Then $\ell_l=0$ on $H$, which spans $\mathbb F_2^d$; so $\ell_l=0$, $K=A$, $S\equiv0$, a contradiction.

Case $k=2$. By S3791(c) the profile is $(0,0,1,1,1,1)$, $L_1=4$, $m\le4$. Write $4c'=\nu\tilde p+2r$, $\nu\in R$, $r\in R^6$, $\tilde p\in\mathbb Z^6$ with even coordinate sum, from S3791(b) with $\nu=q\cdot t|_Z$. Then $\sum\tilde p_l\tau_l(x)\in\varpi R$, so $\varpi^3t'\in R^A$ and $\varpi^{3+m}\gamma\in R$; $m\le3$ is done. For $m=4$: $S=-\varpi^4\psi$ with $\psi$ valued in $\{0\}\cup\mu_4$. Put $\kappa=\varpi^7\gamma\in R$. Now $\sum\tilde p_l\tau_l\equiv\varpi\lambda\pmod{\varpi^2}$ with $\lambda=\sum\tilde p_l\ell_l$ mod 2, so $\varpi^3t'\equiv\nu\lambda\pmod\varpi$, and $\varpi^3t=-\kappa\psi+\varpi^3t'$ gives $\kappa\psi\equiv\nu\lambda\pmod\varpi$. If $\kappa\in\varpi R$: $\varpi^6\gamma\in R$. If $\kappa$ is a unit: $\mathrm{supp}\,\psi=\{\lambda=1\}=H$, an affine hyperplane, on which $S=4u$ forces the four terms to align, so $\psi=\pm\tau_a\mathbf 1_H\in\Sigma(V)$. Then $\varpi^6\gamma S=-\varpi^3\kappa\psi\in L_S(V)$ and $\varpi^6t'\in\bigoplus R\tau_l$.

In every case $\varpi^6t\in L_S(V)$. $\square$

This is route 09 Case 1 and Case 2 with R02's repairs of 2a and 2c, organised by $v_2(\det A)$. The sealed $(w'_H)$ and the script-checked values of $k$ are not needed.

*S3793.* Multiplication by $\bar\tau_j$ preserves $R^A$ and stabilizer states on $A$, so take $\tau_j=1$. Put $V_5=\mathrm{span}(\tau_m:m\ne l)$. S2161 gives $a_{\max}(V_5)\le4$. $\tau_l\notin V_5$ is not constant on an atom of $V_5$, so S0541 and S0540 give $a_{\max}(V)\le4+2$. $\square$

What stays open in S2465: families with $\rho_{\max}\le4$ in which, for all $j\ne l$, $\tau_l/\tau_j$ is constant on the level sets of the other ratios (route 09 Case 3 has no proof; R02).

## 10. Corank-1 fibres at larger M (S3794, S3795) {#sec-10}

Setting of S2904(2): $\rho_0=M-1$ on $F_0=K$, $w_0$ primitive, $(w_0)_{l_*}=\pm1$, $\gamma=c_{l_*}/(w_0)_{l_*}$, $t'=t-\gamma S$.

*S3794.* If $\varpi^4t'\in L_S(V)$ then $\varpi^4\gamma S=\varpi^4t-\varpi^4t'\in R^A$. For $S=\pm(\tau_a-\tau_b)$, $m\le2$, so $\varpi^6\gamma\in R$ and $\varpi^6t=\varpi^2(\varpi^4t')+\varpi^6\gamma S\in L_S(V)$.

*S3795.* If $\varpi^4c'\in R^M$, apply Lemma 9.1 with $f=4$, $d=\varpi^4c'$, $\kappa=\varpi^{4+m}\gamma$; here $L_1=4$, so $m\le4$. $m\le2$: done. $m=3$: $\kappa\in\varpi R$ gives $\varpi^6\gamma\in R$. $m=4$: if $\kappa/\varpi$ is a non-unit, $\varpi^6\gamma\in R$; otherwise $H=\mathrm{supp}\,\psi$ is a hyperplane on which the four terms align, $\psi=\pm\tau_a\mathbf 1_H\in\Sigma(V)$, and $\varpi^4t=\kappa\psi+\sum d_l\tau_l\in L_S(V)$. $\square$

The sealed proof of S2904(2) skips $m=3$ and asserts $\psi\in S(V)$ at $m=4$, citing the false step of S2465 Subcase 2c. When $\varpi^4c'$ needs subflat character rays (S2904's $\epsilon(A_{M-1})=6$ fibres), the mod-$\varpi$ expansion of Lemma 9.1 is not available and the weight-4 branch stays open.

## 11. Slicing on a flat with full-support depth (S3798) {#sec-11}

Notation of S3797 and S2880. Assume the hypotheses of S3798. As in route 30 Theorem 3.2(2): the proper deep sum lies in $\varpi^{-e_{\mathrm{sh}}}R$ on $F\setminus U_{\le T_*}(F)$, and S2880 on $F$ (R12 accepts the transfer) gives $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ for $l\in F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ matching off $E:=U_{\le T_*}(F)\cup\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$. Let $G$ be the sum of: the shallow pieces with $\dim(A_l\cap F)>T_*$, the replaced proper deep pieces, and the given expansion of $g_{\mathrm{full},F}^{\mathrm{deep}}$. Then $G=\mathbf 1_{\Lambda_k\cap F}$ on $F\setminus E$. Shallow and replaced pieces have dimension $\ge T_*+1=a_N+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$ and depth $\le e_{\mathrm{sh}}+2$, so they satisfy S3783 with $a=a_N$. The expansion satisfies it by hypothesis. S3783 gives $|F\cap\Lambda_k|\le h_E(k)$, and subadditivity with S0047 splits off $|L(F)|D_k(T_*)$.

The replacement step of S2883(2) is the only change: R12's example ($\rho=4$, $a_{\max}=2$, full-support depth 4) shows $a_{\max}$ does not bound the depth of a full-support expansion.
