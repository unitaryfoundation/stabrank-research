# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

Renumbered 2026-12-03 by the coordinator: the reports were written when the cards had the ids S44540 to S44543. Those ids collided with pull request 141, and the cards are now S44740 to S44743; the ids in the headings and links below were changed to match, and nothing else. The reduction refereed in `03-referee-s44742` is carried by S44744, which replaces S44742 (deprecated for a link in its sealed Statement).

# 02-referee-s44740

## Referee report on S44740

Card: [[S44740]], approximate rank of $T^{\otimes m}$ at error $2^{-m^B}$.
Proof refereed: `attacks/auto-S41800-error-ladder/README.md#01-ladder`, Proposition 1 and Corollary 2.
Date: 2026-12-03. Fresh-context referee: I did not write the proof. I read the cards, the proof file, and Section 4 of the proof file of [[S41585]].

### Checks

Part 1 (Proposition 1).

1. Definition. In [[S0040]], $\chi_\delta(\psi)=\min\{M\ge1:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$ and $\mathrm{cap}_M=\max_S\|P_S\psi\|^2$ over sets of $M$ stabilizer states. Since $\|P_W\psi\|^2=1-\mathrm{dist}(\psi,W)^2$ for a unit vector, $\mathrm{cap}_M\ge1-\delta^2$ holds exactly when some span of $M$ stabilizer states is within $\delta$ of $\psi$. The proof file uses this form. Correct.
2. Normalisation. $T^{\otimes m}=2^{-m/2}\tau_m$ with $\tau_m(x)=\zeta^{|x|}$, $|\tau_m(x)|=1$, so it is a unit vector and agrees with [[S0001]]. A stabilizer state is a nonzero scalar multiple of a function with values in $\{0,\pm1,\pm i\}$ (phases $i^{l(x)}(-1)^{q(x)}$ on an affine subspace). So a vector $w=\sum_ia_i\phi_i$ of the span is $2^{-m/2}g$ with $g=\sum_ic_is_i$ and $c_i=2^{m/2}a_i\kappa_i$, where $\phi_i=\kappa_is_i$. The scalars are absorbed in the free complex coefficients. Correct.
3. Use of the hypothesis $\chi(T^{\otimes m})>R$. If $\tau_m=\sum_{i\le R'}c_is_i$ with $R'\le R$, then $T^{\otimes m}$ is a combination of $R'\le R$ stabilizer states and $\chi(T^{\otimes m})\le R$. So $\tau_m\notin\mathrm{span}\{s_i\}$. This is the only place the hypothesis is used, and it is used for every $R'\le R$, which is why "at most $R$" is right.
4. Hypotheses of [[S41585]](2). They are: the $s_i$ have values in $\{0,\pm1,\pm i\}$; $g=\sum_ic_is_i$ with complex $c_i$; $\tau_m|_X\notin\mathrm{span}\{s_i|_X\}$. With $X=\mathbb F_2^m$ all three hold by checks 2 and 3. The conclusion is a bound on $\max_{x\in X}|g(x)-\tau_m(x)|$, the sup norm for unnormalised functions, namely $(D+1)^{-2}D^{-D}$ with $D=\dim\mathrm{span}\{s_i\}$. The number called $R$ in [[S41585]] is $R'$ here.
5. I re-derived [[S41585]](2) to be sure it is used in the right norm. Take $D$ independent $s_i$ and $D+1$ points where $[s_i(x_j)\,|\,\tau_m(x_j)]$ is nonsingular (they exist because the column $\tau_m$ is outside the column span). The cofactors $\lambda_j$ of the last column are $D\times D$ minors with entries in $\{0,\pm1,\pm i\}$: Gaussian integers of modulus at most $D^{D/2}$ (Hadamard), so $\|\lambda\|_1\le(D+1)D^{D/2}$. They kill every $s_i$ and give $\sum_j\lambda_j\tau_m(x_j)=\det\ne0$. This number is $p+\zeta q$ with $p,q\in\mathbb Z[i]$, $|p|+|q|\le\|\lambda\|_1$, and $(p+\zeta q)(p-\zeta q)=p^2-iq^2$ is a nonzero Gaussian integer, so $|p+\zeta q|\ge1/\|\lambda\|_1$. Also $|p+\zeta q|=|\sum_j\lambda_j(\tau_m-g)(x_j)|\le\|\lambda\|_1\max|g-\tau_m|$. Hence $\max|g-\tau_m|\ge\|\lambda\|_1^{-2}\ge(D+1)^{-2}D^{-D}$. Agrees with the card.
6. Range of $D$ and monotonicity. $R'\ge1$ and stabilizer states are nonzero, so $1\le D\le R'\le R$; the expression $0^0$ never occurs. $(D+1)^2$ and $D^D$ are both non-decreasing on integers $D\ge1$, so $(D+1)^{-2}D^{-D}\ge(R+1)^{-2}R^{-R}$. Correct.
7. Sup norm to Euclidean distance. $\|w-T^{\otimes m}\|=2^{-m/2}\|g-\tau_m\|_2\ge2^{-m/2}\max_x|g(x)-\tau_m(x)|$. Correct, and this is the factor $2^{-m/2}$ that the referee of [[S41585]] asked for. The distance to $W$ is the infimum over $w\in W$, so $\mathrm{dist}(T^{\otimes m},W)\ge d(m,R)=2^{-m/2}(R+1)^{-2}R^{-R}$.
8. Fewer than $R$ states, and $R'=0$. A span of $R'<R$ states is covered by checks 3 to 6 with $D\le R'$. The empty span has distance $1\ge d(m,R)$. Correct.
9. The "Consequently" sentence. For $1\le M\le R$ every set of $M$ stabilizer states spans a $W$ with $\mathrm{dist}\ge d(m,R)>\delta$, so $\mathrm{cap}_M<1-\delta^2$ and $M$ is not admissible; hence $\chi_\delta\ge R+1$. The strict inequality $\delta<d(m,R)$ is what is needed. At $\delta=0$ it is the hypothesis. Correct.
10. Small cases as a test for a counterexample. $m=1$, $R=1$ ($\chi(T)=2$): $d=2^{-1/2}/4\approx0.177$; the true distance of $T$ from a stabilizer state is $\sqrt{1-\cos^2\frac\pi8}\approx0.383$. $m=2$, $R=1$: $d=0.125$; true distance $\sqrt{1-\cos^4\frac\pi8}\approx0.521$. No conflict.

Part 2 (Corollary 2). Write $Y=m^B/(2B\log_2m)$ and $R=\lceil Y\rceil-1$, $m\ge2$.

11. Choice of $R$. $R+1=\lceil Y\rceil\ge Y$ and $R<Y$. Since $m\ge2$ and $B>1$, $2B\log_2m\ge2$, so $Y\le m^B/2<m^B$. $R\ge1$ as soon as $Y>1$, which holds for large $m$.
12. First bullet. $1\le R<m^B$ gives $0\le\log_2R<B\log_2m$, so $R\log_2R\le R\cdot B\log_2m<Y\cdot B\log_2m=\frac12m^B$. Strict. Correct.
13. Second bullet. $R+1<m^B+1\le2m^B$, so $2\log_2(R+1)\le2B\log_2m+2$. Correct.
14. Third bullet. $\frac m2+2B\log_2m+2\le\frac12m^B$ for large $m$ because $m^{B-1}\to\infty$. This is where $B>1$ is needed: at $B=1$ the left side exceeds $\frac m2$. ($B>1$ was also used in check 11, where $B>\frac12$ would do.)
15. Sum. $\log_2(1/d(m,R))=\frac m2+2\log_2(R+1)+R\log_2R<\frac12m^B+\frac12m^B=m^B$, so $2^{-m^B}<d(m,R)$, strictly, as check 9 requires.
16. Use of [[S41570]]. Its Statement gives $c>0$ with $\chi(T^{\otimes m})\ge2^{cm}$ for all $m$; $2^{cm}>m^B>R$ for large $m$. This supplies the hypothesis of part 1. It is the only place [[S41570]] is used, and some superpolynomial exact bound is needed there, since $R$ is of order $m^B/\log m$ with $B$ arbitrary.
17. Conclusion. Part 1 with $\delta=2^{-m^B}$ gives $\chi_{2^{-m^B}}(T^{\otimes m})\ge R+1\ge Y$. This is part 2 of the Statement as written; "sufficiently large" depends on $B$ and on $c$, which the wording allows.

Part 3.

18. For $B>2$ and $0<\epsilon<B-2$: $Y>m^{2+\epsilon}$ if and only if $m^{B-2-\epsilon}>2B\log_2m$, true for large $m$. With part 2, $\chi_{2^{-m^B}}(T^{\otimes m})\ge Y>m^{2+\epsilon}$. The strict inequality of the Statement is obtained.

Consistency.

19. Upper bounds. The bound of part 1 never exceeds $\chi(T^{\otimes m})$, because $\chi_\delta\le\chi$ and $R+1\le\chi$ by hypothesis. In part 2, $Y$ is polynomial and $\chi(T^{\otimes m})$ is exponential. No conflict with a known upper bound.
20. Description, the sentence on [[S41579]]. That card gives $\chi_\delta\ge\min(\chi,\lceil\log_2(1/\delta)/m\rceil-1)$, which at $\delta=2^{-m^B}$ is $\lceil m^{B-1}\rceil-1$: superquadratic exactly for $B>3$. The Description is right. The value $m^2/(4\log_2m)$ at $B=2$ is $Y$ with $2B=4$. Right.

### Errors and gaps

None in the Statement or in the proof of its three parts.

One false sentence outside the Statement: the remark after Proposition 1 in `README.md#01-ladder` says that $\log_2(1/d(m,R))$ is smaller than the exponent $m(R+1)$ of [[S41579]] "as soon as $\log_2R<m$". At $m=1$, $R=1$ this fails: $\log_2(1/d(1,1))=\frac12+2=2.5>2$, that is, $d(1,1)\approx0.177<2^{-2}$. For the pairs allowed by the hypothesis $R<\chi(T^{\otimes m})\le2^{\lceil m/2\rceil}$ I checked that $(m,R)=(1,1)$ is the only exception: for $R=1$ the comparison is $\frac m2+2<2m$, true for $m\ge2$; for $R=2$ it is $\frac m2+5.17<3m$, true for $m\ge3$; for $R=3$ it is $\frac m2+8.76<4m$, true for $m\ge3$; and in general $\log_2R<\frac{m+1}2$ reduces it to $(m-1)(R-1)\ge7$, which covers the rest. So the sentence "Part 1 sharpens [[S41579]]" in the Description is true except at $(m,R)=(1,1)$. This does not touch the Statement.

### Suggestions

- Proof file, remark after Proposition 1: replace "as soon as $\log_2R<m$" by "for all $m\ge2$" (under the hypothesis of the proposition), or drop the condition.
- Proof file, Proposition 1: say in one line why $D\ge1$ (stabilizer states are nonzero and $R'\ge1$) and why $(D+1)^{-2}D^{-D}$ is non-increasing in $D\ge1$.
- Description: part 1 is the parenthesis of Proposition 4.2 in `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md` ("in $\ell_2$ for unit vectors the bound is $2^{-m/2}(R+1)^{-2}R^{-R}$"), stated there without the consequence for $\chi_\delta$. The Description could point to it next to the mention of [[S41583]].
- Description: part 1 uses only [[S41585]]. Parts 2 and 3 also use [[S41570]] (it is in `uses`) and so stand on the Liu and Zhou chain under that card. One sentence saying which parts depend on which card would help a reader.

### Not checked

- [[S41570]] itself. I used its Statement as a refereed card and did not re-check the Liu and Zhou chain under it.
- The normal form of stabilizer states (Dehaene and De Moor) was taken as standard; it agrees with the Description of [[S0001]].
- The sentences of the Description and of the proof file about [[S4552]] and [[S41583]]: I did not open those cards.
- The numerical values $\chi(T^{\otimes m})\le2^{\lceil m/2\rceil}$ used in the side remark under "Errors and gaps" rest on $\chi(T^{\otimes2})=2$ and submultiplicativity, which I took as known.
- No computation was run; all checks are by hand.

Verdict: Correct

# 03-referee-s44742

## Referee report on S44742

Card: [[S44742]], reduction: ESR ([[S43620]]) implies E$_2$ ([[S44741]]).
Proof refereed: `attacks/auto-S41800-error-ladder/README.md#01-ladder`, Proposition 3.
Date: 2026-12-03. Fresh-context referee: I did not write the proof and saw only the cards and the proof file.

### Checks

1. The hypothesis. The Statement of [[S43620]] is: with $\theta=\log_2(1/\cos^2\frac\pi8)$ and $\delta_m=2^{-cm/2-1}$, there are $\epsilon>0$ and $0<c<\theta$ with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$. The card under review quotes it with the same constants and the same strict inequality. Correct.
2. The value of $\theta$. $\cos^2\frac\pi8=\frac12(1+\frac1{\sqrt2})\approx0.853553$, so $\theta=\log_2(1.171573)\approx0.2284<1$. Hence $c<1$, as the proof says.
3. Comparison of the errors. $2^{-m^2}\le\delta_m$ if and only if $m^2\ge\frac{cm}2+1$. For $m\ge2$: $m^2-\frac m2-1\ge4-1-1=2>0$ and the left side increases with $m$, so $m^2\ge\frac m2+1\ge\frac{cm}2+1$. At $m=1$ the inequality fails ($1<\frac c2+1$), which is harmless because the conclusion is for large $m$. Only $c\le3$ is needed here; $c<\theta$ is more than enough.
4. Direction of monotonicity. By [[S0040]], $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$. If $\delta\le\delta'$ then $1-\delta^2\ge1-\delta'^2$, the admissible set for $\delta$ is contained in the one for $\delta'$, and $\chi_\delta\ge\chi_{\delta'}$. So $\chi_\delta$ is non-increasing in $\delta$, and the smaller error $2^{-m^2}$ gives the larger rank: $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})$. The direction used in the proof is the right one.
5. Conclusion. For all $m\ge2$ large enough for ESR: $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$, with the same $\epsilon$ and a strict inequality, as in the Statement.
6. "In particular E$_2$". The Statement of [[S44741]] is: there is $\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$. It follows from check 5 with the same $\epsilon$, since $>$ implies $\ge$. Correct.
7. Card form. The implication is between two open statements, the card has `assumes: [S43620]` and `concludes: [S44741]`, and the proof pointer is a file in the repository. Both errors lie in $[0,1)$, so both ranks are defined. The only hypothesis is ESR; it is used once, in check 5.
8. Attempt at a counterexample. The statement is a monotonicity statement, so it could fail only if the errors were compared the wrong way round or the inequality signs of the two conjectures did not match. Checks 3, 4 and 6 exclude both.

