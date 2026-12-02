# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s2385-a

## Referee report on S2385 (referee a)

Card: ledger/cards/S2385-four-regime-master-quadratic-uncertainty-principle.md
Scope: the `## Statement` only.

### Statement as read

Read: the card's Statement; the extract `README.md#01-qup2-extract` (Eq. (2), Lemmas 1.1, 1.2, 2.2,
Theorem 2.1, Corollary 3.1, Theorem 3.2); route `attacks/round31-argon/05-qup2-warning-sigma-clustering.md`
Sections 1-3 (Theorem 3.2 and Theorem 3.1 there); `attacks/round36-referee/referee-N79.md`;
the Statements of S4271 and S0001.

The Statement has four parts.
1. For $g=\sum_{j=1}^sc_ji^{a_j}$ nonzero and every $x_0$: $|g(x_0)|^2\le L^*(g)\,\mathbb E|g|^2$, with
   $L^*$ the minimum of (a) $s/(1-\min(\Sigma,\Sigma_{\rm pair}))$ when that minimum is $<1$,
   (b) $2^{2d+\ell'}$, (c) $\min_{2\le r\le s}(2s)^{4r}(4^{\lfloor s/r\rfloor+1}-1)/3$,
   (d) $(4^s-1)/3$.
2. $\Pr_x[g\ne0]\ge1/L^*(g)$.
3. $n/3+1\le\mathrm{fs}(|0^n\rangle)$, $n/2+1\le\mathrm{fs}^{\rm real}(|0^n\rangle)$, both $\le2^{\lceil n/2\rceil}$.
4. Both ranks are $\ge n^2/(144\log_2(2n))$ for all $n\ge1$.

Since $L^*$ is a minimum, part 1 is the conjunction of four separate pointwise bounds. Each is
checked on its own below. Conventions: $\mathbb E|g|^2=\|v\|_2^2$ for
$|v\rangle=2^{-n/2}\sum_xg(x)|x\rangle$, and $\phi_j=i^{a_j}$, so that
$\langle\phi_j,\phi_k\rangle=\mathbb E_x\,i^{a_k(x)-a_j(x)}$ and each $\phi_j$ has norm 1. The
minimum over $2\le r\le s$ is empty, hence $+\infty$, when $s=1$; then (d) equals 1, which is
sharp because $|g|$ is constant.

### Clause 1: the four entries of L*(g)

#### (a), $\Sigma_{\rm pair}$ version. Source: route Theorem 3.2, proof of item 1 (Gram/Gershgorin). Correct.

$\mathbb E|g|^2=\sum_{j,k}\bar c_jc_k\langle\phi_j,\phi_k\rangle$ with diagonal $1$. Off-diagonal:
$|\sum_{j\ne k}\bar c_jc_kG_{jk}|\le\sum_{j\ne k}\frac{|c_j|^2+|c_k|^2}2|G_{jk}|
=\sum_j|c_j|^2\sum_{k\ne j}|G_{jk}|\le\Sigma_{\rm pair}\sum_j|c_j|^2$, using $|G_{jk}|=|G_{kj}|$.
Hence $\mathbb E|g|^2\ge(1-\Sigma_{\rm pair})\sum|c_j|^2$. Since $|\phi_j(x_0)|=1$,
$|g(x_0)|^2\le(\sum|c_j|)^2\le s\sum|c_j|^2\le\frac s{1-\Sigma_{\rm pair}}\mathbb E|g|^2$. Repeated
phases ($a_j=a_k$) or zero coefficients do not break this.

#### (a), $\Sigma$ version. Source: route Theorem 3.2 proof, which reuses Steps 0-2 of the note's Theorem 2.1. Correct.

The note's Theorem 2.1(i) states only $\Pr[g\ne0]\ge1/(2s)$ at $\Sigma\le\frac12$. The general
pointwise $s/(1-\Sigma)$ is in the route, and it follows from the note's Steps 1-2, which I
re-derived:
- $\hat\nu(a)=\mathbb E_xi^{(a\cdot R)(x)}$. For $a\in\Lambda_2$ it equals $i^{c_a}$; for
  $a\in\Lambda\setminus\Lambda_2$ it is 0, since $\lambda_a\ne0$; for $a\notin\Lambda$,
  $|\hat\nu(a)|\le2^{-\rho(a)/2}$ by Lemma 1.1, because $a\cdot R$ is again of the form
  $m'\cdot x+2q'$ with bilinear form $D_a$.
- $\nu_0$ is uniform on the coset $C$ of $G=\Lambda_2^\perp$. It is supported in Fourier space on
  $(\Lambda_2^{\perp})^{\perp}=\Lambda_2$, with $\hat\nu_0(a)=i^{c_a}$ there. So $\hat\nu$ and
  $\hat\nu_0$ agree on $\Lambda$, and $\hat\nu_0=0$ off $\Lambda$.
- Inversion $\nu(\alpha)=4^{-(s-1)}\sum_a\hat\nu(a)i^{-a\cdot\alpha}$ gives
  $|\nu(\alpha)-\nu_0(\alpha)|\le4^{-(s-1)}\Sigma$. Since $\nu_0=|\Lambda_2|4^{-(s-1)}\ge4^{-(s-1)}$
  on $C$, it follows that $\nu\ge(1-\Sigma)\nu_0$ on $C$.
- $g(x)=i^{a_1(x)}\Gamma(R(x))$, so $|g(x_0)|=|\Gamma(\alpha_0)|$ with $\alpha_0=R(x_0)\in C$. The
  function $f(\beta)=\Gamma(\alpha_0+\beta)$ on $G$ is a combination of at most $s$ characters, so
  $|f(0)|^2\le(\sum|\hat f|)^2\le s\,\mathbb E_G|f|^2=s\,\mathbb E_{\nu_0}|\Gamma|^2$.
- $\mathbb E_{\nu_0}|\Gamma|^2\le\frac1{1-\Sigma}\mathbb E_\nu|\Gamma|^2=\frac1{1-\Sigma}\mathbb E_x|g|^2$,
  because $|\Gamma|^2\ge0$ and $\nu$ lives on $C$.

So $|g(x_0)|^2\le\frac s{1-\Sigma}\mathbb E|g|^2$ for $\Sigma<1$. With the $\Sigma_{\rm pair}$ bound,
this gives entry (a) as written, since $s/(1-\min)$ is the smaller of the two bounds that apply.

#### (b) $2^{2d+\ell'}$. Source: the note's Theorem 2.1(ii), Lemma 2.2 (not S4271). Correct.

$|g|=|\Gamma\circ R|$ is constant on each fibre $F=R^{-1}(R(x_0))$. So
$\mathbb E|g|^2\ge2^{-n}|F|\,|g(x_0)|^2$, and Lemma 2.2 ($|F|\ge2^{n-\ell'-2d}$) gives the entry.
Lemma 2.2 checked:
- $\Lambda\supseteq2\mathbb Z_4^{s-1}$, so $\mathbb Z_4^{s-1}/\Lambda$ is elementary abelian of rank
  $d$, and $\Lambda$ together with $b_1,\dots,b_d$ generates $\mathbb Z_4^{s-1}$. Hence
  $R(x)=\alpha_0$ holds iff the $\Lambda$- and $b_i$-conditions hold.
- The $\Lambda$-conditions are $\lambda_a(x)=\mathrm{const}$: an affine $L\ni x_0$ of codimension $\ell'$.
- The low bit $\beta_i$ of $b_i\cdot R$ is $\frac{c_{2b_i}}2+\lambda_{2b_i}$, constant on $L$.
- The high bit $\eta_i$ has $\mathbb F_2$-degree $\le2$: the second binary digit of
  $\sum_k\epsilon_kx_k$ is $e_2(\epsilon x)$ by Lucas, plus the bits of $2q'$.
- Warning's second theorem on $L\cong\mathbb F_2^{n-\ell'}$, with $d$ polynomials of degree $\le2$
  and the common zero $x_0$, gives $|F|\ge2^{n-\ell'-2d}$. This is trivially true if $2d\ge n-\ell'$.

#### (c), (d). Source: S4271, "In particular" display with $t_0=0$ (refereed, taken as given). Correct.

Quadratic phases $i^{a_j}$ are exactly the normalized full-support stabilizer states (up to the
factor $2^{-n/2}$). The display of S4271 is literally
$\|g\|_\infty^2\le\min(\text{(c)},\text{(d)})\,\mathbb E_x|g|^2$. The range $2\le r\le s$ matches.
S2382's false chain link is not used: the Statement asserts only the minimum over $r$, not the
bound $\le2^{12\sqrt{s\log_2(2s)}}$.

Verdict clause 1: proved.

### Clause 2: Pr[g != 0] >= 1/L*(g)

$\mathbb E|g|^2\le\Pr[g\ne0]\,\|g\|_\infty^2\le\Pr[g\ne0]\,L^*\,\mathbb E|g|^2$. We have
$\mathbb E|g|^2>0$ because $g\not\equiv0$, so $\Pr[g\ne0]\ge1/L^*$. $L^*$ is always finite, since
(d) is. Correct.

### Clause 3: n/3+1, n/2+1, upper bound 2^ceil(n/2)

Lower bounds (note Corollary 3.1, via entry (b) and Lemma 1.2). Correct.
- Any representation $\mathbf 1[x=0]=\sum_{j\le s}c_ji^{a_j}$ has $|g(0)|^2=1$ and
  $\mathbb E|g|^2=2^{-n}$. So $2^n\le L^*\le2^{2d+\ell'}$, that is, $n\le2d+\ell'$.
- Lemma 1.2 checked. $\Lambda/2\mathbb Z_4^{s-1}$ has dimension $(s-1)-d$. The
  $\lambda_{2e_j}=(m_j-m_1\bmod2)\cdot x$ span dimension $\ell$. Each further generator of $\Lambda$
  adds at most one dimension to $\{\lambda_a\}$, so $\ell'\le\ell+(s-1)-d$ and
  $2d+\ell'\le(s-1)+d+\ell\le2(s-1)+\ell\le3(s-1)$, using $d,\ell\le s-1$.
- Complex phases: $n\le3(s-1)$, so $s\ge n/3+1$. Real phases ($m_j\in\{0,2\}^n$, so $\ell=0$):
  $n\le2(s-1)$, so $s\ge n/2+1$.
- Clause 1 holds for every representation, so this bounds the minimum $s$.

Upper bound (pairs construction). Correct for all $n$, odd included.
- $\mathbf 1[x_a=x_b=0]=\frac12(1+(-1)^{x_a+x_b+x_ax_b})$. Taking the product over
  $\lfloor n/2\rfloor$ disjoint pairs, together with $\frac12(1+(-1)^{x_n})$ when $n$ is odd,
  expands into $2^{\lfloor n/2\rfloor}$ (even $n$) or $2^{\lfloor n/2\rfloor+1}=2^{\lceil n/2\rceil}$
  (odd $n$) terms.
- Each term is $(-1)^{q(x)}$ with $q$ an $\mathbb F_2$-quadratic, so a real quadratic phase. Hence
  $\mathrm{fs}\le\mathrm{fs}^{\rm real}\le2^{\lceil n/2\rceil}$.
- Sanity check at $n=1$: $|0\rangle=(|+\rangle+|-\rangle)/\sqrt2$ and $|0\rangle$ is not full
  support, so $\mathrm{fs}=2$, consistent with $4/3\le2\le2$.

The identification $\mathrm{fs}^{\rm real}(|0^n\rangle)=R_2(\mathrm{AND}_n)$ is notation that no
cited card defines. It is harmless:
- Real quadratic phases are exactly $\pm(-1)^{q}$, $q$ an $\mathbb F_2$-quadratic.
- The shift $x\mapsto x\oplus1^n$ preserves that class and maps $\mathbf 1[x=0]$ to $\mathrm{AND}_n$.
- Taking real parts shows that real versus complex coefficients make no difference.

### Clause 4: n^2/(144 log2(2n)) for all n >= 1

Put $N(n):=n^2/(144\log_2(2n))$ and $L:=\log_2(2s)$.

**The route's own derivation (route Theorem 3.2, last paragraph) is wrong for large $n$.**
- Its case "$s\ge n$ gives $s\ge N(n)$ trivially" needs $N(n)\le n$, that is
  $n\le144\log_2(2n)$. This fails from $n=1688$ on. At $n=2000$, $N=4\cdot10^6/1723.1\approx2321>n$.
- The 12-root bound alone cannot close the gap. At $n=2000$, $s=2321$ gives
  $12\sqrt{sL}=12\sqrt{2321\cdot12.18}\approx2017.7\ge2000$, so $n\le12\sqrt{sL}$ does not exclude
  $s=2321<N$. Asymptotically it yields only the constant 288, as N79 says.

**The repair in referee-N79 (Notes, S2385, "Repair"), re-derived. It is correct.**
Fix a representation with $s$ terms. Entry (c) gives $n\le\psi_r(s):=4rL+\log_2\frac{4^{\lfloor s/r\rfloor+1}-1}3$
for every $2\le r\le s$.

Case A: $n\le48\log_2(2n)$. This holds exactly for $1\le n\le474$: $48\log_2948\approx474.7$,
$48\log_2950\approx474.8<475$, and $n-48\log_2(2n)$ increases for $n\ge70$. Then
$N(n)\le n/3<n/3+1\le s$ by clause 3.

Case B: $n\ge475$. Suppose $s<N(n)$.
- Clause 3 gives $s\ge n/3+1>159$.
- $2s<2N<n^2$, so $L<2\log_2n$ and $sL<N\cdot2\log_2n<n^2/72$.
- Take $r=\lceil\sqrt{s/(2L)}\rceil$. Since $s>2L$ for $s\ge8$, $r\ge2$; also $r\le s$.
- $\log_2\frac{4^{k}-1}3<2k-\log_23$ with $k\le s/r+1$, so $\psi_r(s)<4rL+2s/r+0.42$.
- $4rL\le2\sqrt2\sqrt{sL}+4L$ and $2s/r\le2\sqrt2\sqrt{sL}$, so
  $\psi_r(s)<4\sqrt2\sqrt{sL}+4L+1<\frac{4\sqrt2}{\sqrt{72}}n+8\log_2n+1=\frac23n+8\log_2n+1$.
- $\frac23n+8\log_2n+1<n$ iff $n>24\log_2n+3$. This holds at $n=475$ ($216.4<475$) and for all
  larger $n$, since $n-24\log_2n$ increases for $n\ge35$.
- So $\psi_r(s)<n$, a contradiction. Hence $s\ge N(n)$.

The argument uses only clause 3 (entry (b)) and entry (c) at one good $r$, never the false
$r$-uniform link of S2382. Real representations are representations, so
$\mathrm{fs}^{\rm real}\ge\mathrm{fs}\ge N(n)$.

**Numerical checks.** $\mathrm{lb}_W:=n/3+1$ is the Warning bound. $\psi^\dagger(s):=4\sqrt2\sqrt{sL}+4L+1$
is the clustering exponent at the good $r$, evaluated at $s=\lfloor N\rfloor$. Clustering
excludes $s$ when $\psi^\dagger(s)<n$.

| $n$ | $N(n)$ | $\mathrm{lb}_W$ | which bound gives $N$ |
|---|---|---|---|
| 1 | 0.0069 | 1.33 | Warning (true value $\mathrm{fs}=2$) |
| 2 | 0.0139 | 1.67 | Warning |
| 10 | 0.161 | 4.33 | Warning |
| 100 | 9.09 | 34.3 | Warning |
| 474 | 157.8 | 159 | Warning (boundary of Case A, $N\le n/3=158$) |
| 2000 | 2321.4 | 667.7 | clustering |
| $10^6$ | $3.318\cdot10^8$ | 333334 | clustering |

The clustering rows in detail:
- $n=2000$, $s\le2321$: $L\le12.18$, $r=10$, and the exact $\psi_{10}(2321)\approx487.2+466-1.6
  \approx951.6$. The bound $\psi^\dagger\approx1001$. Both are below 2000.
- $n=10^6$, $s<3.318\cdot10^8$: $L<29.31$, $sL<9.73\cdot10^9$, and
  $\psi^\dagger<5.58\cdot10^5+118<10^6$.

All cases agree with the claim. For $n\le474$ the clustering bound is not needed: Warning
suffices.

Verdict clause 4: proved, through the N79 repair. That repair is in the card's `proofs` list.

### Summary

| clause | source of proof | verdict |
|---|---|---|
| 1(a) $\Sigma_{\rm pair}$ | route Thm 3.2 item 1 (Gram) | proved |
| 1(a) $\Sigma$ | route Thm 3.2 + note Thm 2.1 Steps 1-2 (extract) | proved; the note itself only has $2s$ at $\Sigma\le\frac12$ |
| 1(b) | note Thm 2.1(ii), Lemma 2.2 (extract) | proved |
| 1(c), 1(d) | S4271 "In particular", $t_0=0$ | proved (S4271 refereed) |
| 2 | one line | proved |
| 3 | note Cor 3.1, Lemma 1.2; pairs construction | proved, odd $n$ included |
| 4 | referee-N79 repair (route's own step false) | proved |

No missing hypotheses or quantifier problems in the Statement. $L^*(g)$ depends on the chosen
representation (and on the reference index $j=1$ in Eq. (2)), not on $g$ alone. The Statement
reads correctly with $L^*$ attached to the given representation.

Recommendations (bookkeeping only; none affects the verdict):
1. `proofs` should name the files that carry the argument. The route's Section 3.2 does not
   prove clause 4 (its last paragraph is false for $n\ge1688$), and the Evidence section says it
   does. The working proof is the N79 Notes paragraph, re-derived in this report.
2. The Statement defines $(d,\ell',\ell,\Sigma)$ by reference to `writeup/qup2.tex`, which is no
   longer in the repository. Clauses 1(a, $\Sigma$), 1(b) and 3 rest on that note's Lemmas 1.1,
   1.2, 2.2 and Theorem 2.1. Add `attacks/auto-S2385-referee-qup2-master/README.md#01-qup2-extract` to
   `proofs`. I checked those lemmas above.
3. The Description's "beating $2^{12\sqrt{s\log_2(2s)}}$ for all $s\le830$" is false: N79
   finds that $3(s-1)\le12\sqrt{s\log_2(2s)}$ fails from $s=131$ on. It is outside the Statement
   but should be corrected.
4. $R_2(\mathrm{AND}_n)$ is not defined in any cited card. Its equality with $\mathrm{fs}^{\rm real}$
   holds under the obvious definition (clause 3, last paragraph).

Verdict: Correct

# 03-referee-s2385-b

## Referee report on S2385 (independent referee b)

Card: ledger/cards/S2385-four-regime-master-quadratic-uncertainty-principle.md
Scope: the `## Statement` only.

### 0. The Statement as read

Material read: the card, `README.md#01-qup2-extract`, route file
`attacks/round31-argon/05-qup2-warning-sigma-clustering.md` (all of it), `referee-N79.md`,
S4271 and S0001. `referees.md#02-referee-s2385-a` was not opened.

Reading conventions (all harmless, stated so the verdict is unambiguous):
- $\phi_j$ is the normalized state $2^{-n/2}\sum_x i^{a_j(x)}|x\rangle$, so
  $\langle\phi_j,\phi_k\rangle=\mathbb E_x i^{a_k(x)-a_j(x)}$ and $|\langle\phi_j,\phi_k\rangle|=|\langle\phi_k,\phi_j\rangle|$.
- For $s=1$ the clustering entry is a minimum over the empty set, read as $+\infty$; it then
  plays no role (the trivial entry equals 1 and is exact).
- $\mathrm{fs}(|0^n\rangle)$ is the least $s$ with $\mathbf 1[x=0]=\sum_{j\le s}c_ji^{a_j(x)}$ (full-support
  stabilizer states are exactly the normalized $i^{a(x)}$, $a=m\cdot x+2q$), and $\mathrm{fs}^{\mathrm{real}}$
  the same with $m_j\in\{0,2\}^n$, i.e. $\pm1$ phases $(-1)^{p(x)}$, $\deg p\le2$.
- $\mathrm{fs}^{\mathrm{real}}(|0^n\rangle)=R_2(\mathrm{AND}_n)$ is a notational identity: the shift $x\mapsto x\oplus1^n$
  maps $\mathbf 1[x=0]$ to $\mathrm{AND}_n$ and preserves degree $\le2$; and with real target, taking
  real parts turns a complex-coefficient representation into a real one of the same length,
  so the identity holds under either coefficient convention for $R_2$.

### (a) Relation-bias entry $s/(1-\min(\Sigma,\Sigma_{\mathrm{pair}}))$

Since $s/(1-\min(\Sigma,\Sigma_{\mathrm{pair}}))=\min$ of those of $s/(1-\Sigma)$, $s/(1-\Sigma_{\mathrm{pair}})$ that
are defined (argument $<1$), it suffices to prove each separately, for every value below 1.

**$\Sigma_{\mathrm{pair}}$ version (Gram matrix).** Write $G_{jk}=\langle\phi_j,\phi_k\rangle$, $G_{jj}=1$. Then
$\mathbb E|g|^2=\sum_{j,k}\bar c_jc_kG_{jk}\ge\sum_j|c_j|^2-\sum_{j\ne k}|c_j||c_k||G_{jk}|$, and
$\sum_{j\ne k}|c_j||c_k||G_{jk}|\le\sum_{j\ne k}\tfrac12(|c_j|^2+|c_k|^2)|G_{jk}|=\sum_j|c_j|^2\sum_{k\ne j}|G_{jk}|$
(using $|G_{jk}|=|G_{kj}|$ to merge the two halves) $\le\Sigma_{\mathrm{pair}}\sum_j|c_j|^2$.
So $\mathbb E|g|^2\ge(1-\Sigma_{\mathrm{pair}})\|c\|_2^2$; with $|g(x_0)|^2\le(\sum|c_j|)^2\le s\|c\|_2^2$ this gives
$|g(x_0)|^2\le\frac{s}{1-\Sigma_{\mathrm{pair}}}\mathbb E|g|^2$ for every $\Sigma_{\mathrm{pair}}<1$. This is the route's
display (Gershgorin form). Verified. (The route's alternative formula via $2^{-d_{jk}}$ is not
in the Statement and is not needed.)

**$\Sigma$ version.** Re-derived from the extract's Theorem 2.1, Steps 0-2.
- $g(x)=i^{a_1(x)}\Gamma(R(x))$, $\nu$ the law of $R(x)$ on $\mathbb Z_4^{s-1}$, $\hat\nu(a)=\mathbb E_xi^{(a\cdot R)(x)}$.
- For $a\in\Lambda_2$: $a\cdot R\equiv c_a$ is constant, so $\mathrm{supp}\,\nu\subseteq C$; for $a\in\Lambda\setminus\Lambda_2$,
  $\hat\nu(a)=i^{c_a}\mathbb E(-1)^{\lambda_a}=0$ ($\lambda_a$ a nonzero linear form); for $a\notin\Lambda$,
  $|\hat\nu(a)|\le2^{-\rho(a)/2}$ by Lemma 1.1 ($a\cdot R$ is again $m'\cdot x+2q'$, form $D_a$).
- $\nu_0$ uniform on the coset $C=\alpha_1+G$, $G=\Lambda_2^\perp$: $\hat\nu_0(a)=i^{a\cdot\alpha_1}[a\in G^\perp]$ and
  $G^\perp=\Lambda_2$ (double annihilator in the finite group $\mathbb Z_4^{s-1}$ with pairing $i^{a\cdot\alpha}$),
  so $\hat\nu_0=\hat\nu$ on $\Lambda$ and $\hat\nu_0=0$ off $\Lambda$.
- Inversion: $\nu(\alpha)-\nu_0(\alpha)=4^{-(s-1)}\sum_{a\notin\Lambda}\hat\nu(a)i^{-a\cdot\alpha}$, modulus $\le4^{-(s-1)}\Sigma$.
  On $C$, $\nu_0(\alpha)=|\Lambda_2|4^{-(s-1)}\ge4^{-(s-1)}$, hence $\nu\ge(1-\Sigma)\nu_0$ on $C$, for any $\Sigma$.
- Step 2: for $\alpha_0=R(x_0)\in C$, $f(\beta)=\Gamma(\alpha_0+\beta)$ on $G$ is a combination of the
  restrictions of $s$ characters ($1$ and $\beta\mapsto i^{\beta_j}$), so (after merging coinciding
  characters) $|f(0)|^2\le s\,\mathbb E_G|f|^2=s\,\mathbb E_{\nu_0}|\Gamma|^2$ by Cauchy-Schwarz and Parseval.
- So $|g(x_0)|^2=|\Gamma(\alpha_0)|^2\le s\,\mathbb E_{\nu_0}|\Gamma|^2\le\frac{s}{1-\Sigma}\mathbb E_\nu|\Gamma|^2=\frac{s}{1-\Sigma}\mathbb E|g|^2$
  for every $\Sigma<1$ (the middle step uses $\mathrm{supp}\,\nu_0=C$ and $\nu\ge(1-\Sigma)\nu_0$ there).

The note's Theorem 2.1(i) states only $\Pr\ge1/(2s)$ at $\Sigma\le\frac12$; the general $1-\Sigma$
version is a one-line change of its Step 1 and holds as above. N79 says the same.
Edge case $s=1$: $\mathbb Z_4^0=\Lambda$, $\Sigma=0$, entry $=1$, exact.

**Verdict (a): Correct, for every value below 1, both versions.**

### (b) Chevalley-Warning entry $2^{2d+\ell'}$

- Fibre constancy: on $F=R^{-1}(R(x_0))$, $|g(x)|=|\Gamma(R(x))|=|g(x_0)|$, so
  $\mathbb E|g|^2\ge2^{-n}|F|\,|g(x_0)|^2$. Need $|F|\ge2^{n-\ell'-2d}$.
- Generation: $2\mathbb Z_4^{s-1}\subseteq\Lambda$, so $\mathbb Z_4^{s-1}/\Lambda$ is elementary abelian of order $2^d$; with
  $b_1..b_d$ lifting a basis, $\Lambda+\langle b_i\rangle=\mathbb Z_4^{s-1}$. Since $a\mapsto a\cdot(R(x)-\alpha_0)$ is a
  homomorphism to $\mathbb Z_4$ and the pairing is nondegenerate, $R(x)=\alpha_0$ iff it vanishes on
  $\Lambda\cup\{b_i\}$.
- $\Lambda$-conditions: $a\cdot R=c_a+2\lambda_a$, so the condition is $\lambda_a(x)=\lambda_a(x_0)$; the $\lambda_a$
  span dimension $\ell'$, giving an affine $L\ni x_0$ of codimension $\ell'$.
- $b_i$-conditions: $b_i\cdot R=\beta_i+2\eta_i$. $2b_i\in\Lambda$ and $2(b_i\cdot R)=2\beta_i$, so $\beta_i\equiv c'+\lambda_{2b_i}$ is
  constant on $L$. Writing $b_i\cdot R=m'\cdot x+2q'$, $m'_k=\mu_k+2\nu_k$, the high bit is
  $\eta_i=\sum_{k<l}\mu_k\mu_lx_kx_l+\sum\nu_kx_k+q'\pmod2$ (carry of $\sum\mu_kx_k$), degree $\le2$.
- So $F=L\cap\{\eta_i=\eta_i(x_0)\}$: $d$ polynomials of degree $\le2$ on $L\cong\mathbb F_2^{n-\ell'}$ (an affine
  parametrization keeps degree $\le2$) with the common zero $x_0$. Warning's second theorem
  (valid over every $\mathbb F_q$, including $q=2$) gives at least $2^{(n-\ell')-D'}$ common zeros with
  $D'=\sum\deg\le2d$ when $D'<n-\ell'$; when $D'\ge n-\ell'$ the target $2^{n-\ell'-2d}\le1\le|F|$ is trivial.
- Hence $|g(x_0)|^2\le2^{2d+\ell'}\mathbb E|g|^2$.
- Lemma 1.2 (used in (e)): $\Lambda/2\mathbb Z_4^{s-1}$ has dimension $(s-1)-d$; $a\mapsto\lambda_a$ is additive
  ($\lambda_{a+b}=\lambda_a+\lambda_b$); $\lambda_{2e_j}=((m_{j+1}-m_1)\bmod2)\cdot x$ spans dimension $\ell$; so
  $\ell'\le\ell+(s-1)-d$ and $2d+\ell'\le d+\ell+(s-1)\le2(s-1)+\ell\le3(s-1)$, with $\ell=0$ for real phases.
  Also $d=\dim\mathrm{span}\{B_j-B_1\}$: $a\mapsto D_a$ factors through $\mathbb F_2^{s-1}$ with kernel $\Lambda$.

**Verdict (b): Correct.**

### (c) Clustering entry and trivial entry (S4271)

What S4271 states (its "In particular" display): for any $g=\sum_{j=1}^sc_ji^{a_j(x)}$ of $s$ quadratic
phases on $\mathbb F_2^n$,
$\|g\|_\infty^2\le\min\big(\min_{2\le r\le s}(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3,\frac{4^s-1}3\big)\mathbb E_x|g(x)|^2$.
- $\mathbb Z_4$ phases: S4271's quadratic phases are the same objects $i^{a_j}$, $a_j=m_j\cdot x+2q_j$, i.e.
  the full-support stabilizer states with $t_0=0$ (every such $i^{a}$ is $S^{m}$-type diagonal
  Cliffords times $CZ/Z$ applied to $|+^n\rangle$). Non-real phases ($m_j$ odd entries) are included;
  nothing in its statement restricts to $\pm1$.
- Pointwise form: $|g(x_0)|^2\le\|g\|_\infty^2$, and S4271's right-hand side is written with $\mathbb E_x|g|^2$
  (its $\||v\rangle\|_2^2$ under $g=2^{n/2}\langle x|v\rangle$). So both entries hold pointwise as needed.
- The Statement's two entries are copied verbatim from that display (minimum of the two
  is the same as listing both inside the outer min). Taking S4271's Statement as given, as
  instructed, these entries are proved. I did not re-referee S4271; its History records a
  base-8 flag that a later fresh referee withdrew.
- The route's chain "$\le2^{12\sqrt{s\log_2(2s)}}$ for every $r$" (false, N79) is not in the Statement.
  The endpoint is only used in (e), and there I use a specific $r$, not the chain.

**Verdict (c): Correct (given S4271).**

### (d) $\Pr_x[g(x)\ne0]\ge1/L^*(g)$

$\mathbb E|g|^2=\mathbb E[|g|^2\mathbf 1_{g\ne0}]\le\Pr[g\ne0]\,\|g\|_\infty^2\le\Pr[g\ne0]\,L^*\,\mathbb E|g|^2$, and
$\mathbb E|g|^2>0$ since $g\not\equiv0$. $L^*$ is always finite ($\le(4^s-1)/3$). **Verdict (d): Correct.**

### (e) The fs bounds

For $g=\mathbf 1[x=0]$, $x_0=0$: $|g(0)|^2=1$, $\mathbb E|g|^2=2^{-n}$, so $2^n\le L^*(g)$ for every representation.

**Linear bounds.** $2^n\le2^{2d+\ell'}\le2^{3(s-1)}$ gives $s\ge n/3+1$; real phases have $\ell=0$, so
$n\le2(s-1)$, $s\ge n/2+1$. Correct.

**Upper bound $2^{\lceil n/2\rceil}$, all $n$.** $\mathbf 1[x_1=x_2=0]=\frac12(1+(-1)^{x_1+x_2+x_1x_2})$ (check:
$(0,0)\mapsto1$, other three $\mapsto0$), $\mathbf 1[x_n=0]=\frac12(1+(-1)^{x_n})$. Product over $\lfloor n/2\rfloor$ pairs
and, for odd $n$, the last bit: $2^{\lfloor n/2\rfloor}\cdot2^{[n\text{ odd}]}=2^{\lceil n/2\rceil}$ terms, each a product of real
quadratic phases on disjoint variables, hence a real quadratic phase. So
$\mathrm{fs}\le\mathrm{fs}^{\mathrm{real}}\le2^{\lceil n/2\rceil}$. Correct ($n=1$: 2 terms, and $\mathrm{fs}(|0\rangle)=2$).

**$n^2/(144\log_2(2n))$, every $n\ge1$.** The route's case "$s\ge n$ trivially" is false for large $n$
(it needs $n\le144\log_2(2n)$, which fails from about $n=1690$; N79's $n=2000$ gives $2321>2000$).
The repair in `referee-N79.md`, which the card's `proofs` list includes, is correct:
- Small $n$: $n\le48\log_2(2n)$ holds for $1\le n\le474$ (concave $48\log_2(2n)-n$, positive at
  $n=1$ and at $n=474$: $48\log_2948=474.66$; negative at $475$: $474.81$). There
  $n^2/(144\log_2(2n))\le n/3<n/3+1\le s$.
- Large $n\ge475$: suppose $s<n^2/(144\log_2(2n))$. Then $2s<n^2$, $L:=\log_2(2s)<2\log_2n$ and
  $sL<n^2/72$. Warning gives $s\ge n/3+1>158$, so $s/(2L)>1$ and $r=\lceil\sqrt{s/(2L)}\rceil\in[2,s]$.
  With $\lfloor s/r\rfloor\le s/r$, $\log_2\frac{4^{k+1}-1}3<2k+2-\log_23$, $\sqrt{s/(2L)}\le r\le\sqrt{s/(2L)}+1$:
  exponent $\le4rL+2s/r+0.42\le4\sqrt{2sL}+4L+0.42<\frac23n+8\log_2n+1<n$ (last step:
  $n>24\log_2n+3$, true for $n\ge475$: $216.4<475$). So the clustering entry is $<2^n\le L^*$,
  contradiction. Hence $s\ge n^2/(144\log_2(2n))$.
- $\mathrm{fs}^{\mathrm{real}}\ge\mathrm{fs}$, so the real bound inherits it.

**Numerical checks** ($\log_2$ to 4 decimals; "exp" = $\log_2$ of the clustering entry at the $r$ shown,
taken at the largest integer $s$ below the $n^2$ bound):

| $n$ | $n/3+1$ | $n^2/(144\log_2 2n)$ | check |
|---|---|---|---|
| 1 | 1.333 | 0.0069 | $\mathrm{fs}(|0\rangle)=2\le2^1$; real $1.5\le2$ |
| 3 | 2 | 0.0242 | upper $2^2=4$; real lower 2.5 |
| 50 | 17.67 | 2.613 | Warning dominates; upper $2^{25}$ |
| 2490 | 831 | 3505.7 | $s=3505$: $L=12.7752$, $r=12$, exp $=613.2+584.4=1197.6<2490$ |
| $10^4$ | 3334.3 | 48604.3 | $s=48604$: $L=16.5688$, $r=39$, exp $=2584.7+2492.4=5077<10^4$ |
| $10^8$ | $3.3\cdot10^7$ | $2.5183\cdot10^{12}$ | $L=42.196$, $r=172748$, exp $\approx5.83\cdot10^7<10^8$ |

At $n=2490$ the route's Section 4 claim that Warning wins up to $n=2490$ is false (not sealed;
N79 says so too): $n^2$-bound 3506 vs Warning 831.

**Crossover.** $n^2/(144\log_2(2n))>n/3+1$ first at $n=479$: at 478, $160.258<160.333$ ($\log_2956=
9.90087$); at 479, $160.882>160.667$ ($\log_2958=9.90388$); the difference is increasing from there
(derivative $n(2L-1/\ln2)/(144L^2)-\frac13\approx0.62-0.33>0$ at 479, increasing). At $n=479$ the
clustering entry alone delivers 144: any $s\le160$ has, with $L=\log_2320=8.3219$, $r=3$:
exp $=99.9+106.4=206.3<479$ (and $r=4$: $213.6$). So no representation with $s\le160$ exists,
i.e. $s\ge161>160.88$. (Warning alone also excludes $s=160$ there: $3\cdot159=477<479$.)

**Verdict (e): Correct, with the N79 repair for $n\ge475$; the route's own last step is a gap
that the cited repair closes.**

### Summary

- (a) Both bias entries hold for every value below 1 (Gram/Gershgorin for $\Sigma_{\mathrm{pair}}$;
  $\nu\ge(1-\Sigma)\nu_0$ on $C$ for $\Sigma$).
- (b) Warning fibre bound re-derived, including the degree count of the carry bit and the
  degenerate case $2d\ge n-\ell'$.
- (c) Both entries are S4271's last display verbatim; it covers $\mathbb Z_4$ phases and gives the
  pointwise bound via $|g(x_0)|\le\|g\|_\infty$.
- (d) One line from (a)-(c).
- (e) Linear and upper bounds correct for all $n$ (odd included); the $n^2/(144\log_2(2n))$ bound
  holds for every $n\ge1$ by the small-$n$/large-$n$ split of N79, checked analytically and
  numerically. The proof as a whole consists of the route file plus `referee-N79.md`, both in
  `proofs`.
- Not sealed, false: the route's chain $\le2^{12\sqrt{s\log_2(2s)}}$ for every $r$, the description's
  "$s\le830$" / "$n\le2490$" crossover. Neither is in the Statement.

Verdict: Correct
