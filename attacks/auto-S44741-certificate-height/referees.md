# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46980

## Referee report on S46980

Referee: fresh independent referee (Claude), 2026-12-07. Not the prover.
Card: `ledger/cards/S46980-restriction-plus-cramer-is-the-local-closure-test.md` (its `## Statement`).
Proof: `attacks/auto-S44741-certificate-height/README.md#01-agent-height`, Section 0 (Conversion, Threshold, Lemma 0.2) and Section 1 (Proposition 1.1, Corollary 1.2).
Inputs checked: [[S41585]] (refereed), [[S0040]], [[S0001]]; context [[S44740]].

### Summary

All four items of the Statement are proved by the cited sections, and I re-derived each step independently. Lemma 0.2 (minimal witnessing sets are circuits) is correct, including the 2-plane argument; the threshold $K_m$ is well defined with the stated asymptotics; the sup-to-$\ell_2$ conversion and the monotonicity used are correct; and $D_X\le|X|-1$ in item 2 and $D_X\ge K_m$ in item 3 hold. The remarks below concern only an unstated $0^0=1$ convention and the "iff" wording in the title and Description, which is stronger than items 2-3 (the Statement items themselves are phrased correctly).

### Item-by-item checks

**Conversion.** If $\mathrm{dist}(T^{\otimes m},W)\le\delta$, take $g'\in W$ attaining it (finite-dimensional, closed), and $g=2^{m/2}g'\in W$. Then $\|g-\tau_m\|_\infty\le\|g-\tau_m\|_2=2^{m/2}\|g'-T^{\otimes m}\|_2\le2^{m/2}\delta$. Correct. Contrapositive: if every $g\in W$ has sup error $>2^{-m^2+m/2}$ on some set, the minimiser has $\ell_2$ error $>2^{-m^2+m/2}$, so $\mathrm{dist}>2^{-m^2}$ strictly. Correct.

**Threshold $K_m$.** Let $f(K)=K^2(K-1)^{K-1}$ with $0^0=1$, so $f(1)=1$, $f(2)=4$, $f(3)=36$; $f$ is strictly increasing on integers $K\ge1$ and unbounded. For $m\ge1$, $2^{m^2-m/2}\ge\sqrt2>f(1)$, so the set is nonempty and finite, and $K_m$ exists. Maximality gives $f(K_m+1)=(K_m+1)^2K_m^{K_m}\ge2^{m^2-m/2}$. Sanity: $K_1=1$, $K_2=2$.
Asymptotics: $\log_2f(K)=(1+o(1))K\log_2K$, and the same holds for $\log_2f(K+1)$. From $f(K_m)<2^{m^2-m/2}\le f(K_m+1)$ and $K_m\to\infty$ we get $K_m\log_2K_m=(1+o(1))m^2$, hence $\log_2K_m=(2+o(1))\log_2m$ and $K_m=(1+o(1))m^2/(2\log_2m)$. Correct.

**Monotonicity.** Write $h(D)=(D+1)^{-2}D^{-D}$ for integers $D\ge0$ ($0^0=1$). $D^D$ is nondecreasing ($1,1,4,27,\dots$) and $(D+1)^2$ is strictly increasing, so $h$ is strictly decreasing. Note $h(K_m-1)=1/f(K_m)$ and $h(K_m)=1/f(K_m+1)$. Correct.

