# Line 01 (round 53): polynomial group lemmas from the structure of $E$

**Status:** DONE. A polynomial group lemma, at the trivial exponent: $N(K)\le\frac{2048}3K^3$ and $N_2(K)\le32K^2$ for every $K$. This replaces the super-polynomial $72\cdot2^KK^{3K}$ of [[S34730]]. Proof: the support form, random stabilizer-bra projections onto lower layers, and the weighted W law $S_1(K)=2K$. Ladder: $\beta_1=1$, $\beta_2\le2$, $\beta_2\le\beta_3\le\frac32\beta_2$. Class result: cancelling groups (for instance $E$-components) of at most $n^{1/2-\epsilon}$ terms force $|T|\ge cn^{2+2\epsilon}$. Not proved: $\beta_2<2$, $\beta_3<3$, $\beta_3<\frac32$. PG$_2$ below $2$ is equivalent to a dense statement DL$_2$, which contains [[S1125]] as its unit-weight complete-graph case. The S32940 wall is not on its path. The ladder cannot reach S35211. Nothing 2-adic, nothing NORM-BASED.

Ids S35220–S35259; proposed cards in `cards-01/` (S35220–S35232 used, S35233–S35259 unused).

## 0 Inputs read

- `00-brief.md` (objects, support form, ladder, rules, output).
- Round 52: `68-bounded-E-multiplicity.md` in full (S34730–S34740, normalisations (N1), (N2)); `74-pg-goal-chain.md` in full.
- Cards: S34131, S34550, S34739, S34820, S35211, S1125, S0338, S0030, S0031, `TEMPLATE.md`; INDEX rows S32800–S32940 (the layer-2 wall), S34730–S35212.

Conventions. $\Lambda_w$, $M$, $E$, $\mathrm{Odd}$ and $S^{\otimes n}$ are as in the brief. At layer 2: $\mathrm{Even}$, $M^{(2)}=\{|x|\equiv2\ (4)\}$, $E^{(2)}=M^{(2)}\setminus\Lambda_2$. For a vector $g$ supported on $\Lambda_k$, $H(g)=\{\sigma\subseteq[n]:|\sigma|=k,\ g(\mathbf 1_\sigma)\ne0\}$ is its *support hypergraph*. $V(g)=\bigcup H(g)$ is its vertex set. Its link at $i$ is $H_i=\{\sigma\setminus i:i\in\sigma\in H\}$, and its $j$-shadow is $\partial_jH=\{\rho:|\rho|=j,\ \rho\subseteq\sigma\in H\}$. $S_k(K)$ is the largest $|H(g)|$ over nonzero $g$ supported on $\Lambda_k$ (any $n$) with $\chi(g)\le K$. $N(K)$ is as in [[S34739]]. $N_2(K)$ is the same with $(\Lambda_2,E^{(2)})$ in place of $(\Lambda_3,E)$. $\beta_k=\limsup_K\log S_k(K)/\log K$.

Maps. A *stabilizer bra* on qubit $j$ is $\langle0|+\omega\langle1|$ with $\omega\in\{1,-1,i,-i\}$, or $\langle0|$, or $\langle1|$. A tensor product of stabilizer bras on a subset of the qubits sends a stabilizer state to a multiple of a stabilizer state, or to $0$. So does a Pauli projector $\frac12(1\pm P)$. So these maps never increase $\chi$. The map $\psi\mapsto\frac12(\psi+cS^{\otimes L}\psi)$ at most doubles $\chi$.

## 1 Claims

### 1.0 The support form at layers 2 and 3 (PROVED; carded by line 04)

**Lemma 1.0.** $S_3(K)\le N(K)\le S_3(2K)$ and $S_2(K)\le N_2(K)\le S_2(2K)$.

Proof. Layer 3. A vector supported on $\Lambda_3$ vanishes on $E$, which gives the left inequality. Now let $f=\sum_{s\in G}c_ss$ with $|G|\le K$ vanish on $E$. Then $f'=\frac12(1-Z^{\otimes n})f$ equals $f$ on $\mathrm{Odd}$ and is a combination of at most $K$ stabilizer states. Put $g=\frac12(f'+iS^{\otimes n}f')$. For odd $x$, $g(x)=\frac12(1+i\cdot i^{|x|})f(x)$, which is $f(x)$ if $|x|\equiv3$ and $0$ if $|x|\equiv1$. So $g=f\mathbf 1_M$. It is supported on $M\setminus E=\Lambda_3$, it agrees with $f$ there, and $\chi(g)\le2K$. Layer 2 is the same with $\frac12(1+Z^{\otimes n})$ and $g=\frac12(f'-S^{\otimes n}f')$: for even $x$, $i^{|x|}=(-1)^{|x|/2}$. $\square$

