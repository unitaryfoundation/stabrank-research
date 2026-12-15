# The arXiv version of the approximate-rank bound: rates $0.003403$ and $0.013612$

Round of 2026-12-15, at the owner's request ("card them"). Cards S47915 to S47921, from the block S47900 to S47939 of the earlier round `attacks/auto-S41800-projector-chain/`.

**What is carded.** Theorem 1 of Labib and Russo, *Exponential lower bounds on approximate stabilizer rank from planar tensor stability* (arXiv:2612.22763, 14 December 2026): for every $m\ge1$ and every nonzero $v$,
$$\chi(v)\ \ge\ 2^{cm}\,\frac{|\langle\psi_m,v\rangle|^2}{\|v\|^2},\qquad(\psi_m,c)=(T^{\otimes m},0.003403)\ \text{or}\ ((CCZ|{+}{+}{+}\rangle)^{\otimes m},0.013612).$$
The ledger had the first version of the proof, with rate $1/3000$ for $T$ ([[S47913]]). The new proof replaces the error reduction through an algebraic-geometry code ([[S47910]], [[S47909]]) by a paired product test and a projection onto a joint column space, and replaces the fidelity bootstrap of [[S47911]] by Clifford averaging on tensor powers.

**What it rests on.** One external input, [[S47912]] (Theorem 8.1 of the OpenAI preprint *Arithmetic tensor geometry*), which nobody on this project has checked. It enters through [[S47918]] only. The tower [[S47909]] is no longer used.

## Files

- `README.md`: this file, the proofs of the seven cards.
- `manuscript-2026-12-14.tex`: the manuscript source at commit `ab8a493f` of `unitaryfoundation/genesis-publications` (`approximate-stabilizer-rank/main.tex`), dated 14 December 2026. This is the version that `lean-projector/README.md` pins. The arXiv abstract page was compared with it for the title, the authors and the two constants only.
- `verify_rates.py`, `verify_rates.log`: the numerical inequalities to 60 digits, and exact small cases of Sections 2, 3 and 7.
- `referees.md`: the referee reports.

## 1. Card map

| card | content | manuscript | rests on |
|---|---|---|---|
| S47915 | sectors of the partial-swap characters, and the identity $I=2^rUU^{\mathsf T}-\sum\sigma(d)S_d$ for every sector | Lemma 5 and the paragraph after it | nothing |
| S47916 | the paired product test: what one trial does to a fault word, and how often two halves match | Sections 4.1 and 4.2, (6), (7) | S47915 (notation) |
| S47917 | projection onto the joint column space of $J$ trials | Lemma 7 | S47915, S47916 |
| S47918 | rank budget of a decoded approximation to $U$ | Lemma 6 | S47903, S47904, S47912, S47915 |
| S47919 | $\liminf\log_2\chi_{1/2}(c_{2k})/k>0.027225$ | (10) | S47917, S47918 |
| S47920 | Clifford averaging on tensor powers | proof of Theorem 1, (11) | nothing |
| S47921 | the theorem | Theorem 1 | S47907, S47919, S47920 |

Conventions used throughout. Logarithms are binary. $|d|$ is the Hamming weight, $x*y$ the coordinatewise product, $c_n=(CCZ|{+}{+}{+}\rangle)^{\otimes n}$, $t_n=T^{\otimes n}$ with $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$. $\chi(v)$ is the stabilizer rank of a vector ([[S0001]]), and $\chi_\delta(\psi)$ the least number of stabilizer states whose span contains a vector within Euclidean distance $\delta$ of the unit vector $\psi$; this is the capture definition of [[S0040]], because the squared distance from $\psi$ to a span is $1$ minus the captured weight. A *scaled stabilizer* is a scalar multiple of a stabilizer state, zero allowed. Clifford unitaries, qubit permutations, adjoining $|0\rangle$, and projecting some qubits onto a computational basis state or onto a subspace $\{q:Gq=s\}$ of computational basis states map scaled stabilizers to scaled stabilizers. So does the complex conjugate.

For $0<t<1$: $y_t=\sqrt{1-t^2}$, $W_t=2(t+y_t)$, $S_t$ the four points $(t,y_t),(-t,y_t),(-t,-y_t),(t,-y_t)$, and $L_x(t)=1-xt-y_xy_t$.

## 2. Sectors (proof of S47915)

Setting: $k\ge1$, $D\le\mathbb F_2^k$ of dimension $r$ with $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$, $G$ an $r\times k$ matrix whose rows are a basis of $D$, $p(a)=x*y$ for $a=(x,y)$, $B_a=2^{-k/2}\sum_b(-1)^{b\cdot y}|b,b+x\rangle$, $\mathcal S_s=\{a:Gp(a)=s\}$, $M=2^{2k-r}$, $\sigma_s(G^{\mathsf T}v)=(-1)^{v\cdot s}$, and $U_s$ the matrix with column $B_a$ at $a\in\mathcal S_s$ and zero columns elsewhere.

