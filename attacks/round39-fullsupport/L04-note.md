# L04 note: direct sum and symmetry for layers

Line L04 of round 39. Every proof is here in full. Id block S4480-S4489.

## 0. Conventions

A *phase* on $\mathbb F_2^n$ is $\phi(x)=i^{x^TAx}$, $x\in\{0,1\}^n$, with $A$ a symmetric integer matrix: $x^TAx=\sum_iA_{ii}x_i+2\sum_{i<j}A_{ij}x_ix_j$. This is the $\phi=i^{a}$ of the brief. A *real phase* is $(-1)^{p(x)}$ with $p\in\mathbb F_2[x]$ of degree at most 2. Real phases are phases: $(-1)^{p}=i^{2p}$ with $p$ lifted to $\{0,1\}$ agrees with a form $x^TAx$, because $2\cdot(u\oplus v)\equiv2u+2v$ mod 4.

Write $\bar A=A$ mod 2. Three facts are used all the time.

(P1) A product of phases is a phase. A product of real phases is a real phase.

(P2) For $x,u\in\{0,1\}^n$, with $\oplus$ the sum in $\mathbb F_2^n$,
$$\phi(x\oplus u)=\phi(x)\,\phi(u)\,(-1)^{x^TAu}.$$
Proof: $x\oplus u=x+u-2w$ for an integer vector $w$, and $(x+u-2w)^TA(x+u-2w)\equiv(x+u)^TA(x+u)$ mod 4 since $A$ is symmetric.

(P3) If $L:\mathbb F_2^m\to\mathbb F_2^n$ is affine and $\phi$ is a (real) phase, then $\phi\circ L$ is a scalar times a (real) phase. Proof: for linear $L$ with matrix $M$, $L(z)\equiv Mz$ mod 2, and the same computation as in (P2) gives $\phi(L(z))=i^{z^TM^TAMz}$. A translation is covered by (P2), since $(-1)^{x^TAu}=i^{x^T\mathrm{diag}(2Au)x}$. For real phases, degree at most 2 is kept under affine substitution.

Scalars are absorbed in the coefficients, so we say "phase" for (P3).

For a subspace $U$ of functions on $\mathbb F_2^n$, $S_{\mathrm{fs}}(U)$ is the least $r$ with $U\subseteq\mathrm{span}(\phi_1,\dots,\phi_r)$, phases $\phi_j$, and $S^{\mathbb R}_{\mathrm{fs}}(U)$ is the same with real phases. So $\mathrm{fs}(f)=S_{\mathrm{fs}}(\mathbb Cf)$ for $f\ne0$, and $\mathrm{fs}^{\mathbb R}(f)=S^{\mathbb R}_{\mathrm{fs}}(\mathbb Cf)$ is the $R_2$ of S4283. Always $S_{\mathrm{fs}}\le S^{\mathbb R}_{\mathrm{fs}}$.

$\mathbf 1^n_w$ is the indicator of $\{x\in\mathbb F_2^n:|x|=w\}$, zero if $w\notin[0,n]$. $\mathrm{Sym}_n=\mathrm{span}\{\mathbf 1^n_w\}$ as in S0300, of dimension $n+1$. $S_{\mathrm{fs}}(n):=S_{\mathrm{fs}}(\mathrm{Sym}_n)$, and $S^{\mathbb R}_{\mathrm{fs}}(n)$ likewise. $D^n_k$ is identified with $\mathbf 1^n_k$, scalars do not matter. $Q(n)=\mathrm{fs}(\delta_0)$ on $\mathbb F_2^n$, with $Q(0)=1$.

A *symmetric phase* has $A_{ii}=\ell$ and $A_{ij}=b$ for all $i\ne j$, so $\phi(x)=i^{\ell|x|}(-1)^{b\binom{|x|}2}$, a function of $|x|$ mod 4. This is the fact of round 15 for full-support states. Up to scalars these are all the phases in $\mathrm{Sym}_n$: a symmetric function $\phi$ has $\phi(e_i)$ and $\phi(e_i+e_j)$ independent of $i,j$, which fixes $A_{ii}$ mod 4 and $A_{ij}$ mod 2.

## 1. Three-bit splitting (S4480)

Let $n\ge3$ and write $x=(a,b,c,z)$, $z\in\mathbb F_2^{n-3}$. Put
$$y=a\oplus b\oplus c,\qquad q=ab\oplus ac\oplus bc,\qquad\pi(x)=(y,z)\in\mathbb F_2^{n-2}.$$
For $g$ on $\mathbb F_2^{n-2}$ put $\Omega_+g=g\circ\pi$ and $\Omega_-g=(-1)^q\,g\circ\pi$.

**Theorem 1 (S4480).**

(1) As integers, $a+b+c=y+2q$. Hence $|x|=|\pi(x)|+2q$.

(2) For every integer $w$,
$$\mathbf 1^n_w=\tfrac12\,\Omega_+\big(\mathbf 1^{n-2}_w+\mathbf 1^{n-2}_{w-2}\big)+\tfrac12\,\Omega_-\big(\mathbf 1^{n-2}_w-\mathbf 1^{n-2}_{w-2}\big).$$

(3) For every $t\in\mathbb C$, writing the product vector $(|0\rangle+t|1\rangle)^{\otimes n}$ as the function $x\mapsto t^{|x|}$,
$$t^{|x|}=\tfrac{1+t^2}2\,\Omega_+\big(t^{|\cdot|}\big)+\tfrac{1-t^2}2\,\Omega_-\big(t^{|\cdot|}\big).$$

(4) $\Omega_\pm$ send phases to phases and real phases to real phases.

(5) $S_{\mathrm{fs}}(n)\le2\,S_{\mathrm{fs}}(n-2)$ and $S^{\mathbb R}_{\mathrm{fs}}(n)\le2\,S^{\mathbb R}_{\mathrm{fs}}(n-2)$ for $n\ge3$. Iterating on $a$ triples, $S_{\mathrm{fs}}(3a+m)\le2^aS_{\mathrm{fs}}(a+m)$ for $a+m\ge1$, and the same for $S^{\mathbb R}_{\mathrm{fs}}$.

