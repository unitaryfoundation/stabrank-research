# Referee B: S42200, S42201, S42203, S42204, S42206

Independent referee. Did not read `05-referee-A.md`.

## S42200 (directional-degree certificate)

Definition check. [[S0040]]: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, $\mathrm{cap}_M=\max\|P_W\psi\|^2$ over spans $W$ of $M$ stabilizer states. So $\chi_\delta(\psi)\le r$ iff some span $W$ of $r$ stabilizer states has $\|P_W\psi\|^2\ge1-\delta^2$, i.e. $\|\psi-P_W\psi\|\le\delta$. To prove $\chi_\delta\ge k/d$ it suffices: every span of $r<k/d$ states has $\|P_W\psi\|^2<1-\delta^2$. (If $k/d$ is an integer, $r\le k/d-1$ and the conclusion $\chi_\delta\ge k/d$ is exact; otherwise $\chi_\delta\ge\lceil k/d\rceil$.) The strict/nonstrict boundary matches: S0040 uses $\ge1-\delta^2$, the proof assumes $\|\psi-\varphi\|\le\delta$, and the hypothesis is strict $>$.

My derivation. Suppose $\|P_W\psi\|^2=:p\ge1-\delta^2>0$. Put $\hat\varphi=P_W\psi/\sqrt p\in W$, unit, $\langle\hat\varphi|\psi\rangle=\sqrt p$ (real, since $\langle P_W\psi|\psi\rangle=\|P_W\psi\|^2$).
- Membership. $\hat\varphi\in W$, so $\hat\varphi=\sum_{j\le r}c_js_j$ for some coefficients (any representation; linear dependence of the $s_j$ is irrelevant, normalisation is irrelevant since $J_{k,d}$ is a linear space). $\hat\varphi^{\otimes k}=\hat\varphi^k$ (symmetric power) $=\sum_{|\alpha|=k}\binom k\alpha c^\alpha s_1^{\alpha_1}\cdots s_r^{\alpha_r}$ in $\mathrm{Sym}^k$ (symmetric product is commutative and multilinear; scalar normalisations of the symmetric product only rescale terms). Since $\sum\alpha_j=k>dr$, some $\alpha_j\ge d+1$, and the monomial equals $s_j^{d+1}\cdot y$ with $y\in\mathrm{Sym}^{k-d-1}$ (needs $k\ge d+1$: given). So $\hat\varphi^{\otimes k}\in J_{k,d}$. Global phases of the $s_j$ are scalars, harmless.
- Distance. $a=\psi^{\otimes k}$, $b=\hat\varphi^{\otimes k}$ unit, $\langle b|a\rangle=p^{k/2}=:\lambda$. $\|a-\lambda b\|^2=1+\lambda^2-2\lambda^2=1-p^k\le1-(1-\delta^2)^k$. So $\mathrm{dist}(a,J_{k,d})\le\sqrt{1-(1-\delta^2)^k}$, contradicting the hypothesis.
- Edge: if $k/d>|S|$ or $>N$: taking $W=\mathbb C^N$ ($N$ independent stabilizer states exist, e.g. computational basis) gives $p=1$, distance $0$, so the hypothesis already forces $k/d\le N$; no vacuity issue. $\delta<1$ makes $1-\delta^2>0$ so $\hat\varphi$ is defined.

Comparison with `04-reduction.md` Step 1: identical argument. The proof writes $\langle\psi|\hat\varphi\rangle=\|\varphi\|$ and uses $\|\varphi\|^2=1-\|\psi-\varphi\|^2$ (Pythagoras for orthogonal projection): correct. Bernoulli remark $1-(1-\delta^2)^k\le k\delta^2$: correct for $\delta^2\le1$.

Discrepancies: none of substance. Remark: the conclusion is slightly stronger than stated (every span of $<k/d$ states fails), consistent with the Statement.

VERDICT S42200: Correct

## S42201 (sextic vanishing on stabilizer states)

$O$. Over $\mathbb F_2$, $((J-I)x)_i=|x|-x_i$, so $Ox=x+|x|\mathbf1$: matches. $O^2=J^2-2J+I=6J-2J+I\equiv I$, $O=O^{\mathsf T}$, so $O$ is an orthogonal involution over $\mathbb F_2$ (preserves dot products mod 2). Weights: $|x|$ even $\Rightarrow Ox=x$; $|x|=w$ odd $\Rightarrow|Ox|=6-w$, and $1\leftrightarrow5$, $3\leftrightarrow3$, so $|Ox|\equiv|x|\bmod4$.

