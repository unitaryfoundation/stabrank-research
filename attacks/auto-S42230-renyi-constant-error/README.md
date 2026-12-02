# auto-S42230: Renyi stabilizer entropies at constant error

Agent E, run 20, 2026-12-02. Card ids from S42230.

## Target

[[S41166]] (SRE_gamma) and its missing link to S41800 at fixed error; related [[S42221]].
The Renyi-2 moment $\Psi_2$ reaches S41800 only through exponentially small error
(S42223 to TE, S42227 to WTE), because it is Lipschitz with an additive constant
(S42222). Question: does some other Renyi index $\alpha$ give a functional that is
both bounded in the rank and robust at constant error?

## Method

Rényi stabilizer entropies $M_\alpha(f)=\frac1{1-\alpha}\log_2\sum_P\Xi_P^\alpha-n$,
$\Xi_P=\langle f|P|f\rangle^2/2^n$. Test the two properties on explicit states:
an approximant of $T^{\otimes k}$ with a heavy $|0^k\rangle$ component (robustness),
and $|0^n\rangle+|+^n\rangle$ (rank boundedness). Shannon continuity for the
positive companion.

## Results

<a id="01-renyi-dichotomy"></a>
### 01 The Renyi dichotomy (S42230)

Conventions. $P_{a,b}=i^{a\cdot b}X^aZ^b$ (Hermitian), $\Xi_P(f)=\langle f|P|f\rangle^2/2^n$. By Pauli
Parseval, $\sum_P\mathrm{tr}(P\sigma)^2=2^n\mathrm{tr}\,\sigma^2$ for Hermitian $\sigma$, so $\sum_P\Xi_P=1$ for unit $f$.
$M_1(f)=H(\Xi)-n$ (Shannon, base 2) and $M_\alpha(f)=\frac1{1-\alpha}\log_2\sum_P\Xi_P^\alpha-n$ for $\alpha\ne1$.
For $\alpha>1$, $\sum_P\Xi_P^\alpha=2^{n(1-\alpha)}\Psi_\alpha(f)$ with $\Psi_\alpha$ of S41400, so $M_\alpha=-\log_2\Psi_\alpha/(\alpha-1)$.
$\Xi$ is multiplicative on tensor products, so $M_\alpha$ is additive. For $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$:
$\langle X\rangle=\langle Y\rangle=2^{-1/2}$, $\langle Z\rangle=0$, so $\Xi(T)=(\frac12,\frac14,\frac14,0)$ on $(I,X,Y,Z)$,
$M_1(T)=\frac32-1=\frac12$, and $M_\alpha(T)=-\log_2(\frac12+2^{-\alpha})/(\alpha-1)>0$ for $\alpha>1$ (S41400(1)).
$M_\alpha$ is nonincreasing in $\alpha$ (Renyi entropies of a fixed distribution are).

**Clause 1 ($\alpha>1$ is not robust).** Fix $k\ge1$, $\delta\in(0,1]$. Since $T^{\otimes k}=2^{-k/2}\sum_xe^{i\pi|x|/4}|x\rangle$,
$\langle0^k|T^{\otimes k}\rangle=2^{-k/2}$. Put $u=(|0^k\rangle-2^{-k/2}T^{\otimes k})/\sqrt{1-2^{-k}}$, a unit vector orthogonal
to $T^{\otimes k}$ with $\langle0^k|u\rangle=\sqrt{1-2^{-k}}$, and $v=\sqrt{1-\delta^2}\,T^{\otimes k}+\delta u$. Then $v$ is a unit
vector, $|\langle v|T^{\otimes k}\rangle|^2=1-\delta^2$, and $v(0^k)=\sqrt{1-\delta^2}\,2^{-k/2}+\delta\sqrt{1-2^{-k}}\ge\delta/\sqrt2$.
Keep only the $Z$-strings ($a=0$): $\langle Z^b\rangle=\sum_x|v(x)|^2(-1)^{b\cdot x}$, so by Parseval
$\sum_b\langle Z^b\rangle^2=2^k\sum_x|v(x)|^4\ge2^k|v(0)|^4\ge2^k\delta^4/4$. By the power mean ($\alpha\ge1$),
$$\Psi_\alpha(v)\ge2^{-k}\sum_b(\langle Z^b\rangle^2)^\alpha\ge\Big(2^{-k}\sum_b\langle Z^b\rangle^2\Big)^\alpha\ge(\delta^4/4)^\alpha,$$
so $M_\alpha(v)\le\frac{\alpha}{\alpha-1}\log_2(4\delta^{-4})$, independent of $k$, while $M_\alpha(T^{\otimes k})=kM_\alpha(T)$.

