# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 04-referee-s47580-s47581

## Referee report: S47580 and S47581

Referee: fresh-context agent, 2026-12-09. Read: both cards, both proof files, the Statements of
[[S2303]], [[S35820]], [[S36660]], [[S37570]], [[S46460]], [[S46461]], [[S39402]], and
`attacks/round55-beyond-linear/06-referee-01.md` section 1.6 (Lemma R1, Theorem R). No computation.

### Verdict per card

- **S47580: Correct.** The proof in `README.md#02-proof-peak-uncertainty` establishes the Statement as
  written (it even gives the strict inequality). Only cosmetic remarks.
- **S47581: Correct with minor fixes.** The proof in `README.md#03-proof-intermediate-floor` establishes
  the Statement as written. One numerical slip in the Size paragraph and the card Description
  (outside the Statement), see Issues.

### Checks

#### S47580

**Set-up.** $g\ne0$ (for $g=0$ the Statement is trivial). Translation by $x_0$ preserves flats,
their dimensions, stabilizer functions, $\max|g|$ and $\|g\|$. $p\le1$ gives $\ell\le n-5$.
Every term has $\dim A_j\le n$, so $d\le n$ (used below for $x\le\ell$).

**Case $\ell\le0$.** $\lfloor\log_2p\rfloor\le5-n$, so $\log_2p<6-n\le6-d<\Lambda(N)+6-d$. Correct.

**Step 1.** $\Pr[y\in L]=(2^\ell-1)/(2^n-1)\le2^{\ell-n}$ for $y\ne0$. And
$2^{\ell-n}\|g\|^2=2^{\lfloor\log_2p\rfloor-5}\|g\|^2\le2^{-5}p\|g\|^2=2^{-t}|\gamma|^2$. Some $L$
has $\|h\|^2\le$ the mean, so the Markov factor 2 is harmless. $\dim(V_{A_j}\cap L)\ge\dim A_j+\ell-n\ge G$
for every nonempty $A_j\cap L$. The identity $\gamma\delta_0+h=\sum_jc_j\psi_j\mathbf 1_{A_j\cap L}$ holds
on $L$, with empty intersections contributing 0. Correct.

**Step 2.** The Walsh transform of $\gamma\delta_0$ is $\gamma\mathbf 1$. By Fourier uniqueness,
$\hat g'_j(\cdot+w)=\hat g'_j$ iff $(-1)^{w\cdot z}=1$ on $a_j+V_j$, i.e. $w\in V_j^\perp$ and
$w\cdot a_j=0$. This set has dimension $\le\ell-\dim V_j\le\ell-G$. It contains
$\mathrm{Inv}\,\hat g'_j$ in the sense of [[S35820]] (invariances inside $V_{P_j}$), so the bound
transfers. [[S35820]](b) gives $\dim R_j\le\ell-G+1$; [[S35820]](c) gives that $\hat g'_j$ is a
stabilizer function on a flat $P_j$. Parseval: $\|\hat h\|^2=2^\ell\|h\|^2$. Correct.
(By [[S37570]](b) one even has $\dim R_j=\ell-\dim(A_j\cap L)\le\ell-G$; the weaker bound suffices.)