(a) $B_{x,y}$ is supported on the basis states $|b,b'\rangle$ with $b+b'=x$, so vectors with different $x$ are orthogonal, and $\langle B_{x,y},B_{x,y'}\rangle=2^{-k}\sum_b(-1)^{b\cdot(y+y')}$ is $1$ if $y=y'$ and $0$ otherwise. There are $4^k$ of them. The swap $S_d$ sends $|b,b+x\rangle$ to $|b',b'+x\rangle$ with $b'=b+d*x$: at a position of the support of $d$ the two bits $b_i$ and $b_i+x_i$ change places. Substituting $b=b'+d*x$ in the sum gives $S_dB_a=(-1)^{(d*x)\cdot y}B_a=(-1)^{d\cdot p(a)}B_a$.

(b) Put $\Pi_s=2^{-r}\sum_{d\in D}\sigma_s(d)S_d$. For $d=G^{\mathsf T}v$ we have $d\cdot p(a)=v\cdot Gp(a)$, so by (a)
$$\Pi_sB_a=2^{-r}\sum_{v\in\mathbb F_2^r}(-1)^{v\cdot(s+Gp(a))}B_a=[Gp(a)=s]\,B_a .$$
Hence $\Pi_s$ is the orthogonal projector on the span of the $B_a$, $a\in\mathcal S_s$, and $|\mathcal S_s|=\operatorname{tr}\Pi_s$. A basis state $|p,q\rangle$ is fixed by $S_d$ exactly when $p_i=q_i$ on the support of $d$, so $\operatorname{tr}S_d=2^{2k-|d|}$ and
$$|\mathcal S_s|\le2^{-r}\sum_{d\in D}2^{2k-|d|}=M\Bigl(1+\sum_{d\ne0}2^{-|d|}\Bigr)\le2M .$$
Every sector is nonempty: with $x$ the all-ones vector $p(a)=y$, and $G$ has rank $r$, so $Gy=s$ has a solution. The $2^r$ sectors partition the $4^k$ labels, so the smallest has at most $M$ elements.

(c) The nonzero columns of $U_s$ are orthonormal and there is at least one, so $\|U_s\|_{op}=1$, and $U_sU_s^{\mathsf T}=\sum_{a\in\mathcal S_s}B_aB_a^{\mathsf T}=\Pi_s$ because the $B_a$ are real. Multiplying $\Pi_s$ by $2^r$ and isolating $d=0$ gives $I=2^rU_sU_s^{\mathsf T}-\sum_{d\ne0}\sigma_s(d)S_d$.

`verify_rates.py`, part 2, checks (a), (b), (c) entry by entry at $k=3$, $r=2$ for all four sectors (sizes $12,12,12,28$ against $M=16$).

## 3. The paired product test (proof of S47916)

Setting: $k,D,G,r,p,B_a,\mathcal S_s$ as in Section 2 (the weight condition on $D$ is not used here). The $6k$ qubits of $c_{2k}$ are indexed by triples $j=1,\dots,2k$; a word $e=(e_j)_j$, $e_j\in\mathbb F_2^3$, gives the Pauli operator $Z^e$. For a permutation $\pi$ of the triples, $\pi e$ is the word with $(\pi e)_{\pi(j)}=e_j$, and its entries are written $(\pi e)_j=(u_{1,j},v_{1,j},z_{1,j})$ and $(\pi e)_{k+j}=(u_{2,j},v_{2,j},z_{2,j})$ for $1\le j\le k$. Fix $\ell\ge0$, $s\in\mathbb F_2^r$, $\xi\in(\mathbb F_2^3)^{2k}$, $\pi$, and a linear $h:\mathbb F_2^{2k}\to\mathbb F_2^\ell$.

**The map.** $\Phi=\Phi_{s,\xi,\pi,h}$ is the composition of the following steps, applied to a vector on $6k$ qubits.

1. The twirl $CX^\xi C$ with $C=CCZ^{\otimes2k}$.
2. The permutation of the triples by $\pi$. Call the triples $1,\dots,k$ the first half and $k+1,\dots,2k$ the second half; each half has registers $(x,y,t)$ of $k$ qubits.
3. Hadamard gates on the two $t$ registers.
4. A CNOT from every qubit of the first half to the qubit of the second half in the same position, then the projection of the second half onto $|0\rangle^{\otimes3k}$. The first half remains, with registers $(x,y,q)$.
5. The projection of the register $q$ onto the span of the basis states with $Gq=s$, then $\langle+|^{\otimes k}$ on $q$.
6. Adjoin $\ell$ qubits in $|0\rangle$ and write $h(x,y)$ into them by CNOT gates.
7. On $(x,y)$: Hadamard gates on $y$, a CNOT from each qubit of $y$ to the qubit of $x$ in the same position, and the exchange of the two registers. This sends $|x,y\rangle$ to $2^{-k/2}\sum_b(-1)^{b\cdot y}|b,b+x\rangle=B_{(x,y)}$.
8. Multiplication by $2^{5k/2}$.