**Clause 2 ($\alpha\le1$ is not bounded in the rank).** Let $\varepsilon=2^{-n/2}$ and $f_n=(|0^n\rangle+|+^n\rangle)/N$,
$N^2=2+2\varepsilon$; $\chi(f_n)\le2$. For $P=P_{a,b}$: $\langle0^n|P|0^n\rangle=[a=0]$, $\langle+^n|P|+^n\rangle=[b=0]$, and
$\langle0^n|P|+^n\rangle=i^{a\cdot b}\langle a|Z^b|+^n\rangle=i^{a\cdot b}(-1)^{a\cdot b}\varepsilon$, of modulus $\varepsilon$. Hence
$\langle f_n|P|f_n\rangle=([a=0]+[b=0]+2r_{a,b}\varepsilon)/N^2$ with $r_{a,b}=\mathrm{Re}\,(-i)^{a\cdot b}\in\{0,\pm1\}$.
- $a=0\ne b$ or $b=0\ne a$ ($2(2^n-1)$ Paulis): $\langle P\rangle=c:=(1+2\varepsilon)/(2+2\varepsilon)\in[\frac12,\frac12+\frac\varepsilon2]$,
  so $\Xi_P=c^2/2^n\le2^{-n}$.
- $a\ne0\ne b$: $|\langle P\rangle|\le2\varepsilon/N^2\le\varepsilon$, so $\Xi_P\le2^{-2n}$.
The first class has mass $2(2^n-1)c^2/2^n\ge(1-2^{-n})/2$. Together with $I$, the first class has mass at most
$2^{-n}+2c^2\le\frac12+\varepsilon+\frac32\varepsilon^2$, so the second class has mass at least $\frac12-\varepsilon-\frac32\varepsilon^2$.
Bounding $\log_2(1/\Xi_P)$ below by $n$, resp. $2n$, on the two classes gives
$H(\Xi)\ge\frac n2(1-\varepsilon^2)+2n(\frac12-\varepsilon-\frac32\varepsilon^2)$, so
$M_1(f_n)\ge\frac n2-n(2\cdot2^{-n/2}+\frac72 2^{-n})\ge\frac n2-4$ (the subtracted term is at most $3.75$, at $n=2$).
By monotonicity in $\alpha$, $M_\alpha(f_n)\ge\frac n2-4$ for all $\alpha\le1$. (By contrast $\Psi_2(f_n)\ge2c^4(1-2^{-n})\ge\frac1{16}$.)

**Clause 3 ($\alpha=1$ is robust).** Let $v,w$ be unit vectors on $n$ qubits, $\rho=|v\rangle\langle v|$, $\sigma=|w\rangle\langle w|$,
$a_P=\mathrm{tr}(P\rho)$, $b_P=\mathrm{tr}(P\sigma)$. By Cauchy-Schwarz and Parseval,
$$\|\Xi(v)-\Xi(w)\|_1=2^{-n}\sum_P|a_P-b_P||a_P+b_P|\le2^{-n}\big(2^n\|\rho-\sigma\|_F^2\big)^{1/2}\big(2\cdot2^n+2\cdot2^n\big)^{1/2}=2\|\rho-\sigma\|_F,$$
and $\|\rho-\sigma\|_F^2=2-2|\langle v|w\rangle|^2$. So the total variation distance $T_{vw}=\frac12\|\Xi(v)-\Xi(w)\|_1$
satisfies $T_{vw}\le t:=\min(1,\sqrt2\sqrt{1-|\langle v|w\rangle|^2})$.
Apply the classical Fannes-Audenaert inequality on an alphabet of size $4^n$ at the true distance $T_{vw}$:
$|H(p)-H(q)|\le T_{vw}\log_2(4^n-1)+h(T_{vw})$ (Audenaert 2007, valid for all $T\in[0,1]$, with $h$ the binary entropy).
Then use $\log_2(4^n-1)\le2n$ and $h\le1$. The resulting bound $2nT+1$ is increasing in $T$, so $T_{vw}\le t$ gives
$$|M_1(v)-M_1(w)|\le2n\,t+1.$$
(Substituting $t$ directly into $T\log(d-1)+h(T)$ would not be valid, since that function is not monotone.)
With $w=T^{\otimes k}$, $n=k$, $|\langle v|T^{\otimes k}\rangle|^2\ge1-\delta^2$: $M_1(v)\ge\frac k2-2\sqrt2\,\delta k-1$.