**Step 3.** Case $x\le0$: $G\le3+\lceil\log_2N\rceil<4+\log_2N<\Lambda(N)$. Otherwise
$x=G-3-\lceil\log_2N\rceil\le\ell-3$ (as $d\le n$), so $V_X$ exists.
- R1 is applied with $V_W=\mathbb F_2^\ell$ (R1's $n$ is $\ell$), $V_P=V_{P_j}$, $\beta=\beta_j$
  symmetric bilinear on $V_{P_j}$ with radical $R_j$, $V_X$ uniform of dimension $x\le\ell$, and
  $r\ge3\ge1$. These are R1's hypotheses.
- R1(i): $2^{\dim R_j+x-\ell}\le2^{x-G+1}=2^{-2-\lceil\log_2N\rceil}\le\frac1{4N}$.
- R1(ii): $\binom r2\ge(r-1)^2/2\ge\log_2(16N)$, so $4\cdot2^{-\binom r2}\le\frac1{4N}$. Here
  $M\cap R_j=V_X\cap R_j$ since $R_j\le V_{P_j}$, so the events match the proof's.
- Union over at most $N$ pieces: the bad $V_X$-event has probability $\le\frac12$.
- $w_0$ uniform and independent: $\Pr[y\in w_0+V_X\mid V_X]=2^{x-\ell}$, so
  $\mathbb E\|e\|_X^2\le2^{x-\ell}\cdot2^{\ell+1-t}|\gamma|^2$. Markov with factor 4 gives
  $\|e\|_X^2\le2^{x+3-t}|\gamma|^2=2^{x-2}|\gamma|^2$ outside probability $\frac14$. Joint failure
  is $\le\frac34<1$, so a good $X$ exists.
- Restriction: on $P_j\cap X$ with direction $V_{P_j}\cap V_X$, changing the base point inside
  $P_j$ multiplies $\kappa_v$ by $(-1)^{\beta_j(v,y'_0-y_0)}$ and leaves the form unchanged.
  So the form is $\beta_j|_{V_{P_j}\cap V_X}$, with radical $\le r-1$. Correct.

**Step 4.**
- The Walsh transform on $X\cong\mathbb F_2^x$ of $\gamma\mathbf 1_X$ is $\gamma2^x\delta_0$.
  Affine identifications keep stabilizer functions and $\mathbb Z_4$-quadratic phases. This uses
  $y_1\oplus y_2=y_1+y_2-2y_1y_2$; I re-checked it.
- [[S35820]](c) on $P_j\cap X\subseteq X$: the transform is a stabilizer function on a flat of
  codimension $\le r-1$. [[S37570]](c): it is a combination of $\le2^{r-1}$ full-support
  $\mathbb Z_4$-phases, the class of [[S2303]](2).
- $2^{r-1}\le2^{1+\sqrt{2\log_2(16N)}}$, so $s\le N2^{r-1}\le s_N$. $F\ne0$, hence $s\ge1$.
- $|\hat e(0)|\le2^{x/2}\|e\|_X\le2^{x-1}|\gamma|$ (Cauchy-Schwarz), so $|F(0)|\ge2^{x-1}|\gamma|$.
- $\mathbb E_\xi|F|^2\le2^{1-x}(2^{2x}|\gamma|^2+2^x\|e\|_X^2)\le\frac52\,2^x|\gamma|^2\le3\cdot2^x|\gamma|^2$.
- [[S2303]](2) with $\mathcal B$ increasing gives $2^x\le12\mathcal B(s_N)$. Then
  $G\le3+\log_212+\lceil\log_2N\rceil+12\sqrt{s_N\log_2(2s_N)}<\Lambda(N)-0.41$.
  Here $3+\log_212+1=7.585<8$.

**End.** $G=d+\lfloor\log_2p\rfloor-5<\Lambda(N)$ gives
$\log_2p<\lfloor\log_2p\rfloor+1<\Lambda(N)+6-d$. Correct. The Statement's $\le$ follows from the
proof's $<$.

#### S47581

**Step 1.** $C_X=H$ and $C_Y=HS^\dagger$ map $|{\pm}\rangle$ and $|{\pm i}\rangle$ to $|0\rangle,|1\rangle$.
Other phase conventions for $|x\rangle_\sigma$ change $\langle x|_\sigma a\rangle$ only by
unimodular factors, which S47580 ignores. The computational support of $C_\sigma s_j$ is the
$\sigma$-support of $s_j$, a flat of dimension $\ell_\sigma(s_j)\ge m$. The amplitudes there have
the standard form, i.e. a phase function as in [[S35820]] times a scalar (absorbed into $c_j$).
$\|g\|=\|a\|$ because $\{|x\rangle_\sigma\}$ is orthonormal. S47580 with $N=k\ge1$ and $d=m$,
summed over $K_r$, gives the bound on $\|P_{H^\sigma_r}a\|^2$. Correct.

**Step 2.**
- Single-qubit $X,Y,Z$ bases are mutually unbiased, so $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$.
- $\|u\|_1\le|K_r|^{1/2}\|u\|$. Since $r<n/6<n/2$, the two halves of $K_r$ are disjoint, so
  $|K_r|=2\binom n{\le r}$ and $|K_r|2^{-n/2}=\epsilon_0$.
- $\sum_{\sigma<\tau}a_\sigma a_\tau\le\sum a_\sigma^2$ for three terms. This gives
  $\|u\|^2\ge(1-2\epsilon_0)\sum\|u_\sigma\|^2$ for any decomposition $u=\sum u_\sigma$.
- Cauchy-Schwarz, then $u=P_{U_r}a$ with $\langle u|a\rangle=\|u\|^2$, gives
  $\|P_{U_r}a\|^2\le(1-2\epsilon_0)^{-1}\sum_\sigma\|P_{H^\sigma_r}a\|^2\le\theta_I\|a\|^2$.
  The hypothesis $\epsilon_0<\frac12$ is used. Correct.

**Step 3.** For $a\in U_r\cap V$, $\|a\|^2\le\theta_I\|a\|^2<\|a\|^2$ unless $a=0$. So $V'=V$
in [[S46461]] with $A=U_r$, $B=V$, and $\|P_{U_r^\perp}b\|^2=1-\|P_{U_r}b\|^2\ge1-\theta_I$ for
unit $b\in V$. Correct.

**Description example.** $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$ has $\ell_\sigma=2n/3$
in each basis, and a product has $\ell_\sigma=n-a_\sigma$. Correct.

### Issues (required fixes)

1. S47581, Size paragraph (proof file line 29) and card Description: $h(1/30)=0.210843\ldots$,
   which is larger than $0.2108$. So "$|K_r|\le2^{h(1/30)n+1}<2^{0.2108n+1}$" is false as written.
   Replace $0.2108$ by $0.2109$, or write $h(1/30)$. The asymptotic conclusion (it needs
   $\beta>h(1/30)$) is unaffected. The Statement is unaffected.

### Remarks (optional)

- S47580 depends on Lemma R1, which is in the proof file of [[S36660]] (refereed via
  `09-referee-UC.md`) but not in its Statement. The `uses` entry S36660 is therefore a pointer to
  a proof, not to a Statement. It is acceptable, but a small card for R1 would make the
  dependency explicit. I re-traced R1(ii)'s exponent count; it is fine.
- S47580 uses [[S37570]](c), whose status is proved, not refereed. I re-derived (c) (indicator
  expansion plus affine invariance of the $\mathbb Z_4$ class); it is correct.
- S47580 Description, item 1: "error of mean square $2^{-4}|g(x_0)|^2$". The proof bounds the
  squared norm $\|h\|^2$ (a sum, not a mean). This is cosmetic.
- S47580: if $d$ is allowed to be non-integer, $x$ need not be an integer. Replacing $d$ by
  $\lceil d\rceil$ fixes this and only strengthens the bound. Dimensions are integers anyway.
