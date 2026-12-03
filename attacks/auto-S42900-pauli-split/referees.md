# 01-referee-S43500

Independent referee, 2026-12-02. Card: S43500 (sector lemma). Proof read:
`README.md#02-sector-lemma` (Lemma 4, Checks, "What the marginals are", "Reduction") and
`README.md#03-sector-numerics`. Cards read: S41670, S0040 (definition via its object index),
S4550, S41673. Every formula below was recomputed by hand. The script `sector_test.py` was not
re-run (no shell in this session); the numerics table is evidence only, not part of the Statement.

## 1. Conventions

Physics convention (conjugate-linear in the first slot), $\omega=e^{i\pi/4}$.
- $\langle u'_0,u'_1\rangle=e^{-i\pi/4}(1+i)/2=e^{-i\pi/4}\cdot\rho\,e^{i\pi/4}=\rho$: real. Checked.
- $\langle T|u'_0\rangle=(1+\bar\omega)/2$ and $\langle T|u'_1\rangle=\bar\omega(1+\bar\omega i)/2
  =\bar\omega(1+\omega)/2=(\bar\omega+1)/2$: equal. $|\beta|^2=(2+2\cos\frac\pi4)/4=\cos^2\frac\pi8=F$.
  Checked.
- $u'_0,u'_1$ are not parallel, so the $u'_A$ are a basis of $(\mathbb C^2)^{\otimes n}$.
- $T\propto u'_0+u'_1$: $u'_0+u'_1=(1+\bar\omega,1+\omega)/\sqrt2$ and
  $(1+\omega)/(1+\bar\omega)=\omega$. So $\mathbf 1_U$ is the coordinate vector of
  $T^{\otimes U}$ up to a scalar, as the Description says.
- Naming: the card's $\beta=\langle T,u'_a\rangle$ is the conjugate of the README's
  $\beta=\langle u'_a,T\rangle$. Each document is consistent with itself (card:
  $\beta^{-|U^c|}$, README: $\bar\beta^{-|U^c|}$ in the contraction formula). Only $|\beta|$
  enters the Statement. Harmless.

## 2. Item 1

$\|w\|^2=\mu^*K\mu$ with $K=\bigotimes_jG$, $G=\rho J+(1-\rho)I$ ($0<\rho<1$). Expanding,
$K=\sum_U(1-\rho)^{|U|}\rho^{n-|U|}I_U\otimes J_{U^c}$, and since $J=\mathbf 1\mathbf 1^{\mathsf T}$,
$\mu^*(I_U\otimes J_{U^c})\mu=\sum_{B\in\{0,1\}^U}|\sum_{A_U=B}\mu(A)|^2=\|\pi_U\mu\|_2^2$. The
weights are $\Pr[U]$ for the stated distribution. Overlap:
$\langle T^{\otimes n},w\rangle=\sum_A\mu(A)\beta^n$, so $|\cdot|^2=F^n|\sum_A\mu(A)|^2$. Correct.

## 3. Item 2

$\pi_U$ and $w\mapsto\mu_w$ are linear, so $\{\pi_U\mu_w\}$ is a subspace and $P_U$ is well
defined. $\Sigma:=\sum_A\mu_w(A)=\langle\mathbf 1_U,\pi_U\mu_w\rangle_2=\langle P_U\mathbf 1_U,
\pi_U\mu_w\rangle_2$, so $|\Sigma|^2\le g_U\|\pi_U\mu_w\|_2^2$ (Cauchy-Schwarz). Correct.
- Case some $g_U=0$: then $\Sigma=0$ for every $w\in W$, so the capture is $0$; every $U$ has
  positive probability ($0<1-\rho<1$), so $\mathbb E[g_U^{-1}]=\infty$ and the bound is $0$.
  The convention is consistent and the inequality holds with equality.
- Case all $g_U>0$: $\|\pi_U\mu_w\|_2^2\ge|\Sigma|^2/g_U$ for every $U$, including $U$ with
  $\pi_U\mu_w=0$ (then $\Sigma=0$ and both sides vanish). Averaging and item 1:
  $\|w\|^2\ge|\Sigma|^2\,\mathbb E[g_U^{-1}]$; for unit $w$, $F^n|\Sigma|^2\le F^n/\mathbb E[g_U^{-1}]$.
  No $0\cdot\infty$ arises, because the degenerate case was split off first.