### Errors and gaps

None found.

### Suggestions

- None needed. The uncarded remarks after Proposition 3 are also right as far as I checked them: ESR implies E$_B$ for every $B\ge1$ (at $B=1$ one needs $m\ge\frac{cm}2+1$, true for $m\ge2$), and E$_B$ with $B<1$ implies ESR for any $c\in(0,\theta)$ after lowering $\epsilon$ to get the strict inequality of ESR.

### Not checked

- The sentence of the Description that [[S41800]] implies ESR through [[S43622]]: I did not open [[S43622]]. It is not part of the Statement.
- Nothing is claimed here about the truth of ESR or of E$_2$.

Verdict: Correct

# 04-referee-s44743

## Referee report on S44743

Card: [[S44743]], quasi-polynomial error is goal strength for $T$ powers.
Proof refereed: `attacks/auto-S41800-error-ladder/README.md#01-ladder`, Lemma 4 and Theorem 5.
Date: 2026-12-03. Fresh-context referee: I did not write the proof. I read the cards, the proof file, and for check 4 the proof of Theorem 2.2 in the proof file of [[S41581]].

### Checks

Lemma 4.

1. The formula for $\delta_\ell$. The Statement of [[S41581]] reads: for $m,\ell\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$, $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes n})$ with $\delta_\ell=7\delta\cdot56^{\ell/2}15^{\ell(\ell-1)/2}/n^\ell$. With $n^\ell=15^{\ell^2}m^\ell$ the exponent of $15$ is $\frac{\ell(\ell-1)}2-\ell^2=-\frac{\ell(\ell+1)}2$, so $\delta_\ell=7\delta\,(\sqrt{56}\cdot15^{-(\ell+1)/2})^\ell m^{-\ell}$. Agrees with the proof file.
2. The numbers. $\sqrt{56}\approx7.48331$ and $\sqrt{56}/15\approx0.49889<0.499$. For $\ell\ge1$ the base $\sqrt{56}\cdot15^{-(\ell+1)/2}$ is at most $\sqrt{56}/15<1$, so its $\ell$-th power is at most $0.49889$. With $7\delta\le1.75$: $\delta_\ell\le1.75\cdot0.49889\,m^{-\ell}\approx0.87306\,m^{-\ell}<0.874\,m^{-\ell}<m^{-\ell}$. Correct. This is where $\delta\le\frac14$ and $\ell\ge1$ are used.
3. Monotonicity in the error. $\delta_\ell<m^{-\ell}\le\eta<1$, and $\chi_\eta\le\chi_{\delta_\ell}$ because $\chi$ is non-increasing in the error (smaller error, smaller admissible set in [[S0040]]). So $\chi_\eta(T^{\otimes m})\le\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes15^\ell m})$. Correct. At $m=1$ the lemma is empty ($\eta\ge1$ and $\eta<1$), which is harmless.
4. Is [[S41581]] uniform in $\ell$? Theorem 5 lets $\ell$ grow with $m$, so I read the proof of Theorem 2.2 in `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md` for this point only. The product $\prod_{j<\ell}\sqrt{56}/n_j$ with $n_j=n/15^j$, $j=0,\dots,\ell-1$, equals $56^{\ell/2}15^{\ell(\ell-1)/2}/n^\ell$, as in the Statement. The constant $7$ comes from $|a|-|b|\ge1-\sqrt2\delta-30\delta/n$, where the drift $\sum_i\|\rho^{(i)}\|$ is a sum with ratios $\sqrt{56}/n_j\le\sqrt{56}/15<\frac12$ ($n_j\ge15$ for $j\le\ell-1$), so it is below $2\sqrt{56}\,\delta/n<15\delta/n$ for every $\ell$. With $\delta\le\frac14$ and $n\ge15$: $1-0.3536-0.5=0.1464\ge\frac17$. So the constants do not depend on $\ell$ or $m$, and the Statement of [[S41581]] may be used with $\ell=\ell(m)\to\infty$.

