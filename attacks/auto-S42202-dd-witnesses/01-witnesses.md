# 01 - Witnesses for Conjecture DD (S42202)

Agent E, 2026-12-02. Ids from the block S42200-S42239 (agent E); proposed cards only, not in the ledger.

Status labels: PROVED, SKETCH, OPEN. Norm steps marked NORM-BASED.

## 0. Setup (from S42200, S42202, S42203, S41581)

$N=2^n$, $S=\mathrm{Stab}_n$, $J_{k,d}$ as in [[S42200]]. A form $f$ of degree $k$ is $d$-flat if $\partial_s^{d+1}f\equiv0$ for all $s\in S$; $f(\psi)=\langle F,\psi^{\otimes k}\rangle$, $\|f\|:=\|F\|$ (Bombieri). Robust value $v(f,\psi)=|f(\psi)|/\|f\|$; $\mathrm{dist}(\psi^{\otimes k},J_{k,d})=\max_f v(f,\psi)$ over $d$-flat $f$ (dual form, `03-directional-degree.md` 1.3(ii)). $t$ = the single-qubit $T$ state, $F_T=\cos^2\frac\pi8$.

Inputs used, as stated on the cards. [[S42200]]: $\mathrm{dist}>\sqrt{1-(1-\delta^2)^k}$ (implied by $\mathrm{dist}>\sqrt k\,\delta$) gives $\chi_\delta(\psi)\ge k/d$. [[S41581]]: for $\ell,m\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$, $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes n})$ with $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}$. [[S41577]] with $\epsilon=0$: $\chi_\delta(T^{\otimes M})\ge\chi_\delta(T^{\otimes n})$ for $n\le M$.

## 1. Error budget and DD-qp

**1.1 Rewriting $\delta_\ell$ at the small size.** Since $n^\ell=15^{\ell^2}m^\ell$, at $\delta=\frac14$
$$\delta_\ell=\tfrac74\,56^{\ell/2}\,15^{-\ell(\ell+1)/2}\,m^{-\ell},\qquad \ln\delta_\ell=\ln\tfrac74+\tfrac\ell2\ln\tfrac{56}{15}-\tfrac{\ell^2}2\ln15-\ell\ln m .$$
With $L=\ln m\ge2$ the right side is decreasing in $\ell\ge1$ (derivative $\le\frac12\ln\frac{56}{15}-L-\ell\ln15<0$). So the budget is: spending $\ell$ levels multiplies the qubit count by $15^\ell$ and buys error $\exp(-\ell L-\frac{\ln15}2\ell^2+O(\ell))$ at the small size. With $15^\ell=m^b$ ($\ell=bL/\ln15$): error $\exp\big(-\frac{b+b^2/2}{\ln15}L^2+O(L)\big)$ on $m^{1+b}$ qubits.

