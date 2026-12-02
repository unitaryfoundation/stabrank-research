# Referee A: S42200, S42201, S42203, S42204, S42206

Independent referee. Proof files: `04-reduction.md`, `03-directional-degree.md`.

## Inputs read

Cards S42200, S42201, S42202, S42203, S42204, S42205, S42206, S0001, S0040, S41577, S41581, S41800 (Statements); `04-reduction.md` in full; `03-directional-degree.md` Sections 1, 2, 3.4.

## S42200

Definition check. [[S0040]]: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, $\mathrm{cap}_M=\max_S\|P_S\psi\|^2$. Since $\|\psi-P_W\psi\|^2=1-\|P_W\psi\|^2$, "$\chi_\delta(\psi)\le r$" is exactly "some span $W$ of $r$ stabilizer states has $\|\psi-P_W\psi\|\le\delta$". Any other approximant $\varphi\in W$ is no closer than $P_W\psi$, so the normalisation of the approximant does not matter. $\mathrm{cap}_M$ is nondecreasing in $M$, so $\chi_\delta\ge k/d$ iff every integer $r<k/d$ fails. The proof (Step 1 of 04) treats exactly this.

Step-by-step.
- $\|\varphi\|^2=1-\|\psi-\varphi\|^2\ge1-\delta^2>0$ (uses $\delta<1$): correct.
- $\langle\psi|\hat\varphi\rangle=\langle\psi|P_W\psi\rangle/\|\varphi\|=\|\varphi\|$: correct, real and positive.
- Multinomial expansion: with the symmetric product $u_1\cdots u_k=P_{\mathrm{sym}}(u_1\otimes\cdots\otimes u_k)$, $(\sum_jc_js_j)^{\otimes k}=P_{\mathrm{sym}}(\cdot)=\sum_{|\alpha|=k}\binom k\alpha c^\alpha s^\alpha$ (each multiset $\alpha$ occurs in $\binom k\alpha$ words, all with the same symmetrisation). Correct. Overall scalar conventions are irrelevant since $J_{k,d}$ is a span.
- Pigeonhole: $\sum_j\alpha_j=k>dr$ forces some $\alpha_j\ge d+1$; the symmetric product is associative and commutative ($P_{\mathrm{sym}}(P_{\mathrm{sym}}a\otimes P_{\mathrm{sym}}b)=P_{\mathrm{sym}}(a\otimes b)$), so the term is $s_j^{d+1}\cdot y$ with $y\in\mathrm{Sym}^{k-d-1}$. Correct; spans of dimension $<r$ (dependent $s_j$) are covered.
- $\|\psi^{\otimes k}-\lambda\hat\varphi^{\otimes k}\|^2$ with $\lambda=\langle\hat\varphi|\psi\rangle^k=\langle\hat\varphi^{\otimes k}|\psi^{\otimes k}\rangle$: $=1-2|\lambda|^2+|\lambda|^2=1-|\langle\psi|\hat\varphi\rangle|^{2k}\le1-(1-\delta^2)^k$. Correct.
- Contrapositive gives the Statement. Hypothesis $d\ge1$ makes $k/d$ finite; $k>d$ is not used beyond that.

Side claims (not in the Statement): Bernoulli $1-(1-x)^k\le kx$ for $x\in[0,1]$, $k\ge1$: true. Prop. 1.2(b) apolarity and Prop. 1.1 exact form: checked, correct (the $(d+1)$-st derivative argument in each $c_j$ is fine).

VERDICT S42200: Correct.

## S42201

