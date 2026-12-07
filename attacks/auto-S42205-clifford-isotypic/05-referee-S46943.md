# Referee report: S46943 (fat-point frame gap is not monotone in k)

Referee: independent, 2026-12-07. Proof checked: `01-agent-frame.md`, section 3, Proposition 3.5 and the
numerical cross-check after it; numbers from `attacks/auto-S42205-bosonic-frame/README.md#04-numerics`.
Notation of S43540 at $n=1$, $t=d+1$.

## Summary

The statement is proved as written. The spin-$j$ model of $\mathrm{Sym}^k(\mathbb C^2)$, the Gershgorin bound at
$k=t$, the twelve-vector Gram matrix at $k=t+1$ with the Wigner values at $\beta=\pi/2$, the invertibility for
$j\ge6$ (exactly $t\ge11$), the $2\times2$ block and Cauchy interlacing, and the middle inequality all check
by hand. The README numbers ($\lambda_{13,11}=0.8125$, $\lambda_{17,15}=0.875$) are consistent with both sides of
the proof. Remarks below are presentation only.

## Item-by-item checks

**0. Model.** In an orthonormal basis $(s,s^\perp)$ of $\mathbb C^2$ the occupation vector $(k-a,a)$ of
S43540 Lemma 1.1 is the Schwinger state $|j,j-a\rangle_s$, $j=k/2$, up to a phase fixed by the phase of $s^\perp$.
$\Pi_s=\mathbf 1[n_s\ge t]$ is therefore the span of $|j,j-a\rangle_s$, $0\le a\le k-t$. For the six stabilizer
states $|\langle s|s'\rangle|^2=\frac12$ for the four non-antipodal $s'$ and $0$ for the antipode. Correct.