**Item 1 (Lemma 0.2).** A minimal $X'\subseteq X$ with $z|_{X'}\notin W|_{X'}$ exists ($X$ is finite) and is nonempty, since $W|_\emptyset=\mathbb C^\emptyset$.
- $\dim\mathrm{Rel}(X')=|X'|-D_{X'}$ by rank-nullity: $\mathrm{Rel}(X')$ is the left kernel of the $|X'|\times R$ matrix $(s_i(x))$, which has rank $D_{X'}$.
- $W|_{X'}=\mathrm{Rel}(X')^{\perp_{\rm bil}}$, because the bilinear form on $\mathbb C^{X'}$ is nondegenerate (double annihilator). So some $\lambda\in\mathrm{Rel}(X')$ has $\phi(\lambda)\ne0$.
- Minimality: a $\nu\in\mathrm{Rel}(X')$ with $\nu_y=0$ and $\phi(\nu)\ne0$ would restrict to a relation of $W|_{X'\setminus y}$ that pairs nonzero with $z$, so $z|_{X'\setminus y}\notin W|_{X'\setminus y}$, against minimality. Correct.
- 2-plane: let $S\ni\lambda$ have dimension 2. Since $\lambda_x\ne0$ for every $x$, each $e_x|_S\ne0$ and $\ker e_x|_S$ is a line. That line lies in $\ker\phi|_S$, which is also a line because $\phi(\lambda)\ne0$. So the two kernels are equal and $e_x|_S\in\mathbb C\,\phi|_S$ for all $x\in X'$. A nonzero $\nu\in\ker\phi|_S$ then has every coordinate zero, a contradiction.

Hence $\dim\mathrm{Rel}(X')=1$, i.e. $|X'|=D_{X'}+1$. Correct.

**Item 2.** Suppose $\tau_m\notin V_{K_m}(W)$, with witness $X$, $|X|\le K_m$, $\tau_m|_X\notin W|_X$. Then $W|_X$ is a proper subspace of $\mathbb C^X$, so $D_X\le|X|-1\le K_m-1$. Correct. [[S41585]](2) applies with $D=D_X$ and gives a $\lambda$ supported on at most $D_X+1\le K_m$ points of $X$, with $\max_X|g-\tau_m|\ge h(D_X)\ge h(K_m-1)=1/f(K_m)>2^{-m^2+m/2}$ for every $g\in W$. The conversion then gives $\mathrm{dist}>2^{-m^2}$. Correct, including the case $D_X=0$ (a 1-point certificate with $\|\lambda\|_1=1$).

**Item 3.** Suppose $\tau_m\in V_{K_m}(W)$ and $\tau_m|_X\notin W|_X$. Item 1 gives a circuit $X'\subseteq X$ with $\tau_m|_{X'}\notin W|_{X'}$. Every set of size at most $K_m$ is non-witnessing, so $|X'|>K_m$ and $D_{X'}=|X'|-1\ge K_m$. Restriction $W|_X\to W|_{X'}$ is onto, so $D_X\ge D_{X'}\ge K_m$. Then $2^{-m/2}h(D_X)\le2^{-m/2}h(K_m)=2^{-m/2}/f(K_m+1)\le2^{-m/2}2^{-m^2+m/2}=2^{-m^2}$. The factor $2^{-m/2}$ correctly turns the sup bound on $\tau_m$ into an $\ell_2$ bound on the unit vector (as the S41585 referee notes). Correct.

**Item 4.** If $\mathrm{dist}\le2^{-m^2}$, then $\tau_m\in V_{K_m}(W)$ by item 2. Take a relation $\lambda$ with $|\mathrm{supp}\,\lambda|\le K_m$ and $X=\mathrm{supp}\,\lambda$: then $\tau_m|_X=w|_X$ for some $w=\sum c_is_i\in W$, and $\langle\lambda,\tau_m\rangle=\langle\lambda,w\rangle=\sum_ic_i\langle\lambda,s_i\rangle=0$. Correct. (If $\tau_m\in W$, item 4 is trivially true.)

**Scope.** The Statement claims no more than is proved. Items 2-3 are stated in terms of the bound guaranteed by [[S41585]](2), which is exactly what the proof controls. The uses are appropriate: S41585 carries the mathematics, and S0040/S0001 fix the meaning of approximate rank and stabilizer states.

### Issues

1. (Minor) The Statement defines $K_m$ through $(K-1)^{K-1}$ and item 3 uses $D_X^{-D_X}$, but the convention $0^0=1$ appears only in the proof file. It matters only at $K=1$ or $D_X=0$. Suggest adding it to the Description.
2. (Minor, wording) The title ("certifies a span W iff ...") and the Description ("succeeds precisely when", "exact limit") read the "only if" direction as a statement about every Cramer certificate. Item 3 proves it only for the Hadamard-guaranteed value $(D_X+1)^{-2}D_X^{-D_X}$. An actual cofactor certificate on a circuit can have $\|\lambda\|_1$ far below $(D+1)D^{D/2}$, and then [[S41585]](1) certifies more; Remark 2.5 of the proof file makes the analogous point for full integer certificates. The immutable Statement items are phrased correctly, so this is not a gap. A future Description edit could say "the worst-case Cramer-Hadamard bound".
3. (Cosmetic) Item 1 is stated for an arbitrary $z\in\mathbb C^{\mathbb F_2^m}$ and nothing in it needs stabilizer structure. This is good, since Section 3 of the proof file reuses it.

Verdict: Correct with minor remarks

# 03-referee-s46981

## Referee report: S46981

Card: `ledger/cards/S46981-spark-limits-of-the-local-closure-method-at-error-2-to-the-minus-m-squared.md`
Proof: `attacks/auto-S44741-certificate-height/README.md#01-agent-height`, Section 2 (Lemma 2.1, Proposition 2.2, Corollary 2.3, Proposition 2.4, Remark 2.5), with the notation of Sections 0 and 1.
Referee: independent, written from the card and proof file only. No computation.

### Summary

All four items of the Statement hold as stated, and the proofs in Section 2 are correct. I re-derived the induction of item 2, the extremal convolution, the Fourier coefficients of $\tau_m$, the dimension count, the full certificate $\chi_a$ with $|a|=r+1$, and the pigeonhole with its asymptotics. The remarks below are about presentation. One fact the proof uses without saying it is $r<m$, which I checked for every $m\ge1$. The Description says a little more than the Statement does.

### Item-by-item checks

#### Item 1
For $|X|\le K<\mathrm{spark}(W)$ the only relation of $W$ supported in $X$ is $0$. The annihilator of $W|_X$ in $\mathbb C^X$ is exactly that set of relations, so $W|_X=\mathbb C^X$, and every $f$ lies in $V_K(W)$. Correct.

#### Item 2
The characters are stabilizer states: $(-1)^{a\cdot x}=2^{m/2}\langle x|H^{\otimes m}|a\rangle$, and $H^{\otimes m}|a\rangle$ is a Clifford image of a basis state. Its values are $\pm1\in\{0,\pm1,\pm i\}$. Distinct $a$ give orthogonal states, so $\dim W_r=R_r=\sum_{j\le r}\binom mj$. The characters are real, so bilinear and Hermitian orthogonality agree.

Induction. Split $x=(x',x_m)$. Then $\langle\lambda,\chi_{(a',a_m)}\rangle=\langle\lambda^{(0)}+(-1)^{a_m}\lambda^{(1)},\chi_{a'}\rangle$. So $\mu=\lambda^{(0)}+\lambda^{(1)}$ is orthogonal to degree $\le r$ and $\nu=\lambda^{(0)}-\lambda^{(1)}$ to degree $\le r-1$, both on $m-1$ variables.
- If $\mu\ne0$, then $|\mathrm{supp}\,\lambda|=|\mathrm{supp}\,\lambda^{(0)}|+|\mathrm{supp}\,\lambda^{(1)}|\ge|\mathrm{supp}\,\mu|\ge2^{r+1}$.
- If $\mu=0$, then $\lambda^{(1)}=-\lambda^{(0)}$ and $\nu=2\lambda^{(0)}\ne0$, so $|\mathrm{supp}\,\lambda|=2|\mathrm{supp}\,\lambda^{(0)}|\ge2^{r+1}$.

The base cases ($r=-1$: bound $1$; $m=0$, $r\ge0$: $\lambda=0$) are right. For $r\ge m$ the claim is vacuous, which is consistent: no nonzero $\lambda$ exists, and the induction delivers that.

Extremal example, for $r<m$: $\prod_{j=1}^{r+1}(\delta_0-\delta_{e_j})=\sum_{S\subseteq[r+1]}(-1)^{|S|}\delta_{e_S}$ has support exactly $2^{r+1}$. Its transform is $\prod_{j\le r+1}(1-(-1)^{a_j})$, which vanishes unless $\{1,\dots,r+1\}\subseteq a$, so it vanishes for all $|a|\le r$. I checked the hand case $m=2$ in the Evidence ($\delta_{00}-\delta_{10}$ for $r=0$; $\chi_{11}$ for $r=1$). Correct.

#### Item 3
- Spark. $r=\lceil\log_2K_m\rceil$ gives $2^{r+1}\ge2K_m>K_m$, so by item 2 $\mathrm{spark}(W_r)>K_m$, and by item 1 $\tau_m\in V_{K_m}(W_r)=\mathbb C^N$.
- $T^{\otimes m}\notin W_r$. $\langle\chi_a,\tau\rangle=\prod_j(1+(-1)^{a_j}\zeta)=(1+\zeta)^{m-|a|}(1-\zeta)^{|a|}\ne0$ for every $a$. The $\chi_a$ form an orthogonal basis, so $\tau\in W_r$ only if $r\ge m$. The proof does not state $r<m$. I checked it: $K_1,\dots,K_7=1,2,3,5,7,9,12$ give $r=0,1,2,3,3,4,4$. For $m\ge4$, $K=2^{m-1}+1$ already violates the threshold, since $2^{(m-1)2^{m-1}}\ge2^{m^2}$, so $K_m\le2^{m-1}$ and $r\le m-1$.
- Dimension. $\binom mj\le m^j/j!\le\binom rj m^j$ for $j\le r$, so $R_r\le(m+1)^r$. Also $\log_2K_m=2\log_2m-\log_2\log_2m+O(1)$, so $r=(2+o(1))\log_2m$ and $R_r\le m^{(2+o(1))\log_2m}$. The matching lower bound $\binom mr=m^{(2-o(1))\log_2m}$ also holds, so "quasi-polynomially many" in the Description is accurate.
- No restriction-plus-Cramer certificate. This follows from [[S46980]](3) with $\tau_m\in V_{K_m}(W_r)$. I re-checked the parts used.
  - Lemma 0.2 (minimal witnessing set, 2-plane argument) is correct. In the spark setting it gives directly a circuit $X'\subseteq X$ carrying a nonzero relation of $W_r$, so $|X'|\ge2^{r+1}>K_m$ and $D_X\ge D_{X'}=|X'|-1\ge K_m$.
  - By maximality of $K_m$, $(K_m+1)^2K_m^{K_m}\ge2^{m^2-m/2}$.
  - $(D+1)^{-2}D^{-D}$ is decreasing in $D$, so $2^{-m/2}(D_X+1)^{-2}D_X^{-D_X}\le2^{-m^2}$. Correct.
- Full certificate. Take $|a|=r+1\le m$. Then $\chi_a\in\mathbb Z[i]^N$, and $\langle\chi_a,\chi_b\rangle=0$ for all $|b|\le r$, so $\chi_a$ is a relation of $W_r$. Also $\|\chi_a\|_1=2^m$ and $\langle\chi_a,\tau\rangle=(1+\zeta)^{m-r-1}(1-\zeta)^{r+1}\ne0$. By [[S41585]](1), $\max|g-\tau|\ge2^{-2m}$ for every $g\in W_r$. Since $\mathrm{dist}(T^{\otimes m},W_r)=2^{-m/2}\min_g\|g-\tau\|_2\ge2^{-m/2}\min_g\|g-\tau\|_\infty$, the distance is at least $2^{-5m/2}$. Correct.
- Sanity check. The true distance is about $1$: it is $\big(\sum_{|a|>r}\cos^{2(m-|a|)}(\pi/8)\sin^{2|a|}(\pi/8)\big)^{1/2}$, a binomial tail with mean $0.146m\gg r$. This is consistent with the bound.

#### Item 4
- Pigeonhole. The point vectors $v_x=(s_i(x))_i$ lie in $\{0,\pm1,\pm i\}^R$. For an $s$-set $A$, every coordinate of $\sum_{x\in A}v_x$ is a Gaussian integer with real and imaginary parts in $[-s,s]$, which gives at most $(2s+1)^{2R}$ values. If $\binom Ns>(2s+1)^{2R}$, two distinct $s$-sets $A\ne A'$ collide. Since $|A|=|A'|$, the vector $1_A-1_{A'}$ is nonzero, has entries in $\{0,\pm1\}$ and support $|A\triangle A'|\le2s$, and it is a relation of the family, hence of $W$. Correct.
- Asymptotics. Use $\binom Ns\ge(N/s)^s$. It suffices that $s(m-\log_2s)>2R\log_2(2s+1)$. With $s=\lfloor K_m/2\rfloor=(1+o(1))m^2/(4\log_2m)$ we get $m-\log_2s=(1-o(1))m$ and $\log_2(2s+1)=(2+o(1))\log_2m$. The condition becomes $R<(1+o(1))\,m^3/(16\log_2^2m)$, and $2s\le K_m$. I also checked $K_m=(1+o(1))m^2/(2\log_2m)$ from $(K+1)\log_2K\approx m^2$. Correct.

### Issues

All minor; none affects the Statement.
1. The proof of Corollary 2.3 uses $r<m$ without saying so; $T^{\otimes m}\notin W_r$ needs it. It holds for every $m\ge1$ (checked above). One clause would close this.
2. The "in particular" in item 4, and the dimension bound in item 3, are asymptotic (large $m$). The $o(1)$ notation conveys this, but "for all large $m$" would be cleaner.
3. In Proposition 2.4 the sentence "In particular, if $s(m-\log_2s)>2R\log_2(2s+1)$." has no main clause. It should read "this holds in particular if ...".
4. Item 3 depends on [[S46980]](3), which is proved but not yet refereed. I re-checked the parts used (Lemma 0.2, the threshold inequality and the monotonicity), so this card does not inherit an open risk. Still, the referee status of S46981 is only as firm as those checks.
5. The Description overreaches. "So the test cannot prove [[S44741]] in general without using the specific family" goes beyond what the barrier shows. The spark family has $m^{(2\pm o(1))\log_2m}$ states, far above the range $R\le m^{2+\epsilon}$ that [[S44741]] needs. By item 4, spark barriers are impossible below $m^3/(16\log_2^2m)$. So item 3 shows only that the method does not extend to quasi-polynomial $R$. It does not obstruct $E_2$. The Statement itself makes no such claim, and the next sentences of the Description state the open range correctly. Suggest rewording to "the test alone cannot handle families of quasi-polynomial size".

The Statement claims nothing beyond what is proved.

Verdict: Correct with minor remarks

# 04-referee-s46982

## Referee report on S46982

Card: `ledger/cards/S46982-lattice-separation-of-a-stabilizer-span-bounds-its-distance-from-T-powers.md`
Proof: `attacks/auto-S44741-certificate-height/README.md#01-agent-height`, Section 3 (Lemma 3.1, Theorem 3.2, Propositions 3.3, 3.4), with Lemmas 0.1, 0.2.
Uses: S41585 (refereed), S0001. Referee: independent, 2026-12-07. No computation.

### Summary

All four items are proved, and I checked every step independently. The only external input is Banaszczyk's transference theorem, which is applied correctly. There are two wording remarks on the immutable statement. Read literally, "the complex span of functions with values in $\{0,\pm1,\pm i\}$" is all of $\mathbb C^N$; the intended meaning is the span of a given family $s_1,\dots,s_R$, as in the proof. Item 1 also needs $W\ne\mathbb C^N$. Neither remark affects the mathematics.

### Item 1

Conventions: $\langle a,b\rangle_{\mathbb R}=\mathrm{Re}\sum_xa_x\bar b_x$ on $\mathbb C^N=\mathbb R^{2N}$, and $\|\cdot\|_2$ is the same norm in both pictures.

- $U^\perp=\overline W$. We have $\sum_x\lambda_xs_i(x)=\langle\lambda,\bar s_i\rangle_H$, so $U=(\overline W)^{\perp_H}$. For a complex subspace $V$, $V^{\perp_H}=V^{\perp_{\mathbb R}}$, because $\mathrm{Re}\langle\lambda,iv\rangle_H=\mathrm{Im}\langle\lambda,v\rangle_H$. Taking the double complement in finite dimension gives $U^{\perp_{\mathbb R}}=\overline W$. Correct.
- $L$ has full rank in $U$. The matrix $[s_i(x)]$ has entries in $\mathbb Q(i)$, and its rank over $\mathbb Q(i)$ equals its rank over $\mathbb C$. So $U$ has a $\mathbb C$-basis $b_1,\dots,b_{N-D}$ in $\mathbb Q(i)^N$, which we may scale into $L$. Since $U$ is complex and $i\mathbb Z[i]^N=\mathbb Z[i]^N$, we have $iL=L$. The $2(N-D)$ vectors $b_j,ib_j$ are real-independent, so $L$ spans $U$ over $\mathbb R$ and has rank $n=2(N-D)$. Correct.
- $L$ is primitive. $L=U\cap\mathbb Z^{2N}$, so if $kz\in L$ with $z\in\mathbb Z^{2N}$ and $k\ne0$, then $z\in U$. Hence $\mathbb Z^{2N}/L$ is torsion-free, therefore free, and $\mathbb Z^{2N}=L\oplus C$. Correct.
- $L^*=\pi_U(\mathbb Z^{2N})$, with $L^*$ the dual inside $\mathrm{span}_{\mathbb R}L=U$. The inclusion $\supseteq$ holds because $\langle\pi_Uz,\lambda\rangle=\langle z,\lambda\rangle\in\mathbb Z$. For $\subseteq$: extend $\phi$ by $0$ on $C$; every homomorphism $\mathbb Z^{2N}\to\mathbb Z$ is $\langle z,\cdot\rangle$ for some $z\in\mathbb Z^{2N}$ ($\mathbb Z^{2N}$ is unimodular). Then $\pi_Uz$ and $y$ agree on $L$, which spans $U$, so they are equal. Correct.
- $\lambda_1(L^*)=\mathrm{sep}(W)$. $\|\pi_Uz\|=\mathrm{dist}(z,U^\perp)=\mathrm{dist}(z,\overline W)=\mathrm{dist}(\bar z,W)$, and $\pi_Uz\ne0$ if and only if $\bar z\notin W$. Conjugation permutes $\mathbb Z[i]^N$. So the nonzero lengths in $L^*$ are exactly the values $\mathrm{dist}(z,W)$ with $z\in\mathbb Z[i]^N\setminus W$. $L^*$ is discrete because $L$ has full rank in $U$, so the minimum exists and is positive, provided $L^*\ne\{0\}$, that is $W\ne\mathbb C^N$ (remark R2). Correct.

### Item 2

- Theorem relied on: Banaszczyk (Math. Ann. 296 (1993), 625-635). For a lattice $L$ of rank $n$ and its dual $L^*$ in $\mathrm{span}\,L$, $1\le\lambda_i(L)\lambda_{n-i+1}(L^*)\le n$ for $1\le i\le n$. With $i=n$ this gives $\lambda_n(L)\lambda_1(L^*)\le n$. It is applied in $U\cong\mathbb R^n$, where $L$ has full rank. So $\lambda_n(L)\le n/\mathrm{sep}\le2N/\mathrm{sep}$. Successive minima are attained, so there are $n$ real-independent $\lambda^{(j)}\in L$ with $\|\lambda^{(j)}\|_2\le2N/\mathrm{sep}$. Correct.
- $U_\tau$. The pairing $\lambda\mapsto\langle\lambda,\tau\rangle$ is $\mathbb C$-linear, so $U_\tau$ is the kernel of a complex functional on $U$. It is a complex subspace, hence a real subspace. It is proper: $W^{\perp_{\rm bil}}=U$, the bilinear pairing on $\mathbb C^N$ is nondegenerate, so $U^{\perp_{\rm bil}}=W$, and $\tau\notin W$ gives some $\lambda\in U$ with $\langle\lambda,\tau\rangle\ne0$ (this is Lemma 0.1). The $\lambda^{(j)}$ span $U$ over $\mathbb R$, so they cannot all lie in $U_\tau$. Pick one, $\lambda\in L\setminus L_\tau$. Correct.
- Norms. $\|\lambda\|_1=\sum_x|\lambda_x|\le\sqrt N\|\lambda\|_2$ by Cauchy-Schwarz over the $N$ coordinates, so $\|\lambda\|_1\le2N^{3/2}/\mathrm{sep}$. Correct.
- Applying S41585(1). Its hypotheses are: $s_i$ with values in $\{0,\pm1,\pm i\}$, $g$ in their complex span (that is, $g\in W$), $\lambda\in\mathbb Z[i]^N$ killing every $s_i$ (that is, $\lambda\in L$), and $\langle\lambda,\tau_m\rangle\ne0$. All hold, and $\tau_m$ there is the same $\zeta^{|x|}$. Its conclusion is $\max_{x\in\mathrm{supp}\lambda}|g-\tau|\ge\|\lambda\|_1^{-2}\ge\mathrm{sep}^2/(4N^3)$. I rechecked its proof: $(p+\zeta q)(p-\zeta q)=p^2-iq^2$ is a nonzero element of $\mathbb Z[i]$ and $|p-\zeta q|\le\|\lambda\|_1$. Correct.
- From sup to distance. $\|g-\tau\|_2\ge\|g-\tau\|_\infty$. Also $\mathrm{dist}(T^{\otimes m},W)=2^{-m/2}\min_{g\in W}\|\tau-g\|_2$, since $W$ is closed under scaling. So $\mathrm{dist}\ge2^{-m/2}\mathrm{sep}^2/(4\cdot2^{3m})=\mathrm{sep}^2\,2^{-7m/2-2}$. The factor is right.

### Item 3

- Lemma 0.2 (circuits), applied with $X$ the whole cube to $z\in\mathbb Z[i]^N\setminus W$. $\mathrm{Rel}(X')$ is the kernel of $\lambda\mapsto(\langle\lambda,s_i|_{X'}\rangle)_i$, of dimension $|X'|-D_{X'}$, and $W|_{X'}=\mathrm{Rel}(X')^{\perp_{\rm bil}}$. Minimality of $X'$ forces $\phi(\nu)=0$ for every relation $\nu$ with a zero coordinate. In a 2-dimensional $S\ni\lambda$, each $e_x|_S$ is nonzero, since otherwise $\lambda_x=0$ and $\phi(\lambda)=0$. So $\ker e_x|_S=\ker\phi|_S$ as lines, every $e_x$ vanishes on a nonzero $\nu\in S\cap\ker\phi$, and $\nu=0$, a contradiction. Hence $|X'|=D_{X'}+1\le D+1$. Correct.
- Contraction. $\|z-w\|\ge\|(z-w)|_X\|$ for every $w$, so $\mathrm{dist}(z,W)\ge\mathrm{dist}(z|_X,W|_X)$. Correct.
- Projector. $B$ has full row rank $D_X$, and its rows are $\bar s_{i_j}|_X$. Then $B^*(BB^*)^{-1}B$ is the orthogonal projector onto $\mathrm{range}(B^*)=\mathrm{span}\{s_{i_j}|_X\}=W|_X$; this is why the rows are conjugated. Correct.
- Integrality. $(BB^*)_{jk}=\sum_x\bar s_{i_j}(x)s_{i_k}(x)\in\mathbb Z[i]$, and $BB^*$ is Hermitian positive definite. So $\Delta=\det BB^*\in\mathbb Z[i]\cap\mathbb R_{>0}=\mathbb Z_{\ge1}$. The adjugate has entries in $\mathbb Z[i]$ and $Bz\in\mathbb Z[i]^{D_X}$. Therefore $\Delta\,\mathrm{dist}^2=\Delta\|z\|^2-(Bz)^*\mathrm{adj}(BB^*)(Bz)$ is a real Gaussian integer, that is an integer, and it is $\ge0$. It is nonzero because $z|_X\notin W|_X$. So $\mathrm{dist}^2\ge1/\Delta$. Correct.
- Hadamard. $\Delta$ is the Gram determinant of the rows of $B$, so $\Delta\le\prod_j\|\text{row}_j\|^2\le|X|^{D_X}=(D_X+1)^{D_X}\le(D+1)^D$. This uses that the values have modulus $\le1$. Correct.
- Edge case $D=0$: $\mathrm{sep}=1=(0+1)^0$. Correct.

### Item 4

- Upper bound. Here $z\notin W$, so $\langle\cdot,z\rangle$ is a nonzero complex functional on $U$, by the same argument as Lemma 0.1. One of the $n$ short independent vectors of Item 2 does not lie in its kernel. So $h(z)\le n/\mathrm{sep}\le2N/\mathrm{sep}$. The minimum defining $h$ exists because $L$ is discrete and the set is nonempty. Correct.
- Lower bound. For $\lambda\in L$ with $\langle\lambda,z^*\rangle\ne0$, this value is a nonzero Gaussian integer, so its modulus is $\ge1$. With $w\in W$ nearest to $z^*$: $1\le|\langle\lambda,z^*-w\rangle|\le\sum_x|\lambda_x||(z^*-w)_x|\le\|\lambda\|_2\,\mathrm{sep}$. So $h(z^*)\ge1/\mathrm{sep}$. Correct. In fact $h(z)\ge1/\mathrm{dist}(z,W)$ for every $z$. The statement claims less, which is fine.

### Hand check $m=1$

$W=\mathrm{span}\{(1,1)\}$ and $U=\mathbb C(1,-1)$. As a real lattice, $L=\mathbb Z(1,-1)\oplus\mathbb Z(i,-i)$; the two generators are orthogonal ($\mathrm{Re}(-2i)=0$) and both have norm $\sqrt2$. So $L^*$ is generated by $(1,-1)/2$ and $(i,-i)/2$, and $\lambda_1(L^*)=2^{-1/2}$.

Directly, $\mathrm{dist}(z,W)=|z_0-z_1|/\sqrt2$, whose least nonzero value is $2^{-1/2}$. So $\mathrm{sep}=2^{-1/2}$ and Item 1 is confirmed.

- Item 3 gives $(1+1)^{-1/2}=2^{-1/2}$, with equality.
- Banaszczyk: $\lambda_2(L)\lambda_1(L^*)=\sqrt2\cdot2^{-1/2}=1\le2$.
- Item 2 gives $2^{-1}2^{-11/2}=2^{-13/2}\approx0.011$. The true distance is $\sqrt{1-(2+\sqrt2)/4}=\sin(\pi/8)\approx0.383$.
- Item 4 with $z^*=(1,0)$: $h(z^*)=\|(1,-1)\|=\sqrt2=1/\mathrm{sep}$ (equality), and $\sqrt2\le2N/\mathrm{sep}=4\sqrt2$.

### Issues

- R1 (minor, wording of the immutable statement). "$W$ the complex span of functions on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$" literally means the span of all such functions, which is $\mathbb C^N$ (delta functions qualify). The intended meaning is the span of a given family $s_1,\dots,s_R$ of such functions, as in the proof (Section 0) and as $D=\dim W$ suggests. Every item holds for any such family; nothing uses the stabilizer structure beyond Gaussian-integer values of modulus $\le1$. If a precise restatement is wanted, supersede the card with the wording "the span of a family".
- R2 (minor). Item 1 needs $W\ne\mathbb C^N$; otherwise $\mathrm{sep}$ is a minimum over the empty set and $L^*=\{0\}$. Items 2 and 4 imply this through their hypotheses ($T^{\otimes m}\notin W$, $z\notin W$). Item 3 holds trivially with the convention $\min\emptyset=+\infty$.
- R3 (remark). Banaszczyk's theorem is an external, published result and is cited correctly, as the Description says. The constant can be sharpened from $2N$ to $n=2(N-D)$; the card's $2N$ is valid.
- No serious issue found. The statement claims no more than is proved.

Verdict: Correct with minor remarks

# 05-referee-s46984

## Referee report: S46984 (reduction SEP$_2$ implies E$_2$)

Referee: fresh, independent context, 2026-12-07. Checked: the Statement of S46984, its Description, and Corollary 4.1 in `attacks/auto-S44741-certificate-height/README.md#01-agent-height` (section 4), against S46982 (Statement taken as given, as instructed), S41570, S0040, S46983 and S44741. No computation was needed.

### Summary

The Statement is a correct, short consequence of S46982(2), S41570 and the definition of $\chi_\delta$ in S0040. Its hypothesis is word for word S46983 answered yes, and its conclusion implies S44741 with the same $\epsilon$. The remarks below concern only the wording of the Description. The card is correct only if S46982(2) is, and S46982 is still unrefereed.

### Item-by-item checks

1. **The hypothesis matches S46983.** S46983 asks whether there is $\epsilon>0$ such that, for all large $m$, every complex span $W$ of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits (scaled to $\{0,\pm1,\pm i\}$-valued functions) has $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$. S46984 assumes exactly this, with the same quantifiers ($\exists\epsilon$, then all large $m$, then every $W$), the same threshold and the same $\mathrm{sep}$. The only difference is the parenthetical about scaling, and it changes nothing (item 5). OK.

2. **$T^{\otimes m}\notin W$.** S41570 states $c_T>0$: there is $c>0$ with $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$. For large $m$, $2^{cm}>m^{2+\epsilon}$. If $T^{\otimes m}$ were in a span of at most $m^{2+\epsilon}$ stabilizer states, we would have $\chi(T^{\otimes m})\le m^{2+\epsilon}$, a contradiction. So $T^{\otimes m}\notin W$ (equivalently $\tau\notin W$), which is the hypothesis of S46982(2). S41570 is refereed. OK.

3. **Arithmetic.** From $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$ we get $\mathrm{sep}(W)^2\ge2^{-m^2+4m}$. Multiplying by $2^{-7m/2-2}$ gives $2^{-m^2+4m-7m/2-2}=2^{-m^2+m/2-2}$. This is $>2^{-m^2}$ iff $m/2-2>0$, iff $m\ge5$, and the inequality is strict. OK. (The scale is consistent: S46982(2) bounds the distance from the unit vector $T^{\otimes m}=2^{-m/2}\tau$, and Theorem 3.2 of the agent file includes the factor $2^{-m/2}$.)

4. **Conclusion and the definition of $\chi_\delta$.** S0040 defines $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, where $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ over sets $S$ of $M$ stabilizer states. For a unit vector $\psi$, $\|P_S\psi\|^2=1-\mathrm{dist}(\psi,\mathrm{span}\,S)^2$. So $\mathrm{cap}_M(\psi)\ge1-\delta^2$ iff some $S$ of size $M$ has $\mathrm{dist}(\psi,\mathrm{span}\,S)\le\delta$ (the maximum is over a finite set, so it is attained). Take $\delta=2^{-m^2}$ and any integer $M\le m^{2+\epsilon}$. Then every such span lies at distance $>\delta$ by items 2 and 3, so $\mathrm{cap}_M<1-\delta^2$ and $\chi_\delta(T^{\otimes m})>m^{2+\epsilon}$. This is stronger than S44741, which asks for $\ge m^{2+\epsilon}$ with some $\epsilon>0$ for large $m$, and the same $\epsilon$ works. OK.

5. **Scaling.** Up to a global phase, a stabilizer state is $2^{-k/2}\sum_{x\in A}i^{l(x)}(-1)^{q(x)}|x\rangle$ with $A$ affine of dimension $k$. Multiplying it by $2^{k/2}$ and removing the global phase gives a $\{0,\pm1,\pm i\}$-valued function. Nonzero rescaling of generators does not change their span, and $\mathrm{sep}(W)$ and $\mathrm{dist}(\cdot,W)$ depend only on the subspace $W$. So S46982 applies to $W$ as it appears in S46984. OK.

6. **No overclaim.** The Statement is exactly Corollary 4.1 of the agent file: a fixed $\epsilon$ in, the same $\epsilon$ out, for all large $m$. The proof uses nothing beyond what is listed: `uses` [S0040, S41570, S46982], `assumes` [S46983], `concludes` [S44741]. The Description claims nothing about the truth of SEP$_2$. OK.

### Issues

Minor (Description only, the Statement is unaffected):

- (a) The Description says "$\chi_\delta(\psi)\le M$ exactly when some span of $M$ stabilizer states is within distance $\delta$". Read literally, S0040 takes sets of exactly $M$ states. The equivalence with "at most $M$" needs the remark that $\mathrm{cap}_M$ is nondecreasing in $M$ (adding states only enlarges the span), or the reading of S0040 used in item 4. This is harmless.
- (b) The proof says "$T^{\otimes m}\notin W$" for every relevant $W$ but does not state the quantifier "every span of at most $m^{2+\epsilon}$ stabilizer states" explicitly. The agent file does ("Let $W$ be a span of..."). This is cosmetic.
- (c) Dependencies. The card inherits the status of S41570, which rests on Liu–Zhou and the inputs checked under S41565. That dependency is natural: any proof of E$_2$ implies the exact bound $\chi(T^{\otimes m})>m^{2+\epsilon}$, so some superquadratic exact lower bound must enter somewhere. The card also inherits S46982(2), the Banaszczyk transference step, which is refereed separately and was taken as given here.

No serious issues.

Verdict: Correct with minor remarks

# 06-referee-s46985

## Referee report: S46985

Card: `ledger/cards/S46985-lattice-separation-of-a-stabilizer-family-bounds-its-distance-from-T-powers.md`
Proof: `attacks/auto-S44741-certificate-height/README.md`, 01-agent-height, section 3 (Lemma 3.1, Theorem 3.2, Propositions 3.3, 3.4), with Lemmas 0.1, 0.2.

### Summary

I read the Statement literally and checked all four items against Lemma 0.1, Lemma 0.2, Lemma 3.1, Theorem 3.2 and Propositions 3.3 and 3.4 of the proof, recomputing every step. All four items are proved as stated. The only inputs from outside the repository are Banaszczyk's transference theorem (stated correctly) and standard linear algebra. The proof never uses the stabilizer structure of the $s_i$, only that their values lie in $\mathbb Z[i]$ and have modulus at most 1. That matches the Statement, which assumes only values in $\{0,\pm1,\pm i\}$. The Statement does not claim more than the proof gives. My remarks are expository: the proof leaves attainment and positivity in item 1, and the primitivity of $L$, implicit.

Conventions I used: $\langle a,b\rangle_{\mathbb R}=\mathrm{Re}\sum_xa_x\bar b_x$ on $\mathbb C^N=\mathbb R^{2N}$, so $\|\cdot\|_2$ is both the Hermitian and the real Euclidean norm. The pairing $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$ is bilinear. $U=\{\lambda\in\mathbb C^N:\langle\lambda,s_i\rangle=0\ \forall i\}$ and $L=U\cap\mathbb Z[i]^N$.

### Item-by-item checks

#### Item 1

*$U$ and its complement.* $\sum_x\lambda_xs_i(x)=\sum_x\lambda_x\overline{\bar s_i(x)}$, so $U$ is the Hermitian orthogonal complement of $\overline W$. It is a complex subspace of complex dimension $N-D$, because the bilinear annihilator of a $D$-dimensional space has dimension $N-D$. For a complex subspace $V$, Hermitian and real orthogonality coincide: if $\mathrm{Re}\langle\lambda,v\rangle=0$ for all $v\in V$, then applying this to $iv$ gives $\mathrm{Im}\langle\lambda,v\rangle=0$ as well. Hence $U^{\perp_{\mathbb R}}=\overline W$. This is Lemma 3.1(a), and it is correct.

*$L$ is primitive and spans $U$.* $L=U\cap\mathbb Z^{2N}$ is the intersection of a real subspace with $\mathbb Z^{2N}$, so it is saturated (primitive). The proof asserts this without comment, which is acceptable. By Lemma 0.1, $U$ is cut out by equations with coefficients in $\mathbb Q(i)$, so it has a $\mathbb C$-basis $b_1,\dots,b_{N-D}\in\mathbb Q(i)^N$, and clearing denominators puts the basis in $L$. Since $U$ is complex and $i\mathbb Z[i]^N=\mathbb Z[i]^N$, we have $iL=L$. So $b_j,ib_j$ is a real basis of $U$ inside $L$. Hence $L$ has rank $n=2(N-D)$ and spans $U$ over $\mathbb R$. Correct.

*Dual lattice.* Let $L^*=\{y\in U:\langle y,\lambda\rangle_{\mathbb R}\in\mathbb Z\ \forall\lambda\in L\}$.
- $\pi_U(\mathbb Z^{2N})\subseteq L^*$, because $\langle\pi_Uz,\lambda\rangle=\langle z,\lambda\rangle$ for $\lambda\in U$.
- Conversely, $\mathbb Z^{2N}/L$ is torsion-free and finitely generated, hence free, so $\mathbb Z^{2N}=L\oplus C$. A $\phi\in L^*$ defines a homomorphism $L\to\mathbb Z$. Extend it by $0$ on $C$; since the standard basis is self-dual, the extension is $\langle z,\cdot\rangle$ for some $z\in\mathbb Z^{2N}$. Then $\pi_Uz-\phi\in U$ is orthogonal to $L$, which spans $U$, so $\pi_Uz=\phi$.

This is Lemma 3.1(b), and it is correct.

*$\lambda_1(L^*)=\mathrm{sep}(W)$.* Since $U^\perp=\overline W$, we have $\|\pi_Uz\|=\mathrm{dist}(z,\overline W)$, and $\pi_Uz\ne0$ iff $z\notin\overline W$. Complex conjugation is an isometry of $\mathbb C^N$ that maps $\overline W$ onto $W$ and permutes $\mathbb Z[i]^N$. So the set of nonzero lengths in $L^*$ equals $\{\mathrm{dist}(z,W):z\in\mathbb Z[i]^N\setminus W\}$. $L^*$ is a full-rank lattice in $U\ne0$, hence discrete. Its minimum is therefore attained and positive, and that gives attainment and positivity of $\mathrm{sep}(W)$: if $\pi_Uz$ is a shortest vector, then $\bar z$ attains $\mathrm{sep}$. The proof states this only through "Lemma 3.1 identifies it with the minimum of a lattice"; the step is immediate.

*Is $W\ne\mathbb C^N$ exactly what is needed?* Yes. $\mathbb Z[i]^N$ spans $\mathbb C^N$, so the set $\{z\in\mathbb Z[i]^N:z\notin W\}$ is nonempty iff $W\ne\mathbb C^N$. Without the assumption, $\mathrm{sep}$ is a minimum over the empty set. Also $L=0$ and $\lambda_1(L^*)$ is undefined. With the assumption, $U\ne0$. So the hypothesis is both necessary for the definitions and sufficient for the proof.

#### Item 2

*Transference.* The theorem I checked against is Banaszczyk (Math. Ann. 296 (1993), 625-635): for a lattice $\Lambda$ of rank $n$ and its dual $\Lambda^*$, taken in the span of $\Lambda$, $1\le\lambda_i(\Lambda)\lambda_{n-i+1}(\Lambda^*)\le n$ for $1\le i\le n$. At $i=n$ this gives $\lambda_n(L)\lambda_1(L^*)\le n$. Here $n=2(N-D)\le2N$, and by item 1, $\lambda_1(L^*)=\mathrm{sep}(W)$. So $\lambda_n(L)\le2N/\mathrm{sep}(W)$, and by definition of the successive minima $L$ has $n$ real-linearly independent vectors of length at most $\lambda_n(L)$.

*One of them does not kill $\tau_m$.* $U_\tau=\{\lambda\in U:\langle\lambda,\tau\rangle=0\}$ is the kernel of a $\mathbb C$-linear functional on $U$, so it is a real subspace. It is proper:
- the bilinear annihilator of $U=W^{\perp_{\rm bil}}$ contains $W$ and has dimension $N-(N-D)=D$, so it equals $W$;
- hence $U_\tau=U$ would put $\tau\in W$, which is excluded because $T^{\otimes m}=2^{-m/2}\tau\notin W$.

Lemma 0.1 makes the same point at the level of $L$. $n$ independent vectors span $U$ (real dimension $n$), so they cannot all lie in $U_\tau$. This gives $\lambda\in L$ with $\langle\lambda,\tau\rangle\ne0$ and $\|\lambda\|_2\le2N/\mathrm{sep}$.

*Norms.* Cauchy-Schwarz over $N$ coordinates gives $\|\lambda\|_1=\sum_x|\lambda_x|\le\sqrt N\|\lambda\|_2\le2N^{3/2}/\mathrm{sep}$. This is the $\|\cdot\|_1$ of [[S41585]], with complex moduli, which is what its proof ($|p|+|q|\le\|\lambda\|_1$) uses.

*Applying [[S41585]](1).* For every $g\in W$, $\|g-\tau\|_2\ge\|g-\tau\|_\infty\ge\max_{\mathrm{supp}\lambda}|g-\tau|\ge\|\lambda\|_1^{-2}\ge\mathrm{sep}^2/(4N^3)$. I re-derived [[S41585]](1) as a sanity check (it is refereed). With $p,q$ the even- and odd-weight sums, $p^2-iq^2$ is a nonzero Gaussian integer. So $|p+\zeta q|\ge1/|p-\zeta q|\ge1/\|\lambda\|_1$, and $|p+\zeta q|=|\langle\lambda,\tau-g\rangle|\le\|\lambda\|_1\max|g-\tau|$.

*Final factor.* $W$ is a subspace, so $\mathrm{dist}(2^{-m/2}\tau,W)=2^{-m/2}\mathrm{dist}(\tau,W)\ge2^{-m/2}\mathrm{sep}^2/(4\cdot2^{3m})=\mathrm{sep}^2\,2^{-7m/2-2}$. Correct.

The constant could be improved: $n\le2(N-1)$, and with $\|\lambda\|_1\le\sqrt{|\mathrm{supp}\lambda|}\,\|\lambda\|_2$. The stated bound needs neither.

#### Item 3

Fix $z\in\mathbb Z[i]^N\setminus W$.

*Circuit (Lemma 0.2 with $X=\mathbb F_2^m$).* Take $X'$ minimal with $z|_{X'}\notin W|_{X'}$.
- $\mathrm{Rel}(X')$ has dimension $|X'|-D_{X'}$, and $W|_{X'}=\mathrm{Rel}(X')^{\perp_{\rm bil}}$, so some $\lambda\in\mathrm{Rel}(X')$ has $\phi(\lambda)=\langle\lambda,z\rangle\ne0$.
- By minimality, every $\nu\in\mathrm{Rel}(X')$ with a zero coordinate has $\phi(\nu)=0$: dropping that point keeps $\nu$ a relation, so $\phi(\nu)\ne0$ would witness $z\notin W$ on a smaller set. In particular every $\lambda_x\ne0$.
- Suppose $\dim\mathrm{Rel}(X')\ge2$, and take a plane $S\ni\lambda$. Each $e_x|_S$ is nonzero, and $\ker e_x|_S\subseteq\ker\phi|_S$, with both kernels lines. So each $e_x|_S$ is a multiple of $\phi|_S$, and a nonzero $\nu\in S\cap\ker\phi$ would vanish in every coordinate, a contradiction.

So $|X'|=D_{X'}+1\le D+1$. The degenerate cases ($|X'|=1$, $D_{X'}=0$) fit the argument. Correct.

*Contraction.* $\|z-w\|\ge\|(z-w)|_X\|$, so $\mathrm{dist}(z,W)\ge\mathrm{dist}(z|_X,W|_X)$. Correct.

*Gram integrality.* Let $B$ have rows $\bar s_{i_j}|_X$ for a basis of $W|_X$. Then the column space of $B^*$ is $W|_X$, and $P=B^*(BB^*)^{-1}B$ is the orthogonal projector onto it. $BB^*$ is Hermitian positive definite with entries $\sum_x\bar s_j(x)s_k(x)\in\mathbb Z[i]$, so $\Delta=\det BB^*\in\mathbb R_{>0}\cap\mathbb Z[i]=\mathbb Z_{\ge1}$. Then $\Delta\,\mathrm{dist}^2=\Delta\|z\|^2-(Bz)^*\mathrm{adj}(BB^*)(Bz)$ is real and lies in $\mathbb Z[i]$, because $Bz\in\mathbb Z[i]^{D_X}$ and $\mathrm{adj}$ has Gaussian-integer entries. So it is a nonnegative integer, and it is positive because $z|_X\notin W|_X$.

*Hadamard.* Each row of $B$ has at most $|X|=D_X+1$ nonzero entries, each of modulus at most 1, so $\Delta\le\prod_j\|s_{i_j}|_X\|^2\le(D_X+1)^{D_X}\le(D+1)^D$, using $D_X\le D$. Hence $\mathrm{dist}(z,W)\ge\Delta^{-1/2}\ge(D+1)^{-D/2}$ for every admissible $z$. Correct.

#### Item 4

*Upper bound.* For $z\in\mathbb Z[i]^N\setminus W$, $U_z=\{\lambda\in U:\langle\lambda,z\rangle=0\}$ is a proper real subspace by the same annihilator argument. Among $n$ independent vectors of length at most $\lambda_n(L)\le n/\mathrm{sep}\le2N/\mathrm{sep}$, one lies outside $U_z$. $L$ is discrete, so the minimum defining $h(z)$ exists, and $h(z)\le2N/\mathrm{sep}$. Correct.

*Lower bound.* Let $z^*$ attain $\mathrm{sep}$ (it exists by item 1). Take $\lambda\in L$ with $\langle\lambda,z^*\rangle\ne0$. Then $\langle\lambda,z^*\rangle\in\mathbb Z[i]\setminus0$, so it has modulus at least 1. Since $\lambda$ kills $W$, $\langle\lambda,z^*\rangle=\langle\lambda,z^*-w\rangle$ for the nearest $w\in W$. Cauchy-Schwarz gives $|\sum_x\lambda_x(z^*-w)_x|\le\|\lambda\|_2\|z^*-w\|_2=\|\lambda\|_2\,\mathrm{sep}$ (it holds for the bilinear pairing, through $\sum|\lambda_x||b_x|$). So $\|\lambda\|_2\ge1/\mathrm{sep}$, and $h(z^*)\ge1/\mathrm{sep}$. Correct.

#### Hand check $m=1$

Take $N=2$, $W=\mathrm{span}\{(1,1)\}$, $D=1$.
- $U=\mathbb C(1,-1)$, $L=\mathbb Z[i](1,-1)$. In $\mathbb R^4$ it is generated by $(1,-1)$ and $(i,-i)$, which are orthogonal and of length $\sqrt2$. So $L^*$ is generated by $(1,-1)/2$ and $(i,-i)/2$, and $\lambda_1(L^*)=1/\sqrt2$.
- Directly, $\mathrm{dist}(z,W)=|z_0-z_1|/\sqrt2$, which is at least $1/\sqrt2$ for $z_0\ne z_1$ in $\mathbb Z[i]$, with equality at $z=(1,0)$. So $\mathrm{sep}=2^{-1/2}=\lambda_1(L^*)$ (item 1), and $\pi_U(1,0)=(1,-1)/2$.
- Item 3 gives $(D+1)^{-D/2}=2^{-1/2}$: equality.
- Item 2: $\mathrm{dist}(T,W)=|1-\zeta|/2=\sin(\pi/8)\approx0.383$, which is at least $2^{-1}2^{-11/2}\approx0.011$.
- Item 4: $h((1,0))=\|(1,-1)\|=\sqrt2$, which lies in $[1/\mathrm{sep},2N/\mathrm{sep}]=[\sqrt2,4\sqrt2]$. The lower bound is attained.

### Issues

No serious issues. Minor remarks:
1. Item 1's "attained and positive" is not argued separately in the proof. It follows from $\mathrm{sep}=\lambda_1(L^*)$ and the discreteness of $L^*$, as written out above. A sentence in the proof would close this.
2. The primitivity of $L$ ($=U\cap\mathbb Z^{2N}$, hence saturated) and the splitting $\mathbb Z^{2N}=L\oplus C$ are standard but stated without justification.
3. Banaszczyk's theorem is cited by name only. The Evidence or Description should give the reference (Math. Ann. 296 (1993)) and the exact form $\lambda_i(\Lambda)\lambda_{n-i+1}(\Lambda^*)\le n$.
4. The proof is section 3 of an agent file with $W$ described as "a family $s_1,\dots,s_R$". The Statement correctly says that $W$ is the span of a given family with $W\ne\mathbb C^N$, which fixes the defect of [[S46982]]. No stabilizer structure is used, and none is claimed.

The Statement claims nothing beyond what is proved. The Description's remark that $2N$ can be sharpened to $2(N-D)$ is also correct ($n=2(N-D)$), but it is not part of the Statement.

Verdict: Correct with minor remarks

# 08-referee-s46986

## Referee report on S46986 (independent)

Card: `ledger/cards/S46986-padded-growth-gadgets-have-exponentially-small-lattice-separation-so-SEP2-fails.md`
Proof: `attacks/auto-S44741-certificate-height/README.md#07-agent-sep2-fails`
Referee: fresh agent, 2026-12-07. Read: the card, the proof file, the Statements of S41605, S46985, S0001 (via dossier), S46983, S46984.

### 1. Statement as read

Item 1: for $2\le d\le m$, $n=2^{d-2}$, there are $R=2^d-1$ linearly independent stabilizer functions on $\mathbb F_2^m$, values in $\{0,\pm1\}$, span $W\ne\mathbb C^N$, with $\mathrm{sep}(W)\le(\frac32(9^n-1))^{-1/2}<3^{-n}=3^{-(\dim W+1)/4}$.
Item 2: for every $m\ge8$ a span of fewer than $3m^2$ stabilizer states with $\mathrm{sep}(W)<2^{-0.51m^2}$; and for every $\epsilon>0$ and large $m$, a span of at most $m^{2+\epsilon}$ states with $\mathrm{sep}(W)<2^{-m^2/2+2m}$.
$\mathrm{sep}$ is that of S46985: $\min\{\mathrm{dist}_2(z,W):z\in\mathbb Z[i]^N\setminus W\}$, for a given family with $W\ne\mathbb C^N$.

### 2. Cited cards and their application

- S41605 (refereed, taken as given): on $\mathbb F_2^d$, $d\ge2$, $R=2^d-1$ linearly independent stabilizer functions with span $W_d$, $\delta_{a_1}\notin W_d$, $\mathrm{dist}_2(\delta_{a_1},W_d)=(\frac32(9^n-1))^{-1/2}$. Used with exactly these hypotheses ($d\ge2$). Correct application.
- S46985: used only for the definition of $\mathrm{sep}$ and, in the Description, items (2) and (3). The card's family satisfies the hypotheses of S46985 (values in $\{0,\pm1\}\subset\{0,\pm1,\pm i\}$, $W\ne\mathbb C^N$). Correct.
- S0001: only the notion of stabilizer state; tensor products of stabilizer states are stabilizer states (standard). Correct.

### 3. Padded functions are stabilizer functions with values in {0,+-1}

The S41605 family (Description of S41605): $f_t=\delta_{a_t}+\delta_{b_t}+\delta_{c_t}-\delta_{d_t}$ on the coset $F_t$ of $\langle e_1,e_2\rangle$, a quadratic sign $(-1)^{x_1x_2}$ on a 2-flat, hence a stabilizer function; $p_t,p'_t$ and the links $\delta_{d_t}-\delta_{a_{t+1}}$ are signed indicators of 2-point sets, and every 2-point set $\{u,v\}$ is the affine line $u+\langle u+v\rangle$, with a sign that is affine (constant times $(-1)^{\text{linear}}$) on it, hence stabilizer. All values lie in $\{0,\pm1\}$.
$s'_i=s_i\otimes\delta_0$ is the amplitude function of (stabilizer state on $d$ qubits)$\otimes|0^{m-d}\rangle$, a stabilizer state on $m$ qubits, with the same value set. Tensoring with a fixed nonzero vector is injective and linear, so the $s'_i$ are linearly independent and $\dim W=R$. $R=2^d-1<2^d\le2^m=N$, so $W\ne\mathbb C^N$. Verified.

### 4. The vector delta_(a_1,0): Gaussian integer, outside W, distance

$z=\delta_{(a_1,0)}$ has entries in $\{0,1\}\subset\mathbb Z[i]$. Every $w\in W$ and $z$ vanish off $C=\mathbb F_2^d\times\{0\}$, so $\|z-w\|_2^2$ is computed on $C$, where $z|_C=\delta_{a_1}$ and $W|_C=W_d$ (restriction is a bijection $W\to W_d$). Hence $\mathrm{dist}_2(z,W)=\mathrm{dist}_2(\delta_{a_1},W_d)=(\frac32(9^n-1))^{-1/2}>0$, so $z\notin W$, and $\mathrm{sep}(W)\le\mathrm{dist}_2(z,W)$ by the definition. Verified.

### 5. Numerics

- $\frac32(9^n-1)\ge\frac43 9^n\iff9^n-1\ge\frac89 9^n\iff9^{n-1}\ge1\iff n\ge1$; $n=2^{d-2}\ge1$ for $d\ge2$. So the distance is $\le(\frac34)^{1/2}3^{-n}<3^{-n}$. Verified.
- $\dim W=R=2^d-1=4\cdot2^{d-2}-1=4n-1$, so $(\dim W+1)/4=n$. Verified.
- $d$ least integer with $2^d\ge1.3m^2$: minimality gives $2^{d-1}<1.3m^2$, so $2^d<2.6m^2$ and $R<2.6m^2<3m^2$. Verified.
- $d\le m$: suffices that $2^m\ge1.3m^2$; at $m=8$, $256\ge83.2$ (the proof checks the stronger $2.6m^2=166.4\le256$), and $2^m/m^2$ is increasing for $m\ge3$ since $2m^2\ge(m+1)^2\iff m\ge1+\sqrt2$. In fact $d\le m-1$ for $m\ge8$ ($2^{m-1}\ge1.3m^2$, $128\ge83.2$ at $m=8$). $d\ge2$: $2^d\ge83.2$ forces $d\ge7$. Verified.
- $n=2^d/4\ge1.3m^2/4=0.325m^2$. $0.325\log_23=0.325\times1.5849625\ldots=0.515113\ldots>0.515>0.51$. So $\mathrm{sep}<3^{-n}\le3^{-0.325m^2}=2^{-0.51511m^2}<2^{-0.51m^2}$. Verified (the proof's "$0.325\cdot1.5849=0.5151$" is $0.51509$ rounded; still $>0.515$).
- $0.51m^2>m^2/2-2m\iff0.01m^2+2m>0$, true for $m\ge1$. Verified.
- $3m^2\le m^{2+\epsilon}\iff m\ge3^{1/\epsilon}$. Verified.

### 6. Item 2 versus S46983

S46983 asks: is there $\epsilon>0$ such that for all sufficiently large $m$ every complex span of at most $m^{2+\epsilon}$ stabilizer states (scaled to $\{0,\pm1,\pm i\}$) has $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$? Its negation is: for every $\epsilon>0$ there are infinitely many $m$ with a span of at most $m^{2+\epsilon}$ states and $\mathrm{sep}<2^{-m^2/2+2m}$. Item 2 gives this for every $\epsilon$ and all $m\ge\max(8,3^{1/\epsilon})$, which is stronger. The spans of item 2 are spans of stabilizer states with values in $\{0,\pm1\}$, $W\ne\mathbb C^N$, so they are in the scope of the question. The answer to S46983 is therefore no. Verified.

One literal-reading point: S46983 takes $\mathrm{sep}$ "as in [[S46982]]", a deprecated card whose sealed Statement, read literally, set $W=\mathbb C^N$ (S46985 Description). Under that literal reading $\mathrm{sep}$ is a minimum over the empty set and the question is ill-posed; S46983's History records that the intended definition is the per-span one, identical in S46985. Against that intended reading item 2 is a negative answer. This is a defect of S46983's wording, not of S46986.

### 7. Description claims

- "S46984 is correct but has a false hypothesis": the hypothesis of S46984 is verbatim SEP$_2$ answered yes (for some $\epsilon$ and all large $m$); item 2 refutes it for every $\epsilon$. Accurate.
- "No uniform lower bound on sep over spans of $m^{2+\epsilon}$ states can prove E$_2$ through S46985(2)": the spans of item 2 have fewer than $3m^2\le m^{2+\epsilon}$ states, so any uniform lower bound is below $2^{-0.51m^2}$, and S46985(2) then yields at most $2^{-1.02m^2-7m/2-2}<2^{-m^2}$. Accurate.
- "The Hadamard bound $(D+1)^{-D/2}$ is sharp up to the factor $\log_2(D+1)$ in the exponent": lower exponent $\frac D2\log_2(D+1)$, upper exponent from item 1 $\frac{\log_23}{4}(D+1)$; the ratio is $\frac{2}{\log_23}\frac{D}{D+1}\log_2(D+1)\approx1.26\log_2(D+1)$. So the gap is a factor $\Theta(\log(D+1))$, not literally $\log_2(D+1)$, and it is shown only along $D=2^d-1$. Accurate up to a constant; see remark 1.
- "It does not refute E$_2$": correct as a disclaimer. The card proves no upper bound on $\mathrm{dist}(T^{\otimes m},W)$; for the item 2 spans $d\le m-1$, $W$ lives on a proper subcube, $\tau_m$ (unnormalised, entries of modulus 1) is at sup distance exactly 1 from $W$ (attained by $w=0$, forced off the subcube), and the bad integer direction $z$ is a point mass inside the subcube. Accurate (in the unnormalised scale; for item 1 with $d=m$ the subcube remark does not apply, but the Description speaks of the item 2 spans).
- "Foreshadowed by S41605": S41605's Description does say that strategies showing integer targets cannot be approached fail, and its Corollary 6.2 is the same padding. Accurate; the card's novelty claim ("none beyond explicit parameters") is fair.

### Errors and gaps

None. Every step of items 1 and 2 follows from S41605 (applied with $d\ge2$) and the definition of $\mathrm{sep}$ in S46985, and every numerical step checks.

### Minor remarks

1. "Sharp up to the factor $\log_2(D+1)$ in the exponent" (Description and proof item 2) would read better as "up to a factor $O(\log(D+1))$ in the exponent" (the constant is $2/\log_23\approx1.26$), and it is exhibited only for $D$ of the form $2^d-1$ (the card claims nothing for other $D$).
2. Proof (3): "$0.325\cdot1.5849=0.5151$" is $0.51509$; harmless since it exceeds $0.515$.
3. Proof (3) checks $2.6m^2\le2^m$ where $1.3m^2\le2^m$ suffices; harmless.
4. The sup-distance-1 remark is in the unnormalised scale of S41605; for unit vectors it is $2^{-m/2}$. Saying so would avoid confusion with S46985(2), which uses $T^{\otimes m}$ normalised.
5. S46983 still cites the deprecated S46982 for $\mathrm{sep}$ in its sealed Statement; the coordinator may want the refutation recorded against the intended (S46985) definition in S46983's History.

Verdict: Correct with minor remarks