So every statement about $N$ or $N_2$ below is a statement about $S_3$ or $S_2$, with $K$ changed by a factor at most $2$. On $\mathrm{Odd}$ (resp. $\mathrm{Even}$), $\mathbf 1_M$ (resp. $\mathbf 1_{M^{(2)}}$) is the degree-2 function $e_2(x)=\binom{|x|}2\bmod2$, and the sieve is a two-term Clifford combination. This is the only place where the structure of $E$ enters, and it is all that is used.

### 1.1 Layer-2 set-up: junk above covered pairs, junk budget, components (PROVED, S35229, S35230)

(N1$^{(2)}$) *Even projection.* Replace each term $s$ by $\frac12(1+Z^{\otimes n})s$. Since $\delta_{n,2}$ and $E^{(2)}$ lie in $\mathrm{Even}$, this keeps decompositions, $M^{(2)}$-decompositions and cancelling groups, does not increase $|T|$, and leaves every $|A_s\cap E^{(2)}|$ unchanged. So all terms may be taken even. On an even flat, $\mathbf 1_{M^{(2)}}=e_2$ has degree $\le2$.

**Lemma 1.1 (junk above a covered pair).** Let $s$ be a stabilizer state whose support $A$ is an even flat of dimension $d$. Let $\tau\subseteq[n]$ with $|\tau|=2$ and $\mathbf 1_\tau\in A$, and put $F_\tau=\{x:x_\tau=11\}$. Then $A\cap F_\tau=\mathbf 1_\tau+V_\tau$ with $\dim V_\tau\ge d-2$, and $A\cap F_\tau\cap E^{(2)}$ has at least $2^{\dim V_\tau-2}-1\ge2^{d-4}-1$ points. If it is empty, then $\dim V_\tau\le2$ and $d\le4$.

Proof. The direction space $V$ of $A$ is an even code. $V_\tau=\{v\in V:v_\tau=0\}$ is the kernel of the projection of $V$ onto the two coordinates of $\tau$, so $\dim V_\tau\ge d-2$. For $v\in V_\tau$ we have $|\mathbf 1_\tau+v|=2+|v|$, which lies in $M^{(2)}$ iff $|v|\equiv0\ (4)$, and then lies in $E^{(2)}$ iff $v\ne0$. On the even code $V_\tau$, $q(v)=\frac{|v|}2\bmod2$ is a quadratic form, since $q(u+v)=q(u)+q(v)+|u\wedge v|$ and $|u\wedge v|\bmod 2$ is bilinear. A quadratic form on $\mathbb F_2^{d'}$ has at least $2^{d'-2}$ zeros (the fact used in [[S34131]]), and $q(0)=0$. If $\dim V_\tau\ge3$, then by Chevalley–Warning ($3$ variables, degree $2$) the number of zeros is even, so there is a nonzero zero. $\square$

**Theorem 1.2 (junk budget at layer 2).** Let $T$ be a decomposition of $\delta_{n,2}$, or an $M^{(2)}$-decomposition, and let $B=\sum_s|A_s\cap E^{(2)}|$. Then
$$\binom n2\le\frac{|T|}2\Big(\log_2\big(1+\tfrac B{|T|}\big)+6\Big)^2 .$$
If no support meets $E^{(2)}$, then $|T|\ge\binom n2/11$.

Proof. By (N1$^{(2)}$) the terms are even. A flat of dimension $D$ holds at most $\beta^{(2)}(D)=1+D+\binom D2\le\frac{(D+2)^2}2$ weight-2 points: project bijectively onto $D$ information coordinates. A covering term has $1+J_s\ge2^{d_s-4}$ by Lemma 1.1, so it covers $t_s\le\frac12(\log_2(1+J_s)+6)^2=:\frac12v(J_s)$ pairs. Write $v(J)=u(1+J)$ with $u(x)=\lambda^2$, $\lambda=\log_2x+6$. Then $u''(x)=\frac{2}{x^2\ln2}(\frac1{\ln2}-\lambda)<0$ for $x\ge1$, so $v$ is concave. Every pair is covered, so $\binom n2\le\sum_st_s\le\frac12|T|\,v(B/|T|)$ by Jensen. Monotonicity in $|T|$ (needed because the even projection may delete terms) holds as in [[S34733]]: $v(x)-xv'(x)\ge v(0)>0$. In the junk-free case $d_s\le4$ and $t_s\le\beta^{(2)}(4)=11$. $\square$

Consequences, as for [[S34733]]. A polynomial budget $B\le n^a|T|$ gives $|T|=\Omega(n^2/(a\log n)^2)$. Conversely, $|T|\le n^{2-\gamma}$ forces an average junk $B/|T|\ge2^{c\,n^{\gamma/2}}$.

$E^{(2)}$-*components*. Join $s\sim s'$ when $A_s\cap A_{s'}\cap E^{(2)}\ne\emptyset$. Each component is a cancelling group: the terms through a point of $E^{(2)}$ are pairwise adjacent. The proof is that of [[S34732]] word for word.

*Group lemma at layer 2.* The proof of [[S34730]] transfers, with $e_2$ the indicator of $M^{(2)}$ on even flats and $\beta^{(2)}$ in place of $\beta$. Its constants are again $K^{O(K)}$. It is superseded by $N_2(K)\le32K^2$ (Theorem 1.5), so I do not write it out.

