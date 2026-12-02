# 02 - Referee A on S42207-S42212

Role: fresh-context referee A, 2026-12-02. Cards read: S42207-S42212, and as stated S0001, S0040, S42200, S42201, S42202, S41581, S41577 (S42203 for comparison). Proof file: `01-witnesses.md` Sections 1-4; for S42210 also `attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md` Props 1.2, 2.1, 2.2.

Conventions checked once. [[S0040]]: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, so $\chi_\delta$ is nonincreasing in $\delta$ (a smaller error can only raise it). Whether $\partial_s$ means $\sum_is_i\partial_i$ or $\sum_i\bar s_i\partial_i$ never matters below: the set of stabilizer states is closed under complex conjugation.

## S42207

VERDICT: Correct (well posed; the Description's claim that DD implies DD-qp is right).

Well posed. All quantities are defined: $T^{\otimes m}$ on $m$ qubits, $N=2^m$, $J_{k,d}$ from [[S42200]] (needs $k>d\ge1$, which the Statement imposes), $\mathrm{dist}$ is the Euclidean distance of a unit vector of $(\mathbb C^N)^{\otimes k}$ to a subspace, so it lies in $[0,1]$. The quantifiers are in a sensible order (constants first, then all large $m$, then a witness pair $(k,d)$ per $m$). Degenerate choices are harmless: $C'=0$ forces $k\le1$, incompatible with $k>d\ge1$, so it just makes the statement false; $c=0$ asks for distance $1$.

Algebra of the threshold: with $\beta=(\gamma-2)/2$, $\beta+\beta^2/2=\frac{4(\gamma-2)+(\gamma-2)^2}{8}=\frac{(\gamma-2)(\gamma+2)}8$. Matches the Statement and `01-witnesses.md` 1.3. For $\gamma=2+\epsilon$: $\frac{\epsilon(4+\epsilon)}{8\ln15}=\frac{\epsilon(1+\epsilon/4)}{2\ln15}$, as the Description says; $1/(2\ln15)=0.1846$.

DD implies DD-qp. Suppose [[S42202]] holds with $(C,\epsilon,\ell)$, $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$.
- $d\ge1$ for large $n$: if $C<2+\epsilon$ then $d=0$ and DD is not even meaningful ($J_{k,0}$ is outside [[S42200]]; with the obvious extension $J_{k,0}=\mathrm{Sym}^k$ and the distance is $0$, the note on [[S42203]]). So DD forces $C\ge2+\epsilon$, and then $k\ge n^{2+\epsilon}$ gives $d\ge1$, and $k>d$ for $n\ge2$.
- $k/d\ge n^{2+\epsilon}$ since $d\le k/n^{2+\epsilon}$: $\gamma=2+\epsilon>2$.
- For any $C'>0$: $\lceil n^C\rceil\le n^C+1\le e^{C'(\ln n)^2}$ for large $n$. For any $c>0$: $n^{-\ell}=e^{-\ell\ln n}\ge e^{-c(\ln n)^2}$ for large $n$.
- Choose $c,C'>0$ with $c+C'/2<\epsilon(4+\epsilon)/(8\ln15)$, possible since the right side is positive.
So DD-qp holds with $(\gamma,c,C')=(2+\epsilon,c,C')$. The Description's sentence is right.

Remark (not a gap in the card). By the ledger protocol, a proved implication between two open statements is a reduction card; DD $\Rightarrow$ DD-qp is currently only in the Description and `related`. The coordinator may want a two-line reduction card (assumes S42202, concludes S42207) so that the chain S42202 -> S42207 -> S41800 shows in the graph; it duplicates [[S42203]] in effect, so it is optional.

## S42208

VERDICT: Correct.

Inputs used exactly as stated on their cards: [[S42200]] (dist $>\sqrt{1-(1-\delta^2)^k}$, $0<\delta<1$ $\Rightarrow$ $\chi_\delta(\psi)\ge k/d$); [[S41581]] ($m,\ell\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$: $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes n})$, $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}$); [[S41577]] (last line: $\chi_\delta(T^{\otimes m})$ nondecreasing in $m$).