In steps 4 and 5 the projections are the bras $\langle0|^{\otimes3k}$ and $\langle+|^{\otimes k}$: they remove the second half and the register $q$, so the output lives on $(k,k,\ell)$ qubits.

(a) Each step maps scaled stabilizers to scaled stabilizers. For step 1: $CX^\xi C=X^\xi\cdot(X^\xi CX^\xi C)$, and $X^\xi CX^\xi C$ is diagonal with entries $(-1)^{g(z+\xi)+g(z)}$, $g(z)=\sum_jz_{j,1}z_{j,2}z_{j,3}$; the difference of a cubic is quadratic, so this is a product of $Z$ and $CZ$ gates and signs. For step 5, $\langle+|=\langle0|H$.

(b) Let $e$ be a word. Since $C$ commutes with $Z^e$ and $c_{2k}=C|{+}\rangle^{\otimes6k}$,
$$CX^\xi C\,Z^ec_{2k}=CX^\xi Z^e|{+}\rangle^{\otimes6k}=(-1)^{\xi\cdot e}Z^eC|{+}\rangle^{\otimes6k}=(-1)^{\xi\cdot e}Z^ec_{2k}.$$
The permutation sends $Z^ec_{2k}$ to $Z^{\pi e}c_{2k}$, which is the product over the two halves $i=1,2$ of
$$2^{-3k/2}\sum_{x,y,t}(-1)^{u_i\cdot x+v_i\cdot y+z_i\cdot t+t\cdot(x*y)}|x,y,t\rangle .$$
Since $H^{\otimes k}\sum_t(-1)^{t\cdot w}|t\rangle=2^{k/2}|w\rangle$, step 3 turns half $i$ into $2^{-k}\sum_{a=(x,y)}(-1)^{u_i\cdot x+v_i\cdot y}|x,y,p(a)+z_i\rangle$. Step 4 keeps the terms in which the two halves carry the same basis state: the same $a$, and $p(a)+z_1=p(a)+z_2$. So the result is $0$ unless $z_1=z_2$, and with $z=z_1=z_2$ it is
$$2^{-2k}\sum_{a=(x,y)}(-1)^{(u_1+u_2)\cdot x+(v_1+v_2)\cdot y}|x,y,p(a)+z\rangle .$$
Step 5 keeps the $a$ with $G(p(a)+z)=s$, that is $a\in\mathcal S_{s+Gz}$, and replaces $|p(a)+z\rangle$ by the scalar $2^{-k/2}$. Steps 6 to 8 give
$$\Phi(Z^ec_{2k})=(-1)^{\xi\cdot e}\,[z_1=z_2]\sum_{a=(x,y)\in\mathcal S_{s+Gz_1}}(-1)^{(u_1+u_2)\cdot x+(v_1+v_2)\cdot y}\,B_a\otimes|h(a)\rangle .$$
In particular $\Phi(c_{2k})=\sum_{a\in\mathcal S_s}B_a\otimes|h(a)\rangle$.

(c) Let $W$ be the number of triples $j$ with $e_{j,3}=1$. Under $\pi$ the set of these triples goes to a subset $T$ of $\{1,\dots,2k\}$ of size $W$, and $z_1=z_2$ holds exactly when $T=Z\cup(Z+k)$ for a $Z\subseteq\{1,\dots,k\}$; then $|z_1|=|Z|=W/2$. For uniform $\pi$ the set $T$ is uniform among the $\binom{2k}{W}$ subsets of size $W$. So the probability of a match is $0$ for odd $W$ and, for $W=2w$,
$$\binom kw\Big/\binom{2k}{2w}\ \le\ \binom kw^{-1},$$
because the $\binom kw^2$ subsets that take $w$ positions from each half are among those counted by $\binom{2k}{2w}$.

`verify_rates.py`, part 3, applies steps 1 to 8 literally to $Z^ec_{2k}$ and compares with the formula in (b): at $k=1$ for all $64$ words, both permutations, both $s$ and five hashes, and at $k=2$ on $120$ random instances. Part 4 counts the matching subsets for $k\le5$.

## 4. Projection onto the joint column space (proof of S47917)

NORM-BASED. Setting: Section 2 with its weight condition, $s$ with $|\mathcal S_s|\le M$, $\mathcal S=\mathcal S_s$, $U=U_s$, $t=r/2$, $\ell=\lceil2k-r/2+2\log(k+1)+4\rceil$, $J\ge1$, and $f$ in the span of $R$ stabilizer states with $\|f-c_{2k}\|\le\frac12$.

The vectors $Z^ec_{2k}$ form an orthonormal basis, because $c_{2k}$ has entries of constant modulus. Write $f-c_{2k}=\sum_e\alpha_eZ^ec_{2k}$, so $\sum_e|\alpha_e|^2\le\frac14$.