### 1.2 The weighted W law: $S_1(K)=2K$ (PROVED, S35220)

**Theorem 1.3.** Let $h=\sum_{i\in I}w_i|e_i\rangle$ with all $w_i\ne0$ and $|I|=m$. Then $\chi(h)\ge\lceil m/2\rceil$. Hence $S_1(K)=2K$, with equality from $W_{2K}$ ([[S0030]]).

Proof. Let $g(m)=\min\{\chi(h)\}$ over all such $h$ with $|\operatorname{supp}h|\ge m$, on any number of qubits. Then $g$ is nondecreasing, and $g(1),g(2)\ge1$. Let $h$ have support $m'\ge m\ge3$. By [[S0031]] with $L_0=\langle Z_1,\dots,Z_n\rangle$,
$$\chi(h)\ \ge\ \min\big(m',\ 1+\min_{P,\pm}\chi(\Pi_{\pm P}h)\big),$$
where $P$ runs over Hermitian Paulis with nonzero $X$-part $a$. Fix $P$ and a sign. I give a map $\Psi$ that never increases $\chi$, with $\Psi(Ph)=0$, such that $\Psi h$ is supported on $\Lambda_1$ and has support $\ge m'-2$. Then $\Psi\Pi_{\pm P}h=\frac12\Psi h$, so $\chi(\Pi_{\pm P}h)\ge g(m'-2)\ge g(m-2)$. Recall that $Ph$ is supported on $\operatorname{supp}h+a\subseteq\Lambda_1+a$.
- $|a|\ge2$: pick $i\ne j$ in $\operatorname{supp}a$ and let $\Psi=\langle0|_i\langle0|_j$. Then $\Psi h=h|_{x_i=x_j=0}$ loses at most the two points $e_i,e_j$. A point $e_k+a$ has $x_i=x_j=0$ only if $k=i$ and $k=j$, which is impossible; so $\Psi(Ph)=0$.
- $a=e_i$: let $\Psi=\frac12(1-Z^{\otimes(n-1)})\langle0|_i$. Then $\langle0|_ih$ loses at most $e_i$ and stays odd. The only point of $\Lambda_1+e_i$ with $x_i=0$ is $e_i+e_i=0$, which is even and is removed by the odd projection.

So $g(m)\ge\min(m,1+g(m-2))$ for $m\ge3$, and by induction $g(m)\ge\min(m,1+\lceil\frac{m-2}2\rceil)=\lceil\frac m2\rceil$. $\square$

This is the W theorem with arbitrary nonzero weights (the Lean development has a weighted lower bound, `w_weighted_lower`; the proof above is self-contained given S0031). Line 04 may card the same statement as the layer-1 case of the ladder; if so, the two cards should be merged.

### 1.3 Random-phase shadows (PROVED, S35221)

**Lemma 1.4.** Let $g$ be supported on $\Lambda_k$ with $\chi(g)\le K$ and $H=H(g)$.
(a) *Links.* For each $i$, $|H_i|\le S_{k-1}(K)$. For each pair $\{i,j\}$ (when $k=3$), $|\{l:\{i,j,l\}\in H\}|\le S_1(K)=2K$.
(b) *Vertices.* For $k=2$, $|V(g)|\le4S_1(K)\le8K$. For $k=3$, $|V(g)|\le8S_1(2K)\le32K$.
(c) *Pair shadow.* For $k=3$, $|\partial_2H|\le8S_2(2K)$.

Proof. (a) $\langle1|_ig$ is supported on $\Lambda_{k-1}$ of the other qubits, with support exactly $H_i$, and its rank is at most $K$. The same holds for $\langle11|_{ij}g$.

(b), (c). Choose independently for every qubit $j$: with probability $\frac12$, $j\in L$; otherwise $j\in R$, with a phase $\omega_j$ uniform in $\{1,-1,i,-i\}$. Put $\tilde\omega_j=0$ for $j\in L$ and $\tilde\omega_j=\omega_j$ for $j\in R$. Let $\Phi=\bigotimes_{j\in R}(\langle0|+\omega_j\langle1|)$, a product of stabilizer bras. For $y\in\mathbb F_2^L$,
$$(\Phi g)(y)=\sum_{z\in\mathbb F_2^R}g(y,z)\prod_{j\in R}\omega_j^{z_j},$$
and $g(y,z)\ne0$ forces $|y|+|z|=k$. Let $\Pi_j$ be the projector of $\mathbb F_2^L$ onto $L$-weight exactly $j$, restricted to $L$-weights $0,\dots,k$:
- $k=2$, $j=1$: $\Pi_1=\frac12(1-Z^{\otimes L})$, which costs no extra rank.
- $k=3$, $j=1$: $\Pi_1=\frac12(1-iS^{\otimes L})\frac12(1-Z^{\otimes L})$. On odd $y$ the first factor is $\frac12(1-i\cdot i^{|y|})$, which is $1$ at $|y|=1$ and $0$ at $|y|=3$. It costs a factor $2$ in rank.
- $k=3$, $j=2$: $\Pi_2=\frac12(1-S^{\otimes L})\frac12(1+Z^{\otimes L})$, which keeps $|y|=2$, kills $|y|=0$, and costs a factor $2$.