Error budget, recomputed from the Statement of S41581. $n^\ell=15^{\ell^2}m^\ell$, so $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2-\ell^2}m^{-\ell}=7\delta\,56^{\ell/2}15^{-\ell(\ell+1)/2}m^{-\ell}$. At $\delta=\frac14$, with $L=\ln m$:
$\ln\delta_\ell=\ln\frac74+\frac\ell2\ln56-\frac\ell2\ln15-\frac{\ell^2}2\ln15-\ell L=\ln\frac74+\frac\ell2\ln\frac{56}{15}-\frac{\ell^2}2\ln15-\ell L$. Matches 1.1 and the card.

Step (i). $c_1=c+C'/2$, $\delta'=\frac12e^{-c_1L^2}\in(0,1)$. Bernoulli, $(1-x)^k\ge1-kx$ on $[0,1]$, gives $\sqrt{1-(1-\delta'^2)^k}\le\sqrt k\,\delta'\le e^{C'L^2/2}\cdot\frac12e^{-cL^2-C'L^2/2}=\frac12e^{-cL^2}<e^{-cL^2}\le\mathrm{dist}$. Strict, as S42200 needs. So $\chi_{\delta'}(T^{\otimes m})\ge k/d\ge m^\gamma$. Correct.

Step (ii). $b\in(0,\beta)$ with $(b+b^2/2)/\ln15>c_1$ exists: $b\mapsto b+b^2/2$ is continuous increasing and the hypothesis is $c_1<(\beta+\beta^2/2)/\ln15$. $a=b/\ln15$, $\ell=\lceil aL\rceil\ge1$. Since $-\frac{\ell^2}2\ln15-\ell L$ is decreasing in $\ell>0$, use $\ell\ge aL$ there and $\ell\le aL+1$ in the positive term:
$\ln\delta_\ell\le\ln\frac74+\frac{aL+1}2\ln\frac{56}{15}-\big(a+\frac{a^2\ln15}2\big)L^2$, and $a+\frac{a^2\ln15}2=\frac{b+b^2/2}{\ln15}>c_1$. The quadratic coefficient beats $c_1$ strictly and the rest is $O(L)$, so $\ln\delta_\ell<-c_1L^2-\ln2=\ln\delta'$ for large $m$. Then $\chi_{\delta_\ell}\ge\chi_{\delta'}$ (monotonicity in $\delta$) and S41581 at $\delta=\frac14$ gives $\chi_{1/4}(T^{\otimes n(m)})\ge\frac12m^\gamma$. Correct.

Step (iii). $n(m)=15^{\ell}m\le15^{aL+1}m=15e^{bL}m=15m^{1+b}$. So $\chi_{1/4}(T^{\otimes n(m)})\ge\frac12(n(m)/15)^{\gamma/(1+b)}$, and $1+\beta=\gamma/2$, $b<\beta$ give $\gamma/(1+b)>2$. Correct.

Step (iv). $n(m)$ is strictly increasing ($\ell(m)$ nondecreasing). $\ell(m+1)\le\ell(m)+1$ once $a\ln(1+1/m)\le1$, which holds for large $m$ even when $a$ is large (the proof file says "$n(m+1)\le30n(m)$" without this proviso; it is true for all large $m$, which is all that is used). Then $n(m+1)\le15\cdot15^{\ell(m)}\cdot2m=30n(m)$. For large $M$, $m$ maximal with $n(m)\le M$ tends to infinity and $n(m)>n(m+1)/30>M/30$. S41577 monotonicity: $\chi_{1/4}(T^{\otimes M})\ge\frac12(M/450)^{\gamma/(1+b)}\ge M^{2+\epsilon'}$ for any $0<\epsilon'<\gamma/(1+b)-2$ and large $M$. This is S41800 with $\delta=\frac14$. Correct.

Frontmatter: `uses` lists exactly the cards the proof uses; `assumes: [S42207]`, `concludes: [S41800]` are right. The Description reproduces 1.3 faithfully. Second-referee requirement applies (concludes the goal).

## S42209

VERDICT: Correct (one clause, the strict "$k/d<2N/(N+1)$", needs a line the proof file omits; it is supplied below and the Statement need not change).

Directional degree and additivity. $f(x+\tau s)=\sum_j\frac{\tau^j}{j!}(\partial_s^jf)(x)\in\mathbb C[x][\tau]$, so $\deg_sf$ (degree in $\tau$ over $\mathbb C[x]$, equal to the degree at generic $x$) is $\max\{j:\partial_s^jf\not\equiv0\}$, and $\partial_s^{d+1}f\equiv0$ iff $\deg_sf\le d$ (characteristic 0). For a product, the leading $\tau$-coefficients are nonzero elements of the domain $\mathbb C[x]$, their product is nonzero, so $\deg_s(g_1g_2)=\deg_sg_1+\deg_sg_2$. Correct.

Kernel. $\deg_sg\ge1$ iff $\partial_sg\not\equiv0$; $K_g=\{v:\partial_vg\equiv0\}$ is a complex subspace (linear in $v$), proper because $g$ is nonconstant. For unit $h\perp K_g$: $s\in K_g\Rightarrow\langle h|s\rangle=0$, so $\{\langle h|s\rangle\ne0\}\subseteq\{\deg_sg\ge1\}$. Correct.

Paley-Zygmund on the 2-design. $s$ uniform over the rays of $S$, $X=|\langle h|s\rangle|^2$. 1-design: $\mathbb EX=1/N$. 2-design: $\mathbb EX^2=\mathrm{tr}\big(|h\rangle\langle h|^{\otimes2}\cdot\frac{2P_{sym}}{N(N+1)}\big)=\frac2{N(N+1)}$. Cauchy-Schwarz $\mathbb EX=\mathbb E[X1_{X>0}]\le(\mathbb EX^2)^{1/2}\Pr[X>0]^{1/2}$ gives $\Pr[X>0]\ge\frac{1/N^2}{2/(N(N+1))}=\frac{N+1}{2N}$. Correct.

Main bound. $d\ge\max_s\deg_sf\ge\mathbb E_s\deg_sf=\sum_i\mathbb E_s\deg_sg_i\ge\sum_i\Pr[\deg_sg_i\ge1]\ge m\frac{N+1}{2N}$. Correct as stated ($\ge$).

Consequences.
- Irreducible factors of degree $\le e$: factor $f$ into $m'$ irreducible (necessarily homogeneous) factors, absorbing the unit; $k\le m'e$, $d\ge m'(N+1)/(2N)$, so $k/d\le2eN/(N+1)<2e$. Correct.
- Factor of degree $>r/2$: if all factors had degree $\le\lfloor r/2\rfloor$ then $k/d<2\lfloor r/2\rfloor\le r$. Correct. (Read "a form" as "a nonzero form": the zero form lies in $J^\perp_{k,d}$ and has no factors. The surrounding sentence is about products of nonconstant forms, so I take nonzero as intended; not a gap worth a new card.)
- Products of $k$ linear forms: the proof gives $d\ge k(N+1)/(2N)$, i.e. $k/d\le2N/(N+1)$, while the Statement says $<$. Strictness is true. Missing line: Paley-Zygmund is an equality only if $X$ takes a single nonzero value $c$ on $\{X>0\}$, and then the two moment equations force $c=2/(N+1)$. But in any orthonormal stabilizer basis (the computational one) $\sum_j|\langle h|s_j\rangle|^2=1$, so exactly $(N+1)/2$ basis states would have $X=c$, not an integer since $N=2^n$ is even. Hence $\Pr[X>0]>\frac{N+1}{2N}$ for every unit $h$, so $d>m\frac{N+1}{2N}$ strictly for every product of $m$ nonconstant forms, and $k/d<2N/(N+1)$ for products of linear forms. Suggest adding this line to `01-witnesses.md` 2.6 or to the card's Description.

Frontmatter. `uses: [S0001, S42200]`; the 2-design moments of stabilizer states are a standard literature input (as in [[S42002]]), fine.

## S42210

VERDICT: Correct (the clause $t^*\ge5$ rests on a literature input, [GNW] or [ZKGG], as the card says).

Degree count. $I_S$ is a homogeneous ideal with all nonzero homogeneous elements of degree $\ge t^*$, so $I_S^\mu$ is generated by homogeneous products of $\mu$ such elements, of degree $\ge\mu t^*$, and every nonzero homogeneous element of $I_S^\mu$ has degree $\ge\mu t^*$. With $\mu=k-d\ge1$: $k\ge(k-d)t^*$, i.e. $k(t^*-1)\le dt^*$, $k/d\le t^*/(t^*-1)$. Since $x\mapsto x/(x-1)$ decreases on $(1,\infty)$, $t^*\ge5$ gives $\le5/4$. The last sentence is the contrapositive (it does not even need $f\in J^\perp_{k,d}$). Correct.

$t^*\ge5$ (`03-directional-degree.md`, Prop. 2.2, with 1.2 and 2.1 for the identification of $J^\perp$ with fat-point forms, which the card only uses in its Description).
- Degree $\le3$: a degree-$j$ form $f(x)=\langle F|x^{\otimes j}\rangle$ ($F\in\mathrm{Sym}^j$) vanishing on $S$ is orthogonal to every $s^{\otimes j}$; stabilizer states are a 3-design, so $\sum_s|s^{\otimes j}\rangle\langle s^{\otimes j}|\propto P_{sym}$ for $j\le3$, which is invertible on $\mathrm{Sym}^j$; so $F=0$. Correct.
- Degree 4: $\langle s^{\otimes4}|\Pi_4|s^{\otimes4}\rangle=N^{-2}\sum_P\langle s|P|s\rangle^4=N^{-2}\cdot N=1/N$ (exactly $N$ Paulis stabilise $s$ up to sign, the rest have expectation $0$). By [GNW] (the stabilizer moment operator is a combination of the $R(T)$, $T\in\Sigma_{4,4}$, valid for every $n$) or by [ZKGG] (Schur on the two Clifford irreducibles $V_\pm$ of $\mathrm{Sym}^4$), the frame operator $F_4=\sum_s|s^{\otimes4}\rangle\langle s^{\otimes4}|$ restricted to $\mathrm{Sym}^4$ is $aP_++bP_-$, $P_+=P_{sym}\Pi_4$. Taking traces against $P_\pm$: $a\dim V_+=|S|/N>0$ and $b\dim V_-=|S|(1-1/N)>0$. So $F_4>0$ on $\mathrm{Sym}^4$ and no quartic vanishes on $S$. This uses only the two-block form of $F_4$, not the sign of the coefficient $\beta$ in 03's GNW computation, so it is a little more robust than the text there. $n=1$ is elementary (a binary quartic has at most 4 zeros, $S_1$ has 6 points). Correct given the literature input.
- The card does not claim $t^*=6$ (the quintic part of 03 Prop. 2.2 is only a sketch); good. $t^*\le6$ from [[S42201]] is stated only in the Description.

Frontmatter. `uses: [S0001, S42200, S42201]`; S42201 is used only for the remark $t^*\le6$, harmless.

## S42211

VERDICT: Correct.

Source of $R(O)$. I could not open the S42201 card file (no search tool in this session and its slug is not linked from the files I read); I used its content as recorded in `03-directional-degree.md` Prop. 2.3 and in the S42201 section of `attacks/auto-S42007-symmetric-rank-methods/05-referee-A.md`: $O=J-I$ on $\mathbb F_2^6$, $Ox=x+|x|\mathbf 1$, $r(O)|x\rangle=|Ox\rangle$ on $(\mathbb C^2)^{\otimes6}$, $R(O)=r(O)^{\otimes n}$ under regrouping, $R(O)s^{\otimes6}=s^{\otimes6}$ for every stabilizer state.

The sum giving 5/8. $t^{\otimes6}=2^{-3}\sum_x\zeta^{|x|}|x\rangle$, $\zeta=e^{i\pi/4}$. $\langle t^{\otimes6}|r(O)|t^{\otimes6}\rangle=2^{-6}\sum_x\overline{\zeta^{|Ox|}}\zeta^{|x|}=2^{-6}\sum_x\zeta^{|x|-|Ox|}$ (using $O^2=I$ to reindex; either sign of the exponent gives the same real sum).
- $|x|$ even: $Ox=x$, $32$ terms, each $1$: $32$.
- $|x|$ odd: $Ox=x+\mathbf 1$, $|Ox|=6-|x|$, exponent $2|x|-6$. $|x|=1$: $\zeta^{-4}=-1$, $\binom61=6$ terms: $-6$. $|x|=3$: $\zeta^0=1$, $\binom63=20$: $+20$. $|x|=5$: $\zeta^{4}=-1$, $6$ terms: $-6$. Odd total $8$.
- Sum $40$, value $40/64=5/8$. Correct. By regrouping, $\langle\psi^{\otimes6}|R|\psi^{\otimes6}\rangle=(5/8)^n$ for $\psi=t^{\otimes n}$.

Norm. $R$ is the permutation matrix of the involution $X\mapsto XO^{\mathsf T}$, so $R=R^\dagger=R^{-1}$ and $(R-I)^\dagger(R-I)=2I-2R$. Hence $\|\phi\|^2=2-2(5/8)^n$ for $\phi=(R-I)\psi^{\otimes6}$. Correct.

Witness and value. $g(x)=\langle\phi|(R-I)|x^{\otimes6}\rangle=\langle(R-I)\phi|x^{\otimes6}\rangle$, and $g(\psi)=\langle\phi|\phi\rangle=\|\phi\|^2$. For $k=6$, $d=5$: $J_{6,5}=\mathrm{span}\{s^{\otimes6}\}$, and $g(s)=\langle\phi|(R-I)s^{\otimes6}\rangle=0$, so the tensor $F$ of $g$ (the symmetric part of $(R-I)\phi$) is Hermitian-orthogonal to $J_{6,5}$ directly, with no apolarity convention involved. $\|F\|\le\|(R-I)\phi\|\le2\|\phi\|$. (In fact $O$ commutes with coordinate permutations, so $R$ commutes with permuting the six copies, $\phi$ is symmetric and $(R-I)\phi=-2\phi$, so $\|F\|=2\|\phi\|$ exactly; the bound is tight for this witness.) Then $\mathrm{dist}(\psi^{\otimes6},J_{6,5})\ge|\langle F|\psi^{\otimes6}\rangle|/\|F\|\ge\|\phi\|^2/(2\|\phi\|)=\frac12\sqrt{2-2(5/8)^n}$. Correct.

Description: "certifies only ratio $6/5$ (so $\chi_\delta\ge2$)" holds for small $\delta$ (e.g. $n=1$: distance $\ge0.433$, enough for $\delta<0.18$); fine as a description.

## S42212

VERDICT: Correct.

Orthogonality of type components. Drop pieces with $p_j=0$ (for them both events hold with probability 1). Put $e_j=u_j/\|u_j\|$, orthonormal, so $\psi=\sum_j\sqrt{p_j}e_j$ exactly. Expanding, $\psi^{\otimes k}=\sum_\alpha\big(\prod_jp_j^{\alpha_j/2}\big)E_\alpha$ with $E_\alpha=\sum_{w\text{ of type }\alpha}e_{w_1}\otimes\cdots\otimes e_{w_k}$. Words of different types are distinct orthonormal product vectors, so the $E_\alpha$ are mutually orthogonal and $\|E_\alpha\|^2=\binom k\alpha$. Hence $\psi^{\otimes k}=\sum_\alpha c_\alpha\hat E_\alpha$, $\hat E_\alpha$ unit and orthogonal, $|c_\alpha|^2=\binom k\alpha\prod_jp_j^{\alpha_j}$, the multinomial law. Correct.

Bad types lie in $J_{k,d}$. $E_\alpha$ is a multiple of the symmetric product $e_0^{\alpha_0}\cdots e_M^{\alpha_M}$. If $\alpha_j>dR_j$, write $u_j=\sum_{i\le R_j}c_is_i$; then $e_j^{\alpha_j}\propto\sum_{|\beta|=\alpha_j}\binom{\alpha_j}\beta c^\beta s^\beta$ and each term has some $\beta_i\ge d+1$ (pigeonhole), so it is $s_i^{d+1}\cdot y$; multiplying by the other factors keeps this form (symmetric product associative and commutative, as checked for [[S42200]]). So $E_\alpha\in J_{k,d}$. Correct; dependent $s_i$ are allowed.

First inequality. $\mathrm{dist}^2=\|\Pi_{J^\perp}\psi^{\otimes k}\|^2=\|\Pi_{J^\perp}\sum_{\alpha\in G}c_\alpha\hat E_\alpha\|^2\le\sum_{\alpha\in G}|c_\alpha|^2=\Pr[\alpha\in G]$, $G=\{\alpha:\alpha_j\le dR_j\ \forall j\ge1\}$. Correct.

Negative-association step. The counts $(\alpha_0,\dots,\alpha_M)$ of a multinomial are negatively associated (Joag-Dev and Proschan 1983, the multinomial example); so is any subfamily. For NA variables, $\mathbb E[f(X_A)g(X_B)]\le\mathbb Ef\,\mathbb Eg$ for disjoint $A,B$ and $f,g$ both nonincreasing. $1\{\alpha_1\le dR_1\}$ is nonincreasing in $\alpha_1$, and $\prod_{j\ge2}1\{\alpha_j\le dR_j\}$ is nonnegative and nonincreasing in $(\alpha_2,\dots,\alpha_M)$; induction gives $\Pr[\bigcap_{j\ge1}A_j]\le\prod_{j\ge1}\Pr[A_j]$, and $\alpha_j\sim\mathrm{Bin}(k,p_j)$. Correct.

Special case. $u_1=P_W\psi$, $u_0=\psi-P_W\psi$ are orthogonal, $M=1$, $R=$ the number of spanning stabilizer states. Correct.

Remark on the Description (not the Statement). "DD forces $\mathrm{cap}_W\le(1+o(1))\dim W\,n^{-2-\epsilon}+O(\ell\ln n/k)$": from $\Pr[\mathrm{Bin}(k,p)\le dR]\ge n^{-2\ell}$ and the Chernoff lower tail one gets $kp\le dR+O(\sqrt{kp\,\ell\ln n})$, hence $p\le(1+\eta)R\,d/k+O_\eta(\ell\ln n/k)$ for each fixed $\eta>0$. The $(1+o(1))$ with a uniform $O(\cdot)$ is slightly loose when $C=2+\epsilon$ (then $d$ is bounded); with $(1+\eta)$ and $O_\eta$ it is right. Also $d\le k/n^{2+\epsilon}$, so $dR/k\le R\,n^{-2-\epsilon}$. No effect on the verdict.

## Verdict list

S42207 Correct; S42208 Correct; S42209 Correct (add the one-line strictness argument above to the proof); S42210 Correct (given the GNW/ZKGG fourth-moment input); S42211 Correct; S42212 Correct.