Checked directly (Prop. 2.3 of 03), without using GNW.
- $O=J-I$ over $\mathbb F_2$: $Ox=x+|x|\mathbf 1$; $O^2=J^2-2J+I=6J+I\equiv I$, so an involution, and $O$ is symmetric, so $O^{\mathsf T}O=I$. Odd $|x|\in\{1,3,5\}$ maps to $6-|x|\in\{5,3,1\}$, even $x$ fixed: weight mod 4 preserved, hence $x\cdot y=(|x|+|y|-|x+y|)/2$ preserved mod 2. $O\mathbf 1=\mathbf 1$. Correct.
- Action: $(XO^{\mathsf T})_{aj}=(OX_a)_j$, so each row $X_a\mapsto OX_a$; new column $j$ is the sum of the other five columns. And $(R(O)v)(Y)=v(YO^{\mathsf T})$ since $O^{\mathsf T}$ is its own inverse, so $v(XO^{\mathsf T})=v(X)\ \forall X$ gives $R(O)v=v$.
- Phase normal form. Dehaene-De Moor: $s\propto\sum_y i^{l(y)}(-1)^{q(y)}|Gy+h\rangle$. On $A$, $y$ is an $\mathbb F_2$-affine function of $x$, so $l(y)$ is an XOR of bits of $x$ (plus a constant) and $q(y)$ an $\mathbb F_2$-polynomial of degree $\le2$ in $x$. Lift of XOR to $\mathbb Z_4$: with $w=\sum x_a$, $w-2\binom w2=w(2-w)\equiv w\bmod2$ (checked: even $w$ gives $0\bmod4$, odd gives $1$). A constant bit $1$ gives $1-\mathrm{XOR}$, i.e. linear coefficients $-1\equiv3$ and quadratic $-2\equiv2$: still of the claimed shape. $(-1)^q=i^{2q}$ needs $q$ only mod 2. So every stabilizer state (every affine support, every $\mathbb Z_4$ form) has $Q(x)=c_0+\sum_ac_ax_a+2\sum_{a<b}c_{ab}x_ax_b\bmod4$ on $A$. Correct.
- Invariance: $\sum_jQ(\mathrm{col}_jX)=6c_0+\sum_ac_a|X_a|+2\sum c_{ab}|X_a\wedge X_b|$, and $2\cdot(\text{integer})\bmod4$ depends on the integer mod 2, i.e. on $X_a\cdot X_b\bmod2$. Both terms invariant under $X_a\mapsto OX_a$. Support: a sum of 5 points of $A$ is an affine combination (odd count), so in $A$; $O$ bijective. Modulus $|A|^{-3}$ constant. Correct.
- Nonvanishing: at $n=1$, $(R(O)\psi^{\otimes6})(x)=\psi^{\otimes6}(Ox)$; at $x=100000$, $Ox=011111$: coefficient $u_0u_1^5-u_0^5u_1=u_0u_1(u_1^4-u_0^4)$; zeros $u_0=0$, $u_1=0$, $u_1=i^mu_0$: the six stabilizer points. For $n>1$, $X$ with first row $100000$, other rows $0$: $XO^{\mathsf T}$ has columns $0,e_1,\dots,e_1$, so $g(\psi)=\psi(0)\psi(e_1)(\psi(e_1)^4-\psi(0)^4)\not\equiv0$. Correct.
- $g$ is a holomorphic homogeneous sextic (linear in $\psi^{\otimes6}$). Correct.

The Description's claim $t^*\ge5$ (Prop. 2.2) is outside the Statement; not refereed here.

VERDICT S42201: Correct.

## S42203

DD as carded in [[S42202]] (constants $C,\epsilon,\ell$; 04 writes $\ell'$). Proof: Steps 2-4 of 04.
- Step 2. $k=\lceil n^C\rceil\le n^C+1\le2n^C$. $\sqrt k\,\delta_1\le\sqrt2n^{C/2}\cdot\frac12n^{-\ell-C/2-1}=\frac{\sqrt2}2n^{-\ell-1}<n^{-\ell}$, and $\sqrt{1-(1-\delta_1^2)^k}\le\sqrt k\,\delta_1$ (Bernoulli, $\delta_1^2\le1$). Strict inequality, as [[S42200]] needs; $\delta_1<1$. [[S42200]] needs $k>d\ge1$: $k>d$ is clear; $d=0$ would make $J_{k,0}=\mathbb C^N\cdot\mathrm{Sym}^{k-1}=\mathrm{Sym}^k$ (stabilizer states span $\mathbb C^N$), distance $0$, contradicting DD; so $d\ge1$ under DD. Correct. $k/d\ge n^{2+\epsilon}$ since $d\le k/n^{2+\epsilon}$. Monotonicity in $\delta$: smaller $\delta$ is a stricter capture condition in [[S0040]]. Correct.
- Step 3. [[S41581]] Statement read from the card: $n=15^\ell m$, $\delta\le\frac14$, $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}$. With $n=15^{\ell_0}m$: $\delta_{\ell_0}=\frac74\,56^{\ell_0/2}15^{\ell_0(\ell_0-1)/2-\ell_0^2}m^{-\ell_0}$, matching $c_{\ell_0}m^{-\ell_0}$. Since $\ell_0\ge\ell+C/2+2>\ell+C/2+1$, $\delta_{\ell_0}\le\delta_1(m)$ for large $m$; direction of monotonicity right ($\chi_{\delta_{\ell_0}}\ge\chi_{\delta_1(m)}\ge m^{2+\epsilon}$). $\ell_0\ge1$ integer. Correct.
- Step 4. $\tau_0(T^{\otimes M_0})\le M_0$ by $TH|0\rangle=|T\rangle$ qubitwise, $\lambda=0$. [[S41577]] with $\epsilon=0$, $\delta_1=\frac14$ (and its "in particular" sentence) gives $\chi_{1/4}(T^{\otimes M})\ge\chi_{1/4}(T^{\otimes M_0})$ for $M\ge M_0$. $M_0=15^{\ell_0}\lfloor M/15^{\ell_0}\rfloor\ge M-15^{\ell_0}\ge M/2$ for $M\ge2\cdot15^{\ell_0}$, and $m=M_0/15^{\ell_0}\to\infty$. Constant: $\frac12\cdot15^{-\ell_0(2+\epsilon)}2^{-(2+\epsilon)}=2^{-3-\epsilon}15^{-\ell_0(2+\epsilon)}$; $cM^{2+\epsilon}\ge M^{2+\epsilon/2}$ for large $M$. Correct.
- Conclusion matches the Statement and [[S41800]] ($\delta=\frac14$, exponent $\epsilon/2$). The $T$ state of [[S0001]] is the same in DD, S41581, S41577.

