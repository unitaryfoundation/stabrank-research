# Round 30 route 11: referee of route 05 (approximate degree through the linear relation)

Status: COMPLETE (2026-10-10). Referee of S1700 to S1710 in `cards-05/`. No card Wrong. Id block S1820 to S1839 unused.

## 1. Verdict table

| card | kind | verdict | new status | fixes applied |
|---|---|---|---|---|
| S1700 | proposition | Correct after fixes | refereed | `uses` + S1421; Description: negative-bound regime ($\deg0=-\infty$) |
| S1701 | lemma | Correct after fixes | refereed | `uses` + S0373 (slice relation); `related` + S0040 |
| S1702 | proposition | Correct after fixes | refereed | Description: threshold "$n\ge27$ or so" wrong, is $n\ge16$ (and $\ge1$ from $n=32$) |
| S1703 | question | well posed | stated | none |
| S1704 | theorem (reduction) | Correct after fixes | refereed | `uses`: S0303 (unused) replaced by S0302 |
| S1705 | lemma | Correct | refereed | none |
| S1706 | theorem (reduction) | Correct after fixes | proved (Smolensky quoted) | `uses`: S0303 replaced by S0302; constant $c$ named |
| S1707 | proposition | Correct after fixes | refereed | `uses`: S0314 replaced by S0373 (general slice fact) |
| S1708 | question | well posed | stated | none |
| S1709 | computation | Correct after fixes | refereed | Statement (unbuilt): "28" compositions is "32"; ring $x_1..x_6$ to $x_0..x_5$ |
| S1710 | proposition | Correct | refereed | none |

All eleven cards carry `referees: [attacks/round30-structure/11-referee-05.md]`.

## 2. S1700 measure-weighted mass law

Re-derived line by line (route file Proposition 1.1).
- Unbiasedness: $f$ is real, so $f=\sum_i|c_i|\mathrm{Re}(u_is_i)$; with $p_i=|c_i|/(w_i\Lambda)$ and $\mathbb E\sigma=\mathbf 1_{A_i}\mathrm{Re}(u_i\tau_i)$, $\mathbb EY(x)=\sum_ip_i\Lambda w_i\mathbf 1_{A_i}\mathrm{Re}(u_i\tau_i)=f(x)$. Correct.
- Second moment: $\mathbb E_x\mathbb EY^2=\sum_ip_i\Lambda^2w_i^22^{-\kappa_i}=\Lambda\sum_i|c_i|w_i2^{-\kappa_i}$, and $w_i2^{-\kappa_i}\le\sqrt2\,2^{-\kappa_i/2}$, $\Lambda\le L_\mu$ (as $1/w_i\le2^{-\kappa_i/2}$), so $\le\sqrt2L_\mu^2$. Chebyshev pointwise ($\Pr[|g-f|\ge\frac14]\le16\mathrm{Var}Y(x)/k$), averaged over $x$, with $k\ge16\sqrt2L_\mu^2/\epsilon$: expected bad fraction $\le\epsilon$; fix samples. Correct.
- Windows: good $x$ with $f=0$ has $|S|<\frac k{4\Lambda}$, with $f=1$ has $S\in(\frac{3k}{4\Lambda},\frac{5k}{4\Lambda})$; both in an open interval of length $\frac{3k}{2\Lambda}\le2^j$, whose integers are pairwise incongruent mod $2^j$. Correct.
- **Large codimension vanishes mod $2^j$.** Every weight is a power of two, $w=2^h$ with $h=\lceil\kappa/2\rceil$; a sample with $h\ge j$ contributes a multiple of $2^j$ to $S$ for every $x$ (whatever its $\sigma_t(x)\in\{0,\pm1\}$). The samples with $h<j$ have $\kappa\le2h\le2j-2$. So $S\bmod2^j=\sum_{h<j}2^h(P_h-N_h)\bmod2^j$ depends on $P_h,N_h\bmod2^{j-h}$ only. Correct; this is what replaces Razborov's product.
- Lucas: bit $a$ of $P_h=\sum_{t\in T_h}\beta^+_t$ is $e_{2^a}(\beta^+)\bmod2$; the needed bits have $\beta$-degrees summing to $2\sum_{h<j}(2^{j-h}-1)=2(2^{j+1}-2-j)<2^{j+2}$, and any Boolean function of them is a multilinear polynomial of $\beta$-degree at most that sum. Correct.
- $x$-degree of a bit: $\beta^\pm_t=\mathbf 1_{A}\cdot G_t(\ell,q)$ with $\tau=i^\ell(-1)^q$ in the normal form of S1421 (on $A$, $\deg\ell\le1$, $\deg q\le2$, extended to the cube), $G_t$ Boolean in two bits, so degree $\le\kappa+3\le2j+1$. Correct. Hence $\deg_\epsilon f<2^{j+2}(2j+1)$.
- Constants: $2^j\le\max(1,3k/\Lambda)$; $3k/\Lambda\le3\sqrt2(16\sqrt2L_\mu^2/\epsilon+1)/L_\mu=96L_\mu/\epsilon+3\sqrt2/L_\mu$, and with $L_\mu\ge\sqrt\epsilon$, $3\sqrt2/L_\mu\le3\sqrt2/\sqrt\epsilon<5/\sqrt\epsilon\le5L_\mu/\epsilon$; so $2^j\le101L_\mu/\epsilon$ ($>1$). Then $2^{j+2}\le404L_\mu/\epsilon$ and $2j+1\le2\log_2(101L_\mu/\epsilon)+1$. Correct.
- Small mass: $\|f\|_2\le\sum|c_i|\|s_i\|_2$ gives $\delta\le L_\mu^2$, so $L_\mu^2\le\epsilon$ makes $p=0$ an $\epsilon$-approximant. Note: for $L_\mu<\epsilon/(101\sqrt2)$ the bound of the Statement is negative; the Statement is still true with the convention $\deg0=-\infty$ for the zero polynomial (which is the approximant in that regime). Recorded in the Description; no Statement change needed.
- $L_\mu(f)=\sqrt{\delta\,\xi(\hat f)}$: rescaling a decomposition to normalised states multiplies the $\ell_1$ mass by $2^{n/2}/\|f\|_2=\delta^{-1/2}$. Correct. The two limits (random sum of points: $L_\mu=\delta2^{m/2}$, $\deg\ge m/2-C\sqrt m$; the weighted $\ell_2$ mass equals $\delta$ there) are correct.

