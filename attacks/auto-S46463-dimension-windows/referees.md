# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47620

### Referee report: S47620

Referee: fresh-context agent, 2026-12-09. No computation, no shell.

#### Verdict

**Correct with minor fixes.** The proof in `README.md#02-proof-dimension-windows` proves the Statement of
S47620 as written. The fixes are cosmetic and do not touch the Statement.

#### What was read

- The card S47620 (Statement, Description) and `README.md#02-proof-dimension-windows` in full.
- Statements of [[S46460]], [[S46461]] (from the dossier of S46463), [[S47580]], [[S47581]].
- `attacks/auto-S46463-intermediate-states/README.md`: the proofs `02-proof-peak-uncertainty`
  (for the definition of $\Lambda$ quoted from [[S36660]]) and `03-proof-intermediate-floor`.
- `attacks/auto-S46463-intermediate-states/referees.md#04-referee-s47580-s47581`.

#### Checks

##### Definitions and normalisations

- [[S46460]]: $K_r=\{x:|x|\le r\text{ or }|x|\ge n-r\}$, $\epsilon_0=2\binom n{\le r}2^{-n/2}$.
  Since $|x|\ge n-r$ iff $|\mathbf 1+x|\le r$, indeed $K_r=B_r\cup(\mathbf 1+B_r)$.
- For $r<n/6<n/2$ the two halves are disjoint, so $|K_r|=2\binom n{\le r}$ and
  $\epsilon_0=|K_r|2^{-n/2}$, as the proof's Notation says.
- $V(\ell,r)$ is the number of strings of weight at most $r$ in $\mathbb F_2^\ell$; for
  $\ell<r$ it is $2^\ell$. The proof's $\rho_\sigma$ and $\theta_W$ agree term by term with the
  Statement's $\theta_W$.
- $m_\sigma$ may be $0$ (e.g. a computational basis state for $\sigma=Z$); S47580 with $d=0$ is
  then trivially true and the argument still goes through.

##### Lemma (flats meet balls)

- $A=x_0+W$, $\dim W=\ell$. A basis of $W$ in reduced row echelon form has $\ell$ pivot columns
  $I$, and restricted to $I$ the basis is the identity, so $\pi_I:W\to\mathbb F_2^I$ is a
  bijection; so is $a\mapsto\pi_I(a)$ on $A$ (translate by $\pi_I(x_0)$).
- $\mathrm{wt}(\pi_I a)\le\mathrm{wt}(a)$, so $A\cap B_r$ injects into the radius-$r$ ball of
  $\mathbb F_2^I$, of size $V(\ell,r)$. Correct.
- $\mathbf 1+A$ is a flat of the same dimension and $|A\cap(\mathbf 1+B_r)|=|(\mathbf 1+A)\cap B_r|$.
  Union bound gives $|A\cap K_r|\le2V(\ell,r)$. Correct (overlap of the two halves only helps).

##### Step 1 (one basis)

- Borrowed from Step 1 of the S47581 proof: with $C_\sigma$ a product of single-qubit Cliffords
  ($H$, $HS^\dagger$, identity) one may choose the phases of $|x\rangle_\sigma$ so that
  $C_\sigma|x\rangle_\sigma=|x\rangle$; other conventions change $\langle x|_\sigma a\rangle$ by
  unimodular factors only, and $H^\sigma_r$, $|g|$, $\|g\|$ do not see them.
- $C_\sigma s_j$ is a stabilizer state, so its computational support $A_\sigma(s_j)$ is an affine
  flat of dimension $\ell_\sigma(s_j)$ and its amplitudes there are
  $2^{-\ell/2}\,\omega\,i^{\lambda(x)}(-1)^{q(x)}$: a scalar times a phase function on the flat,
  i.e. a stabilizer function $\psi_j\mathbf 1_{A_j}$ in the sense of [[S47580]], with the scalar
  absorbed into $c_j=\alpha_j\cdot(\text{scalar})$. This was also checked by the S47581 referee.
  It applies verbatim here: nothing in that step used a uniform lower bound $m$ beyond
  $\dim A_j\ge d$.
