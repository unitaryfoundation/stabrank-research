# auto-S42231: Pauli-distribution approximate rank of T powers

Agent E, run 21, 2026-12-02. Card ids from S42231.

## Target

[[S41800]] at fixed error. Every argument that sees a state only through its Pauli
distribution $\Xi_P(f)=\langle f|P|f\rangle^2/2^n$ and is continuous in total variation (TV)
bounds the relaxed rank
$$\chi^\Xi_t(\psi)=\min\{\chi(f):f\text{ unit},\ \mathrm{TV}(\Xi_f,\Xi_\psi)\le t\},$$
and $\chi^\Xi_{\sqrt2\delta}\le\chi_\delta$. Questions: is $\chi^\Xi_t(T^{\otimes n})$ superquadratic? Is the
relaxation even faithful at $t=0$ (does $\Xi_f=\Xi_{T^{\otimes n}}$ force $f$ to be $T^{\otimes n}$ up to
local Cliffords)?

## Method

Reduction through the TV bound $\mathrm{TV}(\Xi_v,\Xi_w)\le\sqrt2\sqrt{1-|\langle v|w\rangle|^2}$, and the error
reduction [[S41581]] to allow polynomially small $t$. Rigidity at $t=0$ by sign patterns:
$\rho_s=2^{-n}\sum_Ps_P|\langle P\rangle_T|P$ is a pure state iff it is PSD (`sign_patterns.py`).

## Results

<a id="01-relaxation"></a>
### 01 The relaxation, exact rigidity and marginals (S42231)

Conventions. $P_{a,b}=i^{a\cdot b}X^aZ^b$ (Hermitian), $\Xi_P(f)=\langle f|P|f\rangle^2/2^n$; by Pauli Parseval
($\sum_P\mathrm{tr}(P\sigma)^2=2^n\mathrm{tr}\,\sigma^2$ for Hermitian $\sigma$) $\Xi(f)$ is a probability distribution on
the $4^n$ Paulis. $\mathrm{TV}(p,q)=\frac12\|p-q\|_1$. $\chi^\Xi_t(\psi)=\min\{\chi(f):f\text{ unit},\ \mathrm{TV}(\Xi_f,\Xi_\psi)\le t\}$.

**Clause 1 (TV bound and relaxation).** For unit $v,w$ with $\rho=|v\rangle\langle v|$, $\sigma=|w\rangle\langle w|$, $a_P=\mathrm{tr}(P\rho)$,
$b_P=\mathrm{tr}(P\sigma)$ (real): by Cauchy-Schwarz and Parseval,
$\|\Xi_v-\Xi_w\|_1=2^{-n}\sum_P|a_P-b_P||a_P+b_P|\le2^{-n}(2^n\|\rho-\sigma\|_F^2)^{1/2}(4\cdot2^n)^{1/2}=2\|\rho-\sigma\|_F$,
and $\|\rho-\sigma\|_F^2=2-2|\langle v|w\rangle|^2$. So $\mathrm{TV}(\Xi_v,\Xi_w)\le\sqrt2\sqrt{1-|\langle v|w\rangle|^2}$.
Now let $M=\chi_\delta(\psi)$ ([[S0040]]): some span $V$ of $M$ stabilizer states has $\|P_V\psi\|^2\ge1-\delta^2>0$
(for $\delta<1$). Then $v=P_V\psi/\|P_V\psi\|$ has $\chi(v)\le M$ and $|\langle v|\psi\rangle|^2=\|P_V\psi\|^2\ge1-\delta^2$, so
$\mathrm{TV}(\Xi_v,\Xi_\psi)\le\sqrt2\delta$ and $\chi^\Xi_{\sqrt2\delta}(\psi)\le\chi_\delta(\psi)$. For $\delta\ge1$ the bound
$\chi^\Xi_{\sqrt2\delta}(\psi)=1$ holds since TV is at most 1 and $\chi_\delta\ge1$ by definition.

**Clause 2 (marginals).** Let $f$ be a unit vector, $j$ a qubit, $\rho_j$ the reduced state of $f$ on $j$, and
$m_j(\sigma)=\sum_{P:P_j=\sigma}\Xi_P(f)$ for $\sigma\in\{I,X,Y,Z\}$. Write $P=\sigma\otimes Q$ and
$A_\sigma=\mathrm{tr}_j((\sigma\otimes I)|f\rangle\langle f|)$, a Hermitian operator on the other $n-1$ qubits; then
$\langle f|\sigma\otimes Q|f\rangle=\mathrm{tr}(A_\sigma Q)$, and Parseval on $n-1$ qubits gives $m_j(\sigma)=2^{-n}2^{n-1}\|A_\sigma\|_F^2=\frac12\|A_\sigma\|_F^2$.
For $\sigma=I$, $A_I$ is the reduced state on the other qubits, whose purity equals that of $\rho_j$ ($f$ pure):
$m_j(I)=\frac12\mathrm{tr}\rho_j^2$. For $T^{\otimes n}$ the marginal is $(\frac12,\frac14,\frac14,0)$, and marginals of
distributions are TV-contractive. Hence $\mathrm{TV}(\Xi_f,\Xi_{T^{\otimes n}})\le t$ implies, for every $j$,
$\mathrm{tr}\rho_j^2\ge1-2t$ and $m_j(Z)\le t$.