Theorem 5, part 1. $L=\log_2m\ge1$ for $m\ge2$, $\eta(m)=2^{-L^a}$, $\ell(m)=\lceil L^{a-1}\rceil$.

5. $\ell(m)\ge1$: $L^{a-1}>0$ for every real $a$, so its ceiling is at least $1$. $\eta(m)\in(0,\frac12]$ for $m\ge2$, so Lemma 4 may be applied with $\eta=\eta(m)$.
6. $m^{-\ell(m)}\le\eta(m)$: $m^{-\ell}=2^{-\ell L}\le2^{-L^{a-1}L}=2^{-L^a}$. Correct. So $(\ast)$ holds for $m\ge m_0$: $\chi_\delta(T^{\otimes N(m)})\ge\frac12\chi_{\eta(m)}(T^{\otimes m})\ge\frac12m^K$, with $N(m)=15^{\ell(m)}m$. The hypothesis of part 1 is used here and nowhere else.
7. $\ell(m+1)\le\ell(m)+1$. For $a\le1$: $0<L^{a-1}\le1$, so $\ell\equiv1$. For $1<a<2$: $\frac d{dx}x^{a-1}=(a-1)x^{a-2}\le a-1<1$ on $x\ge1$, and $\log_2(m+1)-\log_2m=\log_2(1+\frac1m)\le1$, so $(\log_2(m+1))^{a-1}\le L^{a-1}+1$ and the ceiling grows by at most $1$. Correct in both ranges.
8. $N$ strictly increasing. $\ell$ is constant for $a\le1$ and non-decreasing for $a>1$ (ceiling of an increasing function), so $N(m+1)\ge15^{\ell(m)}(m+1)>N(m)$. Also $N(m)\ge15m\to\infty$.
9. $15^{\ell(m)}\le15^{L^{a-1}+1}=15\cdot2^{(\log_215)L^{a-1}}=15\,m^{u(m)}$ with $u(m)=(\log_215)L^{a-2}$, because $m^u=2^{Lu}$. $u(m)\to0$ exactly because $a<2$. This is where $a<2$ is used. For $a$ close to $2$ the convergence is slow, but only $u(m)\le u_0$ for large $m$ is needed.