*Proof.* (1) Check the four values of $a+b+c$: $0\mapsto(y,q)=(0,0)$, $1\mapsto(1,0)$, $2\mapsto(0,1)$, $3\mapsto(1,1)$. For $q$ note $ab+ac+bc=\binom{a+b+c}2$ as integers, which is $0,0,1,3$.

(2) Evaluate at $x$. If $q=0$ the right side is $\mathbf 1^{n-2}_w(\pi x)$, which is 1 iff $|\pi x|=w$ iff $|x|=w$. If $q=1$ the right side is $\tfrac12(P+R)-\tfrac12(P-R)=R$ with $R=\mathbf 1^{n-2}_{w-2}(\pi x)$, which is 1 iff $|\pi x|=w-2$ iff $|x|=w$.

(3) Multiply (2) by $t^w$ and sum over $w$: $\sum_wt^w\mathbf 1^{n-2}_{w-2}=t^2\,t^{|\cdot|}$. For $t=0$ read $0^0=1$. Directly: $t^{|x|}=t^{|\pi x|}$ if $q=0$ and $t^2\,t^{|\pi x|}$ if $q=1$.

(4) $\pi$ is linear, so (P3) applies, and $(-1)^q$ is a real phase, so (P1) applies.

(5) If $\psi_1,\dots,\psi_r$ span a space containing $\mathrm{Sym}_{n-2}$, then by (2) the $2r$ phases $\Omega_\pm\psi_i$ span a space containing every $\mathbf 1^n_w$. Iterate $a$ times on $a$ disjoint triples of the original variables. $\square$

*Tests.* $n=3$, $w=1$: $\mathbf 1^3_1=\tfrac12\Omega_+\mathbf 1^1_1+\tfrac12\Omega_-\mathbf 1^1_1=\mathbf 1[q=0]\mathbf 1[y=1]$, correct since $q=0,y=1$ is weight 1. $n=5$, $w=2$, triple on the first three coordinates: at $x=11000$, $(y,q)=(0,1)$, $\pi x=000$, right side $\tfrac12(0+1)-\tfrac12(0-1)=1$. At $x=11110$, $(y,q)=(1,1)$, $\pi x=110$, right side $\tfrac12(1+0)-\tfrac12(1-0)=0$. At $x=00000$: $\tfrac12(0+1)+\tfrac12(0-1)=0$. At $x=10010$: $(y,q)=(1,0)$, $\pi x=110$, right side $1$. All correct. In (3) at $t=1$: $1=1$. At $t=-1$ the coefficient of $\Omega_-$ vanishes and (3) reads $(-1)^{|x|}=(-1)^{y+|z|}$, correct.

*Remarks.* This is a carry-save full adder: three bits of weight 1 become a sum bit of weight 1, still linear, and a carry bit of weight 2, quadratic. The carry cannot enter a second adder, since a carry of carries has degree 4. So carries are removed by the two values of $(-1)^q$, a factor 2 for each two variables removed. It is the full-support counterpart of the five-qubit splitting S0330, where general stabilizer states pay a factor 3 for each four qubits removed.

## 2. All symmetric functions, all layers (S4481)

Let $\mathrm{Sym}^{\mathrm{odd}}_n=\mathrm{span}\{\mathbf 1^n_w:w\text{ odd}\}$ and $\mathrm{Sym}^{\mathrm{ev}}_n=\mathrm{span}\{\mathbf 1^n_w:w\text{ even}\}$.

**Theorem 2 (S4481).** For every $n\ge1$,

(1) $S_{\mathrm{fs}}(n)\le S^{\mathbb R}_{\mathrm{fs}}(n)\le2^{(n+1)/2}$ for $n$ odd, and $\le3\cdot2^{n/2-1}$ for $n$ even.

(2) $S^{\mathbb R}_{\mathrm{fs}}(\mathrm{Sym}^{\mathrm{odd}}_n)\le2^{\lceil n/2\rceil}$.

(3) Consequently, for all $0\le k\le n$,
$$\mathrm{fs}(D^n_k)\le\mathrm{fs}^{\mathbb R}(D^n_k)\le2^{\lceil n/2\rceil}\quad\text{unless $n$ and $k$ are both even, with }2\le k\le n-2,$$
and in that case $\mathrm{fs}(D^n_k)\le\mathrm{fs}^{\mathbb R}(D^n_k)\le3\cdot2^{n/2-1}$. Every symmetric $f$, among them MOD$_3$ and majority, has $\mathrm{fs}^{\mathbb R}(f)\le S^{\mathbb R}_{\mathrm{fs}}(n)$.

(4) $S_{\mathrm{fs}}(n)=S^{\mathbb R}_{\mathrm{fs}}(n)=n+1$ for $n\le3$, $S_{\mathrm{fs}}(4)=S^{\mathbb R}_{\mathrm{fs}}(4)=6$, and $S_{\mathrm{fs}}(n)\ge n+2$ for $n\ge4$.

*Proof.* Base cases, all with real phases. $n=1$: $1$ and $(-1)^{x_1}$ span $\mathbb C^2$, so $S^{\mathbb R}_{\mathrm{fs}}(1)=2$. $n=2$: $1$, $(-1)^{x_1+x_2}$, $(-1)^{x_1x_2}$ take values $(1,1,1,1)$, $(1,-1,-1,1)$, $(1,1,1,-1)$ on $00,01,10,11$; they are independent and symmetric, so $S^{\mathbb R}_{\mathrm{fs}}(2)=3$. $n=3$: Theorem 1(5) gives $S^{\mathbb R}_{\mathrm{fs}}(3)\le2\cdot2=4$, and $\dim\mathrm{Sym}_3=4$.

(1) Induct by $S^{\mathbb R}_{\mathrm{fs}}(n)\le2S^{\mathbb R}_{\mathrm{fs}}(n-2)$. From $n=1$ this gives $2^{(n-1)/2}\cdot2$, from $n=2$ it gives $2^{(n-2)/2}\cdot3$.

