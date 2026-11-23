# Line 04: the support form at every layer, the ladder, the layer-1 rung, transfers

Status: DONE. Support form verified at every layer (two-sided $E^{(k)}=M^{(k)}\setminus\Lambda_k$; the brief's one-sided set agrees for $k\le3$). Ladder verified; reductions R1-R4 proved (S35211 $\Rightarrow$ S1125 through $\chi(D^n_2)\ge n^{4/3+\epsilon}$). Layer 1 exact: $S_1(K)=2K$, $N_1(K)=4K$ (weighted W, already in the W paper and Lean). New: the projection-separation rung $S_k(K)\le(k+1)K(K+1)\cdots(K+k-1)$ at every layer, hence **$N(K)\le96K^3$**, a polynomial group lemma at the boundary exponent $\beta=3$ (replacing $72\cdot2^KK^{3K}$ of S34730), and the class result: cancelling groups of at most $n^{1/2-\epsilon}$ terms force $|T|\ge n^{2+2\epsilon}/600$. Transfers: every generic upward transfer loses exactly one power of $K$; a gain needs an activity hypothesis (AH, OPEN). Nothing NORM-BASED, no 2-adic arguments. Ids S35340-S35358 used, S35359-S35379 free.

## 0 Inputs read

- `00-brief.md` (objects, support form, ladder, rules, lines).
- Round 52: `68-bounded-E-multiplicity.md` lines 1-90 ((N1), (N2), Lemma 1.3, Theorem 1.4 and variants); `74-pg-goal-chain.md` Sections 1-2.
- Cards: S34739, S34740, S35211, S35212, S34132, S1125, S0338, S0622, S0623, S33281, S0030, S0031, `ledger/TEMPLATE.md`; INDEX rows S0001-S0064.
- `lean/Dicke/W/Lower.lean` header: the **weighted** W bound ($\chi(\zeta|0\rangle+\sum_i\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for all $\alpha_i\ne0$) is already proved there (`w_weighted_lower`) and in `writeup/wstate/main.tex` (Equation (W-weighted)). So item (3) is known; Section 1.5 gives the proof in the form needed here and the consequence $S_1(K)=2K$.

Conventions. $\Lambda_w$, $|x|$, $e_i$ the weight-one points, $\mathrm{supp}$, $\chi$ as in the brief and [[S0001]]. $\Lambda_{\le k}=\Lambda_0\cup\dots\cup\Lambda_k$. For a set $J$ of coordinates, $\langle0|_J$ fixes all of them to $0$ (a product of one-qubit projections). Standard facts used throughout (all in [[S0031]] and its proof): (F1) a Pauli projector $\frac12(1\pm P)$ and a one-qubit projection $\langle b|_j$ send a stabilizer state to a stabilizer state or to $0$, so neither increases $\chi$; (F2) a stabilizer state that is not a computational-basis point (up to scalar) has a stabilizer element $P=\omega X^uZ^v$ with $u\ne0$ (the $X$-parts of its stabilizer group form the direction space of its support flat), and $\frac12(1-P)$ kills it; (F3) $(P\psi)(y)=\omega(-1)^{v\cdot(y\oplus u)}\psi(y\oplus u)$.

## 1 Claims

### 1.1 Definitions (support form at layer k)

For $k\ge0$ put $M^{(k)}=\{x:|x|\equiv k\ (4)\}$, $P^{(k)}=\{x:|x|\equiv k\ (2)\}$ (the parity class of $k$), and
$$E^{(k)}=M^{(k)}\setminus\Lambda_k .$$
For $k\le3$ this is the brief's set $\Lambda_{k+4}\cup\Lambda_{k+8}\cup\cdots$ (no weight $\equiv k$ lies below $k$); for $k\ge4$ it also contains $\Lambda_{k-4},\Lambda_{k-8},\dots$. Write $E^{(k)}_+=\{|x|\equiv k\ (4),\ |x|\ge k+4\}$ for the brief's one-sided set; $E^{(k)}_+=E^{(k)}$ for $k\le3$. Then, with suprema over all $n$ (values in $\mathbb N\cup\{\infty\}$ a priori; finite by Theorem 1.3):

- $S_k(K)$: the largest $|\mathrm{supp}\,g|$ of a nonzero $g\in\mathbb C^{2^n}$ supported in $\Lambda_k$ with $\chi(g)\le K$ (arbitrary coefficients).
- $T_k(K)$: the largest $|\mathrm{supp}\,h\cap\Lambda_k|$ of an $h$ supported in $\Lambda_{\le k}$ with $\chi(h)\le K$ (the *top-layer support*).
- $N_k(K)$: the largest $|\{y\in\Lambda_k:f(y)\ne0\}|$ over combinations $f$ of at most $K$ stabilizer states vanishing on $E^{(k)}$; $N^+_k(K)$ the same with $E^{(k)}_+$. So $N_3=N$ of [[S34739]] and $N^+_k=N_k$ for $k\le3$.
- Growth exponents $\beta_k=\limsup_{K\to\infty}\log S_k(K)/\log K$, and PG$_k(\beta)$: $S_k(K)\le CK^\beta$ for all $K\ge1$. Equivalently: every $g$ supported on $\Lambda_k$ has $\chi(g)\ge(|\mathrm{supp}\,g|/C)^{1/\beta}$.

All four functions are nondecreasing in $K$, and $S_k\le T_k$ (a vector on $\Lambda_k$ is on $\Lambda_{\le k}$ with top support its support).

### 1.2 Support form: $S_k(K)\le N_k(K)\le S_k(2K)$ (PROVED)

**Sieve identity.** For $x\in P^{(k)}$, $|x|-k\in\{0,2\}\bmod4$, so $i^{|x|-k}=\pm1$ and $\mathbf 1_{M^{(k)}}(x)=\frac12(1+i^{-k}i^{|x|})$. With $S=\mathrm{diag}(1,i)$, $S^{\otimes n}|x\rangle=i^{|x|}|x\rangle$, so for every $s$ supported in $P^{(k)}$
$$s\,\mathbf 1_{M^{(k)}}=\tfrac12\big(s+i^{-k}S^{\otimes n}s\big):\qquad k\equiv0:\ \tfrac12(s+S^{\otimes n}s),\ \ k\equiv1:\ \tfrac12(s-iS^{\otimes n}s),\ \ k\equiv2:\ \tfrac12(s-S^{\otimes n}s),\ \ k\equiv3:\ \tfrac12(s+iS^{\otimes n}s).$$
($k\equiv3$ is (N2) of line 68, $k\equiv2$ the brief's layer-2 sieve.) The parity projector $\Pi^{(k)}=\frac12(1+(-1)^kZ^{\otimes n})$ multiplies by $\mathbf 1_{P^{(k)}}$; it is a Pauli projector, so by (F1) $\Pi^{(k)}s$ is a stabilizer state or $0$, and so is $S^{\otimes n}\Pi^{(k)}s$ ($S$ is Clifford).

**Theorem 1.1 (support form at layer $k$).** For all $k\ge0$, $K\ge1$:
(a) $S_k(K)\le N_k(K)\le S_k(2K)$;
(b) $N_k(K)\le N^+_k(K)\le T_k(2K)$;
(c) for $k\le3$: $T_k(K)\le S_k(2K)$, hence all of $S_k,T_k,N_k,N_k^+$ lie between $S_k(K)$ and $S_k(4K)$.

Proof. Let $f=\sum_{s\in G}c_ss$, $|G|\le K$, and put
$$g=\sum_{s\in G}\tfrac{c_s}2\big(\Pi^{(k)}s+i^{-k}S^{\otimes n}\Pi^{(k)}s\big)=f\cdot\mathbf 1_{P^{(k)}}\mathbf 1_{M^{(k)}}=f\cdot\mathbf 1_{M^{(k)}}\qquad(M^{(k)}\subseteq P^{(k)}),$$
a combination of at most $2K$ stabilizer states, so $\chi(g)\le2K$; $g=f$ on $M^{(k)}$ and $g=0$ off $M^{(k)}$. In particular $g=f$ on $\Lambda_k\subseteq M^{(k)}$.
(a) If $f$ vanishes on $E^{(k)}$, then $g$ vanishes on $E^{(k)}$ and off $M^{(k)}$, i.e. $\mathrm{supp}\,g\subseteq\Lambda_k$, and $\mathrm{supp}\,g=\{y\in\Lambda_k:f(y)\ne0\}$. If this set is nonempty, $g\ne0$ and its size is $\le S_k(2K)$. Conversely, a nonzero $g$ supported in $\Lambda_k$ with $\chi(g)\le K$ is, through any decomposition, a combination of at most $K$ stabilizer states vanishing off $\Lambda_k$, so on $E^{(k)}$, and nonzero at exactly $|\mathrm{supp}\,g|$ points of $\Lambda_k$. So $S_k(K)\le N_k(K)$.
(b) $E^{(k)}_+\subseteq E^{(k)}$ gives the first inequality. If $f$ vanishes on $E^{(k)}_+$, then $g$ is supported in $M^{(k)}\setminus E^{(k)}_+\subseteq\Lambda_{\le k}$ and equals $f$ on $\Lambda_k$, so the count is $|\mathrm{supp}\,g\cap\Lambda_k|\le T_k(2K)$.
(c) For $h$ supported in $\Lambda_{\le k}$ with $\chi(h)\le K$, the same $g=h\mathbf 1_{M^{(k)}}$ has $\chi(g)\le2K$ and is supported in $\Lambda_{\le k}\cap M^{(k)}=\Lambda_k$ (for $k\le3$ no weight $\equiv k\ (4)$ lies in $[0,k)$), with $g=h$ on $\Lambda_k$. $\square$

**Corollary 1.2.** The growth exponents of $S_k$ and $N_k$ coincide at every layer, and for $k\le3$ also those of $T_k,N^+_k$. PG$(\beta)$ of [[S34739]] (for $N=N_3$) is equivalent to PG$_3(\beta)$ (for $S_3$), with $C$ changed by a factor $\le2^\beta$; so [[S35211]] holds iff every $g$ supported on $\Lambda_3$ has $\chi(g)\ge c|\mathrm{supp}\,g|^{1/\beta}$ for some $\beta<\frac32$, $c>0$. (PROVED)

Remark ($k\ge4$, the mod-4 wall in this language). For $k\ge4$ the comparison $T_k(K)\le S_k(CK)$ would need to separate $\Lambda_k$ from $\Lambda_{k-4}$ at bounded cost; stabilizer phases see only $|x|\bmod4$ ([[S34132]]), so the sieve cannot do it, and I leave it OPEN. Nothing below needs it: the Dicke reductions use $S_k$ directly ($\delta_{n,k}$ is supported on $\Lambda_k$), and the bounds of Section 1.4 are stated for $T_k\ge S_k$.

### 1.3 The ladder

**Theorem 1.3 (projection-separation rung: $T_k(K)\le(k+1)K(K+1)\cdots(K+k-1)$).** For all $k\ge1$, $K\ge0$,
$$S_k(K)\le T_k(K)\le B_k(K):=(k+1)!\binom{K+k-1}{k}=(k+1)\,K(K+1)\cdots(K+k-1).$$
So $T_1(K)\le2K$, $T_2(K)\le3K(K+1)$, $T_3(K)\le4K(K+1)(K+2)$; every $h$ supported in $\Lambda_{\le k}$ has $\chi(h)\ge\big(|\mathrm{supp}\,h\cap\Lambda_k|/(k+1)\big)^{1/k}-k+1$; and $\beta_k\le k$. (PROVED)

Proof. Put $T_0\equiv1$ ($\Lambda_0$ is one point) and $T_k(0)=0$. Let $h\ne0$ be supported in $\Lambda_{\le k}$, $K=\chi(h)$, $h=\sum_{t=1}^Kc_ts_t$, $\mu(h)=|\mathrm{supp}\,h\cap\Lambda_k|$, and for a coordinate $j$ let $\deg(j)=|\{y\in\mathrm{supp}\,h\cap\Lambda_k:y_j=1\}|$.

*Degrees.* $\langle1|_jh$ is supported in $\Lambda_{\le k-1}$ on the other $n-1$ coordinates, and its weight-$(k-1)$ support is exactly the set of top points through $j$ with $j$ deleted (lower points through $j$ drop below $k-1$). By (F1) $\chi(\langle1|_jh)\le K$. So $\deg(j)\le T_{k-1}(K)$.

*Branch 1.* If every $s_t$ is a basis point up to scalar, $\mu(h)\le|\mathrm{supp}\,h|\le K$.

*Branch 2.* Otherwise some $s_1$ is not a point; by (F2) pick $P=\omega X^uZ^v$, $u\ne0$, with $\Pi=\frac12(1-P)$ killing $s_1$. Then $\chi(\Pi h)\le K-1$ by (F1). By (F3), $(\Pi h)(y)=\frac12\big(h(y)-\omega(-1)^{v\cdot(y\oplus u)}h(y\oplus u)\big)$. Let $J=\mathrm{supp}\,u$ and choose $J'\subseteq J$: $J'=J$ if $|J|\le k$, and any $k+1$ elements of $J$ if $|J|\ge k+1$. Put $h'=\langle0|_{J'}\Pi h$ (on $n-|J'|$ coordinates), so $\chi(h')\le K-1$. For $y$ with $y_{J'}=0$, the shifted value $h(y\oplus u)$ is nonzero only if $y\oplus u\in\mathrm{supp}\,h$, a point of weight $\le k$ with ones on all of $J'$. If $|J'|=k+1$ there is no such point. If $J'=J$, $|J|\le k$, then $|y|=|y\oplus u|-|J|\le k-1$. In both cases $h'$ is supported in $\Lambda_{\le k}$, and its weight-$k$ part is $\frac12h$ restricted to the top points of $h$ avoiding $J'$. Hence
$$\mu(h')\ \ge\ \mu(h)-\sum_{j\in J'}\deg(j)\ \ge\ \mu(h)-(k+1)\,T_{k-1}(K),$$
and $\mu(h')\le T_k(K-1)$ (also if $h'=0$).

So $T_k(K)\le\max\big(K,\ T_k(K-1)+(k+1)T_{k-1}(K)\big)$. Induction on $k$, then on $K$: $B_k(K)-B_k(K-1)=(k+1)!\binom{K+k-2}{k-1}=(k+1)B_{k-1}(K)$ (Pascal), $B_0\equiv1$, $B_k(0)=0$, and $B_k(K)\ge(k+1)K\ge K$ for $k,K\ge1$; so $B_k$ satisfies the recursion with equality in the second branch and dominates the first. The lower bound on $\chi(h)$ follows from $\mu\le(k+1)(K+k-1)^k$. $\square$

For $k=1$ this is the weighted W bound (Section 1.5), sharp. For general $k$ it is the projection-separation argument of [[S0030]] with the top-layer support as potential: each killed term costs the stars of at most $k+1$ coordinates.

**Corollary 1.4 (PG at the boundary exponent $\beta=3$; polynomial group lemma).** $N(K)\le T_3(2K)\le B_3(2K)=16K(K+1)(2K+1)\le96K^3$ for all $K\ge1$. (PROVED: Theorem 1.1(a) or (b) and Theorem 1.3.)

This replaces the super-polynomial $N(K)\le72\cdot2^KK^{3K}$ of [[S34730]] for every $K\ge2$ ($N(2)\le480$ against $2502$); [[S34730]] stays better at $K=1$ ($26$ against $96$). It is exactly the boundary of [[S34739]] (which asks $\beta<3$), and through [[S34740]] it reproves only a linear bound, $\chi(D^n_3)\ge(\binom n3/96)^{1/3}$, weaker than [[S33280]]. Its new content is for classes:

**Corollary 1.5 (cancelling groups of size $n^{1/2-\epsilon}$ force superquadratic size).** Let $T$ be an $M$-decomposition (in particular a decomposition) of $\delta_{n,3}$ that splits as $T=G_1\sqcup\dots\sqcup G_m$ with every $f_{G_i}=\sum_{s\in G_i}c_ss$ vanishing on $E$ (class (c) of line 68). Then $\binom n3\le96\sum_i|G_i|^3$; if every $|G_i|\le K$, then $|T|\ge\binom n3/(96K^2)$. So groups of at most $n^{1/2-\epsilon}$ terms give $|T|\ge n^{2+2\epsilon}/600$ for large $n$. (PROVED)

Proof. Each triple $y$ has $\sum_if_{G_i}(y)=1$, so some $f_{G_i}(y)\ne0$; hence $\binom n3\le\sum_iN(|G_i|)\le96\sum_i|G_i|^3\le96K^2\sum_i|G_i|=96K^2|T|$. $\square$

Compare the growing-$K$ variant of line 68 (after Theorem 1.4 there), which reached $K\lesssim(\frac13-\epsilon)\log n/\log\log n$. The overlapping-groups variant improves the same way: $|T|\ge\binom n3/(96RK^2)$.

**Proposition 1.6 (the ladder).** For all $k\ge1$, $0\le j\le k$, $K,K_1,K_2\ge1$ (PROVED):
1. $S_k(K)\le S_{k+1}(K)$ and $T_k(K)\le T_{k+1}(K)$.
2. $S_k(K_1K_2)\ge S_j(K_1)\,S_{k-j}(K_2)$ (with $S_0\equiv1$).
3. $S_1(K)=2K$ (Section 1.5).
4. $1=\beta_1\le\beta_2\le\beta_3\le\cdots$ and $\beta_k\le k$.
5. $\binom nk\le S_k(\chi(D^n_k))$ for $0\le k\le n$.

Proof. 1. $g\mapsto g\otimes|1\rangle$ maps $\Lambda_k$-supported (resp. $\Lambda_{\le k}$-supported) vectors on $n$ qubits to $\Lambda_{k+1}$- (resp. $\Lambda_{\le k+1}$-) supported ones on $n+1$ qubits, keeps the (top) support size and does not increase $\chi$ (tensor each term with $|1\rangle$). 2. If $g_1$ on $n_1$ qubits is supported on $\Lambda_j$ and $g_2$ on $n_2$ qubits on $\Lambda_{k-j}$, then $g_1\otimes g_2$ is supported on $\Lambda_k$ of $n_1+n_2$ qubits, $|\mathrm{supp}|$ multiplies and $\chi(g_1\otimes g_2)\le\chi(g_1)\chi(g_2)$. 4. From 1, 3 and Theorem 1.3. 5. $\delta_{n,k}$ is supported on $\Lambda_k$ with support $\binom nk$, and $\chi(D^n_k)=\chi(\delta_{n,k})$. $\square$

Reading of 2. Products never raise an exponent: if $S_j\le CK^a$ and $S_{k-j}\le CK^b$, then $S_j(K_1)S_{k-j}(K_2)\le C^2(K_1K_2)^{\max(a,b)}$, so products certify only $\beta_k\ge\max(\beta_j,\beta_{k-j})$, which 1 already gives. They matter for constants and as test vectors: $W_a\otimes W_b\otimes W_c$ shows $S_3(\lceil\frac a2\rceil\lceil\frac b2\rceil\lceil\frac c2\rceil)\ge abc$, and PG$_3$ below $\frac32$ needs $\chi(W_m^{\otimes3})\ge cm^{2+\epsilon}$ (brief). Lower bounds $\beta_k>1$ need genuinely non-product vectors (line 02): a construction $\chi(D^n_k)\le Cn^{a}$ gives $\beta_k\ge k/a$ by item 5.

### 1.4 Group function to rank, and the reductions (all PROVED)

**Proposition 1.7 (layer analogue of [[S34740]]).** If $N_k(K)\le CK^\beta$ for all $K$ (equivalently, up to $C\mapsto2^\beta C$, $S_k(K)\le CK^\beta$), then $\chi(D^n_k)\ge(\binom nk/C)^{1/\beta}$ for all $n\ge k$. Proof: Proposition 1.6.5 and $S_k\le N_k$ (Theorem 1.1(a)). $\square$ (The $N_k$-form is the one used in practice: an optimal decomposition of $\delta_{n,k}$ is one combination vanishing on $E^{(k)}$ and nonzero on all of $\Lambda_k$.)

**R1 ([[S35211]] implies [[S1125]], through $\chi(D^n_2)\ge n^{4/3+\epsilon}$).** Assume $N(K)\le C_0K^\beta$ with $\beta<\frac32$. Then $S_2(K)\le S_3(K)\le N(K)\le C_0K^\beta$ (Proposition 1.6.1, Theorem 1.1(a)), so PG$_2(\beta)$ holds with the same $\beta$, and Proposition 1.7 at $k=2$ gives $\chi(D^n_2)\ge(\binom n2/C_0)^{1/\beta}\ge(n^2/3C_0)^{1/\beta}$ for $n\ge3$. Since $\frac2\beta>\frac43$: for every $\epsilon<\frac2\beta-\frac43$, $\chi(D^n_2)\ge n^{4/3+\epsilon}$ for all large $n$; in particular [[S1125]] holds with any $\epsilon'<\frac2\beta-1$. $\square$

Contrapositive (no separate card; the ledger has no "refutes" field): a family with $\chi(D^n_2)\le Cn^{4/3}$ for infinitely many $n$ refutes [[S35211]]. More strongly, $\chi(D^n_2)\le Cn$ for infinitely many $n$ gives $S_2(Cn)\ge\binom n2$, so $\beta_3\ge\beta_2\ge2$ and $N(K)\ge S_3(K)\ge S_2(K)\ge K^2/(3C^2)$ along $K=Cn$: it refutes PG$_3(\beta)$ for every $\beta<2$ (not [[S34739]], which allows $\beta<3$).

**R2 (PG$_2$ implies [[S1125]]).** If $S_2(K)\le CK^\beta$ (or $N_2(K)\le CK^\beta$) with $\beta<2$, then $\chi(D^n_2)\ge(n^2/3C)^{1/\beta}$, and $\frac2\beta>1$. $\square$

**R3 (linear layer-2 support implies [[S0338]]).** If $S_2(K)\le CK$ (or $N_2(K)\le CK$), then $\chi(D^n_2)\ge\binom n2/C=\Omega(n^2)$. $\square$

**R4 (PG$_k$ below $\frac k2$ implies [[S0622]], hence the goal).** If for some $k\ge3$, $S_k(K)\le CK^\beta$ (or $N_k(K)\le CK^\beta$) with $\beta<\frac k2$, then $\chi(D^n_k)\ge(\binom nk/C)^{1/\beta}\ge\big(n^k/(k^kC)\big)^{1/\beta}$ ($\binom nk\ge(n/k)^k$), and $\frac k\beta>2$; so $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<\frac k\beta-2$ and large $n$, which is [[S0622]]; [[S0623]] then gives [[S0023]]. At $k=3$ this is [[S35212]] by Corollary 1.2. $\square$

Readings (PROVED, from the above).
1. *Thresholds relative to the trivial rung.* Theorem 1.3 gives $\beta_k\le k$ (linear $\chi(D^n_k)$). The goal through layer $k$ needs $\beta_k<\frac k2$, i.e. **half** the projection-separation exponent, at every layer; $S1125$ needs $\beta_2<2$, any saving at all at layer 2.
2. *Which rungs pass through [[S1125]].* By monotonicity, PG$_k(\beta)$ at any $k\ge2$ implies PG$_2(\beta)$, hence $\chi(D^n_2)\ge cn^{2/\beta}$. With $\beta<\frac k2$ this is $n^{4/k+\epsilon}$: superlinear exactly when $k\le4$. So every proof of the goal through PG$_3$ (in particular [[S35211]], which gives $n^{4/3+\epsilon}$) or PG$_4$ first proves S1125. A proof through PG$_k$, $k\ge5$, with $2\le\beta<\frac k2$ need not, and is consistent with $\chi(D^n_2)=O(n)$. This is the one place where the ladder makes higher layers look easier: the target exponent grows like $\frac k2$, while no construction is known to push $\beta_k$ above $1$, and products cannot (Proposition 1.6, Reading of 2).
3. Conversely, an upper bound $\chi(D^n_2)\le Cn^a$ refutes PG$_k(\beta)$ for all $k\ge2$ and $\beta<\frac2a$; for the goal thresholds this bites only at $k\le4$ ($a<\frac4k$).

### 1.5 Layer 1: $S_1(K)=T_1(K)=2K$ and $N_1(K)=4K$ (PROVED)

**Theorem 1.8 (weighted W, the base rung).** Let $h=c_0|0^n\rangle+\sum_{i\in A}a_i|e_i\rangle$ with all $a_i\ne0$ and $c_0\in\mathbb C$ arbitrary. Then $\chi(h)\ge\lceil|A|/2\rceil$, with equality for $W_m$ ([[S0030]]). Hence $S_1(K)=T_1(K)=2K$ and $\beta_1=1$: **every $g$ supported on the weight-one layer, with arbitrary nonzero coefficients, has $\chi(g)\ge\frac12|\mathrm{supp}\,g|$**, and the constant $\frac12$ is sharp.

This is the weighted form already in `writeup/wstate/main.tex` (Equation (W-weighted)) and in Lean (`lean/Dicke/W/Lower.lean`, `w_weighted_lower`, the family `WLike`). For the record, the proof is Theorem 1.3 at $k=1$; spelled out: in Branch 2 the adversary's $u\ne0$ gives $J'$ with $|J'|\le2$ ($J'=J$ if $|u|=1$; two coordinates of $J$ if $|u|\ge2$), and $\langle0|_{J'}\Pi h$ is again of the form $c_0'|0\rangle+\frac12\sum_{i\in A\setminus J'}a_i|e_i\rangle$: for $|u|=1$, $u=e_j$, the only shifted contribution with $y_j=0$ is at $y=0$; for $|u|\ge2$ no point $e_i$ or $0$ has ones on two coordinates of $J'$. So $r_m:=\min\chi$ over the family with $|A|=m$ satisfies $r_m\ge\min(m,1+r_{m-2})$ ($r$ is nondecreasing in $m$ by $\langle0|_j$), $r_0\ge0$, $r_1=1$, giving $r_m\ge\lceil m/2\rceil$. Upper bound $S_1(K)\ge2K$: $W_{2K}$. $\square$

Restricting first to $A$ (fix the coordinates outside $A$ to $0$, which keeps $h$ and does not raise $\chi$) shows that $n$ plays no role. The coefficient pattern plays none either: the argument never divides by a coefficient, it only uses which points are nonzero after each projection. That is why the base rung holds for arbitrary coefficients and not just for $W_n$.

**Proposition 1.9 (the factor $2$ of the support form is sharp at layer 1).** $N_1(K)=4K$. Proof. Upper: $N_1(K)\le S_1(2K)=4K$ (Theorem 1.1(a)). Lower: on $4K$ qubits in $K$ blocks of $4$, let $o_b$ be the uniform superposition of the odd-weight strings of block $b$ (zeros elsewhere), a stabilizer state ($\frac12(1-Z^{\otimes4})|{+}\rangle^{\otimes4}$ on the block). Every point of $\sum_bo_b$ is supported in one block and has weight $1$ or $3$, so the sum vanishes on $E^{(1)}=\Lambda_5\cup\Lambda_9\cup\cdots$, and it is nonzero at all $4K$ weight-one points. $\square$

So at layer 1 everything is exact: $S_1=T_1=2K$, $N_1=4K$, and the stabilizer rank of a weight-one vector is half its support, whatever the coefficients.

### 1.6 Transfers between layers

Throughout, $g$ is supported in $\Lambda_{\le k+1}$, $K=\chi(g)$, $H=\mathrm{supp}\,g\cap\Lambda_{k+1}$ viewed as a $(k+1)$-uniform hypergraph on the coordinates, $\deg(j)$ its degrees, $\nu(H)$ its matching number, $\tau(H)$ its vertex-cover number.

**Proposition 1.10 (upward transfer, cover form; PROVED).** $\nu(H)\le(k+2)K$, $\tau(H)\le(k+1)\nu(H)$, and
$$|H|\ \le\ \sum_{j\in C}\deg(j)\ \le\ (k+1)(k+2)\,K\cdot T_k(K)\qquad(C\text{ a minimum cover}).$$
So the exponent of $T_{k+1}$ is at most that of $T_k$ plus one, as in Theorem 1.3.

Proof. Fix a matching $\mathcal M\subseteq H$ and run the recursion of Theorem 1.3 at layer $k+1$ with potential $\mu_{\mathcal M}=$ number of edges of $\mathcal M$ still in the top support. Branch 1 gives $K\ge|\mathrm{supp}\,g|\ge|\mathcal M|$. In Branch 2 the top part of $h'$ is $\frac12h$ on the top points avoiding $J'$, $|J'|\le k+2$, and each coordinate lies in at most one edge of $\mathcal M$, so $\mu_{\mathcal M}$ drops by at most $k+2$ while $\chi$ drops by at least $1$. Hence $|\mathcal M|\le(k+2)K$ (induction on $K$, as in Theorem 1.3). The vertices of a maximal matching cover $H$, so $\tau\le(k+1)\nu$. Finally $\deg(j)\le T_k(K)$ (the degree step of Theorem 1.3). $\square$

Both factors are separately sharp up to constants. *Matching vectors* $\sum_{b=1}^m|1^{k+1}\rangle_{B_b}$ on disjoint blocks: CNOTs inside each block map $1^{k+1}\mapsto10^k$ and fix $0^{k+1}$, so the vector is Clifford-equivalent to $W_m\otimes|0\rangle$ and has $\chi=\lceil m/2\rceil$, while $\nu=\tau=m$. *Stars* $W_{2K}\otimes|1^k\rangle$: $\chi=K$, one coordinate of degree $2K=T_1(K)$ (and $W_{2K}\otimes g_k$-type stars for higher degree). A gain in the exponent is therefore exactly a **trade-off**: a large cover forces small degrees. That is a restatement of $\beta_{k+1}<\beta_k+1$, not a route to it, unless it is paid for by structure of the decomposition. The natural structural quantity is the activity.

**Proposition 1.11 (activity form; PROVED).** Let $g=\sum_{s\in T}c_ss$ be any decomposition ($|T|=L$, not necessarily optimal), $C$ a cover of $H$, and $K_j=|\{s\in T:\langle1|_js\ne0\}|$ (the terms whose flat meets $\{x_j=1\}$). Then $|H|\le\sum_{j\in C}T_k(K_j)$. If $T_k(K)\le c_kK^b$ with $b\ge1$, then
$$|H|\ \le\ c_k\,L^{b-1}\sum_{j\in C}K_j\ =\ c_k\,\bar a\,L^{b},\qquad\bar a=\frac1L\sum_{j\in C}K_j=\frac1L\sum_{s\in T}|\mathrm{act}(s)\cap C| .$$
Proof. $\langle1|_jg=\sum_{s:\langle1|_js\ne0}c_s\langle1|_js$ has $\chi\le K_j$, and $\deg(j)$ is its top support; $K_j^b\le L^{b-1}K_j$. $\square$

So the exponent transfers with loss $\log_L\bar a$: **an induction step from layer $k$ to layer $k+1$ with gain needs decompositions of size $L\le K^{1+o(1)}$ whose terms meet, on average, at most $K^\gamma$ coordinates of a cover, $\gamma<1$.** The trivial bound is $\bar a\le|C|\le(k+1)(k+2)K$, i.e. $\gamma=1$, which is Proposition 1.10 again. Local terms (bounded activity) give $\gamma=0$ and no loss at all; the cost of the induction is carried entirely by terms whose flats spread over many cover coordinates. Activity is at least the dimension of the flat restricted to $C$, so a bounded-activity normal form is a strengthening (on cover coordinates) of the low-dimension normal form of line 03, and the mod-4 sieve terms $\mathbf 1_P$, $i^{|x|}\mathbf 1_P$ of [[S34132]], active on every coordinate, are the model of what it must exclude in bulk.

**Proposition 1.12 (the two generic transfers are capped; PROVED).**
(a) *Coordinate-deletion certificates.* Call a *deletion certificate* any lower bound obtained by the recursion of Theorem 1.3 with an arbitrary potential depending only on the top-layer support, in which the adversary may choose any $u\ne0$ at each step (the certificate may not use which $u$ occur in an actual decomposition). For $D^n_k$ such a certificate is at most $n-k+1$.
(b) *Single-slice transfer.* The inter-layer inequality $\chi(D^n_{k+1})\ge\chi(D^{n-1}_k)$ (slice $\langle1|_n$) gives at layer $k+1$ at most what is true at layer $k$: through it, the best conceivable layer-2 result [[S0338]] yields only $\chi(D^n_3)=\Omega(n^2)$, which is the boundary $\beta=\frac32$ of [[S35211]] and never [[S0622]]; and since $\chi(D^{n-1}_2)\le\binom{n-1}2$ (trivially, by its points), no bound beyond quadratic for $\chi(D^n_3)$ can pass through this slice.
Proof. (a) (Potentials vanish when the top layer is empty, as $\mu$ does.) Let the adversary always choose $u=e_j$ with $j$ a coordinate still carrying top points. Then $J'=\{j\}$, and the top part of $h'$ is $\frac12D^{n'-1}_k$ on the remaining $n'-1$ coordinates (the top points avoiding $j$). After $n-k+1$ steps the top support is empty, and the certificate has added at most one unit per step. (b) is immediate from the stated values. $\square$

So the deletion method is linear on Dicke states at every layer (the known cap of [[S0031]], "one term per step"), and in support language: deletion certificates prove at most $\beta_k\le k$, which is Theorem 1.3. Averaging over coordinates adds nothing by itself: $\sum_j\deg(j)=(k+1)|H|$ is an identity, and the averaged inequality $|H|\le\frac1{k+1}\sum_jT_k(K_j)$ is Proposition 1.11 with $C$ all coordinates. Restriction to faces $\{x_\tau=1_\tau\}$ is iterated slicing, and restriction to sub-cubes $\{x_R=0\}$ stays at the same layer; a random restriction to a coordinate set $U$ keeps every term whose flat contains a point supported in $U$, in particular every term through $0$, so it removes only terms all of whose points are heavy (pure junk), and those carry no top support anyway. None of these changes the exponent without an activity-type input.

**What an induction from layer 1 or 2 to layer 3 needs (OPEN, stated as AH below).** From layer 1 ($\beta_1=1$, Theorem 1.8): an activity exponent with $\gamma_2+\gamma_3<\frac12$. From layer 2 (if [[S0338]], i.e. $\beta_2=1$, were known): $\gamma_3<\frac12$. Through Dicke slices alone: impossible (Proposition 1.12(b)). Why it cannot be done generically: the two factors of Proposition 1.10 are separately sharp, and deletion certificates are capped (Proposition 1.12(a)); a gain must come from a statement about decompositions, namely that near-optimal decompositions of layer-$(k+1)$ vectors do not use many terms spread over many cover coordinates.

Bookkeeping for the targets (PROVED arithmetic from Proposition 1.11, given the hypotheses): writing $\gamma_k$ for an activity exponent valid at layer $k$, $\beta_1=1$ gives $\beta_2\le1+\gamma_2$ and $\beta_3\le1+\gamma_2+\gamma_3$. [[S35211]] needs $\gamma_2+\gamma_3<\frac12$; [[S1125]] needs $\gamma_2<1$; [[S0338]] needs $\gamma_2=0$ (up to constants).

## 2 Obstruction

No exponent below the projection-separation rung $\beta_k\le k$ is proved at any layer $k\ge2$. What is proved is exact at layer 1 and polynomial at every layer: $S_1=2K$, $S_k\le T_k\le(k+1)K(K+1)\cdots(K+k-1)$, $N(K)\le96K^3$. The deletion method is capped there (Proposition 1.12(a)), Dicke slices cannot carry a superquadratic bound from layer 2 to layer 3 (Proposition 1.12(b)), and the cover form of the transfer is a product of two separately sharp factors (Proposition 1.10).

Smallest precise open statement that would give the first rung [[S1125]] through this line:

**AH$_2(\gamma)$ (activity hypothesis at layer 2).** There are $C$ and $\gamma<1$ such that every $g$ supported on $\Lambda_2$ has a decomposition $g=\sum_{s\in T}c_ss$ with $|T|\le C\chi(g)$ and a vertex cover $C_g$ of its support graph with
$$\sum_{s\in T}|\mathrm{act}(s)\cap C_g|\ \le\ C\,|T|^{1+\gamma},\qquad\mathrm{act}(s)=\{j:\langle1|_js\ne0\}.$$
AH$_2(\gamma)$ implies PG$_2(1+\gamma)$ (Proposition 1.11 with $T_1(K)=2K$: $|\mathrm{supp}\,g|\le2\sum_{j\in C_g}K_j\le2C|T|^{1+\gamma}$), hence [[S1125]]. For [[S35211]] one needs in addition the layer-3 form AH$_3(\gamma_3)$ (with $T_2$ in place of $T_1$) and $\gamma_2+\gamma_3<\frac12$. Note that AH is only *sufficient*: if $c^*_2>0$ then $D^n_2$ satisfies AH$_2(\frac12)$ trivially ($|\mathrm{act}(s)|\le n\le C|T|^{1/2}$), so Dicke vectors are not where AH can fail; it can fail only for vectors whose near-optimal decompositions use many terms spread over many cover coordinates, i.e. high-dimensional terms with large junk, the regime of the round-52 wall ([[S32940]]: Schmidt-rank-4 terms of high dimension). AH is a strengthening of the low-dimension normal form of line 03, restricted to cover coordinates.

## Hand-back

Line 04, `attacks/round53-pg/04-layer-ladder.md`; cards in `cards-04/`, ids S35340-S35358 (S35359-S35379 unused).
1. PROVED (Thm 1.1, S35341). Support form at every layer: $S_k(K)\le N_k(K)\le S_k(2K)$ with $E^{(k)}=M^{(k)}\setminus\Lambda_k$; sieve $s\mathbf 1_{M^{(k)}}=\frac12(s+i^{-k}S^{\otimes n}s)$ on parity-$k$ states (all four $k\bmod4$ checked). The brief's one-sided $E^{(k)}_+$ agrees for $k\le3$; for $k\ge4$ only $N^+_k(K)\le T_k(2K)$ (top support of $\Lambda_{\le k}$-vectors), and $T_k$ vs $S_k$ is OPEN there (mod-4 wall). Definitions S35340.
2. PROVED (Thm 1.3, S35342). Projection-separation rung: $S_k\le T_k(K)\le(k+1)K(K+1)\cdots(K+k-1)$, so $\beta_k\le k$.
3. PROVED, NEW (Cor 1.4, S35343): $N(K)\le96K^3$, a polynomial group lemma at the boundary $\beta=3$ of S34739 (replaces $72\cdot2^KK^{3K}$ of S34730 for $K\ge2$). Cor 1.5 (S35344): partitions into cancelling groups of size $\le K$ have $|T|\ge\binom n3/(96K^2)$; groups of $\le n^{1/2-\epsilon}$ terms force $|T|\ge n^{2+2\epsilon}/600$ (line 68 had $\log n/\log\log n$).
4. PROVED (Prop 1.6, S35345). Ladder: $S_k\le S_{k+1}$, $S_k(K_1K_2)\ge S_j(K_1)S_{k-j}(K_2)$, $1=\beta_1\le\beta_2\le\cdots$; products never raise an exponent.
5. PROVED (Thm 1.8, Prop 1.9, S35346). Layer 1 exact: $\chi(g)\ge\lceil|\mathrm{supp}\,g|/2\rceil$ for every weight-1 vector, any coefficients (weighted W; already in the W paper and Lean `w_weighted_lower`); $S_1=2K$, and $N_1(K)=4K$, so the factor 2 of the support form is sharp.
6. PROVED reductions: S35349 (S35211 $\Rightarrow$ PG$_2$ with the same $\beta$, $\chi(D^n_2)\ge n^{4/3+\epsilon}$, S1125); S35350 (PG$_2$, S35347 $\Rightarrow$ S1125); S35351 (linear $S_2$, S35348 $\Rightarrow$ S0338); S35353 (PG$_k$ below $\frac k2$, S35352 $\Rightarrow$ S0622). $\chi(D^n_2)\le Cn^{a}$ refutes PG$_k(\beta)$ for $\beta<2/a$: kills S35211 if $a\le\frac43$, and $\chi(D^n_2)=O(n)$ kills PG$_3$ below 2 (Description of S35349; no refutes-field). Goal thresholds pass through S1125 exactly for $k\le4$.
7. PROVED (Props 1.10-1.12, S35355, S35357, S35358). Transfers: matching number $\nu\le(k+2)\chi$, cover form $|H|\le(k+1)(k+2)K\,T_k(K)$ (both factors separately sharp); activity form $|H|\le\sum_{j\in C}T_k(K_j)$; deletion certificates cap at $n-k+1$ on $D^n_k$; a single Dicke slice cannot carry a superquadratic bound from layer 2 to 3 (even S0338 gives only $\beta=\frac32$ at layer 3).
8. OPEN (S35354, reduction S35356 to PG$_2$): activity hypothesis AH$_2(\gamma)$, $\gamma<1$, gives S1125; S35211 needs $\gamma_2+\gamma_3<\frac12$. AH is sufficient only; it can fail only on decompositions with many high-dimensional terms (round-52 wall).
Checks for the coordinator: Cor 1.4 contradicts nothing (lower $N(K)\ge20K$); duplicate-check S35346 against the W cards (weighted form may only live inside S0030's proof).
