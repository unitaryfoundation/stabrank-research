# 03 - Referee B on S42207-S42212

Role: fresh-context referee B, 2026-12-02. Read: `ledger/README.md` (protocol), the six cards, `01-witnesses.md` Sections 1-4, `03-directional-degree.md` (auto-S42007) Props. 1.2, 2.1, 2.2, 2.3, `04-reduction.md` (auto-S42007), and the cards S0001, S0040, S41581, S42200, S42202, S42203. S42201 (the sextic $R(J-I)s^{\otimes6}=s^{\otimes6}$) was used through its source, `03` Prop. 2.3, since I did not open its card file; S41577 was used as quoted in the refereed S42203 and in `04-reduction.md` (monotonicity in the number of qubits, $\epsilon=0$). Both were taken as given, not re-proved. No ledger file edited.

## S42207

**Verdict: Correct** (well posed; the claim that DD [[S42202]] implies it is right).

Well posed. Every quantity is defined: $J_{k,d}$ is the subspace of [[S42200]] with $N=2^m$, the distance is the Euclidean distance in $(\mathbb C^N)^{\otimes k}$, and the constants are existentially quantified before "for all large $m$". The identity $\beta(1+\beta/2)=\frac{\gamma-2}2\cdot\frac{\gamma+2}4=\frac{(\gamma-2)(\gamma+2)}8$ with $\beta=(\gamma-2)/2$ checks, so the threshold on the card is the one of `01` Prop. 1.3. Harmless remark: $C'=0$ can never be the witnessing choice ($k\le e^0=1$ contradicts $k>d\ge1$), and $k/d\ge m^\gamma$ forces $k\ge m^\gamma$, so effectively $C'>0$; this does not make the statement ill-posed.