- Second inequality: $\mathbb E[1/g]\ge1/\mathbb E[g]$ by convexity of $1/x$ on $(0,\infty)$
  (Jensen); if some $g_U=0$ the left side is $0$. Correct.
- The max defining $\mathrm{cap}_W$ is attained (unit sphere of $W$ compact) and equals
  $\|P_WT^{\otimes n}\|^2$, matching S0040.

## 4. Items 3 and 4

Item 3. $W=\mathbb Cw_0$. If $\Sigma\ne0$, every $\pi_U\mu_{w_0}\ne0$ and
$g_U=|\Sigma|^2/\|\pi_U\mu_{w_0}\|_2^2>0$, so
$\mathbb E[g_U^{-1}]=\|w_0\|^2/|\Sigma|^2$ by item 1 and $F^n/\mathbb E[g_U^{-1}]=F^n|\Sigma|^2/\|w_0\|^2
=\mathrm{cap}_W$. If $\Sigma=0$, every $g_U=0$ (projection onto a line orthogonal to
$\mathbf 1_U$, or onto $\{0\}$), the bound is $0$ and so is the capture. Equality in both cases.

Item 4. If $W=\mathrm{span}\{u'_A:A\in\mathcal A\}$, $|\mathcal A|=R$, then $\pi_UV$ is spanned by
the standard vectors $e_{A_U}$, $A\in\mathcal A$, which are orthonormal, so
$g_U=|\{A_U:A\in\mathcal A\}|\le\min(R,2^{|U|})$. Correct (in fact an equality with the number of
distinct restrictions). With $1/g_U\ge\max(R^{-1},2^{-|U|})$ this reproduces the bound of S41670.
Trivial-bound check: $\mathbb E\,2^{-|U|}=(\rho+\frac{1-\rho}2)^n=(\frac{1+\rho}2)^n=F^n$. Checked.

## 5. Description

(a) Partial contraction. $(\langle T|^{\otimes U^c}\otimes I_U)u'_A=\beta^{|U^c|}u'_{A_U}$ with the
card's $\beta=\langle T|u'_a\rangle$, so $(\langle T|^{\otimes U^c}\otimes I_U)w=\beta^{|U^c|}
\sum_B(\pi_U\mu_w)(B)u'_B$. Correct.

(b) Single stabilizer state. By item 3, $\mathrm{cap}_{\mathbb Cs}=|\langle s,T^{\otimes n}\rangle|^2
=F^n/\mathbb E[g_U(s)^{-1}]$, so $\mathbb E[g_U(s)^{-1}]\ge1$ iff $|\langle s,T^{\otimes n}\rangle|^2\le
F^n$; the latter is S4550 at $\ell=n$. Correct.

(c) One-qubit table. $G^{-1}=\frac1{1-\rho^2}\begin{pmatrix}1&-\rho\\-\rho&1\end{pmatrix}
=2\begin{pmatrix}1&-\rho\\-\rho&1\end{pmatrix}$. Recomputed:
- $|0\rangle$: $(\langle u'_a|0\rangle)=(\rho,\omega\rho)$, $\mu=2\rho(1-\rho\omega,\omega-\rho)
  =(\frac{1-i}{\sqrt2},i)$; $\|\mu\|^2=2$, $|\sum\mu|^2=\frac12+(1-\rho)^2=2-\sqrt2=\xi/2$.
- $|1\rangle$: $(\rho,-i\omega\rho)$, $\mu=(\frac{1+i}{\sqrt2},-i)$; same norms.
- $|-\rangle$: $(0,i\rho)$, $\mu=(-i,\sqrt2i)$; $\|\mu\|^2=3$, $|\sum\mu|^2=(\sqrt2-1)^2=3-2\sqrt2=\xi-1$.
- $|{-i}\rangle$: $(\frac{1-i}2,0)$, $\mu=(1-i,-\rho(1-i))=(\sqrt2e^{-i\pi/4},-e^{-i\pi/4})$; same.
- $|+\rangle$: $(1,0)$; $|{+i}\rangle=\omega u'_1$: $(0,e^{i\pi/4})$; $r=1$.
All six rows, including $|\sum\mu|^2=|\langle T,x\rangle|^2/F$ (with $1/(2F)=\xi/2$,
$(1-F)/F=\xi-1$), and $r\in\{1,\xi/4,(\xi-1)/3\}\subseteq(0,1]$ are correct.
Product formula: $\mu_s=\bigotimes_j\mu_{s_j}$, $\pi_U\mu_s=\prod_{j\notin U}(\sum\mu_{s_j})\cdot
\bigotimes_{j\in U}\mu_{s_j}$; since $\sum\mu_{s_j}\ne0$ for all six states, $\pi_U\mu_s\ne0$ and
$g_U(s)=\prod_{j\in U}|\sum\mu_{s_j}|^2/\|\mu_{s_j}\|^2=\prod_{j\in U}r_j\le1$. Correct.

(d) Entangled example $s=(|00\rangle+i|11\rangle)/\sqrt2$. With $\mu_{|0\rangle}=(\bar\omega,i)$,
$\mu_{|1\rangle}=(\omega,-i)$: $\mu_{|0\rangle}^{\otimes2}=(-i,\omega,\omega,-1)$,
$i\mu_{|1\rangle}^{\otimes2}=(-1,\omega,\omega,-i)$, so
$\mu_s=\frac1{\sqrt2}(-(1+i),2\omega,2\omega,-(1+i))=\sqrt2\,\omega\,(-\rho,1,1,-\rho)$.
Correct, up to the nonzero scalar $\sqrt2e^{i\pi/4}$ (the README says "up to a phase"; the
modulus $\sqrt2$ is also dropped, which does not affect $g_U$). Norm check by item 1:
$\rho^2(12-8\sqrt2)+2\rho(1-\rho)(6-4\sqrt2)+6(1-\rho)^2=1.0000$. Then
$\pi_{\{1\}}\mu_s\propto(1-\rho,1-\rho)\propto\mathbf 1$, so $g_{\{1\}}=\|\mathbf 1\|^2=2$; and
$g_{\{1,2\}}=(2-2\rho)^2/(2+2\rho^2)=(6-4\sqrt2)/3=0.1144$. Fidelity:
$\langle T^{\otimes2}|s\rangle=(1+\bar\omega^2i)/(2\sqrt2)=2^{-1/2}$, so $|\cdot|^2=\frac12$, and
$F^2|\Sigma|^2=F^2\cdot2(2-\sqrt2)^2=(12-8\sqrt2)F^2=\frac{\xi^2}2F^2$. All correct. (Contracting
qubit 2 against $T$ leaves a multiple of $T$ on qubit 1, which is why $g_{\{1\}}$ is maximal.)

(e) "No termwise bound": the example has $d=1$ and $g_{\{1\}}(W)=2>1$, so the route
"$g_U(W)\le\sum_ig_U(s_i)$ with each $g_U(s_i)\le1$" fails. Accurate; it refutes $g_U(s_i)\le1$,
not subadditivity of $g_U$ itself, and the card does not claim more.

(f) Sufficient conditions. From item 2, $\mathrm{cap}_W/F^n\le1/\mathbb E[g_U(W)^{-1}]$. If
$\mathbb E[g_U(W)^{-1}]\ge2^{-Cd^\gamma}$ for every $d$-dimensional stabilizer span (every $n$), then
$f^*(d)\le2^{Cd^\gamma}$, i.e. CAP$_\gamma$ (S42900, with its $\gamma<\frac12$). If
$\mathbb E[g_U(W)^{-1}]\ge1/\dim W$, then $\mathrm{cap}_W\le F^n\dim W$, i.e. SA$_T$ (S41673). Both
follow; the card correctly says neither condition is proved, and claims only sufficiency.

(g) Numerics ("within a factor 1.3 on the spans of largest capture"): consistent with the table
(worst ratio $1.791/1.486$, $1.531/1.195=1.28$, $1.622/1.266=1.28$). Not re-run. The README notes
the search is heuristic, so "largest capture" means largest found; the card's phrasing omits this.

## Optional suggestions (not required)

- Card Description: "on the spans of largest capture" could read "on the spans of largest
  capture found by a heuristic search".
- The README and the card use conjugate names for $\beta$; a one-word note would avoid confusion.
- README 03: "(-rho,1,1,-rho) up to a phase" is up to the scalar $\sqrt2e^{i\pi/4}$.

No overclaim in the Statement. Items 1-4 are proved by the README argument, every Description
claim checks.

Verdict: Correct