So $\Pi_j\Phi g$ is supported on $\Lambda_j(L)$ and has rank $\le K$ (for $k=2$) or $\le2K$ (for $k=3$). Its value at $\mathbf 1_\rho$, $\rho\subseteq L$, $|\rho|=j$, is $P_\rho(\tilde\omega)=\sum_{\sigma\in H,\ \sigma\supseteq\rho}w_\sigma\prod_{l\in\sigma\setminus\rho}\tilde\omega_l$. This is a multilinear polynomial of degree $k-j$ in the variables $\tilde\omega_l$, $l\notin\rho$, and it is nonzero whenever $\rho\in\partial_jH$. Each $\tilde\omega_l$ takes the value $0$ with probability $\frac12$ and each of $\pm1,\pm i$ with probability $\frac18$, so every value has probability at most $\frac12$. A nonzero multilinear polynomial of degree $r$ in independent such variables is nonzero with probability $\ge2^{-r}$: write $P=\tilde\omega_{l_0}Q+R$ with $Q\ne0$ of degree $r-1$, and note that given the other variables with $Q\ne0$, at most one value of $\tilde\omega_{l_0}$ kills $P$. Also, the event $\rho\subseteq L$ (probability $2^{-j}$) is independent of the $\tilde\omega_l$ with $l\notin\rho$. Hence $\Pr[\mathbf 1_\rho\in\operatorname{supp}\Pi_j\Phi g]\ge2^{-j}2^{-(k-j)}=2^{-k}$ for every $\rho\in\partial_jH$, and some choice has $|\operatorname{supp}\Pi_j\Phi g|\ge2^{-k}|\partial_jH|$. Since $\partial_1H=V(g)$, this gives (b) and (c). $\square$

### 1.4 Polynomial support laws and PG with exponent 3 (PROVED, S35222, S35223)

**Lemma 1.5a (a shadow inequality).** For every 3-graph $H$, $|H|\le\frac{\sqrt2}3|\partial_2H|^{3/2}$.

Proof. Let $G=\partial_2H$ with $e_G$ edges. The link $H_i$ is a graph whose vertices are $G$-neighbours of $i$ and whose edges lie in $G$. So $|H_i|\le\min(\frac12d_G(i)^2,\,e_G)\le d_G(i)\sqrt{e_G/2}$. Summing, $3|H|=\sum_i|H_i|\le2e_G\sqrt{e_G/2}$. $\square$

**Theorem 1.5.** For every $K\ge1$:
1. $S_2(K)\le\frac12|V|\max_i|H_i|\le\frac12\cdot8K\cdot2K=8K^2$.
2. $S_3(K)\le\frac13\cdot32K\cdot S_2(K)\le\frac{256}3K^3$, and $S_3(K)\le\frac{32}3S_2(2K)^{3/2}$.
3. $N_2(K)\le S_2(2K)\le32K^2$ and $N(K)\le S_3(2K)\le\frac{2048}3K^3<683K^3$.
4. In exponents: $\beta_1=1$, $1\le\beta_2\le2$, and $\beta_2\le\beta_3\le\min(1+\beta_2,\frac32\beta_2)=\frac32\beta_2$.

Proof. 1. $2|H|=\sum_{i\in V}|H_i|$; use Lemma 1.4(a),(b) and Theorem 1.3. 2. The first bound: $3|H|=\sum_{i\in V}|H_i|$ with Lemma 1.4(a),(b). The second: Lemma 1.5a with Lemma 1.4(c), since $(8S_2(2K))^{3/2}=16\sqrt2\,S_2(2K)^{3/2}$. 3. Lemma 1.0. 4. The upper bounds follow from 1 and 2 (and $\frac32\beta_2\le1+\beta_2$ because $\beta_2\le2$). The lower bound $\beta_2\le\beta_3$ is the coordinator's ladder ($g\mapsto g\otimes|1\rangle$). $\square$

