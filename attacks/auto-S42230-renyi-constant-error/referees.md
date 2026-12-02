# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s42230

## Referee report on S42230 (Renyi stabilizer entropies at constant error)

Referee: independent agent, 2026-12-02. Under review: the `## Statement` of
`ledger/cards/S42230-renyi-stabilizer-entropies-at-constant-error-dichotomy.md`, against
`attacks/auto-S42230-renyi-constant-error/README.md`, section 01. Cards consulted: S0001, S0040, S41400.

### Summary

Every clause of the Statement was re-derived and holds as stated, with the constants given.
No counterexample and no missing hypothesis in the Statement. The findings are presentational
points in the proof (F1, F2) and one overstatement in the card's Description, which is not
under review but should be corrected (F3): for $\alpha<1$, $M_\alpha$ is *not* robust.

### Definitions and normalisation

- $P_{a,b}=i^{a\cdot b}X^aZ^b$: $(X^aZ^b)^\dagger=(-1)^{a\cdot b}X^aZ^b$, so the factor $i^{a\cdot b}$ makes it
  Hermitian whether $a\cdot b$ is read as an integer or mod 2 (the two readings differ by a sign only).
  $\Xi_P$ depends only on $|\langle P\rangle|$, so the convention never matters for the Statement.
- $\sum_P\langle f|P|f\rangle^2=2^n\mathrm{tr}\,\rho^2=2^n$, so $\Xi$ is a probability distribution. Checked.
- For $\alpha>1$: $\sum_P\Xi_P^\alpha=2^{-n\alpha}\sum_P|\langle P\rangle|^{2\alpha}=2^{n(1-\alpha)}\Psi_\alpha(f)$ with
  $\Psi_\alpha$ exactly as in S41400 (defined there for real $q\ge1$; the $X^aZ^b$ versus $P_{a,b}$ phase
  is invisible in the absolute value). Then $M_\alpha=\frac{n(1-\alpha)+\log_2\Psi_\alpha}{1-\alpha}-n=-\frac{\log_2\Psi_\alpha}{\alpha-1}$. Checked.
- $M_\alpha(f)=H_\alpha(\Xi(f))-n$ with $H_\alpha$ the Renyi entropy; nonincreasing in $\alpha\in(0,\infty)$
  (standard, with $H_1$ the Shannon limit). Zero entries contribute nothing for $\alpha>0$.
- $\Xi$ is multiplicative on tensor products, so $M_\alpha$ is additive.
- One qubit, $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$: $\langle X\rangle=\cos\frac\pi4$, $\langle Y\rangle=\sin\frac\pi4$,
  $\langle Z\rangle=0$, so $\Xi(T)=(\frac12,\frac14,\frac14,0)$, $H=\frac12+2\cdot\frac14\cdot2=\frac32$, $M_1(T)=\frac12$, and
  $M_1(T^{\otimes k})=k/2$ by additivity. Checked.

### Clause 1

- $\langle0^k|T^{\otimes k}\rangle=2^{-k/2}$ (real). $\||0^k\rangle-2^{-k/2}T^{\otimes k}\|^2=1-2^{-k}$, so $u$ is a unit vector,
  $\langle T^{\otimes k}|u\rangle=0$, and $\langle0^k|u\rangle=(1-2^{-k})/\sqrt{1-2^{-k}}=\sqrt{1-2^{-k}}$. Checked.
- $v=\sqrt{1-\delta^2}T^{\otimes k}+\delta u$ is a unit vector with $|\langle v|T^{\otimes k}\rangle|^2=1-\delta^2$ exactly
  (the Statement asks for equality; it holds). Both summands of $v(0^k)$ are nonnegative and
  $\sqrt{1-2^{-k}}\ge1/\sqrt2$ for $k\ge1$, so $v(0^k)\ge\delta/\sqrt2$. Checked, including $\delta=1$ ($v=u$).
- $P_{0,b}=Z^b$, $\langle Z^b\rangle=\sum_x|v(x)|^2(-1)^{b\cdot x}$, Parseval gives
  $\sum_b\langle Z^b\rangle^2=2^k\sum_x|v(x)|^4\ge2^k\delta^4/4$.