**Trials.** For $j=1,\dots,J$ draw $\omega_j=(\xi_j,\pi_j,h_j)$ uniformly and independently, and read $\Phi_{s,\omega_j}(f)$ as a matrix $V_j$ of size $4^k\times2^\ell$ (rows: the two registers of $k$ qubits; column: the hash register). By (a) of Section 3, $V_j$ is a sum of at most $R$ scaled stabilizers on registers of $k,k,\ell$ qubits. Let $P_j$ be the orthogonal projector on the span of all columns of $V_1,\dots,V_j$, and $P_0=0$.

**Protected shifts.** Put $\Lambda=\{z\in\mathbb F_2^k:\binom k{|z|}\le2^t\}$. Then $0\in\Lambda$ and $|\Lambda|\le(k+1)2^t$, at most $2^t$ for each weight. Put $\mathcal A=\bigcup_{z\in\Lambda}\mathcal S_{s+Gz}$, so $\mathcal S\subseteq\mathcal A$ and $|\mathcal A|\le2M(k+1)2^t$ by Section 2 (b). For a fixed word $e$ and uniform $\pi$, Section 3 (c) gives
$$\Pr(z_1=z_2\ \text{and}\ z_1\notin\Lambda)\le2^{-t}:$$
on a match $|z_1|=w$, and if $z_1\notin\Lambda$ then $\binom kw>2^t$, while the match has probability at most $\binom kw^{-1}$.

**One trial, one label.** Fix $a\in\mathcal S$ and a trial; drop the index $j$. Say $a$ is *isolated* if no $a'\ne a$ in $\mathcal A$ has $h(a')=h(a)$, and let $I_a$ be the indicator. For $a'\ne a$ the event $h(a')=h(a)$ is $h(a+a')=0$ and has probability $2^{-\ell}$. Since $2^{-\ell}\le2^{-4}(k+1)^{-2}M^{-1}2^{-t}$,
$$\Pr(I_a=0)\le|\mathcal A|\,2^{-\ell}\le\frac1{8(k+1)}<\frac12 .$$
Write the column of $V$ at $h(a)$ as $V|h(a)\rangle=d\,B_a+e_a$ with $e_a\perp B_a$. By Section 3 (b),
$$d=1+\sum_e\alpha_e(-1)^{\xi\cdot e}m_e,\qquad e_a=\sum_{a'\ne a,\ h(a')=h(a)}\Bigl([a'\in\mathcal S]+\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a'}\Bigr)B_{a'},$$
where $m_e,m_{e,a'}\in\{0,1,-1\}$ depend on $\pi$ and not on $\xi$ or $h$, and $m_{e,a'}\ne0$ only if $z_1=z_2$ and $a'\in\mathcal S_{s+Gz_1}$.

*First moment.* For every $(\pi,h)$, averaging over $\xi$ kills the cross terms between distinct words, so $\mathbb E_\xi|1-d|^2=\sum_e|\alpha_e|^2m_e^2\le\frac14$.

*Second moment.* Suppose $a$ is isolated. Then no $a'\ne a$ in $\mathcal S$ collides with $a$, so the ideal term is absent from $e_a$; and a word with $z_1=z_2\in\Lambda$ has all its labels in $\mathcal A$, so it is absent too. The remaining words have $z_1=z_2\notin\Lambda$. By orthonormality of the $B_{a'}$ and the average over $\xi$,
$$I_a\,\mathbb E_\xi\|e_a\|^2\le\sum_e|\alpha_e|^2\,[z_1=z_2\notin\Lambda]\cdot\#\{a'\ne a:\ a'\in\mathcal S_{s+Gz_1},\ h(a')=h(a)\}.$$
The right side no longer contains $I_a$. Its average over $h$ is at most $\sum_e|\alpha_e|^2[z_1=z_2\notin\Lambda]\cdot2M\,2^{-\ell}$, and the average over $\pi$, which is independent of $h$, is at most $2M2^{-\ell-t}\sum_e|\alpha_e|^2$. So
$$\mathbb E\bigl[I_a\|e_a\|^2\bigr]\le\tfrac12M\,2^{-\ell-t}.$$

**Contraction.** Put $D_j=\|(I-P_j)B_a\|^2$, so $D_0=1$ and $D_j\le D_{j-1}$. The column $dB_a+e_a$ of $V_j$ lies in the range of $P_j$, which contains the range of $P_{j-1}$, so
$$D_j\le\|(I-P_{j-1})(B_a-dB_a-e_a)\|^2\le2|1-d|^2D_{j-1}+2\|e_a\|^2 .$$
Use this bound when $a$ is isolated in trial $j$ and $D_j\le D_{j-1}$ otherwise. Condition on the first $j-1$ trials; trial $j$ is independent of them, $I_a$ depends only on $h_j$, and the first moment bound holds for every $(\pi_j,h_j)$. With $p=\Pr(I_a=1)\ge\frac12$,
$$\mathbb E[D_j\mid\omega_1,\dots,\omega_{j-1}]\le\bigl(1-p+\tfrac p2\bigr)D_{j-1}+M2^{-\ell-t}\le\tfrac34D_{j-1}+M2^{-\ell-t},$$
and by induction $\mathbb E D_J\le(3/4)^J+4M2^{-\ell-t}$.