(2) In Theorem 1(2) the right side only involves $w$ and $w-2$, so for $w$ odd, $\mathbf 1^n_w$ lies in $\Omega_\pm$ of $\mathrm{Sym}^{\mathrm{odd}}_{n-2}$. So $S^{\mathbb R}_{\mathrm{fs}}(\mathrm{Sym}^{\mathrm{odd}}_n)\le2S^{\mathbb R}_{\mathrm{fs}}(\mathrm{Sym}^{\mathrm{odd}}_{n-2})$ for $n\ge3$. Base: $\mathrm{Sym}^{\mathrm{odd}}_1=\mathbb C\mathbf 1^1_1$ and $\mathbf 1^1_1=\tfrac12(1-(-1)^{x_1})$; $\mathrm{Sym}^{\mathrm{odd}}_2=\mathbb C\mathbf 1^2_1$ and $\mathbf 1^2_1=\tfrac12(1-(-1)^{x_1+x_2})$. Both give 2, so the induction gives $2^{\lceil n/2\rceil}$.

(3) For $k$ odd use (2). For $n$ odd use (1). For $k\in\{0,n\}$, $\mathbf 1^n_k$ is a point indicator, and $\mathrm{fs}^{\mathbb R}$ of a point indicator is at most $2^{\lceil n/2\rceil}$ by tensoring $\delta_{00}=\tfrac12(1-(-1)^{(1+x_1)(1+x_2)})$ (S2385). The rest is (1). For symmetric $f$ use $f\in\mathrm{Sym}_n$.

(4) $S_{\mathrm{fs}}(n)\ge\dim\mathrm{Sym}_n=n+1$ with the bases above for $n\le3$. Let $n\ge4$. If $\mathrm{Sym}_n$ were spanned by $n+1$ phases, those phases would lie in $\mathrm{Sym}_n$ and be symmetric phases. All symmetric phases take equal values on $|x|=0$ and $|x|=4$, so they cannot span $\mathbf 1^n_0$. So $S_{\mathrm{fs}}(n)\ge n+2$. At $n=4$ this meets (1). $\square$

*Tests.* $n=1,2$: (3) gives $2$, and $\mathrm{fs}(D^2_1)=2$ since $\mathbf 1^2_1$ is not a multiple of a phase. $n=4$, $k=1$: 4. $n=4$, $k=2$: the theorem gives 6, and by hand it is at most 4: in Theorem 1(2) with $w=2$ the two arguments are $(1,0,0,1)=\tfrac12(1+(-1)^{x_1+x_2})$ and $(-1,0,0,1)=-\tfrac12\big((-1)^{x_1}+(-1)^{x_2}\big)$ on $00,01,10,11$, each with two phases. So the factor $3/2$ in (3) is not always needed.

*Comparison.* Fact 1 of the brief gives $\binom nkQ(n)$. Theorem 2 has no dependence on $k$. It is an unconditional statement against the known upper bound $Q(n)\le2^{\lceil n/2\rceil}$, not against $Q(n)$ itself, unless these are close. For $k\sim n/2$ it improves $\binom nk2^{\lceil n/2\rceil}$ by almost $2^n$.

*The exponent.* $S_{\mathrm{fs}}(a+b)\le S_{\mathrm{fs}}(a)S_{\mathrm{fs}}(b)$, since $\mathrm{Sym}_{a+b}\subseteq\mathrm{Sym}_a\otimes\mathrm{Sym}_b$ and tensor products of phases are phases. Likewise for $Q$. So $c_{\mathrm{fs}}=\lim\frac1n\log_2S_{\mathrm{fs}}(n)$ and $c_Q=\lim\frac1n\log_2Q(n)$ exist (Fekete), and Theorem 2 says $c_Q\le c_{\mathrm{fs}}\le\frac12$.

*Generic rank.* As in S0335: there are finitely many subspaces spanned by phases, and the curve $t\mapsto t^{|\cdot|}$ spans $\mathrm{Sym}_n$ (Vandermonde). Each such subspace contains either finitely many points of the curve or all of it. Hence $\mathrm{fs}(t^{|\cdot|})=S_{\mathrm{fs}}(n)$ for all but finitely many $t$. So $S_{\mathrm{fs}}(n)$ is the full-support rank of a generic product state, and Theorem 2(1) bounds it.

*Conditional tightness (not carded).* The multilinear coefficient of $x^T$ in $\mathbf 1^n_w$ is $(-1)^{|T|-w}\binom{|T|}w$ by Moebius inversion. So by Lucas $\deg_{\mathbb F_2}\mathbf 1^n_w=\max\{j\le n:\ w\preceq j\text{ bitwise}\}$. At $n=2^h-1$ this is $n$ for every $w$. If $\mathrm{fs}(f)\ge2^{\deg(f)/2}$, which is Fact 6 of the brief under S2107, then $2^{n/2}\le\mathrm{fs}(D^n_k)\le2^{(n+1)/2}$ for every $k$ at these $n$. So Theorem 2 would be tight up to $\sqrt2$, and the pinning bound $Q(n-k)$ would be off by about $2^{k/2}$. Tests: $n=3$, $w=1$: $\binom31$ odd, degree 3. $n=2$, $w=1$: $\binom21$ even, degree 1, the parity.

## 3. Trade-off with point translates (S4482)

**Proposition 3 (S4482).** Let $n\ge1$, $k\ge0$ and $a\ge0$ with $n':=n-2a\ge1$. Then
$$\mathrm{fs}(D^n_k)\le2^a\,Q(n')\sum_{j=0}^{a}\binom{n'}{k-2j},$$
with $\binom{n'}{w}=0$ for $w\notin[0,n']$.

