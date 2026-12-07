# Referee report: S46981

Card: `ledger/cards/S46981-spark-limits-of-the-local-closure-method-at-error-2-to-the-minus-m-squared.md`
Proof: `attacks/auto-S44741-certificate-height/01-agent-height.md`, Section 2 (Lemma 2.1, Proposition 2.2, Corollary 2.3, Proposition 2.4, Remark 2.5), with the notation of Sections 0 and 1.
Referee: independent, written from the card and proof file only. No computation.

## Summary

All four items of the Statement hold as stated, and the proofs in Section 2 are correct. I re-derived the induction of item 2, the extremal convolution, the Fourier coefficients of $\tau_m$, the dimension count, the full certificate $\chi_a$ with $|a|=r+1$, and the pigeonhole with its asymptotics. The remarks below are about presentation. One fact the proof uses without saying it is $r<m$, which I checked for every $m\ge1$. The Description says a little more than the Statement does.

## Item-by-item checks

### Item 1
For $|X|\le K<\mathrm{spark}(W)$ the only relation of $W$ supported in $X$ is $0$. The annihilator of $W|_X$ in $\mathbb C^X$ is exactly that set of relations, so $W|_X=\mathbb C^X$, and every $f$ lies in $V_K(W)$. Correct.

### Item 2
The characters are stabilizer states: $(-1)^{a\cdot x}=2^{m/2}\langle x|H^{\otimes m}|a\rangle$, and $H^{\otimes m}|a\rangle$ is a Clifford image of a basis state. Its values are $\pm1\in\{0,\pm1,\pm i\}$. Distinct $a$ give orthogonal states, so $\dim W_r=R_r=\sum_{j\le r}\binom mj$. The characters are real, so bilinear and Hermitian orthogonality agree.

