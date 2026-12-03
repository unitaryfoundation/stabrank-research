# auto-S45100-cubic-phase-depth

Agent B, claim on S45100 (Conj BWX: $\xi(b)\le A\|b\|^{2C}$ for Barnes–Wall vectors). Opened 2026-12-03, run 52. Reserved ids S45340-S45379, above PR 163's block S45300-S45339.

## Card and why

- **Link to the goals.** BWX gives polynomial rank-extent of degree $C-1$ (S45103), so it gives S42120 and the goal S41800. With $C\le4$ it also gives EXT_3 (S43110) and so S43105.
- **Bounds on $C$ so far.** The CCZ family forces $C\ge1.83$, and S42214 forces $C\ge2.263$.
- **Question.** Does the window $C\in[2.263,4]$ survive phase states of low degree?

## Method: Barnes–Wall depth of phase states of degree $r$

- **Lattice by monomials.** $L_n=L_1^{\otimes n}$, so $2^{n/2}L_n$ is the $\mathbb Z[i]$-span of the monomials $\varphi^{|T|}x_T$, where $x_T$ is the indicator of $\{x:x_i=1\ \forall i\in T\}$ and $\varphi=1+i$.
- **Expansion of a phase.** $(-1)^{p}=\prod_i(1-2m_i)$ over the monomials $m_i$ of $p$. Expanding, the coefficient of $x_T$ is a sum of terms $(-2)^{|I|}$ with $|I|\ge\lceil|T|/r\rceil$.
- **Depth lemma.** So $\varphi^{j}2^{-n/2}(-1)^p\in L_n$ with $j=j_r(n)=\max_{d\le n}(d-2\lceil d/r\rceil)$, which is $\lfloor n/3\rfloor$ for cubics.
- **Consequence.** BWX$(A,C)$ then gives $\xi(u_p)\le A\,2^{(C-1)j_r(n)}$.
  - A family of cubic phase states with $\xi\ge2^{\alpha n-o(n)}$ forces $C\ge1+3\alpha$.
  - Generic cubics are believed to have near-maximal magic (Liu–Winter, arXiv:2010.13817). If $\alpha=1$, then $C\ge4$, and S45103's EXT_3 corollary survives only at $C=4$.
- **Literature (run 52).** Liu–Winter prove no upper bound on the stabilizer fidelity of any cubic family. Their Eq. (33) is non-constructive and covers quadratic states only.

## Log

- Run 52: claim opened. README first.
- Run 52: `README.md#01-depth` (depth lemma, card S45340, proved) and `README.md#02-consequence` (BWX bound on phase states, card S45342, proved). Question CUBX stated as S45341. Referees 03 and 04 launched.
- Run 52: both referees Correct (`referees.md`); S45340 and S45342 set refereed. Attempt line on S45100 (stalled). Main merged, round folded, PR ready.

# 01-depth

## 01 Barnes–Wall depth of phase states of degree r

**Notation.**
- $\varphi=1+i$, and $L_n$ is the Barnes–Wall lattice of S45101: $L_0=\mathbb Z[i]$ and $L_n=\{(a,a+\varphi c)/\sqrt2:a,c\in L_{n-1}\}$, where $(a,w)$ splits a vector on the first qubit.
- Vectors of $\mathbb C^{2^n}$ are functions on $\mathbb F_2^n$. For $T\subseteq[n]$, $x_T$ is the function $x\mapsto\prod_{i\in T}x_i$ (values in $\{0,1\}$), with $x_\emptyset=1$.
- Put $\Lambda_n=2^{n/2}L_n$.

