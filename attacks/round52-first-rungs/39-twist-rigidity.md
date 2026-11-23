# Line 39 (round 52, wave 4): twist rigidity at the third layer

Status: DONE. Twist rigidity (IL3, IIL3, $\chi(D^n_3)=\Omega(n^2)$) not proved. Proved: twists are shared Pauli stabilizers; a near-optimal decomposition of $\delta_{n,3}$ shares any stabilizer of $X$-weight $\ge4$ among at most $e+\chi(D^n_3)-\chi(D^{n-4}_3)$ terms; hence boundedly many non-anchored twists force IIL3, and the quadratic third layer (so $\chi(T^{\otimes M})=\Omega(M^2)$) reduces to the twist-diverse case TD. Barrier: the fractional Hamming system is diverse and meets every such constraint at weight $n-2$. Anchored twists (column classes, where the known tiles share) are controlled only through a skip state. Ids S33800–S33805 used, cards in `cards-39/`; S33806–S33829 unused.

Notation as in lines 15 and 31: $\delta_{n,k}=\sum_{|x|=k}|x\rangle$, $f_k(n)=\chi(D^n_k)$; for a decomposition $U=(u_j,c_j)_{j\le r}$ of $\delta_{m,3}$, $\mathrm{ex}(U)=r-f_3(m)$ and $\tau(U)=\min_{\mu,P}\chi(\delta_{m,2}-\sum_jc_j\mu_jP_ju_j)$ ([[S33561]]).

## 0 Inputs read

- Briefs `00-brief-wave4.md`, `00-brief-wave3.md`, `00-brief.md`; `README.md`.
- Referee `36-referee-31.md` (sections 1–2 filled: S33560, S33561 Correct; Description of S33561 to read "heuristic", and the relative phases matter as much as the translations). Used its readings.
- Line 31 in full and `cards-31/` S33561, S33565; `cards-15/` S33286, S33287, S33292; `cards-25/` S33421.
- Ledger: [[S0373]], [[S0408]], [[S0302]], [[S0311]], [[S0309]], [[S0312]].

## 1 Claims

Throughout, $n=m+1$, the new coordinate is $0$, and $T$ is a finite set of stabilizer states with $\delta_{n,3}\in\operatorname{span}T$ (coefficients nonzero). Write $s=|0\rangle u_s+|1\rangle v_s$. Put $\iota(m)=f_3(m+1)-f_3(m)\ge0$ ([[S0314]]) and $\Delta_j(m)=f_3(m)-f_3(m-j)=\sum_{l=1}^{j}\iota(m-l)$. A *straddler* is an $s$ with $u_s,v_s\ne0$. For a Pauli $Q=\pm i^{a}X^{S}Z^{z}$ call $S$ its $X$-support and $|S|$ its $X$-weight.

### 1.1 Twists are shared Pauli stabilizers (PROVED, S33800)

**Lemma 1.1.** (a) Let $s$ be a straddler. Then $v_s=\mu Pu_s$ with $\mu\in\{\pm1,\pm i\}$ and $P$ a Hermitian Pauli on $[m]$ if and only if $Q=\sigma_\mu\otimes P$ stabilizes $s$, where $\sigma_{1}=X,\sigma_{-1}=-X,\sigma_{i}=Y,\sigma_{-i}=-Y$. So the twists of $s$ at $0$ are exactly the elements of $\mathrm{Stab}(s)$ with $X$ or $Y$ at $0$ (a coset of the subgroup with $I$ or $Z$ at $0$, $2^{n-1}$ elements), and a family of straddlers is *co-twisted* (one $(\mu,P)$ for all) iff all its members are stabilized by one signed Pauli $Q$ with $X$-support $\{0\}\cup\alpha$, $P=\pm i^aX^\alpha Z^z$.
(b) The $X$-supports of the twists $Q$ of $s$ at $0$ are the vectors $v\in V_s$ with $v_0=1$ ($V_s$ the direction space of $A_s$); by the *$X$-weight of a twist* we mean that of $Q$, i.e. $1+|\alpha|$. The least one is $d_0(V_s)=\min\{|v|:v\in V_s,v_0=1\}$. In the odd normalization of [[S33561]] ($A_s\subseteq O_n$, so $V_s\subseteq E_n$) every twist has even $X$-weight $\ge2$. Weight $2$ means $e_0+e_i\in V_s$: $0$ and $i$ in one column class (the *anchored* twists of the brief); singleton-class terms ([[S33563]]) have $d_0\ge4$, odd Hamming terms exactly $4$.
(c) (Transfer.) If $A_s$ contains a weight-3 point with $x_0=0$ and one with $x_0=1$, then $s$ has a twist at $0$ of $X$-weight $\le6$. Hence a straddler all of whose twists at $0$ have $X$-weight $\ge8$ meets $\Lambda_3$ on one side of $x_0$ only; on the other side it is pure junk.