- [[S47580]] with $N=k\ge1$ and $d=m_\sigma\le\ell_\sigma(s_j)$ for all $j$: its hypotheses are
  exactly met. It gives $|g(x)|^2\le2^{\Lambda(k)+6-m_\sigma}\|g\|^2$ (strict in the proof), and
  $\|g\|=\|a\|$ since $\{|x\rangle_\sigma\}$ is orthonormal.
- $\|P_{H^\sigma_r}a\|^2=\sum_{x\in K_r}|g(x)|^2$ since $H^\sigma_r$ has orthonormal basis
  $\{|x\rangle_\sigma:x\in K_r\}$. Each $g_j$ vanishes off $A_\sigma(s_j)$, so $g$ vanishes off
  $S=\bigcup_jA_\sigma(s_j)$, and the sum runs over $K_r\cap S$ only.
- $|K_r\cap S|\le\min\{|K_r|,\sum_j|K_r\cap A_\sigma(s_j)|\}\le\rho_\sigma$ by the Lemma. Correct.

##### Step 2 (three bases)

- Single-qubit $X,Y,Z$ eigenbases are mutually unbiased, so $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$
  for $\sigma\ne\tau$ (any phase convention).
- For $u_\sigma\in H^\sigma_r$, $\|u_\sigma\|_1\le|K_r|^{1/2}\|u_\sigma\|$ (coefficients in the
  $\sigma$-basis, at most $|K_r|$ of them), so
  $|\langle u_\sigma|u_\tau\rangle|\le2^{-n/2}|K_r|\,\|u_\sigma\|\|u_\tau\|=\epsilon_0\|u_\sigma\|\|u_\tau\|$.
- $\|u\|^2\ge\sum\|u_\sigma\|^2-2\epsilon_0\sum_{\sigma<\tau}\|u_\sigma\|\|u_\tau\|
  \ge(1-2\epsilon_0)\sum\|u_\sigma\|^2$, using $xy+yz+zx\le x^2+y^2+z^2$. This holds for every
  decomposition $u=\sum_\sigma u_\sigma$, so non-uniqueness of the decomposition is harmless.
- With $u=P_{U_r}a$: $\|u\|^2=\langle u|a\rangle=\sum_\sigma\langle u_\sigma|P_{H^\sigma_r}a\rangle$,
  then Cauchy-Schwarz twice and the previous bullet give
  $\|u\|^2\le\|u\|(1-2\epsilon_0)^{-1/2}(\sum_\sigma\|P_{H^\sigma_r}a\|^2)^{1/2}$, i.e. the
  display with factor $1/(1-2\epsilon_0)$. Uses $\epsilon_0<\frac12$ (hypothesis of the
  Statement). The proof's last bullet says "the display follows" without writing the use of the
  second bullet; it is immediate. Correct.
- Combining with Step 1: $\|P_{U_r}a\|^2\le\frac1{1-2\epsilon_0}\sum_\sigma\rho_\sigma
  2^{\Lambda(k)+6-m_\sigma}\|a\|^2=\theta_W\|a\|^2$. Correct.

##### Step 3 (floor) and Remark

- If $\theta_W<1$ and $a\in U_r\cap V$, then $\|a\|^2\le\theta_W\|a\|^2$ forces $a=0$. So
  $B'=V\ominus(U_r\cap V)=V$ in [[S46461]] with $A=U_r$, $B=V$, and for unit $b\in V$,
  $\|P_{U_r^\perp}b\|^2=1-\|P_{U_r}b\|^2\ge1-\theta_W$. ($V\ne0$ since $k\ge1$.) Correct.
- Remark: $\rho_\sigma\le|K_r|$ and $m_\sigma\ge m$ give
  $\theta_W\le3|K_r|2^{\Lambda(k)+6-m}/(1-2\epsilon_0)=\theta_I$. So S47620 implies S47581.
  Correct.

##### Size paragraph (outside the Statement)

- $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$, $s_N=N^{1+o(1)}$, so $\Lambda(k)=o(n)$ for
  $k\le n^{2-\epsilon}$. And $\epsilon_0\le2^{h(1/30)n+1-n/2}\to0$, so $1/(1-2\epsilon_0)=O(1)$.