Readings.
1. **This is PG$(3)$ with polynomial constants.** [[S34730]] has $N(K)\le72\cdot2^KK^{3K}$ (super-polynomial; [[S34739]] and [[S35211]] call it the proved upper bound). Theorem 1.5.3 is better from $K=3$ on: $18432$ against about $1.8\cdot10^6$. At $K=1,2$ the bounds $26$ and $2502$ of S34730 remain better. The proof iterates no gap argument and does not use the face-flat degree argument of [[S34550]]. It is global: the sieve puts $f$ on $\Lambda_3$; a random product of stabilizer bras with a mod-4 projector pushes $\Lambda_3$ down onto $\Lambda_1$ or $\Lambda_2$ while keeping a constant fraction of the vertices or pairs; and the weighted W law caps $\Lambda_1$.
2. The exponent $3$ is exactly the linear bound. $\binom n3\le N(\chi(D^n_3))$ gives only $\chi(D^n_3)\ge n/16$ or so, and $\binom n2\le N_2(\chi(D^n_2))$ gives $\chi(D^n_2)\ge n/8$. The known $\lfloor n/2\rfloor+1$ ([[S32860]]) is better. The new content is uniformity: one polynomial bound for all cancelling groups, all $n$ and all coefficients.
3. $\beta_3\le\frac32\beta_2$ is the Kruskal–Katona step, and it is tight for complete hypergraphs. Together with the coordinator's $\beta_2\le\beta_3$ it pins $\beta_3$ to $[\beta_2,\frac32\beta_2]$.

### 1.5 Classes with polynomially large cancelling groups (PROVED, S35224)

**Theorem 1.6.** Let $T$ be an $M$-decomposition (in particular a decomposition) of $\delta_{n,3}$, and let $T=G_1\sqcup\dots\sqcup G_m$ be a partition into cancelling groups, for instance its $E$-components ([[S34732]]). Then
$$\binom n3\ \le\ \frac{2048}3\sum_i|G_i|^3,\qquad\text{so}\qquad |T|\ \ge\ \frac{3}{2048}\binom n3\Big/\max_i|G_i|^2 .$$
At layer 2, for a decomposition of $\delta_{n,2}$ partitioned into $E^{(2)}$-cancelling groups: $\binom n2\le32\sum_i|G_i|^2$, and $|T|\ge\binom n2/(32\max_i|G_i|)$.

Proof. Every triple $y$ has $\sum_if_{G_i}(y)=1$, so some $f_{G_i}(y)\ne0$. Group $G_i$ is nonzero on at most $N(|G_i|)\le\frac{2048}3|G_i|^3$ triples (Theorem 1.5.3). Then use $\sum|G_i|^3\le\max|G_i|^2\sum|G_i|$. Layer 2 is the same. $\square$

Consequences (PROVED).
- If every $E$-component has at most $n^{1/2-\epsilon}$ terms, then $|T|\ge c\,n^{2+2\epsilon}$. This is superquadratic for the class. It is a class statement about decompositions of $D^n_3$, so it does not pass to $T^{\otimes m}$ through [[S0623]] unless the transfer preserves the class, which is not checked. It enlarges the growing-$K$ variant of [[S34731]] (groups up to $(\frac13-\epsilon)\log n/\log\log n$) to polynomial group sizes.
- Every decomposition with $|T|\le Cn^2$ has an $E$-component of at least $c\sqrt{n/C}$ terms. More generally $\max_i|G_i|\ge\big(\frac3{2048}\binom n3/|T|\big)^{1/2}$.
- Overlapping groups, as in S34731: if $f=\sum_if_i$ with each $f_i$ a cancelling combination of at most $K$ terms of $T$, and each term is used at most $R$ times, then $|T|\ge\frac{3}{2048}\binom n3/(RK^2)$.
- Layer 2: a decomposition of $\delta_{n,2}$ with $|T|\le Cn$ has an $E^{(2)}$-component with at least $n/(64C)$ terms, a constant fraction of all its terms.

With a hypothetical PG$(\beta)$, $N(K)\le C_0K^\beta$, the same proof gives $|T|\ge\binom n3/(C_0\max|G_i|^{\beta-1})$.

### 1.6 PG$_2$, PG$_3$ below the trivial exponent: reductions and the dense form (PROVED reductions, S35225–S35228, S35231, S35232)

**Question PG$_2$ (OPEN, S35225).** Are there $\beta<2$ and $C$ with $S_2(K)\le CK^\beta$ for all $K$? By Lemma 1.0 this is the same as $N_2(K)\le C'K^\beta$.

**Proposition 1.7 (reduction, PROVED, S35226).** If $S_2(K)\le CK^\beta$ for all $K$, then:
(a) $\chi(D^n_2)\ge(\binom n2/C)^{1/\beta}$, so $\beta<2$ gives [[S1125]];
(b) $N(K)\le S_3(2K)\le\frac{32}3C^{3/2}4^{3\beta/2}K^{3\beta/2}$, so $\beta<2$ gives PG$(\frac32\beta)$ with $\frac32\beta<3$ ([[S34739]]), and $\beta=1$ gives $N(K)=O(K^{3/2})$, the quadratic third layer through [[S34740]].

Proof. (a) $\binom n2\le S_2(\chi(D^n_2))$. (b) Theorem 1.5.2 and Lemma 1.0. $\square$

Remark. Proposition 1.7(b) gives nothing new for $D^n_3$ itself: $\langle1|_n\delta_{n,3}=\delta_{n-1,2}$, so superlinear (resp. quadratic) $\chi(D^n_2)$ already gives superlinear (resp. quadratic) $\chi(D^n_3)$. Its content is the support form, that is, all cancelling groups at once, which is what the goal chain [[S35212]] needs. It cannot reach [[S35211]]: $\beta_2\ge1$ gives at best $\frac32\beta_2\ge\frac32$ (Section 1.7(d)).