Proof. (a) $s=C_P\big((|0\rangle+\mu|1\rangle)\otimes u_s\big)$ with $C_P=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes P$ (a Clifford). The product state is stabilized by $\sigma_\mu\otimes I$ ($\sigma_\mu=\mu|1\rangle\langle0|+\mu^{-1}|0\rangle\langle1|$), and $C_P(\sigma_\mu\otimes I)C_P^\dagger=\mu|1\rangle\langle0|\otimes P+\mu^{-1}|0\rangle\langle1|\otimes P^\dagger=\sigma_\mu\otimes P$ for Hermitian $P$; a non-Hermitian $X^\alpha Z^z$ is $-i$ times a Hermitian one, absorbed into $\mu$. Conversely $(\sigma_\mu\otimes P)s=\mu|1\rangle Pu_s+\mu^{-1}|0\rangle Pv_s$, which equals $s$ iff $v_s=\mu Pu_s$. (b) An element of $\mathrm{Stab}(s)$ has $X$-part $v$ iff $v\in V_s$ (it maps $A_s$ to $A_s+v$). In the odd sector all of $V_s$ is even. $d_0=2$ iff some $e_0+e_i\in V_s$, which is Lemma 1.2(i) of line 31; minimum distance $\ge3$ and evenness give $d_0\ge4$; for $A_H$, $e_0+e_a+e_b+e_c\in V_H$ whenever $g_0+g_a+g_b+g_c=0$. (c) The difference of the two points lies in $V_s$, has $0$-coordinate $1$ and weight $\le6$. $\square$

So the twist data of a term at a coordinate is a coset of its stabilizer group, and "how many terms share a twist" is "how many terms share a stabilizer". Section 1.2 bounds the latter.

### 1.2 The stabilizer-sharing bound (PROVED, S33801)

For a Hermitian Pauli $Q$ and $\lambda=\pm1$ put $T_{Q,\lambda}=\{s\in T:Qs=\lambda s\}$.

**Theorem 1.2.** Let $1\le k<n$, $T$ a decomposition of $\delta_{n,k}$, and $Q$ a Hermitian Pauli with $X$-support $S$, $w=|S|$. Then $|T_{Q,\lambda}|\le|T|-\chi(\Pi_Q^{-\lambda}\delta_{n,k})$, $\Pi^{\pm}_Q=\frac12(I\pm Q)$, and
- (i) $w$ odd: $\chi(\Pi^{\pm}_Q\delta_{n,k})\ge f_k(n)$;
- (ii) $w\ge k+1$: $\chi(\Pi^{\pm}_Q\delta_{n,k})\ge f_k(n-k-1)$;
- (iii) $w=k$ even: $\chi(\Pi^\pm_Q\delta_{n,k})\ge f_k(n-k)-1$;
- (iv) $w$ even, $2\le w<k$: $\chi(\Pi^\pm_Q\delta_{n,k})\ge\chi\big(\delta_{n-w,k}+\gamma\big)$ for some $\gamma$ supported on $\Lambda_{k-w}$ with values in $\{\pm1,\pm i\}$ (a *skip state*).

Consequently, at layer $3$, for every decomposition $T$ of $\delta_{n,3}$ with $|T|=f_3(n)+e$ and every signed Pauli $Q$ of $X$-weight $\ge4$:
$$|T_{Q,\lambda}|\le e+f_3(n)-f_3(n-4)=e+\Delta_4(n),$$
and no term of an optimal decomposition is stabilized by a Pauli of odd $X$-weight. At layer $2$ every non-diagonal Pauli shares at most $e+\Delta^{(2)}_3(n)+1$ terms ($\Delta^{(2)}_j(n)=f_2(n)-f_2(n-j)$): case (iv) is empty for $k\le2$.