Verdict: **Correct after fixes** (frontmatter: `uses` gains S1421, whose normal form the degree count uses; Description note on the negative-bound regime).

## 3. S1701 fidelity of the mod-3 phase product

Re-derived (route file Lemma 1.2). Let $\hat\psi=\psi/\sqrt2$, $\Phi=\hat\psi^{\otimes(n-1)}$, induction hypothesis $|\langle\Phi,u\rangle|\le F^{(n-1)/2}\|u\|$ for $(n-1)$-qubit stabilizer $u$.
- Base $n=1$: equatorial overlaps $|1+\overline{i^m}\zeta|^2/4=(2+2\cos(120^\circ-90^\circ m))/4\in\{\frac14,\frac{2+\sqrt3}4,\frac34,\frac{2-\sqrt3}4\}$, and $\frac12$ at $|0\rangle,|1\rangle$; max $F$ at $|0\rangle+i|1\rangle$ (computed in (3) of `r30_11_check.py`).
- Slices: S0373 (1), (2) (Lean-checked): $s_0,s_1$ are zero or stabilizer, and if both nonzero $s_1=\mu X^\alpha Z^zs_0$, $\mu\in\mu_4$. If $X^\alpha Z^z$ is not Hermitian ($\alpha\cdot z$ odd) then $P=iX^\alpha Z^z$ is, and $c=-i\mu\in\mu_4$. Confirmed: $c\in\mu_4$ after making $P$ Hermitian.
- $\langle\hat\psi\otimes\Phi,s\rangle=\frac1{\sqrt2}\langle\Phi,s_0\rangle+\frac{\bar\zeta c}{\sqrt2}\langle\Phi,Ps_0\rangle=\langle\Phi,s_0[\theta]\rangle$, $\theta=2^{-1/2}(1,c\bar\zeta)$. Correct (inner product antilinear in the first slot).
- One slice zero: factor $2^{-1/2}\le\sqrt F$. $Ps_0=\lambda s_0$ ($\lambda=\pm1$): $s=(|0\rangle+c\lambda|1\rangle)\otimes s_0$ is a product, bound $\sqrt F\cdot F^{(n-1)/2}$. Correct.
- **The six vectors.** Otherwise $P$ lies outside $\pm$ the stabilizer group of $s_0$, so it anticommutes with some stabilizer $g$, whence $\langle s_0,Ps_0\rangle=-\langle s_0,Ps_0\rangle=0$: $\alpha\mapsto s_0[\alpha]$ is an isometry $\mathbb C^2\to\mathrm{span}$ (times $\|s_0\|$). $s_0,Ps_0$: stabilizer (Pauli image). $(I\pm iP)/\sqrt2=e^{\pm i\pi P/4}$ is a Clifford unitary, so $(I\pm iP)s_0/\sqrt2$ is stabilizer of norm $\|s_0\|$. $(I\pm P)s_0/\sqrt2=\sqrt2\,\Pi_\pm s_0$ with $\Pi_\pm$ the projector of a Pauli measurement anticommuting with a stabilizer: outcome stabilizer, $\|\Pi_\pm s_0\|^2=\frac12\|s_0\|^2$, so norm $\|s_0\|$. All six confirmed.
- Decomposition: $c\bar\zeta$ has argument $-120^\circ+90^\circ m$, always $30^\circ$ from an axis. For $c=1$ (conjugate form) $(1,\zeta)=\alpha(1,i)+\beta(1,-1)$, $\alpha=(1+\zeta)/(1+i)=e^{i\pi/12}/\sqrt2$, $|\beta|=|1-\alpha|=\sqrt{1-\sqrt3/2}=\frac{\sqrt3-1}2$. Checked numerically for all four $c$: weight $W=1.073132$ (output (3)). Hence $|\langle\cdot\rangle|\le W F^{(n-1)/2}\|s_0\|=\frac W{\sqrt2}F^{(n-1)/2}\|s\|$ with $\|s\|=\sqrt2\|s_0\|$, and $W/\sqrt2=0.759\le\sqrt F=0.966$ (equivalently $W\le\sqrt{2F}=1.366$). Correct, with ample slack.
- Equality at $(|0\rangle+i|1\rangle)^{\otimes n}$: product of base-case equalities. Exhaustive check re-run: ratio $1.000000$ for $n=1..4$ (Section 10).
- Description remark "works for any one-qubit $\phi$ with $\xi(\phi)\le2F(\phi)$": re-derived (the same three cases with $\theta$ Clifford-conjugate to $\bar\phi$). Correct.