**Dense laws.** For $k\in\{2,3\}$ let DL$_k$ be the statement: *there are $\eta,\epsilon,c>0$ such that every vector $g$ supported on $\Lambda_k$ with $|V(g)|=m$ and $|H(g)|\ge m^{k-\eta}$ has $\chi(g)\ge c\,m^{1+\epsilon}$.* DL$_2$ is S35227 and DL$_3$ is S35231 (both OPEN).

**Theorem 1.8 (PROVED, S35228, S35232).** DL$_2$ holds iff PG$_2$ holds. DL$_3$ holds iff PG$(\beta)$ holds for some $\beta<3$ ([[S34739]]).

Proof. Write $c_2=8$ and $c_3=32$, so that $|V(g)|\le c_k\chi(g)$ (Lemma 1.4(b)).
($\Rightarrow$) Let $\chi(g)=K$, $m=|V(g)|\le c_kK$ and $e=|H(g)|$. If $e\ge m^{k-\eta}$, then $K\ge cm^{1+\epsilon}$, so $e\le m^k\le(K/c)^{k/(1+\epsilon)}$. Otherwise $e<m^{k-\eta}\le(c_kK)^{k-\eta}$. So $S_k(K)\le C K^{\max(k/(1+\epsilon),\,k-\eta)}$, an exponent below $k$. For $k=3$, Lemma 1.0 turns this into $N(K)\le S_3(2K)$.
($\Leftarrow$) If $S_k(K)\le CK^\beta$ with $\beta<k$ (for $k=3$, use $S_3\le N$), put $\eta=\frac{k-\beta}2$. A vector with $e\ge m^{k-\eta}$ has $K\ge(m^{k-\eta}/C)^{1/\beta}$, and $\frac{k-\eta}\beta=\frac{k+\beta}{2\beta}>1$. $\square$

By Proposition 1.7(b), DL$_2$ implies DL$_3$. A counterexample to either law is a dense weighted (hyper)graph vector of almost linear rank on $\Theta(K)$ vertices. Special cases of DL$_2$: the unit-weight complete graph (that is [[S1125]]) and $W_m\otimes W_m$ (superlinear $\gamma(m,m)$, the superlinear form of [[S0338]]). Special case of DL$_3$: superlinear $\chi(D^n_3)$ ([[S33281]]). Normalisation (PROVED): restriction $\langle0|_j$ deletes vertex $j$, so in DL$_2$ one may assume minimum degree $\ge|H|/(2|V|)$. Proof: delete vertices of degree $<e/(2m)$ one at a time. This removes fewer than $e/2$ edges, so the induced subvector $g'$ has $e'>e/2$ edges and $m'\ge\sqrt{2e'}\ge m^{1-\eta/2}$ vertices, with $\chi(g')\le\chi(g)$. So the law for the min-degree class with $(\eta,\epsilon)$ gives the full law with $\eta''=\min(\frac\eta2,\frac\epsilon{1+\epsilon})$ (the halving absorbs the factor $\frac12$ in $e'>e/2$ for large $m$; small $m$ go into $c$) and $\epsilon''=(1-\frac{\eta''}2)(1+\epsilon)-1>0$.

### 1.7 Where this stands against the round-52 wall, and against S35211

(a) **Where the ladder is tight (PROVED).** At layer 2 the proof is $2e=\sum_{i\in V}|H_i|$ with $|V|\le8K$ and $|H_i|\le2K$. Each factor is sharp by itself. A perfect matching on $2m$ vertices is $W_m$ after CNOTs, so it has rank $\lceil m/2\rceil$ and $|V|\approx4K$. The star $|1\rangle\otimes W_{2K}$ has a vertex of degree $2K$. Only a dense configuration makes both sharp at once: $|V|=K^{1+o(1)}$ and average degree $K^{1-o(1)}$. The complete graph would do it if $\chi(D^m_2)=O(m)$.

(b) **Thin configurations obey PG$_2$ with $\beta=1$ (PROVED).** If $H(g)$ has a vertex cover of size $c$, then $e\le c\max_i|H_i|\le2cK$. This covers $\psi_{3,b}=W_3\otimes W_b$ and every cell $W_a\otimes W_b$ with $a$ fixed. The round-52 wall ([[S32940]], [[S32805]]) is about these cells: is $\gamma(3,b)\ge(\frac12+\epsilon)b$, or is $\frac12$ the slope? That is a constant-factor question on thin cells. It is invisible to PG$_2$: the bound $e\le2cK$ holds whatever the true slope of $\gamma(3,b)$ is.