**Clause 4 (far pairs at constant error).** Support count: for stabilizer states $\phi,\phi'$ with stabilizer
groups $G,G'$ (Lagrangian, modulo phases) and $d=n-\dim(G\cap G')$, the set $\{P:\langle\phi|P|\phi'\rangle\ne0\}$
has at most $2^{n+d}$ elements. Proof: $P\phi'$ is the stabilizer state with group $G'$ and signs twisted by
$(-1)^{\omega(P,h)}$; two stabilizer states with groups $G,G'$ are orthogonal unless their signs agree on $H=G\cap G'$
(for $h\in H$ with a fixed Hermitian representative, $\sigma_\phi(h)\langle\phi|\phi''\rangle=\langle\phi|h|\phi''\rangle=\sigma_{\phi''}(h)\langle\phi|\phi''\rangle$). So nonvanishing forces the
$n-d$ linear conditions $(-1)^{\omega(P,h)}=\sigma_\phi(h)\sigma_{\phi'}(h)$ for $h$ in a basis of $H$, and these are independent
because $\omega$ is nondegenerate: at most $4^n/2^{n-d}=2^{n+d}$ solutions. (This is clause 1 of S42229, PR 91, not on
main yet; the proof is repeated here so that this card stands alone.) For $v=\sum_{j\le M}c_j\phi_j$ and Hermitian $P$,
$\langle v|P|v\rangle=\sum_{i,j}\bar c_ic_j\langle\phi_i|P|\phi_j\rangle$ vanishes unless $P$ is in one of the sets for unordered
pairs $i\le j$, so $N(v):=|\{P:\Xi_P(v)\ne0\}|\le\sum_{i\le j}2^{n+d_{ij}}\le M2^n+\binom M22^{n+D}\le M^22^{n+D}$, with
$D=\max_{i<j}d_{ij}$ ($D=0$ if $M=1$). Shannon entropy is at most $\log_2$ of the support, so $M_1(v)\le2\log_2M+D$.
For $\delta\ge\frac1{4\sqrt2}$ the bound below has a negative right side and holds trivially, so assume $\delta<1$;
then $P_VT^{\otimes k}\ne0$.
Now let $V$ be the span of $M$ stabilizer states on $k$ qubits with $\|P_VT^{\otimes k}\|^2\ge1-\delta^2$, and
$v=P_VT^{\otimes k}/\|P_VT^{\otimes k}\|$, so $|\langle v|T^{\otimes k}\rangle|^2=\|P_VT^{\otimes k}\|^2\ge1-\delta^2$. Clause 3 gives
$$D\ \ge\ \big(\tfrac12-2\sqrt2\,\delta\big)k-2\log_2M-1.$$
$\square$

**Remarks.**
- Clause 4 holds at constant $\delta<\frac1{4\sqrt2}\approx0.177$. It improves S42229(4) (PR 91), which needs error
  $2^{-\lambda k}$ and gives $\lambda k$, $\lambda=\log_2\frac43\approx0.415$, in place of $k/2$.
- Clauses 1 and 2 say that no single Renyi index gives a fixed-error rank bound for $T^{\otimes k}$:
  - for $\alpha>1$, $\inf$ of $M_\alpha$ over the $\delta$-ball is $O_\alpha(\log\frac1\delta)$, so a bound
    $M_\alpha(f)\le g(\chi(f))$ yields information on $\chi_\delta(T^{\otimes k})$ only when $\log_2\frac1\delta=\Omega_\alpha(k)$;
  - for $\alpha\le1$, no bound $M_\alpha(f)\le g(\chi(f))$ holds at all, since $\chi(f_n)\le2$.
- So the SRE route to S41800 must pass through exponentially small error, as S42223 (TE) and S42227 (WTE,
  PR 88) do. In particular S41166 (SRE_gamma) cannot reach S41800 at fixed error through the value of
  $\Psi_2$ on the $\delta$-ball alone.