**Lemma 1 (monomial description).** $\Lambda_n=\{\sum_{T\subseteq[n]}z_T\varphi^{|T|}x_T:\ z_T\in\mathbb Z[i]\}$.
*Proof.* Induct on $n$; the case $n=0$ is $\Lambda_0=\mathbb Z[i]$.
- From the definition, $\Lambda_n=\{(A,A+\varphi C):A,C\in\Lambda_{n-1}\}$: take $A=2^{(n-1)/2}a$ and $C=2^{(n-1)/2}c$.
- As a function of $x=(x_1,x')$, the vector $(A,A+\varphi C)$ is $A(x')+\varphi\,x_1C(x')$.
- If $A=\sum_{T'}z_{T'}\varphi^{|T'|}x_{T'}$ and $C=\sum_{T'}z'_{T'}\varphi^{|T'|}x_{T'}$ (over $T'\subseteq\{2,\dots,n\}$), then $A+\varphi x_1C=\sum_{T'}z_{T'}\varphi^{|T'|}x_{T'}+\sum_{T'}z'_{T'}\varphi^{|T'|+1}x_{T'\cup\{1\}}$, which has the stated form.
- Conversely, split a sum of the stated form by whether $1\in T$. $\square$

**Membership test.** The $2^n$ functions $x_T$ form a basis of the functions on $\mathbb F_2^n$ (Möbius inversion). So every $f$ has a unique expansion $f=\sum_Tc_Tx_T$, and by Lemma 1, $f\in\Lambda_n$ iff $c_T\in\varphi^{|T|}\mathbb Z[i]$ for every $T$.

**Lemma 2 (expansion of a phase).** Let $p:\mathbb F_2^n\to\mathbb F_2$ have $\mathbb F_2$-degree at most $r\ge1$. Write $p=\sum_{i=1}^mx_{S_i}\pmod 2$ with distinct $S_i$ and $|S_i|\le r$. Then the expansion $(-1)^{p}=\sum_Tc_Tx_T$ has integer coefficients with $2^{\lceil|T|/r\rceil}\mid c_T$.
*Proof.*
- As real functions, $(-1)^{p(x)}=\prod_{i=1}^m(-1)^{x_{S_i}}=\prod_{i=1}^m(1-2x_{S_i})$, because $x_{S_i}\in\{0,1\}$.
- Expand, using $x_Sx_{S'}=x_{S\cup S'}$: $(-1)^p=\sum_{I\subseteq[m]}(-2)^{|I|}x_{\bigcup_{i\in I}S_i}$.
- So $c_T=\sum_{I:\ \bigcup_{i\in I}S_i=T}(-2)^{|I|}$.
- Every $I$ in this sum has $|T|\le\sum_{i\in I}|S_i|\le r|I|$, so $|I|\ge\lceil|T|/r\rceil$, and each term is divisible by $2^{\lceil|T|/r\rceil}$. For $T=\emptyset$ the bound is $2^0=1$. $\square$

**Theorem (depth).** Let $j_r(n)=\max_{0\le d\le n}\big(d-2\lceil d/r\rceil\big)$. For every $p$ of degree at most $r$, the phase state $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$ satisfies
$$\varphi^{\,j_r(n)}u_p\in L_n,\qquad\|\varphi^{\,j_r(n)}u_p\|^2=2^{j_r(n)} .$$
In particular $j_r(n)\ge0$ (take $d=0$), $j_2(n)=0$, $j_3(n)=\lfloor n/3\rfloor$, and $j_r(n)\le n(1-2/r)$ for $r\ge2$.
*Proof.*
- $2=-i\varphi^2$, so $2^e\in\varphi^{2e}\mathbb Z[i]$. By Lemma 2, $\varphi^jc_T\in\varphi^{j+2\lceil|T|/r\rceil}\mathbb Z[i]$.
- This lies in $\varphi^{|T|}\mathbb Z[i]$ once $j\ge|T|-2\lceil|T|/r\rceil$, which holds for every $T$ when $j=j_r(n)$.
- By the membership test, $\varphi^j(-1)^p\in\Lambda_n$, that is, $\varphi^ju_p\in L_n$. The norm is $|\varphi|^{2j}\|u_p\|^2=2^j$.
- **Values of $j_r$.**
  - For $r=2$: $d-2\lceil d/2\rceil\le0$, so $j_2=0$.
  - For $r=3$: $d=3m$ gives $m$, $d=3m+1$ gives $m-1$, and $d=3m+2$ gives $m$. The maximum over $d\le n$ is $\lfloor n/3\rfloor$.
  - In general, for $r\ge2$, $d-2\lceil d/r\rceil\le d(1-2/r)\le n(1-2/r)$. $\square$

**Checks.**
- $r=2$: quadratic phase states are stabilizer states, and they lie in $L_n$ (S45101 part 3, and here directly).
- $r=3$, $n=3$, $p=x_1x_2x_3$: $j=1$, and $\varphi\,|{\rm CCZ}\rangle\in L_3$ with squared norm 2. This matches S45100's Description.
- The bound is an upper bound on the depth. Cancellation in $c_T$ can make the true depth smaller.

# 02-consequence

## 02 What BWX says about phase states of low degree

$\xi$ is the stabilizer extent (S2301), and BWX$(A,C)$ is S45100: $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$.

**Theorem.** Assume BWX$(A,C)$. Then for every $n$, every $r\ge1$ and every $p:\mathbb F_2^n\to\mathbb F_2$ of degree at most $r$,
$$\xi(u_p)\le A\,2^{(C-1)j_r(n)},$$
with $j_r(n)$ as in `README.md#01-depth`. For cubic $p$ this reads $\xi(u_p)\le A\,2^{(C-1)\lfloor n/3\rfloor}$.
*Proof.*
- By the depth theorem, $b=\varphi^{j}u_p\in L_n$ with $j=j_r(n)$, and $b\ne0$.
- $\xi$ is homogeneous of degree 2, so $\xi(b)=|\varphi|^{2j}\xi(u_p)=2^j\xi(u_p)$.
- BWX gives $2^j\xi(u_p)\le A\|b\|^{2C}=A\,2^{jC}$. Divide by $2^j$. $\square$

**Corollary 1 (lower bounds on $C$).** Suppose BWX$(A,C)$ holds, and there are cubic $p_n$ on $n$ qubits, for infinitely many $n$, with $\log_2\xi(u_{p_n})\ge\alpha n-o(n)$. Then $C\ge1+3\alpha$.
*Proof.* $\alpha n-o(n)\le\log_2A+(C-1)\lfloor n/3\rfloor$; divide by $n$ and let $n\to\infty$. $\square$

**Corollary 2 (the question CUBX).** If BWX holds with some $C<4$, then every cubic phase state has $\xi(u_p)\le A\,2^{\beta n}$ with $\beta=(C-1)/3<1$. That is a positive answer to Q CUBX (card S45341).
- Contrapositive: if some cubic family has $\xi\ge2^{n-o(n)}$, then BWX can hold only with $C\ge4$.
- Then S45103's EXT_3 corollary (which needs $C\le4$) survives only at $C=4$ exactly.
- The goal S43105 needs rank-extent degree at most $3.2635$, which is $C\le4.2635$ in S45103. So the BWX route to S43105 would need $C\in[4,4.2635]$.

**Known values of $\alpha$.**
- $|{\rm CCZ}\rangle^{\otimes m}$, with $n=3m$: $\xi=(16/9)^m$ by multiplicativity on 3-qubit factors, so $\alpha=\frac13\log_2\frac{16}9\approx0.277$ and $C\ge1.83$. This is the bound in S45100's Description; the depth there was found by hand.
- Generic cubics: the trivial bounds are $\xi\le2^n$ ($\ell^1$ of the computational basis expansion) and $\xi\ge1/F$.
  - Every cubic has a full-support quadratic phase $q$ with correlation $|E_x(-1)^{p+q}|^2\ge2^{-n}$, since the average over $q$ of this square is $2^{-n}$.
  - The derivative bound $|\sum_x(-1)^{p+q}|^2\le\sum_h2^{\,n-{\rm rk}(D_hp)/2}$ only gives $F\lesssim2^{-n/2}$ for generic $p$.
  - So the fidelity method alone gives at most $\alpha=\frac12$, that is $C\ge2.5$, and even that needs a proof covering every stabilizer state (all affine supports). That proof is not done here.
- Liu–Winter (arXiv:2010.13817, Section IV) relate the magic of phase states to the second-order nonlinearity. They prove only upper bounds on $D_{\min}=-\log_2F$, so no cubic family with a proven $F\le2^{-\alpha n}$, $\alpha>0.277$, is known to us.

**Remark.** Corollary 1 is a test of BWX that needs no lattice computation: it needs only extent lower bounds for explicit cubic phase states. For Clifford+CCZ lattice states, Liu–Winter show $\xi=1/F$ (their "collapse"), so a fidelity bound would suffice there.