So **the argument does not beat the wall; PG$_2$ goes around it.** PG$_2$ implies R2 ([[S32867]]) for $D^n_2$, since it gives superlinear growth outright. But it does so through dense graphs and never through the thin-cell transport [[S32960]]. The price is that DL$_2$ needs a superlinear lower bound for an explicit dense family (unit-weight $K_m$, or $W_m\otimes W_m$). No round has one for any $\Lambda_2$-supported vector. The best is $\lfloor n/2\rfloor+1$ ([[S32860]]), and S32866 (excess unbounded) is open.

(c) **Why the present tools stop at $K^2$ (PROVED remark).** Every bound in 1.2–1.4 is the support of a $\Lambda_1$- or $\Lambda_2$-vector $\Psi g$, where $\Psi$ is a product of stabilizer bras on some qubits followed by Pauli or mod-4 projectors. Such $\Psi g$ lives on the qubits not measured. Apply this to $g=\delta_{m,2}$. Every $\Lambda_1$-image has support $\le m$, so through Theorem 1.3 it certifies at most $\chi\ge m/2$. Every $\Lambda_2$-image is a vector on at most $m$ qubits, so the recursion returns to the same problem. The complete graph therefore satisfies every inequality the method produces with $K=\Theta(m)$, while it has $\binom m2$ edges. A proof of $\beta_2<2$ must either produce lower-layer images on more than $O(K)$ qubits (isometries with ancillas, which no current lemma controls) or use an argument that is not a projection to a lower layer. The projection–separation lemma [[S0031]] is of the second kind but costs one term per step, which is the linear cap recorded on that card.

(d) **The goal S35211 is out of reach of the ladder (PROVED remark).** Theorem 1.5.4 gives $\beta_3\le\frac32\beta_2$, and $\beta_2\ge1$. Anything built from links and pair shadows therefore stops at $\beta_3=\frac32$: the quadratic third layer, not $\beta<\frac32$. Lemma 1.5a is an equality up to constants for complete 3-graphs, whose pair shadow is the complete graph. If $\chi(D^m_2)$ and $\chi(D^m_3)$ are both of order $m^2$ (consistent with everything known), then no inequality between layer-2 and layer-3 support laws beats $\frac32$. Example: for $W_m^{\otimes3}$ (support $m^3$, from the brief), $\beta_2=1$ through Lemma 1.5a gives exactly $\chi(W_m^{\otimes3})\ge cm^2$, while S35211 needs $m^{2+\epsilon}$. A proof of S35211 needs a genuinely three-dimensional gain, for instance
$$S_3(K)\ \le\ C K^{-\epsilon}\,S_2(CK)^{3/2}\qquad(\text{a rank-level improvement of Kruskal–Katona}),$$
together with $\beta_2<1+\frac23\epsilon$. I record this as a remark, not a card: it is not smaller than S35211.

(e) **What the structure of $E$ contributed.** Only Lemma 1.0: on odd (even) flats, $M$ ($M^{(2)}$) is the degree-2 set $e_2=1$, so the sieve is two Clifford terms and the problem becomes the support form. Everything after that is about $\Lambda_k$-supported vectors. I found no further use of $E$. In the support form, $E$ has disappeared: a $\Lambda_3$-vector vanishes on $E$ automatically. So any additional structure must come from the supports $\Lambda_k$ themselves, as in (a)–(d).

## 2 Obstruction

What is proved. Polynomial group lemmas at the trivial exponents: $N_2(K)\le32K^2$ and $N(K)\le\frac{2048}3K^3$ (S35223). They come from the support form (Lemma 1.0), random stabilizer-bra shadows (S35221) and the weighted W law (S35220). Ladder: $\beta_2\le2$ and $\beta_2\le\beta_3\le\frac32\beta_2$ (S35222). Class bound: $\binom n3\le\frac{2048}3\sum|G_i|^3$ (S35224). Layer-2 junk tools: S35229, S35230.

Where it stops. The exponents $2$ and $3$ are exactly the linear lower bounds. Beating them is equivalent to the dense laws DL$_2$ / DL$_3$ (Theorem 1.8). These need a superlinear lower bound on the rank of dense weighted (hyper)graph vectors of $\Theta(K)$ vertices. Their unit-weight special cases are [[S1125]] and superlinear $\chi(D^n_3)$, both open, so no projection-to-lower-layers argument can supply them (1.7(c)). The goal S35211 is beyond the ladder even if $\beta_2=1$ (1.7(d)).

Smallest precise open statements.
- **DL$_3$ (S35231):** there are $\eta,\epsilon,c>0$ such that every vector supported on the weight-3 layer, with $m$ vertices and at least $m^{3-\eta}$ triples in its support, has $\chi\ge cm^{1+\epsilon}$. This is equivalent to PG$(\beta)$ for some $\beta<3$, hence to the superlinear support form at layer 3 (S35232). It is implied by DL$_2$.
- **DL$_2$ (S35227):** the same with pairs and $m^{2-\eta}$ edges. It is equivalent to PG$_2$ (S35228). It gives [[S1125]] and DL$_3$ (S35226), and its unit-weight complete-graph case is S1125. One may assume minimum degree $\ge|H|/(2|V|)$.
- For S35211 itself, nothing smaller than S35211 was found. The ladder needs both $\beta_2$ close to $1$ and a three-dimensional gain over Kruskal–Katona (1.7(d)).