**1. Right inequality ($k=t$).** $\Pi_s=|s^t\rangle\langle s^t|$ ($a=0$ only), so $\Sigma_{t,t-1}=BB^\dagger$ with
$Be_s=s^{\otimes t}$ and $G=B^\dagger B$, $G_{ss'}=\langle s|s'\rangle^t$: unit diagonal, $|G_{ss'}|=2^{-t/2}$ for 4
neighbours, $0$ for the antipode. Gershgorin: every eigenvalue of $G$ is $\ge1-4\cdot2^{-t/2}$, positive for
$t\ge5$. So $G$ is invertible, the nonzero spectrum of $BB^\dagger$ is all of $\mathrm{spec}(G)$, and
$\lambda_{t,t-1}=\lambda_{\min}(G)\ge1-4\cdot2^{-t/2}$. At $t=12$: $\ge0.9375$. Correct.

**2. Left inequality, structure ($k=t+1$, $j=(t+1)/2$).** $k-t=1$, so $\Pi_s$ has orthonormal basis
$|j,j\rangle_s,|j,j-1\rangle_s$. With $B$ the $(t+2)\times12$ matrix of the 12 vectors, $\Sigma=BB^\dagger$ (sum of
the six rank-2 projectors) and $G=B^\dagger B$ is Hermitian with $2\times2$ identity diagonal blocks.
- Same axis: $|j,j\rangle_s\perp|j,j-1\rangle_s$. Correct.
- Antipodal: $s^\perp$ is $-s$ up to phase, so $|j,m\rangle_{-s}\propto|j,-m\rangle_s$, and $\Pi_{-s}$ is spanned by
  $|j,-j\rangle_s,|j,1-j\rangle_s$. Disjoint from $\{j-1,j\}$ iff $1-j<j-1$, i.e. $j>1$; so for $j\ge2$ (indeed
  $j\ge\frac32$) the antipodal blocks vanish. Correct.
- Dimension: $12\le t+2$ iff $t\ge10$, so invertibility of $G$ is not excluded by counting for $t\ge11$.

**3. Neighbour blocks, Wigner values.** Put the $z$-axis along $s$. Any $U\in SU(2)$ with $Us\propto s'$,
$s'$ perpendicular, has Euler form $R_z(\alpha)R_y(\beta)R_z(\gamma)$ with $\beta=\pi/2$ (the image of $\hat z$ has
polar angle $\beta$), and $U^{\otimes k}|j,m\rangle_s\propto|j,m\rangle_{s'}$. Hence
$|\langle j,m|_s\,|j,m'\rangle_{s'}|=|D^j_{mm'}(\alpha,\tfrac\pi2,\gamma)|=|d^j_{mm'}(\tfrac\pi2)|$: the $z$-rotations, and
the phase freedom in $|j,m\rangle_{s'}$, only contribute phases. My own values, with $c=\cos\frac\beta2$, $\sigma=\sin\frac\beta2$:
- $d^j_{jj}=c^{2j}$, at $\pi/2$: $2^{-j}$.
- $d^j_{j,j-1}=-\sqrt{2j}\,c^{2j-1}\sigma$, modulus $\sqrt{2j}\,2^{-(2j-1)/2}2^{-1/2}=\sqrt{2j}\,2^{-j}$; same for $d^j_{j-1,j}$.
- $d^j_{j-1,j-1}=(j\cos\beta-j+1)\,c^{2j-2}=(2jc^2-(2j-1))c^{2j-2}$; checks: $j=1$ gives $\cos\beta$, $j=\frac12$
  gives $c$. At $\pi/2$: $(1-j)2^{1-j}$, modulus $(j-1)2^{1-j}$.
- Cross-check against Section 2 of the same file ($j=2$): squares $\frac1{16},\frac14,\frac14$. Agree.
All three values in the proof are correct.

**4. Gershgorin row sums at $k=t+1$.** Off-diagonal entries of a row come only from the 4 neighbour
axes, 2 basis vectors each (same-axis and antipodal entries are $0$). Row of $|j,j\rangle_s$:
$4(2^{-j}+\sqrt{2j}\,2^{-j})=4(1+\sqrt{2j})2^{-j}$. Row of $|j,j-1\rangle_s$: $4(\sqrt{2j}+2j-2)2^{-j}$. Since
$2j-2\ge1$ for $j\ge\frac32$, the second is the maximum, so the bound $f(j)=4(\sqrt{2j}+2j-2)2^{-j}$ of the proof is
the true maximal row sum. Values: $f(5.5)=49.27/45.25=1.089$ (fails, $t=10$), $f(6)=53.856/64=0.8415$
($t=11$), $f(6.5)=58.42/90.51=0.6455$ ($t=12$). Monotonicity for all real $j\ge6$ (needed for half-integer $j$, i.e.
even $t$): $\frac{d}{dj}\ln f=\frac{2+(2j)^{-1/2}}{\sqrt{2j}+2j-2}-\ln2\le\frac{2.29}{13.46}-0.69<0$. So $t\ge11$ is exactly $j\ge6$,
$\lambda_{\min}(G)\ge1-f(j)>0$, $G$ is invertible, the nonzero spectrum of $\Sigma=BB^\dagger$ is $\mathrm{spec}(G)$ with
multiplicities, and $\lambda_{t+1,t-1}=\lambda_{\min}(G)$. Correct. (Invertibility is genuinely needed: without it
$\lambda_{\min}(G)=0$ and interlacing would not bound the least nonzero eigenvalue.)

**5. The $2\times2$ block and interlacing.** $z$ and $x$ are neighbouring axes, so the principal block of $G$ on
$|j,j-1\rangle_z,|j,j-1\rangle_x$ is $\begin{pmatrix}1&w\\\bar w&1\end{pmatrix}$ with $|w|=|d^j_{j-1,j-1}(\frac\pi2)|=(j-1)2^{1-j}$; yes,
the off-diagonal modulus is exactly this value, whatever phases the bases carry. Eigenvalues $1\pm|w|$.
Cauchy interlacing for the Hermitian $G$: $\lambda_{\min}(G)\le1-(j-1)2^{1-j}$. With $j=(t+1)/2$:
$j-1=\frac{t-1}2$, $2^{1-j}=2^{-(t-1)/2}$, giving $\lambda_{t+1,t-1}\le1-\frac{t-1}2\,2^{-(t-1)/2}$. Correct.

**6. Middle inequality.** $\frac{t-1}22^{-(t-1)/2}>4\cdot2^{-t/2}$ iff $\frac{t-1}2\sqrt2>4$ iff $t-1>4\sqrt2\approx5.657$, i.e.
$t\ge7$. Holds for $t\ge11$. Correct. The chain gives $\lambda_{t+1,t-1}<\lambda_{t,t-1}$ at $d=t-1\ge10$, so the
"in particular" (not non-decreasing in $k$ at fixed $d$) follows. The hypotheses $k>d\ge1$ of S43540 hold
at both $k=t$ and $k=t+1$.

**7. Numbers.** README table row $(n,t,k)=(1,12,13)$: $\lambda_{13,11}=0.8125$. My bounds at $t=12$:
upper $1-5.5\cdot2^{-5.5}=1-0.1215=0.8785$; Gershgorin lower $1-f(6.5)=0.354$; $0.354\le0.8125\le0.8785$.
$\lambda_{12,11}\ge1-4\cdot2^{-6}=0.9375$ is the proved bound of item 1 (the README has no $k=12$ row; the
card says "$\ge$", which is accurate). Row $(1,16,17)$: $\lambda_{17,15}=0.875$ against upper bound
$1-7.5\cdot2^{-7.5}=0.9586$ and lower bound $1-f(8.5)>0$. Further sanity check at $t=12$: $\mathrm{tr}\,G=12=\mathrm{tr}\,\Sigma$
($6\cdot D_1$, Lemma 0.1), and $\mathrm{tr}\,G^2=12+24(1+26+121)2^{-13}=12.434$, so the 12 eigenvalues have mean 1 and
standard deviation $0.19$; an eigenvalue at $1-0.1875$ (multiplicity even, Prop. 1.3(a)) is consistent.

**8. Scope.** The statement claims exactly the three inequalities for $n=1$, every integer $t\ge11$, and the
non-monotonicity consequence. Nothing beyond what is proved; no claim about $n\ge2$ or other $k$.

## Issues

All minor; none affects the statement.
1. "Distinct non-antipodal axes are related by a rotation of angle $\pi/2$": what is used, and true, is that
   any rotation taking one axis to a perpendicular one has Euler angle $\beta=\pi/2$ relative to the source axis,
   so only phases separate its matrix elements from $d^j(\frac\pi2)$; also the $|j,m\rangle_{s'}$ are defined only up
   to phase. Both are harmless because only moduli enter Gershgorin and the $2\times2$ block. Worth one sentence.
2. The proof states the row-sum bound without saying which row attains it; the $|j,j\rangle_s$ row is
   $4(1+\sqrt{2j})2^{-j}$, smaller because $2j-2\ge1$ (item 4).
3. "Decreasing after" $j=6$ should cover half-integer $j$ (even $t$); the derivative bound of item 4 does.
4. Bookkeeping: the card has `uses: [S43540]`; the proposed-card list in `01-agent-frame.md` Section 4 says
   "Uses S43541 (Gershgorin form), S42200". The proof does its own Gershgorin, so S43541 is not needed;
   S42200 (definition of $J$, $\Sigma$) could be added to `uses` for consistency with sibling cards, optional.
5. In the numerical cross-check, "$\lambda_{12,11}\ge0.9375$" is the proved Gershgorin bound, not a computed value;
   the card's wording ("$\ge$") already reflects this.

Verdict: Correct with minor remarks