Note (not an error): 03 Sec. 5(b)(3) gives a different monotonicity argument with a $\cos^{-15^\ell}(\pi/8)$ loss; 04 rightly uses [[S41577]] instead, which loses nothing.

VERDICT S42203: Correct.

## S42204

- Prop. 2.1 ($\partial_s^{d+1}f\equiv0$ iff $\mathrm{mult}_{[s]}f\ge k-d$): in coordinates with $s=e_1$, $\deg_{x_1}f\le d$ iff $f(1,x')=\sum_{j\le d}f_{k-j}(x')$ has order $\ge k-d$. Correct.
- Annihilator. Under the bilinear pairing $\mathrm{Sym}^kV^*\times\mathrm{Sym}^kV$, $\langle f,s^{d+1}y\rangle\propto\langle\partial_s^{d+1}f,y\rangle$, so $J^0=\{f:\partial_s^{d+1}f=0\ \forall s\}=(I_S^{(\mu)})_k$, $\mu=k-d$, and $\mathrm{codim}J=\dim(I_S^{(\mu)})_k$. Whether one uses the Hermitian complement or the bilinear annihilator (conjugation conventions) does not affect this dimension. Correct.
- Count: mult $\ge\mu$ at a point is the vanishing of the coefficients of the $\binom{\mu-1+N-1}{N-1}=\binom{\mu+N-2}{N-1}$ affine monomials of degree $\le\mu-1$: at most that many linear conditions per point. Hypothesis gives $\dim(I_S^{(\mu)})_k>0$, so $J\ne\mathrm{Sym}^k$. Correct (also for $\mu=1$).
- Zariski: $\{\psi:\psi^{\otimes k}\in J\}$ is cut out by holomorphic polynomials (linear functionals on $\psi^{\otimes k}$), so Zariski-closed; it lies in $Z(f)$ for any $0\ne f\in J^0$ since $\langle f,\psi^{\otimes k}\rangle=f(\psi)$; proper. The card's alternative (powers span $\mathrm{Sym}^k$) is also correct.
- Ratio: $\binom{k+N-1}{N-1}/\binom{\mu-1+N-1}{N-1}=\prod_{j=\mu}^k(1+\frac{N-1}j)$, $d+1$ factors, each $\ge1+\frac{N-1}k$. So $(d+1)\ln(1+\frac{N-1}k)>\ln|S|$ suffices. Correct.
- Title/Description asymptotics ($k/d\to(N-1)/\ln|S|$ as $d+1=\eta k$, $k\to\infty$; $2/\ln2=2.885$; $d=\frac n2+\frac C2\log_2n+O(1)$ at $k=n^C$): checked, correct; note they certify exact $\chi$ generically (via Prop. 1.2(a)), not $\chi_\delta$.

VERDICT S42204: Correct.

## S42204

(pending)

## S42206