- Entropy bound: for $\alpha=r/\ell\le\frac12$,
  $1\ge\sum_{i\le r}\binom\ell i\alpha^i(1-\alpha)^{\ell-i}\ge V(\ell,r)\,2^{-h(\alpha)\ell}$, since
  $\alpha/(1-\alpha)\le1$ and $i\le\alpha\ell$. So $V(\ell,r)\le2^{\ell h(r/\ell)}$ for $\ell\ge2r$.
  Correct.
- Item 1: $r/\ell_\sigma\le(n/30)/(\beta n)=1/(30\beta)<\frac12$ iff $\beta>\frac1{15}$; $h$ is
  increasing on $[0,\frac12]$; $m_\sigma=\ell_\sigma$ for equal dimensions. Hence
  $\log_2(\rho_\sigma2^{-m_\sigma})\le1+\log_2k-\ell_\sigma(1-h(\frac1{30\beta}))$, and
  $\ell_\sigma\ge\beta n$ with $1-h(\frac1{30\beta})>0$ gives the stated
  $-\beta(1-h(\frac1{30\beta}))n+O(\log n)$. With the $2^{\Lambda(k)+6}=2^{o(n)}$ factor and the
  sum over three $\sigma$, $\theta_W\le2^{-\beta(1-h(1/(30\beta)))n+o(n)}$, as the Description
  says. Correct. (Sanity check: at $\beta=0.1$, $h(1/3)=0.918$, exponent $0.0082n$; small but
  positive, and S47581 gives nothing there.)
- Item 2: $V(\ell,r)$ is nondecreasing in $\ell$ (balls in $\mathbb F_2^\ell$ embed into
  $\mathbb F_2^{\ell+1}$), so $\rho_\sigma\le2kV(L_\sigma,r)\le2k\,2^{L_\sigma h(r/L_\sigma)}$
  for $L_\sigma\ge2r$, even when some $\ell_\sigma(s_j)<2r$. Then
  $\rho_\sigma2^{-m_\sigma}\le2k2^{-\gamma n}$. The first alternative uses
  $\rho_\sigma\le|K_r|=2\binom n{\le r}\le2^{h(1/30)n+1}$. Correct.
- Item 3: a qubit in a $\sigma$-eigenstate contributes $0$ to $\ell_\sigma$ and $1$ to
  $\ell_\tau$ for $\tau\ne\sigma$ (mutual unbiasedness), so a product has
  $\ell_\sigma=n-a_\sigma$, independent of placement and eigenvalues. Hence a list of one type
  has equal dimensions, and $a_\sigma\le(\frac{14}{15}-c)n$ gives $\ell_\sigma\ge(\frac1{15}+c)n$,
  i.e. item 1 with $\beta=\frac1{15}+c$. Correct.

#### Required fixes (none touch the Statement)

1. Proof, Size item 1 (line 43), and card Description, first Size bullet: "$h(1/30)=0.2108$".
   In fact $h(1/30)=0.210843\ldots$; the S47581 referee already flagged this number. Write
   "$h(1/30)=0.21084\ldots$" (or "$\approx0.2108$") so the text does not assert an equality that
   is false at four digits. Cosmetic.

#### Remarks (optional)

- Step 1 rests on Step 1 of the proof of [[S47581]] (amplitudes in the $\sigma$-basis are
  stabilizer functions on flats) by pointer to a proof file, while S47581 is only in `related`.
  Either add [[S47581]] to `uses` or write the two lines inline (the $C_\sigma$ Clifford, the
  standard form of a stabilizer state on its support). The fact itself is correct.
- Step 2, last bullet: one could insert the step
  "$\sum\|u_\sigma\|^2\le\|u\|^2/(1-2\epsilon_0)$ by the previous bullet" before "the display
  follows". Cosmetic.
- The bound of Step 1 could use $|K_r\cap S|$ itself (no union bound) if a sharper count is ever
  needed, e.g. for many states sharing one flat; the Statement's $\min$ is what is proved.