DD implies DD-qp. Take DD with constants $(C,\epsilon,\ell)$, $k=\lceil m^C\rceil$, $d=\lfloor k/m^{2+\epsilon}\rfloor$. Checked:
- $d\ge1$: if $C<2+\epsilon$ then $d=0$ for large $m$; $J_{k,0}$ is either undefined in [[S42200]] (which needs $d\ge1$) or, read literally, equal to $\mathrm{Sym}^k$, at distance $0$; so DD can only hold with $d\ge1$ for large $m$ (this is the note on [[S42203]]). $k>d$ since $m^{2+\epsilon}>1$.
- $k/d\ge k/(k/m^{2+\epsilon})=m^{2+\epsilon}$, so $\gamma=2+\epsilon>2$.
- $k\le2m^C=e^{C\ln m+\ln2}\le e^{C'(\ln m)^2}$ for large $m$, any $C'>0$.
- $m^{-\ell}=e^{-\ell\ln m}\ge e^{-c(\ln m)^2}$ for large $m$, any $c>0$.
- the threshold is $\epsilon(4+\epsilon)/(8\ln15)>0$, so small positive $c,C'$ satisfy it. The Description's form $c<\epsilon(1+\epsilon/4)/(2\ln15)$ is the same number.

The Description's remark that a distance $e^{-\omega((\ln m)^2)}$ cannot be used "on this route" is informal (it refers to the particular chain [[S42200]] + [[S41581]] + [[S41577]]) and is consistent with the optimisation in `01` 1.4: the best error reachable with $15^\ell\le m^\beta$ is $\exp(-\frac{\beta+\beta^2/2}{\ln15}L^2+O(L))$. Not part of the Statement.

## S42208

**Verdict: Correct.** Every constant recomputed from the Statements of [[S41581]] and [[S42200]].

Notation: $L=\ln m$, $c_1=c+C'/2$, $b\in(0,\beta)$ with $(b+b^2/2)/\ln15>c_1$ (exists: the left side is continuous and increasing in $b$ and equals $\beta(1+\beta/2)/\ln15>c_1$ at $b=\beta$), $a=b/\ln15$, $\ell=\lceil aL\rceil$, $n=15^\ell m$.

1. Certificate. [[S42200]] needs $\mathrm{dist}>\sqrt{1-(1-\delta'^2)^k}$; Bernoulli gives $1-(1-\delta'^2)^k\le k\delta'^2$, so $\sqrt k\,\delta'<\mathrm{dist}$ suffices. With $\delta'=\frac12e^{-c_1L^2}$ and $\sqrt k\le e^{C'L^2/2}$: $\sqrt k\,\delta'\le\frac12e^{-cL^2}<e^{-cL^2}\le\mathrm{dist}$ (strict, also when $c=0$). $0<\delta'<1$ and $k>d\ge1$ hold. So $\chi_{\delta'}(T^{\otimes m})\ge\lceil k/d\rceil\ge m^\gamma$.
2. Error formula. From [[S41581]] at $\delta=\frac14$, $n^\ell=15^{\ell^2}m^\ell$: $\delta_\ell=\frac74\,56^{\ell/2}\,15^{\ell(\ell-1)/2-\ell^2}m^{-\ell}=\frac74\,56^{\ell/2}15^{-\ell(\ell+1)/2}m^{-\ell}$, so $\ln\delta_\ell=\ln\frac74+\frac\ell2\ln\frac{56}{15}-\frac{\ell^2}2\ln15-\ell L$. Matches `01` 1.1.
3. The ceiling in $\ell$. $aL\le\ell\le aL+1$. The only positive $\ell$-term is bounded with $\ell\le aL+1$ (cost $O(L)$); the two negative terms are decreasing in $\ell\ge0$, so $\ell\ge aL$ gives $-\frac{\ell^2}2\ln15-\ell L\le-(a+\frac{a^2\ln15}2)L^2$. And $a+\frac{a^2\ln15}2=\frac{b+b^2/2}{\ln15}>c_1$, so $\ln\delta_\ell\le-\frac{b+b^2/2}{\ln15}L^2+O(L)<-c_1L^2-\ln2=\ln\delta'$ for large $m$. The ceiling costs nothing here. (The proof's appeal to "monotonicity in $\ell$" is not needed; the termwise bound above is what is used.)
4. Hypotheses of [[S41581]]: $\ell\ge1$ once $aL>0$, i.e. $m\ge2$; $\delta=\frac14$ allowed. $\chi_\eta$ is nonincreasing in $\eta$ ([[S0040]]: the threshold $1-\eta^2$ rises as $\eta$ falls), so $\chi_{1/4}(T^{\otimes n})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12\chi_{\delta'}(T^{\otimes m})\ge\frac12m^\gamma$.
5. Size. $n\le15^{aL+1}m=15\,m^{1+b}$ (since $15^{aL}=e^{bL}=m^b$). So $\chi_{1/4}(T^{\otimes n})\ge\frac12(n/15)^{\gamma'}$, $\gamma'=\gamma/(1+b)>\gamma/(1+\beta)=2$ because $1+\beta=\gamma/2$.
6. Interpolation. $n(m)$ is strictly increasing ($\ell(m)$ nondecreasing). $\ell(m+1)\le\ell(m)+1$ once $a\ln(1+1/m)\le1$ (true for large $m$ even when $a\ln2>1$, i.e. for large $\gamma$), since $\lceil x+y\rceil\le\lceil x\rceil+1$ for $0<y\le1$; so $n(m+1)\le15\cdot15^{\ell(m)}\cdot2m=30\,n(m)$. For large $M$ and $m$ maximal with $n(m)\le M$: $n(m)>n(m+1)/30>M/30$, and $m\to\infty$ with $M$, so DD-qp and steps 1-5 apply. [[S41577]] (monotonicity in the number of qubits, used exactly as in the refereed [[S42203]]: $T^{\otimes n(m)}$ is prepared by $n(m)\le M$ $T$ gates, $\epsilon=0$) gives $\chi_{1/4}(T^{\otimes M})\ge\frac12(M/450)^{\gamma'}\ge M^{2+\epsilon'}$ for any $\epsilon'<\gamma'-2$ and large $M$. This is [[S41800]] with $\delta=\frac14$.

Adversarial checks. (i) Could the $\sqrt k$ loss with $k=e^{C'L^2}$ eat the budget? It is exactly the $C'/2$ in $c_1$; checked. (ii) Could $\ell(m)$ be $0$ for small $m$? Only for $m=1$, irrelevant. (iii) The interpolation factor $30$ and the factor $2$ of [[S41581]] are constants and are absorbed by any $\epsilon'<\gamma'-2$. (iv) The constant $7$ in [[S41581]] enters only through $\ln\frac74$, $O(1)$. No step fails. (Context only, not checked: the refereed [[S42081]] makes an analogous error-versus-size trade through [[S41581]].)

## S42209

**Verdict: Fixable gap (minor).** The main inequality and the consequences $k/d<2e$, $k/d<2$ and "an irreducible factor of degree $>r/2$" are proved. The one strict inequality $k/d<2N/(N+1)$ for products of linear forms is true but the written proof gives only $\le$; a one-line fix is below. The Statement stands as written.

Dual of $J_{k,d}$. Used as on [[S42200]] (Dual form) and `03` Prop. 1.2(b): $\langle f,\ell^{d+1}y\rangle\propto\langle\partial_\ell^{d+1}f,y\rangle$, so $f\perp J_{k,d}$ iff $\partial_s^{d+1}f\equiv0$ for all $s\in S$. Whether one writes $\partial_s$ or $\partial_{\bar s}$ is immaterial since $S$ is closed under complex conjugation. So "d-flat" is exactly $J_{k,d}^\perp$.

Checks of the proof (`01` 2.6).
- $\deg_sg$ (generic degree of $\tau\mapsto g(x+\tau s)$) is the largest $j$ with $\partial_s^jg\not\equiv0$ (Taylor), its leading coefficient is $(\partial_s^{j}g)(x)/j!$, a nonzero polynomial in $x$; leading coefficients multiply in the domain $\mathbb C[x]$, so $\deg_s$ is additive over products. $\partial_s^{d+1}f\equiv0$ iff $\deg_sf\le d$. Correct.
- $K_g=\{v:\partial_vg\equiv0\}$ is linear in $v$ and proper for nonconstant $g$. For $h\perp K_g$ (Hermitian), $s\in K_g\Rightarrow\langle h|s\rangle=0$; so $\langle h|s\rangle\ne0\Rightarrow\deg_sg\ge1$. Correct.
- Moments for $s$ uniform over stabilizer rays: $\mathbb E|\langle h|s\rangle|^2=1/N$, $\mathbb E|\langle h|s\rangle|^4=\langle hh|P_{sym}|hh\rangle/\binom{N+1}2=2/(N(N+1))$ (2-design). Paley-Zygmund: $\Pr[X>0]\ge(\mathbb EX)^2/\mathbb EX^2=(N+1)/(2N)$. Correct.
- $d\ge\max_s\deg_sf\ge\mathbb E_s\deg_sf=\sum_i\mathbb E_s\deg_sg_i\ge\sum_i\Pr_s[\deg_sg_i\ge1]\ge m(N+1)/(2N)$. Correct.

Factors sharing directions of constancy (the brief's question). The argument is linearity of expectation followed by max $\ge$ mean; no independence between factors is used, so shared $K_{g_i}$ cost nothing. Example: $f=x_1^m$, all $K_{g_i}=\{v_1=0\}$; $\deg_sf=m\cdot[s_1\ne0]$, and $s=|0\cdots0\rangle$ gives $d\ge m\ge m(N+1)/(2N)$. Fine.

Small cases. $n=1$ ($N=2$, six rays, bound $d\ge3m/4$): with $h_i$ the six stabilizer rays' antipodes ($h_i\perp s_i$), each $s$ is orthogonal to exactly one $h_i$, so $|A_s|=5$ for all $s$: $k=6$, $d=5$, $k/d=6/5<4/3=2N/(N+1)$. In general at $n=1$ each linear form kills at most one ray, so $k/d\le6/5$; consistent with $c^*(1)=6/5$ (`03` 2.5) and with the bound.

The gap and its fix. Paley-Zygmund gives $\Pr_s[\deg_sg_i\ge1]\ge(N+1)/(2N)$, hence for $k$ linear forms $d\ge k(N+1)/(2N)$, i.e. $k/d\le2N/(N+1)$, not $<$. Strictness: $\Pr_s[\langle h|s\rangle\ne0]=a/|S|$ with $a$ an integer and $|S|=2^n\prod_{i=1}^n(2^i+1)$ rays, and $|S|\cdot\frac{N+1}{2N}=\frac{(2^n+1)\prod_{i=1}^n(2^i+1)}2$ is half an odd integer, not an integer. So $\Pr_s[\deg_sg\ge1]>\frac{N+1}{2N}$ strictly for every nonconstant $g$, whence $d>m(N+1)/(2N)$ and $k/d<2N/(N+1)$ for linear products. Suggested: add this sentence to `01` 2.6. (The other strict inequalities, $k/d<2e$ and $<2$, already follow from $d\ge m(N+1)/(2N)>m/2$.)

Consequence "irreducible factor of degree $>r/2$": if all irreducible factors (homogeneous, as factors of a form) had degree $\le r/2$, then $k/d<r$. Correct.

## S42210

**Verdict: Correct** ($t^*\ge5$ given the Gross-Nezami-Walter moment formula, a literature input; the degree count is elementary).

Degree count. $I_S$ is homogeneous, so $I_S^\mu$ is generated by products $g_1\cdots g_\mu$ of homogeneous elements of $I_S$, each of degree $\ge t^*$; every nonzero homogeneous element of $I_S^\mu$ has degree $\ge\mu t^*$. With $\mu=k-d\ge1$: $k\ge(k-d)t^*$, i.e. $k(t^*-1)\le dt^*$, $k/d\le t^*/(t^*-1)$, which is decreasing in $t^*$, so $\le5/4$ when $t^*\ge5$. The last sentence of the Statement is the contrapositive. Correct. (That $J_{k,d}^\perp=(I_S^{(k-d)})_k$, `03` Prop. 2.1, is only used in the Description.)

$t^*\ge5$: is it actually proved by the cited argument? I checked `03` Prop. 2.2 (quartics).
- Degrees $\le3$ reduce to degree $4$ (multiply by $x_1^{4-t}$), and are anyway covered by the 3-design property.
- A quartic vanishing on $S$ is a vector of $\mathrm{Sym}^4$ orthogonal to all $s^{\otimes4}$ ($S$ closed under conjugation), so it suffices that $F_4=\sum_s|s^{\otimes4}\rangle\langle s^{\otimes4}|>0$ on $\mathrm{Sym}^4$.
- GNW's formula $\mathbb E_s(ss^\dagger)^{\otimes t}\propto\sum_{T\in\Sigma_{t,t}}R(T)$ holds for all $n$ (linear independence of the $R(T)$, which needs $n\ge t-1$, is not used). For $t=4$, $|\Sigma_{4,4}|=2\cdot3\cdot5=30$: the $24$ permutations and $6$ elements whose $R(T)$ is a positive multiple of $\Pi_4$ times a permutation ($\Pi_4=N^{-2}\sum_PP^{\otimes4}$ commutes with permutations). Compressing by $P_{sym}$: $F_4\propto24P_{sym}+6c\,P_{sym}\Pi_4$ with $c>0$, and $P_{sym}\Pi_4$ is a projector, so $F_4\ge\alpha P_{sym}$, $\alpha>0$. (The description of the $6$ defect elements is from memory of GNW, as in `03`; the cross-check below needs only that $F_4\in\mathrm{span}\{P_{sym},P_{sym}\Pi_4\}$, which is what the GNW spanning theorem gives after compression.)
- Independent cross-check of the coefficients: $\langle s^{\otimes4}|\Pi_4|s^{\otimes4}\rangle=N^{-2}\cdot N=1/N$ (only the $N$ Paulis in $\pm$ the stabilizer group of $s$ contribute, each $(\pm1)^4=1$). Writing $F_4=\alpha P_{sym}+\beta P_+$ ($P_+=P_{sym}\Pi_4$, $D_+=\frac{(N+1)(N+2)}6$, $D=\binom{N+3}4$, $D/D_+=N(N+3)/4$), the equation $\mathrm{tr}(F_4P_+)/\mathrm{tr}F_4=1/N$ gives $\beta/\alpha=(D/D_+-N)/(N-1)=N/4$, consistent with $6c/24$ for $c=N$; and $\alpha=0$ would force $\beta=0$, $F_4=0$. So $F_4=\alpha(P_{sym}+\frac N4P_+)$ with $\alpha>0$.
- $n=1$ directly: a nonzero binary quartic has at most $4$ projective zeros, and there are $6$ stabilizer points ($t^*(1)=6$).

Caveat on the card's Description (not the Statement): its one-line proof cites the ZKGG irreducible decomposition $\mathrm{Sym}^4=V_+\oplus V_-$, which is stated for $n\ge3$; `03` covers $n\le2$ "by the script", and `03`'s header says the script was not run. This does not matter, because the GNW argument above (the first proof in `03` Prop. 2.2) works for every $n$. Suggest that the Description cite the GNW argument as the proof, ZKGG as the alternative for $n\ge3$.

Adversarial checks. $n=1$: $I_S=(u_0u_1(u_1^4-u_0^4))$ is principal, symbolic and ordinary powers coincide, every $d$-flat form has $k/d\le6/5<5/4$, so the Statement is vacuous but true there. Sharpness of the count: $g^\mu$ for a sextic $g$ of [[S42201]] has $k/d=6/5$, inside the allowed range. The quintic case ($t^*=6$?) is not claimed. No failure found.

## S42211

**Verdict: Correct.** Tight at $n=1$ (checked below).

$\tau=\langle t^{\otimes6}|r(O)|t^{\otimes6}\rangle$. $t^{\otimes6}=2^{-3}\sum_{x\in\mathbb F_2^6}\zeta^{|x|}|x\rangle$, $r(O)|x\rangle=|Ox\rangle$ ($O=J-I$ is symmetric, so the transpose convention of [[S42201]]/`03` 2.3 is immaterial), so $\tau=2^{-6}\sum_x\zeta^{|x|-|Ox|}$. $Ox=x+|x|\mathbf1$: even $x$ fixed ($32$ terms, $+1$); odd $x$ complemented, exponent $2|x|-6$: $|x|=1$: $6\zeta^{-4}=-6$; $|x|=3$: $+20$; $|x|=5$: $6\zeta^4=-6$. Total $40/64=5/8$. Correct, and real.

The bound. $O^2=J^2+I=I$ over $\mathbb F_2$ ($J^2=6J=0$), so $R=r(O)^{\otimes n}$ is a real symmetric permutation involution: $R^\dagger=R$, $(R-I)^2=2(I-R)$. With $\psi=t^{\otimes n}$, regrouping by qubit, $\langle\psi^{\otimes6}|R|\psi^{\otimes6}\rangle=\tau^n$, so $\|\phi\|^2=\langle\psi^{\otimes6}|2(I-R)|\psi^{\otimes6}\rangle=2-2(5/8)^n$. I checked the distance directly in the Hilbert inner product, without the apolarity convention: put $G=P_{sym}(R-I)\phi\in\mathrm{Sym}^6$. Here $J_{6,5}=\mathrm{span}\{s^{\otimes6}\}$ ($d+1=k$), and $\langle G,s^{\otimes6}\rangle=\langle\phi,(R-I)s^{\otimes6}\rangle=0$ by $Rs^{\otimes6}=s^{\otimes6}$ ([[S42201]]), so $G\perp J_{6,5}$. $\langle G,\psi^{\otimes6}\rangle=\langle\phi,(R-I)\psi^{\otimes6}\rangle=\|\phi\|^2$, and $\|G\|\le\|(R-I)\phi\|=\|2(I-R)\psi^{\otimes6}\|=2\|\phi\|$. Hence $\mathrm{dist}(\psi^{\otimes6},J_{6,5})\ge|\langle G,\psi^{\otimes6}\rangle|/\|G\|\ge\|\phi\|/2=\frac12\sqrt{2-2(5/8)^n}$. Correct.

Small-case test, $n=1$. $J_{6,5}^\perp$ in $\mathrm{Sym}^6(\mathbb C^2)$ is spanned by the unique binary sextic through the six stabilizer points, $f=u_0u_1^5-u_0^5u_1$. Bombieri norm $\|f\|^2=2\cdot\frac{1!\,5!}{6!}=\frac13$; at $t=(1,\zeta)/\sqrt2$, $f(t)=\frac18(\zeta^5-\zeta)=-\frac\zeta4$. So the exact distance is $\frac{1/4}{1/\sqrt3}=\frac{\sqrt3}4$, and the card's bound gives $\frac12\sqrt{2-\frac54}=\frac{\sqrt3}4$: equality. This confirms both $\tau=5/8$ and the normalisation. For $n\ge2$ the bound is only a lower bound (one witness in a larger $J^\perp$).

Remark: the Description's "certifies only ratio $6/5$ (so $\chi_\delta\ge2$)" is right: [[S42200]] gives $\chi_\delta\ge\lceil6/5\rceil=2$ whenever $\frac12\sqrt{2-2(5/8)^n}>\sqrt{1-(1-\delta^2)^6}$.

## S42212

**Verdict: Correct.**

Is the type decomposition orthogonal in the inner product used for the distance? Yes. Let $e_j=u_j/\|u_j\|$ for $u_j\ne0$ ($j=0,\dots,M$); these are orthonormal because all the $u_j$, $u_0$ included, are mutually orthogonal (the Statement says so; without $u_0\perp u_j$ the claim would need changing). Extend to an orthonormal basis of $\mathbb C^N$. The normalised symmetric monomials $|\alpha\rangle=\binom k\alpha^{-1/2}\sum_{w\text{ of type }\alpha}e_{w_1}\otimes\cdots\otimes e_{w_k}$ are orthonormal in $(\mathbb C^N)^{\otimes k}$ with the ordinary Hilbert inner product (distinct types have disjoint word sets), which is the inner product in which [[S42200]] measures the distance. $\psi=\sum_j\sqrt{p_j}\,e_j$, so $\psi^{\otimes k}=\sum_\alpha\binom k\alpha^{1/2}\prod_jp_j^{\alpha_j/2}|\alpha\rangle$, weight $\binom k\alpha\prod_jp_j^{\alpha_j}$ = multinomial probability. Correct.

Membership of the bad types. If $\alpha_j>dR_j$ ($j\ge1$), write $u_j=\sum_{i\le R_j}c_is_i$; the symmetric power $u_j^{\alpha_j}$ expands into products $s^\beta$ with $|\beta|=\alpha_j>dR_j$, so some $\beta_i\ge d+1$ and $u_j^{\alpha_j}\in s_i^{d+1}\cdot\mathrm{Sym}^{\alpha_j-d-1}$ termwise. Multiplying by the remaining factors (symmetric product is associative and commutative) keeps it in $s_i^{d+1}\cdot\mathrm{Sym}^{k-d-1}\subseteq J_{k,d}$. So $|\alpha\rangle\in J_{k,d}$. Then $\mathrm{dist}(\psi^{\otimes k},J_{k,d})\le\|\psi^{\otimes k}-A\|=\|B\|$ with $A$ the bad part (in $J$) and $B$ the good part, and $\|B\|^2$ is exactly the multinomial probability of the good event by orthonormality. Note this is an upper bound, not a projection: good types may also meet $J$; the card's wording "leaves at most" is accurate.

Product form. Multinomial counts are negatively associated (Joag-Dev and Proschan 1983); the indicators of $\{\alpha_j\le dR_j\}$ are nonincreasing functions of disjoint coordinates, so $\Pr[\bigcap_j]\le\prod_j\Pr[\alpha_j\le dR_j]$ with marginals $\mathrm{Bin}(k,p_j)$. Correct. The single-span case is $M=1$, $u_1=P_W\psi$, $u_0=\psi-P_W\psi$, $R$ = number of spanning stabilizer states. Correct.

Small-case tests. (a) $\psi$ a stabilizer state, $W=\mathbb C\psi$, $R=1$: bound $\Pr[\mathrm{Bin}(k,1)\le d]=0$, and indeed $\psi^{\otimes k}=s^{k}\in J$. (b) $n=1$, $\psi=t$, $k=6$, $d=5$, $u_1\propto|+\rangle$, $u_2\propto|-\rangle$, $R_j=1$: $p_1=\cos^2\frac\pi8\approx0.854$; bound $1-p_1^6-p_2^6\approx0.612\ge$ the exact $\mathrm{dist}^2=3/16$ from the S42211 check. (c) $W=\mathbb C^2$, $R=2$, $k>2d$: bound $0$, consistent with $\chi(t)=2<k/d$.

Description (not the Statement). The Chernoff consequence "DD forces $\mathrm{cap}_W(T^{\otimes n})\le(1+o(1))\dim W\,n^{-2-\epsilon}+O(\ell\ln n/k)$": from $\mathrm{dist}\ge n^{-\ell}$ and the lower-tail bound $\Pr[\mathrm{Bin}(k,p)\le dR]\le e^{-(kp-dR)^2/(2kp)}$ when $kp>dR$, one gets $kp\le dR+O(\sqrt{dR\,\ell\ln n}+\ell\ln n)$; the $(1+o(1))$ factor is right when $dR\gg\ell\ln n$ (true at $d=k/n^{2+\epsilon}$ with $C>2+\epsilon$), otherwise it is a constant factor. Harmless.

## Verdict list

S42207 Correct; S42208 Correct; S42209 Fixable gap (minor: strictness of $k/d<2N/(N+1)$; fix by integrality, given above; Statement true as written); S42210 Correct; S42211 Correct; S42212 Correct.