**Conclusion.** $\|P_JU-U\|_F^2=\sum_{a\in\mathcal S}\|(I-P_J)B_a\|^2$, and $|\mathcal S|\le M$, so
$$2^{2r-2k}\,\mathbb E\|P_JU-U\|_F^2\le\frac{2^r}M\bigl(M(3/4)^J+4M^22^{-\ell-t}\bigr)=2^r(3/4)^J+4\cdot2^{2k-\ell-t}\le2^r(3/4)^J+\frac1{4(k+1)^2},$$
because $2k-\ell-t\le r/2-t-2\log(k+1)-4$ and $t=r/2$. Fix a realization of the $J$ trials at which the left side is at most its mean, and put $P=P_J$, $W=PU$. This is (b) and (c). For (a): every column of $W$ lies in the range of $[V_1\ \cdots\ V_J]$, so $W=\sum_jV_jK_j$ for matrices $K_j$ of size $2^\ell\times4^k$. Right multiplication by $K_j$ acts on the column register only, and $V_j$ is a sum of at most $R$ scaled stabilizers, so $W$ is a sum of at most $JR$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K_j^{\mathsf T})s'$.

At $J=4k$ and $r\le k$: $2^r(3/4)^{4k}\le(81/128)^k$. `verify_rates.py`, part 5, checks the arithmetic of $\ell$ for $k\le300$.

## 5. Rank budget of a decoded approximation (proof of S47918)

This is the one place where [[S47912]] enters. Setting: $0<x,u,b<1$ and $\rho>0$ with
$$\lambda=\frac{4(1-y_u)}{W_u}<1,\qquad\rho<C_x(u)=1-\log(1+2^{-\lambda})-\frac{4L_x(u)}{W_u};$$
for each $k$ in an infinite set $\mathcal K$: $r=\lfloor\rho k\rfloor$, a subspace $D\le\mathbb F_2^k$ of dimension $r$ with
$$\sum_{d\in D\setminus\{0\}}2^{-\lambda|d|}\le2^r\Bigl(\frac{1+2^{-\lambda}}2\Bigr)^k,$$
$G,s,U=U_s$ as in Section 2, integers $\ell\ge0$, $N\ge1$, and a matrix $W$ that is a sum of at most $N$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ with $s'$ a scaled stabilizer on $(k,k,\ell)$ qubits, such that $\|W\|_{op}\le1$ and $\theta_k=2^{2r-2k}\|W-U\|_F^2\to0$. Claim: $\liminf_{k\in\mathcal K}\frac1k\bigl[(1+b)\log N-(1-b)(2k-\ell)+2kL_x(b)\bigr]\ge0$.