Theorem 5, part 2. $\eta(m)=2^{-AL^2}$, $\ell(m)=\lceil AL\rceil$.

10. $\ell(m)\ge1$ since $AL>0$; $\eta(m)<1$ for $m\ge2$; $m^{-\ell}=2^{-\ell L}\le2^{-AL^2}$. So $(\ast)$ holds. For small $A$, $\ell=1$ while $AL\le1$, consistent with $m^{-1}\le2^{-AL^2}$ exactly when $AL\le1$.
11. $\ell(m+1)=\lceil A\log_2(m+1)\rceil\le\lceil AL+A\rceil\le\lceil AL\rceil+\lceil A\rceil$. Correct, so $j=\lceil A\rceil$ (which is $1$ for $A\le1$). $\ell$ is non-decreasing, so $N$ is strictly increasing.
12. $15^{\ell(m)}\le15^{AL+1}=15\,m^{A\log_215}$. Correct; $u\equiv A\log_215$.

Both parts, the conclusion.

13. The choice of $m$. For $n\ge N(m_0)$ the set $\{m\ge m_0:N(m)\le n\}$ is non-empty and finite (check 8), so its largest element $m$ exists and $N(m)\le n<N(m+1)$.
14. $N(m+1)=15^{\ell(m+1)}(m+1)\le15^{\ell(m)+j}\cdot2m\le15^j\cdot15\,m^{u(m)}\cdot2m=30\cdot15^j\,m^{1+u(m)}$, using $m+1\le2m$ and checks 7, 9, 11, 12. Correct.
15. $m\to\infty$ as $n\to\infty$, since $n<N(m+1)$. For $\gamma<K$ (part 1) pick $u_0>0$ with $\gamma<K/(1+u_0)$; then $u(m)\le u_0$ once $m$ is large. In part 2, $u_0=A\log_215$ and $\gamma<K/(1+u_0)$ is the hypothesis on $\gamma$. From check 14, $m^{1+u_0}\ge m^{1+u(m)}>n/(30\cdot15^j)$.
16. The final chain. $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes N(m)})$ by monotonicity in the number of qubits, which is the last sentence of the Statement of [[S41577]] (it is the case $\psi=T^{\otimes N(m)}$, $\epsilon=0$, and needs $\delta\le1$). Then $\ge\frac12m^K$ by $(\ast)$, and $>\frac12(n/(30\cdot15^j))^{K/(1+u_0)}$ because $K>0$. The last quantity is a positive constant times $n^{K/(1+u_0)}$ with $K/(1+u_0)>\gamma$, so it is at least $n^\gamma$ for large $n$. Correct.
17. "All sufficiently large $n$". The argument treats every integer $n\ge N(m_0)$, not a subsequence: monotonicity in the number of qubits fills the gaps between consecutive $N(m)$, and consecutive values differ by the bounded factor $2\cdot15^j$. So the conclusion holds for all large $n$, as the Statement says.
18. The constant in part 2. $n<30\cdot15^j\,m^{1+A\log_215}$ gives $m>cn^{1/(1+A\log_215)}$ and rank at least $c'n^{K/(1+A\log_215)}$. The factor $1+A\log_215$ of the Statement is what the proof gives. It holds for small and for large $A$; only $j$ changes.