Verdict: **Correct after fixes** (frontmatter: `uses` gains S0373 for the slice structure; `related` gains S0040).

## 4. S1702 weighted mass of t_{3,j}

Re-derived (Proposition 1.3).
- Witness: $\psi^{\otimes n}(x)=\zeta^{|x|}$, so $\langle\psi^{\otimes n},t_{3,j}\rangle=\sum_{x\in S_j}\bar\zeta^{|x|}=\bar\zeta^j|S_j|$. Correct.
- Each term: by S1701, $|\langle\psi^{\otimes n},s_i\rangle|\le F^{n/2}\|\psi^{\otimes n}\|\|s_i\|=F^{n/2}2^{n/2}2^{(n-\kappa_i)/2}$. Triangle inequality: $|S_j|\le2^nF^{n/2}\sum_i|c_i|2^{-\kappa_i/2}$, i.e. $L_\mu\ge\delta_jF^{-n/2}$. Correct.
- Constant: $F^{-1}=4/(2+\sqrt3)=8-4\sqrt3$ and $(\sqrt6-\sqrt2)^2=8-2\sqrt{12}=8-4\sqrt3$; numerically $1.035276^2=1.071797=1/F$ (output (4)). Correct.
- $|S_j|=\frac13\sum_{k<3}\zeta^{-kj}(1+\zeta^k)^n=\frac13(2^n+2\mathrm{Re}(\zeta^{-j}(1+\zeta)^n))$, $|1+\zeta|=1$, so $\delta_j\ge(1-2^{1-n})/3$. Correct. $L\ge L_\mu$ trivially; extent form $\xi=L_\mu^2/\delta\ge\delta(8-4\sqrt3)^n$. Correct.
- The relation to S1701 is exact: the witness is the product state itself, so the exponent is the (multiplicative) fidelity; nothing else enters.
- **Error in the Description**: "The bound beats the trivial $L_\mu\ge\sqrt\delta$ only for $n\ge27$ or so." Computed (output (4), exact $\delta_j$): $\delta_j(\sqrt6-\sqrt2)^n\ge\sqrt{\delta_j}$ from $n=16$ on, and $\ge1$ (so beats $L\ge1$) from $n=32$ on. Fixed in the Description.
- The "same witness" remark for other targets: $L_\mu\ge|\sum_x\bar\zeta^{|x|}f(x)|\,2^{-n}F^{-n/2}$. Correct.