- $\Psi_\alpha(v)\ge2^{-k}\sum_b(\langle Z^b\rangle^2)^\alpha$ (dropping nonnegative terms) $\ge(2^{-k}\sum_b\langle Z^b\rangle^2)^\alpha$
  (Jensen for $x\mapsto x^\alpha$, $\alpha\ge1$, uniform weights on $2^k$ points) $\ge(\delta^4/4)^\alpha$.
- Hence $M_\alpha(v)=-\log_2\Psi_\alpha(v)/(\alpha-1)\le\frac{\alpha}{\alpha-1}\log_2(4\delta^{-4})$. Checked; no issue.

### Clause 2

- $\varepsilon=\langle0^n|+^n\rangle=2^{-n/2}$, $N^2=2+2\varepsilon$, $\chi(f_n)\le2$ since $|0^n\rangle,|+^n\rangle$ are stabilizer states.
- $\langle0^n|P_{a,b}|0^n\rangle=[a=0]$ (for $a=0$ the phase is $i^0$). $X^a$ acts on the Hadamard basis by
  $(-1)^{a\cdot b}$ and $Z^b|+^n\rangle=|\hat b\rangle$, so $\langle+^n|P_{a,b}|+^n\rangle=[b=0]$.
  $\langle0^n|P_{a,b}|+^n\rangle=i^{a\cdot b}\langle a|Z^b|+^n\rangle=i^{a\cdot b}(-1)^{a\cdot b}\varepsilon$, modulus $\varepsilon$; the
  reverse matrix element is its conjugate since $P$ is Hermitian. So
  $\langle P\rangle=([a=0]+[b=0]+2r_{a,b}\varepsilon)/N^2$, $|r_{a,b}|\le1$, and $r=1$ when $a=0$ or $b=0$. Checked.
- Class $a=0\ne b$ or $b=0\ne a$: $\langle P\rangle=c=\frac{1+2\varepsilon}{2+2\varepsilon}$, $c-\frac12=\frac{\varepsilon}{2+2\varepsilon}\in[0,\frac\varepsilon2]$,
  so $c\le1$ and $\log_2(1/\Xi_P)\ge n$. Class $a\ne0\ne b$: $|\langle P\rangle|\le2\varepsilon/N^2\le\varepsilon$, so
  $\Xi_P\le\varepsilon^2/2^n=2^{-2n}$ and $\log_2(1/\Xi_P)\ge2n$ where $\Xi_P\ne0$. Checked.
- Mass of the first class $=2(2^n-1)c^2/2^n\ge(1-2^{-n})/2$ (using $c\ge\frac12$). Mass of identity plus
  first class $\le2^{-n}+2c^2\le\varepsilon^2+\frac{(1+\varepsilon)^2}2=\frac12+\varepsilon+\frac32\varepsilon^2$. So the second class
  has mass $\ge\frac12-\varepsilon-\frac32\varepsilon^2$ (a valid lower bound even when negative). Checked.
- $H\ge n\frac{1-\varepsilon^2}2+2n(\frac12-\varepsilon-\frac32\varepsilon^2)=\frac{3n}2-2n\varepsilon-\frac72n\varepsilon^2$, so
  $M_1(f_n)\ge\frac n2-g(n)$, $g(n)=n(2\cdot2^{-n/2}+\frac72 2^{-n})$. Checked.
- Constants by hand: $g(1)=1.414+1.75=3.164$, $g(2)=2(1+0.875)=3.75$, $g(3)=3(0.7071+0.4375)=3.434$,
  $g(4)=4(0.5+0.21875)=2.875$, $g(5)\approx2.315$, $g(6)\approx1.828$. For $n\ge3$ both $n2^{-n/2}$
  (decreasing for $n\ge2/\ln2\approx2.89$) and $n2^{-n}$ (decreasing for $n\ge1/\ln2$) decrease, so
  $\max_{n\ge1}g(n)=g(2)=3.75\le4$. The bound $M_1(f_n)\ge\frac n2-4$ holds for all $n\ge1$ (vacuous for
  $n\le7$, but true). Checked.
- For $\alpha\in(0,1)$: $H_\alpha\ge H_1$, so $M_\alpha(f_n)\ge M_1(f_n)\ge\frac n2-4$. Checked.
- (Side remark in the proof, not in the Statement: $\Psi_2(f_n)\ge2c^4(1-2^{-n})\ge\frac1{16}$. Correct.)

### Clause 3