*Proof.* Iterating Theorem 1(2) $a$ times gives $\mathbf 1^n_k=\sum_{\sigma\in\{\pm\}^a}\Omega_\sigma g_\sigma$, where $\Omega_\sigma$ is a composition of $a$ operators of the form $\Omega_\pm$ (each for a triple of the current variables), and each $g_\sigma$ lies in $U:=\mathrm{span}\{\mathbf 1^{n'}_{k-2j}:0\le j\le a\}$. By induction on $a$: one step sends $\mathbf 1_w$ to the two combinations of $\mathbf 1_w,\mathbf 1_{w-2}$. Let $P$ be the set of points of weight in $\{k-2j\}$ in $\mathbb F_2^{n'}$. Fix a decomposition of $\delta_0$ on $\mathbb F_2^{n'}$ with $Q(n')$ phases. Its translates by $u\in P$ are, by (P3), decompositions of $\delta_u$ with $Q(n')$ phases each, so $S_{\mathrm{fs}}(U)\le|P|Q(n')$. Theorem 1(4) gives the factor $2^a$. $\square$

*Test.* $a=0$ is Fact 1 of the brief. $n=3$, $k=1$, $a=1$: $2\cdot Q(1)\cdot\binom11=4$, correct.

*Reading.* If $Q(m)=2^{\alpha m}$ with $\alpha<\frac12$ the factor $2^{a(1-2\alpha)}$ is exponential in $a$, and $a=0$ is best unless $n$ is small. So the splitting is only useful when $Q(n)\ge2^{n/2}/\mathrm{poly}(n)$. For polynomial $Q$ it says nothing.

## 4. The bound through the stabilizer rank (S4483), and the barrier (S4484)

A stabilizer state is $s=\tau\mathbf 1_A$ with $A$ a flat and $\tau=\theta\circ\gamma$ on $A$, for an affine bijection $\gamma:A\to\mathbb F_2^{\dim A}$ and a phase $\theta$ (S0001).

**Proposition 4 (S4483).** Let $f=\sum_{i\le r}c_is_i$ on $\mathbb F_2^n$ with $s_i=\tau_i\mathbf 1_{A_i}$ stabilizer states. Then
$$\mathrm{fs}(f)\le\sum_{i\le r}Q(\mathrm{codim}\,A_i).$$
In particular $\mathrm{fs}(f)\le\chi(f)\,Q(n)$. More generally $S_{\mathrm{fs}}(U)\le S(U)\,Q(n)$ for every subspace $U$, with $S$ the spanning number of S0300. So $S_{\mathrm{fs}}(n)\le S(n)Q(n)$, and $c_{\mathrm{fs}}\le\min(\frac12,\ c_Q+c_{\mathrm{sym}})\le\min(\frac12,\ c_Q+\frac14\log_23)$.

*Proof.* Let $c=\mathrm{codim}\,A$. Choose an affine surjection $L:\mathbb F_2^n\to\mathbb F_2^c$ with $L^{-1}(0)=A$, and an affine retraction $\rho:\mathbb F_2^n\to A$. Then $\tilde\tau=\theta\circ\gamma\circ\rho$ is a phase on $\mathbb F_2^n$ by (P3), equal to $\tau$ on $A$. If $\delta_0=\sum_{j\le Q(c)}b_j\phi_j$ on $\mathbb F_2^c$ then $\tau\mathbf 1_A=\sum_jb_j\tilde\tau\cdot(\phi_j\circ L)$, a combination of $Q(c)$ phases by (P1), (P3). For $c=0$ this is one phase, $Q(0)=1$. Sum over $i$. $Q$ is nondecreasing, since restricting to a coordinate hyperplane through 0 sends $\delta_0$ to $\delta_0$. This gives $\chi(f)Q(n)$. For $U$ use a spanning set of $S(U)$ stabilizer states. For the exponents take logs. S0330 with $a=1$, $q=m-1$ gives $S(m+4)\le3S(m)$ for $m\ge1$, so $S(4t+1)\le3^tS(1)$, and $c_{\mathrm{sym}}\le\frac14\log_23$ since the limit in S0300 exists. $\square$

*Tests.* $f=\delta_0$: $\chi=1$, $A$ a point, equality. $f$ a phase: $A=\mathbb F_2^n$, bound 1. $f=\mathbf 1^2_1$: one line, codim 1, bound $Q(1)=2$, correct. $f=\mathbf 1^n_1$: pairing coordinates gives $\lfloor n/2\rfloor$ lines $\{e_a,e_b\}$ of codim $n-1$ and, for $n$ odd, one point. So $\mathrm{fs}(W_n)\le\lfloor n/2\rfloor Q(n-1)+(n\bmod2)Q(n)$. With S0064, $\mathrm{fs}(D^n_3)\le(\frac1{14}+o(1))\binom n3Q(n)$.

**Corollary 5 (S4484).** Let $n\ge1$, $0\le k\le n$, $g>0$.

(1) If $\mathrm{fs}(D^n_k)\ge g\,Q(n)$, then $\chi(D^n_k)\ge g$ and $Q(n)\le\frac32\cdot2^{\lceil n/2\rceil}/g$.

(2) If $\mathrm{fs}(D^n_k)\ge g\,Q(n-k)$, then $Q(n-k)\le\frac32\cdot2^{\lceil n/2\rceil}/g$.

(3) If $k$ is odd and $\mathrm{fs}(D^{2m}_k)\ge Q(2m-k)+g$, then $Q(2m-k)\le2^m-g$.

*Proof.* Proposition 4 and Theorem 2(3). $\square$

So a multiplicative direct-sum theorem over $Q(n)$ with gain $g$ is at least as strong as $\chi(D^n_k)\ge g$, the goal of the project once $g\ge n^{2+\epsilon}$, and it builds a decomposition of $\delta_0$ beating $2^{\lceil n/2\rceil}$ as soon as $g>\frac32$. If $Q(m)\ge c\,2^{m/2}$, the conclusion of Fact 6 under S2107, then for fixed $k$ every gain in (2) is at most $O(2^{k/2}/c)$, a constant. In that world the peaks buy a constant, and at $k=1$, $n$ even, (3) says they buy nothing if $Q(2m-1)=2^m$.

What the corollary does *not* exclude: a polynomial gain over $Q(n)$ below $\chi(D^n_k)$, in a world where $Q$ is polynomial or far below $2^{n/2}$. For fixed $k$ the only available upper bound there is $\chi(D^n_k)Q(n)$, with $\chi(D^n_k)$ conjecturally of order $n^k$ for small $k$ (S0351). I found no way to replace $\chi(D^n_k)$ by a smaller factor; see Section 10.

*Black-box form.* Take any construction that uses a decomposition of $\delta_0$ only as a black box, through affine substitution, phases, products and sums. Each summand is $\psi\prod_\beta\delta_0\circ L_\beta$, a phase times a flat indicator, of cost $\prod_\beta Q(m_\beta)\ge Q(\mathrm{codim})$. So it is a stabilizer decomposition priced as in Proposition 4. Black-box reductions from $D^n_k$ to $\delta_0$ are exactly stabilizer decompositions, and by S0030 at $k=1$ any of them has at least $\lceil n/2\rceil$ summands.

## 5. Small values of Q and failure of additive recursion (S4485)

**Proposition 6 (S4485).** $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$, and $\mathrm{fs}(D^4_1)=4$.

*Proof.* $Q(1)\ge2$ since $\delta_0$ has a zero and a phase has none. $Q(2)\le2$ and $Q(4)\le4$ by tensoring $\delta_{00}$. $Q$ is nondecreasing. So it remains to show $Q(3)\ge4$.

Suppose $\delta_0$ on $\mathbb F_2^3$ is a combination of at most 3 phases, normalised to value 1 at 0. Multiplying by the inverse of one phase changes nothing, as $\delta_0$ lives at 0. So $\delta_0=\alpha+\beta\rho_2+\gamma\rho_3$ with $\rho_j$ phases, $\rho_j(0)=1$, $\alpha+\beta+\gamma=1$, possibly with $\gamma=0$.

We use one fact (F). If $P=\{0,p,p',p+p'\}$ is a plane through 0 and $\rho$ is a phase with $\rho(0)=1$ and $\rho=\kappa$ on $P\setminus0$, then $\kappa=\pm1$ by (P2), as $\kappa=\kappa^2\cdot(\pm1)$. If $\kappa=-1$ and $e\notin P$, then on the coset $e+P$ the phase $\rho$ takes two values $\pm w$, each attained. Indeed $\rho(e+p)/\rho(e)=\rho(p)(-1)^{p^TAe}$ on $P$, and $\rho|_P$ is $(-1)^{\mathrm{OR}}$ in coordinates of $P$, so this is $(-1)$ to a quadratic polynomial with nonzero top coefficient on $\mathbb F_2^2$, which has odd weight.

Two terms ($\gamma=0$, $\beta\ne0$; one term is impossible as $\delta_0$ has zeros). Then $\rho_2$ is constant $\kappa$ on all nonzero points. If $\kappa=1$ then $\delta_0$ is constant, false. So by (F) $\kappa=-1$, and on a coset $\rho_2$ is not constant. Contradiction.

Three nonzero terms. For $x\ne0$: $\beta\rho_2(x)+\gamma\rho_3(x)=-\alpha$. Then $\beta\rho_2(x)$ lies on two circles with different centres, $|w|=|\beta|$ and $|w+\alpha|=|\gamma|$. So $(\rho_2,\rho_3)(x)$ takes at most two values on nonzero $x$, call them colours. $(1,1)$ is not a colour, as $\alpha+\beta+\gamma=1\ne0$. The seven nonzero points with the planes through 0 form the Fano plane, which has no 2-colouring without a monochromatic line. So there is a plane $P\ni0$ with $P\setminus0$ of one colour $(u,v)$. By (F), $u,v=\pm1$, and $(u,v)\ne(1,1)$.

If $(u,v)=(1,-1)$ or $(-1,1)$, change the reference term. Say $(u,v)=(1,-1)$. Multiply the identity by $\rho_3^{-1}$: $\delta_0=\gamma+\alpha\rho_3^{-1}+\beta\rho_2\rho_3^{-1}$, and both new phases are $-1$ on $P\setminus0$. The new coefficients are again nonzero with sum 1. So we may assume $(u,v)=(-1,-1)$. Take $e\notin P$. By (F) each of $\rho_2$, $\rho_3$ takes two values $\pm w_2$, $\pm w_3$ on $e+P$. All these points are nonzero, so only two colours occur on them, and both occur, namely $(-1,-1)$ and a second one $(u',v')$. Then $\{-1,u'\}=\{w_2,-w_2\}$ gives $u'=1$, and likewise $v'=1$. So $(1,1)$ is a colour, contradiction.

Finally $\mathrm{fs}(D^4_1)\ge Q(3)$ by pinning $x_4=1$, and $\mathrm{fs}(D^4_1)\le4$ by Theorem 2(3). $\square$

*Consequences for additive recursion.* A recursion $\mathrm{fs}(D^n_k)\ge\mathrm{fs}(D^{n-1}_k)+g(n)$ with $g(n)\ge1$ fails at $(n,k)=(4,0)$. A recursion $\mathrm{fs}(D^n_k)\ge\mathrm{fs}(D^{n-1}_{k-1})+g(n)$ with $g(n)\ge1$ fails at $(2,1)$, with $Q(1)=\mathrm{fs}(D^2_1)=2$, and at $(4,1)$. By Corollary 5(3), at $(2m,1)$ it would give $Q(2m-1)\le2^m-g(2m)$, a new decomposition of $\delta_0$ on an odd number of variables. So no such recursion can be proved without constructing one, or restricting $n$ to be odd.

## 6. Odlyzko and generic peak sets (S4486)

Odlyzko: a $d$-dimensional subspace of $\mathbb C^M$ has at most $2^d$ vectors in $\{0,1\}^M$, because some $d$ coordinates determine a vector of the subspace.

**Proposition 7 (S4486).** Let $L_n=1+2n+\binom n2$.

(1) At most $2^{sL_n}$ Boolean functions $f$ on $\mathbb F_2^n$ have $\mathrm{fs}(f)\le s$, for $s\ge1$.

(2) For $0\le k\le n$, all but a fraction $2^{-\binom nk/2}$ of the subsets $S$ of the layer $\Lambda_k$ have $\mathrm{fs}(\mathbf 1_S)>\binom nk/(2L_n)$.

(3) For $n$ even: $\mathrm{fs}(\mathbf 1_{\Lambda_{n/2}})\le\frac32\cdot2^{n/2}$, while almost every subset of $\Lambda_{n/2}$ has $\mathrm{fs}>2^n/(2(n+1)L_n)$.

*Proof.* (1) Up to scalars a phase has $\phi(0)=1$, and is given by $A_{ii}$ mod 4 and $A_{ij}$ mod 2, so there are at most $N=4^n2^{\binom n2}$ of them. A function with $\mathrm{fs}\le s$ lies in the span of a nonempty set of at most $s$ phases (or is 0). There are at most $N^s$ such sets, each the set of entries of a sequence of length $s$, and each span holds at most $2^s$ Boolean vectors. So the count is at most $(2N)^s=2^{sL_n}$.

(2) Let $s=\lfloor\binom nk/(2L_n)\rfloor$. If $s=0$ then $\binom nk<2L_n$, and only the empty set has $\mathrm{fs}\le0$, a fraction $2^{-\binom nk}$. If $s\ge1$, the fraction with $\mathrm{fs}\le s$ is at most $2^{sL_n-\binom nk}\le2^{-\binom nk/2}$. The others have $\mathrm{fs}\ge s+1>\binom nk/(2L_n)$.

(3) Theorem 2(3) and (2), with $\binom n{n/2}\ge2^n/(n+1)$. $\square$

*Reading.* For $k=5$, (2) gives $\mathrm{fs}>(1-o(1))\,n^3/120$ for a random subset of the layer, a real direct sum for unstructured peak sets. (3) shows that it is not a function of the peak count: a random half of the middle layer costs about $2^n$ up to polynomial factors, the whole layer about $2^{n/2}$. Any direct-sum proof for the full layer must therefore use something that random subsets have and the full layer has not, and it is hard to see what that is, since symmetry helps the decomposition.

*Odlyzko on the full layer gives nothing.* $\mathrm{Sym}_n$ holds exactly $2^{n+1}$ Boolean vectors, so a space containing it has dimension at least $n+1$, which is known. Restrictions do no better: for $T\subseteq[n]$ the restrictions of $\mathbf 1^n_k$ to the subcubes $x_T=b$ are at most $\min(|T|,k)+2$ distinct functions. Multiplying by Boolean functions does no better either: if $G$ is an $r$-dimensional function space, the products $\mathbf 1^n_k\,g$ with $g\in G$ Boolean number at most $2^r$ by Odlyzko itself, and they lie in a space of dimension at most $rs$, so the bound is $rs\ge\log_22^r$, that is $s\ge1$. To profit one needs many Boolean vectors in one fixed space of dimension about $s$, and the symmetric structure supplies at most $2^{n+1}$ of them.

## 7. Translates and rank (S4487)

**Proposition 8 (S4487).** Let $f=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$ with $\phi_j=i^{x^TA_jx}$, $\bar A_j=A_j$ mod 2. Then
$$\sum_{j\le s}2^{\mathrm{rk}_{\mathbb F_2}\bar A_j}\ge|\mathrm{supp}\,\hat f|,$$
with $\hat f$ the Walsh transform of $f$. In particular every decomposition of $\delta_0$ into $s$ phases has a term with $\mathrm{rk}\,\bar A_j\ge n-\log_2s$.

*Proof.* The span of the translates $f(\cdot\oplus u)$ is the span of the characters in $\mathrm{supp}\,\hat f$, of dimension $|\mathrm{supp}\,\hat f|$. By (P2), $f(x\oplus u)=\sum_jc_j\phi_j(u)\,\phi_j(x)(-1)^{x^T\bar A_ju}$, which lies in the span of the phases $\phi_j\cdot(-1)^{x\cdot v}$, $j\le s$, $v\in\mathrm{im}\,\bar A_j$. There are at most $\sum_j2^{\mathrm{rk}\,\bar A_j}$ of them. For $\delta_0$, $\hat\delta_0$ has full support, and $s\max_j2^{\mathrm{rk}\,\bar A_j}\ge2^n$. $\square$

*Tests.* $\delta_0$ on one bit: $\tfrac12(1+(-1)^x)$, $\bar A=0$ for both terms, $1+1=2$, equality. $\mathbf 1^2_1=\tfrac12(1-(-1)^{x_1+x_2})$: left 2, $\hat f=2-2|y|$ has support 2, equality. $\delta_{00}=\tfrac12(1-(-1)^{(1+x_1)(1+x_2)})$: ranks 0 and 2, $1+4=5\ge4$.

*Why this matters here.* Write $\mathbf 1^n_1=\sum_jc_j\phi_j\sum_i\phi_j(e_i)(-1)^{x^T\bar A_je_i}$ from the translates of a decomposition of $\delta_0$. The inner sum is compressed only if the columns of $\bar A_j$ repeat or vanish. By Proposition 8 a decomposition with $s$ polynomial has a term with at least $n-\log_2s$ independent columns, so that term has almost no compression. So the loss $\binom nk$ in Fact 1 cannot be removed by low rank of all terms. It can only be removed through collisions between translates of different terms, or by not using translates at all, as in Theorem 1.

## 8. Near-symmetric terms and the mod 4 wall (S4488)

Call $P\subseteq[n]$ a *twin set* of a phase $\phi$ if $\phi\circ(a\,b)=\phi$ for all $a,b\in P$.

**Proposition 9 (S4488).** Let $f=\sum_jc_j\phi_j$ on $\mathbb F_2^n$, with each $\phi_j$ having a twin set $P_j$ with $|[n]\setminus P_j|\le a$. Then for each residue $r$ mod 4, $f$ agrees on $\{x:|x|\equiv r\bmod4\}$ with a complex polynomial of degree at most $a$. Consequently, if $f=\mathbf 1^n_k$, with $r_0\in\{0,1,2,3\}$, $r_0\equiv k$ mod 4, then
$$a\ge\lfloor(n-r_0)/4\rfloor.$$
For $k=0$ this is tight: $\delta_0$ has a decomposition with all $|[n]\setminus P_j|\le\lfloor n/4\rfloor$.

*Proof.* Let $P$ be a twin set of $\phi=i^{x^TAx}$ with $|P|\ge2$, $C=[n]\setminus P$. Invariance under $(a\,b)$ for $a,b\in P$, evaluated at $e_a$, $e_a+e_k$, and $e_a+e_{a'}$, gives $A_{aa}\equiv\ell$ mod 4 on $P$, $A_{ak}\equiv\beta_k$ mod 2 for $a\in P$, $k\in C$, and $A_{aa'}\equiv\beta$ mod 2 on $P$ when $|P|\ge3$. So, with $w=|x_P|$,
$$\phi(x)=\phi_C(x_C)\;i^{\ell w}\,(-1)^{\beta\binom w2}\prod_{k\in C}(-1)^{\beta_kx_kw},$$
a function of $x_C$ and $w$ mod 4. For $|P|\le1$ this is trivial, and for $|P|=2$ there is one entry $\beta$. Since $w=|x|-|x_C|$, on $\{|x|\equiv r\}$ the phase $\phi$ is a function of $x_C$ alone, so a polynomial of degree at most $|C|\le a$. Sum over $j$.

Let $f=\mathbf 1^n_k$, $r=r_0$, and $p$ the polynomial of degree at most $a$. Let $\bar p(w)=\mathbb E_{|x|=w}\,p(x)$. By Minsky-Papert, $\bar p$ is a polynomial in $w$ of degree at most $a$: for a monomial, $\mathbb E_{|x|=w}x^T=\prod_{t<|T|}(w-t)/(n-t)$. Now $\bar p(k)=1$ and $\bar p(w)=0$ for $w\equiv r_0$ mod 4, $w\in[0,n]$, $w\ne k$. There are $\lfloor(n-r_0)/4\rfloor$ such $w$ if $k\le n$. So $a$ is at least that.

Tightness: let $m=\lfloor n/4\rfloor$ and $p(x)=\prod_{t=1}^m(1-|x|/(4t))$, a polynomial of degree $m$ in $x$. Then $\delta_0=\mathbf 1[|x|\equiv0\bmod4]\cdot p$ as functions on $\mathbb F_2^n$. Reduce $p$ to multilinear form, with monomials of degree at most $m$, and expand each monomial $x^T$ in characters $(-1)^{v\cdot x}$, $\mathrm{supp}\,v\subseteq T$. With $\mathbf 1[|x|\equiv0\bmod4]=\frac14\sum_{t}i^{t|x|}$ the result is a combination of phases $i^{t|x|}(-1)^{v\cdot x}$ with $|\mathrm{supp}\,v|\le m$, each with twin set $[n]\setminus\mathrm{supp}\,v$. $\square$

*Tests.* $n=4$, $k=0$: bound $a\ge1$, and $\delta_0=\mathbf 1[|x|\equiv0\bmod4](1-x_1)$ has $a=1$. $n=3$, $k=1$: $r_0=1$, bound $a\ge0$, and the four symmetric phases give $\mathbf 1^3_1=\mathbf 1[|x|\equiv1\bmod4]$ with $a=0$. $n=5$, $k=1$: $a\ge1$, as weight 5 must be separated from weight 1.

*Reading.* The mod 4 wall of round 15: terms that are nearly symmetric cannot see a layer. Every decomposition of a layer has a term whose largest twin set has at most about $3n/4$ elements. The orbit count under $S_n$ for orbit-closed decompositions is line L05. Here it only explains why the decompositions of Theorem 1 are not $S_n$-invariant: they break the symmetry into triples.

## 9. Swap, singlet and symmetrisation: what they do not give

*Swap twist.* Let $\tau=(a\,b)$. If $x_a\ne x_b$ then $\tau x=x\oplus e_a\oplus e_b$, so by (P2) $\phi(\tau x)=\phi(x)\phi(e_a\oplus e_b)(-1)^{x^TA(e_a+e_b)}$. On $\mathbb F_2^{n-2}$ (the other coordinates $x''$) let $\psi=\phi|_{x_a=0,x_b=1}$ and $\psi'=\phi|_{x_a=1,x_b=0}$. Then $\psi'=\mu\psi$, with $\mu$ a constant in $\mu_4$ times a character of $x''$. Three types occur. (I) $\mu\equiv1$, that is $\phi\circ\tau=\phi$ on $x_a\ne x_b$; on $x_a=x_b$ a swap does nothing, so $\phi\circ\tau=\phi$. (II) $\mu$ real and $\mu\not\equiv1$: $\psi-\psi'=2\psi\mathbf 1_{\mu=-1}$, a stabilizer state supported on a hyperplane or on everything. (III) $\mu$ not real, $\mu=\epsilon i(-1)^{L}$ with $\epsilon=\pm1$ and $L$ a parity with values in $\{0,1\}$: then $1-\mu=(1-\epsilon i)(\epsilon i)^{L}$, and $(\epsilon i)^L$ is a phase by (P3). So $\psi-\psi'$ is a scalar times a phase.

*Singlet relation.* If $f=\sum_jc_j\phi_j$ is symmetric then $\sum_jc_j(\psi_j-\psi_j')=0$ on $\mathbb F_2^{n-2}$. This is exactly the statement that the two pinned identities $f|_{x_a=0,x_b=1}=\sum_jc_j\psi_j$ and $f|_{x_a=1,x_b=0}=\sum_jc_j\psi_j'$ have the same left side. So it adds nothing to the pinned identities used for $Q(n-k)\le\mathrm{fs}(D^n_k)$ beyond saying that the same $c_j$ are used. The relation is a linear dependency among at most $s$ stabilizer states. It holds, with no constraint on $s$, in all decompositions of Theorem 2.

One small consequence. If all terms are type I for all pairs in a set $P$, then $f$ depends on $x_P$ only through $|x_P|$ mod 4 (Proposition 9). For $f=\mathbf 1^n_k$ with $k\le n-4$ this forces $|P|\le3$: otherwise choose $r$ with $0\le r\le|P|-4$, $0\le k-r\le n-|P|$ (possible as $k\le n-4$) and move $x_P$ from weight $r$ to weight $r+4$. So a common twin set of all terms has at most 3 elements. A single phase with no twins already achieves this, so this gives no bound on $s$.

*Symmetrisation cap.* Let $\bar\phi=\frac1{n!}\sum_\pi\phi\circ\pi$. For symmetric $f$ a decomposition gives $f=\sum_jc_j\bar\phi_j$, an identity between functions of $|x|$. Any argument using only this identity is capped at $n+1$: the map $g\mapsto\bar g$ is the projection onto $\mathrm{Sym}_n$, the phases span all functions, so the $\bar\phi$ span $\mathrm{Sym}_n$, and every symmetric $f$ is a combination of at most $n+1$ of them. The information beyond $n+1$ must come from the unsymmetrised phases.

*Conclusion for this section.* Swap relations, singlet relations and symmetrisation contain no lower-bound information beyond the pinned identities and dimension counting. What a direct-sum proof would have to use is simultaneity: one list of $s$ phases and one list of coefficients must restrict to decompositions of $\delta$ on all $\binom nk$ subcubes $\{x_S=1\}$. Theorem 2 shows that simultaneity costs nothing once $s\ge\frac32\cdot2^{\lceil n/2\rceil}$.

## 10. The carry indicator (S4489)

The only loss in comparing symmetric functions with $Q$ through Theorem 1 is the price of the carries. Split $x\in\mathbb F_2^{3m}$ in $m$ consecutive triples, with carries $q=(q_1,\dots,q_m)$, and let $\pi:\mathbb F_2^{3m}\to\mathbb F_2^m$ be the map to the parities of the triples. Let $\mathcal R_m=\{x:q(x)=0\}$, the set where each triple has weight at most 1. Let $R(m)=\mathrm{fs}(\mathbf 1_{\mathcal R_m})$, and let $\mathcal L(m)=S_{\mathrm{fs}}\big(\mathrm{span}\{\mathbf 1[|q(x)|=j]:0\le j\le m\}\big)$.

**Proposition 10 (S4489).** For $m\ge1$:

(1) $\mathbf 1^{3m}_1=\mathbf 1_{\mathcal R_m}\cdot(\mathbf 1^m_1\circ\pi)$, so $\mathrm{fs}(D^{3m}_1)\le R(m)\,\mathrm{fs}(D^m_1)$.

(2) $Q(2m)\le R(m)\le2^m$, and $R(1)=2$.

(3) In the coordinates $u_t=a_t\oplus c_t$, $v_t=b_t\oplus c_t$, $c_t$ of the triples, $q_t=u_tv_t\oplus c_t$. So $\mathcal R_m$ is the graph $\{c=u\odot v\}$ of the coordinatewise product.

(4) $\mathrm{fs}(D^{3^h}_1)\le2\prod_{t<h}R(3^t)$.

(5) $S_{\mathrm{fs}}(3m)\le\mathcal L(m)\,S_{\mathrm{fs}}(m)$, and $\max(Q(2m),S_{\mathrm{fs}}(m))\le\mathcal L(m)\le2^m$. If $\mathcal L(m)\le2^{o(m)}Q(2m)$ then $c_{\mathrm{fs}}=c_Q$.

*Proof.* (1) If $x\in\mathcal R_m$ then each triple has weight equal to its parity, so $|x|=|\pi x|$. If $|x|=1$ then $x\in\mathcal R_m$. Products of decompositions multiply the number of terms, by (P1), and $\mathbf 1^m_1\circ\pi$ has at most $\mathrm{fs}(D^m_1)$ terms by (P3).

(2) $\mathbf 1_{\mathcal R_m}=\prod_t\tfrac12(1+(-1)^{q_t})$ gives $2^m$. Restrict to the flat where the first coordinate of each triple is 1: weight at most 1 forces the other two to be 0, so the restriction is $\delta_0$ on $2m$ variables, and $R(m)\ge Q(2m)$. $R(1)=2$ since $\mathbf 1_{\mathcal R_1}$ has zeros and $Q(2)=2$.

(3) $a=u\oplus c$, $b=v\oplus c$ gives $ab\oplus ac\oplus bc=uv\oplus uc\oplus vc\oplus c\oplus uc\oplus c\oplus vc\oplus c=uv\oplus c$.

(4) Iterate (1) with $\mathrm{fs}(D^1_1)=2$.

(5) Let $f=\tilde g(|x|)$ be symmetric. By Theorem 1(1), $|x|=|\pi x|+2|q(x)|$, so $f=\sum_{j=0}^m\mathbf 1[|q|=j]\cdot\tilde g(|\pi x|+2j)$, and $\tilde g(|\cdot|+2j)$ is in $\mathrm{Sym}_m$. Multiply a spanning set of the carry functions by $\psi\circ\pi$ for $\psi$ in a spanning set of $\mathrm{Sym}_m$. Lower bounds: $\mathbf 1[|q|=0]=\mathbf 1_{\mathcal R_m}$ gives $\mathcal L(m)\ge R(m)\ge Q(2m)$. On the flat $\{u=v,\ c=0\}$, parametrised by $u\in\mathbb F_2^m$, (3) gives $q=u$, so restriction sends the carry functions onto $\mathrm{Sym}_m$ and $\mathcal L(m)\ge S_{\mathrm{fs}}(m)$. Upper bound: all carry functions lie in the span of the $2^m$ real phases $(-1)^{e\cdot q}$. For the last claim, divide $\log_2S_{\mathrm{fs}}(3m)\le o(m)+\log_2Q(2m)+\log_2S_{\mathrm{fs}}(m)$ by $m$: $3c_{\mathrm{fs}}\le2c_Q+c_{\mathrm{fs}}$, and $c_Q\le c_{\mathrm{fs}}$ always. $\square$

With Proposition 6, $4=Q(4)\le R(2)\le4$, so $R(m)=2^m$ for $m\le2$. The first open case is $Q(6)\le R(3)\le8$.

So symmetric functions are compared to $Q$ once one compares the carry functions, and first of all the graph of $u\odot v$, with $\delta_0$ on $2m$ variables. The section of $\mathbf 1_{\mathcal R_m}$ at $c$ is $\mathbf 1[u\odot v=c]$, a product of indicators $\delta_{11}$ and $1-\delta_{11}$ on the pairs $(u_t,v_t)$, and the section at $c=1^m$ is $\delta_{1^{2m}}$. A decomposition of $\delta_{1^{2m}}$ only serves this one section. The tensor decomposition is the one known decomposition that also serves all others, by the sign change $(-1)^{u_tv_t}\mapsto(-1)^{c_t}(-1)^{u_tv_t}$. A decomposition of $\delta_0$ with no such sign-change property has no known use here.

**Question (not carded).** Is $R(m)\le2^{o(m)}Q(2m)$, or better $\mathcal L(m)\le2^{o(m)}Q(2m)$? The second would give $c_{\mathrm{fs}}=c_Q$: at the level of exponents no gain from the peaks, for all layers at once, also in a world where $Q$ is far below $2^{n/2}$. Note that the trivial bound $\frac n2Q(n-1)$ already covers $k=1$, so $R$ alone is of interest only as the first test. The special case $c=0$ of the graph is $\mathrm{fs}(\mathrm{DISJ}_m)$, the disjointness of $u,v$: $Q(m)\le\mathrm{fs}(\mathrm{DISJ}_m)\le2^m$, by pinning $u=1^m$ and by the tensor form.