Induction. Split $x=(x',x_m)$. Then $\langle\lambda,\chi_{(a',a_m)}\rangle=\langle\lambda^{(0)}+(-1)^{a_m}\lambda^{(1)},\chi_{a'}\rangle$. So $\mu=\lambda^{(0)}+\lambda^{(1)}$ is orthogonal to degree $\le r$ and $\nu=\lambda^{(0)}-\lambda^{(1)}$ to degree $\le r-1$, both on $m-1$ variables.
- If $\mu\ne0$, then $|\mathrm{supp}\,\lambda|=|\mathrm{supp}\,\lambda^{(0)}|+|\mathrm{supp}\,\lambda^{(1)}|\ge|\mathrm{supp}\,\mu|\ge2^{r+1}$.
- If $\mu=0$, then $\lambda^{(1)}=-\lambda^{(0)}$ and $\nu=2\lambda^{(0)}\ne0$, so $|\mathrm{supp}\,\lambda|=2|\mathrm{supp}\,\lambda^{(0)}|\ge2^{r+1}$.

The base cases ($r=-1$: bound $1$; $m=0$, $r\ge0$: $\lambda=0$) are right. For $r\ge m$ the claim is vacuous, which is consistent: no nonzero $\lambda$ exists, and the induction delivers that.

Extremal example, for $r<m$: $\prod_{j=1}^{r+1}(\delta_0-\delta_{e_j})=\sum_{S\subseteq[r+1]}(-1)^{|S|}\delta_{e_S}$ has support exactly $2^{r+1}$. Its transform is $\prod_{j\le r+1}(1-(-1)^{a_j})$, which vanishes unless $\{1,\dots,r+1\}\subseteq a$, so it vanishes for all $|a|\le r$. I checked the hand case $m=2$ in the Evidence ($\delta_{00}-\delta_{10}$ for $r=0$; $\chi_{11}$ for $r=1$). Correct.

### Item 3
- Spark. $r=\lceil\log_2K_m\rceil$ gives $2^{r+1}\ge2K_m>K_m$, so by item 2 $\mathrm{spark}(W_r)>K_m$, and by item 1 $\tau_m\in V_{K_m}(W_r)=\mathbb C^N$.
- $T^{\otimes m}\notin W_r$. $\langle\chi_a,\tau\rangle=\prod_j(1+(-1)^{a_j}\zeta)=(1+\zeta)^{m-|a|}(1-\zeta)^{|a|}\ne0$ for every $a$. The $\chi_a$ form an orthogonal basis, so $\tau\in W_r$ only if $r\ge m$. The proof does not state $r<m$. I checked it: $K_1,\dots,K_7=1,2,3,5,7,9,12$ give $r=0,1,2,3,3,4,4$. For $m\ge4$, $K=2^{m-1}+1$ already violates the threshold, since $2^{(m-1)2^{m-1}}\ge2^{m^2}$, so $K_m\le2^{m-1}$ and $r\le m-1$.
- Dimension. $\binom mj\le m^j/j!\le\binom rj m^j$ for $j\le r$, so $R_r\le(m+1)^r$. Also $\log_2K_m=2\log_2m-\log_2\log_2m+O(1)$, so $r=(2+o(1))\log_2m$ and $R_r\le m^{(2+o(1))\log_2m}$. The matching lower bound $\binom mr=m^{(2-o(1))\log_2m}$ also holds, so "quasi-polynomially many" in the Description is accurate.
- No restriction-plus-Cramer certificate. This follows from [[S46980]](3) with $\tau_m\in V_{K_m}(W_r)$. I re-checked the parts used.
  - Lemma 0.2 (minimal witnessing set, 2-plane argument) is correct. In the spark setting it gives directly a circuit $X'\subseteq X$ carrying a nonzero relation of $W_r$, so $|X'|\ge2^{r+1}>K_m$ and $D_X\ge D_{X'}=|X'|-1\ge K_m$.
  - By maximality of $K_m$, $(K_m+1)^2K_m^{K_m}\ge2^{m^2-m/2}$.
  - $(D+1)^{-2}D^{-D}$ is decreasing in $D$, so $2^{-m/2}(D_X+1)^{-2}D_X^{-D_X}\le2^{-m^2}$. Correct.
- Full certificate. Take $|a|=r+1\le m$. Then $\chi_a\in\mathbb Z[i]^N$, and $\langle\chi_a,\chi_b\rangle=0$ for all $|b|\le r$, so $\chi_a$ is a relation of $W_r$. Also $\|\chi_a\|_1=2^m$ and $\langle\chi_a,\tau\rangle=(1+\zeta)^{m-r-1}(1-\zeta)^{r+1}\ne0$. By [[S41585]](1), $\max|g-\tau|\ge2^{-2m}$ for every $g\in W_r$. Since $\mathrm{dist}(T^{\otimes m},W_r)=2^{-m/2}\min_g\|g-\tau\|_2\ge2^{-m/2}\min_g\|g-\tau\|_\infty$, the distance is at least $2^{-5m/2}$. Correct.
- Sanity check. The true distance is about $1$: it is $\big(\sum_{|a|>r}\cos^{2(m-|a|)}(\pi/8)\sin^{2|a|}(\pi/8)\big)^{1/2}$, a binomial tail with mean $0.146m\gg r$. This is consistent with the bound.

### Item 4
- Pigeonhole. The point vectors $v_x=(s_i(x))_i$ lie in $\{0,\pm1,\pm i\}^R$. For an $s$-set $A$, every coordinate of $\sum_{x\in A}v_x$ is a Gaussian integer with real and imaginary parts in $[-s,s]$, which gives at most $(2s+1)^{2R}$ values. If $\binom Ns>(2s+1)^{2R}$, two distinct $s$-sets $A\ne A'$ collide. Since $|A|=|A'|$, the vector $1_A-1_{A'}$ is nonzero, has entries in $\{0,\pm1\}$ and support $|A\triangle A'|\le2s$, and it is a relation of the family, hence of $W$. Correct.
- Asymptotics. Use $\binom Ns\ge(N/s)^s$. It suffices that $s(m-\log_2s)>2R\log_2(2s+1)$. With $s=\lfloor K_m/2\rfloor=(1+o(1))m^2/(4\log_2m)$ we get $m-\log_2s=(1-o(1))m$ and $\log_2(2s+1)=(2+o(1))\log_2m$. The condition becomes $R<(1+o(1))\,m^3/(16\log_2^2m)$, and $2s\le K_m$. I also checked $K_m=(1+o(1))m^2/(2\log_2m)$ from $(K+1)\log_2K\approx m^2$. Correct.

## Issues

All minor; none affects the Statement.
1. The proof of Corollary 2.3 uses $r<m$ without saying so; $T^{\otimes m}\notin W_r$ needs it. It holds for every $m\ge1$ (checked above). One clause would close this.
2. The "in particular" in item 4, and the dimension bound in item 3, are asymptotic (large $m$). The $o(1)$ notation conveys this, but "for all large $m$" would be cleaner.
3. In Proposition 2.4 the sentence "In particular, if $s(m-\log_2s)>2R\log_2(2s+1)$." has no main clause. It should read "this holds in particular if ...".
4. Item 3 depends on [[S46980]](3), which is proved but not yet refereed. I re-checked the parts used (Lemma 0.2, the threshold inequality and the monotonicity), so this card does not inherit an open risk. Still, the referee status of S46981 is only as firm as those checks.
5. The Description overreaches. "So the test cannot prove [[S44741]] in general without using the specific family" goes beyond what the barrier shows. The spark family has $m^{(2\pm o(1))\log_2m}$ states, far above the range $R\le m^{2+\epsilon}$ that [[S44741]] needs. By item 4, spark barriers are impossible below $m^3/(16\log_2^2m)$. So item 3 shows only that the method does not extend to quasi-polynomial $R$. It does not obstruct $E_2$. The Statement itself makes no such claim, and the next sentences of the Description state the open range correctly. Suggest rewording to "the test alone cannot handle families of quasi-polynomial size".

The Statement claims nothing beyond what is proved.

Verdict: Correct with minor remarks