Verdict: **Correct after fixes** (Description number).

## 5. S1703, S1704 coefficient control

S1703 (question). Well posed: the infimum over decompositions of any length; $f=0$ gives $0\le0$. Description checks: flats have $L_\mu\le1$; the S0180 shapes have unit or half coefficients ($L\le2$); random functions: $L_\mu=\delta2^{m/2}$ and $\chi\ge2^m/O(m^2)$ (an $r$-dimensional space holds at most $2^r$ vectors of $\{0,1\}^N$, and there are $2^{O(m^2)}$ stabilizer states). Correct. Status stays `stated`.

S1704 (reduction). From the hypothesis and S1702 at $j=0$: $\frac{1-2^{1-n}}3(\sqrt6-\sqrt2)^n\le\delta_0(\sqrt6-\sqrt2)^n\le L_\mu\le C\chi(t_{3,0})^\gamma$, the displayed bound. S1420 (refereed; first inequality of its Statement at $q=3$, or the chain) gives $\chi(t^{(n)}_{3,0})\le\chi(T^{\otimes8(n+2)})$; with $n=\lfloor m/8\rfloor-2$ and monotonicity of $\chi(T^{\otimes m})$ in $m$ (projection on $\langle0|$, S0302 Note 0, as S1420 itself uses), $\chi(T^{\otimes m})\ge(c'1.0352^{m/8})^{1/\gamma}=2^{cm}$ for large $m$. An exponential bound is superquadratic: S0023. Correct. The hypothesis is S1703's positive answer up to replacing $C$ by $2C$ (infimum versus attained). No Smolensky.
- Frontmatter: `uses` lists S0303 (polynomial transfer from a fixed Dicke layer, `proved`), which the proof does not use; the monotonicity in $m$ is S0302's. Replaced by S0302 (refereed). `assumes: [S1703]`, `concludes: [S0023]`, hypothesis kept out of `uses`: correct.

Verdict: S1703 well posed; S1704 **Correct after fixes** (frontmatter only).

## 6. S1705, S1706 integral decompositions

S1705 re-derived. $R/\varpi R=\mathbb F_2$ and $\mu_4\equiv1\bmod\varpi$ ($i-1=i\varpi$, $\varpi=1+i$), so for $f=\sum_ir_is_i$ with unit-entry $s_i$ on $A_i$, reduction mod $\varpi$ gives $f=\sum_{r_i\notin\varpi R}\mathbf 1_{A_i}$ over $\mathbb F_2$ ($f$ is $0/1$, equal to its reduction); so $\rho_2(f)\le\chi_R(f)$ (this re-proves S0821(ii)). For $f=\sum_{i\le K'}\mathbf 1_{A_i}$ over $\mathbb F_2$ and $s=\lceil\log_2(K'/\epsilon)\rceil$, the kept part $p=\sum_{\mathrm{codim}A_i\le s}\mathbf 1_{A_i}$ has exact degree $\le s$ (a codimension-$\kappa$ flat indicator is a product of $\kappa$ affine forms) and $f+p$ is supported on the union of the dropped flats, of measure $\le K'2^{-s-1}\le\epsilon/2$. Correct (for $f=0$ both sides are $-\infty$ with the usual conventions; trivial). Verdict **Correct**.

S1706 re-derived. Smolensky (quoted, the fixed pair of S1423): $c_0\sqrt n\le\deg_{\epsilon_0}(t^{(n)}_{3,0})$. S1705 and the hypothesis: $\deg_{\epsilon_0}\le\log_2(\chi_R/\epsilon_0)+1\le C\log_2(n\chi)+\log_2(1/\epsilon_0)+1$, so $\log_2\chi(t^{(n)}_{3,0})\ge(c_0\sqrt n-\log_2(1/\epsilon_0)-1)/C-\log_2n$. Then S1420 and monotonicity in $m$ as in S1704: $\chi(T^{\otimes m})\ge2^{c\sqrt m}$ for large $m$ (any $c<c_0/(\sqrt8C)$). Correct. The hypothesis is implied by S0832 (all integral $t$, in particular $0/1$ ones), so `assumes: [S0832]` is right. The use of Smolensky is correct in form: the bound for the indicator $\mathbf 1_{\{|x|\equiv0(3)\}}$ under the uniform measure over $\mathbb F_2$, exactly as S1426 quotes it; I did not re-derive Smolensky, so the card keeps `proved` with its `literature:` entry. Frontmatter: `uses` S0303 replaced by S0302 (as in S1704). Verdict **Correct after fixes** (frontmatter), status `proved` (literature).

## 7. S1707, S1708 composition sandwich

S1707(a) lower inequality, re-derived. $g$ nonconstant, so $g^{-1}(0),g^{-1}(1)\ne\emptyset$. Draw $a_j\in g^{-1}(0)$, $b_j\in g^{-1}(1)$ uniformly and independently, $x^j(z_j)=a_j+z_j(a_j+b_j)$ (equal to $a_j$ at $z_j=0$, $b_j$ at $z_j=1$). For $z\sim\mu_p$, $p=|g^{-1}(1)|2^{-m}$, block $x^j$ is uniform on $g^{-1}(0)$ with probability $1-p$ and on $g^{-1}(1)$ with probability $p$, i.e. uniform on $\mathbb F_2^m$, independently over $j$; so $x(z)$ is uniform on $\mathbb F_2^{km}$. Since $g(x^j(z))=z_j$, $F(z)=(F\circ g)(x(z))$, hence $\mathbb E_{a,b}\Pr_{z\sim\mu_p}[P(x(z))\ne F(z)]=\Pr_x[P(x)\ne(F\circ g)(x)]\le\epsilon$; fix good $(a,b)$. $Q=P\circ x$ is an $\mathbb F_2$-polynomial in $z$ of degree $\le\deg P$ (affine substitution, then multilinear reduction). Correct. The error of the composed function is measured under the uniform measure on $\mathbb F_2^{km}$, the outer function's under $\mu_p$ with $p$ the density of $g$: this is the precise meaning, and it is what the Statement says.

Upper inequality, re-derived. $Q$ of degree $D_1$ with $\Pr_{\mu_p}[Q\ne F]\le\epsilon_1$, $R$ of degree $D_2$ with $\Pr_x[R\ne g]\le\epsilon_2$; $H=Q(R(x^1),\dots,R(x^k))$ has degree $\le D_1D_2$. Off the event "some $R(x^j)\ne g(x^j)$" (probability $\le k\epsilon_2$, union bound), $H=Q(g(x^1),\dots,g(x^k))$, and $(g(x^j))_j\sim\mu_p$, so $\Pr[H\ne F\circ g]\le k\epsilon_2+\epsilon_1\le\epsilon$. Correct; with $R=g$ exactly ($\deg g\le m$) the last form. (For $\epsilon_2=0$ the middle term is the exact degree, outside the declared range $(0,\frac12)$; the Statement states that case separately, fine.)

(b): restrict each block to the affine line $\{a_j,b_j\}$; after an affine change of coordinates (CNOT and $X$ gates, permutation Cliffords) this is a coordinate slice, and slices of stabilizer states are zero or stabilizer (S0373 (1)), so $\chi(F)\le\chi(F\circ g)$. Then $\deg^{(p)}_\epsilon(F)\ge\deg_\epsilon(F\circ g)/m>(C/m)\chi(F\circ g)^\beta\ge(C/m)\chi(F)^\beta$. Correct. Frontmatter: `uses` S0314 (Dicke slice monotonicity, a special case) replaced by S0373, whose item (1) is the general restriction fact; S0314 moved to `related`. Verdict **Correct after fixes** (frontmatter).

S1708 (question). Well posed: $p$ dyadic, $\epsilon_0$ the constant of S1425 (itself the S1423 pair), all $k$ and $F$; at $p=\frac12$ it is S1425 verbatim. The Description's claims follow from S1707 (counterexample transfer, constant divided by $m$) and from S1426 for $p=\frac12$. Status stays `stated`.

## 8. S1709 computed 6-qubit degrees

- Re-run of `scripts/r30_05_small.py` (which drives `scripts/r30_05_rm6.py`) through a wrapper writing to my own log: output identical to route 05's log, line for line (Section 10).
- Covering radius. Independently of route 05's and route 44's code (`scripts/r30_11_check.py` (1): own syndromes against the 22 monomials of degree $\le2$, own XOR-convolution): every one of the $2^{22}$ cosets of $RM(3,6)$ has a vector of weight $\le8$, and $13888$ cosets have minimum weight exactly $8$; so the covering radius is $8$. Literature: McLoughlin (1979) proved $\rho(RM(m-3,m))=m+2$ for even $m$ ($m+1$ for odd $m$); at $m=6$ this is $8$. What I am sure of: the value $8$ itself, computed exactly twice by independent code; that it is McLoughlin's formula I am confident but quote from memory (the same formula gives the classical $\rho(RM(1,4))=6$, bent functions, and $\rho(RM(2,5))=6$). $RM(4,6)=RM(m-2,m)$ is the extended Hamming code, covering radius $2$ (standard). Hence $\deg_{1/8}\le3$ (threshold $64/8=8$) and $\deg_{1/16}\le4$ (threshold $4\ge2$) for every $f$. Correct.
- The examples, independently: $f_1=\mathbf 1_{\{x_0=0,\,x_1x_2+x_3x_4=0\}}$ has $|f_1|=20$ and distance $12>8$ from $RM(2,6)$ (brute force over all $2^{22}$ codewords), so $\deg_{1/8}(f_1)=3$; $f_2=\mathbf 1_{\{x_0=x_1=0,\,x_2x_3+x_4x_5=1\}}$ has $|f_2|=6$ and distance $6>4$ from $RM(3,6)$ (coset minimum weight), so $\deg_{1/16}(f_2)=4$. Rank: $f_1=\frac12\mathbf 1_A+\frac12\mathbf 1_A(-1)^{q}$, $f_2=\frac12\mathbf 1_{A'}-\frac12\mathbf 1_{A'}(-1)^{q'}$, so $\chi\le2$; their supports ($20$, $6$ points) are not flats, so $\chi=2$. No dependence on the rank-2 test of route 44 for the Statement.
- **Error in the Statement: the count.** The family described ($g\in\{\mathrm{AND}_2,\mathrm{OR}_2,W_3,\mathrm{maj}_3\}$, the six outer functions with $\mathrm{maj}_3$ only at $k=3$, $k\in\{2,3\}$, $km\le6$) has $11+11+5+5=32$ members, and the script and log list $32$ rows, not $28$. The maxima $(2,3,4)$ hold over all $32$ (log). The card is unbuilt (proposed in `cards-05/`), so I amended the Statement: "$28$" replaced by "$32$" (Section 11). Same miscount in the route file Section 3.3 and Hand-back item 6 (route file not edited).
- Description: "$W_3\otimes W_3$ ... has $\chi\ge3$ and degrees $(0,2,4)$" is the row `and_2 o w3`. Correct. The "$\chi\ge3$" labels rest on route 44's S0180-shape test; not part of the Statement.

Verdict: **Correct after fixes** (Statement count, applied before the first build).

## 9. S1710 Gram-conditioned decompositions

(i) $\|f\|_2^2=\|\sum c_i\hat s_i\|^2=c^*Gc\ge\lambda\|c\|_2^2$ ($G$ Hermitian positive definite since the $\hat s_i$ are independent), and $\sum|c_i|\le\sqrt r\|c\|_2\le\sqrt{r/\lambda}\|f\|_2$. In unnormalised form the term $c_i\hat s_i$ has coefficient $c_i/\|s_i\|$ on $s_i$, so $L_\mu=\sum_i|c_i|2^{-(n-\kappa_i)/2}2^{-\kappa_i/2}=2^{-n/2}\sum|c_i|\le\sqrt{r\delta/\lambda}$. Correct. "The bound of S1700 holds with $L_\mu$ replaced by $\sqrt{r/\lambda}$": since $\lambda\le1$ (unit diagonal) $\sqrt{r/\lambda}\ge1$, and the S1700 bound $B(L)$ is increasing for $L\ge\epsilon/100$ (its derivative vanishes at $101L/\epsilon=2^{-(1+2/\ln2)/2}\approx0.26$), so either $L_\mu\ge\sqrt\epsilon$ and $\deg\le B(L_\mu)\le B(\sqrt{r/\lambda})$, or $L_\mu<\sqrt\epsilon$ and the degree is $0<B(\sqrt{r/\lambda})$. Correct.
(ii) With S1702: $\delta(\sqrt6-\sqrt2)^n\le L_\mu\le\sqrt{r\delta/\lambda}$ gives $r\ge\lambda\delta(8-4\sqrt3)^n$, $8-4\sqrt3=1.0718$. Correct; the constant is $1/F$ of S1701 exactly (output (4)).
Readings: $\lambda\ge cr^{-\beta'}$ gives $\sqrt{r/\lambda}\le c^{-1/2}r^{(1+\beta')/2}$, so $\beta=\frac{1+\beta'}2+o(1)$ for such decompositions (as a law in $\chi$ only for rank-attaining ones); never below $\frac12$ since $\lambda\le1$. Correct.

Verdict: **Correct**.

## 10. Commands and outputs

All from the repo root, laptop only, no box use.
1. `uv run --with numpy python scripts/r30_05_fid.py 4` (re-run, foreground): `n=1: 6 states, max fidelity 0.933013, F^n 0.933013, ratio 1.000000`; `n=2: 60 ... 0.870513 ... ratio 1.000000`; `n=3: 1080 ... 0.812199 ... ratio 1.000000`; `n=4: 36720 states, max fidelity 0.757792, F^n 0.757792, ratio 1.000000, attained on support size 16`; mass lines identical to route 05's log (e.g. `n=40 j=0: L_mu(t_3j) >= 1.3339`).
2. `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_11_rerun.py > attacks/round30-structure/logs/r30_11_rerun.log 2>&1 &` (`r30_11_rerun.py` runs `r30_05_small.py` unchanged via `runpy`): first line `RM(3,6) coset weights: max 8 count>8 0`, then 32 composition rows, the normal forms, `max deg_eps over the normal forms, by chi: {1: [1, 2, 3], 2: [2, 3, 4]}`, references; `[run_capped] done, peak RSS 0.29 GiB, exit 0`. Identical to `logs/r30_05_small.log`.
3. `uv run --with numpy python scripts/r30_11_check.py` (independent code, no route 05/44 imports):
   - `(1) |S_<=4| = 356876, |S_<=7| = 4180416, |S_<=8| = 4194304 of 4194304; covering radius of RM(3,6) = 8; cosets of min weight 8: 13888`
   - `(2) |f1| = 20, dist(f1, RM(2,6)) = 12 (> 8 means deg_1/8 = 3); |f2| = 6, dist(f2, RM(3,6)) = 6 (> 4 means deg_1/16 = 4)`
   - `(3) c=...: best two-axis l1 weight 1.073132; 1/sqrt2+(sqrt3-1)/2 = 1.073132; sqrt(2F) = 1.366025` (all four $c$); `one-qubit equatorial fidelities [0.25 0.933013 0.75 0.066987]`
   - `(4) sqrt6-sqrt2 = 1.035276, squared 1.071797, 8-4sqrt3 = 1.071797, 1/F = 1.071797`; `j=0: delta_j r^n >= sqrt(delta_j) from n = 16; >= 1 from n = 32` (same for $j=1$; for $j=2$ the "$n=1$" is the empty set $S_2$ at $n=1$).

## 11. Card edits (old and new text)

- S1709 Statement (unbuilt, so not sealed): old "Over the $28$ block compositions", new "Over the $32$ block compositions"; old "$p\in\mathbb F_2[x_1,\dots,x_6]$", new "$p\in\mathbb F_2[x_0,\dots,x_5]$". Description gains the explicit rank-2 decompositions; Evidence gains the independent check and the literature value.
- S1702 Description: old "The bound beats the trivial $L_\mu\ge\sqrt{\delta}$ only for $n\ge27$ or so; numbers in `scripts/r30_05_fid.py`.", new "The bound beats the trivial $L_\mu\ge\sqrt{\delta}$ from $n=16$ on and exceeds $1$ (so beats $L\ge1$) from $n=32$ on (exact $\delta_j$, `scripts/r30_11_check.py`; numbers also in `scripts/r30_05_fid.py`)."
- S1700 Description: "the degree is $0$" replaced by the zero-polynomial sentence with the $\deg0=-\infty$ reading, plus a pointer to S1421's normal form. `uses: [S0001, S1483]` to `[S0001, S1421, S1483]`; S1421 removed from `related`.
- S1701: `uses: [S0001]` to `[S0001, S0373]`; Description cites S0373 (2) for $s_1=cPs_0$; `related` + S0040.
- S1704, S1706: `uses` S0303 to S0302; Descriptions name the monotonicity source (S1704 also notes the $C\to2C$ step from S1703's infimum; S1706 names $c<c_0/(\sqrt8C)$).
- S1707: `uses: [S0001, S0314]` to `[S0001, S0373]`, S0314 to `related`; Description (b) reworded accordingly.
- Every card: `referees`, History line; statuses as in the table. No other Statement touched.

Not edited (route 05's file): Section 3.3 table and Hand-back item 6 also say "28 compositions" (should be 32); Section 3.3's list of $\chi\le2$ compositions omits $\mathrm{OR}_3\circ\mathrm{OR}_2$ (log: `or_3 o or2 ... chi=2`); route file Section 1.2's "1.0732" is $1.07313$ (harmless).

## Hand-back

Referee of round 30 route 05 (S1700 to S1710). No card Wrong; ids S1820 to S1839 unused.
1. **S1700 refereed** (Correct after fixes). Sampling with power-of-two weights re-derived: terms of codimension $\ge2j$ contribute multiples of $2^j$ to $S$ and drop out mod $2^j$; Lucas degree $<2^{j+2}$, bit degree $\le\kappa+3\le2j+1$; constants $101$, $404$ correct. Fixes: `uses` + S1421; note that the bound is negative for tiny $L_\mu$ (read with $\deg0=-\infty$).
2. **S1701 refereed** (Correct after fixes). Slice relation $s_1=cPs_0$, $c\in\mu_4$ with $P$ Hermitian (S0373 (2), Lean); $s_0\perp Ps_0$; the six vectors $s_0,Ps_0,(I\pm P)s_0/\sqrt2,(I\pm iP)s_0/\sqrt2$ are stabilizer of norm $\|s_0\|$; two-axis weight $1.0731\le\sqrt{2F}=1.366$ for all four $c$. `r30_05_fid.py 4` re-run: ratio $1.000000$ at $n\le4$. `uses` + S0373.
3. **S1702 refereed** (Correct after fixes). Witness and constant $(\sqrt6-\sqrt2)^2=8-4\sqrt3=1/F$ exact. Description threshold was wrong ("$n\ge27$"): it beats $\sqrt\delta$ from $n=16$, exceeds $1$ from $n=32$.
4. **S1704 refereed, S1706 proved** (Correct after fixes): `uses` S0303 (unused) replaced by S0302 (monotonicity in $m$). S1706 keeps `proved` (Smolensky quoted, form checked against S1426).
5. **S1705, S1710 refereed** (Correct). **S1707 refereed** (Correct after fixes): both halves of the sandwich re-derived (composite error under uniform, outer under $\mu_p$, $p$ the density of $g$); `uses` S0314 replaced by S0373.
6. **S1709 refereed** (Correct after fixes): Statement amended before first build, "28" compositions is "32" (log lists 32; maxima $(2,3,4)$ unchanged), ring indices $x_0..x_5$. Covering radius $8$ of $RM(3,6)$ recomputed by independent code (13888 cosets of weight 8), agreeing with McLoughlin's $\rho(RM(m-3,m))=m+2$ ($m$ even); examples: $\mathrm{dist}(f_1,RM(2,6))=12$, $\mathrm{dist}(f_2,RM(3,6))=6$, rank 2 by explicit decompositions.
7. **S1703, S1708**: well posed, stay `stated`.
Scripts: `scripts/r30_11_check.py`, `scripts/r30_11_rerun.py`; log `attacks/round30-structure/logs/r30_11_rerun.log`. Route 05's file still says "28" in Section 3.3 and its Hand-back (coordinator may fix).