Proof. $\Pi_Q^{-\lambda}$ is a Pauli projector: it maps each stabilizer state to $0$ or a stabilizer state, and it kills $s$ when $Qs=\lambda s$. Applied to $\delta_{n,k}=\sum c_ss$ it leaves a decomposition of $\Pi^{-\lambda}_Q\delta_{n,k}$ by the survivors, so $|T|-|T_{Q,\lambda}|\ge\chi(\Pi^{-\lambda}_Q\delta_{n,k})$. Lower bounds, with $\Pi^\pm_Q\delta=\frac12(\delta\pm Q\delta)$ and $Q\delta_{n,k}$ supported on $\Lambda_k+S$:
(i) $X^S$ changes parity, so $Q\delta_{n,k}$ lies in the other parity sector than $\delta_{n,k}$; the sector projector $\frac12(I\pm Z^{\otimes n})$ (Pauli) sends $\Pi^\pm_Q\delta$ to $\frac12\delta_{n,k}$.
(ii) Pick $S'\subseteq S$, $|S'|=k+1$, and restrict $x_{S'}=0$. A point $y\in\Lambda_k+S$ with $y_{S'}=0$ would come from $x=y+S\in\Lambda_k$ with $x_{S'}=\mathbf 1$, impossible. So the restriction is $\frac12\delta_{n-k-1,k}$.
(iii) Restrict $x_S=0$: now only $x=\mathbf 1_S$ survives from $Q\delta$, giving $\frac12(\delta_{n-k,k}\pm c|0\rangle)$ with $|c|=1$; subtract one term.
(iv) Restrict $x_S=0$: the survivors of $Q\delta$ come from $x\supseteq S$, $|x|=k$, i.e. $y=x+S$ of weight $k-w$ off $S$, with Pauli phases. $\square$

Remarks. Theorem 1.2 is the Pauli projection lemma (Note 0, Lemma 1, uncarded; the tool of [[S0316]]) evaluated at Dicke targets; (i) is [[S0316]] itself (parity) and the odd normalization in [[S33561]]; at $X$-weight $0$ it is the restriction and pair-cut bounds ([[S33286]], [[S33287]]). What is new is (ii)–(iv): non-diagonal stabilizers of large $X$-weight are shared by boundedly many terms of a near-optimal decomposition, with the loss $\Delta_{k+1}$ in place of $\Delta_1$. At layer $3$ the only exception is $X$-weight $2$, i.e. exactly the anchored twists, where (iv) gives the skip state $\delta_{n-2,3}+\gamma$, $\gamma$ a unimodular weighting of $\Lambda_1$.

### 1.3 Few twists force a large increment (PROVED, S33802)

**Theorem 1.3.** Let $T$ decompose $\delta_{m+1,3}$, $m\ge4$, and suppose the straddlers at $0$ are covered by $p$ classes $T_{Q_g,\lambda_g}$ ($g\le p$), each $Q_g$ a Hermitian Pauli of $X$-weight $\ge4$ (for instance twists at $0$ of $X$-weight $\ge4$, Lemma 1.1). Then
$$(p+1)|T|\ \ge\ f_3(m)+f_2(m)+p\,f_3(m-3).$$
If $|T|=f_3(m+1)$ this reads $(p+1)\,\iota(m)+p\,\Delta_3(m)\ge f_2(m)$.

Proof. $T$ is the union of $T''=\{s:x_0\equiv1\text{ on }A_s\}$, $T'_0=\{s:x_0\equiv0\}$ and the $p$ classes. Restricting $x_0=0$ kills $T''$ and leaves $\delta_{m,3}$, so $|T''|\le|T|-f_3(m)$; restricting $x_0=1$ gives $|T'_0|\le|T|-f_2(m)$; Theorem 1.2(ii) gives $|T_{Q_g,\lambda_g}|\le|T|-f_3(m-3)$. Add: $|T|\le(p+2)|T|-f_3(m)-f_2(m)-pf_3(m-3)$. $\square$

**Corollary 1.3.** (a) Let $p(m)$ be the least $p$ for which some optimal decomposition of $\delta_{m+1,3}$ satisfies the hypothesis (at some coordinate; by symmetry at $0$). If $p(m)\le P$ for all $m_0\le m<n$, then
$$(4P+1)\,f_3(n)\ \ge\ \sum_{m=m_0}^{n-1}f_2(m),$$
which is IIL3 ([[S33421]]) with $\epsilon=\frac1{4P+1}$, and with [[S0311]] gives $f_3(n)\ge\frac{(n-m_0)(n+m_0-3)}{4(4P+1)}$. So $P=o(n)$ already gives a superlinear third layer ([[S33281]]).
(b) If $f_3(n)\le\Lambda n$ for all $n$, then for every $N$ at least $\frac N2-O(1)$ of the $m<N$ have $p(m)\ge\frac{f_2(m)}{8\Lambda}-1\ge\frac{m-1}{16\Lambda}-1$.

Proof. (a) Theorem 1.3 holds with $P$ in place of $p(m)$ (the left side is increasing in $p$). Sum over $m_0\le m<n$: $\sum(P+1)\iota(m)\le(P+1)f_3(n)$ and $\sum_mP\Delta_3(m)=P\sum_m\sum_{l\le3}\iota(m-l)\le3Pf_3(n)$, all increments being $\ge0$. Then $f_2(m)\ge\frac{m-1}2$. (b) $\sum_{m<N}(\iota(m)+\Delta_3(m))\le4f_3(N)\le4\Lambda N$, so fewer than $\frac N2$ of these $m$ have $\iota(m)+\Delta_3(m)>8\Lambda$; for the others Theorem 1.3 gives $(p+1)8\Lambda\ge f_2(m)$. $\square$

Reading. A near-tight Pascal step cannot be produced by a few shared twists: if the twisted family $(\mu_jP_ju_j)$ of [[S33561]] used boundedly many twists, all of $X$-weight $\ge4$, the increment would be a constant fraction of $f_2(m)$ on average. At a linear third layer the straddlers at a coordinate need $\Omega(m)$ distinct twists, i.e. no Pauli of $X$-weight $\ge4$ may be shared by more than $O(\Lambda)$ of the $\ge f_2(m)-O(\Lambda)$ straddlers ([[S33286]](a)). The same LP with $q$ arbitrary killable classes (class $c$ killed by a stabilizer map whose image of $\delta_{m+1,3}$ has rank $\ge R_c$) gives $|T|\ge\frac{1}{q-1}\sum_cR_c$. It is the only mechanism used here: it proves an increment of order $f_2(m)/q$ from a cover by $q$ classes, and nothing once the straddlers are spread over $\gtrsim f_2(m)$ classes.

### 1.4 Twist rigidity reduces to twist-diverse decompositions (PROVED reduction, S33803, S33804)

Call a decomposition $T$ of $\delta_{n,3}$ **$K$-diverse** if every Hermitian Pauli $Q$ of $X$-weight $\ge4$ and each sign $\lambda$ have $|T_{Q,\lambda}|\le K$. By Lemma 1.1 this bounds by $K$ every co-twisted family of straddlers at every coordinate, for twists of $X$-weight $\ge4$.

**TD$_\epsilon$ (twist rigidity for diverse decompositions; OPEN, S33803).** For all large $m$, every $\epsilon m$-diverse decomposition $T$ of $\delta_{m+1,3}$ has $|T|\ge f_3(m)+\epsilon m$.

**Proposition 1.4.** (a) (Dichotomy.) Every optimal decomposition of $\delta_{n,3}$ is $\Delta_4(n)$-diverse. (b) If TD$_\epsilon$ holds then $\iota(m)+\iota(m-1)+\iota(m-2)+\iota(m-3)\ge\epsilon m$ for all large $m$, hence
$$\chi(D^n_3)\ge\tfrac\epsilon8n^2-O(n)\qquad\text{and}\qquad\chi(T^{\otimes M})\ge\tfrac{\epsilon}{128}M^2-O(M).$$

Proof. (a) Theorem 1.2(ii) with $e=0$. (b) Let $T$ be optimal for $\delta_{m+1,3}$. If $T$ is not $\epsilon m$-diverse, (a) gives $\epsilon m<\Delta_4(m+1)=\sum_{j=0}^{3}\iota(m-j)$. If it is, TD$_\epsilon$ gives $\iota(m)=|T|-f_3(m)\ge\epsilon m$. Sum $\sum_{j\le3}\iota(m-j)\ge\epsilon m$ over $m_1\le m<n$: the left side is at most $4f_3(n)$, the right side is $\frac\epsilon2n^2-O(n)$. Finally $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$ ([[S0302]]) and $\chi(T^{\otimes M})$ is nondecreasing in $M$ (restrict one copy). $\square$

So in a proof of the quadratic third layer one may assume that no Pauli stabilizer of $X$-weight $\ge4$ is shared by more than $\epsilon m$ terms; in particular that the straddlers at each coordinate use pairwise almost distinct twists, apart from anchored ones. For free one may also assume (same argument, Theorem 1.2 at $X$-weight $0$ and odd): all terms odd ([[S0316]]); at most $e+\Delta_1(n)$ terms with $x_i\equiv1$ for each $i$; at most $e+\Delta_2(n)$ terms with $x_i+x_j\equiv1$ for each pair (restricting to $x_i=x_j$ leaves $|00\rangle\delta_{n-2,3}+|11\rangle\delta_{n-2,1}$, of rank $\ge f_3(n-2)$).

TD$_\epsilon$ is weaker than IL3 in its $\epsilon m$ form (which asserts the conclusion for every $T$) and is a statement about one Pascal step. It is the smallest statement I found that, with proved material only, gives $\chi(T^{\otimes M})=\Omega(M^2)$, beyond the published $\Omega(M^2/\log M)$ (Sinha–Lovitz 2026, brief of wave 3).

### 1.5 Anchored twists and the skip state (PROVED bounds; OPEN gap)

Theorem 1.2(iv) leaves the $X$-weight-$2$ stabilizers, i.e. the anchored twists, whose shared families are bounded by $e+f_3(n)-\sigma(n-2)$ with
$$\sigma(N)=\min_\gamma\chi(\delta_{N,3}+\gamma),\quad\gamma\text{ supported on }\Lambda_1,\ \gamma(e_a)\in\{\pm1,\pm i\}.$$
**Lemma 1.5.** $\max\{\frac12f_3(N),\ f_3(N)-\lceil\frac N2\rceil,\ f_2(N-1)-1\}\le\sigma(N)\le f_3(N)+\lceil\frac N2\rceil$.

Proof. Two-point vectors $\gamma_ae_a+\gamma_be_b$ with ratio in $\{\pm1,\pm i\}$ are stabilizer states, so $\chi(\gamma)\le\lceil N/2\rceil$, giving the upper bound and $\sigma\ge f_3-\lceil N/2\rceil$. Restricting $x_a=1$ leaves $\delta_{N-1,2}+\gamma_a|0\rangle$. For $\frac12f_3$: the diagonal Clifford $G=\prod_{a<b}CZ_{ab}$ acts as $(-1)^{\binom{|x|}2}$, which is $+1$ on $\Lambda_1$ and $-1$ on $\Lambda_3$; $G$ is a Clifford, so $u\mapsto\frac12(u-Gu)$ sends each stabilizer state to a sum of at most two, and sends $\delta_{N,3}+\gamma$ to $\delta_{N,3}$. $\square$

The factor $\frac12$ is the cost of the mod-$4$ projection that the tile of [[S0312]] uses in reverse. **Open (SK):** $\sigma(N)\ge f_3(N-c)$ for a constant $c$. Under SK, Theorem 1.3 and Proposition 1.4 extend to all non-diagonal Paulis, anchored twists included, with $\Delta_{c+2}$ in place of $\Delta_3,\Delta_4$. SK follows from the $\epsilon m$ form of IL3 (then $\Delta_c(N)\ge\lceil N/2\rceil$ for $c\ge1/\epsilon+1$), so it is consistent with the goal, but I have no independent proof.

### 1.6 The Hamming model is twist-diverse (PROVED barrier, S33805)

Let $n=2^k-1\ge15$ and let $\bar T$ be the uniform fractional system on all relabelings $\pi(s_H)$ of the odd Hamming term (all amplitudes $+1$) with total weight $n-2$; by line 31 (Section 1.5) it covers every triple with weight exactly $1$ and meets every slice $x_J=1$, $|J|\le3$.

**Proposition 1.6.** For every Hermitian Pauli $Q$ and sign $\lambda$, the $\bar T$-weight of $\{\pi:Q\pi(s_H)=\lambda\pi(s_H)\}$ is $0$ if the $X$-weight $w$ of $Q$ is odd or $2$, and less than $2$ if $w\ge4$. Diagonal $Q=\pm Z^z$ with $1\le|z|\le3$ have weight $0$.

Proof. $Q$ stabilizes $\pi(s_H)$ only if its $X$-support $S$ lies in the direction space $\pi(V_H)$, the even Hamming subcode, which has minimum distance $4$ and only even words. For even $w\ge4$, by symmetry $\Pr_\pi[S\in\pi(V_H)]=A_w/\binom nw$ with $A_w$ the number of weight-$w$ Hamming codewords. From the weight enumerator $\frac1{n+1}\big[(x+y)^n+n(x^2-y^2)^{(n-1)/2}(x-y)\big]$ (classical, MacWilliams from the simplex code), $A_w=\frac1{n+1}\big[\binom nw+(-1)^{w/2}n\binom{(n-1)/2}{w/2}\big]$. Vandermonde gives $\binom{(n-1)/2}{w/2}^2\le\binom{n-1}w$, and $\binom nw=\frac n{n-w}\binom{n-1}w$, so $n\binom{(n-1)/2}{w/2}\le\binom nw$ as soon as $\binom{n-1}w\ge(n-w)^2$, which holds for even $4\le w\le n-1$, $n\ge15$ (check $w\le n-5$, $w=n-3$, $w=n-1$ separately). Hence $A_w/\binom nw\le\frac2{n+1}$ and the weight is $\le\frac{2(n-2)}{n+1}<2$. Diagonal: $Z^z$ fixes $\pi(s_H)$ up to sign iff $z\in\pi(V_H)^\perp$, the simplex code plus $\mathbf 1$, whose nonzero words have weight $\ge\frac{n-1}2>3$. $\square$

Consequence. Every constraint of Theorem 1.2 type, $|T_{Q,\lambda}|\le|T|-F$ with a proved floor $F\le n-4$ (all proved floors at layer 3 are about $\frac n2$, [[S33280]]), is satisfied by $\bar T$ at total weight $n-2$, jointly with all constraints of line 31's LP ([[S33563]], barrier). So the stabilizer-sharing mechanism of Sections 1.2–1.4, alone or with covering and slice counts, cannot push a lower bound past $n-2$ on decompositions of $\delta_{n,3}$; and $\bar T$ is exactly the kind of object TD$_\epsilon$ must exclude. As in line 31, what separates $\bar T$ from a decomposition is junk cancellation: an integral large set of odd Hamming terms with cancelling junk would give $f_3(n)\le n-2$ and refute the quadratic bound outright. Hence TD$_\epsilon$, like HW ([[S33565]]), cannot be proved from these linear constraints; it needs a junk argument.

### 1.7 Where the upper-bound tiles sit (SKETCH, calibration)

In a packing of $K^{(3)}_n$ by copies of the $36$-edge tile of [[S0312]] on blocks $B$ ($|B|=7$, plus the pendant edge), the term $\frac12\mathbf 1_{A_B}$ ($A_B$ the odd vectors supported in $B$) is stabilized by $X_aX_b$ for all $a,b\in B$, and by $X^{S}$ for every even $S\subseteq B$. Blocks of a packing share at most two points, so every $X$-weight-$\ge4$ Pauli is shared by at most one such term: packings are $O(1)$-diverse in the sense of Section 1.4. But the anchored class of $X_aX_b$ contains the term of every block through $\{a,b\}$, about $\frac{n-2}5$ of them. (The partner term $\frac12(-1)^{\binom{|x|}2}\mathbf 1_{A_B}$ is stabilized by $Y_aY_b$ instead: $G_B=\prod_{a<b\in B}CZ_{ab}$ conjugates $X_aX_b$ to $X_aZ_{B\setminus a}X_bZ_{B\setminus b}=-X_aX_bZ_aZ_b=Y_aY_b$.) So in the known constructions large shared twists exist and are all anchored; Theorem 1.2 bounds them only through the skip state, i.e. through SK. Under SK, the anchored class sizes $\approx\frac n5$ would force $\Delta_{c+2}(n)\gtrsim\frac n5$, which tile packings satisfy (their increments are of order $n^2$).

## 2 Obstruction

Twist rigidity (IL3, or IIL3, or the quadratic bound) is not proved, in general or in the diverse class. What the line establishes and where it stops:

1. (PROVED) Twists are shared stabilizers (Lemma 1.1), and a near-optimal decomposition shares any non-diagonal stabilizer of $X$-weight $\ge4$ among at most $e+\Delta_4(n)$ terms (Theorem 1.2). So the brief's first question has a partial answer: an optimal step with increment $\iota$ needs its straddlers spread over at least $\frac{f_2(m)-\iota}{\iota+\Delta_3(m)}$ classes of shared stabilizers of $X$-weight $\ge4$ (Theorem 1.3); at a linear third layer that is $\Omega(m)$ classes for half of all $m$ (Corollary 1.3). Sharing of anchored twists ($X$-weight $2$) is not constrained: a large family with a common $X_0X_iZ^z$ is allowed. With boundedly many non-anchored twists the Pascal recursion is constant-factor tight (IIL3 with $\epsilon=\frac1{4P+1}$).
2. (PROVED reduction) Everything therefore reduces to the diverse case TD$_\epsilon$ (Proposition 1.4): TD$_\epsilon$ alone gives $\chi(D^n_3)\ge\frac\epsilon8n^2-O(n)$ and $\chi(T^{\otimes M})=\Omega(M^2)$.
3. (PROVED barrier) The diverse case contains the fractional Hamming system (Proposition 1.6), which satisfies covering, all slice counts, and all stabilizer-sharing constraints with proved floors at total weight $n-2$. So TD$_\epsilon$ needs a junk-cancellation argument, the same missing ingredient as HW ([[S33565]], line 42).
4. (Anchored twists.) $X$-weight-$2$ stabilizers are exactly the column classes, the large shared twists of the known tiles (Section 1.7). Theorem 1.2 controls them only through the skip state, $\sigma(N)\ge\max(\frac12f_3(N),f_3(N)-\lceil\frac N2\rceil)$ (Lemma 1.5); the factor $\frac12$ or the loss $\frac N2$ is too large for Theorem 1.3. SK ($\sigma(N)\ge f_3(N-c)$) would close this; it is open.
5. Classes named in the brief. Bounded reach and bounded dimension: already cubic by covering ([[S33562]]), so rigidity is trivial there. Singleton class: twists have $X$-weight $\ge4$ (Lemma 1.1(b)), so Theorem 1.3 applies with no anchored exception, but the Hamming model lives there (Proposition 1.6) and singleton-class rigidity is at least as hard as HW. No construction against rigidity was found. Failure of IL3 at isolated $m$ (plateaus, as at $m=5$ where $X^{\otimes5}\delta_{5,3}=\delta_{5,2}$ is a common twist with defect $0$) is harmless; a construction against the quadratic bound would give $\chi(D^n_3)=o(n^2)$ along a subsequence and refute [[S0351]].
6. No 2-adic or valuation arguments; nothing NORM-BASED.

Smallest precise open statements:
- **TD$_\epsilon$** (S33803): for all large $m$, every decomposition of $\delta_{m+1,3}$ in which every signed Pauli of $X$-weight $\ge4$ stabilizes at most $\epsilon m$ terms has at least $\chi(D^m_3)+\epsilon m$ terms. Implies the quadratic third layer (S33804). One may add, for free, odd terms, $\le e+\Delta_1$ terms with any $x_i\equiv1$ and $\le e+\Delta_2$ with any $x_i+x_j\equiv1$.
- **SK**: $\chi(\delta_{N,3}+\gamma)\ge\chi(D^{N-c}_3)$ for every unimodular weighting $\gamma$ of $\Lambda_1$ (not carded; it extends Theorem 1.3 and S33804 to anchored twists).

## Hand-back

Twist rigidity at the third layer is not proved; neither IL3, IIL3 nor $\chi(D^n_3)=\Omega(n^2)$. Cards in `cards-39/`, ids S33800–S33805 (S33806–S33829 unused). No 2-adic or NORM-BASED arguments.
- PROVED (S33800) twists are shared stabilizers: $v_s=\mu Pu_s$ iff $\sigma_\mu\otimes P\in\mathrm{Stab}(s)$; co-twisted families are families with a common signed Pauli stabilizer with $X$ or $Y$ at the slice; least twist $X$-weight $d_0(V_s)$; anchored twists are column classes; a straddler with target points on both sides has a twist of $X$-weight $\le6$.
- PROVED (S33801) stabilizer-sharing bound: for $T$ decomposing $\delta_{n,k}$ and $Q$ of $X$-weight $w$, $|T_{Q,\lambda}|\le|T|-\chi(\Pi^{-\lambda}_Q\delta_{n,k})$, with $\chi\ge f_k(n)$ ($w$ odd), $\ge f_k(n-k-1)$ ($w\ge k+1$), $\ge f_k(n-k)-1$ ($w=k$ even), a skip state ($w$ even $<k$). At layer 3: $|T_{Q,\lambda}|\le e+\chi(D^n_3)-\chi(D^{n-4}_3)$ for $w\ge4$; at layer 2 every non-diagonal Pauli is bounded.
- PROVED (S33802) few twists: if the straddlers of a decomposition of $\delta_{m+1,3}$ lie in $p$ classes of $X$-weight $\ge4$, then $(p+1)|T|\ge f_3(m)+f_2(m)+pf_3(m-3)$; if optimal decompositions have $p(m)\le P$ then $(4P+1)\chi(D^n_3)\ge\sum_{m<n}\chi(D^m_2)$ (IIL3, $\epsilon=\frac1{4P+1}$); a linear third layer needs $p(m)\ge\frac{m-1}{16\Lambda}-1$ for half of all $m$.
- OPEN (S33803) TD$_\epsilon$: twist rigidity ($|T|\ge\chi(D^m_3)+\epsilon m$) for decompositions of $\delta_{m+1,3}$ in which no Pauli of $X$-weight $\ge4$ stabilizes more than $\epsilon m$ terms. Smallest statement found.
- PROVED reduction (S33804) TD$_\epsilon$ implies $\chi(D^n_3)\ge\frac\epsilon8n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac\epsilon{128}M^2-O(M)$ (dichotomy: non-diverse optimal decompositions have $\Delta_4\ge\epsilon m$).
- PROVED barrier (S33805) the fractional odd-Hamming system ($n=2^k-1\ge15$, weight $n-2$) has sharing weight $<2$ for every Pauli of $X$-weight $\ge4$ and $0$ for $X$-weight $2$, odd, or diagonal of weight $\le3$, so it satisfies every stabilizer-sharing constraint with proved floors together with line 31's LP: TD needs a junk argument, like HW.
- PROVED (route file, Lemma 1.5) skip-state bounds $\max(\frac12f_3(N),f_3(N)-\lceil\frac N2\rceil,f_2(N-1)-1)\le\sigma(N)\le f_3(N)+\lceil\frac N2\rceil$; OPEN SK: $\sigma(N)\ge f_3(N-c)$, which would extend S33802/S33804 to anchored twists. SKETCH (Section 1.7): tile packings are $O(1)$-diverse at $X$-weight $\ge4$, but share anchored twists $X_aX_b$ among about $\frac n5$ terms.
- Brief's classes: bounded reach/dimension already cubic (S33562); singleton class has no anchored twists, but contains the Hamming model. No construction against rigidity; plateaus such as $m=5$ (common twist $X^{\otimes5}$, defect $0$) affect IL3 only, not IIL3.
- Novelty checked against [[S0316]] (parity, case $w$ odd), [[S33286]], [[S33287]] (diagonal cases), [[S33561]], [[S33563]]; the non-diagonal sharing bound and the TD reduction are not in the ledger.