Part 3 and the "Consequently" sentence.

19. Part 3. The hypothesis is the Statement of [[S41800]] word for word: constants $0<\delta_0<1$, $\epsilon>0$, $\chi_{\delta_0}(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$. Since $\eta(m)\to0$, $\eta(m)\le\delta_0$ for large $m$, and monotonicity in the error gives $\chi_{\eta(m)}(T^{\otimes m})\ge\chi_{\delta_0}(T^{\otimes m})\ge m^{2+\epsilon}$, with the same $\epsilon$. Correct. $K$ and $\delta$ of the first line of the Statement play no role in part 3; that is harmless.
20. "If" direction. Suppose $\chi_{2^{-(\log_2m)^a}}(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$, with $a\in(0,2)$. Part 1 with $K=2+\epsilon$, $\gamma=2+\frac\epsilon2<K$ and $\delta=\frac14$ gives $\chi_{1/4}(T^{\otimes n})\ge n^{2+\epsilon/2}$ for all large $n$. That is [[S41800]] with the constants $\delta=\frac14\in(0,1)$ and $\epsilon/2>0$. The quantifiers match: [[S41800]] asks for some constants and all large $n$.
21. "Only if" direction. Part 3 with $\eta(m)=2^{-(\log_2m)^a}$, which tends to $0$ because $a>0$, gives the bound with the $\epsilon$ of [[S41800]]. One formal point: $\eta(1)=1$ is not in $(0,1)$. Part 3 uses only the values of $\eta$ at large $m$, so take $\eta$ on $m\ge2$ (there $\eta(m)\le\frac12$) or change it at $m=1$. Nothing is lost.
22. Each numbered part of the Statement against the proof. Part 1: Theorem 5(1), same hypotheses, same conclusion for every $\gamma<K$. Part 2: Theorem 5(2), same constant. Part 3: Theorem 5(3) with the Statement of [[S41800]] written out. The "Consequently" sentence: checks 20 and 21. The Statement does not contain the claim about $K>2(1+A\log_215)$; that claim is in the Description and follows from part 2 with $\gamma=2+\epsilon'$, $\epsilon'>0$ small, which I checked.
23. Search for a counterexample. The conclusion of parts 1 and 2 could contradict something only through a hypothesis that is known to hold, and no superquadratic bound at these errors is known, so there is no test case. I looked instead for a false step in the three places where one could hide: the growth of $\ell$ (checks 7, 11), the passage from the sequence $N(m)$ to all $n$ (checks 13, 16, 17), and the uniformity of [[S41581]] in $\ell$ (check 4). All three hold.
24. Description. "At error $m^{-100}$": $m^{-100}=2^{-100L}\ge2^{-L^{3/2}}$ once $L\ge10^4$, so a bound at error $m^{-100}$ gives the hypothesis of part 1 with $a=\frac32$ by monotonicity in the error. Right. "Consecutive values of $15^{\ell(m)}m$ differ by a bounded factor": the factor is at most $2\cdot15^j$. Right.

### Errors and gaps

None. The only blemish is the formal point of check 21 ($\eta(1)=1$ when part 3 is applied to $\eta(m)=2^{-(\log_2m)^a}$), which does not affect the Statement: the hypothesis and the conclusion of the "Consequently" sentence concern large $m$ only.

### Suggestions

- Proof file, "The equivalence": add "for $m\ge2$" when part 3 is applied to $\eta(m)=2^{-(\log_2m)^a}$.
- Proof file, Lemma 4: add one sentence that the constants of [[S41581]] do not depend on $\ell$, since Theorem 5 uses $\ell\to\infty$ (check 4).
- Proof file, conclusion of Theorem 5: say that $m$ exists because $N$ is strictly increasing and unbounded, and that $(\ast)$ is applied at this $m\ge m_0$.
- Description: the factor between consecutive $N(m)$ could be named ($2\cdot15$ in part 1, $2\cdot15^{\lceil A\rceil}$ in part 2).

### Not checked

- [[S41581]] beyond check 4. I verified the formula for $\delta_\ell$ against the product in its proof and that the constant $7$ is uniform in $\ell$; I did not re-referee Lemma 1.1 and Lemma 2.1 of that proof file (the 15-qubit instrument and the bound $\sqrt{56}/n$ per level). The History of [[S41581]] records an earlier referee verdict Correct for that theorem; I relied on it for those two lemmas.
- [[S41577]]. I used the last sentence of its Statement (monotonicity in the number of qubits) as refereed.
- The sentences of the Description about [[S41584]], [[S42081]] and [[S42082]], and the table "Where the rungs are" at the end of the proof file, except the rows that restate Theorem 5 and Proposition 3.
- No computation was run; all checks are by hand.

Verdict: Correct