- $a_P,b_P$ are real. $\|\Xi(v)-\Xi(w)\|_1=2^{-n}\sum_P|a_P-b_P||a_P+b_P|$. Cauchy-Schwarz and Pauli Parseval:
  $\sum_P(a_P-b_P)^2=2^n\|\rho-\sigma\|_F^2$, $\sum_P(a_P+b_P)^2\le2\sum a_P^2+2\sum b_P^2=4\cdot2^n$. Hence
  $\|\Xi(v)-\Xi(w)\|_1\le2\|\rho-\sigma\|_F$, and $\|\rho-\sigma\|_F^2=2-2|\langle v|w\rangle|^2$ for pure states. So the
  total variation distance $T_{vw}=\frac12\|\Xi(v)-\Xi(w)\|_1\le\sqrt2\sqrt{1-|\langle v|w\rangle|^2}$, and trivially $\le1$;
  thus $T_{vw}\le t$ with $t$ as in the Statement. Checked.
- Fannes-Audenaert (Audenaert, J. Phys. A 40 (2007) 8127, Theorem 1): for states on dimension $d$
  with trace distance $T\in[0,1]$, $|S(\rho)-S(\sigma)|\le T\log(d-1)+h(T)$, valid for all $T\in[0,1]$ (unlike the
  original Fannes bound, no smallness condition). The classical case is the commuting (diagonal) case.
  Here $d=4^n\ge4$, logs in bits, $h\le1$. Checked.
- The right side $T\log_2(d-1)+h(T)$ is not monotone in $T$ (it decreases on $[1-1/d,1]$), so one may not
  substitute the upper bound $t$ into it directly. The proof's final form is fine because it first uses
  $\log_2(4^n-1)\le2n$ and $h\le1$, giving $2nT_{vw}+1$, which is increasing in $T_{vw}$, hence $\le2nt+1$.
  The proof text names the TV distance and its upper bound by the same letter $t$ and skips this
  sentence (F1, minor).
- Since $M_1=H-n$ the $-n$ cancels: $|M_1(v)-M_1(w)|\le2nt+1$. Checked.
- With $w=T^{\otimes k}$, $n=k$: $t\le\sqrt2\delta$ whenever $|\langle v|T^{\otimes k}\rangle|^2\ge1-\delta^2$, so
  $M_1(v)\ge\frac k2-2\sqrt2\delta k-1$. Holds for every $\delta\ge0$ (weak or vacuous for large $\delta$). Checked.

### Clause 4