**1.2 Conjecture DD-qp($\gamma,c,C'$).** For all large $m$ there are integers $k>d\ge1$ with $k\le e^{C'(\ln m)^2}$, $k/d\ge m^\gamma$ and
$$\mathrm{dist}\big((T^{\otimes m})^{\otimes k},J_{k,d}\big)\ \ge\ e^{-c(\ln m)^2}.$$
(DD is the special case $k=\lceil m^C\rceil$, $\gamma=2+\epsilon$, distance $m^{-\ell'}$, which is DD-qp($2+\epsilon,c,C'$) for every $c,C'>0$.)

**Proposition 1.3 (DD-qp implies S41800). PROVED.** Let $\gamma>2$, $\beta=\frac{\gamma-2}2$, and suppose DD-qp($\gamma,c,C'$) with
$$c+\tfrac{C'}2\ <\ \frac{\beta(1+\beta/2)}{\ln15}.$$
Then there is $\epsilon'>0$ with $\chi_{1/4}(T^{\otimes M})\ge M^{2+\epsilon'}$ for all large $M$.

Proof. Put $c_1=c+C'/2$, $L=\ln m$. Pick $b\in(0,\beta)$ with $(b+b^2/2)/\ln15>c_1$ (possible by the hypothesis and continuity), $a=b/\ln15$, $\ell(m)=\lceil aL\rceil$, $n(m)=15^{\ell(m)}m$.
(i) Certificate. $\delta'(m):=\frac12e^{-c_1L^2}$. Then $\sqrt k\,\delta'\le\frac12e^{C'L^2/2}e^{-c_1L^2}=\frac12e^{-cL^2}<\mathrm{dist}$, so [[S42200]] gives $\chi_{\delta'}(T^{\otimes m})\ge k/d\ge m^\gamma$.
(ii) Error reduction. By 1.1 and monotonicity of the bound in $\ell$, $\ln\delta_{\ell(m)}\le\ln\frac74+\frac{aL+1}2\ln\frac{56}{15}-(a+\frac{a^2\ln15}2)L^2<-c_1L^2-\ln2=\ln\delta'$ for large $m$, because $a+\frac{a^2\ln15}2=\frac{b+b^2/2}{\ln15}>c_1$. A smaller error can only raise $\chi$, so [[S41581]] gives $\chi_{1/4}(T^{\otimes n(m)})\ge\frac12\chi_{\delta_{\ell}}(T^{\otimes m})\ge\frac12\chi_{\delta'}(T^{\otimes m})\ge\frac12m^\gamma$.
(iii) Size. $n(m)\le15\cdot15^{aL}m=15\,m^{1+b}$, so $m\ge(n(m)/15)^{1/(1+b)}$ and $\chi_{1/4}(T^{\otimes n(m)})\ge\frac12(n(m)/15)^{\gamma/(1+b)}$; since $1+\beta=\gamma/2$ and $b<\beta$, $\gamma/(1+b)>2$.
(iv) All $M$. $n(m)$ is increasing in $m$ and $n(m+1)\le15\cdot15^{\ell(m)}(m+1)\le30\,n(m)$. For large $M$ let $m$ be largest with $n(m)\le M$; then $n(m)\ge M/30$ and $m\to\infty$ with $M$. By [[S41577]], $\chi_{1/4}(T^{\otimes M})\ge\chi_{1/4}(T^{\otimes n(m)})\ge\frac12(M/450)^{\gamma/(1+b)}$, which is $\ge M^{2+\epsilon'}$ for any $\epsilon'<\gamma/(1+b)-2$ and large $M$. $\square$ NORM-BASED (step (i), via [[S42200]]).

**1.4 Answer to "is $e^{-c(\log n)^2}$ enough?"** Yes, but only for small $c$: with $\gamma=2+\epsilon$ and polynomial $k$ ($C'$ may be taken arbitrarily small since $\frac12\ln k=O(L)$), the condition is
$$c\ <\ \frac{\epsilon(1+\epsilon/4)}{2\ln15}\approx0.185\,\epsilon\,(1+\epsilon/4).$$
The threshold is the exact frontier of this route: $\max\{\ell L+\frac{\ln15}2\ell^2:\ 15^\ell\le m^\beta\}=\frac{\beta+\beta^2/2}{\ln15}L^2$, and $15^\ell>m^{\beta}$ destroys the exponent. So, at fixed $\gamma$, a distance $e^{-\omega((\log m)^2)}$ cannot be converted to S41800 through [[S42200]] + [[S41581]] + [[S41577]]. (Remark, PROVED by the same computation: if the witnesses come with ratio $k/d\ge m^{\gamma}$ for every $\gamma$ at distance $e^{-c(\ln m)^2}$, $c$ and $C'$ independent of $\gamma$, then S41800 follows, since the threshold grows like $\gamma^2/(8\ln15)$.)

**1.5 Two cheaper observations. PROVED.** (a) Loss in $k$: the certificate costs $\sqrt k$, so $k$ up to $e^{C'(\ln m)^2}$ is admissible, not only $k=m^C$. (b) The factor $2$ of [[S41581]] and the factor $30$ from interpolation cost only constants. So the binding constraint is the error-versus-size trade of distillation, quadratic in $\ell$.


## 2. Products of linear forms

Let $h_1,\dots,h_k$ be unit vectors, $f(x)=\prod_i\langle h_i|x\rangle$, $a_i=|\langle h_i|\psi\rangle|$, $G_{ij}=\langle h_i|h_j\rangle$, $A_s=\{i:\langle h_i|s\rangle\ne0\}$.

**2.1 Flatness. PROVED.** $f$ is $d$-flat iff $|A_s|\le d$ for all $s\in S$. Proof: $f(x+\tau s)=\prod_i(\langle h_i|x\rangle+\tau\langle h_i|s\rangle)$ has degree $\le|A_s|$ in $\tau$, and its $\tau^{|A_s|}$ coefficient $\prod_{i\in A_s}\langle h_i|s\rangle\prod_{i\notin A_s}\langle h_i|x\rangle$ is nonzero for generic $x$. $\partial_s^{d+1}f\equiv0$ iff $\tau\mapsto f(x+\tau s)$ has degree $\le d$ for all $x$. $\square$

**2.2 Value. PROVED.** $F=P_{sym}(h_1\otimes\dots\otimes h_k)$ represents $f$, and $\|F\|^2=\frac1{k!}\sum_\pi\prod_i\langle h_i|h_{\pi(i)}\rangle=\mathrm{per}(G)/k!$. So $v(f,\psi)^2=k!\prod_ia_i^2/\mathrm{per}(G)$.

**2.3 Exact certificate = covering bound. PROVED.** If all $a_i\ne0$ and $\psi=\sum_{j\le r}c_js_j$, each $i$ has some $j$ with $i\in A_{s_j}$, so $k\le\sum_j|A_{s_j}|\le rd$. (This is Prop. 1.1 of `03` specialised; it needs no symmetric algebra.)

**2.4 Universal inequalities for $d$-flat products, any unit $\psi$. PROVED.**
(a) $\sum_ia_i^2\le d$. Take any orthonormal stabilizer basis $\{s_j\}$, $\psi=\sum_jc_js_j$, $p_j=|c_j|^2$, $B_i=\{j:\langle h_i|s_j\rangle\ne0\}$. Cauchy-Schwarz: $a_i^2\le\sum_{j\in B_i}p_j\cdot\sum_j|\langle h_i|s_j\rangle|^2=p(B_i)$, and each $j$ lies in at most $d$ sets $B_i$ (2.1), so $\sum_ip(B_i)\le d$.
(b) $v^2\le1-(1-a_{\min}^2)^k\le k\,a_{\min}^2$: the unit vector $\varphi\propto(I-|h_i\rangle\langle h_i|)\psi$ has $f(\varphi)=0$, so $|f(\psi)|=|\langle F,\psi^{\otimes k}-\lambda\varphi^{\otimes k}\rangle|\le\|F\|\min_\lambda\|\psi^{\otimes k}-\lambda\varphi^{\otimes k}\|$. So a witness of value $v$ has every $a_i\ge v/\sqrt k$.
(c) Permanental Cauchy-Binet. With $H_{ij}=\langle h_i|s_j\rangle$ ($k\times N$) and $H[\alpha]$ the $k\times k$ matrix with column $j$ repeated $\alpha_j$ times: $f(\psi)=\sum_{|\alpha|=k}c^\alpha\,\mathrm{per}H[\alpha]/\alpha!$ and $\mathrm{per}(G)=\mathrm{per}(HH^*)=\sum_\alpha|\mathrm{per}H[\alpha]|^2/\alpha!$. Cauchy-Schwarz gives
$$v(f,\psi)^2\ \le\ \Pr_{\alpha\sim\mathrm{Mult}(k,p)}\big[\mathrm{per}H[\alpha]\ne0\big]\ \le\ \Pr\big[\text{the draws admit a perfect matching to the }h_i\text{ along }j\in B_i\big].$$
(d) $v^2\le k!\prod_ia_i^2\le e\sqrt k\,(k\max_ia_i^2/e)^k$ (Marcus, $\mathrm{per}\,G\ge1$). So a useful witness needs $\max_ia_i^2\gtrsim1/k$; e.g. if all $h_i$ are stabilizer states and $\psi=T^{\otimes n}$, $a_i^2\le\cos^{2n}\frac\pi8$ and $v^2\le k!\,2^{-0.228nk}$, negligible for $k=n^{O(1)}$.

**2.5 Orthogonal clusters: the multinomial barrier. PROVED (universal in $\psi$).** Suppose the $h_i$ are partitioned into clusters $c$ with mutually orthogonal spans $V_c$, $k_c=|c|$. Then $G$ is block diagonal, $\mathrm{per}\,G=\prod_c\mathrm{per}\,G_c$, and with $q_c=\|P_{V_c}\psi\|^2$ ($\sum_cq_c\le1$) and $v_c\le1$ the value of $f_c=\prod_{i\in c}\langle h_i|\cdot\rangle$ at $P_{V_c}\psi/\sqrt{q_c}$:
$$v^2=\binom k{(k_c)_c}\prod_cq_c^{k_c}v_c^2\ \le\ \frac{k!}{k^k}\prod_c\frac{k_c^{k_c}}{k_c!}\ \le\ e^{1/12}\sqrt{2\pi k}\prod_c(2\pi k_c)^{-1/2}.$$
(The middle step maximises the multinomial atom over $q$ at $q_c=k_c/k$; the last uses $m!\ge\sqrt{2\pi m}(m/e)^m$ and $k!\le e^{1/(12k)}\sqrt{2\pi k}(k/e)^k$.) If moreover every cluster has $k_c\le D$, then, since $x\mapsto\ln(2\pi x)/x$ decreases on $[1,\infty)$, $\sum_c\ln(2\pi k_c)\ge\frac kD\ln(2\pi D)$ and
$$v^2\ \le\ e^{1/12}\sqrt{2\pi k}\,(2\pi D)^{-k/D}.$$
Orthonormal blocks ($h_i\in\{g_1,\dots,g_{r'}\}$, $g_j$ orthonormal): $k_c\le d$ is forced (any $s$ with $\langle s|g_j\rangle\ne0$ meets the whole block), so with $r=k/d$: $v^2\le e^{1/12}\sqrt{2\pi k}\,(2\pi d)^{-r}$, i.e. $v\lesssim k^{1/4}(2\pi k/r)^{-r/2}$, confirming the heuristic $k^{-r/2}$ up to $r^{r/2}$.

Near-orthogonal clusters: by Lieb's inequality $\mathrm{per}\,G\ge\prod_c\mathrm{per}\,G_c$ and $v_c\le\|P_{V_c}\psi\|^{k_c}$, the same bound holds times $Q^k$, $Q=\|\sum_cP_{V_c}\|$. PROVED. (2.6 makes all of 2.4-2.5 moot for $r\ge2$.)

**2.6 Theorem (products certify at most 2). PROVED.** Let $f=\prod_{i=1}^mg_i$ with nonconstant forms $g_i$ of degrees $e_i$, $k=\sum_ie_i$. If $f$ is $d$-flat then
$$d\ \ge\ \frac{N+1}{2N}\,m\ >\ \frac m2,\qquad\text{so}\qquad\frac kd\ <\ \frac{2k}m=2\bar e .$$
In particular a $d$-flat product of $k$ linear forms has $k/d<2N/(N+1)<2$: it never certifies $\chi\ge3$, exactly or robustly, at any $\psi$.
Proof. For a form $g$ and a vector $s$ let $\deg_sg$ be the degree of $\tau\mapsto g(x+\tau s)$ for generic $x$; then $\deg_s(g_1g_2)=\deg_sg_1+\deg_sg_2$ (top coefficients multiply; the polynomial ring is a domain), and $d$-flat means $\deg_sf\le d$ for all $s\in S$. Now $\deg_sg=0$ iff $\partial_sg\equiv0$, and $K_g=\{v:\partial_vg\equiv0\}$ is a linear subspace, proper since $g$ is nonconstant. Pick a unit $h\perp K_g$. Then $\Pr_s[\deg_sg\ge1]\ge\Pr_s[\langle h|s\rangle\ne0]$ for $s$ uniform on $S$ (one vector per ray). With $X=|\langle h|s\rangle|^2$, the 2-design property of $S$ gives $\mathbb EX=1/N$, $\mathbb EX^2=2/(N(N+1))$, and Paley-Zygmund gives $\Pr[X>0]\ge(\mathbb EX)^2/\mathbb EX^2=(N+1)/(2N)$. Hence $d\ge\max_s\deg_sf\ge\mathbb E_s\sum_i\deg_sg_i\ge m(N+1)/(2N)$. Strictness (added after refereeing, `02-referee-A.md`, `03-referee-B.md`): $\Pr_s[\langle h|s\rangle\ne0]=a/|S|$ with $a$ an integer, while $|S|\cdot\frac{N+1}{2N}=\frac{(2^n+1)\prod_{i=1}^n(2^i+1)}2$ is half an odd integer; so the inequality is strict, $d>m(N+1)/(2N)$, and products of $k$ linear forms have $k/d<2N/(N+1)$. $\square$
Corollaries. (a) The orthonormal-block witnesses of 2.5 with $r\ge2$ do not exist. (b) Products of the GNW forms of degree $t$ certify $k/d<2t$, products of sextics $<12$ (truth $6/5$). (c) The user's heuristic $k^{-r/2}$ is moot: the obstruction is to flatness, not to the value. This is the analogue for the directional-degree method of the 2-design barrier [[S42002]], and uses the same input (the second moment of stabilizer states).
(d) Any witness with $k/d\ge2\bar e$ must be a form that does not factor into pieces of average degree $\le\bar e$; in particular every useful witness for DD ($k/d\ge n^{2+\epsilon}$) has an irreducible factor of degree $>n^{2+\epsilon}/2$.

Proof of (d): if all irreducible factors had degree $\le e$, then $\bar e\le e$ and $k/d<2e$. $\square$



## 3. Sums, commutant forms, symmetrisation

**3.1 Symmetrisation is free; the optimal witness is equivariant. PROVED.** Let $G_T$ be the group of Cliffords $U$ with $U T^{\otimes n}=e^{i\theta_U}T^{\otimes n}$; it contains the qubit permutations and $V^{\otimes}$-products of $V=\frac{X+Y}{\sqrt2}=\begin{pmatrix}0&e^{-i\pi/4}\\e^{i\pi/4}&0\end{pmatrix}$, which is a Clifford ($X\leftrightarrow Y$, $Z\mapsto-Z$) with $Vt=t$. $J_{k,d}$ is invariant under every $U^{\otimes k}$ with $U$ Clifford, so for a $d$-flat $f$ the average $\bar f=\frac1{|G_T|}\sum_Ue^{-ik\theta_U}f\circ U$ is $d$-flat, $\bar f(\psi)=f(\psi)$, and $\|\bar f\|\le\|f\|$ (a compression by the isotypic projector). The maximiser of $v(\cdot,\psi)$ is $\Pi_{J^\perp}\psi^{\otimes k}$, which is $G_T$-equivariant. So averaging over the symmetry group never hurts but adds nothing beyond restricting the search to equivariant $f$; the question is entirely quantitative.

**3.2 Products of witnesses. PROVED.** If $f_i$ is $d_i$-flat of degree $k_i$ then $f_1f_2$ is $(d_1+d_2)$-flat of degree $k_1+k_2$ (`03`, 2.1(c)), and $v(f_1f_2,\psi)\ge v(f_1,\psi)v(f_2,\psi)$, since $\|P_{sym}(F_1\otimes F_2)\|\le\|F_1\|\|F_2\|$. The ratio is a weighted average, so products never raise $k/d$; by 2.6, a product of factors of degree $\le e$ has $k/d<2e$.

**3.3 Ideal-power barrier. PROVED given $t^*(n)\ge5$ (`03`, Prop. 2.2, from [GNW]/[ZKGG]).** Let $I=I_S$ (forms vanishing on $S$), $\alpha(I)=t^*$. A $d$-flat $f$ of degree $k$ lies in $I^{(\mu)}$, $\mu=k-d$. If $f\in I^\mu$ then $k\ge\alpha(I^\mu)\ge\mu t^*$, i.e. $k/d\le t^*/(t^*-1)\le5/4$. So every witness with $k/d>5/4$ lies in $I^{(k-d)}\setminus I^{k-d}$: sums of products of $k-d$ vanishing forms (all products and contractions of the GNW sextics $\langle\phi|(R(J-I)-I)|x^{\otimes6}\rangle$, and of the degree-$t$ forms from other stochastic orthogonal $O$, as long as one only uses that each factor vanishes on $S$) are excluded. A useful witness must exploit the gap between symbolic and ordinary powers of the stabilizer ideal, and by 2.6(d) must have an irreducible factor of degree $>\frac12k/d$.

**3.4 The sextic is a constant-value witness at $T^{\otimes n}$. PROVED.** Let $O=J-I$ on $\mathbb F_2^6$, $R=R(O)=r(O)^{\otimes n}$ (a permutation unitary), $\psi=T^{\otimes n}$, $\phi=(R-I)\psi^{\otimes6}$, $g(x)=\langle\phi|(R-I)|x^{\otimes6}\rangle$, which is $5$-flat of degree $6$ (`03`, Prop. 2.3). Its tensor is $P_{sym}(R^\dagger-I)\phi$, of norm $\le2\|\phi\|$, and $g(\psi)=\|\phi\|^2$, so $v(g,\psi)\ge\|\phi\|/2=\frac12\sqrt{2-2\,\mathrm{Re}\,\tau^n}$ with $\tau=\langle t^{\otimes6}|r(O)|t^{\otimes6}\rangle=2^{-6}\sum_{x\in\mathbb F_2^6}\zeta^{|x|-|Ox|}$, $\zeta=e^{i\pi/4}$. Even $x$: $Ox=x$ (32 terms, $+1$). Odd $x$: $|Ox|=6-|x|$, exponent $2|x|-6\in\{-4,0,4\}$: $-6+20-6=8$. So $\tau=\frac{40}{64}=\frac58$ and
$$\mathrm{dist}\big((T^{\otimes n})^{\otimes6},J_{6,5}\big)\ \ge\ \tfrac12\sqrt{2-2(5/8)^n}\ \to\ \tfrac1{\sqrt2}.$$
(This is GNW stabilizer testing in the language of $J$. It certifies only $\chi_\delta\ge2$ for $\delta<0.28$; with 3.2, $k=6m$, $d=5m$ keeps ratio $6/5$ at value $\ge2^{-m/2}(1-o(1))$.)

**3.5 Pullbacks and tensor products. PROVED.** (a) If $A$ is a linear map sending every stabilizer state to a multiple of a stabilizer state or to $0$ (a stabilizer map), then $g\circ A$ is $d$-flat whenever $g$ is, since $\partial_s(g\circ A)=(\partial_{As}g)\circ A$; but $v(g\circ A,\psi)\ge v(g,\widehat{A\psi})(\|A\psi\|/\|A\|)^k$ only, and for non-unitary $A$ (postselection, the distillation instrument of [[S41580]]) $\|A\psi\|/\|A\|$ is a constant $<1$, so the value decays like $c^k$ with $k\ge n^{2+\epsilon}$: transporting a witness from few qubits to many through stabilizer maps is too expensive. (b) For $d_i$-flat $f_i$ on $n_i$ qubits of the same degree $k$, the regrouped tensor $F_1\otimes F_2$ defines a form $f$ on $n_1+n_2$ qubits with $v(f,\psi_1\otimes\psi_2)=v_1v_2$ (exact, the tensor is still symmetric), and $\deg_sf\le\min(d_1,d_2)$ along product stabilizers; but along a stabilizer $s$ of Schmidt rank $\rho$ across the cut, $\deg_sf\le\rho\min(d_1,d_2)$ is all one gets (write $F_2=\sum_\beta w_\beta^{\otimes k}$; each term is $f_1$ along the direction $s\bar w_\beta$, a combination of $\rho$ stabilizer states, where $f_1$ has degree $\le\rho d_1$), and $\rho$ reaches $2^{\min(n_1,n_2)}$. So tensoring halves the ratio per Schmidt doubling. Neither construction builds large-$n$ witnesses from small ones.

**3.6 Where Task 3 stands. OPEN.** I found no explicit $d$-flat family with $k/d$ superlinear in $n$, at any value. The only known source of such forms is the dimension count [[S42204]] ($k=n^C$, $d\approx\frac n2+\frac C2\log_2n$, ratio $\approx2n^{C-1}$), non-explicit, value at $T^{\otimes n}$ unknown. The obstructions found: 2.6 (no factorisation into small pieces), 3.3 (not in ordinary powers of $I_S$, so nothing built from vanishing forms by products and contractions), 3.5 (no transport from small $n$). What survives: equivariant forms with a huge irreducible factor, built from multiplicity conditions directly (for instance $\Pi_{J^\perp}$ applied to $\psi^{\otimes k}$ itself, which is DD), or from a different algebraic source (forms defined through the Clifford/Weil representation on $\mathrm{Sym}^k$, i.e. the DD' spectral route [[S42205]]).


## 4. Could DD be false?

**4.1 Capture upper bound on the distance. PROVED.** Let $\psi$ be a unit vector and $\psi=u_0+u_1+\dots+u_M$ with the $u_j$ mutually orthogonal and $u_j$ ($j\ge1$) in a span $W_j$ of $R_j$ stabilizer states; $p_j=\|u_j\|^2$. Then
$$\mathrm{dist}^2\big(\psi^{\otimes k},J_{k,d}\big)\ \le\ \Pr_{\alpha\sim\mathrm{Mult}(k;p_0,\dots,p_M)}\big[\alpha_j\le dR_j\ \forall j\ge1\big]\ \le\ \prod_{j\ge1}\Pr\big[\mathrm{Bin}(k,p_j)\le dR_j\big].$$
Proof. In an orthonormal basis containing $u_j/\|u_j\|$, the symmetric monomials $u^\alpha=u_0^{\alpha_0}\cdots u_M^{\alpha_M}$ with different $\alpha$ are orthogonal and $\psi^{\otimes k}=\sum_\alpha\binom k\alpha^{1/2}\cdots$ has weight $\binom k\alpha\prod p_j^{\alpha_j}$ on type $\alpha$. If $\alpha_j>dR_j$ for some $j\ge1$, then $u_j^{\alpha_j}\in J_{\alpha_j,d}$ (pigeonhole on the expansion of $u_j=\sum_{i\le R_j}c_is_i$, as in [[S42200]]), and $J$ is closed under symmetric multiplication by any vector, so $u^\alpha\in J_{k,d}$. Projecting onto $J^\perp$ keeps only types with all $\alpha_j\le dR_j$. The product form uses negative association of multinomial counts (Joag-Dev and Proschan 1983) for the decreasing events $\{\alpha_j\le dR_j\}$. $\square$ NORM-BASED.

**4.2 What DD forces, and why this is no refutation. PROVED (consequence of 4.1).** With $M=1$, $W$ any stabilizer span of dimension $R$, $u_1=P_W\psi$: $\mathrm{dist}^2\le\Pr[\mathrm{Bin}(k,\mathrm{cap}_W(\psi))\le dR]$. So DD at $(C,\epsilon,\ell')$ forces, by Chernoff, $k\,\mathrm{cap}_W(T^{\otimes n})\le dR+O(\sqrt{dR\,\ell'\ln n}+\ell'\ln n)$ for every stabilizer span $W$, i.e.
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ (1+o(1))\,\dim W\cdot n^{-2-\epsilon}+O(\ell'\ln n/k)\qquad\text{for all }W.$$
This is the capture form of the goal at exponent $\epsilon$ ([[S41671]]: $\chi_\delta\approx\min_W\dim W/\mathrm{cap}_W$ up to the factors $(1-\delta^2)$, $2\delta^{-2}$). With many pieces, 4.1 makes the distance $e^{-\Omega(M)}$ only if $kp_j\ge dR_j-O(\sqrt{kp_j})$ for $\Omega(M)$ pieces, which by summing needs $\sum_jR_j\le\frac kd(1-p_0)(1+O(\sqrt{M/k}))$: a rank-$\approx k/d$ approximation of $T^{\otimes n}$ with residual $p_0$, i.e. a failure of the goal at exponent $\epsilon$. So decompositions refute DD only when they refute the corresponding rank bound. No construction of this kind is known (sparsification needs rank $2^{0.228n}$).

**4.3 No border-rank phenomenon from the powers. PROVED.** Spans of at most $R$ stabilizer states form a finite union of subspaces, a closed set; so "$\psi$ is a limit of rank-$R$ vectors" means rank $\le R$, and the powers $\varphi^{\otimes k}$, $\chi(\varphi)<k/d$, all lie in the closed subspace $J_{k,d}$ with no new limit points. Since $T^{\otimes n}$ is a product state one might hope for an algebraic membership through $\mathrm{Sym}^n(\mathbb C^2)$: but the stabilizer points in the symmetric subspace are only the 18 symmetric stabilizer rays, whose span misses $T^{\otimes n}$ for $n\ge6$ (round 15, memory), and restriction to a subspace only loses conditions, so this gives nothing (`03`, 3.2(b): no obstruction).

**4.4 The only way DD can fail beyond the goal. PROVED (reformulation).** For each $s$, $\|\Pi_{V_s}\psi^{\otimes k}\|^2=\Pr[\mathrm{Bin}(k,F_s)\ge d+1]\le\binom k{d+1}\cos^{2n(d+1)}\frac\pi8$ (`04`, frame lemma), which is $2^{-\Omega(nd)}$ for $k=n^C$, $d\ge n$. So $T^{\otimes n}$ is almost orthogonal to every single block $V_s=s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$, and, if DD fails at a given $(k,d)$, then (by [[S42206]]'s frame lemma) $\lambda_{k,d}\le2^{-\Omega(nd)+n^2/2+O(n)}$: the $|S|$ blocks must combine with super-exponentially large cancelling coefficients $y_s$ in $\sum_ss^{d+1}y_s\approx(T^{\otimes n})^{\otimes k}$. I found no mechanism for this and no reason against it. Counting (Prop. 2.7 of `03`) says Haar-random states are far from $J$ already at $d\approx n$; $T^{\otimes n}$ has the stabilizer-fidelity profile of a typical state up to the exponent ($F_T=2^{-0.228n}$ versus $\approx2^{-n}$), and every trivial membership (4.1, 4.3) is controlled by rank or capture. Verdict: no a priori reason for DD to fail; a refutation would have to be a near-dependency among the $V_s$, i.e. a failure of DD' [[S42205]] severe enough to matter at $T$. OPEN.


## 5. Summary: proved statements, proposed cards, where routes broke, Attempts

### (a) Strongest PROVED statements
1. (1.3) DD-qp$(\gamma,c,C')$ with $\gamma>2$ and $c+C'/2<\beta(1+\beta/2)/\ln15$, $\beta=\frac{\gamma-2}2$, implies $\chi_{1/4}(T^{\otimes M})\ge M^{2+\epsilon'}$ for large $M$. For $\gamma=2+\epsilon$ and polynomial $k$: distance $e^{-c(\ln n)^2}$ suffices iff (on this route) $c<\epsilon(1+\epsilon/4)/(2\ln15)$; $e^{-\omega(\log^2n)}$ does not suffice at fixed $\gamma$.
2. (2.6) If $f=\prod_{i\le m}g_i$ (nonconstant forms) is $d$-flat on $n$ qubits then $d\ge m(N+1)/(2N)$. Products of linear forms have $k/d<2$; any witness with $k/d\ge r$ has an irreducible factor of degree $>r/2$. (Paley-Zygmund on the 2-design.)
3. (3.3) If $k/d>t^*/(t^*-1)$ (so if $k/d>5/4$, given $t^*\ge5$), no $d$-flat form of degree $k$ lies in $I_S^{\,k-d}$.
4. (3.4) $\mathrm{dist}((T^{\otimes n})^{\otimes6},J_{6,5})\ge\frac12\sqrt{2-2(5/8)^n}$.
5. (4.1) For orthogonal decompositions $\psi=u_0+\sum_{j\le M}u_j$, $u_j$ in a span of $R_j$ stabilizer states: $\mathrm{dist}^2(\psi^{\otimes k},J_{k,d})\le\prod_j\Pr[\mathrm{Bin}(k,\|u_j\|^2)\le dR_j]$. So DD forces $\mathrm{cap}_W(T^{\otimes n})\le(1+o(1))\dim W\,n^{-2-\epsilon}$ for all stabilizer spans $W$.
6. (2.2, 2.4, 2.5, 3.1, 3.2, 3.5) Value formula $v^2=k!\prod a_i^2/\mathrm{per}\,G$; $\sum_ia_i^2\le d$; the multinomial bound for orthogonal clusters; symmetrisation is free; products multiply values and average ratios; stabilizer-map pullbacks preserve flatness at cost $(\|A\psi\|/\|A\|)^k$; tensoring multiplies $d$ by the Schmidt rank.

### (b) Proposed cards (ids S42210-S42215, chosen above the existing S42200-S42206 of this block; not in the ledger)

Coordinator note (agent E): carded with renumbered ids. S42210 here = [[S42207]], S42211 = [[S42208]], S42212 = [[S42209]], S42213 = [[S42210]], S42214 = [[S42211]], S42215 = [[S42212]]. The ids S42210-S42215 below refer to the old numbering.
- **S42210** (conjecture, stated) Conj DD-qp: there are $\gamma>2$, $c,C'\ge0$ with $c+C'/2<\frac{(\gamma-2)(\gamma+2)}{8\ln15}$ such that for all large $m$ some $k\le e^{C'(\ln m)^2}$, $d\ge1$, $k/d\ge m^\gamma$ have $\mathrm{dist}((T^{\otimes m})^{\otimes k},J_{k,d})\ge e^{-c(\ln m)^2}$. (Note $\beta(1+\beta/2)=\frac{(\gamma-2)(\gamma+2)}8$.) Uses S42200. Related S42202 (DD implies DD-qp: take $\gamma=2+\epsilon$, any small $c$, $C'$).
- **S42211** (theorem, proved) reduction DD-qp (S42210) implies S41800; uses S42200, S41581, S41577; assumes S42210; concludes S41800; proof `attacks/auto-S42202-dd-witnesses/01-witnesses.md` 1.3. Needs two referees (concludes the goal).
- **S42212** (theorem, proved) products of $m$ nonconstant forms that are $d$-flat have $d\ge m(N+1)/(2N)$; products of linear forms certify $k/d<2$; witnesses with $k/d\ge r$ have an irreducible factor of degree $>r/2$. Uses S42200, S0001. Proof 2.6. Tags barrier, polynomial-method.
- **S42213** (proposition, proved given $t^*\ge5$ from `03` Prop. 2.2) ideal-power barrier, 3.3. Uses S42200.
- **S42214** (proposition, proved) the GNW sextic gives $\mathrm{dist}((T^{\otimes n})^{\otimes6},J_{6,5})\ge\frac12\sqrt{2-2(5/8)^n}$, with $\langle t^{\otimes6}|r(J-I)|t^{\otimes6}\rangle=5/8$. Uses S42200, S42201. Proof 3.4.
- **S42215** (proposition, proved, NORM-BASED) capture upper bound 4.1 and the consequence for DD (4.2). Uses S42200, S0040, S41671.

### (c) Where each route broke
- Task 1: not broken; the frontier is exact for this route: [[S41581]] trades $\ell$ levels for error $e^{-\ell\ln m-\frac{\ln15}2\ell^2}$ at a factor $15^\ell$ in qubits, so error below $e^{-\omega(\log^2m)}$ costs a polynomial in the exponent.
- Task 2: products cannot be flat with $k/d\ge2$ (2.6), so the value question is moot; the per$(G)$ analysis (2.4-2.5) is correct but only matters for $k/d<2$.
- Task 3: no explicit family; broke at the need for forms in $I^{(\mu)}\setminus I^\mu$ with a huge irreducible factor (3.3, 2.6) that also survive transport (3.5). Symmetrisation is free but only restricts the search.
- Task 4: no refutation; DD fails only via a rank/capture failure at exponent $\epsilon$ (4.2) or via near-dependencies among the blocks $V_s$ of size $\lambda_{k,d}\le2^{-\Omega(nd)}$ (4.4).

### (d) Attempts lines (for S42202)
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **partial**: error budget of [[S41581]] at growing depth $\ell\approx b\ln m/\ln15$; DD can be weakened to distance $e^{-c(\ln m)^2}$ with $c<\beta(1+\beta/2)/\ln15$ and still give S41800 (proposed S42210, S42211, not yet in the ledger); stops at $e^{-\omega(\log^2 m)}$.
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **barrier**: product witnesses $\prod_i\langle h_i|x\rangle$ and products of bounded-degree forms; Paley-Zygmund on the stabilizer 2-design gives $k/d<2\bar e$, so they certify at most $2$ (proposed S42212, not yet in the ledger).
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **barrier**: witnesses built from vanishing forms (GNW sextics and other $R(O)$ forms, products, contractions); $k/d>5/4$ forces $f\notin I_S^{k-d}$ (proposed S42213, rests on $t^*\ge5$ from `03` Prop. 2.2, not yet in the ledger).
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **stalled**: symmetrisation over the Clifford stabilizer of $T^{\otimes n}$, stabilizer-map pullbacks, tensor products across qubit cuts; free, too costly ($c^k$), and ratio divided by Schmidt rank respectively; no superlinear explicit family.
- 2026-12-02 `attacks/auto-S42202-dd-witnesses/01-witnesses.md` **stalled**: refuting DD via orthogonal stabilizer-span decompositions (capture bound, proposed S42215) or border-rank effects; decompositions refute DD only when the goal fails at the same exponent; remaining loophole is ill-conditioning $\lambda_{k,d}\le2^{-\Omega(nd)}$ of the fat-point frame.