- Frame bound. $\Sigma=\sum_s\Pi_{V_s}\succeq0$, range $=\sum_sV_s=J$; on its support its eigenvalues are $\ge\lambda$, so $\Sigma\succeq\lambda\Pi_J$ and $\|\Pi_Jv\|^2\le\lambda^{-1}\sum_s\|\Pi_{V_s}v\|^2$. Correct.
- With $e_1=s$: $e^\alpha=P_{\mathrm{sym}}(e_1^{\otimes\alpha_1}\otimes\cdots)$ has $\|e^\alpha\|^2=\binom k\alpha^{-1}$ and distinct $\alpha$ are orthogonal, so $|\alpha\rangle=\binom k\alpha^{1/2}e^\alpha$ is an orthonormal basis of $\mathrm{Sym}^k$. $V_s=\mathrm{span}\{e_1^{d+1}e^\beta\}=\mathrm{span}\{|\alpha\rangle:\alpha_1\ge d+1\}$. $\psi^{\otimes k}=\sum_\alpha\binom k\alpha\psi^\alpha e^\alpha$, weights $\binom k\alpha\prod|\psi_i|^{2\alpha_i}$ (multinomial law), whose $\alpha_1$-marginal is $\mathrm{Bin}(k,|\langle s|\psi\rangle|^2)$. Union bound over $(d+1)$-sets of trials: $\le\binom k{d+1}p^{d+1}$. Correct.
- Fidelity input: $|\langle s|T^{\otimes n}\rangle|^2\le F(T^{\otimes n})=\cos^{2n}\frac\pi8$. Single qubit: $|\langle+|T\rangle|^2=\frac{1+\cos(\pi/4)}2=\cos^2\frac\pi8\approx0.854$, the max over the six states ($|0\rangle,|1\rangle$ give $\frac12$). Citation: Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3, 181 (2019), arXiv:1808.00128 prove multiplicativity of stabilizer fidelity for tensor products of 1-, 2- and 3-qubit states (the step behind multiplicativity of the extent). Accurate as far as I know. Only the upper bound $F(T^{\otimes n})\le\cos^{2n}\frac\pi8$ is used, and that is the nontrivial half. $\theta=\log_2(1/0.853553)=0.2284$. Correct.
- $|S|=2^n\prod_{j=1}^n(2^j+1)$, $\log_2|S|=n+\frac{n(n+1)}2+\log_2\prod(1+2^{-j})\le\frac{n^2}2+\frac{3n}2+1.26$. Correct. $\binom k{d+1}\le k^{d+1}\le(2n^C)^{d+1}$. Correct.
- Exponent $(d+1)(cn+C\log_2n+1-\theta n)+\frac{n^2}2+\frac{3n}2+2$, with $\lambda^{-1}\le2^{cn(d+1)}$ from DD'. For large $n$, $(\theta-c)n-C\log_2n-1\ge\gamma n$, $\gamma=\frac{\theta-c}2>0$ (also if $c<0$). $d\ge k/n^{2+\epsilon}-1\ge n^{C-2-\epsilon}-1$, so $d+1\ge n^{C-2-\epsilon}$; exponent $\le-\gamma n^{C-1-\epsilon}+O(n^2)\to-\infty$ because $\epsilon<C-3$ gives $C-1-\epsilon>2$. Correct; also $d\ge1$ (needed for DD' to be posed) since $C-2-\epsilon>1$.
- $\mathrm{dist}^2=1-\|\Pi_J\psi^{\otimes k}\|^2\to1$, so DD holds with the same $C,\epsilon>0$ and every $\ell>0$. Correct.

Remark: the 03 Sec. 3.4 version (with $C\ge4+\epsilon$, $2^{-0.1nd}$, $2^{-0.2n^3}$) is not what the card cites; the 04 version is the one checked.

VERDICT S42206: Correct.

## Verdicts

- VERDICT S42200: Correct.
- VERDICT S42201: Correct.
- VERDICT S42203: Correct.
- VERDICT S42204: Correct.
- VERDICT S42206: Correct.

Attempts to break: dependent spanning states, $d=0$, unnormalised approximants, conjugation conventions in apolarity, $\mu=1$, negative $c$ in DD', direction of every monotonicity: none breaks a Statement. Minor presentation points: 04 Step 1 reads $s^\alpha$ as the symmetric product without saying so; 04 uses $\ell'$ where [[S42202]] uses $\ell$.