$n=1$ by hand. $\psi=(u_0,u_1)$, $\psi^{\otimes6}=\sum_xu_0^{6-|x|}u_1^{|x|}|x\rangle$. Coefficient of $|y\rangle$ in $R(O)\psi^{\otimes6}$ is that of $|O^{-1}y\rangle=|Oy\rangle$. At $y=100000$, $Oy=011111$: coefficient $u_0u_1^5$; minus $u_0^5u_1$. So $g=u_0u_1(u_1^4-u_0^4)$ for $\phi=|100000\rangle$. Its zeros in $\mathbb P^1$: $[1:0],[0:1]$, and $u_1/u_0\in\{\pm1,\pm i\}$, i.e. $|0\rangle,|1\rangle,|\pm\rangle,|\pm i\rangle$: exactly the six stabilizer states, and $g\ne0$. Also for all $y$ the coefficient difference is $0$ ($|y|$ even or $3$) or $\pm(u_0u_1^5-u_0^5u_1)$ ($|y|\in\{1,5\}$), so $R(O)s^{\otimes6}=s^{\otimes6}$ at $n=1$ is equivalent to $g(s)=0$: consistent.

General $n$, phase form. A stabilizer state is, up to global phase, $|A|^{-1/2}\sum_{y\in\mathbb F_2^m}i^{l(y)}(-1)^{q(y)}|x(y)\rangle$, $x(y)=a_0+Gy$ an affine parametrisation of $A$, $l$ linear with $\{0,1\}$ coefficients (as integer mod 4), $q$ an $\mathbb F_2$ quadratic form. Transcription into ambient coordinates: only values on $A$ matter. Route 1 (mine): pick an information set $I$ of $A$ (pivot coordinates of $V$ in echelon form); then $y_j=x_{i_j}$ on $A$ exactly, and $i^{l(y)}(-1)^{q(y)}=i^{Q(x)}$ with $Q=\sum_j(l_j+2q_{jj})x_{i_j}+2\sum_{j<k}q_{jk}x_{i_j}x_{i_k}\bmod4$, of the stated integer form. Route 2 (the proof's): if $y_j=b_j\oplus\bigoplus_{a\in S_j}x_a$, use $\mathrm{XOR}\equiv w(2-w)\equiv\sum x_a-2\sum_{a<a'}x_ax_{a'}\pmod 4$ ($w=$ number of ones; checked: $w$ even gives $0$, odd gives $1$ mod 4), $1\oplus z=1-z$, and $2(\cdot)$ only needs the quadratic mod 2. Both valid; constants go to the global phase.

Invariance. $\langle X|s^{\otimes6}\rangle=\prod_js(\mathrm{col}_jX)$; nonzero iff all columns lie in $A$; phase exponent $\sum_jQ(\mathrm{col}_j)=\sum_ac_a|X_a|+2\sum_{a<b}c_{ab}\,\#\{j:X_{aj}=X_{bj}=1\}\bmod4$, which depends on $|X_a|\bmod4$ and $X_a\cdot X_b\bmod2$ only; both are $O$-invariant (rows $X_a\mapsto OX_a$ under $X\mapsto XO^{\mathsf T}$, as $O$ is symmetric). Odd $c_a\in\mathbb Z_4$ genuinely need the mod-4 weight invariance, which holds. Support: column $j$ of $XO^{\mathsf T}$ is $\sum_{k\ne j}\mathrm{col}_kX$, a sum of five points of $A$, hence in $A$; $O$ invertible gives a bijection of supports. So $\langle XO^{\mathsf T}|s^{\otimes6}\rangle=\langle X|s^{\otimes6}\rangle$ and, as $O^{-1}=O$, $R(O)s^{\otimes6}=s^{\otimes6}$. Global phases of $s$ factor out linearly.

Nonzero for $n>1$: restrict to $\psi=u\otimes|0\rangle^{\otimes n-1}$ and $\phi=|X\rangle$ with first row $100000$, other rows $0$; zero rows are fixed by $O$, so $g$ restricts to $u_0u_1(u_1^4-u_0^4)\ne0$. $g$ is a homogeneous holomorphic sextic in $\psi$. Vanishing at every representative $s$ gives vanishing on the cone.

Discrepancies: none. The card's attribution of $t^*\ge5$ to ZKGG is in the Description only, not the Statement; not refereed here.

VERDICT S42201: Correct

## S42203 (S42202 implies S41800)

Write $\ell'$ for DD's constant (the card calls it $\ell$) and $\ell$ for the S41581 level.

Step 2 (DD at polynomial error). $k=\lceil n^C\rceil\le n^C+1\le2n^C$. $\delta_1=\frac12n^{-\ell'-C/2-1}$: $\sqrt k\,\delta_1\le\frac{\sqrt2}2n^{-\ell'-1}<n^{-\ell'}\le\mathrm{dist}$, and $\sqrt{1-(1-\delta_1^2)^k}\le\sqrt k\,\delta_1$ (Bernoulli). S42200 needs $k>d\ge1$. $d<k$ always. $d\ge1$: if $d=0$ then $J_{k,0}=\mathrm{span}\{s\cdot y\}=\mathrm{Sym}^1\cdot\mathrm{Sym}^{k-1}=\mathrm{Sym}^k$ (stabilizer states span $\mathbb C^N$), so $\mathrm{dist}=0$ and DD fails at that $n$; hence DD forces $d\ge1$ for large $n$ (in effect $C\ge2+\epsilon$). The proof's parenthesis says this; correct. Conclusion $\chi_{\delta_1(n)}(T^{\otimes n})\ge k/d\ge n^{2+\epsilon}$ since $d\le k/n^{2+\epsilon}$. Monotonicity in $\delta$ (smaller $\delta$ is a stronger capture requirement): correct.

Step 3 (S41581, recomputed from its Statement). $n_{41581}=M=15^\ell m$, $\delta=\frac14$: $\delta_\ell=\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2}(15^\ell m)^{-\ell}=\frac74\,56^{\ell/2}15^{-\ell(\ell+1)/2}m^{-\ell}$. The proof's $c_\ell=\frac74 56^{\ell/2}15^{\ell(\ell-1)/2}15^{-\ell^2}$ is the same. With integer $\ell\ge\ell'+C/2+2$: $c_\ell m^{-\ell}\le c_\ell m^{-\ell'-C/2-2}\le\frac12m^{-\ell'-C/2-1}$ iff $m\ge2c_\ell$; true for large $m$ (indeed $c_\ell<1$). Chain: $\chi_{1/4}(T^{\otimes M})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12\chi_{\delta_1(m)}(T^{\otimes m})\ge\frac12m^{2+\epsilon}$, using $\delta_\ell\le\delta_1(m)$ and monotonicity. Requirements $\delta\le\frac14$, $m,\ell\ge1$ met. Correct.

Step 4 (S41577). $|T\rangle=TH|0\rangle$ exactly (S0001), so $\tau_0(T^{\otimes M_0})\le M_0\le M$ with $\lambda=0$; S41577 with $\delta_1=\frac14$, $\epsilon=0$ gives $\chi_{1/4}(T^{\otimes M})\ge\chi_{1/4}(T^{\otimes M_0})$. (Global phases would not matter anyway: $\chi_\delta$ is phase invariant.) $M_0=15^\ell\lfloor M/15^\ell\rfloor>M-15^\ell\ge M/2$ for $M\ge2\cdot15^\ell$, and $\lfloor M/15^\ell\rfloor\to\infty$, so Step 3 applies to it for large $M$. Then $\chi_{1/4}(T^{\otimes M})\ge\frac12 15^{-\ell(2+\epsilon)}(M/2)^{2+\epsilon}=2^{-3-\epsilon}15^{-\ell(2+\epsilon)}M^{2+\epsilon}\ge M^{2+\epsilon/2}$ once $M^{\epsilon/2}\ge2^{3+\epsilon}15^{\ell(2+\epsilon)}$. This is S41800 with $\delta=\frac14\in(0,1)$ and exponent $\epsilon/2>0$.

Card wording vs proof: the card's Description has $\ell_0\ge\ell+C/2+2$; same. The reduction's `assumes`/`concludes` match.

Minor remarks (not errors). (i) DD with $C<2+\epsilon$ is vacuous-false, so the effective hypothesis has $C\ge2+\epsilon$; worth a sentence in the card. (ii) The intermediate $\chi_{\delta_\ell}\ge\chi_{\delta_1(m)}$ also needs $\delta_1(m)<1$: true.

VERDICT S42203: Correct

## S42204 (fat-point forms exist)

Duality. Under the bilinear pairing $\mathrm{Sym}^k(V^*)\times\mathrm{Sym}^k(V)$, $\langle f,v_1\cdots v_k\rangle$ is the full polarisation of $f$; so $\langle f,s^{d+1}\cdot y\rangle=c_{k,d}\langle\partial_s^{d+1}f,y\rangle$, and $f\in\mathrm{Ann}(J_{k,d})$ iff $\partial_s^{d+1}f=0$ for all $s\in S$. ($J\ne\mathrm{Sym}^k$ iff $\mathrm{Ann}(J)\ne0$; the choice of bilinear vs Hermitian pairing is immaterial for properness.)

Multiplicity. In coordinates with $s=e_1$ (a linear change of variables): $\partial_1^{d+1}f=0$ iff $f=\sum_{j\le d}x_1^jf_{k-j}(x_2,\dots,x_N)$ iff the dehomogenisation at $x_1=1$ has only terms of degree $\ge k-d$, i.e. $\mathrm{mult}_{[s]}f\ge\mu:=k-d\ge1$. Checked both directions.

Count. Multiplicity $\ge\mu$ at a point = vanishing of all partials of order $\le\mu-1$ of the dehomogenisation in $N-1$ affine variables: $\binom{\mu-1+N-1}{N-1}=\binom{\mu+N-2}{N-1}=\binom{k-d+N-2}{N-1}$ linear conditions, at most (they may be dependent). $\dim\mathrm{Sym}^k(V^*)=\binom{k+N-1}{N-1}$. So $\dim\mathrm{Ann}(J)\ge\binom{k+N-1}{N-1}-|S|\binom{k-d+N-2}{N-1}>0$ under the hypothesis. One vector per ray: the conditions depend only on the ray. Matches the Statement.

Generic $\psi$. Take $f\ne0$ in $\mathrm{Ann}(J)$; $\langle f,\psi^{\otimes k}\rangle=f(\psi)$ up to a nonzero constant; $\psi^{\otimes k}\in J\Rightarrow f(\psi)=0$. So $\{\psi:\psi^{\otimes k}\in J\}\subseteq V(f)$, a proper Zariski-closed set ($f\ne0$ over $\mathbb C$). Correct.

Product formula. $\binom{a+N-1}{N-1}=\prod_{j=1}^a\frac{j+N-1}j=\prod_{j=1}^a(1+\frac{N-1}j)$. With $a=k$ and $a=\mu-1$: ratio $=\prod_{j=\mu}^k(1+\frac{N-1}j)$. Factor count: $k-\mu+1=d+1$. Each factor $\ge1+\frac{N-1}k$ since $j\le k$. So ratio $\ge(1+\frac{N-1}k)^{d+1}$, and the hypothesis follows from $(d+1)\ln(1+\frac{N-1}k)>\ln|S|$. Correct.

Description / title asymptotics (not in the Statement, spot-checked). $d+1=\eta k$, $k\to\infty$: $(1+\frac{N-1}k)^{\eta k}\uparrow e^{\eta(N-1)}$, so any $\eta>\ln|S|/(N-1)$ works for large $k$, $k/d\to1/\eta$: the $(1-o(1))(N-1)/\ln|S|$ claim is right. $k=n^C$: $d+1>\frac{(n^2/2+3n/2+O(1))\ln2}{n\ln2-C\ln n+o(1)}=\frac n2+\frac C2\log_2n+O(1)$: right. The title's "certifies $\chi\ge k/d$ for generic states" is via the exact form (Prop. 1.1 of 03), true but uninformative (generic $\chi=N$); the Statement itself only claims the non-membership, which is what is proved.

VERDICT S42204: Correct

## S42206 (S42205 implies S42202)

Frame inequality. $\Sigma=\sum_s\Pi_{V_s}\succeq0$; range of a sum of PSD operators is the sum of ranges, $=J$. On $J$ its eigenvalues are $\ge\lambda$, on $J^\perp$ it is $0$, so $\Sigma\succeq\lambda\Pi_J$ and $\|\Pi_Jv\|^2\le\lambda^{-1}\sum_s\|\Pi_{V_s}v\|^2$. Correct.

Binomial tail. Orthonormal basis $e_1=s,\dots,e_N$; normalised monomials $|\alpha\rangle=\sqrt{k!/\alpha!}^{-1}\cdot(\text{sym. of }e^{\otimes\alpha})$ are an orthonormal basis of $\mathrm{Sym}^k$, and $V_s=e_1^{d+1}\cdot\mathrm{Sym}^{k-d-1}=\mathrm{span}\{|\alpha\rangle:\alpha_1\ge d+1\}$ (both inclusions clear). So $\Pi_{V_s}$ is diagonal in this basis; the weight of $\psi^{\otimes k}$ on $|\alpha\rangle$ is $\binom k\alpha\prod|\psi_i|^{2\alpha_i}$ (multinomial with $\sum|\psi_i|^2=1$), and summing over $\alpha_1\ge d+1$ gives $\Pr[\mathrm{Bin}(k,|\psi_1|^2)\ge d+1]\le\binom k{d+1}|\psi_1|^{2(d+1)}$ (union over $(d+1)$-sets of trials). Correct.

Inputs for $\psi=T^{\otimes n}$. $F(|T\rangle)=|\langle+|T\rangle|^2=\frac{2+\sqrt2}4=\cos^2\frac\pi8$; multiplicativity of stabilizer fidelity for products of one-qubit states (Bravyi et al., Quantum 3, 181) gives $F(T^{\otimes n})=\cos^{2n}\frac\pi8=2^{-\theta n}$, $\theta=\log_2\frac4{2+\sqrt2}=0.2284$. Ray count $\log_2|S|=n+\frac{n(n+1)}2+\sum_{j\le n}\log_2(1+2^{-j})\le\frac{n^2}2+\frac{3n}2+1.26$: the bound $+2$ holds. $\binom k{d+1}\le k^{d+1}\le(2n^C)^{d+1}$. Product: exponent $(d+1)(cn+C\log_2n+1-\theta n)+\frac{n^2}2+\frac{3n}2+2$, as displayed.

Final estimate. $(\theta-c)n-C\log_2n-1\ge\gamma n$, $\gamma=\frac{\theta-c}2>0$, for large $n$. $d+1>k/n^{2+\epsilon}\ge n^{C-2-\epsilon}$ (the proof's $/2$ is a harmless weakening). Exponent $\le-\gamma n^{C-1-\epsilon}/2+\frac{n^2}2+O(n)\to-\infty$ because $C-1-\epsilon>2\iff\epsilon<C-3$, which DD' assumes. Also $d\ge1$ for large $n$ ($k/n^{2+\epsilon}\ge n^{C-2-\epsilon}>n$), so $J_{k,d}$ is the object of S42200/S42202. Then $\mathrm{dist}^2=1-\|\Pi_J\psi^{\otimes k}\|^2\to1$, and $\mathrm{dist}\ge\frac12\ge n^{-\ell}$ for large $n$, any $\ell>0$, same $C,\epsilon$. Correct. (The proof's side remark "$C-2-\epsilon>1$" is true but unused.)

Consistency: "one per ray" in S42205 matches the ray count of $|S|$. The older DD' variant in `03-directional-degree.md` Sec. 5(b) ($2^{-0.1nd}$, $C\ge4+\epsilon$) differs from the carded one; the card cites `04-reduction.md`, whose version is the one checked. Not a discrepancy in the card.

VERDICT S42206: Correct

## Verdicts

- VERDICT S42200: Correct
- VERDICT S42201: Correct
- VERDICT S42203: Correct
- VERDICT S42204: Correct
- VERDICT S42206: Correct

Optional wording suggestions (no effect on verdicts): S42203 could note that DD is only satisfiable with $C\ge2+\epsilon$ ($d=0$ gives $J_{k,0}=\mathrm{Sym}^k$); S42204's title claim "certifies $\chi\ge k/d$ for generic states" is via the exact certificate and is uninformative for generic states ($\chi=N$).