The right side of the code condition is $2^{k(\rho'-1+\log(1+2^{-\lambda}))}$ with $\rho'=r/k\le\rho<1-\log(1+2^{-\lambda})$, so it is below $1$; since $\lambda<1$ this gives $\sum_{d\ne0}2^{-|d|}<1$ and Section 2 applies.

**The tensor.** Read a $4^k\times4^k$ matrix as a tensor with four legs of $k$ qubits: the two row registers at the first two points of a rectangle and the two column registers at the last two, in the order $(t,y_t),(-t,y_t),(-t,-y_t),(t,-y_t)$. This is the format of $I_{k,k}$ in [[S47912]], with $w=4k$. Put
$$P=2^rWW^\dagger,\qquad R_0=\sum_{d\ne0}\sigma_s(d)S_d,\qquad X=P-R_0 .$$
Since $U$ is real, Section 2 (c) gives $I=2^rUU^\dagger-R_0$, and
$$\|WW^\dagger-UU^\dagger\|_F\le\|(W-U)W^\dagger\|_F+\|U(W-U)^\dagger\|_F\le2\|W-U\|_F,$$
so $\|X-I\|_F/\|I\|_F\le2^{r+1-k}\|W-U\|_F=2\sqrt{\theta_k}\to0$.

**The swaps.** Let $H$ be a compatible planar system ([[S47900]]) and $0<\eta<1$. In the identity, the row register at a point is joined to the column register at the opposite point, a wire of length $2\eta$ at $\eta S_u$. In $S_d$, at each position of the support of $d$ the two wires join $(u,y_u)$ to $(u,-y_u)$ and $(-u,y_u)$ to $(-u,-y_u)$ instead, each of length $2\eta y_u$. So $S_d$ is a product of $2k$ one-qubit wires and $H_{u,\eta}(S_d)=\eta[4k-4(1-y_u)|d|]$. The sum inequality at $\eta S_u$, whose semiperimeter is $\eta W_u$, gives
$$2^{H_{u,\eta}(R_0)/(\eta W_u)}\le2^{4k/W_u}\sum_{d\ne0}2^{-\lambda|d|}\le2^{4k/W_u}\,2^{r-k+k\log(1+2^{-\lambda})}\le2^{4k/W_u-4kL_x(u)/W_u-(C_x(u)-\rho)k},$$
that is $H_{u,\eta}(R_0)\le\eta[4k-4kL_x(u)-\gamma_1k]$ with $\gamma_1=W_u(C_x(u)-\rho)>0$. By [[S47903]] with $c=1-L_x(u)$,
$$H_x(R_0)\le H_{u,\eta}(R_0)+4k\bigl(1-\eta(1-L_x(u))+\tfrac12\eta^2\bigr)\le4k-\eta\gamma_1k+2\eta^2k .$$

**The source.** Place the row registers of $W$ at $\eta(b,y_b)$ and $\eta(-b,y_b)$ and its column register at $O$. A term $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ has value at most that of $s'$, because $K$ is a local map at $O$, and by [[S47904]] this is at most $\eta[2kb+(1-b)\ell]=\eta[2k-(1-b)(2k-\ell)]$ (the value of the zero tensor is $-\infty$). All terms have the format $(k,k,2k)$, and the triangle has semiperimeter $\eta(1+b)$, so the sum inequality gives
$$H(W)\le\eta\bigl[2k-(1-b)(2k-\ell)+(1+b)\log N\bigr].$$
The entrywise conjugate $\overline W$ is a sum of at most $N$ tensors of the same kind. Place its row registers at $-\eta(b,y_b)$ and $-\eta(-b,y_b)$ and its column register at $O$; the second clause of [[S47904]] gives the same bound. The tensor product $W\otimes\overline W$ on the five points has value at most the sum, and $WW^\dagger$ is obtained from it by applying the functional $\sum_a\langle a|\otimes\langle a|$ to the two column registers at $O$, a local map, and removing the trivial site. Scalars do not matter. So
$$H_{b,\eta}(P)\le\eta\bigl[4k-2(1-b)(2k-\ell)+2(1+b)\log N\bigr],$$
and by [[S47903]] with $c=1-L_x(b)$,
$$H_x(P)\le4k+\eta\bigl[2(1+b)\log N-2(1-b)(2k-\ell)+4kL_x(b)\bigr]+2\eta^2k .$$

**Contradiction.** Suppose the claim fails. Then there are $\gamma_2>0$ and an infinite $\mathcal K'\subseteq\mathcal K$ with $(1+b)\log N-(1-b)(2k-\ell)+2kL_x(b)\le-\gamma_2k$ on $\mathcal K'$. Fix $\eta=\frac14\min(\gamma_1,\gamma_2,1)$. Then $H_x(R_0)\le4k-\frac12\eta\gamma_1k$ and $H_x(P)\le4k-2\eta\gamma_2k+2\eta^2k\le4k-\eta\gamma_2k$ for every compatible planar system and every $k\in\mathcal K'$. The sum inequality at $S_x$ gives
$$\sup_HH_x(X)\le4k-\gamma_3k+W_x,\qquad\gamma_3=\eta\min(\tfrac12\gamma_1,\gamma_2)>0 .$$
On the other hand $\alpha_k=\log(1+3\|I-X\|_F/\|I\|_F)\to0$, so [[S47912]] with $n_A=n_B=k$ gives $4k-\sup_HH_x(X)\le W_xh_2(\alpha_k)/(1-\alpha_k)\to0$. For large $k\in\mathcal K'$ the two bounds contradict each other.

The order of quantifiers: $\eta$ is fixed before $k$; the bounds on $H_x(R_0)$ and $H_x(P)$ hold for every system with the same constants, which is what the supremum needs.

## 6. The CCZ rate at error $1/2$ (proof of S47919)

Claim: for $x,u,b,\rho$ as in Section 5 with $\rho<1$,
$$\liminf_{k\to\infty}\frac{\log\chi_{1/2}(c_{2k})}k\ \ge\ \frac{(1-b)\rho/2-2L_x(b)}{1+b},$$
and at $(x,u,b,\rho)=(0.61767,\,0.85672,\,0.57331,\,0.21507)$ the hypotheses hold and the right side exceeds $0.027225$.

**The code exists.** Let $k\ge1$ and $r=\lfloor\rho k\rfloor\le k$. For a uniformly random linear map $A:\mathbb F_2^r\to\mathbb F_2^k$ and a fixed $v\ne0$, $Av$ is uniform on $\mathbb F_2^k$, so
$$\mathbb E\sum_{v\ne0}2^{-\lambda|Av|}=(2^r-1)\Bigl(\frac{1+2^{-\lambda}}2\Bigr)^k<2^r\Bigl(\frac{1+2^{-\lambda}}2\Bigr)^k<1 .$$
Take $A$ with the sum at most its mean. If $A$ were not injective, some $v\ne0$ would contribute $2^0=1$. So $A$ is injective, its image $D$ has dimension $r$, and $D$ satisfies the code condition of Section 5.

**The bound.** Put $R_k=\chi_{1/2}(c_{2k})$ and take $f$ of rank $R_k$ with $\|f-c_{2k}\|\le\frac12$. Choose $s$ with $|\mathcal S_s|\le M$ (Section 2 (b)). Section 4 with $J=4k$ gives $W$ with $N=4kR_k$ terms, $\|W\|_{op}\le1$ and $2^{2r-2k}\|W-U\|_F^2\le(81/128)^k+\frac1{4(k+1)^2}\to0$, with $\ell=\lceil2k-r/2+2\log(k+1)+4\rceil$, so
$$2k-\ell\ \ge\ \frac r2-2\log(k+1)-5\ \ge\ \frac{\rho k}2-2\log(k+1)-6 .$$
Section 5 with $\mathcal K$ the set of all positive integers gives
$$\liminf_k\frac1k\Bigl[(1+b)\log(4kR_k)-(1-b)\frac{\rho k}2+2kL_x(b)\Bigr]\ge0,$$
which is the claim, because $\log(4k)/k\to0$.

**The numbers.** `verify_rates.py`, part 1, with 60 decimal digits: $\lambda=0.7055994\ldots<1$, $C_x(u)=0.2150771962\ldots>0.215077>\rho$, and the right side is $0.0272252855\ldots>0.027225$. The margins are $1.96\cdot10^{-7}$ and $2.86\cdot10^{-7}$.

## 7. Clifford averaging on tensor powers (proof of S47920)

NORM-BASED. Claim: let $\psi_n$ be $t_n$ or $c_n$, let $m,j,\Lambda\ge1$ be integers, and let $v$ be a vector on the qubits of $\psi_m$ with $\|v\|=1$ and $F=|\langle\psi_m,v\rangle|^2>0$. Then some vector of stabilizer rank at most $\Lambda\,\chi(v)^j$ is within distance $\sqrt{(1-F^j)/(\Lambda F^j)}$ of $\psi_{mj}$. In particular $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil\chi(v)^j$.

**A random Clifford with mean the projector.** For one $T$ state let $D=(X+Y)/\sqrt2$, with entries $D_{01}=e^{-i\pi/4}$, $D_{10}=e^{i\pi/4}$. It is unitary and Hermitian with trace $0$, it fixes $T$, so $(I+D)/2=|T\rangle\langle T|$; and $DXD=Y$, $DYD=X$, $DZD=-Z$, so $D$ is a Clifford unitary. Take $I$ or $D$ with probability $\frac12$ each. For one CCZ triple take $CCZ\,X^\xi\,CCZ$ with $\xi\in\mathbb F_2^3$ uniform; it is Clifford (Section 3 (a)) and its mean is $CCZ\,(|{+}\rangle\langle{+}|)^{\otimes3}CCZ=|c_1\rangle\langle c_1|$. Choosing independently on the $n$ factors gives a random Clifford unitary $A$ on the qubits of $\psi_n$ with $\mathbb EA=|\psi_n\rangle\langle\psi_n|$. (`verify_rates.py`, part 6.)

**Averaging.** Put $n=mj$, $w=v^{\otimes j}$ and $\alpha=\langle\psi_n,w\rangle=\langle\psi_m,v\rangle^j$, so $|\alpha|^2=F^j$ and $\chi(w)\le\chi(v)^j$. Let $A_1,\dots,A_\Lambda$ be independent copies of $A$ and $g_i=A_iw-\alpha\psi_n$. Then $\mathbb Eg_i=0$, and $\mathbb E\|g_i\|^2=1-2\operatorname{Re}(\overline\alpha\,\langle\psi_n,\mathbb EA_iw\rangle)+|\alpha|^2=1-F^j$. By independence the cross terms vanish:
$$\mathbb E\Bigl\|\frac1{\Lambda\alpha}\sum_{i=1}^\Lambda A_iw-\psi_n\Bigr\|^2=\frac1{\Lambda^2|\alpha|^2}\sum_i\mathbb E\|g_i\|^2=\frac{1-F^j}{\Lambda F^j}.$$
Some realization is at most the mean. The vector $\frac1{\Lambda\alpha}\sum_iA_iw$ has rank at most $\Lambda\chi(w)$, because a Clifford unitary preserves stabilizer rank. With $\Lambda=\lceil4F^{-j}\rceil$ the squared distance is at most $\frac14$.

## 8. The theorem (proof of S47921)

Let $(\psi_m,c)$ be $(t_m,0.003403)$ or $(c_m,0.013612)$, and $\kappa=\liminf_k\log\chi_{1/2}(c_{2k})/k>0.027225$ ([[S47919]]). Let $m\ge1$ and $v\ne0$ on the qubits of $\psi_m$. Normalize $v$; put $R=\chi(v)$ and $F=|\langle\psi_m,v\rangle|^2$. If $F=0$ there is nothing to prove.

Let $j$ run through the multiples of $8$ and put $k=mj/8$ for $T$ states and $k=mj/2$ for CCZ states. For CCZ states $\psi_{mj}=c_{2k}$. For $T$ states $\psi_{mj}=t_{8k}$ and $\chi_{1/2}(c_{2k})\le\chi_{1/2}(t_{8k})$ by [[S47907]] with $M=2k$. In both cases Section 7 gives
$$\chi_{1/2}(c_{2k})\le\lceil4F^{-j}\rceil R^j\le5F^{-j}R^j .$$
Take logarithms and divide by $j$: $\log R+\log(1/F)\ge\frac kj\cdot\frac{\log\chi_{1/2}(c_{2k})}k-\frac{\log5}j$. Letting $j\to\infty$,
$$\log R+\log\frac1F\ \ge\ \frac{\kappa m}8\ \ (T),\qquad\frac{\kappa m}2\ \ (CCZ).$$
Since $0.027225/8=0.003403125$ and $0.027225/2=0.0136125$, both right sides exceed $cm$, with $\kappa'm$ in place of $cm$ for a $\kappa'>c$. So $R\ge2^{\kappa'm}F\ge2^{cm}F$.

If $g$ has rank $R$ and $\|g-\psi_m\|\le\delta<1$, then $g\ne0$ and the squared distance from $\psi_m$ to the line through $g$ is $1-|\langle\psi_m,g\rangle|^2/\|g\|^2\le\delta^2$, so $R\ge(1-\delta^2)2^{\kappa'm}\ge(1-\delta^2)2^{cm}$. For fixed $\delta$, $(1-\delta^2)2^{(\kappa'-c)m}\ge1$ for all large $m$, which gives $\chi_\delta(\psi_m)\ge2^{cm}$ eventually.

## 9. What was and was not checked

- Each of the seven cards was refereed twice by fresh-context referees, all fourteen verdicts Correct (`referees.md`). Referees 01 and 02 read S47915 to S47917, referees 03 and 04 read S47918 to S47921; S47918, S47919 and S47921 were judged as implications from the cited cards, with [[S47912]] taken as given. Remarks from the reports, none a gap: the weight condition in S47915 is needed for the bound $2M$ ($D=\mathbb F_2^2$ has a sector of $9$ labels against $8$); the contraction factor $\frac34$ in Section 4 is loose, since in fact $p\ge\frac{15}{16}$; at small $k$ the hash length of S47917 exceeds $2k$, so simulations of its final bound are in an easy regime, and the referees evaluated the intermediate inequalities exactly at short hashes instead; against two exact decodings $W=U$ the budget of S47918 requires $\sup_uC_x(u)\le2(1-y_x)$, which holds on a grid of $x$ and is nearly sharp as $x\to0$; the hypothesis $\rho<1$ in S47919 is redundant; the last clause of S47921 holds from $m\ge8\cdot10^6\log(1/(1-\delta^2))$ for $T$ and $2\cdot10^6\log(1/(1-\delta^2))$ for CCZ.
- The proofs above were written by the carding session from the manuscript and checked line by line against it. The differences are of presentation: explicit quantifiers in Section 5, a general number of trials $J$ in Section 4, the hash length written as $\lceil2k-r/2+\dots\rceil$, and the constant $\log5$ in Section 8.
- [[S47912]] is unchecked, as before. Everything in Sections 2, 3, 4, 7 is independent of it.
- The Lean project `lean-projector/` formalizes the bounds of the same Theorem 1, conditional on an interface `Spectrum` that packages the planar systems, the transport and cap inequalities and a form of the comparison inequality. Its proof differs in details (an even code dimension $2\lfloor0.107535k\rfloor$, a hash of $2k-t+\lceil\log(k+1)\rceil+24$ bits, a cutoff $k\ge10^{24}$). It was not compared with these notes line by line and no card cites it as a proof.
- The arXiv listing was read at the level of its abstract page. The carded statement is that of the manuscript file in this directory.
- Concurrent work named in the manuscript, none of it read here or carded: Lu and Ding (Hexagon 2612.01599v1), exponent $561/162500$ for $T$; Liu and Zhou (Hexagon 2612.01733v1), exponent $1/384$ for $T$; Ryan (Hexagon 2612.01669v1), exponentially small error. The averaging step of Section 7 is due to Kalra and Sinha (arXiv:2503.04101, Section 5) and is applied to tensor powers as in those two works.