**Clause 3 (exact rigidity).** If $\Xi_f=\Xi_{T^{\otimes n}}$ then by clause 2 with $t=0$ every $\rho_j$ is pure. A pure state
whose reduced state on qubit $j$ is pure factors as $|a_j\rangle\otimes|g\rangle$ (Schmidt decomposition with one term),
so by induction $f=\bigotimes_j|a_j\rangle$ up to a phase. Then $\Xi_f=\bigotimes_j\Xi(a_j)$, and comparing the
weight-one Paulis (the marginal of a product distribution is its factor) gives
$\Xi(a_j)=(\frac12,\frac14,\frac14,0)$, i.e. $\langle Z\rangle=0$ and $\langle X\rangle^2=\langle Y\rangle^2=\frac12$ on $a_j$. So
$a_j=(|0\rangle+e^{i\varphi}|1\rangle)/\sqrt2$ with $\varphi\in\{\pm\frac\pi4,\pm\frac{3\pi}4\}$, which is $P_jT$ for a Pauli
$P_j\in\{I,X,Y,Z\}$ up to phase ($Z$ sends $\frac\pi4\mapsto-\frac{3\pi}4$, $X$ sends $\varphi\mapsto-\varphi$ up to phase).
Conversely each such product has $\Xi=\Xi_{T^{\otimes n}}$ (a Pauli conjugation only flips signs of $\langle P\rangle$).
Hence $\{f:\Xi_f=\Xi_{T^{\otimes n}}\}=\{(\bigotimes_jP_j)T^{\otimes n}\}$ up to phases, and $\chi^\Xi_0(T^{\otimes n})=\chi(T^{\otimes n})$
since a Pauli string $Q$ is invertible and maps stabilizer states bijectively to stabilizer states, so
$\chi(Q\psi)=\chi(\psi)$ with $\chi$ as in [[S0001]]. (Referee remark: the TV bound sharpens to
$\sqrt{1-|\langle v|w\rangle|^4}$ by keeping $\|\rho+\sigma\|_F^2=2+2|\langle v|w\rangle|^2$; not needed.) Numerical check: for $n=2$ exactly 16 of the 256
sign patterns $s_P$ make $2^{-2}\sum_Ps_P|\langle P\rangle_T|P$ positive semidefinite, all of product form
(`sign_patterns.py`; $\mathrm{tr}\rho_s=\mathrm{tr}\rho_s^2=1$ for every pattern, so PSD is equivalent to pure).

<a id="02-reduction"></a>
### 02 PDR implies S41800 (S42233)

Hypothesis (PDR, S42232): there are $C>0$, $\epsilon>0$ and $m_0$ with $\chi^\Xi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all $m\ge m_0$.

Step 1. By clause 1 of S42231 with $\delta=m^{-C}/\sqrt2$, $\chi_{m^{-C}/\sqrt2}(T^{\otimes m})\ge\chi^\Xi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$.

Step 2 (error reduction). Fix $\delta=\frac14$ and $\ell=\lceil C\rceil+1$. [[S41581]] gives, for $n=15^\ell m$,
$\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_{1/4}(T^{\otimes n})$ with $\delta_\ell=\frac74\cdot56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}=K_\ell m^{-\ell}$,
$K_\ell=\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2-\ell^2}$. Since $\ell>C$, $K_\ell m^{-\ell}\le m^{-C}/\sqrt2$ for $m\ge m_1(C)$. $\chi_\delta$ is
nonincreasing in $\delta$ (a larger error allows more spans), so
$\chi_{1/4}(T^{\otimes n})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12\chi_{m^{-C}/\sqrt2}(T^{\otimes m})\ge\frac12m^{2+\epsilon}$.

Step 3 (all $n$). For $n\ge15^\ell\max(m_0,m_1,2)$ put $m=\lfloor n/15^\ell\rfloor$ and $n'=15^\ell m\le n$; then
$m\ge\max(m_0,m_1)$, and $m\ge n/(2\cdot15^\ell)$ since $\lfloor x\rfloor\ge x/2$ for $x\ge1$. By monotonicity in
the number of qubits ([[S41577]]), $\chi_{1/4}(T^{\otimes n})\ge\chi_{1/4}(T^{\otimes n'})\ge\frac12m^{2+\epsilon}\ge\frac12\big(\frac n{2\cdot15^\ell}\big)^{2+\epsilon}$,
which is at least $n^{2+\epsilon/2}$ for large $n$. This is S41800 with $\delta=\frac14$ and exponent $\epsilon/2$. $\square$

### Remarks

- PDR is stronger than the goal: a lower bound on $\chi^\Xi$ is a lower bound on $\chi_\delta$, not conversely. What it
  isolates is the information an argument may use. Every argument that bounds $\chi_\delta(T^{\otimes n})$ through a
  TV-continuous function of $\Xi$ (the Renyi-entropy arguments of the SRE line, Bell-sampling statistics) proves a
  bound on $\chi^\Xi$, so PDR is exactly what such arguments can reach.
- Clause 3 says the relaxation loses nothing at $t=0$. Whether it loses anything at small $t$ is the
  stability question: does $\mathrm{TV}(\Xi_f,\Xi_{T^{\otimes n}})\le t$ force $|\langle f|(\bigotimes_jP_j)T^{\otimes n}\rangle|^2\ge1-g(t)$ for
  some Pauli string, with $g(t)\to0$ uniformly in $n$? If yes, $\chi^\Xi_t\ge\chi_{\sqrt{g(t)}}$, and PDR at constant
  $t$ is equivalent to S41800 at constant error. If no, there are states far from every $(\bigotimes P_j)T^{\otimes n}$ whose
  Pauli distributions are close to that of $T^{\otimes n}$. Clause 2 gives only the per-qubit version
  (purity $\ge1-2t$ for each qubit), which loses a factor $n$ when summed.