Not done. The constants of S34730 for $K\le2$ ($26$, $2502$) are not improved. LG with polynomial constants ([[S34820]]) is untouched: Theorem 1.5 is cubic in $|G|$, not linear. NORM-BASED arguments were considered (fidelity of $\Lambda_2$-vectors), but they give nothing for exact rank without coefficient control, and none is in the file.

## Hand-back

Line 01 (PG from the structure of $E$). Polynomial group lemmas at the trivial exponent; nothing below it. By hand; no 2-adic arguments, nothing NORM-BASED. Cards are in `cards-01/`: S35220–S35232 used, S35233–S35259 unused.
- PROVED (S35223) **$N(K)\le\frac{2048}3K^3$ and $N_2(K)\le32K^2$ for every $K$.** This replaces the super-polynomial $72\cdot2^KK^{3K}$ of S34730 (better from $K=3$). The route is global, with no gap iteration: support form $N\le S(2K)$, then random stabilizer-bra shadows, then the weighted W law.
- PROVED (S35220) Weighted W law: a weight-1-supported vector with $m$ nonzero entries (any weights) has $\chi\ge\lceil m/2\rceil$, so $S_1(K)=2K$ (via S0031). Possible duplicate of line 04's layer-1 card.
- PROVED (S35221) Shadows: a rank-$K$ vector on $\Lambda_2$ has $\le8K$ vertices. On $\Lambda_3$: $\le32K$ vertices, pair shadow $\le8S_2(2K)$, links $\le S_2(K)$, codegrees $\le2K$. Method: $\bigotimes_R(\langle0|+\omega_j\langle1|)$ with random $L/R$, mod-4 projectors to keep one $L$-weight, Schwartz–Zippel over $\{0,\pm1,\pm i\}$.
- PROVED (S35222) $S_2(K)\le8K^2$, $S_3(K)\le\frac{256}3K^3$, $S_3(K)\le\frac{32}3S_2(2K)^{3/2}$ (Kruskal–Katona). So $\beta_1=1$, $\beta_2\le2$, and $\beta_2\le\beta_3\le\frac32\beta_2$.
- PROVED (S35224) Partitions into cancelling groups ($E$-components) satisfy $\binom n3\le\frac{2048}3\sum|G_i|^3$. Components of $\le n^{1/2-\epsilon}$ terms force $|T|\ge cn^{2+2\epsilon}$ (S34731 had $\log n/\log\log n$). $|T|\le Cn^2$ forces a component of size $\Omega(\sqrt{n/C})$. Layer 2: $\binom n2\le32\sum|G_i|^2$.
- PROVED (S35229, S35230) Layer-2 tools. Junk above a covered pair is $\ge2^{d-4}-1$; junk-free covering terms have $d\le4$ and cover $\le11$ pairs. Junk budget: $\binom n2\le\frac{|T|}2(\log_2(1+B/|T|)+6)^2$. $E^{(2)}$-components are cancelling groups. The layer-2 group lemma is superseded by $N_2\le32K^2$.
- OPEN (S35225) PG$_2$: $S_2(K)\le CK^\beta$ with $\beta<2$? Reduction (S35226, PROVED): it gives S1125 ($\chi(D^n_2)\ge cn^{2/\beta}$) and $N(K)=O(K^{3\beta/2})$, which is S34739 with exponent $<3$. $\beta=1$ gives $N=O(K^{3/2})$ (quadratic third layer), not S35211.
- OPEN (S35227) DL$_2$: weighted graph vectors with $m$ vertices and $\ge m^{2-\eta}$ edges have $\chi\ge cm^{1+\epsilon}$? It is equivalent to PG$_2$ (S35228, PROVED), and its unit-weight $K_m$ case is S1125. OPEN (S35231) DL$_3$, the same for triples, is equivalent to PG below 3 (S35232, PROVED) and is implied by DL$_2$. Smallest statement found for the superlinear third-layer support form.
- Wall (1.7). The argument does not beat S32940; PG$_2$ goes around it. Thin cells (bounded vertex cover, e.g. $W_3\otimes W_b$) satisfy $\beta=1$ automatically. Only dense graphs on $\Theta(K)$ vertices with degrees $\Theta(K)$ can violate PG$_2$, and that requires a superlinear rank bound for an explicit dense family, which no round has. Every tool here is a projection to a lower layer on $\le m$ qubits, and $K_m$ satisfies all of them at rank $\Theta(m)$.
- Goal (1.7(d)). The ladder cannot reach S35211: $\beta_3\le\frac32\beta_2$ with $\beta_2\ge1$ stops at $\frac32$, and Kruskal–Katona is tight on complete 3-graphs. S35211 needs a genuinely three-dimensional gain. Nothing smaller than S35211 was found. The structure of $E$ is used only through the sieve; in the support form $E$ disappears.