- Support count. For $P$ (Hermitian, fixed representative) and $h\in G_{\phi'}$ with Hermitian
  representative, $hP\phi'=(-1)^{\omega(P,h)}Ph\phi'=(-1)^{\omega(P,h)}\sigma_{\phi'}(h)P\phi'$; so $P\phi'$ is the stabilizer
  state with group $G_{\phi'}$ and twisted signs. For $h\in H=G_\phi\cap G_{\phi'}$ and a state $\phi''$ with group
  $G_{\phi'}$: $\langle\phi|h|\phi''\rangle$ equals both $\sigma_\phi(h)\langle\phi|\phi''\rangle$ (since $h$ is Hermitian with real eigen-sign
  on $\phi$) and $\sigma_{\phi''}(h)\langle\phi|\phi''\rangle$; so a sign mismatch on $H$ forces orthogonality. Checked.
- Necessary condition for $\langle\phi|P|\phi'\rangle\ne0$: $\omega(P,h_i)=c_i$ for a basis $h_1,\dots,h_{n-d}$ of $H$.
  The functionals $\omega(\cdot,h_i)$ are independent ($\omega$ nondegenerate), so the affine system has exactly
  $2^{2n-(n-d)}=2^{n+d}$ solutions in $\mathbb F_2^{2n}$, one Pauli $P_x$ per $x$. Bound $2^{n+d}$. Checked.
- $\langle v|P|v\rangle=\sum_{i,j}\bar c_ic_j\langle\phi_i|P|\phi_j\rangle$ and $\langle\phi_j|P|\phi_i\rangle=\overline{\langle\phi_i|P|\phi_j\rangle}$, so unordered
  pairs $i\le j$ suffice; the diagonal set is $G_{\phi_i}$ ($d_{ii}=0$, size $2^n$). Then
  $N(v)\le M2^n+\binom M22^{n+D}\le2^{n+D}M(M+1)/2\le M^22^{n+D}$ for $M\ge1$. Repeated or dependent
  $\phi_j$ are harmless. Checked.
- $H(\Xi)\le\log_2N(v)$ gives $M_1(v)\le2\log_2M+D$; for $M=1$ this reads $M_1(v)\le0$ with $D=0$, which
  matches the convention in the Statement. Checked.
- $v=P_VT^{\otimes k}/\|P_VT^{\otimes k}\|\in V$ and $\langle v|T^{\otimes k}\rangle=\|P_VT^{\otimes k}\|$, so $|\langle v|T^{\otimes k}\rangle|^2\ge1-\delta^2$.
  Clause 3 gives $2\log_2M+D\ge(\frac12-2\sqrt2\delta)k-1$, i.e. the claim. Checked.
- The normalisation needs $P_VT^{\otimes k}\ne0$, which the hypothesis gives only for $\delta<1$. For
  $\delta\ge1$ (indeed for $\delta\ge\frac1{4\sqrt2}$) the right side is $<0\le D$, so the clause is trivially true
  there; the proof does not say so (F2, minor). The Statement places no range on $\delta$; none is needed.

### Findings

- **F1 (minor, proof text, clause 3).** The README calls the TV distance $t$ and then states it is at most
  $\min(1,\sqrt2\sqrt{1-|\langle v|w\rangle|^2})$, which is the card's $t$. Add one sentence: Fannes-Audenaert is applied at
  the true TV distance $T_{vw}$, then $\log_2(4^n-1)\le2n$, $h\le1$, and monotonicity of $2nT+1$ give $2nt+1$.
  (Substituting $t$ into $T\log(d-1)+h(T)$ itself would be invalid, as that function is not monotone.)
- **F2 (minor, proof text, clause 4).** Say that for $\delta\ge\frac1{4\sqrt2}$ the bound is trivial, so one may assume
  $\delta<1$ and $P_VT^{\otimes k}\ne0$ when normalising $v$.
- **F3 (minor, Description only, not the Statement).** The Description says "for $\alpha\le1$, $M_\alpha$ is robust
  (clause 3 at $\alpha=1$)". Only $\alpha=1$ is proved, and for $\alpha<1$ it is false. Example: $n\ge3$, fixed
  $s\in(0,1)$, $v\propto|0^n\rangle+s|+^n\rangle$, $N_s^2=1+s^2+2s\varepsilon$. As in clause 2, for $a\ne0\ne b$ with $a\cdot b$ even,
  $|\langle P\rangle|=2s\varepsilon/N_s^2$; there are at least $\frac{4^n+2^n}2-2^{n+1}\ge4^n/4$ such pairs. So
  $\sum_P\Xi_P^\alpha\ge\frac14\,2^{2n(1-\alpha)}(4s^2/N_s^4)^\alpha$ and $M_\alpha(v)\ge n-O_{\alpha,s}(1)$, while $M_\alpha(|0^n\rangle)=0$ and
  $|\langle0^n|v\rangle|^2\to1/(1+s^2)$. Thus $M_\alpha$, $\alpha<1$, moves by about $n$ at constant error. Suggested
  wording: "for $\alpha=1$, $M_\alpha$ is robust (clause 3); for all $\alpha\le1$ it is not bounded by any function of
  the rank (clause 2)". The dichotomy and the Remarks' conclusion are unaffected: $\alpha<1$ already fails
  rank-boundedness by clause 2.
- **Other checks, no finding.** Uses: S0001 (chi, $T$), S41400 (definition of $\Psi_q$, $q\ge1$; the
  identity in the Statement is used only for $\alpha>1$, where S41400 defines $\Psi_\alpha$), S0040 (the
  projector/capture setting of clause 4; the Statement writes $\|P_VT^{\otimes k}\|^2$ directly, so the citation is
  context only). The support count of clause 4 is proved in full in the README, so the card does not rest
  on the unmerged S42229. Phase convention of $P_{a,b}$ is immaterial (see Definitions).

The Statement is correct as written in all four clauses and in the preamble ($M_1(T^{\otimes k})=k/2$, the
$\Psi_\alpha$ identity, normalisation). The fixes are to the proof wording (F1, F2) and the Description (F3).

Verdict: Correct with minor fixes
